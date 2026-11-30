#!/usr/bin/env python3
"""Draw a dense one-page world-news front page for Sunday 29 November 2026.

Thirty-seven verified stories from that one day, arranged the way a picture
editor would: three big stories on top, ten pictured stories in the middle,
and the remaining twenty-four listed by region at the bottom, with a numbers
panel, a map panel and a date-check strip that keeps out stories from other
days.  Everything is drawn from scratch with Pillow; no photos, no network,
no clock, no randomness, so two runs write byte-identical PNGs.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

NAVY = (15, 42, 74)
NAVY2 = (23, 58, 96)
RED = (178, 34, 44)
GOLD = (201, 162, 39)
INK = (17, 17, 17)
GREY = (92, 92, 92)
LGREY = (220, 220, 220)
CREAM = (250, 244, 228)
SKY = (214, 232, 244)
TEAL = (14, 122, 107)
PURPLE = (107, 63, 160)
ORANGE = (214, 106, 30)
GREEN = (30, 122, 52)
BROWN = (146, 94, 42)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()


def split_lines(d, text, f, maxw):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, f, fill, maxw, lh, limit=4):
    lines = split_lines(d, text, f, maxw)[:limit]
    for line in lines:
        d.text((x, y), line, font=f, fill=fill)
        y += lh
    return y


def badge(d, x, y, num, colour):
    d.ellipse([x, y, x + 20, y + 20], fill=colour, outline=(255, 255, 255), width=2)
    label = str(num)
    f = font(SANSB, 11 if len(label) < 2 else 10)
    tw = d.textlength(label, font=f)
    d.text((x + 10 - tw / 2, y + 3), label, font=f, fill=(255, 255, 255))


def tag(d, x, y, text, f, fill, bg=None):
    w = int(d.textlength(text, font=f)) + 8
    if bg is not None:
        d.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=bg)
    d.text((x + 4, y + 1), text, font=f, fill=fill)
    return w


def art(d, num, x, y, w, h):
    """Flat drawn scene for one pictured story; each case is a few shapes."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    if num == 1:
        d.rectangle([x, y + h - 26, x + w, y + h], fill=(28, 84, 138))
        d.rectangle([x + 18, y + h - 48, x + w - 18, y + h - 26], fill=(40, 40, 48))
        for i, c in enumerate([(178, 34, 44), (201, 162, 39), (30, 122, 52)]):
            d.rectangle([x + 28 + i * 52, y + h - 62, x + 68 + i * 52, y + h - 48], fill=c)
        d.polygon([(x + w - 52, y + 12), (x + w - 18, y + 22), (x + w - 52, y + 28)], fill=(60, 60, 60))
    elif num == 2:
        d.rectangle([x, y, x + w, y + h], fill=NAVY)
        for i, hi in enumerate([18, 30, 22, 38, 28, 46]):
            bx = x + 22 + i * 34
            d.rectangle([bx, y + h - 18 - hi, bx + 16, y + h - 18], fill=(46, 160, 90) if i % 2 == 0 else (200, 60, 60))
        d.line([(x + 14, y + h - 24), (x + w - 14, y + 14)], fill=(240, 200, 60), width=3)
        d.polygon([(x + w - 30, y + 8), (x + w - 12, y + 14), (x + w - 30, y + 22)], fill=(240, 200, 60))
    elif num == 3:
        d.rectangle([x, y, x + w, y + h], fill=CREAM)
        cx, cy = x + w // 2, y + h - 8
        for row in range(4):
            for col in range(9 - row):
                px = cx - (8 - row) * 11 + col * 22
                py = cy - 16 - row * 15
                d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED if col < 4 else (30, 90, 160))
    elif num == 4:
        d.rectangle([x, y, x + w, y + h], fill=(16, 22, 44))
        for i in range(6):
            px = x + 20 + i * 32
            d.polygon([(px, y + 18 + (i % 3) * 8), (px + 22, y + 24 + (i % 3) * 8), (px, y + 30 + (i % 3) * 8)], fill=(240, 240, 240))
        d.ellipse([x + w - 52, y + h - 34, x + w - 30, y + h - 12], fill=(240, 180, 60))
    elif num == 5:
        d.rectangle([x, y + h // 2, x + w, y + h], fill=(28, 84, 138))
        d.ellipse([x + 24, y + h // 2 - 6, x + w - 24, y + h // 2 + 22], fill=(20, 20, 24))
        d.rectangle([x + w // 2 - 8, y + 12, x + w // 2 + 8, y + h // 2], fill=(20, 20, 24))
        d.rectangle([x + w - 34, y + 8, x + w - 12, y + 22], fill=(255, 255, 255))
    elif num == 6:
        d.rectangle([x, y + h - 18, x + w, y + h], fill=(190, 180, 160))
        d.rectangle([x + 20, y + 34, x + w - 20, y + h - 18], fill=(232, 222, 200))
        for i in range(5):
            d.rectangle([x + 34 + i * 30, y + 30, x + 48 + i * 30, y + h - 6], fill=(180, 170, 150))
        d.pieslice([x + w // 2 - 34, y + 2, x + w // 2 + 34, y + 44], 180, 360, fill=(120, 180, 210))
    elif num == 7:
        d.rectangle([x, y + h - 16, x + w, y + h], fill=(190, 180, 160))
        d.rectangle([x + 30, y + 26, x + w - 30, y + h - 16], fill=(238, 230, 210))
        for i in range(4):
            d.rectangle([x + 44 + i * 32, y + 40, x + 56 + i * 32, y + h - 16], fill=(200, 190, 170))
        d.polygon([(x + 24, y + 26), (x + w // 2, y + 8), (x + w - 24, y + 26)], fill=(210, 190, 160))
    elif num == 8:
        for i, bx in enumerate([x + 8, x + w // 2 - 26, x + w - 62]):
            d.rectangle([bx, y + 30, bx + 54, y + h - 6], fill=(232, 222, 200))
            d.polygon([(bx - 4, y + 30), (bx + 27, y + 12), (bx + 58, y + 30)], fill=(46, 140, 90))
    elif num == 9:
        d.rectangle([x, y, x + w, y + h], fill=CREAM)
        d.ellipse([x + w // 2 - 34, y + 22, x + w // 2 + 34, y + 52], fill=(120, 84, 52))
        d.ellipse([x + w // 2 - 26, y + 18, x + w // 2 + 26, y + 34], fill=(190, 160, 120))
        d.line([(x + w - 34, y + 10), (x + w - 26, y + h - 10)], fill=(180, 150, 90), width=3)
    elif num == 10:
        for i, bx in enumerate([x + 10, x + 62, x + 114]):
            d.rectangle([bx, y + 26 + (i % 2) * 8, bx + 42, y + h - 6], fill=(210, 195, 170))
            for r in range(2):
                for c in range(2):
                    d.rectangle([bx + 8 + c * 14, y + 34 + (i % 2) * 8 + r * 14, bx + 16 + c * 14, y + 42 + (i % 2) * 8 + r * 14], fill=(90, 90, 90))
        d.ellipse([x + w - 52, y + 6, x + w - 22, y + 30], fill=(150, 150, 150))
    elif num == 11:
        d.rectangle([x, y, x + w, y + h], fill=CREAM)
        for row in range(3):
            for col in range(6):
                px = x + 22 + col * 16
                py = y + 14 + row * 12
                d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(150, 150, 150))
        d.line([(x + w // 2, y + 22), (x + w - 22, y + 22)], fill=NAVY, width=3)
        d.polygon([(x + w - 26, y + 16), (x + w - 12, y + 22), (x + w - 26, y + 28)], fill=NAVY)
        for row in range(3):
            for col in range(6):
                px = x + w // 2 + 18 + col * 13
                py = y + 34 + row * 11
                d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=ORANGE)
    elif num == 12:
        d.rectangle([x, y + h - 12, x + w, y + h], fill=(180, 210, 230))
        d.ellipse([x + w // 2 - 26, y + h - 18, x + w // 2 + 26, y + h - 6], outline=(120, 160, 190), width=2)
        d.line([(x + w // 2, y + 18), (x + w // 2 - 16, y + 40)], fill=INK, width=3)
        d.line([(x + w // 2, y + 18), (x + w // 2 + 22, y + 30)], fill=INK, width=3)
        d.line([(x + w // 2 - 16, y + 40), (x + w // 2 - 4, y + h - 14)], fill=INK, width=3)
        d.ellipse([x + w // 2 - 5, y + 12, x + w // 2 + 5, y + 22], fill=INK)
    elif num == 13:
        d.rectangle([x + 12, y + 10, x + 78, y + 44], fill=(0, 104, 71))
        d.rectangle([x + 12, y + 10, x + 34, y + 44], fill=(255, 255, 255))
        d.rectangle([x + 56, y + 10, x + 78, y + 44], fill=(206, 17, 38))
        d.rectangle([x + w - 78, y + 10, x + w - 12, y + 44], fill=(180, 40, 50))
        for i in range(4):
            d.rectangle([x + w - 78, y + 14 + i * 8, x + w - 12, y + 18 + i * 8], fill=(255, 255, 255))
        d.rectangle([x + w // 2 - 30, y + 40, x + w // 2 + 30, y + h - 8], fill=(255, 255, 255), outline=GREY)


TOP = [
    (1, "MADRID \u00b7 ELECTION", "PP 132 \u00b7 VOX 52", "Spain swings right as S\u00e1nchez concedes",
     "PP and Vox win 184 seats, past 176; S\u00e1nchez ends eight years.",
     "Vox enters government", "Interior Ministry \u00b7 AP \u00b7 BBC", "OFFICIAL", RED),
    (2, "STRAIT OF HORMUZ \u00b7 IRAN WAR", "DRONE DOWN", "US destroys an Iranian mine-laying sea drone",
     "CENTCOM: a US aircraft hit the IRGC drone before mines were laid.",
     "Third tanker claim", "US Central Command \u00b7 DVIDS", "OFFICIAL", TEAL),
    (3, "JERUSALEM \u00b7 POLITICS", "TALKS FAIL", "Netanyahu's unity offer ends without a deal",
     "Eisenkot calls off talks; cabinet backs a pilot Gaza force.",
     "No bloc holds a majority", "Al Jazeera \u00b7 Reuters \u00b7 Times of Israel", "REPORTED", NAVY),
]

MID = [
    (4, "KYIV \u00b7 WAR", "140 DRONES", "Russia fires 140 drones in a second night",
     "101 downed; Moscow claims 1,017 Ukrainian drones downed; at least 6 killed.", "Ukrainian Air Force \u00b7 AP", "OFFICIAL", PURPLE),
    (5, "ISLAMABAD \u00b7 DEFENCE", "TROOPS", "Pakistan sends troops to Saudi Arabia",
     "Deployment under the Mecca pact to defend against Houthi attacks.", "Pakistan military \u00b7 AP", "OFFICIAL", GREEN),
    (6, "SHAN STATE \u00b7 WAR", "50 KILLED", "Myanmar airstrikes kill 50 over the weekend",
     "Bombs hit a wedding venue and a market; about 20 die at the wedding.", "Witnesses \u00b7 AP \u00b7 Japan Today", "REPORTED", ORANGE),
    (7, "KINSHASA \u00b7 HEALTH", "6,025 DEAD", "Ebola deaths pass 6,000 in DR Congo",
     "Worst outbreak on record; 12,254 cases across eight provinces.", "DR Congo officials \u00b7 APA", "OFFICIAL", BROWN),
    (8, "BERN \u00b7 VOTE", "54.3% YES", "Swiss voters ease strict arms-export rules",
     "Sales to Western states allowed even at war; Ukraine stays excluded.", "Swiss referendum \u00b7 Reuters", "OFFICIAL", TEAL),
    (9, "NEW YORK \u00b7 SHOPPING", "$13.1BN", "Black Friday online sales hit a record $13.1bn",
     "Up 11% on last year, beating Adobe's $12.9bn forecast.", "Adobe Analytics \u00b7 Reuters", "OFFICIAL", TEAL),
    (10, "KAMCHATKA \u00b7 QUAKE", "M6.7", "Magnitude 6.7 quake hits Russia's Kamchatka",
     "A magnitude 6.7 earthquake strikes off Russia's Kamchatka region.", "USGS via wire reports", "REPORTED", PURPLE),
    (11, "LOS ANGELES \u00b7 MUSIC", "DIED AT 85", "Beach Boys co-founder Mike Love dies at 85",
     "Frontman since 1961; co-wrote 'Good Vibrations' and 'California Girls'.", "Band statement \u00b7 AP", "OFFICIAL", RED),
    (12, "RIYADH \u00b7 WAR", "INTERCEPTED", "Saudi defences intercept Houthi missiles",
     "A cruise missile aimed at Riyadh and one fired at Jazan are intercepted.", "Saudi military \u00b7 Reuters", "OFFICIAL", ORANGE),
    (13, "BEIJING \u00b7 TAIWAN", "REUNIFICATION", "China insists on reunification after Taiwan vote",
     "Beijing speaks after the DPP wins 10 of 22 mayoral and county races.", "Xinhua \u00b7 Reuters", "ON RECORD", RED),
]

REST = [
    (14, "London", "Labour's \u00a31.6bn raid to fund BBC"), (15, "Paris", "France slips into recession"),
    (16, "Berlin", "Qatar plans \u20ac15bn Germany bet"), (17, "Rome", "Italy into Davis Cup finals"),
    (18, "Moscow", "Russia\u2013N. Korea sign protocol"), (19, "Kyiv", "Zelenskyy open to line ceasefire"),
    (20, "Tehran", "Iran's rial hits a record low"), (21, "Baghdad", "Iraq closes Kurdistan crossings"),
    (22, "Gaza City", "Israeli strikes kill 2 on Sunday"), (23, "Riyadh", "War can end if Houthis talk"),
    (24, "Sanaa", "Houthis offer ceasefire via Oman"), (25, "Kohlu", "Gunmen kill 11 coal miners"),
    (26, "Manila", "Accuses China over EEZ research"), (27, "Seoul", "S. Korea denies intel-sharing for swap"),
    (28, "Washington", "Trump preps Putin talks"), (29, "Washington", "ACLU sues over ICE subpoenas"),
    (30, "New York", "Trump family token halves"), (31, "California", "Hackers used AI on College Board"),
    (32, "W. Kordofan", "Sudan drone strikes kill 14"), (33, "Mogadishu", "Pirates hijack a ship off Somalia"),
    (34, "Brasilia", "Brazil arrests ex-banker Lima"), (35, "Vilnius", "Lithuania signs big NATO purchase"),
    (36, "Dhaka", "Clashes kill 2 over Hasina return"), (37, "London", "Arsenal-Man City in VAR draw"),
]

REGIONS = [("EUROPE", 10, TEAL), ("MIDDLE EAST", 7, ORANGE), ("ASIA", 8, PURPLE),
           ("AFRICA", 3, GREEN), ("N. AMERICA", 5, NAVY),
           ("LATIN AMERICA", 1, ORANGE), ("CULTURE", 3, RED)]

NUMBERS = [("184", "PP + Vox seats; 176 needed"), ("$13.1bn", "record Black Friday online"),
           ("6,025", "Ebola deaths in DR Congo"), ("1,017", "drones Moscow claims downed"),
           ("54.3%", "Swiss yes to arms exports")]


def build():
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 28], fill=NAVY)
    d.text((10, 6), "THE DAY'S NEWS, WORLDWIDE", font=font(SANSB, 13), fill=(255, 255, 255))
    d.text((W - 10, 7), "37 STORIES \u00b7 7 REGIONS \u00b7 19 FIELDS", font=font(SANSB, 11), fill=GOLD, anchor="ra")
    d.text((W // 2, 34), "Sunday 29 November 2026", font=font(SERIF, 52), fill=INK, anchor="ma")
    d.text((W // 2, 96), "Spain swings right \u00b7 US destroys a mine-laying drone \u00b7 Israel's unity talks fail",
           font=font(SANSB, 13), fill=RED, anchor="ma")
    x = 10
    for name, count, colour in REGIONS:
        label = f"{name} {count}"
        f = font(SANSB, 10)
        w = int(d.textlength(label, font=f)) + 12
        d.rounded_rectangle([x, 120, x + w, 138], radius=7, fill=colour)
        d.text((x + 6, 123), label, font=f, fill=(255, 255, 255))
        x += w + 5
    d.rectangle([0, 144, W, 160], fill=NAVY2)
    d.text((10, 147), "SUNDAY IN UTC   Spain votes  \u00b7  Hormuz drone destroyed  \u00b7  Swiss vote: 54.3% yes  \u00b7  Black Friday $13.1bn  \u00b7  Ebola passes 6,000  \u00b7  Spain result: PP + Vox 184",
           font=font(SANSB, 10), fill=(255, 255, 255))
    top_y, top_h = 166, 220
    widths = [252, 252, 252, 228]
    xs = [8]
    for wd in widths[:-1]:
        xs.append(xs[-1] + wd + 8)
    for i, item in enumerate(TOP):
        num, kicker, chip, head, body, why, src, sure, colour = item
        cx = xs[i]
        cw = widths[i]
        d.rectangle([cx, top_y, cx + cw, top_y + top_h], outline=LGREY, width=1)
        art(d, num, cx + 1, top_y + 1, cw - 2, 88)
        badge(d, cx + 8, top_y + 8, num, colour)
        tag(d, cx + cw - 92, top_y + 10, chip, font(SANSB, 10), (255, 255, 255), RED if num == 1 else NAVY)
        yy = top_y + 96
        d.text((cx + 8, yy), kicker, font=font(SANSB, 10), fill=colour)
        tag(d, cx + cw - 62, yy, sure, font(SANSB, 8), (255, 255, 255), GREEN)
        yy += 16
        yy = para(d, cx + 8, yy, head, font(SERIF, 17), INK, cw - 16, 20, 3)
        yy = para(d, cx + 8, yy + 2, body, font(SANS, 11), INK, cw - 16, 14, 3)
        d.text((cx + 8, top_y + top_h - 28), "WHY IT MATTERS  " + why, font=font(SANSB, 9), fill=RED)
        d.text((cx + 8, top_y + top_h - 14), src, font=font(SANS, 9), fill=GREY)
    nx = xs[3]
    nw = widths[3]
    d.rectangle([nx, top_y, nx + nw, top_y + top_h], fill=NAVY)
    d.text((nx + 10, top_y + 8), "THE DAY IN NUMBERS", font=font(SANSB, 12), fill=GOLD)
    yy = top_y + 30
    for big, small in NUMBERS:
        d.text((nx + 10, yy), big, font=font(SERIF, 18), fill=(255, 255, 255))
        yy += 22
        d.text((nx + 10, yy), small, font=font(SANS, 10), fill=(200, 210, 220))
        yy += 16
        if yy < top_y + top_h - 10:
            d.line([(nx + 10, yy - 2), (nx + nw - 10, yy - 2)], fill=(60, 90, 120), width=1)
    mid_y = 394
    cw, ch, gap = 194, 184, 7
    for idx, item in enumerate(MID):
        num, kicker, chip, head, body, src, sure, colour = item
        row, col = divmod(idx, 5)
        cx = 8 + col * (cw + gap)
        cy = mid_y + row * (ch + 8)
        d.rectangle([cx, cy, cx + cw, cy + ch], outline=LGREY, width=1)
        art(d, num, cx + 1, cy + 1, cw - 2, 58)
        badge(d, cx + 6, cy + 6, num, colour)
        tag(d, cx + cw - 78, cy + 8, chip, font(SANSB, 8), (255, 255, 255), RED if num in (4, 10) else NAVY)
        yy = cy + 64
        d.text((cx + 6, yy), kicker, font=font(SANSB, 9), fill=colour)
        tag(d, cx + cw - 58, yy, sure, font(SANSB, 7), (255, 255, 255), GREEN if sure == "OFFICIAL" else (40, 90, 160))
        yy += 14
        yy = para(d, cx + 6, yy, head, font(SERIF, 13), INK, cw - 12, 16, 3)
        yy = para(d, cx + 6, yy + 1, body, font(SANS, 9), INK, cw - 12, 12, 3)
        d.text((cx + 6, cy + ch - 12), src, font=font(SANS, 8), fill=GREY)
    list_y = 778
    d.text((8, list_y), "ALSO ON SUNDAY 29 NOVEMBER: 24 MORE STORIES, BY REGION", font=font(SANSB, 13), fill=RED)
    d.line([(8, list_y + 20), (796, list_y + 20)], fill=INK, width=1)
    col_w = 262
    for i, (num, city, head) in enumerate(REST):
        col, row = divmod(i, 8)
        cx = 8 + col * col_w
        cy = list_y + 26 + row * 17
        badge(d, cx, cy - 1, num, TEAL if col == 0 else (GREEN if col == 1 else PURPLE))
        d.text((cx + 24, cy), city, font=font(SANSB, 10), fill=INK)
        d.text((cx + 24 + int(d.textlength(city + " ", font=font(SANSB, 10))), cy), head, font=font(SANS, 10), fill=INK)
    mx, my, mw, mh = 800, list_y, 216, 158
    d.rectangle([mx, my, mx + mw, my + mh], outline=LGREY, width=1)
    d.text((mx + 8, my + 4), "WHERE IT HAPPENED", font=font(SANSB, 11), fill=INK)
    d.text((mx + 8, my + 20), "pins = pictured stories", font=font(SANS, 9), fill=GREY)
    d.rectangle([mx + 8, my + 36, mx + mw - 8, my + mh - 8], fill=(225, 235, 245))
    for bx, by, bw, bh in [(20, 52, 52, 34), (84, 58, 44, 30), (140, 66, 38, 26), (52, 96, 30, 22), (150, 100, 44, 20)]:
        d.ellipse([mx + bx, my + by, mx + bx + bw, my + by + bh], fill=(190, 200, 190))
    for px, py, n in [(36, 62, 1), (96, 66, 2), (150, 74, 3), (60, 104, 4), (160, 108, 6), (120, 82, 11)]:
        d.ellipse([mx + px, my + py, mx + px + 12, my + py + 12], fill=RED, outline=(255, 255, 255), width=1)
        d.text((mx + px + 3, my + py + 1), str(n), font=font(SANSB, 8), fill=(255, 255, 255))
    dy = 944
    d.rectangle([8, dy, 1016, dy + 46], outline=RED, width=1)
    d.rounded_rectangle([14, dy + 6, 108, dy + 24], radius=3, fill=RED)
    d.text((20, dy + 9), "DATE CHECK", font=font(SANSB, 10), fill=(255, 255, 255))
    d.text((116, dy + 6), "Left out, from an earlier day: Afghanistan school blast Sat 28 \u00b7 LA quake Sat 28 \u00b7 Taiwan local elections Sat 28 \u00b7 MSF Gaza clinic strike Fri 27",
           font=font(SANS, 9), fill=INK)
    d.text((116, dy + 20), "United Fidelity Bank seized Fri 28 \u00b7 NZ final count Fri 27 \u00b7 Germany budget passed Fri 27 \u00b7 Kenya cult verdict Fri 27",
           font=font(SANS, 9), fill=INK)
    d.text((116, dy + 33), "Left out, not yet happened: Duterte ICC trial opens Mon 30 \u00b7 Trump-Putin talks Mon 30 \u00b7 Spain's new parliament convenes 23 Dec",
           font=font(SANSB, 9), fill=RED)
    d.text((8, 998), "HOW SURE:  OFFICIAL an authority's own word or count   REPORTED carried by named outlets   ON RECORD a named person said it   CLAIM one side's word, unverified",
           font=font(SANS, 8), fill=GREY)
    d.text((1016, 998), "All 37 stories: Sun 29 Nov 2026, UTC. Drawn scenes, not photos.", font=font(SANS, 8), fill=GREY, anchor="ra")
    img.save(OUT, format="PNG", optimize=True)
    return OUT


if __name__ == "__main__":
    print(build())
