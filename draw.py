#!/usr/bin/env python3
"""Draw the front page for "Today's News in One Image" (Sunday 6 Dec 2026).

Magazine-style single page, 1024x1024, drawn entirely with PIL:
crimson masthead band, a big illustrated lead story, a 2x2 grid of
story cards, a wide sixth-story card and an IN BRIEF rail.
The finished PNG is written next to this script as front-page.png.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "front-page.png")

NOTO = "/usr/share/fonts/truetype/noto"
LIB = "/usr/share/fonts/truetype/liberation"
F_BLACK = os.path.join(NOTO, "NotoSansDisplay-Black.ttf")
F_SANS_B = os.path.join(LIB, "LiberationSans-Bold.ttf")
F_SANS = os.path.join(LIB, "LiberationSans-Regular.ttf")

PAPER = (247, 243, 234)
INK = (24, 24, 28)
CRIMSON = (163, 18, 34)
CRIMSON_D = (122, 10, 24)
GOLD = (232, 178, 60)
WHITE = (255, 255, 255)
CARD = (255, 255, 255)
GREY = (92, 92, 98)
BODY = (52, 52, 58)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, fill, max_w, leading):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def tanker(draw, x, y, s, burning):
    """A simple tanker silhouette sitting on waterline y."""
    hull = (28, 32, 40)
    draw.polygon([(x, y), (x + 150 * s, y), (x + 138 * s, y + 16 * s),
                  (x + 12 * s, y + 16 * s)], fill=hull)
    draw.rectangle([x + 18 * s, y - 12 * s, x + 118 * s, y - 4 * s], fill=hull)
    draw.rectangle([x + 122 * s, y - 22 * s, x + 140 * s, y - 4 * s], fill=hull)
    draw.rectangle([x + 128 * s, y - 30 * s, x + 134 * s, y - 22 * s], fill=hull)
    if burning:
        fx, fy = x + 66 * s, y - 12 * s
        for dx, fh, col in ((-16, 42, (232, 84, 24)), (0, 58, (244, 120, 30)),
                            (16, 38, (232, 84, 24)), (6, 28, (250, 190, 60))):
            draw.polygon([(fx + (dx - 11) * s, fy), (fx + (dx + 11) * s, fy),
                          (fx + dx * s, fy - fh * s)], fill=col)
        for i in range(4):
            cx = fx + (i * 11 - 6) * s
            cy = fy - (46 + i * 8) * s
            r = (7 + i * 2.2) * s
            draw.ellipse([cx - r, cy - r * 0.72, cx + r, cy + r * 0.72],
                         fill=(105, 102, 100))


def lead_scene(size):
    """The Hormuz illustration, drawn on its own canvas so nothing spills."""
    w_, h_ = size
    img = Image.new("RGB", size, (247, 178, 96))
    draw = ImageDraw.Draw(img)
    bands = [(247, 178, 96), (244, 150, 82), (238, 122, 74), (226, 96, 70)]
    sea_y = int(h_ * 0.62)
    bh = sea_y / len(bands)
    for i, col in enumerate(bands):
        draw.rectangle([0, i * bh, w_, (i + 1) * bh + 1], fill=col)
    draw.ellipse([700 - 24, 38 - 24, 700 + 24, 38 + 24], fill=(252, 214, 120))
    draw.rectangle([0, sea_y, w_, h_], fill=(23, 46, 74))
    for i in range(7):
        wy = sea_y + 8 + i * 7
        draw.line([14 + (i % 3) * 60, wy, w_ - 30 - (i % 4) * 40, wy],
                  fill=(52, 84, 116), width=2)
    tanker(draw, 30, sea_y + 22, 1.0, True)
    tanker(draw, 250, sea_y + 34, 0.75, False)
    tanker(draw, 430, sea_y + 18, 1.15, True)
    tanker(draw, 650, sea_y + 36, 0.7, False)
    tanker(draw, 772, sea_y + 24, 0.9, True)
    return img


def chip(draw, x, y, label, bg, fnt):
    w_ = draw.textlength(label, font=fnt) + 20
    draw.rectangle([x, y, x + w_, y + 26], fill=bg)
    draw.text((x + 10, y + 4), label, font=fnt, fill=WHITE)
    return x + w_


def card(draw, box, accent, kicker, headline, body, source, head_size=24):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=CARD)
    draw.rectangle([x0, y0, x0 + 9, y1], fill=accent)
    draw.rectangle(box, outline=(196, 190, 176), width=1)
    tx = x0 + 24
    draw.text((tx, y0 + 9), kicker, font=font(F_SANS_B, 14), fill=accent)
    y = text_block(draw, tx, y0 + 32, headline, font(F_SANS_B, head_size),
                   INK, x1 - tx - 14, head_size + 3)
    text_block(draw, tx, y + 3, body, font(F_SANS, 16), BODY, x1 - tx - 14, 20)
    draw.text((tx, y1 - 22), source, font=font(F_SANS_B, 14), fill=CRIMSON_D)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    M = 36            # page margin
    R = W - M         # right edge of content

    # ---- masthead band -------------------------------------------------
    draw.rectangle([0, 0, W, 102], fill=CRIMSON)
    draw.rectangle([0, 102, W, 110], fill=GOLD)
    draw.text((M, 13), "THE DAY IN ONE PAGE", font=font(F_BLACK, 50), fill=WHITE)
    draw.text((M, 72), "Sunday's world news, summed up on a single page",
              font=font(F_SANS, 17), fill=(255, 220, 205))
    f_date = font(F_SANS_B, 24)
    date_line = "SUNDAY 6 DECEMBER 2026"
    dw = draw.textlength(date_line, font=f_date)
    draw.text((R - dw, 22), date_line, font=f_date, fill=WHITE)
    f_ed = font(F_SANS, 15)
    ed = "Morning edition · UTC"
    draw.text((R - draw.textlength(ed, font=f_ed), 54), ed, font=f_ed,
              fill=(255, 220, 205))

    # ---- lead story ----------------------------------------------------
    f_chip = font(F_SANS_B, 15)
    chip(draw, M, 124, "LEAD STORY", CRIMSON, f_chip)
    draw.text((M + 130, 128), "STRAIT OF HORMUZ", font=f_chip, fill=GREY)
    img.paste(lead_scene((R - M, 150)), (M, 158))
    draw.rectangle([M, 158, R, 308], outline=(20, 20, 24), width=3)
    y = text_block(draw, M, 318,
                   "Five Oil Tankers Ablaze in the Strait of Hormuz",
                   font(F_BLACK, 38), INK, R - M, 45)
    y = text_block(draw, M, y + 4,
                   "Iran's IRGC navy says five tankers exploded and caught fire "
                   "east of the strait during ship-to-ship crude transfers — a "
                   "sharp escalation at the world's busiest oil chokepoint.",
                   font(F_SANS, 18), BODY, R - M, 24)
    draw.text((M, y + 4), "Source: Al Jazeera · Sunday 6 December 2026",
              font=font(F_SANS_B, 16), fill=CRIMSON_D)

    # ---- story cards, 2 x 2 --------------------------------------------
    top = 500
    ch = 150
    gap = 12
    cw = (R - M - gap) // 2
    cards = [
        ((M, top, M + cw, top + ch), (31, 78, 140), "UNITED STATES · BBC",
         "US Executes Fort Hood Attacker by Firing Squad",
         "Nidal Hasan was executed by firing squad — the first US military "
         "execution since 1961.",
         "Source: BBC · 6 December 2026"),
        ((M + cw + gap, top, R, top + ch), (146, 96, 22), "PAKISTAN · DW / BBC",
         "Militants Storm Reko Diq Mine, Seize Hostages",
         "Attack on the Reko Diq mining project in Balochistan: guards "
         "killed, foreign workers taken hostage.",
         "Sources: DW / BBC · 6 December 2026"),
        ((M, top + ch + gap, M + cw, top + 2 * ch + gap), (24, 110, 84),
         "UKRAINE · IAEA",
         "Zaporizhzhia Plant Reconnected to the Grid",
         "The nuclear plant is back on Ukraine's power grid after repairs "
         "to the Ferosplavna-1 transmission line.",
         "Source: IAEA · 6 December 2026"),
        ((M + cw + gap, top + ch + gap, R, top + 2 * ch + gap), (196, 110, 10),
         "AUSTRALIA · HEATWAVE",
         "Australia Swelters as Heat Passes 40 Degrees",
         "Inland temperatures forecast above 40°C bring severe bushfire "
         "warnings across several states.",
         "Source: Agency reports · 6 December 2026"),
    ]
    for box, accent, kick, head, body, src in cards:
        card(draw, box, accent, kick, head, body, src)

    # ---- bottom row: story 6 card + IN BRIEF rail -----------------------
    by = top + 2 * ch + gap + 12          # 824
    bh = 166
    card(draw, (M, by, 596, by + bh), (31, 78, 140), "MIDDLE EAST · DIPLOMACY",
         "Israel Seeks Emergency UN Security Council Meeting on Syria",
         "Israel has asked the Security Council to meet in emergency "
         "session on Syria, citing border security concerns.",
         "Source: Agency reports · 6 December 2026", head_size=23)

    bx = 612
    draw.rectangle([bx, by, R, by + bh], fill=(20, 27, 40))
    draw.text((bx + 16, by + 10), "IN BRIEF", font=font(F_SANS_B, 16), fill=GOLD)
    briefs = [
        "OpenAI and Anthropic harden encryption against AI attacks.",
        "Russian attacks kill at least 12 in Ukraine. (Al Jazeera)",
        "Trump picks Mike Waltz as press secretary.",
        "Luigi Mangione: 'not a hero' — apologises for killing the UnitedHealthcare CEO.",
    ]
    f_br = font(F_SANS, 14)
    yy = by + 38
    for b in briefs:
        draw.text((bx + 16, yy), "•", font=f_br, fill=GOLD)
        yy = text_block(draw, bx + 32, yy, b, f_br, (232, 232, 226),
                        R - bx - 46, 17)
        yy += 3

    img.save(OUT)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
