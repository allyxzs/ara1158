#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Reflects the real UI: dark premium background, mint-green accent and the
support-task timeline hero (one lane per person, amber = overdue pending).
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
MINT = (52, 211, 153)
MINT_L = (110, 231, 183)
AMBER = (251, 191, 36)
LANES = [("Ana", [(-3, AMBER), (-2, MINT), (3, MINT_L)]),
         ("Bruno", [(-1, AMBER), (0, MINT), (2, MINT_L)]),
         ("Carla", [(0, MINT_L), (5, MINT)]),
         ("Diego", [(1, MINT), (1, MINT_L)])]


def font(size, bold=False):
    p = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
         else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (3, 18, 12))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(3 + int(6 * y / H), 18 + int(16 * y / H), 12 + int(12 * y / H)))
    d.ellipse([-200, -240, 440, 300], fill=MINT + (52,))
    d.ellipse([840, 430, 1380, 920], fill=MINT_L + (40,))
    d.rounded_rectangle([48, 36, 620, 92], 28, fill=(255, 255, 255, 18), outline=MINT_L + (110,))
    d.text((72, 50), "ARA 1158 · Child Support Network", font=font(25, True), fill=(236, 253, 245))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 36, x + 60, 92], 28, fill=MINT if i == 0 else (255, 255, 255, 20))
        d.text((x + 16, 52), lab, font=font(20, True), fill=(2, 44, 34) if i == 0 else (220, 245, 235))
    d.text((52, 118), "Support timeline · one lane per person", font=font(30, True), fill=(240, 253, 248))
    # timeline hero panel
    d.rounded_rectangle([48, 180, 800, 690], 32, fill=(255, 255, 255, 16), outline=MINT_L + (90,), width=2)
    x0, x1, lo, hi = 190, 740, -3, 5
    def X(due):
        return x0 + (due - lo) / (hi - lo) * (x1 - x0)
    today_x = X(0)
    for yy in range(220, 640, 14):
        d.line([(today_x, yy), (today_x, yy + 7)], fill=(167, 243, 208, 200), width=3)
    d.text((today_x - 26, 196), "today", font=font(18, True), fill=(167, 243, 208))
    for i, (name, nodes) in enumerate(LANES):
        y = 280 + i * 104
        d.text((84, y - 14), name, font=font(22, True), fill=(209, 250, 229))
        d.rounded_rectangle([x0, y - 4, x1, y + 4], 4, fill=(6, 95, 70, 230))
        d.line([(x0, y), (x1, y)], fill=MINT + (170,), width=4)
        for j, (due, col) in enumerate(nodes):
            cx = X(due) + (14 if name == "Diego" and j == 1 else 0)
            r = 17 + int(3 * math.sin(t * 6.28 + i + j))
            d.ellipse([cx - r, y - r, cx + r, y + r], fill=col, outline=(255, 255, 255), width=3)
            if not (name == "Diego" and j == 1):
                d.text((cx - 16, y - 48), f"{due:+d}d", font=font(16, True), fill=(167, 243, 208))
    # side KPI cards
    cards = [("COVERAGE", "40.0%"), ("OVERDUE PENDING", "2"), ("MOST LOADED", "Bruno 4.0 h")]
    for i, (lab, val) in enumerate(cards):
        y = 180 + i * 132
        d.rounded_rectangle([832, y, 1152, y + 112], 28, fill=(255, 255, 255, 18), outline=MINT_L + (80,))
        d.text((860, y + 18), lab, font=font(18, True), fill=MINT_L)
        d.text((860, y + 48), val, font=font(36, True), fill=(255, 255, 255))
    # pending load bars
    y = 592
    d.text((832, y - 6), "Pending load", font=font(19, True), fill=MINT_L)
    for i, (name, h) in enumerate([("Ana", 3.5), ("Bruno", 4.0), ("Carla", 1.0), ("Diego", 1.0)]):
        yy = y + 28 + i * 20
        d.text((832, yy - 3), name, font=font(14), fill=(209, 250, 229))
        d.rounded_rectangle([900, yy, 900 + int(200 * h / 4 * (0.9 + 0.1 * t)), yy + 12], 6, fill=MINT)
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.35).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
