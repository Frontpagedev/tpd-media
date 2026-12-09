"""Clip run 9 Dec 12:47 fallback card: PMD westerly wave forecast, rain and snow 9-11 Dec (animated map card, 9 s, silent)."""
import os, sys, math, subprocess
BASE = os.path.dirname(os.path.abspath(__file__)); TK = os.path.join(BASE, "..", "toolkit"); sys.path.insert(0, TK)
from PIL import Image, ImageDraw
from tpdkit import *
from geo import mapdata
from clip import story

D = 9.0; OUT = os.path.join(BASE, "weather-rain-snow-10-11-december")
P = mapdata.provinces()
LON0, LON1, LAT0, LAT1 = 60.6, 77.2, 23.5, 37.2
KX = math.cos(math.radians(30)); SC = min(900 / ((LON1 - LON0) * KX), 560 / (LAT1 - LAT0))
MW = (LON1 - LON0) * KX * SC; X0 = (W - MW) / 2; Y0 = 300
def pr(lon, lat): return (X0 + (lon - LON0) * KX * SC, Y0 + (LAT1 - lat) * SC)
POLY = {k: [[pr(x, y) for x, y in poly] for poly in v] for k, v in P.items()}
MASK = Image.new("L", (W, H), 0); _md = ImageDraw.Draw(MASK)
for _k in ("Baluchistan", "Punjab", "F.C.T.", "N.W.F.P.", "F.A.T.A."):
    for _p in POLY[_k]: _md.polygon(_p, fill=255)
KMASK = Image.new("L", (W, H), 0); _kd = ImageDraw.Draw(KMASK)
for _k in ("N.W.F.P.", "F.A.T.A."):
    for _p in POLY[_k]: _kd.polygon(_p, fill=255)
RAINC = (64, 150, 235); SNOWC = (226, 236, 248)
PH1 = {"Baluchistan": RAINC}
PH2 = {"Punjab": RAINC, "F.C.T.": RAINC, "N.W.F.P.": SNOWC, "F.A.T.A.": SNOWC}

def rain(d, t, polys, a):
    # light animated rain streaks inside the bbox of a province
    xs = [x for p in polys for x, _ in p]; ys = [y for p in polys for _, y in p]
    for i in range(46):
        x = min(xs) + (i * 97 % 1000) / 1000 * (max(xs) - min(xs)); sp = 260 + (i * 37 % 90)
        y = min(ys) + ((i * 53 % 1000) / 1000 * (max(ys) - min(ys)) + t * sp) % (max(ys) - min(ys))
        d.line([x, y, x - 4, y + 16], fill=mix(a * .9, (200, 228, 255), CARD), width=2)

def frame(t):
    im = BGI.copy(); d = ImageDraw.Draw(im)
    # map
    a0 = ease(seg(t, .2, .9)); a1 = ease(seg(t, 1.3, 1.9)); a2 = ease(seg(t, 3.6, 4.3))
    for k, polys in POLY.items():
        col = CARD
        if k in PH1: col = tuple(int(CARD[j] + (PH1[k][j] - CARD[j]) * a1 * .85) for j in range(3))
        if k in PH2: col = tuple(int(CARD[j] + (PH2[k][j] - CARD[j]) * a2 * .85) for j in range(3))
        for p in polys:
            d.polygon(p, fill=mix(a0, col), outline=mix(a0, (70, 82, 104)))
    base = im.copy(); d = ImageDraw.Draw(im)
    if a1 > 0: rain(d, t, POLY["Baluchistan"], a1)
    if a2 > 0:
        for k in ("Punjab",): rain(d, t, POLY[k], a2)
    im = Image.composite(im, base, MASK); base = im.copy(); d = ImageDraw.Draw(im)
    if a2 > 0:
        for i in range(40):  # snow dots over KP
            polys = POLY["N.W.F.P."]; xs = [x for p in polys for x, _ in p]; ys = [y for p in polys for _, y in p]
            x = min(xs) + (i * 131 % 1000) / 1000 * (max(xs) - min(xs)) + 6 * math.sin(t * 2 + i)
            y = min(ys) + ((i * 71 % 1000) / 1000 * (max(ys) - min(ys)) + t * 40) % (max(ys) - min(ys))
            d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=mix(a2, (255, 255, 255), CARD))
    im = Image.composite(im, base, KMASK); d = ImageDraw.Draw(im)
    # city pins
    for name, lon, lat, start in (("Quetta", 67.0, 30.18, 1.6), ("Lahore", 74.35, 31.55, 3.9), ("Islamabad", 73.05, 33.69, 4.0), ("Swat", 72.36, 35.22, 4.1)):
        c = ease(seg(t, start, start + .4))
        if c > 0:
            x, y = pr(lon, lat); r = 7 * c
            d.ellipse([x - r, y - r, x + r, y + r], fill=mix(c, GOLD), outline=BG, width=2)
            d.text((x + 12, y - 15), name, font=TX(24, "Bold"), fill=mix(c, INK))
    chrome(im, "PMD FORECAST", col=BLUE); d = ImageDraw.Draw(im)
    rise(d, 40, 140, "Rain and snow are on the way", HK(64), t, .1)
    rise(d, 40, 222, "A westerly wave moves in from *9 to 11 December*", TX(32, "SemiBold"), t, .35, col=SOFT)
    # phase captions
    y = 920
    c1 = ease(seg(t, 1.3, 1.8)); card(im, (40, y, W - 40, y + 140), c1, outline=RAINC if c1 > 0 else None); d = ImageDraw.Draw(im)
    if c1 > 0:
        d.text((70, y + 20), "FROM WED 9 DEC", font=TX(26, "Bold"), fill=mix(c1, RAINC, CARD))
        rise(d, 70, y + 58, "Rain in Quetta, Zhob, Ziarat and north Balochistan", TX(34, "SemiBold"), t, 1.4, maxw=W - 150, bg=CARD)
    y2 = 1080; c2 = ease(seg(t, 3.6, 4.1)); card(im, (40, y2, W - 40, y2 + 190), c2, outline=SNOWC if c2 > 0 else None); d = ImageDraw.Draw(im)
    if c2 > 0:
        d.text((70, y2 + 20), "THU 10 - FRI 11 DEC  (KP SNOW FROM WED NIGHT)", font=TX(26, "Bold"), fill=mix(c2, SNOWC, CARD))
        rise(d, 70, y2 + 58, "*Rain* in Islamabad, Lahore, Faisalabad, Sialkot", TX(34, "SemiBold"), t, 3.7, maxw=W - 150, hi=RAINC, bg=CARD)
        rise(d, 70, y2 + 108, "*Snow* in Chitral, Swat, Kohistan, Mansehra", TX(34, "SemiBold"), t, 3.9, maxw=W - 150, hi=SNOWC, bg=CARD)
    srcline(d, "Pakistan Meteorological Department, via Dawn and Geo News")
    # progress bar
    d.rectangle([0, H - 8, int(W * t / D), H], fill=BLUE)
    return im

if __name__ == "__main__":
    n = int(D * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + ENC + ["-an", "-movflags", "+faststart", OUT + ".mp4"], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    cov = frame(6.0); cov.save(OUT + "_cover.png"); story(cov).save(OUT + "-story.png")
    print("ok", OUT, "thumbnailOffset_ms", 6000)
