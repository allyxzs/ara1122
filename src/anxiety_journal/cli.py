import argparse, json, sys
from .core import analyze, chart_svg, demo_entries
from .server import serve

TEXT = {
    "en": {"title": "ARA 1122 — Anxiety Diary (demo, reference 2026-12-17)",
           "entries": "entries", "mean": "mean intensity (self-declared)",
           "weekly": "weekly mean", "triggers": "top triggers",
           "symptoms": "perceived symptoms", "strategies": "strategies used",
           "trend": "trend", "streak": "current streak (days)",
           "sleep": "sleep x intensity r (personal observation, not causality)",
           "limits": "Personal journal only: no diagnosis, no clinical reading, "
                     "does not replace a mental-health professional. In crisis, "
                     "seek professional help / local emergency (Brazil: CVV 188)."},
    "pt": {"title": "ARA 1122 — Diário de Ansiedade (demo, referência 2026-12-17)",
           "entries": "registros", "mean": "intensidade média (autodeclarada)",
           "weekly": "média semanal", "triggers": "gatilhos mais frequentes",
           "symptoms": "sintomas percebidos", "strategies": "estratégias usadas",
           "trend": "tendência", "streak": "sequência atual (dias)",
           "sleep": "sono x intensidade r (observação pessoal, não causalidade)",
           "limits": "Diário pessoal apenas: sem diagnóstico, sem leitura clínica, "
                     "não substitui profissional de saúde mental. Em crise, "
                     "procure ajuda profissional / emergência local (Brasil: CVV 188)."},
    "es": {"title": "ARA 1122 — Diario de Ansiedad (demo, referencia 2026-12-17)",
           "entries": "registros", "mean": "intensidad media (autodeclarada)",
           "weekly": "media semanal", "triggers": "desencadenantes más frecuentes",
           "symptoms": "síntomas percibidos", "strategies": "estrategias usadas",
           "trend": "tendencia", "streak": "racha actual (días)",
           "sleep": "sueño x intensidad r (observación personal, no causalidad)",
           "limits": "Diario personal solamente: sin diagnóstico, sin lectura "
                     "clínica, no sustituye a un profesional de salud mental. En "
                     "crisis, busca ayuda profesional / emergencia local "
                     "(Brasil: CVV 188)."},
}


def _freq(items):
    return ", ".join(f"{i['name']} x{i['count']}" for i in items[:5]) or "-"


def show(summary, lang="en"):
    t = TEXT.get(lang, TEXT["en"])
    print(t["title"])
    print(f"{summary['count']} {t['entries']} · {summary['period']['start']}.."
          f"{summary['period']['end']} · {t['mean']} {summary['mean_intensity']}")
    for week in summary["weekly"]:
        print(f"- {t['weekly']} {week['week_start']}: {week['mean_intensity']} "
              f"({week['entries']} {t['entries']})")
    print(f"{t['triggers']}: {_freq(summary['triggers'])}")
    print(f"{t['symptoms']}: {_freq(summary['symptoms'])}")
    print(f"{t['strategies']}: {_freq(summary['strategies'])}")
    print(f"{t['trend']}: {summary['trend']['direction']} "
          f"({summary['trend']['delta']:+}) · {t['streak']}: "
          f"{summary['streaks']['current_streak_days']} · {t['sleep']}: "
          f"{summary['sleep_intensity']['pearson_r']}")
    print(t["limits"])


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1122 1.0.0")
        return 0
    ap = argparse.ArgumentParser(prog="ara1122")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "journal", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(analyze(demo_entries()), a.lang)
        return 0
    if a.cmd == "journal":
        if not a.arg:
            print("usage: ara1122 journal exemplo/diario.json", file=sys.stderr)
            return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(analyze(data["entries"]), a.lang)
        return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_entries()))
        print("wrote", out)
        return 0
    if a.cmd == "serve":
        serve()
        return 0
    return 2
