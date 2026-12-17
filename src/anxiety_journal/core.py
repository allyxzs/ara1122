"""Core of ARA 1122 Anxiety Diary.

A personal, local self-knowledge journal: it records what the person
themselves declared (intensity 0-10, triggers, perceived symptoms, sleep,
strategies they used) and summarises the evolution of those records.
It does NOT diagnose, does NOT interpret symptoms clinically and does NOT
replace a mental-health professional. Correlations shown are personal
observations only, never causality.
"""
import math
from collections import Counter
from datetime import date, timedelta
from xml.sax.saxutils import escape

REFERENCE_DATE = "2026-12-17"


def _clean_list(value, field):
    if value is None:
        return []
    if not isinstance(value, list) or not all(isinstance(v, str) for v in value):
        raise ValueError(f"{field} must be a list of strings")
    seen, out = set(), []
    for v in value:
        key = v.strip().lower()
        if key and key not in seen:
            seen.add(key)
            out.append(v.strip())
    return out


def validate(entries):
    """Validate and normalise journal entries; returns them sorted by date."""
    if not isinstance(entries, list) or not entries:
        raise ValueError("no entries")
    out = []
    for e in entries:
        if not isinstance(e, dict):
            raise ValueError("entry must be an object")
        try:
            day = date.fromisoformat(str(e.get("date", "")))
        except ValueError:
            raise ValueError(f"bad date: {e.get('date')!r} (expected YYYY-MM-DD)")
        try:
            intensity = float(e["intensity"])
        except (KeyError, TypeError, ValueError):
            raise ValueError("intensity must be a number from 0 to 10")
        if not 0 <= intensity <= 10:
            raise ValueError("intensity must be between 0 and 10 (self-declared)")
        sleep = e.get("sleep_hours")
        if sleep is not None:
            try:
                sleep = float(sleep)
            except (TypeError, ValueError):
                raise ValueError("sleep_hours must be a number")
            if not 0 <= sleep <= 24:
                raise ValueError("sleep_hours must be between 0 and 24")
        out.append({
            "date": day.isoformat(),
            "intensity": intensity,
            "triggers": _clean_list(e.get("triggers"), "triggers"),
            "symptoms": _clean_list(e.get("symptoms"), "symptoms"),
            "sleep_hours": sleep,
            "strategies": _clean_list(e.get("strategies"), "strategies"),
            "note": str(e.get("note", "")).strip(),
        })
    return sorted(out, key=lambda e: e["date"])


def _mean(values):
    return round(sum(values) / len(values), 2) if values else None


def _frequency(entries, field):
    counter = Counter()
    display = {}
    for e in entries:
        for item in e[field]:
            key = item.lower()
            counter[key] += 1
            display.setdefault(key, item)
    return [{"name": display[k], "count": c}
            for k, c in sorted(counter.items(), key=lambda kv: (-kv[1], kv[0]))]


def weekly_averages(entries):
    """Mean self-declared intensity per ISO week (Monday-start)."""
    weeks = {}
    for e in entries:
        day = date.fromisoformat(e["date"])
        monday = day - timedelta(days=day.weekday())
        weeks.setdefault(monday, []).append(e["intensity"])
    return [{"week_start": monday.isoformat(),
             "entries": len(vals),
             "mean_intensity": _mean(vals)}
            for monday, vals in sorted(weeks.items())]


def trend(entries):
    """First-half vs second-half mean plus a simple least-squares slope/day."""
    values = [e["intensity"] for e in entries]
    half = len(values) // 2
    if half == 0:
        return {"first_half_mean": _mean(values), "second_half_mean": None,
                "delta": None, "direction": "stable", "slope_per_day": 0.0}
    first, second = _mean(values[:half]), _mean(values[half:])
    delta = round(second - first, 2)
    direction = "up" if delta >= 0.5 else "down" if delta <= -0.5 else "stable"
    days = [(date.fromisoformat(e["date"]) -
             date.fromisoformat(entries[0]["date"])).days for e in entries]
    n = len(values)
    mx, my = sum(days) / n, sum(values) / n
    denom = sum((x - mx) ** 2 for x in days)
    slope = (sum((x - mx) * (y - my) for x, y in zip(days, values)) / denom
             if denom else 0.0)
    return {"first_half_mean": first, "second_half_mean": second,
            "delta": delta, "direction": direction,
            "slope_per_day": round(slope, 3)}


def sleep_correlation(entries):
    """Pearson r between sleep hours and intensity — personal observation
    only, explicitly not causality and not a clinical reading."""
    pairs = [(e["sleep_hours"], e["intensity"]) for e in entries
             if e["sleep_hours"] is not None]
    if len(pairs) < 3:
        return {"pairs": len(pairs), "pearson_r": None,
                "note": "not enough entries with sleep recorded"}
    xs = [p[0] for p in pairs]
    ys = [p[1] for p in pairs]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in pairs)
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) *
                    sum((y - my) ** 2 for y in ys))
    if den == 0:
        return {"pairs": len(pairs), "pearson_r": None,
                "note": "no variation to compare"}
    return {"pairs": len(pairs), "pearson_r": round(num / den, 3),
            "note": "personal observation only, not causality"}


def streaks(entries):
    """Longest run of consecutive recorded days and the run ending at the
    last recorded date (deterministic, relative to the journal itself)."""
    days = sorted({date.fromisoformat(e["date"]) for e in entries})
    longest = current = 1
    for prev, day in zip(days, days[1:]):
        current = current + 1 if (day - prev).days == 1 else 1
        longest = max(longest, current)
    return {"longest_streak_days": longest, "current_streak_days": current,
            "recorded_days": len(days)}


def analyze(entries):
    entries = validate(entries)
    intensities = [e["intensity"] for e in entries]
    sleeps = [e["sleep_hours"] for e in entries if e["sleep_hours"] is not None]
    highest = max(entries, key=lambda e: e["intensity"])
    lowest = min(entries, key=lambda e: e["intensity"])
    return {
        "agent": "ara1122",
        "reference_date": REFERENCE_DATE,
        "count": len(entries),
        "period": {"start": entries[0]["date"], "end": entries[-1]["date"]},
        "mean_intensity": _mean(intensities),
        "min_intensity": min(intensities),
        "max_intensity": max(intensities),
        "highest_day": {"date": highest["date"], "intensity": highest["intensity"]},
        "lowest_day": {"date": lowest["date"], "intensity": lowest["intensity"]},
        "mean_sleep_hours": _mean(sleeps),
        "weekly": weekly_averages(entries),
        "triggers": _frequency(entries, "triggers"),
        "symptoms": _frequency(entries, "symptoms"),
        "strategies": _frequency(entries, "strategies"),
        "trend": trend(entries),
        "sleep_intensity": sleep_correlation(entries),
        "streaks": streaks(entries),
        "entries": entries,
        "limits": ("Personal self-knowledge journal only: it does not diagnose, "
                   "does not interpret symptoms clinically and does not replace "
                   "a mental-health professional. Intensity is a subjective "
                   "self-declaration."),
    }


# Fictional, fixed demo journal: three full weeks, 2026-11-23 .. 2026-12-13.
_DEMO_ROWS = [
    # intensity, sleep, triggers, symptoms, strategies
    (8, 5.5, ["work deadline", "news"], ["racing heart", "tension"], ["walk"]),
    (7, 6.0, ["work deadline"], ["tension", "restlessness"], ["breathing pause"]),
    (8, 5.0, ["money", "news"], ["stomach knot", "racing heart"], ["journaling"]),
    (6, 6.5, ["traffic"], ["irritability"], ["walk", "limit news"]),
    (7, 6.0, ["work deadline", "caffeine"], ["restlessness"], ["exercise"]),
    (5, 7.0, ["family"], ["tension"], ["call a friend"]),
    (7, 6.0, ["news", "health worry"], ["trouble sleeping"], ["journaling"]),
    (7, 6.0, ["work deadline"], ["tension", "racing heart"], ["breathing pause"]),
    (6, 6.5, ["traffic", "caffeine"], ["restlessness"], ["walk"]),
    (5, 7.0, ["social event"], ["stomach knot"], ["call a friend"]),
    (6, 6.5, ["work deadline"], ["tension"], ["exercise", "limit news"]),
    (5, 7.0, ["money"], ["irritability"], ["journaling"]),
    (4, 7.5, ["family"], ["tension"], ["walk"]),
    (6, 6.5, ["news"], ["trouble sleeping", "restlessness"], ["limit news"]),
    (5, 7.0, ["work deadline"], ["tension"], ["breathing pause", "walk"]),
    (4, 7.5, ["traffic"], ["irritability"], ["exercise"]),
    (5, 7.0, ["health worry"], ["stomach knot"], ["journaling"]),
    (3, 8.0, ["family"], ["tension"], ["call a friend", "walk"]),
    (4, 7.5, ["work deadline", "caffeine"], ["restlessness"], ["limit news"]),
    (3, 8.0, ["social event"], ["tension"], ["breathing pause"]),
    (4, 7.5, ["news"], ["trouble sleeping"], ["journaling", "walk"]),
]


def demo_entries():
    start = date(2026, 11, 23)
    return [{
        "date": (start + timedelta(days=i)).isoformat(),
        "intensity": intensity,
        "sleep_hours": sleep,
        "triggers": list(triggers),
        "symptoms": list(symptoms),
        "strategies": list(strategies),
        "note": "",
    } for i, (intensity, sleep, triggers, symptoms, strategies)
        in enumerate(_DEMO_ROWS)]


def chart_svg(entries):
    """Weekly mean intensity bars + daily dots, generated by the code itself.
    Deterministic byte for byte for the same input."""
    summary = analyze(entries)
    weekly = summary["weekly"]
    entries = summary["entries"]
    width, height = 880, 460
    plot_x, plot_y, plot_w, plot_h = 80, 90, 720, 280
    slot = plot_w / max(len(weekly), 1)
    bar_w = min(slot * 0.52, 120)
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        'role="img" aria-label="Weekly mean self-declared intensity">',
        f'<rect width="{width}" height="{height}" fill="#160b26"/>',
        '<text x="40" y="46" font-family="monospace" font-size="23" '
        'font-weight="700" fill="#f5efff">ARA 1122 — Weekly mean intensity '
        '(self-declared, 0–10)</text>',
    ]
    for level in (0, 5, 10):
        y = plot_y + plot_h - level / 10 * plot_h
        out.append(f'<line x1="{plot_x}" y1="{y:.1f}" x2="{plot_x + plot_w}" '
                   f'y2="{y:.1f}" stroke="#4c2a72" stroke-width="1"/>')
        out.append(f'<text x="{plot_x - 34}" y="{y + 5:.1f}" '
                   f'font-family="monospace" font-size="14" fill="#c9b3ec">{level}</text>')
    for i, week in enumerate(weekly):
        mean = week["mean_intensity"]
        bar_h = mean / 10 * plot_h
        x = plot_x + i * slot + (slot - bar_w) / 2
        y = plot_y + plot_h - bar_h
        out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_w:.1f}" '
                   f'height="{bar_h:.1f}" rx="12" fill="#8b5cf6"/>')
        out.append(f'<text x="{x + bar_w / 2:.1f}" y="{y - 12:.1f}" '
                   'text-anchor="middle" font-family="monospace" font-size="20" '
                   f'font-weight="700" fill="#fbbf24">{mean:.2f}</text>')
        out.append(f'<text x="{x + bar_w / 2:.1f}" y="{plot_y + plot_h + 30}" '
                   'text-anchor="middle" font-family="monospace" font-size="14" '
                   f'fill="#c9b3ec">{escape(week["week_start"])}</text>')
        out.append(f'<text x="{x + bar_w / 2:.1f}" y="{plot_y + plot_h + 52}" '
                   'text-anchor="middle" font-family="monospace" font-size="13" '
                   f'fill="#9d86c4">{week["entries"]} entries</text>')
    # daily dots across the whole period, amber
    first = date.fromisoformat(entries[0]["date"])
    last = date.fromisoformat(entries[-1]["date"])
    span = max((last - first).days, 1)
    points = []
    for e in entries:
        x = plot_x + (date.fromisoformat(e["date"]) - first).days / span * plot_w
        y = plot_y + plot_h - e["intensity"] / 10 * plot_h
        points.append(f"{x:.1f},{y:.1f}")
    out.append(f'<polyline points="{" ".join(points)}" fill="none" '
               'stroke="#fbbf24" stroke-width="3" stroke-linejoin="round"/>')
    for point in points:
        x, y = point.split(",")
        out.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#f59e0b" '
                   'stroke="#160b26" stroke-width="2"/>')
    out.append('<text x="40" y="438" font-family="monospace" font-size="14" '
               'fill="#9d86c4">Personal journal only — no diagnosis, no clinical '
               'reading. Intensity is subjective self-declaration.</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
