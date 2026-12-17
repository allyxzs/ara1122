import json, os, re, sys, threading, unittest, urllib.request
from collections import Counter
from http.server import HTTPServer

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from anxiety_journal.core import (analyze, chart_svg, demo_entries,
                                  sleep_correlation, streaks, validate,
                                  weekly_averages)
from anxiety_journal.server import Handler
from anxiety_journal.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestJournal(unittest.TestCase):
    def test_demo(self):
        s = analyze(demo_entries())
        self.assertEqual(s["count"], 21)
        self.assertEqual(s["period"], {"start": "2026-11-23", "end": "2026-12-13"})
        self.assertEqual(s["mean_intensity"], 5.48)
        self.assertEqual([w["mean_intensity"] for w in s["weekly"]],
                         [6.86, 5.57, 4.0])
        self.assertEqual(s["triggers"][0], {"name": "work deadline", "count": 7})
        self.assertEqual(s["symptoms"][0], {"name": "tension", "count": 9})
        self.assertEqual(s["strategies"][0], {"name": "walk", "count": 7})
        self.assertEqual(s["trend"]["direction"], "down")
        self.assertEqual(s["streaks"]["current_streak_days"], 21)
        self.assertLess(s["sleep_intensity"]["pearson_r"], -0.9)
        self.assertIn("not causality", s["sleep_intensity"]["note"])
        self.assertIn("does not diagnose", s["limits"])

    def test_weekly_and_streak_gaps(self):
        entries = [
            {"date": "2026-12-07", "intensity": 4},
            {"date": "2026-12-08", "intensity": 6},
            {"date": "2026-12-10", "intensity": 8},
            {"date": "2026-12-14", "intensity": 2},
        ]
        weeks = weekly_averages(validate(entries))
        self.assertEqual([(w["week_start"], w["mean_intensity"]) for w in weeks],
                         [("2026-12-07", 6.0), ("2026-12-14", 2.0)])
        st = streaks(validate(entries))
        self.assertEqual(st["longest_streak_days"], 2)
        self.assertEqual(st["current_streak_days"], 1)
        self.assertEqual(st["recorded_days"], 4)

    def test_frequency_case_insensitive_and_dedup(self):
        s = analyze([{"date": "2026-12-07", "intensity": 5,
                      "triggers": ["News", "news", " traffic "]},
                     {"date": "2026-12-08", "intensity": 5,
                      "triggers": ["NEWS"]}])
        self.assertEqual(s["triggers"],
                         [{"name": "News", "count": 2},
                          {"name": "traffic", "count": 1}])

    def test_sleep_correlation_edges(self):
        few = validate([{"date": "2026-12-07", "intensity": 5, "sleep_hours": 7}])
        self.assertIsNone(sleep_correlation(few)["pearson_r"])
        flat = validate([{"date": f"2026-12-0{d}", "intensity": 5,
                          "sleep_hours": 7} for d in (7, 8, 9)])
        self.assertIsNone(sleep_correlation(flat)["pearson_r"])

    def test_validation_errors(self):
        for bad in ([], [{"date": "07/12/2026", "intensity": 5}],
                    [{"date": "2026-12-07", "intensity": 11}],
                    [{"date": "2026-12-07", "intensity": -1}],
                    [{"date": "2026-12-07"}],
                    [{"date": "2026-12-07", "intensity": 5, "sleep_hours": 30}],
                    [{"date": "2026-12-07", "intensity": 5,
                      "triggers": "news"}]):
            with self.assertRaises(ValueError, msg=str(bad)):
                analyze(bad)

    def test_chart_deterministic(self):
        svg = chart_svg(demo_entries())
        self.assertEqual(svg, chart_svg(demo_entries()))
        for needle in ("6.86", "5.57", "4.00", "2026-11-23", "no diagnosis"):
            self.assertIn(needle, svg)

    def test_trilingual_page(self):
        for needle in ("en:{", "pt:{", "es:{", "localStorage", "ara1122-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"'):
            self.assertIn(needle, PAGE)
        i18n = PAGE.split("const I18N={", 1)[1].split("};\nlet lang", 1)[0]
        keys = Counter(re.findall(r'[{,]([a-z]+):"', i18n))
        self.assertGreaterEqual(len(keys), 35)
        for key, count in keys.items():
            self.assertEqual(count, 3, f"key {key} not in all 3 languages")
        # crisis / limits notice present in all three languages
        self.assertGreaterEqual(PAGE.count("CVV 188"), 3)
        for needle in ("does not diagnose", "Não diagnostica", "No diagnostica",
                       "mental-health professional", "saúde mental",
                       "salud mental"):
            self.assertIn(needle, PAGE)

    def test_readmes(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ("README.pt-BR.md", "README.es.md", "assets/demo.gif",
                         "assets/print.png", "assets/grafico.svg",
                         "assets/logo.svg", "CVV 188", "11220"):
                self.assertIn(link, txt, f"{f} missing {link}")

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/diario.json"), encoding="utf-8") as fh:
            s = analyze(json.load(fh)["entries"])
        self.assertEqual(s["count"], 7)
        self.assertEqual(s["mean_intensity"], 4.86)

    def test_api(self):
        server = HTTPServer(("127.0.0.1", 0), Handler)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with urllib.request.urlopen(
                    f"http://127.0.0.1:{port}/api/health") as r:
                self.assertEqual(json.load(r),
                                 {"ok": True, "agente": "ara1122", "porta": 11220})
            with urllib.request.urlopen(
                    f"http://127.0.0.1:{port}/api/demo") as r:
                self.assertEqual(json.load(r)["count"], 21)
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/journal",
                data=json.dumps({"entries": demo_entries()}).encode(),
                headers={"Content-Type": "application/json"}, method="POST")
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r)["mean_intensity"], 5.48)
            bad = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/journal",
                data=b'{"entries":[{"date":"2026-12-07","intensity":99}]}',
                headers={"Content-Type": "application/json"}, method="POST")
            with self.assertRaises(urllib.error.HTTPError) as ctx:
                urllib.request.urlopen(bad)
            self.assertEqual(ctx.exception.code, 400)
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
