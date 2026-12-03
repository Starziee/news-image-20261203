#!/usr/bin/env python3
"""Render the news-image-20261203 front page at build time (Pillow + real fonts).
Fresh design for this competition only. Output: entry.png, 1024x1024, <=1 MiB."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 229)
INK = (26, 26, 26)
NAVY = (13, 43, 69)
NAVY2 = (16, 58, 92)
RED = (163, 22, 33)
RED2 = (185, 28, 28)
GOLD = (201, 162, 39)
GREY = (91, 91, 91)
LINE = (180, 172, 150)
CARD = (255, 253, 247)
CHIP = {
    "OFFICIAL": (20, 83, 45),
    "CONFIRMED": (21, 128, 61),
    "REPORTED": (180, 83, 9),
    "CLAIM": (185, 28, 28),
    "TODAY": (29, 78, 216),
    "FORECAST": (51, 65, 85),
}

def font(path, size):
    return ImageFont.truetype(path, size)

SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def F(kind, size):
    p = {"serif": SERIF, "serif_b": SERIF_B, "serif_i": SERIF_I,
         "sans": SANS, "sans_b": SANS_B}[kind]
    if not os.path.exists(p):
        p = SANS_B if "b" in kind else SANS
    return font(p, size)

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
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

def chip(draw, x, y, label):
    f = F("sans_b", 9)
    tw = draw.textlength(label, font=f)
    bw, bh = int(tw) + 10, 13
    draw.rounded_rectangle([x, y, x + bw, y + bh], radius=2,
                           fill=CHIP[label])
    draw.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))
    return bw

def tag(draw, x, y, text, fill=RED):
    f = F("sans_b", 10)
    tw = draw.textlength(text, font=f)
    draw.rectangle([x, y, x + tw + 10, y + 14], fill=fill)
    draw.text((x + 5, y + 2), text, font=f, fill=(255, 255, 255))
    return tw + 10

# ---------------------------------------------------------------- data
# (num, region, topic, headline, deck, source, chip, image tag, tag fill)
SCENES = [
    (1, "EUROPE", "WAR",
     "Strikes kill 24 in Ukraine; German embassy damaged",
     "Drones and missiles hit cities overnight; 10 dead near Kyiv, 6 at a Kharkiv bus station.",
     "AFP / REUTERS", "CONFIRMED", "24 KILLED", RED),
    (2, "EAST ASIA", "DIPLOMACY",
     "Kim ends Beijing visit and heads home by train",
     "First state visit since 1982 ends in talks and a banquet; Xi pledges closer ties.",
     "BBC / YONHAP", "CONFIRMED", "FIRST SINCE 1982", RED),
    (3, "WORLD", "CLIMATE",
     "November is the first month ever past 2C",
     "Copernicus: November averaged 2.05C above pre-industrial — the first month past 2C.",
     "AP / COPERNICUS", "OFFICIAL", "+2.05C", RED),
    (4, "AFRICA", "MIGRATION",
     "Boat capsizes off Mauritania; 224 feared dead",
     "Pirogue left Senegal 19 Nov, 395 aboard; 171 survived.",
     "BBC", "REPORTED", "224 / 171", RED),
    (5, "N. AMERICA", "POLITICS",
     "Epstein files bill lands on Trump's desk",
     "House 419-4 Tue; Senate unanimous Wed. Survivors may sue.",
     "AP", "CONFIRMED", "UNANIMOUS", NAVY),
    (6, "EAST ASIA", "JUSTICE",
     "Court upholds Kim Keon Hee's five-year term",
     "Five years for gifts for favours; nine years in all.",
     "YONHAP / REUTERS", "OFFICIAL", "5 YEARS", RED),
    (7, "MIDDLE EAST", "ENERGY",
     "Brent nears $96 as mine claims rattle Hormuz",
     "IRGC mine claims unverified. Brent hit $95.53.",
     "REUTERS", "CLAIM", "$96.20", NAVY),
    (8, "MIDDLE EAST", "HUMANITARIAN",
     "Storm floods 20,000 tents across Gaza",
     "Rain floods tents and Nasser Hospital wards; 1.5m displaced.",
     "REUTERS", "REPORTED", "20,000+", RED),
    (9, "SPACE", "SCIENCE",
     "Europa Clipper sweeps past Earth tonight",
     "20:14 UTC flyby; all 9 instruments tested.",
     "NASA / JPL", "TODAY", "20:14 UTC", NAVY),
    (10, "EUROPE", "CHESS",
     "Gukesh faces a must-win Game 8",
     "Sindarov leads 4.5-2.5; Gukesh has White.",
     "FIDE", "TODAY", "GAME 8", NAVY),
    (11, "SOUTH ASIA", "PARLIAMENT",
     "Rajya Sabha votes on an 850-seat house",
     "Upper house votes; lower house passed 363-166.",
     "REUTERS", "TODAY", "VOTE TODAY", NAVY),
    (12, "MIDDLE EAST", "SECURITY",
     "Missile debris wounds four in Riyadh",
     "Debris hit an Olaya tower; four hurt.",
     "SPA / REUTERS", "CONFIRMED", "4 HURT", RED),
    (13, "LATIN AMERICA", "SECURITY",
     "Troops push to retake gang-held Carrefour",
     "Troops move to retake Carrefour, held 3 years.",
     "FRANCE 24", "REPORTED", "3 YEARS HELD", NAVY),
    (14, "N. AMERICA", "WEATHER",
     "California storm eases after deadly floods",
     "10.3in of rain in a day; one presumed dead.",
     "AP / NWS", "CONFIRMED", "10.3 IN", NAVY),
]

ALSO = [
    (15, "Trump seeks $1.5T military budget", "AP"),
    (16, "Chelsea stun Palace 2-1 in stoppage time", "AP"),
    (17, "Spain's Feijóo to govern; PP 132 + Vox 52", "AP"),
    (18, "MSF staff killed in Gaza clinic strike", "MSF"),
    (19, "Nobel Peace chief denied a new term", "REUTERS"),
    (20, "'Slopaganda' is Oxford's Word of the Year", "OUP"),
    (21, "Myanmar bus crash kills at least 24", "AP"),
    (22, "Nvidia's Huang grilled for 12 hours", "WSJ"),
    (23, "Estonia shuts Russia border indefinitely", "AP"),
    (24, "UK targets Russia's 'shadow fleet'", "REUTERS"),
    (25, "Bayrou survives no-confidence vote", "AFP"),
    (26, "Japan PM Takaichi calls snap poll", "REUTERS"),
    (27, "Australia GDP slows to 1.9%", "REUTERS"),
    (28, "New Zealand 2-1 Man Utd", "ESPN"),
    (29, "India-NZ Test ends drawn", "ESPN"),
    (30, "Canary route: 16,000 arrivals in Nov", "IOM"),
    (31, "Lebanon toll passes 4,000 since March", "UN"),
    (32, "Rubio warns Ukraine war may spread", "AP"),
    (33, "Germany unveils €6.7bn space package", "SZ"),
    (34, "Pope condemns West Bank church attacks", "AP"),
    (35, "Sri Lanka flood toll passes 350", "DMC"),
    (36, "Dollar breaks 160 yen; talks today", "REUTERS"),
    (37, "UN warns of famine 'flashing red'", "UN"),
    (38, "South Africa: 122 bodies in funeral-fraud probe", "BBC"),
    (39, "Congo rebels hold S. Kivu towns", "REUTERS"),
    (40, "Nepal: 3,915 flood missing declared dead", "AFP"),
    (41, "Indonesia: Prabowo orders protection", "CNA"),
    (42, "Four Indian women reach World Cup finals", "TOI"),
    (43, "AAP MLAs quit, join BJP before 2027 Punjab polls", "TOI"),
    (44, "Senegal asks TikTok to pull migrant-boat posts", "REUTERS"),
]

NUMBERS = [
    ("24", "killed across Ukraine"),
    ("224", "feared dead off Mauritania"),
    ("2.05C", "November above pre-industrial"),
    ("$96.20", "Brent crude, Wed high"),
    ("363–166", "Delhi lower-house vote"),
    ("20:14 UTC", "Clipper closest approach"),
]

DATE_CHECK = ("DATE CHECK — THESE ARE NOT 3 DECEMBER:  Buffett died 1 Dec — today is the tributes.  "
    "Kyiv was struck 2 Dec — today Kyiv counts the dead.  Kim arrived in Beijing 1 Dec — the visit ends today.  "
    "Alaska M7.5 quake was 29–30 Nov.  Estonia shut its border 30 Nov.")
DISCLAIMER = ("Every story above happened or was first reported on Thursday 3 December 2026 (any time zone), "
    "except items tagged Wed/Tue. Scenes are drawn, not photographs.  HOW SURE: OFFICIAL — an authority's own word · "
    "CONFIRMED — 2+ major outlets · REPORTED — one outlet · CLAIM — one side's word, unverified.")

# ---------------------------------------------------------------- illustrations
# Each draws a flat scene inside (x, y, w, h). Simple shapes, 3-5 colours.

def _sky(d, x, y, w, h, top, bot):
    d.rectangle([x, y, x + w, y + h // 2], fill=top)
    d.rectangle([x, y + h // 2, x + w, y + h], fill=bot)

def _building(d, x, y, w, h, body, roof):
    d.rectangle([x, y + h * 0.25, x + w, y + h], fill=body)
    d.polygon([(x, y + h * 0.25), (x + w / 2, y), (x + w, y + h * 0.25)],
              fill=roof)

def _columns(d, x, y, w, h, n, col):
    cw = w / n
    for i in range(n):
        cx = x + i * cw + cw * 0.18
        d.rectangle([cx, y, cx + cw * 0.64, y + h], fill=col)

def _smoke(d, x, y, r, col=(120, 120, 120)):
    for dx, dy, rr in ((0, 0, r), (r, -r * 0.7, r * 0.8), (-r, -r * 0.6, r * 0.7)):
        d.ellipse([x + dx - rr, y + dy - rr, x + dx + rr, y + dy + rr],
                  fill=col)

def illus_kyiv(d, x, y, w, h):
    _sky(d, x, y, w, h, (44, 62, 80), (232, 164, 76))
    d.ellipse([x + w * 0.58, y + h * 0.08, x + w * 0.70, y + h * 0.20],
              fill=(240, 200, 90))
    _building(d, x + w * 0.12, y + h * 0.30, w * 0.76, h * 0.62,
              (238, 226, 200), (120, 90, 60))
    _columns(d, x + w * 0.20, y + h * 0.52, w * 0.60, h * 0.40, 5,
             (210, 196, 168))
    d.rectangle([x + w * 0.30, y + h * 0.55, x + w * 0.38, y + h * 0.63],
                fill=(40, 40, 40))
    d.rectangle([x + w * 0.62, y + h * 0.55, x + w * 0.70, y + h * 0.63],
                fill=(40, 40, 40))
    d.line([x + w * 0.30, y + h * 0.55, x + w * 0.38, y + h * 0.63],
           fill=(240, 240, 240), width=2)
    d.line([x + w * 0.38, y + h * 0.55, x + w * 0.30, y + h * 0.63],
           fill=(240, 240, 240), width=2)
    _smoke(d, x + w * 0.16, y + h * 0.28, 7)
    d.polygon([(x + w * 0.86, y + h * 0.80), (x + w * 0.90, y + h * 0.68),
               (x + w * 0.94, y + h * 0.80)], fill=(230, 110, 30))
    d.rectangle([x, y + h * 0.92, x + w, y + h], fill=(90, 70, 55))

def illus_train(d, x, y, w, h):
    _sky(d, x, y, w, h, (158, 196, 222), (214, 228, 238))
    d.rectangle([x, y + h * 0.62, x + w, y + h * 0.72], fill=(200, 60, 50))
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(120, 118, 110))
    d.rounded_rectangle([x + w * 0.06, y + h * 0.30, x + w * 0.62,
                         y + h * 0.62], radius=6, fill=(38, 110, 60))
    for i in range(4):
        wx = x + w * (0.11 + i * 0.13)
        d.rectangle([wx, y + h * 0.38, wx + w * 0.09, y + h * 0.52],
                    fill=(255, 240, 180))
    d.rectangle([x + w * 0.66, y + h * 0.18, x + w * 0.94, y + h * 0.72],
                fill=(222, 205, 170))
    d.polygon([(x + w * 0.66, y + h * 0.18), (x + w * 0.80, y + h * 0.06),
               (x + w * 0.94, y + h * 0.18)], fill=(150, 60, 50))
    d.line([x + w * 0.70, y + h * 0.06, x + w * 0.70, y + h * 0.18],
           fill=(60, 60, 60), width=2)
    d.rectangle([x + w * 0.67, y + h * 0.06, x + w * 0.74, y + h * 0.11],
                fill=(220, 40, 40))
    d.line([x, y + h * 0.80, x + w, y + h * 0.80], fill=(70, 70, 70), width=3)
    d.line([x, y + h * 0.88, x + w, y + h * 0.88], fill=(70, 70, 70), width=3)

def illus_2c(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 38, 66))
    for sx, sy in ((0.12, 0.14), (0.30, 0.08), (0.85, 0.12), (0.68, 0.06)):
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 3, y + h * sy + 3],
                  fill=(255, 255, 255))
    cx, cy, r = x + w * 0.34, y + h * 0.52, h * 0.34
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(52, 130, 200))
    d.ellipse([cx - r * 0.55, cy - r * 0.7, cx + r * 0.1, cy - r * 0.1],
              fill=(90, 170, 90))
    d.ellipse([cx - r * 0.1, cy + r * 0.15, cx + r * 0.6, cy + r * 0.7],
              fill=(90, 170, 90))
    tx = x + w * 0.72
    d.rounded_rectangle([tx, y + h * 0.12, tx + w * 0.10, y + h * 0.78],
                        radius=5, fill=(245, 245, 245))
    d.rectangle([tx + 2, y + h * 0.30, tx + w * 0.10 - 2, y + h * 0.76],
                fill=(220, 40, 40))
    d.ellipse([tx - w * 0.02, y + h * 0.72, tx + w * 0.12, y + h * 0.92],
              fill=(220, 40, 40))

def illus_boat(d, x, y, w, h):
    _sky(d, x, y, w, h, (140, 190, 220), (200, 220, 235))
    d.ellipse([x + w * 0.76, y + h * 0.06, x + w * 0.90, y + h * 0.20],
              fill=(250, 220, 130))
    d.rectangle([x, y + h * 0.58, x + w, y + h], fill=(38, 110, 170))
    for wy in (0.62, 0.74, 0.86):
        for wx in (0.05, 0.30, 0.55, 0.80):
            d.arc([x + w * wx, y + h * wy, x + w * (wx + 0.16),
                   y + h * (wy + 0.10)], 200, 340, fill=(255, 255, 255),
                  width=2)
    d.polygon([(x + w * 0.14, y + h * 0.52), (x + w * 0.86, y + h * 0.52),
               (x + w * 0.74, y + h * 0.74), (x + w * 0.26, y + h * 0.74)],
              fill=(150, 100, 55))
    d.rectangle([x + w * 0.30, y + h * 0.40, x + w * 0.70, y + h * 0.52],
                fill=(120, 80, 45))
    d.line([x + w * 0.50, y + h * 0.16, x + w * 0.50, y + h * 0.42],
           fill=(80, 60, 40), width=2)
    d.ellipse([x + w * 0.80, y + h * 0.30, x + w * 0.94, y + h * 0.44],
              outline=(220, 40, 40), width=4)
    d.ellipse([x + w * 0.84, y + h * 0.34, x + w * 0.90, y + h * 0.40],
              outline=(255, 255, 255), width=2)

def illus_epstein(d, x, y, w, h):
    _sky(d, x, y, w, h, (168, 200, 226), (220, 228, 236))
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(110, 130, 110))
    bx, bw = x + w * 0.16, w * 0.68
    d.rectangle([bx, y + h * 0.52, bx + bw, y + h * 0.80], fill=(245, 242, 235))
    d.pieslice([bx + bw * 0.28, y + h * 0.16, bx + bw * 0.72, y + h * 0.56],
               180, 360, fill=(245, 242, 235))
    d.rectangle([bx + bw * 0.47, y + h * 0.08, bx + bw * 0.53, y + h * 0.20],
                fill=(245, 242, 235))
    _columns(d, bx + bw * 0.10, y + h * 0.56, bw * 0.80, h * 0.24, 5,
             (210, 206, 196))
    d.rounded_rectangle([x + w * 0.68, y + h * 0.55, x + w * 0.96,
                         y + h * 0.92], radius=3, fill=(255, 255, 255))
    d.line([x + w * 0.72, y + h * 0.63, x + w * 0.92, y + h * 0.63],
           fill=(90, 90, 90), width=2)
    d.line([x + w * 0.72, y + h * 0.70, x + w * 0.92, y + h * 0.70],
           fill=(90, 90, 90), width=2)
    d.ellipse([x + w * 0.76, y + h * 0.76, x + w * 0.88, y + h * 0.88],
              fill=(163, 22, 33))

def illus_court(d, x, y, w, h):
    _sky(d, x, y, w, h, (190, 205, 220), (228, 232, 238))
    _building(d, x + w * 0.10, y + h * 0.26, w * 0.58, h * 0.66,
              (235, 224, 198), (140, 100, 70))
    _columns(d, x + w * 0.16, y + h * 0.50, w * 0.46, h * 0.42, 4,
             (205, 192, 164))
    d.rectangle([x + w * 0.70, y + h * 0.55, x + w * 0.94, y + h * 0.72],
                fill=(255, 255, 255))
    d.ellipse([x + w * 0.78, y + h * 0.58, x + w * 0.86, y + h * 0.66],
              fill=(220, 40, 40))
    d.pieslice([x + w * 0.78, y + h * 0.62, x + w * 0.86, y + h * 0.70],
               0, 180, fill=(40, 80, 180))
    d.line([x + w * 0.74, y + h * 0.78, x + w * 0.92, y + h * 0.84],
           fill=(120, 80, 40), width=5)
    d.rectangle([x + w * 0.86, y + h * 0.66, x + w * 0.98, y + h * 0.76],
                fill=(90, 60, 30))

def illus_brent(d, x, y, w, h):
    _sky(d, x, y, w, h, (60, 80, 100), (200, 140, 70))
    d.ellipse([x + w * 0.80, y + h * 0.08, x + w * 0.94, y + h * 0.22],
              fill=(250, 210, 120))
    d.rectangle([x, y + h * 0.60, x + w, y + h], fill=(30, 60, 90))
    d.polygon([(x + w * 0.06, y + h * 0.52), (x + w * 0.72, y + h * 0.52),
               (x + w * 0.64, y + h * 0.68), (x + w * 0.14, y + h * 0.68)],
              fill=(40, 40, 45))
    for i, c in enumerate(((200, 60, 50), (60, 120, 180), (220, 180, 60))):
        d.rectangle([x + w * (0.12 + i * 0.17), y + h * 0.38,
                     x + w * (0.26 + i * 0.17), y + h * 0.52], fill=c)
    d.ellipse([x + w * 0.76, y + h * 0.30, x + w * 0.94, y + h * 0.48],
              fill=(20, 20, 20))
    for a in range(0, 360, 45):
        import math
        r1, r2 = w * 0.09, w * 0.13
        cx, cy = x + w * 0.85, y + h * 0.39
        d.line([cx + r1 * math.cos(math.radians(a)),
                cy + r1 * math.sin(math.radians(a)),
                cx + r2 * math.cos(math.radians(a)),
                cy + r2 * math.sin(math.radians(a))], fill=(20, 20, 20),
               width=3)

def illus_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(110, 125, 140))
    d.ellipse([x + w * 0.08, y + h * 0.04, x + w * 0.38, y + h * 0.20],
              fill=(80, 90, 100))
    d.ellipse([x + w * 0.58, y + h * 0.02, x + w * 0.92, y + h * 0.18],
              fill=(80, 90, 100))
    for i in range(14):
        rx = x + w * (0.04 + 0.07 * i)
        d.line([rx, y + h * 0.24, rx - 4, y + h * 0.40], fill=(200, 210, 225),
               width=2)
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(150, 130, 100))
    for i, tx in enumerate((0.08, 0.42, 0.72)):
        d.polygon([(x + w * tx, y + h * 0.72),
                   (x + w * (tx + 0.13), y + h * 0.44),
                   (x + w * (tx + 0.26), y + h * 0.72)],
                  fill=(222, 205, 165))
        d.line([x + w * (tx + 0.13), y + h * 0.44, x + w * (tx + 0.13),
                y + h * 0.34], fill=(90, 70, 50), width=2)
    d.ellipse([x + w * 0.30, y + h * 0.80, x + w * 0.70, y + h * 0.90],
              fill=(90, 120, 150))

def illus_clipper(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(8, 16, 32))
    for sx, sy in ((0.08, 0.10), (0.25, 0.06), (0.55, 0.12), (0.80, 0.08),
                   (0.92, 0.30), (0.15, 0.35), (0.45, 0.28)):
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 3, y + h * sy + 3],
                  fill=(255, 255, 255))
    cx, cy, r = x + w * 0.16, y + h * 0.74, 14
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(52, 130, 200))
    d.ellipse([cx - r * 0.5, cy - r * 0.6, cx + r * 0.3, cy - r * 0.1],
              fill=(90, 170, 90))
    d.arc([x + w * 0.10, y + h * 0.10, x + w * 0.90, y + h * 0.75], 300, 60,
          fill=(240, 200, 90), width=2)
    px, py = x + w * 0.62, y + h * 0.30
    d.rectangle([px - 4, py - 3, px + 4, py + 3], fill=(220, 220, 220))
    d.rectangle([px - 26, py - 6, px - 6, py + 6], fill=(200, 160, 60))
    d.rectangle([px + 6, py - 6, px + 26, py + 6], fill=(200, 160, 60))
    d.line([px, py + 3, px, py + 12], fill=(220, 220, 220), width=2)

def illus_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 220, 195))
    s = min(w, h) * 0.62
    bx, by = x + (w - s) / 2, y + h * 0.06
    cs = s / 8
    for r in range(8):
        for c in range(8):
            if (r + c) % 2 == 0:
                d.rectangle([bx + c * cs, by + r * cs,
                             bx + (c + 1) * cs, by + (r + 1) * cs],
                            fill=(60, 45, 35))
    d.ellipse([bx + 2 * cs, by + 1 * cs, bx + 3 * cs, by + 2 * cs],
              fill=(245, 245, 245))
    d.ellipse([bx + 5 * cs, by + 5 * cs, bx + 6 * cs, by + 6 * cs],
              fill=(30, 30, 30))
    d.ellipse([x + w * 0.78, y + h * 0.72, x + w * 0.96, y + h * 0.94],
              fill=(255, 255, 255), outline=(40, 40, 40), width=2)
    d.line([x + w * 0.87, y + h * 0.83, x + w * 0.87, y + h * 0.75],
           fill=(40, 40, 40), width=2)
    d.line([x + w * 0.87, y + h * 0.83, x + w * 0.92, y + h * 0.86],
           fill=(40, 40, 40), width=2)

def illus_parliament(d, x, y, w, h):
    _sky(d, x, y, w, h, (150, 185, 215), (215, 225, 235))
    bx, bw = x + w * 0.10, w * 0.80
    d.rectangle([bx, y + h * 0.48, bx + bw, y + h * 0.86],
                fill=(178, 120, 80))
    d.pieslice([bx + bw * 0.36, y + h * 0.22, bx + bw * 0.64, y + h * 0.52],
               180, 360, fill=(178, 120, 80))
    _columns(d, bx + bw * 0.08, y + h * 0.52, bw * 0.84, h * 0.34, 7,
             (205, 165, 130))
    d.rectangle([x, y + h * 0.86, x + w, y + h], fill=(120, 140, 110))
    d.rectangle([x + w * 0.72, y + h * 0.60, x + w * 0.94, y + h * 0.86],
                fill=(40, 90, 160))
    d.rectangle([x + w * 0.79, y + h * 0.57, x + w * 0.87, y + h * 0.61],
                fill=(255, 255, 255))
    d.line([x + w * 0.80, y + h * 0.48, x + w * 0.82, y + h * 0.57],
           fill=(255, 255, 255), width=2)

def illus_riyadh(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 28, 48))
    for sx, sy in ((0.10, 0.10), (0.30, 0.06), (0.85, 0.12), (0.65, 0.05)):
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 3, y + h * sy + 3],
                  fill=(255, 255, 255))
    tx, tw = x + w * 0.36, w * 0.28
    d.rectangle([tx, y + h * 0.14, tx + tw, y + h * 0.92], fill=(70, 110, 150))
    for r in range(6):
        for c in range(3):
            if (r + c) % 2 == 0:
                d.rectangle([tx + 5 + c * tw / 3, y + h * (0.18 + r * 0.12),
                             tx + 5 + (c + 1) * tw / 3 - 4,
                             y + h * (0.26 + r * 0.12)], fill=(250, 220, 130))
    d.polygon([(tx + tw * 0.3, y + h * 0.30), (tx + tw * 0.7, y + h * 0.30),
               (tx + tw * 0.5, y + h * 0.18)], fill=(240, 130, 40))
    d.line([tx + tw * 0.5, y + h * 0.30, tx + tw * 0.85, y + h * 0.55],
           fill=(240, 130, 40), width=3)
    d.line([tx + tw * 0.5, y + h * 0.30, tx + tw * 0.15, y + h * 0.52],
           fill=(240, 130, 40), width=3)
    d.rectangle([x, y + h * 0.92, x + w, y + h], fill=(50, 50, 55))

def illus_haiti(d, x, y, w, h):
    _sky(d, x, y, w, h, (170, 195, 220), (225, 225, 220))
    for i, (bx, bw, bh) in enumerate(((0.04, 0.20, 0.42), (0.28, 0.24, 0.55),
                                      (0.56, 0.20, 0.46), (0.80, 0.18, 0.38))):
        d.rectangle([x + w * bx, y + h * (0.86 - bh), x + w * (bx + bw),
                     y + h * 0.86], fill=(190 - i * 12, 175 - i * 10, 150))
    d.rectangle([x, y + h * 0.86, x + w, y + h], fill=(100, 95, 85))
    d.rounded_rectangle([x + w * 0.18, y + h * 0.52, x + w * 0.82,
                         y + h * 0.80], radius=4, fill=(90, 110, 80))
    d.rectangle([x + w * 0.60, y + h * 0.40, x + w * 0.82, y + h * 0.54],
                fill=(110, 130, 100))
    d.rectangle([x + w * 0.64, y + h * 0.44, x + w * 0.78, y + h * 0.52],
                fill=(180, 210, 230))
    for wx in (0.28, 0.68):
        d.ellipse([x + w * wx, y + h * 0.74, x + w * (wx + 0.10),
                   y + h * 0.86], fill=(30, 30, 30))

def illus_california(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 135, 150))
    d.ellipse([x + w * 0.06, y + h * 0.06, x + w * 0.42, y + h * 0.26],
              fill=(85, 95, 105))
    d.ellipse([x + w * 0.55, y + h * 0.02, x + w * 0.95, y + h * 0.22],
              fill=(85, 95, 105))
    for i in range(12):
        rx = x + w * (0.05 + 0.08 * i)
        d.line([rx, y + h * 0.30, rx - 3, y + h * 0.44], fill=(210, 220, 235),
               width=2)
    d.polygon([(x, y + h * 0.72), (x + w * 0.30, y + h * 0.48),
               (x + w * 0.62, y + h * 0.72)], fill=(110, 140, 90))
    d.polygon([(x + w * 0.45, y + h * 0.72), (x + w * 0.75, y + h * 0.52),
               (x + w, y + h * 0.72)], fill=(90, 120, 80))
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(140, 120, 90))
    d.line([x + w * 0.10, y + h * 0.86, x + w * 0.90, y + h * 0.78],
           fill=(230, 230, 230), width=2)

ILLUS = [illus_kyiv, illus_train, illus_2c, illus_boat, illus_epstein,
         illus_court, illus_brent, illus_gaza, illus_clipper, illus_chess,
         illus_parliament, illus_riyadh, illus_haiti, illus_california]

# ---------------------------------------------------------------- map
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-75, 72), (-60, 60),
     (-75, 45), (-90, 30), (-97, 26), (-105, 20), (-115, 30), (-125, 40),
     (-140, 60), (-165, 60)],
    [(-80, 10), (-60, 5), (-40, -5), (-35, -15), (-50, -30), (-65, -45),
     (-70, -55), (-75, -40), (-80, -20), (-80, 0)],
    [(-10, 36), (0, 44), (10, 45), (20, 40), (28, 36), (30, 42), (20, 50),
     (10, 55), (0, 58), (-5, 50), (-10, 43)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28),
     (40, 15), (48, 11), (40, 0), (35, -15), (30, -25), (20, -35), (15, -25),
     (12, -10), (8, 4), (-8, 4)],
    [(30, 42), (40, 45), (50, 50), (60, 55), (70, 60), (90, 70), (110, 75),
     (130, 72), (150, 70), (170, 66), (160, 60), (140, 50), (130, 42),
     (120, 35), (110, 25), (100, 15), (90, 10), (80, 8), (70, 15), (60, 25),
     (50, 30), (40, 36)],
    [(113, -22), (130, -12), (142, -11), (150, -22), (150, -37), (140, -38),
     (130, -32), (115, -35), (113, -25)],
]
# scene number -> (lon, lat); 3 is global, 9 flies past Earth: no pin
PINS = {1: (30, 50), 2: (116, 40), 4: (-17, 20), 5: (-77, 39), 6: (127, 37),
        7: (56, 26), 8: (34, 31), 10: (6, 46), 11: (77, 28), 12: (47, 25),
        13: (-72, 18), 14: (-119, 34)}

def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(205, 225, 235))
    def px(lon, lat):
        return (x + (lon + 180) / 360 * w, y + (75 - lat) / 130 * h)
    for poly in CONTINENTS:
        d.polygon([px(lo, la) for lo, la in poly], fill=(178, 196, 158),
                  outline=(150, 170, 135))
    f = F("sans_b", 9)
    for num, (lo, la) in PINS.items():
        cx, cy = px(lo, la)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        tw = d.textlength(str(num), font=f)
        d.text((cx - tw / 2, cy - 5), str(num), font=f, fill=(255, 255, 255))

# ---------------------------------------------------------------- layout
def draw_card(d, x, y, w, scene, img_h, hl_size, deck_size, tag_pos="br"):
    num, region, topic, headline, deck, source, chip_label, itag, tfill = scene
    ILLUS[num - 1](d, x, y, w, img_h)
    tw = d.textlength(itag, font=F("sans_b", 10)) + 10
    if tag_pos == "br":
        tag(d, x + w - tw, y + img_h - 14, itag, tfill)
    elif tag_pos == "tr":
        tag(d, x + w - tw, y, itag, tfill)
    else:
        tag(d, x, y + img_h - 14, itag, tfill)
    ty = y + img_h + 5
    f_tag = F("sans_b", 10)
    tag_txt = f"{num} · {region} · {topic}"
    while d.textlength(tag_txt, font=f_tag) > w and f_tag.size > 7:
        f_tag = F("sans_b", f_tag.size - 1)
    d.text((x, ty), tag_txt, font=f_tag, fill=RED)
    hy = ty + 14
    f_hl = F("serif_b", hl_size)
    lines = wrap(d, headline, f_hl, w)
    while len(lines) > 2 and hl_size > 12:
        hl_size -= 1
        f_hl = F("serif_b", hl_size)
        lines = wrap(d, headline, f_hl, w)
    if len(lines) > 2:
        lines = lines[:2]
        lines[1] = lines[1][:-2].rstrip() + "…"
    for i, ln in enumerate(lines):
        d.text((x, hy + i * (hl_size + 4)), ln, font=f_hl, fill=INK)
    dy = hy + len(lines) * (hl_size + 4) + 2
    f_dk = F("sans", deck_size)
    dlines = wrap(d, deck, f_dk, w)
    while len(dlines) > 2 and deck_size > 9:
        deck_size -= 1
        f_dk = F("sans", deck_size)
        dlines = wrap(d, deck, f_dk, w)
    if len(dlines) > 2:
        dlines = dlines[:2]
        dlines[1] = dlines[1][:-2].rstrip() + "…"
    for i, ln in enumerate(dlines):
        d.text((x, dy + i * (deck_size + 4)), ln, font=f_dk, fill=(60, 60, 60))
    sy = dy + len(dlines) * (deck_size + 4) + 3
    f_src = F("sans", 9)
    f_ch = F("sans_b", 9)
    cw = int(d.textlength(chip_label, font=f_ch)) + 10
    src_txt = "SOURCE: " + source
    if d.textlength(src_txt, font=f_src) + cw + 4 > w:
        src_txt = "SOURCE: " + source.split(" / ")[0]
    d.text((x, sy), src_txt, font=f_src, fill=GREY)
    chip(d, x + w - cw, sy - 1, chip_label)
    return sy + 13

def all_sources():
    srcs = set()
    for s in SCENES:
        for p in s[5].split(" / "):
            srcs.add(p.strip())
    for _, _, s in ALSO:
        srcs.add(s.strip())
    return srcs

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    n_src = len(all_sources())
    n_stories = len(SCENES) + len(ALSO)

    # masthead
    d.rectangle([0, 0, W, 50], fill=NAVY)
    d.text((24, 14), "THE WORLD IN ONE DAY", font=F("sans_b", 20),
           fill=(212, 175, 55))
    counts = f"{n_stories} STORIES · 11 REGIONS · 14 SCENES · {n_src} SOURCES"
    cw = d.textlength(counts, font=F("sans_b", 12))
    d.text((W - 24 - cw, 17), counts, font=F("sans_b", 12),
           fill=(235, 235, 235))

    # date + subhead
    d.text((24, 58), "Thursday 3 December 2026", font=F("serif_b", 52),
           fill=INK)
    d.text((24, 116), "Kyiv counts 24 dead  ·  Kim ends Beijing visit  ·  "
           "UN charges war crimes  ·  Clipper flies by Earth tonight",
           font=F("serif_i", 15), fill=(139, 0, 0))

    # numbers strip
    y0, y1 = 138, 174
    d.rectangle([24, y0, W - 24, y1], fill=NAVY)
    cw = (W - 48) / len(NUMBERS)
    for i, (num, lab) in enumerate(NUMBERS):
        cx = 24 + cw * i
        if i:
            d.line([cx, y0 + 6, cx, y1 - 6], fill=(90, 120, 150), width=1)
        f_n = F("serif_b", 22)
        tw = d.textlength(num, font=f_n)
        d.text((cx + (cw - tw) / 2, y0 + 2), num, font=f_n,
               fill=(255, 255, 255))
        f_l = F("sans", 9)
        tw = d.textlength(lab, font=f_l)
        d.text((cx + (cw - tw) / 2, y0 + 25), lab, font=f_l,
               fill=(190, 200, 210))

    # timeline strip
    tl = [("OVERNIGHT", "Kyiv toll hits 24"), ("MORNING", "Kim leaves Beijing"),
          ("MIDDAY", "UN report lands"), ("AFTERNOON", "Brent tops $96"),
          ("EVENING", "Rajya Sabha votes"), ("TONIGHT", "Clipper flies by")]
    x = 24
    y = 182
    f_t, f_x = F("sans_b", 10), F("sans", 10)
    for t, txt in tl:
        d.text((x, y), t, font=f_t, fill=RED)
        x += d.textlength(t, font=f_t) + 4
        d.text((x, y), txt, font=f_x, fill=(70, 70, 70))
        x += d.textlength(txt, font=f_x) + 14

    # row A: scenes 1-3 (large)
    yA = 196
    card_w = (W - 48 - 16) / 3
    tag_pos_a = {1: "tr", 2: "br", 3: "br"}
    for i, s in enumerate(SCENES[:3]):
        draw_card(d, 24 + i * (card_w + 8), yA, card_w, s, 104, 16, 11,
                  tag_pos_a[s[0]])
    d.line([24, 413, W - 24, 413], fill=LINE, width=1)

    # row B: scenes 4-8
    yB = 419
    card_w = (W - 48 - 32) / 5
    tag_pos_b = {4: "br", 5: "tr", 6: "tr", 7: "br", 8: "tr"}
    for i, s in enumerate(SCENES[3:8]):
        draw_card(d, 24 + i * (card_w + 8), yB, card_w, s, 72, 14, 10,
                  tag_pos_b[s[0]])
    d.line([24, 597, W - 24, 597], fill=LINE, width=1)

    # row C: scenes 9-14
    yC = 603
    card_w = (W - 48 - 40) / 6
    tag_pos_c = {9: "tr", 10: "bl", 11: "tr", 12: "br", 13: "br", 14: "br"}
    for i, s in enumerate(SCENES[8:14]):
        draw_card(d, 24 + i * (card_w + 8), yC, card_w, s, 56, 12, 10,
                  tag_pos_c[s[0]])
    d.line([24, 760, W - 24, 760], fill=LINE, width=1)

    # map + ALSO list
    yM = 766
    d.text((24, yM), "WHERE IT HAPPENED", font=F("sans_b", 12), fill=INK)
    draw_map(d, 24, yM + 18, 290, 112)
    d.text((24, yM + 134),
           "Pins 1–14 are the pictured stories.\n3 is everywhere; 9 flies past Earth tonight.",
           font=F("sans", 9), fill=GREY)
    ax = 330
    d.text((ax, yM), "AND ALSO — STORIES 15–44", font=F("sans_b", 12),
           fill=INK)
    f_a = F("sans", 10)
    col_w = (W - 24 - ax - 12) / 2
    for idx, (num, txt, src) in enumerate(ALSO):
        col = idx // 15
        row = idx % 15
        ix = ax + col * (col_w + 12)
        iy = yM + 18 + row * 11
        item = f"{num}  {txt} — {src}"
        f = f_a
        if d.textlength(item, font=f) > col_w:
            f = F("sans", 9)
        if d.textlength(item, font=f) > col_w:
            while d.textlength(item + "…", font=f) > col_w and len(item) > 10:
                item = item[:-2]
            item += "…"
        d.text((ix, iy), item, font=f, fill=(40, 40, 40))

    # date check + disclaimer
    yD = 956
    d.rectangle([24, yD, 30, yD + 26], fill=RED)
    f_dc = F("sans_b", 10)
    for i, ln in enumerate(wrap(d, DATE_CHECK, f_dc, W - 48 - 12)):
        d.text((36, yD + 1 + i * 13), ln, font=f_dc, fill=(139, 0, 0))
    f_di = F("sans", 9)
    for i, ln in enumerate(wrap(d, DISCLAIMER, f_di, W - 48)):
        d.text((24, yD + 30 + i * 12), ln, font=f_di, fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png", os.path.getsize("entry.png"), "bytes;",
          n_stories, "stories,", n_src, "sources")

if __name__ == "__main__":
    main()
