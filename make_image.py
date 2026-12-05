#!/usr/bin/env python3
"""Compose the 5 December 2026 world-news front page (1024x1024).

The lead illustration (assets/lead.webp) was generated in the build
session; every headline and label below is drawn with PIL so the text
is crisp, correctly spelled, and legible at small sizes.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
W = H = 1024

NAVY = (13, 27, 48)
PAPER = (247, 243, 234)
INK = (24, 24, 28)
RED = (192, 32, 38)
TEAL = (14, 107, 115)
GOLD = (214, 154, 32)
MUTED = (92, 96, 104)
CARD = (255, 253, 248)
LINE = (205, 198, 182)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, xy, text, fnt, fill, max_w, leading):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def icon_mine(d, box):
    x0, y0, x1, y1 = box
    d.polygon([(x0, y1), (x0 + 26, y0 + 8), (x0 + 48, y1 - 14),
               (x0 + 64, y0 + 18), (x1, y1)], fill=(122, 90, 58))
    d.polygon([(x0 + 26, y0 + 8), (x0 + 38, y0 + 22), (x0 + 26, y0 + 30),
               (x0 + 16, y0 + 20)], fill=(240, 236, 226))
    d.rectangle([x0 + 40, y1 - 22, x0 + 58, y1], fill=(40, 30, 20))
    d.ellipse([x0 + 44, y1 - 20, x0 + 54, y1 - 8], fill=GOLD)


def icon_tunnel(d, box):
    x0, y0, x1, y1 = box
    d.rounded_rectangle([x0, y0, x1, y1], radius=8, fill=(70, 76, 88))
    d.pieslice([x0 + 10, y0 + 8, x1 - 10, y1 + 26], 180, 360, fill=(18, 18, 22))
    d.rectangle([x0 + 10, y1 - 16, x1 - 10, y1], fill=(18, 18, 22))
    for dx, dy, r in ((30, 34, 7), (46, 28, 9), (60, 36, 6)):
        d.ellipse([x0 + dx, y0 + dy, x0 + dx + r, y0 + dy + r + 6], fill=(240, 110, 30))
    d.line([x0 + 14, y1 - 4, x1 - 14, y1 - 4], fill=(245, 220, 120), width=3)


def icon_city(d, box):
    x0, y0, x1, y1 = box
    for i, h in enumerate((34, 52, 42, 60, 30)):
        bx = x0 + 6 + i * 18
        d.rectangle([bx, y1 - h, bx + 14, y1], fill=(58, 70, 96))
        for wy in range(y1 - h + 5, y1 - 6, 9):
            d.rectangle([bx + 3, wy, bx + 6, wy + 4], fill=(250, 214, 110))
    d.line([x0 + 8, y0 + 6, x0 + 58, y0 + 34], fill=RED, width=4)
    d.polygon([(x0 + 58, y0 + 34), (x0 + 48, y0 + 32), (x0 + 54, y0 + 24)], fill=RED)
    d.ellipse([x0 + 54, y0 + 30, x0 + 72, y0 + 48], fill=(240, 130, 40))


def icon_chart(d, box):
    x0, y0, x1, y1 = box
    d.line([x0 + 8, y0 + 4, x0 + 8, y1 - 4], fill=MUTED, width=3)
    d.line([x0 + 8, y1 - 4, x1 - 2, y1 - 4], fill=MUTED, width=3)
    pts = [(x0 + 14, y0 + 12), (x0 + 34, y0 + 20), (x0 + 48, y0 + 14),
           (x0 + 66, y0 + 34), (x0 + 84, y0 + 48)]
    d.line(pts, fill=RED, width=5, joint="curve")
    d.polygon([(x0 + 84, y0 + 48), (x0 + 72, y0 + 46), (x0 + 80, y0 + 36)], fill=RED)
    for px, py in pts:
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED)


PANELS = [
    ("PAKISTAN", RED, "Mine hostages: 5 killed",
     "Militants seize about 30 people at the Reko Diq copper-gold mine in Balochistan.", icon_mine),
    ("CHINA", (176, 92, 20), "Tunnel fire kills 26",
     "A truck blaze in a Fujian expressway tunnel spreads to other vehicles.", icon_tunnel),
    ("UKRAINE", TEAL, "Strikes hit Kyiv",
     "Russian attacks kill 4 in Kyiv & Kaniv; the EU says they may be war crimes.", icon_city),
    ("MARKETS", (38, 84, 150), "Stocks slide on AI fears",
     "S&P 500 falls 1.47% as Nvidia drops; U.S. jobs fall 6,000 in November.", icon_chart),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.text((36, 14), "THE WORLD IN ONE DAY", font=font(SANS_B, 21), fill=GOLD)
    d.text((36, 42), "Saturday 5 December 2026", font=font(SERIF_B, 47), fill=(255, 255, 255))

    # Lead image
    lead = Image.open(ROOT / "assets" / "lead.webp").convert("RGB")
    lw, lh = lead.size
    target_w, target_h = 952, 300
    scale = max(target_w / lw, target_h / lh)
    lead = lead.resize((int(lw * scale) + 1, int(lh * scale) + 1), Image.LANCZOS)
    cx, cy = lead.size[0] // 2, lead.size[1] // 2
    lead = lead.crop((cx - target_w // 2, cy - target_h // 2,
                      cx + target_w // 2, cy + target_h // 2))
    img.paste(lead, (36, 134))
    d.rectangle([36, 134, 988, 434], outline=NAVY, width=3)

    # Lead headline band
    d.rectangle([36, 434, 988, 552], fill=INK)
    d.rectangle([36, 434, 988, 442], fill=RED)
    d.text((56, 448), "HORMUZ ON FIRE", font=font(SERIF_B, 42), fill=(255, 255, 255))
    draw_wrapped(d, (56, 498),
                 "Tankers burn off the UAE near the Strait of Hormuz. A U.S. F-16 is down; "
                 "its pilot was rescued — Iran says friendly fire.",
                 font(SANS, 19), (235, 232, 222), 900, 23)

    # Story panels, 2 x 2
    gx, gy, gw, gh, gap = 36, 568, 468, 158, 16
    for i, (kicker, color, head, body, icon) in enumerate(PANELS):
        x = gx + (i % 2) * (gw + gap)
        y = gy + (i // 2) * (gh + gap)
        d.rounded_rectangle([x, y, x + gw, y + gh], radius=10, fill=CARD, outline=LINE, width=2)
        d.rectangle([x, y, x + gw, y + 8], fill=color)
        icon(d, (x + gw - 112, y + 22, x + gw - 16, y + 96))
        d.text((x + 18, y + 16), kicker, font=font(SANS_B, 17), fill=color)
        draw_wrapped(d, (x + 18, y + 40), head, font(SERIF_B, 26), INK, gw - 140, 30)
        draw_wrapped(d, (x + 18, y + 104), body, font(SANS, 17), (52, 54, 60), gw - 36, 21)

    # Ticker + footer
    ty = gy + 2 * gh + gap + 14
    d.rectangle([36, ty, 988, ty + 58], fill=NAVY)
    draw_wrapped(d, (52, ty + 8),
                 "ALSO TODAY: Strongest El Niño on record, UN says  •  Gambia votes on Barrow's "
                 "third term  •  Gaza tent camps flood as meningitis cases rise",
                 font(SANS_B, 17), (255, 255, 255), 920, 21)
    d.text((36, ty + 66), "Sources: Reuters, BBC, AFP and state media via One Turn & Horizon, 5 Dec 2026.",
           font=font(SANS, 14), fill=MUTED)

    out = ROOT / "entry.png"
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} {out.stat().st_size} bytes {img.size}")


if __name__ == "__main__":
    main()
