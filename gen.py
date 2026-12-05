#!/usr/bin/env python3
"""Ivory Ledger Nine - Friday 4 December 2026 world news broadsheet.

Renders entry.png (1024x1024) at build time with Pillow.
Layout: asymmetric ledger - dark masthead block, one tall lead panel
beside two stacked leads, ten scene cards, dark world-map panel and
a two-column ALSO ledger. 29 stories: 3 leads + 10 scenes + 16 also.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
IVORY = (243, 234, 216)
PAPER = (250, 246, 236)
INK = (20, 33, 61)
TEAL = (13, 59, 58)
RUST = (154, 52, 32)
GOLD = (222, 168, 52)
PLUM = (74, 38, 74)
RED = (178, 34, 34)
CREAM = (252, 248, 238)
GREY = (70, 66, 60)

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(size, bold=True, serif=False):
    path = SERIF if serif else (BOLD if bold else SANS)
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, fill, max_w, leading):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def burst(draw, cx, cy, r, fill):
    pts = []
    for i in range(16):
        ang = i * 3.14159 / 8
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * __import__("math").cos(ang),
                    cy + rad * __import__("math").sin(ang)))
    draw.polygon(pts, fill=fill)


def icon(draw, kind, x, y, w, h, fg, bg):
    draw.rectangle([x, y, x + w, y + h], fill=bg)
    cx, cy = x + w // 2, y + h // 2
    if kind == "factory":
        draw.rectangle([x + 18, y + 16, x + w - 18, y + h - 6], fill=fg)
        draw.rectangle([x + 26, y + 4, x + 36, y + 18], fill=fg)
        draw.rectangle([x + w - 38, y + 4, x + w - 28, y + 18], fill=fg)
        burst(draw, cx, cy + 2, 13, GOLD)
    elif kind == "tents":
        for dx in (-46, 0, 46):
            draw.polygon([(cx + dx - 22, y + h - 12), (cx + dx, y + 8),
                          (cx + dx + 22, y + h - 12)], fill=fg)
        draw.line([x + 8, y + h - 6, x + w - 8, y + h - 6], fill=(40, 110, 180), width=4)
    elif kind == "chat":
        draw.rounded_rectangle([x + 22, y + 6, cx + 6, y + h - 14], 8, fill=fg)
        draw.rounded_rectangle([cx - 6, y + 14, x + w - 22, y + h - 6], 8, fill=GOLD)
        draw.line([x + 34, y + 16, cx - 4, y + 16], fill=bg, width=4)
        draw.line([cx + 6, y + 24, x + w - 34, y + 24], fill=INK, width=4)
    elif kind == "bank":
        draw.polygon([(cx - 52, y + 14), (cx, y + 3), (cx + 52, y + 14)], fill=fg)
        for dx in (-40, -14, 14, 40):
            draw.rectangle([cx + dx - 5, y + 17, cx + dx + 5, y + h - 10], fill=fg)
        draw.rectangle([cx - 54, y + h - 9, cx + 54, y + h - 4], fill=fg)
    elif kind == "coin":
        draw.ellipse([cx - 52, cy - 16, cx - 20, cy + 16], fill=GOLD, outline=fg, width=3)
        draw.text((cx - 44, cy - 12), "B", font=font(22), fill=INK)
        draw.line([cx - 8, y + 8, cx + 22, y + 20, cx + 48, y + h - 8], fill=RED, width=5)
        draw.polygon([(cx + 48, y + h - 4), (cx + 36, y + h - 8), (cx + 46, y + h - 18)], fill=RED)
    elif kind == "chip":
        draw.rectangle([cx - 20, cy - 14, cx + 20, cy + 14], fill=fg)
        draw.rectangle([cx - 10, cy - 7, cx + 10, cy + 7], fill=GOLD)
        for dx in (-14, 0, 14):
            draw.line([cx + dx, cy - 14, cx + dx, cy - 20], fill=fg, width=3)
            draw.line([cx + dx, cy + 14, cx + dx, cy + 20], fill=fg, width=3)
        draw.line([cx - 52, cy, cx - 20, cy], fill=fg, width=3)
        draw.line([cx + 20, cy, cx + 52, cy], fill=fg, width=3)
    elif kind == "court":
        draw.line([cx, y + 5, cx, y + h - 8], fill=fg, width=4)
        draw.line([cx - 46, y + 12, cx + 46, y + 12], fill=fg, width=4)
        for sx in (cx - 46, cx + 46):
            draw.line([sx, y + 12, sx - 14, y + 26], fill=fg, width=3)
            draw.line([sx, y + 12, sx + 14, y + 26], fill=fg, width=3)
            draw.arc([sx - 16, y + 18, sx + 16, y + 36], 0, 180, fill=fg, width=4)
    elif kind == "sub":
        draw.ellipse([cx - 58, cy - 2, cx + 58, cy + 16], fill=fg)
        draw.rectangle([cx - 12, cy - 16, cx + 14, cy], fill=fg)
        draw.polygon([(cx + 52, cy + 7), (cx + 66, cy - 4), (cx + 66, cy + 18)], fill=fg)
        for dx in (-34, -12, 10, 32):
            draw.ellipse([cx + dx - 4, cy + 3, cx + dx + 4, cy + 11], fill=GOLD)
    elif kind == "missile":
        draw.line([x + 24, y + h - 8, cx + 30, y + 10], fill=fg, width=7)
        draw.polygon([(cx + 30, y + 4), (cx + 44, y + 16), (cx + 24, y + 18)], fill=RED)
        burst(draw, cx + 44, y + 12, 11, GOLD)
        draw.arc([cx - 58, y + 2, cx + 20, y + h + 22], 180, 320, fill=TEAL, width=5)
    elif kind == "ship":
        draw.polygon([(cx - 56, cy + 6), (cx + 56, cy + 6), (cx + 42, cy + 18),
                      (cx - 42, cy + 18)], fill=fg)
        for i, col in enumerate((RUST, TEAL, GOLD, PLUM)):
            draw.rectangle([cx - 48 + i * 25, cy - 10, cx - 26 + i * 25, cy + 5], fill=col)
        draw.line([x + 10, y + h - 4, x + w - 10, y + h - 4], fill=(40, 110, 180), width=4)


SCENES = [
    ("4 · UKRAINE · WAR", "Explosives plant hit", "factory", TEAL,
     "Sverdlov plant struck overnight. Reuters"),
    ("5 · GAZA · AID", "Disaster-zone camps", "tents", (32, 84, 120),
     "Higher ground urged Fri. Anadolu"),
    ("6 · TRANSCRIPT ROW", "Ambassadors summoned", "chat", PLUM,
     "UK envoy: transcript fake. Reuters · AP"),
    ("7 · INDIA · RATES", "RBI hikes to 6.00%", "bank", (146, 96, 16),
     "+50bp, MPC 5-1. Oct CPI 6.09%. RBI"),
    ("8 · MARKETS · CRYPTO", "Bitcoin tests $50k", "coin", (90, 60, 10),
     "~$51,100 Fri; ETF -$715.6m Thu. CoinDesk"),
    ("9 · TECH · OPENAI", "Revenue flat ~$50bn", "chip", (28, 70, 110),
     "~20% under Q4 target. WSJ"),
    ("10 · S. KOREA COURT", "Yoon term cut to 23y", "court", (110, 44, 66),
     "From 30y; Kim 23y, Yeo 10y. Reuters"),
    ("11 · N. KOREA · SUB", "Nuclear sub near done", "sub", (24, 62, 84),
     "8,700t exterior final stage. Reuters"),
    ("12 · SAUDI · HOUTHI", "Missile intercepted", "missile", (96, 74, 20),
     "Cruise missile stopped, 2nd night. SPA"),
    ("13 · SHADOW FLEET", "40 nations in Paris", "ship", (44, 84, 60),
     "France+UK lead talks. Le Monde"),
]

ALSO = [
    ("14 HORMUZ — CLAIM · AP", "3 tankers mined, burned; unverified."),
    ("15 OECD · REUTERS", "Growth 3.2% 2026, 3.3% 2027-28."),
    ("16 EU DUTIES · REUTERS", "Tyres to 24.01%, paper to 70.5%."),
    ("17 MERCOSUR · REUTERS", "Montevideo summit; Milei-Lula row."),
    ("18 HONG KONG · AP", "Ex-husband + 2 ex-in-laws: life."),
    ("19 ETHIOPIA · FANA", "Amended constitution from 8 Dec."),
    ("20 ESTONIA · DW", "Would close Baltic if attacked."),
    ("21 KYIV · REUTERS", "Mourning; power 700/1,600 MW."),
    ("22 SYRIA · SANA", "4 officers' bodies home; died Thu."),
    ("23 TRUMP G20 · AP", "Putin not expected 14-15 Dec."),
    ("24 BOLTON · REUTERS", "Sentencing 09:30 EST; 5 yrs sought."),
    ("25 JAPAN · REUTERS", "70tn yen defence plan weighed."),
    ("26 TESLA FRANCE · REUTERS", "Paris backs EU driving approval."),
    ("27 EU BANKS · REUTERS", "6 banks, 500m+ euro defence funds."),
    ("28 TESLA CHINA · REUTERS", "Upgrade rolls to China models."),
    ("29 KIOXIA · REUTERS", "US listing; 25% buyback planned."),
]

CONTINENTS = [
    # North America
    [(0.03, 0.34), (0.06, 0.20), (0.13, 0.12), (0.22, 0.10), (0.29, 0.16),
     (0.28, 0.26), (0.24, 0.33), (0.21, 0.41), (0.16, 0.44), (0.12, 0.39),
     (0.07, 0.40)],
    # South America
    [(0.21, 0.52), (0.27, 0.51), (0.30, 0.59), (0.28, 0.72), (0.24, 0.90),
     (0.21, 0.74), (0.19, 0.62)],
    # Africa
    [(0.44, 0.45), (0.52, 0.41), (0.58, 0.46), (0.57, 0.58), (0.53, 0.76),
     (0.49, 0.84), (0.46, 0.68), (0.43, 0.55)],
    # Europe
    [(0.44, 0.34), (0.45, 0.24), (0.50, 0.17), (0.56, 0.16), (0.58, 0.24),
     (0.54, 0.33), (0.49, 0.37), (0.45, 0.37)],
    # Asia
    [(0.58, 0.20), (0.68, 0.10), (0.84, 0.09), (0.93, 0.17), (0.92, 0.27),
     (0.86, 0.34), (0.81, 0.31), (0.79, 0.43), (0.73, 0.52), (0.69, 0.43),
     (0.63, 0.39), (0.59, 0.31)],
    # Australia
    [(0.81, 0.68), (0.89, 0.64), (0.94, 0.71), (0.90, 0.81), (0.82, 0.79)],
]
PINS = [(1, 0.885, 0.58), (2, 0.605, 0.17), (3, 0.185, 0.34), (4, 0.545, 0.32),
        (5, 0.56, 0.44), (6, 0.515, 0.20), (7, 0.69, 0.48), (8, 0.13, 0.24),
        (9, 0.10, 0.39), (10, 0.845, 0.39), (11, 0.855, 0.28), (12, 0.605, 0.52),
        (13, 0.452, 0.30)]


def render(path="entry.png"):
    img = Image.new("RGB", (W, H), IVORY)
    d = ImageDraw.Draw(img)
    # Masthead: gold ledger block left, dark date block right
    d.rectangle([0, 0, 656, 96], fill=GOLD)
    d.rectangle([656, 0, W, 96], fill=INK)
    d.text((18, 8), "IVORY LEDGER", font=font(46, serif=True), fill=INK)
    d.text((20, 62), "29 STORIES · 3 LEADS · 10 SCENES · 16 ALSO", font=font(16), fill=RUST)
    d.text((678, 6), "Friday", font=font(34, serif=True), fill=CREAM)
    d.text((678, 46), "4 December 2026", font=font(29), fill=GOLD)
    # KPI ticker + UTC timeline
    d.rectangle([0, 96, W, 126], fill=PAPER)
    d.rectangle([0, 96, 64, 126], fill=RED)
    d.text((10, 101), "KPI", font=font(17), fill=CREAM)
    d.text((76, 101), "Papua toll 64 · Sarov 5 dead · US payrolls -6,000 · RBI 6.00% · BTC ~$51,100",
           font=font(17), fill=INK)
    d.rectangle([0, 126, W, 150], fill=PLUM)
    d.text((16, 130), "TIMELINE: Thu night Sarov blast, disclosed Fri · overnight Ukraine strike · Fri US jobs + RBI hike (UTC day)",
           font=font(15), fill=CREAM)
    # Lead 1: tall Papua panel
    d.rectangle([0, 150, 552, 380], fill=TEAL)
    d.text((18, 160), "1 · INDONESIA · PAPUA — OFFICIAL", font=font(16), fill=GOLD)
    d.text((18, 182), "Papua toll", font=font(47, serif=True), fill=CREAM)
    d.text((18, 234), "rises to 64", font=font(47, serif=True), fill=CREAM)
    text_block(d, 18, 292,
               "Police said Friday: 62 dead in Papua + 2 in Kendari (total 64); "
               "69 injured, 11,111 displaced. Wamena: 39 dead. Riots were 1-2 Dec. Reuters · AP",
               font(17, bold=False), CREAM, 330, 21)
    for i, (mx, mh) in enumerate([(372, 104), (428, 140), (486, 90)]):
        d.polygon([(mx - 52, 380), (mx, 380 - mh), (mx + 52, 380)], fill=(22, 92, 84))
        d.polygon([(mx - 14, 380 - mh + 30), (mx, 380 - mh), (mx + 14, 380 - mh + 30)], fill=CREAM)
    for hx in (386, 446, 500):
        d.rectangle([hx, 352, hx + 30, 374], fill=GOLD)
        d.polygon([(hx - 3, 352), (hx + 15, 338), (hx + 33, 352)], fill=RUST)
    # Lead 2: Sarov
    d.rectangle([552, 150, W, 265], fill=RUST)
    d.text((570, 156), "2 · RUSSIA · SAROV — OFFICIAL", font=font(16), fill=(255, 220, 170))
    d.text((570, 174), "5 dead at Sarov", font=font(44, serif=True), fill=CREAM)
    text_block(d, 570, 224,
               "Thu-night blast disclosed Fri; powder charge at conventional site, "
               "radiation normal. Reuters · AP",
               font(16, bold=False), CREAM, 400, 18)
    burst(d, 988, 196, 24, GOLD)
    burst(d, 988, 196, 12, (255, 240, 200))
    # Lead 3: US jobs
    d.rectangle([552, 265, W, 380], fill=GOLD)
    d.text((570, 271), "3 · UNITED STATES · JOBS — OFFICIAL", font=font(16), fill=INK)
    d.text((570, 289), "Payrolls -6,000", font=font(44, serif=True), fill=INK)
    text_block(d, 570, 339,
               "Nov payrolls fell vs +90,000 expected; jobless 4.0%. Oct +144,000. Reuters · BLS",
               font(16, bold=False), INK, 430, 18)
    # Ten scene cards, two rows of five
    cw = W // 5
    for i, (tag, head, kind, col, body) in enumerate(SCENES):
        x = (i % 5) * cw
        y = 380 + (i // 5) * 150
        dark = i >= 5
        d.rectangle([x, y, x + cw, y + 150],
                    fill=INK if dark else (PAPER if i % 2 == 0 else (238, 230, 210)))
        d.rectangle([x, y, x + cw, y + 150], outline=GOLD if dark else INK, width=2)
        icon(d, kind, x + 6, y + 4, cw - 12, 30, GOLD if dark else col,
             (52, 66, 96) if dark else (226, 218, 196))
        d.text((x + 8, y + 37), tag, font=font(15), fill=GOLD if dark else col)
        hy = text_block(d, x + 8, y + 55, head, font(24),
                        CREAM if dark else INK, cw - 14, 26)
        text_block(d, x + 8, max(hy, y + 82), body, font(15, bold=False),
                   (220, 226, 238) if dark else GREY, cw - 14, 17)
    # Bottom: gold world map left, dark ALSO ledger right
    d.rectangle([0, 680, 400, 966], fill=GOLD)
    d.text((14, 688), "WORLD MAP — PINS 1-13", font=font(16), fill=INK)
    mx0, my0, mw, mh = 10, 716, 380, 236
    for poly in CONTINENTS:
        d.polygon([(mx0 + px * mw, my0 + py * mh) for px, py in poly], fill=TEAL)
    for dx, dy in [(0.79, 0.56), (0.83, 0.60), (0.87, 0.57)]:
        d.ellipse([mx0 + dx * mw - 7, my0 + dy * mh - 4, mx0 + dx * mw + 7, my0 + dy * mh + 4],
                  fill=TEAL)
    for num, px, py in PINS:
        cx, cy = mx0 + px * mw, my0 + py * mh
        d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=RED, outline=CREAM, width=2)
        label = str(num)
        tw = d.textlength(label, font=font(14))
        d.text((cx - tw / 2, cy - 9), label, font=font(14), fill=CREAM)
    d.rectangle([400, 680, W, 966], fill=INK)
    d.rectangle([400, 680, W, 708], fill=RUST)
    d.text((414, 685), "ALSO TODAY — 16 MORE STORIES", font=font(17), fill=CREAM)
    for i, (lead, body) in enumerate(ALSO):
        x = 410 + (i % 2) * 308
        y = 714 + (i // 2) * 31
        if i == 0:
            d.rectangle([x - 4, y - 2, x + 300, y + 28], fill=(92, 32, 32), outline=GOLD, width=2)
        d.text((x, y), lead, font=font(14), fill=GOLD if i == 0 else (140, 210, 200))
        d.text((x, y + 15), body, font=font(14, bold=False), fill=CREAM)
    # DATE CHECK footer
    d.rectangle([0, 966, W, H], fill=(250, 240, 214))
    d.rectangle([0, 966, W, 970], fill=RED)
    d.text((16, 972), "DATE CHECK — NOT FRIDAY NEWS (quarantine, 3 Dec or earlier):", font=font(16), fill=RED)
    d.text((16, 992),
           "Kyiv mall Thu · Hormuz 1-tanker Thu · Gaza tents Thu · Houthi debris Thu · Ethiopia amendment Thu",
           font=font(15, bold=False), fill=INK)
    img.save(path, optimize=True)
    return path


if __name__ == "__main__":
    print(render())
