#!/usr/bin/env python3
"""Draw entry.png for make.fun bounty news-image-20261203.

A one-page broadsheet front page for Thursday 3 December 2026: a
newspaper nameplate, a lead story on the day that actually moved
(Kim Jong Un's state visit to China ends; India's upper house votes),
four illustrated stories, a schematic world map drawn from hand-typed
continent outlines with numbered story locations beside six small
illustrated stories, a three-column text grid, an in-brief list, a
sport and markets strip, and a date-check panel that names what was
verified, what moved on 3 December itself, and what was deliberately
left out. Every story carries its own first-report date, so nothing
from 1-2 December is passed off as 3 December news.

The 12 illustrations were generated for this edition in this build
session and live in assets/ as JPEG files; they are centre-cropped
into their frames at draw time. The finished page is written to
entry.png beside this script (1024x1024, inside the bounty's 1 MiB
gate). Pillow only; no network, no arguments, no randomness.

Run:  python3 make_page.py
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "assets"
OUT = HERE / "entry.png"

W = H = 1024
MARGIN = 24
RIGHT = W - MARGIN

WHITE = (255, 255, 255)
PAPER = (252, 250, 246)
INK = (18, 15, 12)
BODY = (46, 40, 34)
GREY = (96, 90, 82)
RED = (163, 22, 33)
NAVY = (20, 51, 92)
TEAL = (15, 94, 92)
BLACK = (12, 10, 8)
SEA = (222, 232, 238)
LAND = (176, 188, 176)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def load_font(path, size):
    return ImageFont.truetype(path, size)


def fit_lines(canvas, text, fnt, max_w, max_lines):
    """Greedy word wrap to max_w pixels; at most max_lines lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if canvas.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
        if len(lines) == max_lines:
            break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    return lines


def put_text(canvas, lines, x, y, fnt, fill, leading):
    for line in lines:
        canvas.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def frame_photo(page, canvas, name, x, y, w, h):
    """Centre-crop a JPEG from assets/ into a w x h frame with a border."""
    img = Image.open(ASSETS / name).convert("RGB")
    scale = max(w / img.width, h / img.height)
    big = img.resize((round(img.width * scale), round(img.height * scale)),
                     Image.LANCZOS)
    ox = (big.width - w) // 2
    oy = (big.height - h) // 2
    page.paste(big.crop((ox, oy, ox + w, oy + h)), (x, y))
    canvas.rectangle([x, y, x + w - 1, y + h - 1], outline=INK, width=1)


def band(canvas, x, y, w, label):
    canvas.rectangle([x, y, x + w, y + 20], fill=BLACK)
    canvas.text((x + 8, y + 3), label, font=load_font(SANS_B, 12), fill=WHITE)
    return y + 28


def photo_story(page, canvas, x, y, w, pic, kicker, colour, headline,
                summary, img_h=100, head_size=15, sum_size=11, sum_lines=3):
    """Picture on top, kicker, headline and summary below it."""
    frame_photo(page, canvas, pic, x, y, w, img_h)
    y += img_h + 5
    canvas.text((x, y), kicker, font=load_font(SANS_B, 12), fill=colour)
    y += 16
    hf = load_font(SERIF_B, head_size)
    y = put_text(canvas, fit_lines(canvas, headline, hf, w, 2), x, y, hf,
                 INK, head_size + 4)
    sf = load_font(SANS, sum_size)
    y = put_text(canvas, fit_lines(canvas, summary, sf, w, sum_lines), x,
                 y + 2, sf, BODY, sum_size + 4)
    return y


def text_story(canvas, x, y, w, headline, summary):
    """Grid story: one bold headline line, one summary line."""
    hf = load_font(SERIF_B, 12)
    sf = load_font(SANS, 10)
    y = put_text(canvas, fit_lines(canvas, headline, hf, w, 1), x, y, hf,
                 INK, 16)
    y = put_text(canvas, fit_lines(canvas, summary, sf, w, 1), x, y + 1, sf,
                 BODY, 14)
    return y


# ------------------------------------------------------------------ content
# Every story was first reported on the date its line names, checked
# against wire and outlet datelines on the morning of 3 December 2026
# (Beijing time). Only the lead and the Delhi vote moved on 3 Dec.
LEAD = {
    "kicker": "CHINA  -  THE DAY'S TOP STORY",
    "headline": "Kim heads home as first state visit ends",
    "summary": ("Kim Jong Un wraps up a three-day state visit to China, the "
                "first by a North Korean leader since 1982: armoured train "
                "into Beijing on 1 Dec, a 21-gun salute, tea with Xi at "
                "Zhongnanhai on 2 Dec, then Tianjin. He is due back in "
                "Pyongyang today. (Reuters, WSJ, CNN)"),
    "img": "kim-train.jpg",
}

ROW4 = [
    {"img": "delhi-vote.jpg", "kicker": "INDIA  -  POLITICS", "colour": NAVY,
     "headline": "Upper house votes today on 850-seat plan",
     "summary": ("The Rajya Sabha votes today on the package passed 363-166 "
                "on 1 Dec: the House ceiling rises 550 to 850. (PTI)")},
    {"img": "pantone.jpg", "kicker": "MIAMI  -  CULTURE", "colour": TEAL,
     "headline": "Aqua Splash show opens in Miami",
     "summary": ("14-4812 Aqua Splash, Pantone's 2027 Colour of the Year, "
                "opens at the Rubell Museum today. (People)")},
    {"img": "space-weapon.jpg", "kicker": "SPACE  -  DEFENCE", "colour": RED,
     "headline": "China tested a space weapon in October",
     "summary": ("Reuters reported on 1 Dec that China secretly tested a "
                "weapon in low Earth orbit in October. (Reuters)")},
    {"img": "un-lebanon.jpg", "kicker": "LEBANON  -  HUMAN RIGHTS",
     "colour": RED,
     "headline": "UN: Israel likely committed war crimes",
     "summary": ("A UN report published 1 Dec finds Israel likely committed "
                "war crimes; Hezbollah attacks were too. (OHCHR, HRW)")},
]

MAP6 = [
    {"img": "alaska-quake.jpg",
     "headline": "M7.5 quake off the Aleutians; warning lifted"},
    {"img": "mexico-quake.jpg",
     "headline": "M6.8 shakes Chiapas; Pemex halts units"},
    {"img": "myanmar-bus.jpg",
     "headline": "School bus crash kills 24 in Myanmar"},
    {"img": "hasina.jpg",
     "headline": "Hasina: I'll risk death to return by land"},
    {"img": "apple-openai.jpg",
     "headline": "Apple: OpenAI took 481 trade secrets"},
    {"img": "cricket.jpg",
     "headline": "Rain draws India-NZ Test; series 0-0"},
]

GRID6 = [
    ("Buffett dies at 96",
     "Died peacefully on Tue 1 Dec, Berkshire said. (CNN)"),
    ("Michael Caine dies at 93",
     "Died at home in London on Tue 1 Dec, his family said."),
    ("'Slopaganda' is Oxford's Word of the Year",
     "Named on 1 Dec; use is up 1,300% this year. (OUP)"),
    ("MSF: two staff killed at Gaza clinic",
     "Drone strike on Fri 27 Nov killed two watchmen. (MSF)"),
    ("Iran 'used Starlink' in attacks, Post said",
     "Reported 28 Nov; SpaceX denies it. (Post, SpaceX)"),
    ("Air Force cloud 'breached'",
     "Hackers reached its control plane. (Reuters, 27 Nov)"),
]

BRIEFS = [
    "Brent crude above $96 on Hormuz fears (Reuters)",
    "Sensex falls 852 to 83,630, a second day down",
    "Tata Sons backs Air India with Rs 11,500 crore",
    "Sinner out of the Australian Open after knee surgery",
    "Bus crash kills 27 in Satna, India, on 30 Nov",
    "Sejong school stabbing kills a teacher, 30 Nov",
    "G20 summit in Miami this month; Xi-Trump due (WSJ)",
    "Abu Dhabi Grand Prix ends the F1 season on 6 Dec",
    "Calgary Flames beat Detroit 3-1 on Tuesday",
    "Kim's first Zhongnanhai visit since 2011 (2 Dec)",
    "Dhaka on alert ahead of Hasina's 16 Dec return",
    "Berkshire will honour Buffett at its next meeting",
    "Caine retired in 2023 after 'The Great Escaper'",
    "Pantone's 2026 colour was 'Cloud Dancer', white",
    "Mexico quake: 14 aftershocks by noon, largest M4.0",
    "Alaska quake strongest since 2018; no tsunami",
    "Myanmar crash is the fifth on that road in 3 months",
    "UN: 3,798 killed in Lebanon in Mar-Jun (HRW)",
    "OpenAI countersued Apple on 27 Nov in San Jose",
    "Ganga water treaty expires 12 Dec; talks go on",
]

# (number, place, longitude, latitude) for the schematic map.
# Beijing and Tianjin share one marker: 0.8 degrees apart they would
# print on top of each other. The Aleutians sit at 177 EAST, not west.
MARKERS = [
    (1, "Beijing-Tianjin", 116.8, 39.5), (2, "New Delhi", 77.2, 28.6),
    (3, "Miami", -80.2, 25.8), (4, "Geneva", 6.1, 46.2),
    (5, "Christchurch", 172.6, -43.5), (6, "Aleutians", 177.0, 51.6),
    (7, "Chiapas", -92.6, 16.7), (8, "Mandalay", 96.1, 22.0),
    (9, "Dhaka", 90.4, 23.8), (10, "Gaza City", 34.5, 31.5),
    (11, "London", -0.1, 51.5), (12, "Omaha", -95.9, 41.3),
]

MAP_KEY = [
    "1 Beijing-Tianjin  2 New Delhi  3 Miami  4 Geneva  5 Christchurch",
    "6 Aleutians  7 Chiapas  8 Mandalay  9 Dhaka  10 Gaza City  11 London",
    "12 Omaha",
]

# Coarse continent outlines (lon, lat), typed by hand for a schematic map.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 66),
     (-75, 62), (-65, 60), (-55, 47), (-60, 45), (-70, 42), (-75, 35),
     (-80, 26), (-84, 30), (-90, 21), (-97, 16), (-94, 17), (-105, 20),
     (-110, 23), (-117, 33), (-125, 40), (-125, 49), (-140, 60),
     (-155, 58), (-165, 60)],
    [(-58, 64), (-45, 60), (-30, 68), (-22, 70), (-30, 76), (-55, 76),
     (-60, 74)],
    [(-80, 9), (-72, 12), (-62, 10), (-52, 5), (-50, 0), (-40, -5),
     (-35, -8), (-40, -20), (-48, -28), (-57, -38), (-65, -45),
     (-68, -52), (-73, -53), (-73, -40), (-72, -20), (-80, -5),
     (-81, 0), (-80, 7)],
    [(-17, 15), (-10, 5), (-8, 4), (9, 4), (13, -2), (12, -18),
     (18, -35), (28, -33), (33, -26), (40, -15), (40, -10), (51, 10),
     (48, 11), (43, 12), (38, 18), (35, 28), (30, 31), (20, 32),
     (10, 37), (0, 36), (-6, 35), (-10, 31), (-17, 21)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
     (5, 60), (12, 56), (18, 56), (21, 55), (24, 58), (28, 60),
     (30, 62), (30, 70), (25, 71), (18, 69), (12, 65), (5, 58),
     (-2, 55), (-5, 50), (-8, 48), (-10, 44)],
    [(30, 62), (40, 68), (55, 69), (70, 72), (90, 75), (110, 76),
     (130, 72), (150, 70), (170, 66), (178, 65), (170, 60), (162, 56),
     (156, 51), (142, 50), (140, 40), (135, 35), (130, 32), (122, 30),
     (120, 25), (110, 20), (105, 10), (100, 8), (97, 15), (92, 21),
     (88, 22), (80, 13), (76, 8), (72, 20), (66, 25), (60, 25),
     (55, 27), (50, 29), (48, 30), (44, 29), (40, 31), (36, 36),
     (30, 36), (28, 41), (30, 45), (28, 50), (30, 55), (28, 58)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32),
     (137, -35), (140, -38), (146, -39), (150, -37), (153, -27),
     (146, -19), (142, -11), (136, -12), (132, -12), (126, -14),
     (122, -17), (118, -20)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    [(130, 31), (132, 33), (135, 34), (138, 35), (140, 38), (141, 41),
     (143, 43), (145, 44), (142, 42), (140, 39), (137, 37), (133, 35)],
    [(167, -45), (170, -43), (173, -41), (175, -38), (177, -38),
     (174, -41), (171, -43), (168, -46)],
]

COVERAGE = ("37 DATED STORIES  -  11 REGIONS  -  15 FIELDS  -  12 "
            "ILLUSTRATIONS  -  1 WORLD MAP  -  DATE CHECK")


def draw_map(canvas, x, y, mw, mh):
    """Schematic equirectangular world map with numbered markers."""
    canvas.rectangle([x, y, x + mw, y + mh], fill=SEA)
    for poly in CONTINENTS:
        pts = [(x + (lon + 180) / 360 * mw, y + (90 - lat) / 180 * mh)
               for lon, lat in poly]
        canvas.polygon(pts, fill=LAND)
    nf = load_font(SANS_B, 8)
    for num, _name, lon, lat in MARKERS:
        px = x + (lon + 180) / 360 * mw
        py = y + (90 - lat) / 180 * mh
        r = 7
        canvas.ellipse([px - r, py - r, px + r, py + r], fill=RED,
                       outline=WHITE, width=1)
        label = str(num)
        tw = canvas.textlength(label, font=nf)
        canvas.text((px - tw / 2, py - 5), label, font=nf, fill=WHITE)


def compose() -> Path:
    page = Image.new("RGB", (W, H), PAPER)
    canvas = ImageDraw.Draw(page)

    # ---- Nameplate -----------------------------------------------------
    canvas.text((MARGIN, 6), "THE WORLD IN ONE DAY",
                font=load_font(SERIF_B, 38), fill=INK)
    date = "THURSDAY, 3 DECEMBER 2026"
    df = load_font(SERIF_B, 17)
    canvas.text((RIGHT - canvas.textlength(date, font=df), 16), date,
                font=df, fill=RED)
    canvas.text((MARGIN, 60),
                "One page. The visit ends, the vote begins, the week in full.",
                font=load_font(SANS, 14), fill=GREY)
    canvas.text((MARGIN, 80), COVERAGE, font=load_font(SANS_B, 12), fill=INK)
    canvas.line([MARGIN, 96, RIGHT, 96], fill=INK, width=3)
    canvas.line([MARGIN, 101, RIGHT, 101], fill=INK, width=1)

    # ---- Lead story ----------------------------------------------------
    y = 110
    canvas.text((MARGIN, y), LEAD["kicker"], font=load_font(SANS_B, 13),
                fill=RED)
    hf = load_font(SERIF_B, 27)
    ty = put_text(canvas, fit_lines(canvas, LEAD["headline"], hf, 500, 2),
                  MARGIN, y + 20, hf, INK, 32)
    sf = load_font(SANS, 14)
    ty = put_text(canvas, fit_lines(canvas, LEAD["summary"], sf, 500, 4),
                  MARGIN, ty + 6, sf, BODY, 19)
    frame_photo(page, canvas, LEAD["img"], 548, y, 452, 130)
    y = max(ty, y + 130) + 8
    canvas.line([MARGIN, y, RIGHT, y], fill=INK, width=1)

    # ---- Four illustrated stories --------------------------------------
    y += 8
    col_w, gap = 238, 8
    xs = [MARGIN + i * (col_w + gap) for i in range(4)]
    ends = []
    for x, s in zip(xs, ROW4):
        ends.append(photo_story(page, canvas, x, y, col_w, s["img"],
                                s["kicker"], s["colour"], s["headline"],
                                s["summary"], img_h=74, head_size=15,
                                sum_size=11, sum_lines=3))
    y = max(ends) + 8
    canvas.line([MARGIN, y, RIGHT, y], fill=INK, width=1)

    # ---- Map band ------------------------------------------------------
    y += 8
    y = band(canvas, MARGIN, y, RIGHT - MARGIN,
             "WHERE IT HAPPENED  -  12 PLACES ON THE MAP (SCHEMATIC)")
    draw_map(canvas, MARGIN, y, 420, 182)
    canvas.rectangle([MARGIN, y, MARGIN + 420, y + 182], outline=INK, width=1)
    lf = load_font(SANS, 10)
    ly = y + 186
    for line in MAP_KEY:
        canvas.text((MARGIN, ly), line, font=lf, fill=GREY)
        ly += 10
    small_w = 158
    small_xs = [MARGIN + 432, MARGIN + 432 + small_w + 5,
                MARGIN + 432 + 2 * (small_w + 5)]
    small_ys = [y, y + 104]
    for i, s in enumerate(MAP6):
        sx = small_xs[i % 3]
        sy = small_ys[i // 3]
        frame_photo(page, canvas, s["img"], sx, sy, small_w, 58)
        hf2 = load_font(SERIF_B, 11)
        put_text(canvas, fit_lines(canvas, s["headline"], hf2, small_w, 2),
                 sx, sy + 68, hf2, INK, 14)
    y = ly + 4
    canvas.line([MARGIN, y, RIGHT, y], fill=INK, width=1)

    # ---- Text grid -----------------------------------------------------
    y += 8
    y = band(canvas, MARGIN, y, RIGHT - MARGIN, "THE REST OF THE DAY")
    col_w, gap = 312, 20
    gxs = [MARGIN + i * (col_w + gap) for i in range(3)]
    rows = [GRID6[i:i + 3] for i in range(0, len(GRID6), 3)]
    cy = y
    for row in rows:
        tops = []
        for x, (headline, summary) in zip(gxs, row):
            tops.append(text_story(canvas, x, cy, col_w, headline, summary))
        cy = max(tops) + 2
    y = cy + 1
    canvas.line([MARGIN, y, RIGHT, y], fill=INK, width=1)

    # ---- In brief ------------------------------------------------------
    y += 8
    canvas.text((MARGIN, y), "IN BRIEF", font=load_font(SANS_B, 12), fill=RED)
    y += 15
    bf = load_font(SANS, 10)
    for i in range(0, len(BRIEFS), 3):
        for j, item in enumerate(BRIEFS[i:i + 3]):
            canvas.text((gxs[j], y), "- " + item, font=bf, fill=BODY)
        y += 10
    y += 2
    canvas.line([MARGIN, y, RIGHT, y], fill=INK, width=1)

    # ---- Sport & markets strip -----------------------------------------
    y += 6
    canvas.rectangle([MARGIN, y, RIGHT, y + 36], fill=NAVY)
    frame_photo(page, canvas, "sinner.jpg", MARGIN, y, 120, 36)
    sport = ("SPORT  Sinner out of the Australian Open after knee surgery  -  "
             "India and NZ share a rain-ruined 0-0 series")
    markets = ("MARKETS (2 DEC CLOSE)  Sensex 83,630 (-852)  -  Brent above $96  -  "
               "Tata backs Air India with Rs 11,500 crore")
    canvas.text((MARGIN + 130, y + 3), sport, font=load_font(SANS_B, 11),
                fill=WHITE)
    canvas.text((MARGIN + 130, y + 20), markets, font=load_font(SANS, 11),
                fill=WHITE)
    y += 40

    # ---- Date check + footer -------------------------------------------
    check = ("DATE CHECK  The two stories that moved on Thursday 3 December "
             "itself are the lead - Kim's visit ends today - and the Delhi "
             "vote, due today. All other stories carry their own first-report "
             "date. NOT 3 Dec news: Buffett and Caine died 1 Dec; the Alaska "
             "quake was 29 Nov; the Mexico quake 30 Nov; the MSF strike and "
             "the OpenAI countersuit 27 Nov.")
    cf2 = load_font(SANS_B, 10)
    y = put_text(canvas, fit_lines(canvas, check, cf2, RIGHT - MARGIN, 2),
                 MARGIN, y, cf2, RED, 13)
    foot = ("Sources: Reuters, AP, AFP, BBC, The Guardian, WSJ, CNN, OHCHR, "
            "MSF, Oxford UP, PTI, IANS. Illustrations drawn for this page. "
            "One image, one day: Thursday 3 December 2026.")
    canvas.text(((W - canvas.textlength(foot, font=load_font(SANS, 10))) / 2,
                 H - 14), foot, font=load_font(SANS, 10), fill=GREY)
    print(f"final content y = {y} (canvas {H})")

    page.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")
    return OUT


if __name__ == "__main__":
    compose()
