"""Panels for the Reko Diq carousel (5 Dec 08:08 run). Own graphics only: no photographs."""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "toolkit")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "toolkit", "geo"))
from PIL import Image, ImageDraw, ImageFont
from mapdata import provinces, topo_countries
ID = "/usr/share/fonts/opentype/inter/"
HK = lambda s: ImageFont.truetype(ID + "InterDisplay-Black.otf", s)
TX = lambda s, w="SemiBold": ImageFont.truetype(ID + f"Inter-{w}.otf", s)
W, H = 1080, 820; S = 2
BG = (10, 14, 22); LAND = (30, 38, 52); PK = (44, 56, 76); BAL = (20, 96, 70); EDGE = (90, 104, 128); INK = (245, 246, 250); SOFT = (180, 190, 206); RED = (232, 60, 52); GOLD = (236, 192, 96); GRN = (0, 170, 100)
SITE = (62.07, 29.10)   # Reko Diq, Chagai district
P = provinces(); C = topo_countries({"Pakistan", "Afghanistan", "Iran", "India", "Turkmenistan", "Oman", "United Arab Emirates", "Uzbekistan", "Tajikistan", "China"})
bal = [k for k in P if k.lower().startswith("bal")][0]

def mapimg(lon0, lon1, latc, yc, labels, ring=True):
    im = Image.new("RGB", (W * S, H * S), BG); d = ImageDraw.Draw(im)
    k = W * S / (lon1 - lon0); merc = lambda la: math.degrees(math.log(math.tan(math.pi / 4 + math.radians(la) / 2)))
    pr = lambda lo, la: ((lo - lon0) * k, yc * S - (merc(la) - merc(latc)) * k)
    for n, polys in C.items():
        for poly in polys: d.polygon([pr(*p) for p in poly], fill=PK if n == "Pakistan" else LAND, outline=EDGE)
    for n, polys in P.items():
        for poly in polys:
            pts = [pr(*p) for p in poly]
            if n == bal: d.polygon(pts, fill=BAL)
            d.line(pts + [pts[0]], fill=EDGE, width=2 * S)
    x, y = pr(*SITE)
    if ring:
        for r, a in ((54, 60), (36, 110)):
            ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(ov).ellipse([x - r * S, y - r * S, x + r * S, y + r * S], fill=RED + (a,)); im.paste(ov, (0, 0), ov)
    d = ImageDraw.Draw(im); d.ellipse([x - 13 * S, y - 13 * S, x + 13 * S, y + 13 * S], fill=RED, outline=INK, width=3 * S)
    for txt, lo, la, f, col in labels:
        px, py = pr(lo, la); d.text((px, py), txt, font=f, fill=col, anchor="mm")
    return im.resize((W, H), Image.LANCZOS), (x / S, y / S)

# 1: where it is (region view)
im, (x, y) = mapimg(55.5, 79.5, 30.6, 395, [("IRAN", 58.2, 31.8, TX(30 * S, "Bold"), SOFT), ("AFGHANISTAN", 65.3, 33.4, TX(30 * S, "Bold"), SOFT), ("PAKISTAN", 71.2, 30.3, TX(34 * S, "Bold"), INK), ("BALOCHISTAN", 65.6, 27.6, TX(26 * S, "Bold"), (190, 235, 215)), ("INDIA", 76.6, 28.3, TX(30 * S, "Bold"), SOFT)])
d = ImageDraw.Draw(im); d.text((x + 30, y - 78), "REKO DIQ", font=HK(46), fill=INK); d.text((x + 32, y - 30), "Chagai district", font=TX(26), fill=GOLD)
im.save("rd1.png")
# 2: close view
im, (x, y) = mapimg(59.0, 70.0, 29.0, 340, [("IRAN", 60.3, 30.3, TX(32 * S, "Bold"), SOFT), ("AFGHANISTAN", 64.9, 30.45, TX(32 * S, "Bold"), SOFT), ("BALOCHISTAN", 65.2, 27.7, TX(34 * S, "Bold"), (190, 235, 215))])
d = ImageDraw.Draw(im); d.text((x + 34, y - 26), "REKO DIQ CAMP", font=HK(40), fill=INK)
qx, qy = 66.95, 30.18
im.save("rd2.png")

def panel(fn, draw):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for i in range(0, W, 60): d.line([(i, 0), (i, H)], fill=(16, 21, 31))
    for j in range(0, H, 60): d.line([(0, j), (W, j)], fill=(16, 21, 31))
    draw(d); im.save(fn)

# 3: the company
def p3(d):
    d.text((70, 150), "OPERATOR", font=TX(28, "Bold"), fill=GRN)
    d.text((70, 196), "BARRICK", font=HK(150), fill=INK)
    d.text((70, 360), "MINING", font=HK(150), fill=GOLD)
    d.text((70, 540), "Canada-based · operates Reko Diq", font=TX(30), fill=SOFT)
panel("rd3.png", p3)
# 4: who owns it
def p4(d):
    d.text((70, 130), "WHO OWNS REKO DIQ", font=TX(28, "Bold"), fill=GRN)
    rows = [("50%", "Barrick Mining", GOLD, .5), ("25%", "Balochistan government", GRN, .25), ("25%", "Three federal state-owned companies", (120, 150, 200), .25)]
    y = 190
    for pct, who, col, fr in rows:
        d.text((70, y), pct, font=HK(84), fill=col); d.text((290, y + 14), who, font=TX(32, "Bold"), fill=INK)
        d.rectangle([290, y + 64, 290 + int(720 * fr / .5), y + 84], fill=col); y += 138
panel("rd4.png", p4)
# 5: not yet known
def p5(d):
    d.text((70, 130), "NOT YET CONFIRMED", font=TX(28, "Bold"), fill=RED)
    y = 196
    for t in ("How many are held", "Who they are", "Who did it"):
        d.text((70, y), "?", font=HK(96), fill=GOLD); d.text((160, y + 22), t, font=HK(58), fill=INK); y += 134
panel("rd5.png", p5)
print("panels ok")
