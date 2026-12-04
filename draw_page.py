#!/usr/bin/env python3
"""Draw the news-image-20261203 entry page (1024x1024) with PIL.

Flat vector infographic: cream paper, navy headers, red accents.
Every story first reported on THURSDAY 3 December 2026.
No photos, no image-generation model: all scenes are geometric
illustrations drawn by this script. Run: python3 draw_page.py
Writes entry.png next to this file. Deterministic output.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
NAVY = (26, 47, 90)
RED = (176, 30, 36)
INK = (28, 28, 28)
MUTED = (90, 83, 72)
GREEN = (46, 125, 50)
GREYBLUE = (91, 122, 153)
CARD_BG = (255, 252, 244)
CARD_EDGE = (210, 202, 180)

FDIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

BADGE_COLORS = {
    "OFFICIAL": NAVY,
    "CONFIRMED": GREEN,
    "REPORTED": GREYBLUE,
    "CLAIM": RED,
}

REGION_COLORS = {
    "EUROPE": (47, 93, 138),
    "MIDDLE EAST": (176, 30, 36),
    "AFRICA": (217, 142, 31),
    "E & SE ASIA": (46, 125, 91),
    "S. ASIA": (122, 79, 163),
    "OCEANIA": (31, 138, 156),
    "S. AMERICA": (194, 94, 122),
    "N. AMERICA": (91, 122, 153),
    "GLOBAL": (107, 107, 107),
}

# (number, place, region, field, badge, title, body, why, source, illustration)
CARDS = [
    (1, "KYIV, UKRAINE", "EUROPE", "WAR", "CONFIRMED",
     "Russian drone hits Kyiv mall, 4 killed",
     "Drone hit the Oasis centre in Obolon; 6 killed, 53 hurt across Kyiv on 3 Dec.",
     "Third straight day of daytime strikes on Kyiv.",
     "BBC / Kyiv Independent", "mall"),
    (2, "WASHINGTON, USA", "N. AMERICA", "TECH", "CONFIRMED",
     "Huang: chips smuggled to China",
     "Nvidia chief told the Senate its AI chips reached China by smuggling.",
     "Shares fell 3.6% as export controls face scrutiny.",
     "BBC / Reuters / CNBC", "chip"),
    (3, "GLOBAL", "GLOBAL", "MARKETS", "CONFIRMED",
     "Bitcoin plunges to two-year low",
     "Bitcoin fell 13% to $51,359 after US warning that AI can crack encryption.",
     "Quantum threat puts crypto security in doubt.",
     "Reuters / CNBC", "plunge"),
    (4, "GAZA", "MIDDLE EAST", "WAR", "CONFIRMED",
     "500 troops for Gaza in 60 days",
     "500 ISF troops to Rafah in 60 days; three states to join.",
     "First force to disarm Hamas.",
     "Reuters", "flags"),
    (5, "GAZA", "MIDDLE EAST", "HUMANITARIAN", "CONFIRMED",
     "Floods kill boy in Gaza",
     "Rain flooded 20,000+ tents; 1.36m people live in tents.",
     "Winter shelter only 35% funded.",
     "BBC / CARE", "tents"),
    (6, "NEPAL", "S. ASIA", "DISASTERS", "CONFIRMED",
     "Nepal toll rises to 5,366 dead",
     "3,915 missing declared dead; toll now 5,366.",
     "Rebuilding will take at least a decade.",
     "Reuters / BBC", "mountain"),
    (7, "NEW DELHI, INDIA", "S. ASIA", "POLITICS", "CONFIRMED",
     "India redraws electoral map",
     "Bills to expand legislatures and redraw the map cleared.",
     "Modi's biggest constitutional change yet.",
     "Reuters / BBC", "parliament"),
    (8, "INDONESIA", "E & SE ASIA", "ECONOMY", "REPORTED",
     "Indonesia finds $200bn reserves",
     "$200bn+ rare earth find could shake China's supply grip.",
     "AI, EV and defence need the metals.",
     "Reuters", "mine"),
    (9, "PARIS, FRANCE", "EUROPE", "SECURITY", "CONFIRMED",
     "Denmark joins French shield",
     "Denmark joins France's nuclear umbrella; ~12 allies in.",
     "Europe builds its own deterrent.",
     "Reuters", "umbrella"),
    (10, "OTTAWA, CANADA", "N. AMERICA", "CLIMATE", "CONFIRMED",
     "Carney drops climate goal",
     "Canada will miss its 2030 climate goal, PM admits.",
     "Climate traded for fast projects.",
     "BBC", "target"),
    (11, "MONTEVIDEO, URUGUAY", "S. AMERICA", "TRADE", "CONFIRMED",
     "Brazil plans solo Canada deal",
     "Brazil readies a Canada deal as Mercosur splits in crisis.",
     "Mercosur's worst crisis in 35 years.",
     "Reuters", "mercosur"),
    (12, "ADDIS ABABA, ETHIOPIA", "AFRICA", "POLITICS", "REPORTED",
     "Abiy backed for president",
     "Ruling party backed the PM's move to the presidency.",
     "Power would concentrate in Abiy.",
     "BBC", "seal"),
]

# ALSO list: 26 items, each one line (<=42 chars incl. source), 13px font
ALSO = [
    "Jobless claims hit 57-year low (Reuters)",
    "Salesforce -9.3%, Snowflake +5% (Reuters)",
    "Fonterra profit nearly doubles (Reuters)",
    "US layoffs 75,321 in November (Challenger)",
    "Eurozone inflation eases to 3.7% (Eurostat)",
    "Russia petrol output down 24% (Reuters)",
    "Germany summons Russian envoy (Reuters)",
    "Bolivia ex-army chief guilty (BBC)",
    "French rivals target Germany (Reuters)",
    "UK, France call fake call disinfo (BBC)",
    "Syrian naval chief killed (Reuters)",
    "Tanker hits mine leaving Hormuz (Reuters)",
    "Bennett sets coalition terms (Reuters)",
    "Japan alert over China patrols (Reuters)",
    "$480m Accenture-Jio AI company (Bloomberg)",
    "China to regulate human-robot ties (BBC)",
    "Hasina defers planned homecoming (Reuters)",
    "UN mulls reform after COP31 fails (Reuters)",
    "Record El Niño to push heat higher (WMO)",
    "20 killed in South Sudan fighting (EEPA/UN)",
    "Sudan welcomes UAE's Quad exit (AFP)",
    "122 bodies found in S. Africa graves (Estadão)",
    "40+ elephants die in Botswana drought (BBC)",
    "Australia gives FJ$4m to Fiji drought (Mai TV)",
    "Spurs 1-1 Fulham, Bergvall rescues (BBC)",
    "US House to vote on China car ban (Reuters)",
]

BIG_NUMBERS = [
    ("5,366", "Nepal flood toll after missing declared dead"),
    ("181,000", "US jobless claims, lowest since May 1969"),
    ("$50,910", "Bitcoin's two-year low, down 13%"),
    ("500", "ISF troops for Gaza within 60 days"),
    ("$200bn", "Indonesia's new rare earth reserves"),
    ("75,321", "US layoff plans announced in November"),
]

TIMELINE = [
    ("02:49", "Fiji drought aid"),
    ("03:42", "Japan stays alert"),
    ("12:07", "Mercosur rift"),
    ("13:30", "Claims 181,000"),
    ("15:36", "Gaza force 500"),
    ("19:21", "Kyiv toll: 6 killed"),
    ("21:35", "Huang testifies"),
]

# Region counts across all 38 stories (12 cards + 26 ALSO items).
# NOTE: the research file says "10 regions" but its own itemised list
# sums to 9 regions; 9 is what the data actually shows.
REGION_COUNTS = [
    ("EUROPE", 8), ("N. AMERICA", 6), ("MIDDLE EAST", 5),
    ("AFRICA", 5), ("S. ASIA", 4), ("E & SE ASIA", 3),
    ("GLOBAL", 3), ("S. AMERICA", 2), ("OCEANIA", 2),
]

DATE_CHECK_ITEMS = (
    "Epstein vote 2 Dec · UAE quits Quad 2 Dec · UBL cut off 2 Dec · "
    "Senegal boat 2 Dec · Bad Bunny Wrapped 2 Dec · PL games 2 Dec · "
    "NBA 2 Dec · MLS 2 Dec · Ukraine attacks 2 Dec · Pakistan troops 29 Nov · "
    "Ecuador floods 28 Nov · Measles 17 Nov · Duterte ICC 30 Nov · "
    "Canada hack 1 Dec · Kuwait review 2 Dec · Anthropic 30 Nov · "
    "Israel ISF 30 Nov · Spain vote 29-30 Nov · Falklands ~30 Nov · "
    "Australia GDP 2 Dec"
)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns list of lines fitting width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


TRUNCATED = []


def text_lines(draw, text, fnt, width, max_lines=None, tag=""):
    lines = wrap(draw, text, fnt, width)
    if max_lines is not None and len(lines) > max_lines:
        TRUNCATED.append((tag, text, len(lines)))
        lines = lines[:max_lines]
        while lines and draw.textlength(lines[-1] + "...", font=fnt) > width:
            lines[-1] = lines[-1][:-1]
        lines[-1] = lines[-1] + "..."
    return lines


# ---------------------------------------------------------------- illustrations
def illus_mall(d, x, y, w, h):
    # shopping-centre block, smoking roof, red blast star
    d.rectangle([x, y, x + w, y + h], fill=(233, 227, 211))
    d.rectangle([x + 6, y + 22, x + w - 6, y + h - 4], fill=NAVY)
    for i in range(3):
        d.rectangle([x + 12 + i * 18, y + 28, x + 22 + i * 18, y + h - 10], fill=(255, 255, 255))
    d.polygon([(x + w - 26, y + 2), (x + w - 20, y + 12), (x + w - 10, y + 4),
               (x + w - 14, y + 14), (x + w - 4, y + 16), (x + w - 14, y + 20),
               (x + w - 18, y + 30), (x + w - 22, y + 20), (x + w - 32, y + 22),
               (x + w - 24, y + 14)], fill=RED)
    d.ellipse([x + 8, y + 2, x + 20, y + 12], fill=(255, 255, 255))
    d.ellipse([x + 18, y + 6, x + 30, y + 16], fill=(255, 255, 255))


def illus_chip(d, x, y, w, h):
    # chip with pins, red arrow to a flag block
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    cx, cy = x + w // 3, y + h // 2
    d.rectangle([cx - 12, cy - 12, cx + 12, cy + 12], fill=(255, 255, 255))
    d.rectangle([cx - 6, cy - 6, cx + 6, cy + 6], fill=RED)
    for i in range(3):
        d.line([cx - 12, cy - 8 + i * 8, cx - 18, cy - 8 + i * 8], fill=(255, 255, 255), width=2)
        d.line([cx + 12, cy - 8 + i * 8, cx + 18, cy - 8 + i * 8], fill=(255, 255, 255), width=2)
    ax = x + w - 22
    d.line([cx + 20, cy, ax - 6, cy], fill=RED, width=3)
    d.polygon([(ax - 6, cy - 5), (ax - 6, cy + 5), (ax + 2, cy)], fill=RED)
    d.rectangle([ax - 2, cy - 14, ax + 12, cy + 14], fill=RED)
    d.rectangle([ax - 2, cy - 14, ax + 12, cy - 4], fill=(255, 255, 255))


def illus_plunge(d, x, y, w, h):
    # plunging red line through a padlock
    d.rectangle([x, y, x + w, y + h], fill=(233, 227, 211))
    pts = [(x + 6, y + 8), (x + 20, y + 14), (x + 32, y + 12), (x + 46, y + 26),
           (x + 58, y + 30), (x + 70, y + 46)]
    d.line(pts, fill=RED, width=3)
    d.polygon([(x + 70, y + 46), (x + 62, y + 42), (x + 66, y + 52)], fill=RED)
    d.arc([x + w - 26, y + 4, x + w - 10, y + 20], 180, 360, fill=INK, width=2)
    d.rounded_rectangle([x + w - 30, y + 16, x + w - 6, y + 36], radius=3, fill=NAVY)
    d.ellipse([x + w - 21, y + 22, x + w - 15, y + 28], fill=(255, 255, 255))


def illus_flags(d, x, y, w, h):
    # three contributor flags + 500
    d.rectangle([x, y, x + w, y + h], fill=(233, 227, 211))
    d.rectangle([x + 4, y + 6, x + 20, y + 24], fill=RED)
    d.ellipse([x + 9, y + 11, x + 15, y + 17], fill=(255, 255, 255))
    d.rectangle([x + 22, y + 6, x + 38, y + 24], fill=(0, 70, 160))
    for sx, sy in ((26, 10), (30, 10), (34, 10), (28, 15), (32, 15)):
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    d.rectangle([x + 40, y + 6, x + 56, y + 24], fill=RED)
    d.ellipse([x + 45, y + 11, x + 51, y + 17], fill=(0, 0, 0))
    if w >= 100:
        d.text((x + 6, y + 28), "500 IN 60 DAYS", font=SANS_B(10), fill=NAVY)
    else:
        d.text((x + 6, y + 28), "500", font=SANS_B(13), fill=NAVY)
        d.text((x + 6, y + 42), "60 DAYS", font=SANS_B(9), fill=NAVY)


def illus_tents(d, x, y, w, h):
    # flooded tents under rain
    d.rectangle([x, y, x + w, y + h], fill=(200, 210, 225))
    for i in range(3):
        tx = x + 4 + i * 19
        d.polygon([(tx, y + h - 14), (tx + 8, y + 20), (tx + 16, y + h - 14)], fill=NAVY)
    d.rectangle([x, y + h - 14, x + w, y + h - 8], fill=(91, 122, 153))
    for i in range(5):
        rx = x + 6 + i * 12
        d.line([rx, y + 2, rx - 3, y + 10], fill=(255, 255, 255), width=2)


def illus_mountain(d, x, y, w, h):
    # mountain river + toll counter
    d.rectangle([x, y, x + w, y + h], fill=(233, 227, 211))
    d.polygon([(x + 2, y + h - 8), (x + 20, y + 6), (x + 38, y + h - 8)], fill=NAVY)
    d.polygon([(x + 22, y + h - 8), (x + 40, y + 14), (x + 56, y + h - 8)], fill=(47, 93, 138))
    d.line([(x + 6, y + h - 8), (x + 20, y + h - 14), (x + 34, y + h - 8),
            (x + 46, y + h - 12), (x + 56, y + h - 8)], fill=(91, 122, 153), width=2)
    d.text((x + 4, y + h - 22), "5,366", font=SANS_B(11), fill=RED)


def illus_parliament(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(233, 227, 211))
    d.polygon([(x + w // 2, y + 6), (x + 8, y + 26), (x + w - 8, y + 26)], fill=RED)
    d.rectangle([x + 8, y + 26, x + w - 8, y + 32], fill=NAVY)
    for i in range(4):
        cx = x + 14 + i * 15
        d.rectangle([cx, y + 32, cx + 6, y + h - 10], fill=NAVY)
    d.rectangle([x + 6, y + h - 10, x + w - 6, y + h - 6], fill=NAVY)


def illus_mine(d, x, y, w, h):
    # open pit + $200BN
    d.rectangle([x, y, x + w, y + h], fill=(233, 227, 211))
    d.polygon([(x + 4, y + 10), (x + w - 4, y + 10), (x + w - 14, y + h - 10),
               (x + 14, y + h - 10)], fill=(217, 142, 31))
    d.polygon([(x + 10, y + 18), (x + w - 10, y + 18), (x + w - 16, y + h - 14),
               (x + 16, y + h - 14)], fill=(176, 30, 36))
    d.text((x + 4, y + h - 14), "$200BN", font=SANS_B(11), fill=NAVY)


def illus_umbrella(d, x, y, w, h):
    # French + Danish flags under a nuclear umbrella arc
    d.rectangle([x, y, x + w, y + h], fill=(233, 227, 211))
    d.arc([x + 2, y + 2, x + w - 2, y + 44], 180, 360, fill=RED, width=3)
    d.rectangle([x + 6, y + 30, x + 24, y + h - 6], fill=(0, 70, 160))
    d.rectangle([x + 12, y + 30, x + 18, y + h - 6], fill=(255, 255, 255))
    d.rectangle([x + 18, y + 30, x + 24, y + h - 6], fill=RED)
    d.rectangle([x + 32, y + 30, x + 52, y + h - 6], fill=RED)
    d.rectangle([x + 32, y + h // 2 + 2, x + 52, y + h // 2 + 8], fill=(255, 255, 255))
    d.rectangle([x + 40, y + 30, x + 44, y + h - 6], fill=(255, 255, 255))


def illus_target(d, x, y, w, h):
    # 2030 sign crossed out + construction crane
    d.rectangle([x, y, x + w, y + h], fill=(233, 227, 211))
    d.rectangle([x + 4, y + 8, x + 34, y + 30], fill=(255, 255, 255), outline=NAVY)
    d.text((x + 7, y + 12), "2030", font=SANS_B(13), fill=NAVY)
    d.line([x + 4, y + 8, x + 34, y + 30], fill=RED, width=3)
    d.line([x + 34, y + 8, x + 4, y + 30], fill=RED, width=3)
    d.line([x + 44, y + h - 6, x + 44, y + 8], fill=INK, width=3)
    d.line([x + 44, y + 8, x + w - 4, y + 8], fill=INK, width=3)
    d.line([x + w - 8, y + 8, x + w - 8, y + 18], fill=INK, width=2)


def illus_mercosur(d, x, y, w, h):
    # four flags pulling apart + maple leaf
    d.rectangle([x, y, x + w, y + h], fill=(233, 227, 211))
    cols = [(0, 128, 0), (255, 255, 255), (0, 70, 160), (255, 200, 60)]
    for i, c in enumerate(cols):
        fx = x + 4 + i * 14
        d.rectangle([fx, y + 8, fx + 11, y + 24], fill=c, outline=INK)
        d.line([fx + 5, y + 26, fx + 5 - (i - 1) * 3, y + 34], fill=RED, width=2)
    d.polygon([(x + w - 14, y + 34), (x + w - 8, y + 42), (x + w - 20, y + 42)],
              fill=RED)
    d.rectangle([x + w - 15, y + 42, x + w - 13, y + 48], fill=RED)


def illus_seal(d, x, y, w, h):
    # presidential seal + PM -> PRES
    d.rectangle([x, y, x + w, y + h], fill=(233, 227, 211))
    d.ellipse([x + 6, y + 4, x + 30, y + 28], fill=(217, 142, 31), outline=NAVY)
    d.polygon([(x + 18, y + 8), (x + 20, y + 14), (x + 26, y + 14), (x + 21, y + 18),
               (x + 23, y + 24), (x + 18, y + 20), (x + 13, y + 24), (x + 15, y + 18),
               (x + 10, y + 14), (x + 16, y + 14)], fill=(255, 255, 255))
    d.text((x + 4, y + 32), "PM -> PRES", font=SANS_B(10), fill=NAVY)


ILLUS = {
    "mall": illus_mall, "chip": illus_chip, "plunge": illus_plunge,
    "flags": illus_flags, "tents": illus_tents, "mountain": illus_mountain,
    "parliament": illus_parliament, "mine": illus_mine,
    "umbrella": illus_umbrella, "target": illus_target,
    "mercosur": illus_mercosur, "seal": illus_seal,
}

# ---------------------------------------------------------------- page build
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- top bar
    d.rectangle([0, 0, W, 14], fill=NAVY)
    d.text((8, 2), "THE WORLD ON ONE PAGE", font=SANS_B(10), fill=(255, 255, 255))
    right = "THURSDAY 3 DECEMBER 2026  ·  ONE PAGE"
    d.text((W - 8 - d.textlength(right, font=SANS_B(10)), 2), right,
           font=SANS_B(10), fill=(255, 255, 255))

    # ---- headline (90px does not fit this 25-char string in 1024px:
    # measured 1387px at 90px; 56px is the largest that fits with margin)
    title = "Thursday 3 December 2026"
    d.text(((W - d.textlength(title, font=SERIF_B(56))) / 2, 14), title,
           font=SERIF_B(56), fill=NAVY)
    sub = ("Kyiv mall strike kills 4  ·  Bitcoin plunges to two-year low  ·  "
           "Huang: Nvidia chips smuggled to China")
    d.text(((W - d.textlength(sub, font=SANS(13))) / 2, 80), sub,
           font=SANS(13), fill=RED)

    # ---- count strip (9 regions: the research file says 10, but its own
    # itemised region list sums to 9 regions across the 38 stories)
    count = ("38 DATED STORIES  ·  9 REGIONS  ·  15 FIELDS  ·  "
             "EVERY ONE FROM THURSDAY 3 DECEMBER 2026")
    d.line([8, 96, W - 8, 96], fill=RED, width=2)
    d.text(((W - d.textlength(count, font=SANS_B(15))) / 2, 99), count,
           font=SANS_B(15), fill=NAVY)
    d.line([8, 116, W - 8, 116], fill=RED, width=2)

    # ---- big numbers strip
    y0 = 120
    bw = (W - 16) // 6
    for i, (num, label) in enumerate(BIG_NUMBERS):
        x = 8 + i * bw
        d.rectangle([x, y0, x + bw - 6, y0 + 40], fill=CARD_BG, outline=CARD_EDGE)
        d.text((x + 8, y0 + 2), num, font=SANS_B(20), fill=RED)
        for j, ln in enumerate(text_lines(d, label, SANS(10), bw - 20, 2,
                                          tag=f"bignum{i}")):
            d.text((x + 8, y0 + 24 + j * 11), ln, font=SANS(10), fill=MUTED)

    # ---- region distribution bar
    y0 = 164
    total = sum(c for _, c in REGION_COUNTS)
    x = 8
    bar_w = W - 16
    for name, c in REGION_COUNTS:
        seg = int(bar_w * c / total)
        d.rectangle([x, y0, x + seg - 1, y0 + 10], fill=REGION_COLORS[name])
        x += seg
    y0 = 177
    x = 8
    for name, c in REGION_COUNTS:
        lab = f"{name} {c}"
        d.text((x, y0), lab, font=SANS_B(10), fill=REGION_COLORS[name])
        x += d.textlength(lab, font=SANS_B(10)) + 12

    # ---- UTC timeline
    y0 = 191
    d.text((8, y0), "THE DAY IN UTC", font=SANS_B(12), fill=NAVY)
    d.line([8, y0 + 14, W - 8, y0 + 14], fill=NAVY, width=2)
    step = (W - 16) / len(TIMELINE)
    for i, (t, ev) in enumerate(TIMELINE):
        cx = int(8 + i * step + step / 2)
        d.ellipse([cx - 4, y0 + 10, cx + 4, y0 + 18], fill=RED)
        item = f"{t} · {ev}"
        d.text((cx - d.textlength(item, font=SANS(10)) / 2, y0 + 20), item,
               font=SANS(10), fill=MUTED)

    # ---- cards
    card_y = 225
    big_h, small_h = 168, 128
    cw = 328
    xs = [6, 342, 678]

    def badge(d, x, y, label):
        fnt = SANS_B(10)
        w = int(d.textlength(label, font=fnt)) + 10
        d.rounded_rectangle([x, y, x + w, y + 14], radius=3, fill=BADGE_COLORS[label])
        d.text((x + 5, y + 2), label, font=fnt, fill=(255, 255, 255))
        return w

    # big cards (first 3): title 28px, body 15px
    for i, c in enumerate(CARDS[:3]):
        num, place, region, field, badge_lab, title, body, why, source, ill = c
        x, y = xs[i], card_y
        d.rectangle([x, y, x + cw, y + big_h], fill=CARD_BG, outline=CARD_EDGE)
        d.ellipse([x + 6, y + 5, x + 22, y + 21], fill=RED)
        ns = str(num)
        d.text((x + 14 - d.textlength(ns, font=SANS_B(11)) / 2, y + 7), ns,
               font=SANS_B(11), fill=(255, 255, 255))
        d.text((x + 26, y + 8), f"{place} · {field}", font=SANS_B(10), fill=NAVY)
        bw_ = badge(d, x + cw - 7 - (int(d.textlength(badge_lab, font=SANS_B(10))) + 10),
                    y + 7, badge_lab)
        tlines = text_lines(d, title, SANS_B(28), cw - 14, 2, tag=f"card{num}-title")
        ty = y + 26
        for ln in tlines:
            d.text((x + 7, ty), ln, font=SANS_B(28), fill=INK)
            ty += 29
        blines = text_lines(d, body, SANS(15), cw - 14, 2, tag=f"card{num}-body")
        by = y + 86
        for ln in blines:
            d.text((x + 7, by), ln, font=SANS(15), fill=INK)
            by += 15
        ILLUS[ill](d, x + 7, y + 120, 104, 42)
        wx = x + 120
        d.text((wx, y + 120), "WHY IT MATTERS", font=SANS_B(11), fill=RED)
        wlines = text_lines(d, why, SANS(12), cw - 128, 2, tag=f"card{num}-why")
        wy = y + 133
        for ln in wlines:
            d.text((wx, wy), ln, font=SANS(12), fill=INK)
            wy += 13
        d.text((x + 7, y + big_h - 11), f"Source: {source}", font=SANS(10), fill=MUTED)

    # small cards (9): title 26px, body 15px
    for r in range(3):
        for col in range(3):
            c = CARDS[3 + r * 3 + col]
            num, place, region, field, badge_lab, title, body, why, source, ill = c
            x, y = xs[col], card_y + big_h + 4 + r * (small_h + 4)
            d.rectangle([x, y, x + cw, y + small_h], fill=CARD_BG, outline=CARD_EDGE)
            d.ellipse([x + 6, y + 4, x + 22, y + 20], fill=RED)
            ns = str(num)
            d.text((x + 14 - d.textlength(ns, font=SANS_B(11)) / 2, y + 6), ns,
                   font=SANS_B(11), fill=(255, 255, 255))
            d.text((x + 26, y + 7), f"{place} · {field}", font=SANS_B(10), fill=NAVY)
            badge(d, x + cw - 7 - (int(d.textlength(badge_lab, font=SANS_B(10))) + 10),
                  y + 6, badge_lab)
            ILLUS[ill](d, x + 6, y + 22, 58, 54)
            tx0 = x + 72
            tlines = text_lines(d, title, SANS_B(26), cw - 80, 2, tag=f"card{num}-title")
            ty = y + 21
            for ln in tlines:
                d.text((tx0, ty), ln, font=SANS_B(26), fill=INK)
                ty += 25
            blines = text_lines(d, body, SANS(15), cw - 80, 2, tag=f"card{num}-body")
            by = y + 73
            for ln in blines:
                d.text((tx0, by), ln, font=SANS(15), fill=MUTED)
                by += 15
            d.text((tx0, y + 105), f"WHY: {why}", font=SANS_B(10), fill=RED)
            d.text((tx0, y + 117), f"Source: {source}", font=SANS(10), fill=MUTED)

    # ---- map + ALSO list
    my = card_y + big_h + 4 + 3 * (small_h + 4) + 6  # 795
    d.text((8, my), "WHERE THE 12 BIG STORIES HAPPENED", font=SANS_B(13), fill=NAVY)
    d.text((352, my), "ALSO ON THURSDAY 3 DECEMBER  —  26 MORE STORIES",
           font=SANS_B(13), fill=NAVY)
    map_top = my + 16
    draw_map(d, 8, map_top, 330, 150)
    for i, item in enumerate(ALSO):
        col = 0 if i < 13 else 1
        row = i if i < 13 else i - 13
        x = 352 if col == 0 else 690
        y = map_top + 2 + row * 12
        d.text((x, y), f"{13 + i}.", font=SANS_B(13), fill=RED)
        lines = text_lines(d, item, SANS(13), 304, 1, tag=f"also{i+13}")
        d.text((x + 26, y), lines[0] if lines else "", font=SANS(13), fill=INK)

    # ---- DATE CHECK red box
    dy = map_top + 160  # 971
    d.rectangle([6, dy, W - 6, dy + 36], outline=RED, width=2)
    d.text((12, dy + 3),
           "DATE CHECK — every story above was first reported on Thursday 3 December 2026.",
           font=SANS_B(12), fill=RED)
    dc_lines = text_lines(d, DATE_CHECK_ITEMS, SANS(9), W - 28, 2, tag="datecheck")
    for j, ln in enumerate(dc_lines):
        d.text((12, dy + 17 + j * 10), ln, font=SANS(9), fill=INK)

    # ---- footer legend (one line)
    fy = dy + 40
    leg = ("HOW SURE: OFFICIAL = officials' own words  ·  CONFIRMED = two or more major outlets  ·  "
           "REPORTED = one outlet  ·  CLAIM = one side's claim, unverified  ·  "
           "Scenes are drawn illustrations, not photographs.")
    leg_lines = text_lines(d, leg, SANS(9), W - 16, 1, tag="footer")
    d.text((8, fy), leg_lines[0] if leg_lines else "", font=SANS(9), fill=MUTED)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")
    print("sections: cards_end", card_y + big_h + 4 + 3 * (small_h + 4),
          "map_top", map_top, "datecheck", dy, "footer", fy, "page", H)
    if TRUNCATED:
        print("WARNING truncated:", TRUNCATED)
    else:
        print("no truncation: all titles/bodies fit their line budgets")


# ---------------------------------------------------------------- world map
MAP_ROWS = [
    "                                                ",
    "     ######    ##                ####            ",
    "    ########   ###    ###   #################    ",
    "    #########   ##   ####  ##################   ",
    "     ########        ####   ################     ",
    "      ######          ##     ##############      ",
    "      #####                    ##########        ",
    "       ###           ##         ########         ",
    "       ##           ####        #######          ",
    "                   ######        #####           ",
    "          ##       ######         ###            ",
    "         ####       #####          ##            ",
    "         #####       ####                         ",
    "          ####       ###             ####        ",
    "          ###        ##             ######       ",
    "           ##                     ####  ##       ",
    "           #                       ##            ",
    "                                                ",
    "                                               #",
]

# (card number, map col, map row, dx, dy)
MAP_DOTS = [
    (1, 29, 3, 0, 0), (2, 8, 6, 0, 0), (3, 14, 6, 0, 0), (4, 29, 6, 0, 0),
    (5, 32, 8, 0, 0), (6, 38, 6, 0, 0), (7, 35, 8, 0, 0), (8, 41, 10, 0, 0),
    (9, 24, 4, 0, 0), (10, 12, 3, 0, 0), (11, 15, 12, 0, 0), (12, 30, 11, 0, 0),
]


def draw_map(d, x0, y0, w, h):
    cols, rows = 48, 19
    cw, ch = w / cols, h / rows
    for r, row in enumerate(MAP_ROWS):
        for c, ch_ in enumerate(row):
            if ch_ == "#":
                cx, cy = x0 + c * cw + cw / 2, y0 + r * ch + ch / 2
                d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=NAVY)
    for num, col, row, dx, dy in MAP_DOTS:
        cx = x0 + col * cw + cw / 2 + dx
        cy = y0 + row * ch + ch / 2 + dy
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED, outline=(255, 255, 255), width=1)
        ns = str(num)
        d.text((cx - d.textlength(ns, font=SANS_B(10)) / 2, cy - 6), ns,
               font=SANS_B(10), fill=(255, 255, 255))


if __name__ == "__main__":
    build()
