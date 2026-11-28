#!/usr/bin/env python3
"""Draw the front page for the news-image-20261127 entry.

One 1024x1024 page that sums up the world news of Friday 27 November 2026,
researched from that day's wire reporting (AP, Reuters, AFP, BBC, NDTV).
The page is data-driven: HEADLINE_BLOCKS describes every story card, and
the painters below lay them out on a newspaper-style grid. Running this
file writes entry.png next to it; the output is deterministic.
"""

import os

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
PAPER_RGB = (247, 243, 233)
CARD_RGB = (255, 253, 247)
CARD_EDGE = (205, 198, 178)
INK_RGB = (26, 26, 32)
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
BOLD = "DejaVuSans-Bold.ttf"
PLAIN = "DejaVuSans.ttf"


def load(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


canvas = Image.new("RGB", (PAGE, PAGE), PAPER_RGB)
pen = ImageDraw.Draw(canvas)


def width_of(text, face):
    return pen.textlength(text, font=face)


def wrapped(text, face, limit):
    out, line = [], ""
    for word in text.split():
        trial = word if not line else line + " " + word
        if width_of(trial, face) <= limit:
            line = trial
        else:
            out.append(line)
            line = word
    if line:
        out.append(line)
    return out


def block(x, y, text, face, step, limit, ink=INK_RGB):
    for row in wrapped(text, face, limit):
        pen.text((x, y), row, font=face, fill=ink)
        y += step
    return y


def panel(x, y, w, h, band_rgb):
    pen.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=CARD_RGB,
                          outline=CARD_EDGE, width=2)
    pen.rounded_rectangle([x, y, x + w, y + 30], radius=10, fill=band_rgb)
    pen.rectangle([x, y + 15, x + w, y + 30], fill=band_rgb)


def band_label(x, y, text, size=15, ink=(255, 255, 255)):
    pen.text((x + 12, y + 5), text, font=load(BOLD, size), fill=ink)


# ---------------------------------------------------------------- masthead
NAVY_RGB = (16, 32, 56)
GOLD_RGB = (198, 154, 46)
pen.rectangle([0, 0, PAGE, 158], fill=NAVY_RGB)
pen.rectangle([0, 158, PAGE, 166], fill=GOLD_RGB)
pen.text((PAGE / 2, 14), "T H E   W O R L D   I N   O N E   D A Y",
         font=load(BOLD, 25), fill=GOLD_RGB, anchor="ma")
date_face = load("DejaVuSerif-Bold.ttf", 63)
while width_of("FRIDAY 27 NOVEMBER 2026", date_face) > 990:
    date_face = load("DejaVuSerif-Bold.ttf", date_face.size - 2)
pen.text((PAGE / 2, 46), "FRIDAY 27 NOVEMBER 2026", font=date_face,
         fill=(255, 255, 255), anchor="ma")
pen.text((PAGE / 2, 122), "One day of world news, summed up in a single picture",
         font=load("DejaVuSerif.ttf", 21), fill=(206, 216, 232), anchor="ma")

# ------------------------------------------------------------- lead story
RED_RGB = (168, 30, 40)
top = 178
pen.rounded_rectangle([24, top, PAGE - 24, top + 218], radius=12,
                      fill=CARD_RGB, outline=CARD_EDGE, width=2)
pen.rounded_rectangle([24, top, PAGE - 24, top + 34], radius=12, fill=RED_RGB)
pen.rectangle([24, top + 17, PAGE - 24, top + 34], fill=RED_RGB)
band_label(24, top + 2, "LEAD STORY  ·  UNITED STATES — SEVERE WEATHER", size=18)
pen.text((44, top + 46), "Thanksgiving storm batters", font=load(BOLD, 41), fill=INK_RGB)
pen.text((44, top + 92), "the US East Coast", font=load(BOLD, 41), fill=INK_RGB)
lead_points = [
    "724,000 homes and businesses left without power",
    "New York postpones its Thanksgiving parade to Saturday",
    "About 400 flights cancelled in the holiday travel rush",
]
cursor = top + 142
for point in lead_points:
    pen.ellipse([46, cursor + 7, 54, cursor + 15], fill=RED_RGB)
    pen.text((62, cursor), point, font=load(PLAIN, 20), fill=INK_RGB)
    cursor += 27
# storm illustration: skyline, lit windows, cloud, lightning bolt
sx, sy = 716, top + 52
pen.rectangle([sx, sy + 108, sx + 252, sy + 150], fill=(38, 48, 66))
for off, tall in [(6, 52), (38, 74), (74, 44), (104, 88), (140, 60), (172, 78), (206, 50)]:
    pen.rectangle([sx + off, sy + 108 - tall, sx + off + 26, sy + 108], fill=(38, 48, 66))
for wx in range(sx + 10, sx + 240, 24):
    for wy in range(sy + 34, sy + 100, 20):
        pen.rectangle([wx, wy, wx + 7, wy + 10], fill=(250, 205, 90))
pen.ellipse([sx + 18, sy - 6, sx + 168, sy + 44], fill=(88, 96, 112))
pen.ellipse([sx + 88, sy - 18, sx + 238, sy + 40], fill=(88, 96, 112))
pen.polygon([(sx + 128, sy + 34), (sx + 102, sy + 84), (sx + 124, sy + 84),
             (sx + 106, sy + 122), (sx + 152, sy + 70), (sx + 130, sy + 70)],
            fill=(250, 190, 30))

# ------------------------------------------------------------- story cards
WIDE_W = 480
WIDE_H = 238
NARROW_W = 314
ROW3_H = 186
ROW4_H = 122

WIDE_BLOCKS = [
    {
        "x": 24, "y": 412, "band": (29, 78, 137),
        "label": "EUROPE — WAR IN UKRAINE",
        "head": "Russia pounds Ukraine's power grid",
        "body": "Russian strikes kill five and cut power nationwide. Zelenskyy warns "
                "a major attack on the grid is imminent and urges Washington to press "
                "Putin. Trump says Putin wants a deal — and invites him to the G20 in Miami.",
    },
    {
        "x": 520, "y": 412, "band": (196, 96, 16),
        "label": "MIDDLE EAST — GULF / ENERGY",
        "head": "Tensions flare at the Strait of Hormuz",
        "body": "US forces disable a ship running the Iran blockade in the Gulf of "
                "Oman; Tehran reports explosions on three tankers in the strait. In "
                "Kuwait, a drone strike kills two Italian technicians — Iran denies blame.",
    },
]

ROW3_BLOCKS = [
    {
        "x": 24, "band": (10, 110, 105), "label": "EUROPE — EU / ECONOMY",
        "head": "EU summit ends deadlocked",
        "body": "Leaders fail to agree the EU budget or a €49bn Ukraine loan; "
                "Hernández de Cos picked as next ECB chief.",
    },
    {
        "x": 354, "band": (94, 52, 140), "label": "AFRICA — HEALTH",
        "head": "Congo Ebola passes 12,000 cases",
        "body": "Nearly 6,000 dead in DR Congo's east, where fighting disrupts "
                "aid and containment teams.",
    },
    {
        "x": 684, "band": (168, 30, 40), "label": "EUROPE — SPAIN",
        "head": "Spain votes Sunday; 8 die at sea",
        "body": "A snap election amid a housing crisis. Off the Canaries, eight "
                "migrants are found dead on a boat as arrivals hit a record.",
    },
]

ROW4_BLOCKS = [
    {
        "x": 24, "band": (16, 32, 56), "label": "ASIA — NORTH KOREA",
        "head": "Kim orders nuclear expansion",
        "body": "A bigger nuclear arsenal — and a halt to missile aid for Russia.",
    },
    {
        "x": 354, "band": (10, 110, 105), "label": "AMERICAS",
        "head": "Colombia siege ends; all freed",
        "body": "All hostages freed after a 16-hour supermarket siege.",
    },
    {
        "x": 684, "band": (198, 154, 46), "label": "BUSINESS & TECH",
        "head": "Wall St's best week since April",
        "body": "S&P 500 +1.6% on Black Friday; Air Force cloud hacked.",
    },
]

for spec in WIDE_BLOCKS:
    panel(spec["x"], spec["y"], WIDE_W, WIDE_H, spec["band"])
    band_label(spec["x"], spec["y"], spec["label"], size=17)
    end = block(spec["x"] + 14, spec["y"] + 40, spec["head"], load(BOLD, 28), 32, WIDE_W - 28)
    block(spec["x"] + 14, end + 4, spec["body"], load(PLAIN, 19), 25, WIDE_W - 28)

for spec in ROW3_BLOCKS:
    panel(spec["x"], 662, NARROW_W, ROW3_H, spec["band"])
    band_label(spec["x"], 662, spec["label"])
    end = block(spec["x"] + 12, 700, spec["head"], load(BOLD, 24), 28, NARROW_W - 24)
    block(spec["x"] + 12, end + 3, spec["body"], load(PLAIN, 18), 22, NARROW_W - 24)

for spec in ROW4_BLOCKS:
    panel(spec["x"], 864, NARROW_W, ROW4_H, spec["band"])
    label_ink = (30, 26, 10) if spec["band"] == GOLD_RGB else (255, 255, 255)
    band_label(spec["x"], 864, spec["label"], ink=label_ink)
    end = block(spec["x"] + 12, 898, spec["head"], load(BOLD, 22), 25, NARROW_W - 24)
    block(spec["x"] + 12, end + 2, spec["body"], load(PLAIN, 16), 18, NARROW_W - 24)

pen.text((24, 994),
         "ALSO FRIDAY:  Canada's top court upholds Quebec's religious-symbols law  ·  "
         "UK pensions sites hit by a cyber incident",
         font=load(PLAIN, 15), fill=(60, 60, 66))

target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
canvas.save(target, optimize=True)
print("wrote", target, os.path.getsize(target), "bytes")
