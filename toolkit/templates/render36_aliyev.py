"""TPD 1 Dec: Trump-Aliyev, Section 907 (photo + graphics, no footage available; 4:5, music bed).
usage: python3 render36_aliyev.py stills t1 t2 ... | cover out.png | story cover.png out.png | render out.mp4 cover.png"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/home/claude/tpd_video"); sys.path.insert(0, "/home/claude/tpd_video/geo")
from tpdkit import *
from tpdkit import _topmask
import mapdata
SCR = "/tmp/claude-0/-home-claude/04568a91-6c0d-52e7-ace9-4b65b34445d8/scratchpad/v36"
PHOTO = "/tmp/claude-0/-home-claude/04568a91-6c0d-52e7-ace9-4b65b34445d8/scratchpad/img/jam.jpg"
FONTS = "/home/claude/tpd_video/fonts/"
_fe = {}
def AN(s):
    if s not in _fe: _fe[s] = ImageFont.truetype(FONTS + "Anton-Regular.ttf", s)
    return _fe[s]
M = 70; TB = (12, 14, 20)
CRED = "Photo: The White House (2025 archive), via JAMnews"; KICK = "WHITE HOUSE · 1 DEC"
SRC = Image.open(PHOTO).convert("RGB")
# blank the burned-in caption ("Arxiv foto, 2025: Ag Ev") - we credit on screen instead
_d = ImageDraw.Draw(SRC)
BLUR = SRC.resize((W, int(W * SRC.height / SRC.width))).resize((W // 8, H // 8)).filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BICUBIC)
def photo(im, cx, cy, z0, z1, k, shade):
    """Ken Burns on the still: crop a 4:5 window centred on (cx, cy) in source px, zooming z0->z1."""
    z = z0 + (z1 - z0) * k; ch = SRC.height / z; cw = ch * 4 / 5
    x0 = min(max(cx - cw / 2, 0), SRC.width - cw); y0 = min(max(cy - ch / 2, 0), SRC.height - ch)
    fr = SRC.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))
    im.paste(fr, (0, 0)); im.paste(BGI, (0, 0), shade)
def blurbg(im, a=.78):
    im.paste(BLUR, (0, 0)); im.paste(BGI, (0, 0), Image.new("L", (W, H), int(255 * a)))
LOW = vgrad(H, .05, .95, 1.6)
def credit(im, s=CRED):
    d = ImageDraw.Draw(im); f = TX(23, "SemiBold"); w_ = tw(f, s)
    d.rounded_rectangle([M - 12, H - 80, M + w_ + 12, H - 42], radius=6, fill=(0, 0, 0)); d.text((M, H - 76), s, font=f, fill=(235, 235, 235))
def top(im): chrome(im, KICK, GOLD)
def wl(f, s, mw=W - 2 * M): return wrap_rich(f, s, mw)
def rl(d, y, ls, font, t, start, step=.1, dur=.4, lh=None, col=INK, slide=60, x=M):
    lh = lh or int(font.size * 1.14)
    for i, ln in enumerate(ls):
        a = ease(seg(t, start + i * step, start + i * step + dur))
        if a > 0: draw_rich(d, x - int(slide * (1 - a)), y + i * lh, ln, font, col, GOLD, a, TB)
    return y + len(ls) * lh
def bar(d, x, y, t, start, w=150, h=10, col=GOLD):
    a = ease(seg(t, start, start + .5))
    if a > 0: d.rectangle([x, y, x + int(w * a), y + h], fill=col)

def s1(im, t, D):
    photo(im, 960, 540, 1.0, 1.12, t / D, LOW); d = ImageDraw.Draw(im)
    f = AN(118); q = ["TRUMP MOVES TO", "END *34 YEARS* OF", "US CURBS ON *BAKU*"]
    y = 1180 - len(q) * 128 - 40
    rl(d, y, q, f, t, -.4, step=.08, dur=.5, lh=128)
    yb = y + len(q) * 128 + 24; d.rectangle([M, yb + 8, M + 10, yb + 50], fill=GOLD)
    rl(d, yb, ["Aliyev at the White House today"], TX(44, "Bold"), t, .3, x=M + 28)
    top(im); credit(im)
def s2(im, t, D):
    photo(im, 1580, 700, 1.25, 1.4, t / D, vgrad(H, .1, .95, 1.4)); d = ImageDraw.Draw(im)
    rl(d, 700, ["ILHAM ALIYEV"], AN(110), t, .1, col=GOLD)
    rl(d, 828, ["President of Azerbaijan"], TX(44, "Bold"), t, .35)
    bar(d, M, 900, t, .7, w=220, h=8)
    f = TX(50, "Bold"); b = wl(f, "Trump plans to end US restrictions on Azerbaijan *“permanently”*, a White House official told Reuters.")
    rl(d, 935, b, f, t, 1.1, step=.12, lh=62)
    top(im); credit(im)
def s3(im, t, D):
    blurbg(im); d = ImageDraw.Draw(im)
    rl(d, 300, ["WHAT IS"], AN(90), t, .1)
    rl(d, 400, ["SECTION 907?"], AN(150), t, .25, col=GOLD)
    bar(d, M, 580, t, .6, w=260, h=10)
    f = TX(50, "Bold")
    y = rl(d, 630, wl(f, "A US law passed by Congress in *1992*, during the first Karabakh war."), f, t, 1.0, lh=64) + 30
    rl(d, y, wl(f, "It bars most US government aid to Azerbaijan’s government."), f, t, 2.6, lh=64)
    top(im); credit(im, "Sources: JAMnews, Political.org")
ROWS = [(.3, "1992", "Congress passes Section 907"), (1.5, "AUG 2025", "Trump signs a waiver at the White House"), (2.7, "1 DEC 2026", "Strategic partnership charter due; Trump moves to end the curbs")]
def s4(im, t, D):
    blurbg(im, .84); d = ImageDraw.Draw(im)
    rl(d, 210, ["HOW WE GOT HERE"], TX(40, "Bold"), t, .05, col=GOLD)
    y = 300; ax = M + 18
    a = ease(seg(t, .2, 3.4)); d.rectangle([ax, y + 20, ax + 6, y + 20 + int(760 * a)], fill=(60, 68, 86))
    fy = AN(80); fx = TX(44, "Bold")
    for s0, yr, txt in ROWS:
        k = ease(seg(t, s0, s0 + .45))
        if k > 0:
            r = int(16 * back(seg(t, s0, s0 + .5))); d.ellipse([ax + 3 - r, y + 40 - r, ax + 3 + r, y + 40 + r], fill=GOLD)
            d.text((ax + 50 + int(60 * (1 - k)), y), yr, font=fy, fill=mix(k, GOLD, TB))
            ls = wl(fx, txt, W - 2 * M - 70)
            for j, ln in enumerate(ls): d.text((ax + 50 + int(60 * (1 - k)), y + 100 + j * 54), ln, font=fx, fill=mix(k, INK, TB))
            y += 100 + len(ls) * 54 + 60
        else: y += 260
    top(im); credit(im, "Sources: JAMnews, Office of the President of Azerbaijan")
# ---- map ----
CTRY = mapdata.topo_countries({"Azerbaijan", "Armenia", "Georgia", "Iran", "Turkey", "Russia"})
LON0, LON1, LAT0, LAT1 = 43.0, 51.2, 37.6, 42.4
MX0, MY0, MX1 = M, 330, W - M
def proj(lon, lat):
    kx = (MX1 - MX0) / ((LON1 - LON0) * math.cos(math.radians(40)))
    return MX0 + (lon - LON0) * math.cos(math.radians(40)) * kx, MY0 + (LAT1 - lat) * kx
MAPCACHE = {}
def basemap():
    if "m" in MAPCACHE: return MAPCACHE["m"]
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for n, polys in CTRY.items():
        fill = {"Azerbaijan": (120, 92, 38), "Armenia": (48, 56, 74)}.get(n, (26, 32, 46))
        for p in polys: d.polygon([proj(*q) for q in p], fill=fill, outline=(70, 80, 100))
    MAPCACHE["m"] = im; return im
# approximate TRIPP alignment along Armenia's southern border (Syunik), Nakhchivan to mainland Azerbaijan
ROUTE = [(45.75, 38.97), (46.05, 38.95), (46.30, 38.90), (46.55, 38.95), (46.75, 39.05)]
def s5(im, t, D):
    im.paste(basemap(), (0, 0)); d = ImageDraw.Draw(im)
    lab = lambda lon, lat, s, f, c, a: d.text(proj(lon, lat), s, font=f, fill=mix(a, c, BG))
    a = ease(seg(t, .2, .7))
    lab(47.6, 40.9, "AZERBAIJAN", TX(38, "Bold"), INK, a); lab(44.2, 40.7, "ARMENIA", TX(34, "Bold"), SOFT, a)
    lab(44.6, 39.55, "NAKHCHIVAN", TX(28, "Bold"), GOLD, ease(seg(t, .8, 1.2))); lab(44.0, 38.1, "IRAN", TX(30, "Bold"), DIM, a)
    k = ease(seg(t, 1.4, 3.2)); pts = [proj(*q) for q in ROUTE]
    n = (len(pts) - 1) * k
    for i in range(int(n)): d.line([pts[i], pts[i + 1]], fill=GOLD, width=9)
    if k < 1 and int(n) < len(pts) - 1:
        f_ = n - int(n); p0, p1 = pts[int(n)], pts[int(n) + 1]; d.line([p0, (p0[0] + (p1[0] - p0[0]) * f_, p0[1] + (p1[1] - p0[1]) * f_)], fill=GOLD, width=9)
    y = 960; rl(d, y, ["THE TRUMP ROUTE (TRIPP)"], AN(72), t, 2.2, col=GOLD)
    f = TX(44, "Bold"); rl(d, y + 100, wl(f, "Agreed in August 2025: a transit link across Armenia joining mainland Azerbaijan to Nakhchivan."), f, t, 2.6, lh=56)
    top(im); credit(im, "Map: The Pakistan Daily, route approximate. Sources: JAMnews, President of Azerbaijan")
def s6(im, t, D):
    blurbg(im, .82); d = ImageDraw.Draw(im)
    rl(d, 250, ["THE CATCH"], AN(110), t, .1, col=GOLD); bar(d, M, 390, t, .4, w=200, h=8)
    f = TX(52, "Bold"); y = rl(d, 430, wl(f, "Only *Congress* can repeal the law itself. A president can only change how it is applied."), f, t, .7, lh=66)
    fq = LORA(46); q = wl(fq, "Not another waiver: tell Congress that Baku has met the law’s conditions.", W - 2 * M - 80)
    a = ease(seg(t, 3.0, 3.5)); yy = y + 70; hh = 120 + len(q) * 66
    if a > 0:
        yy += int(30 * (1 - a)); card(im, (M, yy, W - M, yy + hh), a, outline=GOLD); d = ImageDraw.Draw(im)
        for j, ln in enumerate(q): d.text((M + 40, yy + 30 + j * 66), ln, font=fq, fill=mix(a, INK, CARD))
        d.text((M + 40, yy + 40 + len(q) * 66), "The plan, per Michael Doran in the WSJ", font=TX(32, "Bold"), fill=mix(a, GOLD, CARD))
    top(im); credit(im, "Sources: JAMnews, Political.org, WSJ via Banker.az")
def s7(im, t, D):
    photo(im, 1580, 650, 1.5, 1.62, t / D, vgrad(H, .55, .96, 1.0)); d = ImageDraw.Draw(im)
    rl(d, 330, ["WHY IT MATTERS", "FOR PAKISTAN"], AN(104), t, .1, lh=116)
    bar(d, M, 580, t, .5, w=220, h=8)
    f = TX(50, "Bold"); y = rl(d, 620, wl(f, "Pakistan sold *JF-17 Block-III* fighter jets to Azerbaijan, ISPR said in 2024."), f, t, .9, lh=64) + 30
    rl(d, y, wl(f, "Closer US ties could open Baku to *US arms* too."), f, t, 2.6, lh=64)
    top(im); credit(im, "Sources: Dawn, Daily Pakistan")
def s8(im, t, D):
    photo(im, 960, 540, 1.12, 1.2, t / D, vgrad(H, .45, .95, 1.0)); d = ImageDraw.Draw(im)
    rl(d, 560, ["NEXT:"], AN(100), t, .1, col=GOLD)
    f = TX(58, "Bold"); y = rl(d, 690, wl(f, "The charter is due to be signed today. A full repeal still needs a vote in *Congress*."), f, t, .4, lh=72)
    rl(d, y + 50, ["Good news for Pakistan’s ally?"], TX(50, "Bold"), t, 2.4, col=SOFT)
    top(im); credit(im)
def s9(im, t, D):
    d = ImageDraw.Draw(im); c = ease(seg(t, .2, .8)); lg = LOGO_IM.resize((190, 190), Image.LANCZOS); y = 480 + int(30 * (1 - c))
    im.paste(fadeimg(lg, c), ((W - 190) // 2, y), fadeimg(lg, c)); f = HX(62); s_ = "thepakistandaily.com"
    d.text(((W - tw(f, s_)) // 2, y + 240), s_, font=f, fill=mix(ease(seg(t, .5, 1.1)), INK))
SCENES = [("s1", 5.5, s1), ("s2", 7.0, s2), ("s3", 7.5, s3), ("s4", 7.5, s4), ("s5", 8.0, s5), ("s6", 8.5, s6),
          ("s7", 7.5, s7), ("s8", 6.5, s8), ("end", 3.4, s9)]
SH = Show(SCENES)

def cover(path):
    im = Image.new("RGB", (W, H), BG); photo(im, 960, 540, 1.05, 1.05, 0, vgrad(H, .0, .92, 2.2))
    im.paste(BLACK, (0, 0), _topmask); d = ImageDraw.Draw(im)
    im.paste(LOGO_IM.resize((64, 64), Image.LANCZOS), (M, 44)); d.text((M + 80, 56), "THE PAKISTAN DAILY", font=HX(34), fill=INK)
    f = AN(118); q = ["TRUMP MOVES TO", "END *34 YEARS* OF", "US CURBS ON *BAKU*"]; y = H - 120 - 70 - len(q) * 128
    for ln in q: draw_rich(d, M, y, ln, f, INK, GOLD); y += 128
    d.rectangle([M, y + 18, M + 10, y + 56], fill=GOLD); d.text((M + 28, y + 12), "Section 907, explained", font=TX(42, "Bold"), fill=INK)
    d.text((M, H - 62), CRED, font=TX(24), fill=SOFT)
    im.save(path)
def story(cov, path):
    SW, SHh = 1080, 1920; im = Image.new("RGB", (SW, SHh), BG); c = Image.open(cov).convert("RGB")
    bgc = c.resize((SW, int(SW * 1.25))).filter(ImageFilter.GaussianBlur(40)); im.paste(bgc, (0, (SHh - bgc.height) // 2)); im.paste(Image.new("RGB", (SW, SHh), BG), (0, 0), Image.new("L", (SW, SHh), 190))
    cw = int(SW * .75); ch = int(cw * 1.25); c = c.resize((cw, ch), Image.LANCZOS); x, y = (SW - cw) // 2, 300
    d = ImageDraw.Draw(im); d.rectangle([x - 4, y - 4, x + cw + 3, y + ch + 3], fill=GOLD); im.paste(c, (x, y))
    f = HX(48); s_ = "NEW VIDEO · thepakistandaily"; d.text(((SW - tw(f, s_)) // 2, y + ch + 60), s_, font=f, fill=INK)
    im.save(path)

if __name__ == "__main__":
    os.makedirs(SCR, exist_ok=True)
    if sys.argv[1] == "stills": SH.stills(SCR, list(map(float, sys.argv[2:]))); sys.exit()
    if sys.argv[1] == "cover": cover(sys.argv[2]); sys.exit()
    if sys.argv[1] == "story": story(sys.argv[2], sys.argv[3]); sys.exit()
    SH.render(sys.argv[1], sys.argv[2], SCR, "/home/claude/tpd_video/audio/Stormfront.mp3", [], mvol=(.17, .17))
