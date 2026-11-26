#!/usr/bin/env python3
"""Draw 'The World in One Picture' — broadsheet front page for 25 Nov 2026.

Pure PIL vector-style drawing: flat shapes, no generated imagery, so every
letter stays crisp. Canvas 1024x1024, palette paper/ink/red/navy.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 229)
INK = (22, 24, 29)
RED = (179, 49, 42)
NAVY = (36, 66, 92)
GREY = (90, 86, 76)

FONT_DIR = "/usr/share/fonts/truetype/noto/"
SERIF_BLACK = FONT_DIR + "NotoSerif-Black.ttf"
SANS_BLACK = FONT_DIR + "NotoSans-Black.ttf"
SANS_BOLD = FONT_DIR + "NotoSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_tracked(draw, cx, y, text, fnt, fill, tracking=4):
    """Draw text centred on cx with extra letter spacing."""
    widths = [draw.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += w + tracking


def center(draw, cx, y, text, fnt, fill):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)


def rule(draw, x0, x1, y, fill=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_tower_scene(draw, x0, y0, x1, y1):
    """Stylised Riyadh skyline: Kingdom Centre tower, missile trail, burst."""
    draw.rectangle([x0, y0, x1, y1], fill=(226, 219, 200))
    draw.rectangle([x0, y0, x1, y1], outline=INK, width=2)
    # sky
    draw.rectangle([x0, y0, x1, y0 + 118], fill=(214, 226, 232))
    # sun / haze disc, top-left so it stays clear of the missile trail
    draw.ellipse([x0 + 18, y0 + 16, x0 + 62, y0 + 60], fill=(232, 196, 120))
    base = y1 - 14
    # background blocks
    draw.rectangle([x0 + 16, base - 62, x0 + 66, base], fill=NAVY)
    draw.rectangle([x0 + 70, base - 88, x0 + 116, base], fill=(90, 110, 130))
    draw.rectangle([x0 + 250, base - 70, x0 + 296, base], fill=NAVY)
    draw.rectangle([x0 + 300, base - 52, x1 - 16, base], fill=(90, 110, 130))
    # Kingdom Centre tower: tall slab with inverted-arch opening near top
    tx0, tx1 = x0 + 128, x0 + 208
    top = y0 + 26
    draw.rectangle([tx0, top, tx1, base], fill=INK)
    # the tower's signature inverted catenary opening
    draw.polygon([(tx0 + 22, top + 8), (tx1 - 22, top + 8),
                  (tx1 - 40, top + 58), (tx0 + 40, top + 58)], fill=(214, 226, 232))
    draw.line([(tx0 + 22, top + 8), (tx1 - 22, top + 8)], fill=INK, width=2)
    # windows
    for wy in range(top + 72, base - 8, 16):
        draw.line([(tx0 + 8, wy), (tx1 - 8, wy)], fill=(120, 130, 145), width=2)
    # missile trail arcing down to the tower
    draw.line([(x1 - 30, y0 + 16), (tx0 + 62, top + 34)], fill=RED, width=4)
    draw.line([(x1 - 62, y0 + 30), (tx0 + 62, top + 34)], fill=RED, width=2)
    # missile body at the top of the trail
    mx, my = x1 - 30, y0 + 16
    draw.polygon([(mx, my - 5), (mx + 16, my + 2), (mx, my + 9)], fill=RED)
    # explosion burst where the trail meets the tower
    bx, by = tx0 + 62, top + 34
    for ang in range(0, 360, 30):
        import math
        r = 26 if ang % 60 == 0 else 15
        ex = bx + r * math.cos(math.radians(ang))
        ey = by + r * math.sin(math.radians(ang))
        draw.line([(bx, by), (ex, ey)], fill=(232, 120, 30), width=4)
    draw.ellipse([bx - 12, by - 12, bx + 12, by + 12], fill=(232, 120, 30))
    draw.ellipse([bx - 6, by - 6, bx + 6, by + 6], fill=RED)


def icon_tanker(draw, x, y, s):
    """Tanker ship with a spiked naval mine floating clear above it."""
    draw.rectangle([x, y + s * 0.55, x + s, y + s * 0.8], fill=NAVY)
    draw.polygon([(x, y + s * 0.55), (x + s * 0.12, y + s * 0.8),
                  (x + s * 0.88, y + s * 0.8), (x + s, y + s * 0.55)], fill=NAVY)
    draw.rectangle([x + s * 0.18, y + s * 0.30, x + s * 0.42, y + s * 0.55], fill=RED)
    draw.rectangle([x + s * 0.50, y + s * 0.30, x + s * 0.74, y + s * 0.55], fill=RED)
    draw.line([(x + s * 0.60, y + s * 0.30), (x + s * 0.60, y + s * 0.12)], fill=INK, width=3)
    cx, cy, r = x + s * 0.88, y + s * 0.14, s * 0.09
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=INK)
    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)]:
        draw.line([(cx, cy), (cx + dx * r * 1.8, cy + dy * r * 1.8)], fill=INK, width=2)


def icon_court(draw, x, y, s):
    """Courthouse: pediment roof, columns, steps."""
    draw.polygon([(x, y + s * 0.30), (x + s / 2, y), (x + s, y + s * 0.30)], fill=RED)
    for i in range(4):
        cx = x + s * (0.16 + i * 0.23)
        draw.rectangle([cx - 3, y + s * 0.36, cx + 3, y + s * 0.72], fill=INK)
    draw.rectangle([x, y + s * 0.72, x + s, y + s * 0.80], fill=INK)
    draw.rectangle([x + s * 0.06, y + s * 0.84, x + s * 0.94, y + s * 0.92], fill=INK)


def icon_rocket(draw, x, y, s):
    """Rocket launching upward."""
    draw.polygon([(x + s * 0.5, y), (x + s * 0.72, y + s * 0.42),
                  (x + s * 0.5, y + s * 0.34), (x + s * 0.28, y + s * 0.42)], fill=RED)
    draw.rectangle([x + s * 0.38, y + s * 0.34, x + s * 0.62, y + s * 0.68], fill=INK)
    draw.ellipse([x + s * 0.43, y + s * 0.42, x + s * 0.57, y + s * 0.56], fill=PAPER)
    draw.polygon([(x + s * 0.38, y + s * 0.60), (x + s * 0.22, y + s * 0.82),
                  (x + s * 0.38, y + s * 0.74)], fill=RED)
    draw.polygon([(x + s * 0.62, y + s * 0.60), (x + s * 0.78, y + s * 0.82),
                  (x + s * 0.62, y + s * 0.74)], fill=RED)
    draw.polygon([(x + s * 0.44, y + s * 0.68), (x + s * 0.56, y + s * 0.68),
                  (x + s * 0.5, y + s * 0.96)], fill=(232, 120, 30))


def icon_chart(draw, x, y, s):
    """Falling market line with arrowhead."""
    pts = [(x, y + s * 0.18), (x + s * 0.25, y + s * 0.30),
           (x + s * 0.45, y + s * 0.22), (x + s * 0.70, y + s * 0.62),
           (x + s * 0.92, y + s * 0.78)]
    draw.line(pts, fill=RED, width=4, joint="curve")
    ex, ey = pts[-1]
    draw.polygon([(ex, ey), (ex - 14, ey - 2), (ex - 2, ey - 14)], fill=RED)
    draw.line([(x, y + s * 0.92), (x + s, y + s * 0.92)], fill=INK, width=2)


def icon_baseball(draw, x, y, s):
    """Baseball with curved red seams."""
    draw.ellipse([x, y, x + s, y + s], fill=(255, 255, 255), outline=INK, width=3)
    import math
    for side in (-1, 1):
        pts = []
        for t in range(0, 21):
            a = math.radians(-55 + t * 5.5)
            px = x + s * 0.5 + side * s * 0.34 * math.cos(a) * 0.55
            py = y + s * 0.5 + s * 0.42 * math.sin(a)
            pts.append((px, py))
        draw.line(pts, fill=RED, width=3)


ICONS = {
    "tanker": icon_tanker,
    "court": icon_court,
    "rocket": icon_rocket,
    "chart": icon_chart,
    "baseball": icon_baseball,
}

BLOCKS = [
    ("HORMUZ", "MINES HIT TANKERS IN THE STRAIT, IRAN SAYS",
     "Tehran claims tankers and an LNG carrier struck naval mines; the US military disputes the account.",
     "tanker"),
    ("TECH", "HUAWEI CONVICTED IN US FRAUD TRIAL",
     "A US jury finds the telecom giant guilty over its Iran business in a case years in the making.",
     "court"),
    ("SPACE", "SHENZHOU-24 CARRIES PAKISTAN'S FIRST ASTRONAUT",
     "Muhammad Zeeshan Ali becomes the first Pakistani in space as China docks its new crew.",
     "rocket"),
    ("MARKETS", "AI SELL-OFF DEEPENS AS NVIDIA SLIDES",
     "Nasdaq futures fall and chip shares tumble again; US inflation lands in line at 3.8%.",
     "chart"),
    ("SPORT", "SKUBAL SIGNS RECORD $450M METS DEAL",
     "The ace's nine-year contract sets a record for a pitcher as baseball's hot stove heats up.",
     "baseball"),
]

TICKER = ("ALSO TODAY  ·  SpaceX wins FCC approval for one million satellites for orbital "
          "AI data centres  ·  Trump administration set to unveil new tariffs after capacity "
          "probe  ·  Cairo fuel tanker crash kills at least 30")

M = 28  # side margin


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    cx = W // 2

    # --- masthead ---
    draw_tracked(d, cx, 22, "THE WORLD IN ONE PICTURE", font(SANS_BOLD, 20), INK, tracking=6)
    rule(d, M, W - M, 54, width=3)
    rule(d, M, W - M, 59, width=1)

    # --- date block ---
    center(d, cx, 66, "WEDNESDAY", font(SERIF_BLACK, 84), INK)
    center(d, cx, 152, "25 NOVEMBER 2026", font(SERIF_BLACK, 52), INK)
    rule(d, M, W - M, 220, width=3)
    rule(d, M, W - M, 225, width=1)

    # --- lead story ---
    lx0, lx1 = M, 620
    y = 236
    d.text((lx0, y), "MIDDLE EAST", font=font(SANS_BLACK, 20), fill=RED)
    y += 30
    lead_head = "HOUTHIS STRIKE RIYADH TOWER AND SAUDI REFINERY"
    for line in wrap(d, lead_head, font(SERIF_BLACK, 44), lx1 - lx0):
        d.text((lx0, y), line, font=font(SERIF_BLACK, 44), fill=INK)
        y += 51
    y += 4
    lead_deck = "Eleven wounded as missiles hit the kingdom's tallest tower; oil climbs on fears of a widening war."
    for line in wrap(d, lead_deck, font(SANS_BOLD, 21), lx1 - lx0):
        d.text((lx0, y), line, font=font(SANS_BOLD, 21), fill=GREY)
        y += 26

    # lead illustration, right of the text
    draw_tower_scene(d, 648, 236, W - M, 471)

    rule(d, M, W - M, 483, width=2)

    # --- small blocks: row 1 = 3 blocks, row 2 = 2 blocks ---
    def block(x0, x1, y0, kicker, headline, deck, icon, head_size=34, deck_size=17):
        d.text((x0, y0), kicker, font=font(SANS_BLACK, 17), fill=RED)
        ICONS[icon](d, x1 - 46, y0 - 4, 44)
        yy = y0 + 26
        hf = font(SANS_BLACK, head_size)
        for line in wrap(d, headline, hf, x1 - x0):
            d.text((x0, yy), line, font=hf, fill=INK)
            yy += head_size + 5
        yy += 2
        df = font(SANS_BOLD, deck_size)
        for line in wrap(d, deck, df, x1 - x0):
            d.text((x0, yy), line, font=df, fill=GREY)
            yy += deck_size + 5
        return yy

    col_w = (W - 2 * M - 2 * 16) / 3
    xs = [M, M + col_w + 16, M + 2 * (col_w + 16)]
    for i in range(3):
        k, h, dk, ic = BLOCKS[i]
        block(xs[i], xs[i] + col_w, 496, k, h, dk, ic)
        if i < 2:
            d.line([(xs[i] + col_w + 8, 496), (xs[i] + col_w + 8, 750)], fill=(200, 192, 172), width=1)

    rule(d, M, W - M, 762, width=1, fill=(200, 192, 172))

    col2_w = (W - 2 * M - 16) / 2
    for i in range(2):
        k, h, dk, ic = BLOCKS[3 + i]
        block(M + i * (col2_w + 16), M + i * (col2_w + 16) + col2_w, 776, k, h, dk, ic, deck_size=18)
    d.line([(M + col2_w + 8, 776), (M + col2_w + 8, 926)], fill=(200, 192, 172), width=1)

    # --- bottom ticker band ---
    d.rectangle([0, 934, W, H], fill=NAVY)
    tf = font(SANS_BOLD, 18)
    lines = wrap(d, TICKER, tf, W - 2 * 28)
    ty = 946
    for line in lines:
        d.text((28, ty), line, font=tf, fill=(246, 241, 229))
        ty += 23

    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
