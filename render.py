#!/usr/bin/env python3
"""Render entry.png 1024x1024 for news-image-20261204. Deterministic, PIL only."""
import json, math
from PIL import Image, ImageDraw, ImageFont

S = json.load(open("stories.json"))
W = H = 1024
NAVY = (20, 33, 61); CREAM = (250, 246, 236); INK = (24, 24, 28)
RED = (196, 48, 49); ORANGE = (230, 126, 34); TEAL = (22, 140, 140); GOLD = (201, 162, 39)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def f(sz, bold=True): return ImageFont.truetype(FB if bold else FR, sz)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def badge(x, y, label):
    col = {"CONFIRMED": TEAL, "OFFICIAL": NAVY, "CLAIM": RED, "REPORTED": GOLD}[label]
    w = d.textlength(label, font=f(11)) + 12
    d.rounded_rectangle([x, y, x + w, y + 17], 4, fill=col)
    d.text((x + 6, y + 2), label, font=f(11), fill=(255, 255, 255))
    return w

def scene(kind, x, y, w, h):
    """Shaded editorial scene per story kind."""
    sky = {"kyiv": (52, 64, 92), "bank": (238, 226, 196), "ship": (36, 90, 120),
           "sun": (250, 170, 60), "chart": (240, 244, 248), "missile": (30, 36, 64),
           "train": (120, 150, 170), "gavel": (210, 190, 150), "chip": (26, 34, 56),
           "rocket": (16, 22, 48), "road": (150, 130, 90), "storm": (90, 110, 130),
           "island": (70, 150, 120)}[kind]
    d.rectangle([x, y, x + w, y + h], fill=sky)
    cx, cy = x + w // 2, y + h // 2
    if kind == "kyiv":
        for i, bh in enumerate([38, 52, 44, 30]):
            bx = x + 12 + i * (w - 24) // 4
            d.rectangle([bx, y + h - bh, bx + (w - 24) // 4 - 4, y + h], fill=(28, 34, 52))
            d.rectangle([bx + 3, y + h - bh + 5, bx + 8, y + h - bh + 11], fill=(250, 210, 110))
        d.line([cx, y + 8, cx, y + h - 40], fill=(230, 230, 230), width=3)
        d.rectangle([cx, y + 22, cx + 26, y + 32], fill=(66, 140, 220))
        d.rectangle([cx, y + 32, cx + 26, y + 42], fill=(245, 205, 60))
        for i in range(5):
            px = x + 16 + i * (w - 32) // 5
            d.ellipse([px, y + h - 14, px + 5, y + h - 6], fill=(255, 190, 80))
    elif kind == "bank":
        d.polygon([(cx - 40, y + 18), (cx + 40, y + 18), (cx, y + 4)], fill=(120, 96, 40))
        for i in range(4):
            px = cx - 36 + i * 20
            d.rectangle([px, y + 22, px + 9, y + h - 12], fill=(255, 250, 235))
        d.rectangle([cx - 44, y + h - 12, cx + 44, y + h - 4], fill=(120, 96, 40))
        d.text((cx - 24, y + h - 30), "6.00%", font=f(16), fill=RED)
    elif kind == "ship":
        d.rectangle([x, y + h - 16, x + w, y + h], fill=(20, 60, 90))
        d.polygon([(cx - 38, y + h - 18), (cx + 38, y + h - 18), (cx + 26, y + h - 6), (cx - 26, y + h - 6)], fill=(60, 60, 66))
        d.rectangle([cx - 8, y + h - 34, cx + 8, y + h - 18], fill=(200, 200, 205))
        for i in range(3):
            mx = cx - 30 + i * 28
            d.ellipse([mx, y + h - 10, mx + 8, y + h - 3], fill=(30, 30, 34))
        d.text((x + 34, y + 4), "UNVERIFIED CLAIM", font=f(11), fill=(255, 220, 120))
    elif kind == "sun":
        d.ellipse([cx - 20, y + 8, cx + 20, y + 48], fill=(255, 230, 120))
        for a in range(0, 360, 30):
            r = math.radians(a)
            d.line([cx + 24 * math.cos(r), y + 28 + 24 * math.sin(r), cx + 32 * math.cos(r), y + 28 + 32 * math.sin(r)], fill=(255, 200, 60), width=3)
        d.rectangle([x, y + h - 12, x + w, y + h], fill=(210, 140, 60))
        d.text((cx - 26, y + h - 30), "41.7C", font=f(15), fill=(255, 255, 255))
    elif kind == "chart":
        d.line([x + 8, y + h - 8, x + 8, y + 8], fill=(120, 120, 120), width=2)
        d.line([x + 8, y + h - 8, x + w - 6, y + h - 8], fill=(120, 120, 120), width=2)
        pts = [(x + 12, y + h - 16), (x + w // 3, y + 16), (x + 2 * w // 3, y + h // 2), (x + w - 10, y + h - 12)]
        d.line(pts, fill=RED, width=4)
    elif kind == "missile":
        d.ellipse([x + w - 34, y + 6, x + w - 12, y + 28], fill=(240, 240, 220))
        d.line([x + 10, y + h - 10, cx, cy - 8], fill=(255, 180, 80), width=3)
        d.ellipse([cx - 8, cy - 16, cx + 8, cy], fill=(255, 220, 140))
        d.rectangle([x, y + h - 10, x + w, y + h], fill=(20, 26, 46))
    elif kind == "train":
        d.rectangle([x + 8, cy - 8, x + w - 8, cy + 12], fill=(46, 90, 60))
        for i in range(4):
            d.rectangle([x + 14 + i * (w - 28) // 4, cy - 4, x + 14 + i * (w - 28) // 4 + 12, cy + 4], fill=(250, 230, 160))
        d.line([x, cy + 16, x + w, cy + 16], fill=(80, 80, 80), width=3)
    elif kind == "gavel":
        d.rectangle([cx - 26, cy - 14, cx + 26, cy - 2], fill=(110, 74, 36))
        d.line([cx + 8, cy - 8, cx + 34, cy + 16], fill=(110, 74, 36), width=6)
        d.rectangle([cx - 30, cy + 14, cx + 10, cy + 20], fill=(80, 54, 24))
    elif kind == "chip":
        d.rectangle([cx - 16, cy - 16, cx + 16, cy + 16], fill=(40, 160, 200))
        d.rectangle([cx - 8, cy - 8, cx + 8, cy + 8], fill=(16, 22, 48))
        for i in range(-2, 3):
            d.line([cx + i * 10, cy - 24, cx + i * 10, cy - 16], fill=(160, 200, 220), width=2)
            d.line([cx + i * 10, cy + 16, cx + i * 10, cy + 24], fill=(160, 200, 220), width=2)
    elif kind == "rocket":
        d.polygon([(cx, y + 6), (cx - 9, y + 34), (cx + 9, y + 34)], fill=(235, 238, 245))
        d.polygon([(cx - 5, y + 34), (cx + 5, y + 34), (cx, y + 52)], fill=(255, 170, 60))
        for i in range(8):
            sx, sy = x + 8 + (i * 37) % (w - 16), y + 6 + (i * 23) % (h - 14)
            d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    elif kind == "road":
        d.polygon([(cx - 8, y + h), (cx + 8, y + h), (cx + 3, y + 10), (cx - 3, y + 10)], fill=(70, 66, 60))
        d.line([cx, y + h - 4, cx, y + 14], fill=(250, 220, 120), width=2)
    elif kind == "storm":
        d.ellipse([x + 8, y + 10, cx + 10, y + 36], fill=(70, 84, 100))
        d.ellipse([cx - 14, y + 6, x + w - 8, y + 34], fill=(60, 74, 92))
        for i in range(5):
            rx = x + 14 + i * (w - 28) // 5
            d.line([rx, y + 38, rx - 5, y + h - 6], fill=(150, 190, 230), width=2)
    elif kind == "island":
        d.polygon([(x + 6, y + h - 8), (cx, y + 14), (x + w - 6, y + h - 8)], fill=(40, 110, 70))
        d.rectangle([x, y + h - 8, x + w, y + h], fill=(30, 90, 110))
        d.text((cx - 10, y + h - 26), "62", font=f(15), fill=(255, 255, 255))

# ---- HEADER ----
d.rectangle([0, 0, W, 116], fill=NAVY)
d.text((18, 10), "THE WORLD IN ONE DAY", font=f(33), fill=(255, 255, 255))
d.text((18, 50), "Friday 4 December 2026", font=f(30), fill=(250, 205, 60))
d.text((520, 10), "KYIV MOURNS - INDIA 6.00%", font=f(16), fill=(255, 255, 255))
d.text((520, 32), "HORMUZ CLAIM - SYDNEY 41.7C", font=f(16), fill=(255, 255, 255))
d.text((520, 58), "34 STORIES - 6 CONTINENTS", font=f(18), fill=(250, 205, 60))
d.text((520, 84), "ALL TIMES UTC - EDITORIAL ILLUSTRATIONS", font=f(11, False), fill=(200, 210, 230))
d.text((18, 88), "Mourning in Kyiv, a shock rate hike in India, a mining claim in Hormuz", font=f(13, False), fill=(220, 228, 245))

# ---- NUMBERS STRIP ----
nums = [("13", "KYIV DEAD"), ("6.00%", "INDIA REPO"), ("41.7C", "SYDNEY"), ("-6,000", "US JOBS"), ("EUR112bn", "EU WEATHER"), ("5-3", "CHESS TITLE")]
d.rectangle([0, 116, W, 166], fill=(255, 255, 255))
for i, (v, lab) in enumerate(nums):
    x = 14 + i * 168
    d.text((x, 120), v, font=f(26), fill=RED if i % 2 == 0 else NAVY)
    d.text((x, 150), lab, font=f(11), fill=(90, 90, 90))

# ---- TIMELINE ----
d.rectangle([0, 166, W, 194], fill=(232, 226, 208))
tl = "00:00 Kyiv mourning  |  04:30 RBI 6.00%  |  06:00 Hormuz claim  |  13:30 US payrolls  |  20:02 Falcon 9  |  sundown Hanukkah candle"
d.text((14, 173), tl, font=f(13), fill=INK)

KICK = {1: "UKRAINE - WAR", 2: "INDIA - ECONOMY", 3: "IRAN - STRAIT OF HORMUZ", 4: "INDONESIA - PAPUA", 5: "AUSTRALIA - WEATHER", 6: "UNITED STATES - JOBS", 7: "SAUDI ARABIA - YEMEN", 8: "ITALY - LABOUR", 9: "N. KOREA - CHINA", 10: "PHILIPPINES - POLITICS", 11: "UNITED STATES - TECH", 12: "S. KOREA - MARKETS", 13: "SPACE - FLORIDA", 14: "NIGERIA - SECURITY", 15: "EUROPE - CLIMATE"}
SRC = {4: "Police ledger", 5: "BoM - Reuters", 6: "BLS", 7: "Saudi coalition", 8: "Transport Ministry", 9: "KCNA", 10: "Philstar", 11: "WSJ", 12: "Yonhap", 13: "SpaceX", 14: "Nigeria police", 15: "EEA report"}

# ---- LEAD CARDS ----
leads = [s for s in S["stories"] if s["tier"] == "lead"]
for i, s in enumerate(leads):
    x = 10 + i * 338; y = 200; w = 328; h = 232
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=(255, 255, 255), outline=(190, 180, 160))
    scene(s["scene"], x + 8, y + 8, w - 16, 80)
    d.ellipse([x + 12, y + 12, x + 34, y + 34], fill=RED)
    d.text((x + 18, y + 15), str(s["n"]), font=f(13), fill=(255, 255, 255))
    d.text((x + 9, y + 92), KICK[s["n"]], font=f(11), fill=RED)
    yy = y + 106
    for ln in wrap(s["head"], f(19), w - 18)[:2]:
        d.text((x + 9, yy), ln, font=f(19), fill=INK); yy += 22
    for ln in wrap(s["fact"], f(12, False), w - 18)[:3]:
        d.text((x + 9, yy), ln, font=f(12, False), fill=(50, 50, 55)); yy += 15
    wy = yy + 2
    for ln in wrap("WHY: " + s["why"], f(10), w - 18)[:2]:
        d.text((x + 9, wy), ln, font=f(10), fill=TEAL); wy += 12
    badge(x + 9, y + h - 22, s["badge"])
    d.text((x + 120, y + h - 20), s["utc"] + " UTC - " + s["src"], font=f(10, False), fill=(110, 110, 110))

# ---- MID CARDS 4x3 ----
mids = [s for s in S["stories"] if s["tier"] == "mid"]
for i, s in enumerate(mids):
    x = 10 + (i % 4) * 253; y = 440 + (i // 4) * 108; w = 243; h = 100
    d.rounded_rectangle([x, y, x + w, y + h], 6, fill=(255, 255, 255), outline=(200, 192, 172))
    scene(s["scene"], x + 6, y + 6, 74, 56)
    d.ellipse([x + 8, y + 8, x + 26, y + 26], fill=NAVY)
    d.text((x + 13, y + 10), str(s["n"]), font=f(11), fill=(255, 255, 255))
    d.text((x + 86, y + 5), KICK[s["n"]], font=f(9), fill=RED)
    yy = y + 17
    for ln in wrap(s["head"], f(13), w - 90)[:3]:
        d.text((x + 86, yy), ln, font=f(13), fill=INK); yy += 15
    fy = y + 64
    for ln in wrap(s["fact"], f(10, False), w - 14)[:1]:
        d.text((x + 8, fy), ln, font=f(10, False), fill=(60, 60, 65)); fy += 12
    d.text((x + 8, y + h - 16), SRC[s["n"]], font=f(9, False), fill=(130, 130, 130))
    badge(x + w - 96, y + h - 20, s["badge"])

# ---- MAP + ALSO ----
y0 = 772
d.rectangle([0, y0, W, y0 + 26], fill=NAVY)
d.text((14, y0 + 5), "WHERE IT HAPPENED - PINS 1-15 MATCH THE CARDS ABOVE", font=f(13), fill=(255, 255, 255))
# world map panel (stylised continents, pins numbered to cards)
mx, my, mw, mh = 10, y0 + 32, 330, 118
d.rounded_rectangle([mx, my, mx + mw, my + mh], 6, fill=(214, 226, 232), outline=(150, 160, 170))
land = (196, 178, 140)
d.polygon([(mx+18,my+22),(mx+78,my+14),(mx+92,my+38),(mx+70,my+52),(mx+40,my+50),(mx+20,my+40)], fill=land)  # N America
d.polygon([(mx+62,my+58),(mx+84,my+56),(mx+80,my+92),(mx+64,my+104),(mx+56,my+78)], fill=land)  # S America
d.polygon([(mx+150,my+18),(mx+196,my+12),(mx+206,my+30),(mx+178,my+40),(mx+154,my+34)], fill=land)  # Europe
d.polygon([(mx+158,my+44),(mx+196,my+42),(mx+192,my+78),(mx+172,my+92),(mx+158,my+68)], fill=land)  # Africa
d.polygon([(mx+208,my+16),(mx+300,my+12),(mx+312,my+42),(mx+262,my+58),(mx+216,my+44)], fill=land)  # Asia
d.polygon([(mx+268,my+72),(mx+306,my+70),(mx+304,my+96),(mx+272,my+94)], fill=land)  # Australia
pins = {1:(188,26),2:(244,44),3:(214,38),4:(300,66),5:(296,86),6:(52,34),7:(206,40),8:(172,30),9:(282,30),10:(292,52),11:(30,32),12:(288,32),13:(70,44),14:(176,58),15:(180,24)}
for n,(px,py) in pins.items():
    d.ellipse([mx+px-7,my+py-7,mx+px+7,my+py+7], fill=RED, outline=(255,255,255))
    d.text((mx+px-3,my+py-5), str(n), font=f(9), fill=(255,255,255))
d.text((mx+8, my+mh-24), "1 Kyiv 2 Mumbai 3 Hormuz 4 Papua 5 Sydney 6 Washington 7 Riyadh 8 Rome", font=f(8, False), fill=(60,60,70))
d.text((mx+8, my+mh-13), "9 Pyongyang 10 Manila 11 SF 12 Seoul 13 Florida 14 Nigeria 15 Brussels", font=f(8, False), fill=(60,60,70))
d.rectangle([352, y0 + 32, W - 10, y0 + 54], fill=(232, 226, 208))
d.text((360, y0 + 36), "ALSO ON FRIDAY 4 DECEMBER", font=f(13), fill=INK)
ay = y0 + 60
for i, t in enumerate(S["also"]):
    col = i % 2; row = i // 2
    d.text((360 + col * 330, ay + row * 15), "- " + t, font=f(11, False), fill=INK)

# ---- DATE CHECK FOOTER ----
fy = 962
d.rectangle([0, fy, W, H], fill=(60, 20, 20))
d.text((14, fy + 4), "DATE CHECK - NOT 4 DEC (excluded): " + "  |  ".join(S["datecheck"][:4]), font=f(11), fill=(255, 220, 180))
d.text((14, fy + 20), "  |  ".join(S["datecheck"][4:]), font=f(11), fill=(255, 220, 180))
d.text((14, fy + 38), "Every story above happened or was first reported Friday 4 December 2026 (any time zone). Scenes are editorial illustrations, not photographs.", font=f(10, False), fill=(255, 255, 255))

img.save("entry.png", optimize=True)
print("saved entry.png")
