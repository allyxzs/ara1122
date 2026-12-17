#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Mirrors the real UI: dark purple/amber dashboard, weekly intensity bars with
an amber daily line, trigger cloud, KPI cards and the crisis notice strip.
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PURPLE = "#8b5cf6"
AMBER = "#f59e0b"
WEEKLY = [6.86, 5.57, 4.0]
DAILY = [8, 7, 8, 6, 7, 5, 7, 7, 6, 5, 6, 5, 4, 6, 5, 4, 5, 3, 4, 3, 4]
TRIGGERS = [("work deadline x7", 30), ("news x5", 26), ("caffeine x3", 21),
            ("family x3", 21), ("traffic x3", 21), ("money x2", 18)]


def font(size, bold=False):
    path = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
            else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def hx(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (20, 8, 38))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)],
               fill=(int(20 + 14 * y / H), int(8 + 6 * y / H), int(38 + 20 * y / H)))
    d.ellipse([-200, -240, 440, 300], fill=hx(PURPLE) + (60,))
    d.ellipse([840, 440, 1380, 920], fill=hx(AMBER) + (42,))
    # top bar + language pills
    d.rounded_rectangle([48, 32, 520, 88], 28, fill=(255, 255, 255, 18),
                        outline=(255, 255, 255, 45))
    d.text((72, 46), "ARA 1122 · Anxiety Diary", font=font(26, True),
           fill=(245, 239, 255))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 32, x + 60, 88], 28,
                            fill=hx(AMBER) if i == 0 else (255, 255, 255, 20))
        d.text((x + 16, 48), lab, font=font(20, True),
               fill=(28, 11, 51) if i == 0 else (233, 213, 255))
    d.text((52, 106), "Weekly intensity · trigger cloud", font=font(30, True),
           fill=(245, 239, 255))
    # crisis strip
    d.rounded_rectangle([48, 152, 1152, 202], 18, fill=hx(AMBER) + (38,),
                        outline=hx(AMBER) + (255,), width=2)
    d.text((70, 165), "Personal journal only — no diagnosis. In crisis: professional "
           "help / emergency (BR: CVV 188)", font=font(19, True),
           fill=(254, 243, 199))
    # hero panel: weekly bars + daily amber line
    d.rounded_rectangle([48, 222, 720, 700], 32, fill=(255, 255, 255, 16),
                        outline=(255, 255, 255, 50), width=2)
    px, py, pw, ph = 110, 280, 560, 250
    for level in (0, 5, 10):
        y = py + ph - level / 10 * ph
        d.line([(px, y), (px + pw, y)], fill=(120, 80, 180, 140), width=1)
        d.text((px - 34, y - 10), str(level), font=font(17), fill=(201, 179, 236))
    slot = pw / 3
    grow = 0.55 + 0.45 * t
    for i, mean in enumerate(WEEKLY):
        bh = mean / 10 * ph * grow
        x = px + i * slot + slot * 0.25
        bw = slot * 0.5
        d.rounded_rectangle([x, py + ph - bh, x + bw, py + ph], 12,
                            fill=hx(PURPLE) + (235,))
        d.text((x + bw / 2 - 30, py + ph - bh - 34), f"{mean:.2f}",
               font=font(24, True), fill=hx("#fbbf24"))
        d.text((x + 6, py + ph + 12), ["2026-11-23", "2026-11-30", "2026-12-07"][i],
               font=font(16), fill=(201, 179, 236))
    pts = [(px + i / (len(DAILY) - 1) * pw, py + ph - v / 10 * ph)
           for i, v in enumerate(DAILY)]
    shown = pts[:max(2, int(len(pts) * (0.25 + 0.75 * t)))]
    d.line(shown, fill=hx("#fbbf24"), width=4, joint="curve")
    for x, y in shown:
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=hx(AMBER),
                  outline=(20, 8, 38), width=2)
    # trigger cloud inside hero bottom
    x, y = 80, 592
    for label, size in TRIGGERS:
        w = int(size * len(label) * 0.58) + 30
        if x + w > 700:
            x, y = 80, y + 52
        hot = size >= 26
        d.rounded_rectangle([x, y, x + w, y + 42], 21,
                            fill=hx(AMBER) + (70,) if hot else hx(PURPLE) + (70,),
                            outline=hx(AMBER) if hot else hx("#a78bfa"), width=2)
        d.text((x + 15, y + 8), label, font=font(size - 4, True),
               fill=(254, 243, 199) if hot else (237, 233, 254))
        x += w + 14
    # side KPI cards
    cards = [("ENTRIES", "21"), ("MEAN INTENSITY", "5.48"), ("DAY STREAK", "21")]
    for i, (lab, val) in enumerate(cards):
        y = 222 + i * 132
        d.rounded_rectangle([748, y, 1152, y + 112], 28,
                            fill=(255, 255, 255, 18), outline=(255, 255, 255, 45))
        d.text((778, y + 18), lab, font=font(19, True), fill=hx("#fbbf24"))
        d.text((778, y + 48), val, font=font(40, True), fill=(255, 255, 255))
    d.rounded_rectangle([748, 618, 1152, 700], 28, fill=(255, 255, 255, 14),
                        outline=(255, 255, 255, 40))
    d.text((778, 634), "SLEEP x INTENSITY r", font=font(18, True), fill=hx("#fbbf24"))
    d.text((778, 660), "-0.992  (observation only)", font=font(21, True),
           fill=(245, 239, 255))
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.85).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
