#!/usr/bin/env python3
"""Draw the Dec 6, 2026 world-news front page (make.fun news-image-20261206).

Writes entry.png (1024x1024) next to this file. Pillow only, no network.
Run: python3 render.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (24, 24, 28)
RED = (178, 34, 34)
DARKRED = (139, 0, 0)
NAVY = (18, 38, 66)
STEEL = (70, 90, 110)
GOLD = (201, 138, 24)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, max_w, leading, color=INK):
    x, y = xy
    for ln in wrap(draw, text, fnt, max_w):
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def card(draw, box, title, body, title_size=21, body_size=16, accent=RED):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=6, fill=(255, 255, 255),
                           outline=(190, 180, 160), width=2)
    draw.rectangle([x0, y0, x0 + 6, y1], fill=accent)
    y = y0 + 12
    y = para(draw, (x0 + 18, y), title, font(SANS_B, title_size),
             x1 - x0 - 32, title_size + 6)
    para(draw, (x0 + 18, y + 4), body, font(SANS, body_size),
         x1 - x0 - 32, body_size + 5)


def draw_lead_scene(draw):
    """Night sea in the Strait of Hormuz: tankers burning under a dark sky."""
    x0, y0, x1, y1 = 36, 152, 608, 372
    # sky
    for i in range(y1 - y0):
        t = i / max(1, (y1 - y0))
        r = int(16 + 30 * t); g = int(26 + 34 * t); b = int(48 + 44 * t)
        draw.line([(x0, y0 + i), (x1, y0 + i)], fill=(r, g, b))
    # stars
    import random
    rnd = random.Random(1206)
    for _ in range(40):
        sx = rnd.randint(x0 + 6, x1 - 6); sy = rnd.randint(y0 + 6, y0 + 70)
        draw.ellipse([sx, sy, sx + 2, sy + 2], fill=(230, 230, 200))
    # moon
    draw.ellipse([x1 - 78, y0 + 16, x1 - 38, y0 + 56], fill=(235, 228, 190))
    # sea
    draw.rectangle([x0, y0 + 140, x1, y1], fill=(14, 42, 68))
    for yy in range(y0 + 148, y1, 14):
        draw.line([(x0 + 8, yy), (x1 - 8, yy)], fill=(28, 66, 96), width=2)
    # glow on the water, under the ships
    draw.ellipse([x0 + 110, y1 - 30, x0 + 500, y1 - 4], fill=(200, 90, 10))
    # tanker hulls + flames (hull tops sit on the water, inside the scene)
    ships = [(30, 168), (170, 178), (310, 164), (450, 176)]
    for sx, sy in ships:
        draw.rectangle([x0 + sx, y0 + sy, x0 + sx + 100, y0 + sy + 24],
                       fill=(30, 30, 34))
        draw.rectangle([x0 + sx + 12, y0 + sy - 16, x0 + sx + 30, y0 + sy],
                       fill=(44, 44, 48))
        # flame tongues
        for fx, fh, col in [(sx + 18, 60, (255, 120, 0)),
                            (sx + 42, 84, (255, 170, 20)),
                            (sx + 66, 52, (255, 90, 0))]:
            draw.polygon([(x0 + fx, y0 + sy - 12),
                          (x0 + fx + 11, y0 + sy - 12 - fh),
                          (x0 + fx + 24, y0 + sy - 12)], fill=col)
        draw.ellipse([x0 + sx + 28, y0 + sy - 108, x0 + sx + 58, y0 + sy - 78],
                     fill=(255, 200, 60))
    # smoke columns
    for sx in (70, 220, 360, 500):
        for k, (dx, dy, s) in enumerate([(0, 0, 44), (14, -32, 54), (-8, -62, 62)]):
            draw.ellipse([x0 + sx + dx - s // 2, y0 + 84 + dy - s // 2,
                          x0 + sx + dx + s // 2, y0 + 84 + dy + s // 2],
                         fill=(90, 88, 84))
    draw.rectangle([x0, y0, x1, y1], outline=(120, 110, 90), width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # outer border
    d.rectangle([8, 8, W - 9, H - 9], outline=(60, 50, 40), width=3)

    # --- top date strip ---
    d.rectangle([8, 8, W - 9, 46], fill=RED)
    d.text((W // 2, 27), "WORLD NEWS  •  SUNDAY, DECEMBER 6, 2026",
           font=font(SANS_B, 24), fill=(255, 255, 255), anchor="mm")

    # --- masthead ---
    d.text((W // 2, 92), "THE WORLD TODAY",
           font=font(SERIF, 62), fill=INK, anchor="mm")
    d.text((W // 2, 132), "Sunday, December 6, 2026  —  the day's world news in one picture",
           font=font(SERIF_R, 21), fill=(70, 60, 50), anchor="mm")
    d.line([(24, 148), (W - 24, 148)], fill=INK, width=2)

    # --- lead scene + headline ---
    draw_lead_scene(d)
    y = 388
    y = para(d, (36, y), "FIRE IN THE STRAIT",
             font(SANS_B, 40), 572, 46, color=DARKRED)
    y = para(d, (36, y + 2),
             "Five oil tankers catch fire and explode in the Strait of Hormuz "
             "while transferring crude between vessels, Iran's Revolutionary "
             "Guard navy says — the day's most-reported story.",
             font(SANS, 19), 572, 25)
    d.line([(24, 566), (W - 24, 566)], fill=(150, 140, 120), width=1)

    # --- right column: two cards beside the lead ---
    card(d, (636, 152, 1000, 350),
         "FORT HOOD EXECUTION",
         "Nidal Hasan is executed by firing squad at Fort Hood, Texas — the "
         "first US military execution since 1961. 55 victims and family "
         "members witness it.",
         title_size=20, body_size=16)
    card(d, (636, 364, 1000, 562),
         "MINE ATTACK IN PAKISTAN",
         "Militants storm the Reko Diq copper-gold mine in Balochistan. Eight "
         "hostages are killed — an Australian, two South Africans and five "
         "Pakistanis. All seven attackers are also killed. India denies any link.",
         title_size=20, body_size=16)

    # --- middle row: three cards ---
    card(d, (24, 580, 340, 758),
         "F-16 CRASH PROBE",
         "The US military is investigating the Dec 4 F-16 crash near the "
         "Strait of Hormuz as a possible friendly-fire incident. The pilot "
         "was rescued by a US drone boat.",
         title_size=19, body_size=15, accent=NAVY)
    card(d, (352, 580, 668, 758),
         "ISRAEL CALLS UN MEETING",
         "Israel asks the UN Security Council for an emergency meeting on "
         "Syria as tensions rise across the region.",
         title_size=19, body_size=15, accent=NAVY)
    card(d, (680, 580, 1000, 758),
         "ZAPORIZHZHIA BACK ON GRID",
         "Europe's largest nuclear plant is reconnected to the grid after "
         "repairs, the IAEA confirms.",
         title_size=19, body_size=15, accent=NAVY)

    # --- bottom row: three cards ---
    card(d, (24, 772, 340, 916),
         "BITCOIN BELOW $42,000",
         "Bitcoin falls below $42,000 for the first time in three years.",
         title_size=19, body_size=15, accent=GOLD)
    card(d, (352, 772, 668, 916),
         "CHIPS AND TARIFFS",
         "TSMC breaks ground on its fifth Arizona chip fab, with Trump "
         "attending. Trump warns firms not building in the US could face "
         "300% tariffs.",
         title_size=19, body_size=15, accent=GOLD)
    card(d, (680, 772, 1000, 916),
         "AUSTRALIA BURNS",
         "Australia warns of severe bushfire risk as a heatwave pushes "
         "temperatures past 40°C.",
         title_size=19, body_size=15, accent=GOLD)

    # --- also-today strip ---
    d.rectangle([24, 930, 1000, 986], fill=NAVY)
    para(d, (40, 938),
         "ALSO TODAY:  A small plane drops mashed potatoes and pro-freedom "
         "leaflets over Havana — Cuba's president denounces it  •  China "
         "tests a satellite weapon against a missile in an unprecedented "
         "space test  •  Nvidia delays its filing; the Senate grills its chief",
         font(SANS, 14), 940, 19, color=(255, 255, 255))

    # --- footer with the date again ---
    d.text((W // 2, 1004), "Sunday, December 6, 2026  •  All events happened or were first reported on Dec 6, 2026",
           font=font(SANS, 14), fill=(90, 80, 66), anchor="mm")

    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT}: {os.path.getsize(OUT)} bytes, {img.size}")


if __name__ == "__main__":
    main()
