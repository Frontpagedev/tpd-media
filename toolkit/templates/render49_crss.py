"""TPD: CRSS annual security report - 2026 Pakistan's deadliest year since 2015 (no VO, natural sound + DarkTimes bed).
Adapted from templates/render48_keran.py.
Usage: render49_crss.py x out.mp4 | render49_crss.py x stills t... | render49_crss.py x covers cover.png story.png"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/home/claude/tpd_video")
from render2 import clamp, ease, seg, tw, wrap, LOGO_IM, fadeimg

HERE = "/home/claude/tpd_video"
sys.path.insert(0, os.path.join(HERE, "geo")); import mapdata
SCR = "/tmp/claude-0/-home-claude/2f559c27-b3ee-58db-b69e-86f92e25dd78/scratchpad/p49"
FPS = 30
BG = (10, 14, 20); BG2 = (20, 30, 44); INK = (246, 247, 250); SOFT = (190, 198, 214); DIM = (120, 130, 150)
ACC = (0, 170, 110); GOLD = (232, 190, 96); RED = (220, 40, 40); CYAN = (80, 190, 230)
ID = "/usr/share/fonts/opentype/inter/"
_f = {}
def F(n, s):
    k = (n, s)
    if k not in _f: _f[k] = ImageFont.truetype(ID + n, s)
    return _f[k]
HK = lambda s: F("InterDisplay-Black.otf", s); HX = lambda s: F("InterDisplay-ExtraBold.otf", s)
TX = lambda s, w="Medium": F(f"Inter-{w}.otf", s)
def mix(a, c, bg=BG): return tuple(int(bg[j] + (c[j] - bg[j]) * clamp(a)) for j in range(3))

MODE = sys.argv[1] if len(sys.argv) > 1 else "x"; R = MODE == "reel"
W, H = (1080, 1920) if R else (1080, 1350)
M = 48  # safe side margin

FT = "/home/claude/tpd_video/crss_src/"
A = FT + "khyber_express.mp4"; B = FT + "tarlai_pti.mp4"
P_DUNYA = FT + "bara-blast-dunya-photo.jpg"; P_TRIB = FT + "bara-blast-tribune-photo.jpg"; P_TAHIR = FT + "tarlai_tahirkhan.png"
CR_A = "Video: Express News · Bara, Khyber, 24 Dec"; CR_B = "Video: Press Trust of India · Tarlai, Islamabad, 6 Feb"
CR_DUNYA = "Photo: Dunya News · Bara, 24 Dec"; CR_TRIB = "Photo: Express Tribune · Bara, 24 Dec"; CR_TAHIR = "Photo: Tahir Khan on X · Tarlai, 6 Feb"

class Clip:
    """Sequential ffmpeg reader at native size; freezes on last good frame if the source runs out."""
    def __init__(self, path):
        self.path = path; self.p = None; self.next = None; self.last = None
        w, h = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                                        "-of", "csv=p=0", path]).decode().strip().split(",")[:2]
        self.w, self.h = int(w), int(h)
    def frame(self, st):
        idx = round(st * FPS)
        if self.p is None or self.next != idx:
            if self.p: self.p.kill()
            self.p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-ss", f"{idx / FPS:.3f}", "-i", self.path, "-vf", f"fps={FPS}",
                                       "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL); self.next = idx
        n = self.w * self.h * 3; b = self.p.stdout.read(n); self.next += 1
        if len(b) == n: self.last = Image.frombytes("RGB", (self.w, self.h), b)
        return self.last if self.last is not None else Image.new("RGB", (self.w, self.h), BG)
CA = Clip(A); CB = Clip(B)
IM_DUNYA = Image.open(P_DUNYA).convert("RGB")
IM_TRIB = Image.open(P_TRIB).convert("RGB").crop((330, 0, 636, 480))   # right half of the 2-up: emergency entrance, Rescue 1122
IM_TAHIR = Image.open(P_TAHIR).convert("RGB").crop((0, 0, 680, 415))   # drop the bottom strip (stain on the planter)

def blurbg(src):
    sm = src.resize((max(1, W // 10), max(1, H // 10)), Image.BILINEAR, box=_coverbox(src))
    sm = sm.filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BILINEAR)
    return Image.blend(sm, Image.new("RGB", (W, H), (0, 0, 0)), .55)
def _coverbox(im):
    s = max(W / im.width, H / im.height); cw, ch = W / s, H / s
    return (max(0, (im.width - cw) / 2), max(0, (im.height - ch) / 2), min(im.width, (im.width + cw) / 2), min(im.height, (im.height + ch) / 2))

def plate(src, z=1.0, anchor=(.5, .5)):
    """Picture fitted whole inside the frame (contain) over a blurred, darkened copy; push-in z scales about `anchor`."""
    im = blurbg(src); s0 = min(W / src.width, H / src.height); s = s0 * z
    pw, ph = int(round(src.width * s)), int(round(src.height * s))
    bx, by = (W - src.width * s0) / 2, (H - src.height * s0) / 2
    ax, ay = bx + anchor[0] * src.width * s0, by + anchor[1] * src.height * s0
    x, y = int(round(ax - anchor[0] * pw)), int(round(ay - anchor[1] * ph))
    im.paste(src.resize((pw, ph), Image.BILINEAR), (x, y)); return im

def brand(im):
    d = ImageDraw.Draw(im); y = 30
    im.paste(LOGO_IM.resize((46, 46), Image.LANCZOS), (M, y)); d.text((M + 58, y + 8), "THE PAKISTAN DAILY", font=HX(26), fill=INK)
def credit(im, text, y1=None):
    d = ImageDraw.Draw(im); f = TX(22, "SemiBold"); w_ = tw(f, text) + 28
    x1 = W - M; y1 = y1 or H - 40
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([x1 - w_, y1 - 36, x1, y1], radius=8, fill=(0, 0, 0, 170))
    im.paste(lay, (0, 0), lay); d.text((x1 - w_ + 14, y1 - 31), text, font=f, fill=(230, 230, 230))
def headline(im, text, t, kicker=None, start=.0, y=104, size=58, animate=True, kcol=GOLD, sub=None, subsize=34, big=None, bigsize=120):
    """Bold headline strip: dark plate + red accent bar; optional huge `big` line above the text and a smaller `sub` line."""
    f = HX(size); lh = int(size * 1.16); ls = wrap(f, text, W - 2 * M - 56) if text else []
    sf = TX(subsize, "SemiBold"); sls = wrap(sf, sub, W - 2 * M - 56) if sub else []; slh = int(subsize * 1.3)
    kf = TX(25, "Bold"); kh = 40 if kicker else 0; bf = HK(bigsize); bh_ = int(bigsize * 1.08) if big else 0
    bh = kh + bh_ + len(ls) * lh + (len(sls) * slh + 8 if sls else 0) + 34
    a0 = 1.0 if not animate else ease(seg(t, start, start + .35))
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rectangle([M, y, M + int((W - 2 * M) * a0), y + bh], fill=(8, 10, 14, 215))
    dl.rectangle([M, y, M + 10, y + int(bh * a0)], fill=RED + (255,))
    im.paste(lay, (0, 0), lay); d = ImageDraw.Draw(im); yy = y + 18
    if kicker:
        b = 1.0 if not animate else ease(seg(t, start + .1, start + .5))
        d.text((M + 32 + int(-30 * (1 - b)), yy), kicker, font=kf, fill=mix(b, kcol, (8, 10, 14))); yy += kh
    if big:
        b = 1.0 if not animate else ease(seg(t, start + .1, start + .5))
        d.text((M + 30, yy - int(bigsize * .1)), big, font=bf, fill=mix(b, RED if False else INK, (8, 10, 14))); yy += bh_
    for i, ln in enumerate(ls):
        b = 1.0 if not animate else ease(seg(t, start + .15 + i * .1, start + .6 + i * .1))
        d.text((M + 32, yy + i * lh + int(22 * (1 - b))), ln, font=f, fill=mix(b, INK, (8, 10, 14)))
    yy += len(ls) * lh
    for i, ln in enumerate(sls):
        b = 1.0 if not animate else ease(seg(t, start + .4 + i * .1, start + .9 + i * .1))
        d.text((M + 32, yy + 4 + i * slh), ln, font=sf, fill=mix(b, SOFT, (8, 10, 14)))
    return y + bh

def panel(im, box, a=200):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle(box, radius=14, fill=(8, 10, 14, a))
    im.paste(lay, (0, 0), lay)

def counter(d, x, y, t, s0, val, suf, lab, col, size=96, pre=""):
    b = ease(seg(t, s0, s0 + 1.3)); n = int(round(val * b))
    d.text((x, y), f"{pre}{n:,}{suf}", font=HK(size), fill=mix(min(1, b * 3), col, (8, 10, 14)))
    d.text((x + 2, y + int(size * 1.12)), lab, font=TX(32, "SemiBold"), fill=mix(min(1, b * 3), SOFT, (8, 10, 14)))

def footage(clip, src0, cr, text, kicker=None, animate=True, z1=1.06, anchor=(.5, .5), prep=None, extra=None, **kw):
    def fn(t, D):
        fr = clip.frame(src0 + t)
        if prep: fr = prep(fr)
        im = plate(fr, 1.0 + (z1 - 1.0) * t / D, anchor)
        headline(im, text, t, kicker, animate=animate, **kw); brand(im)
        if extra: extra(im, t, D)
        credit(im, cr); return im
    return fn

def photo(src, cr, text, z1=1.12, anchor=(.5, .5), **kw):
    def fn(t, D):
        im = plate(src, 1.0 + (z1 - 1.0) * ease(t / D * .9 + .1) if False else 1.0 + (z1 - 1.0) * t / D, anchor)
        headline(im, text, t, **kw); brand(im); credit(im, cr); return im
    return fn

def background(t):
    g = np.linspace(0, 1, H)[:, None, None]
    return Image.fromarray((np.array(BG) * (1 - g) + np.array(BG2) * g).repeat(W, 1).astype(np.uint8))
BGIMG = background(0)
_gbg = {}
def darkbg():
    if "b" not in _gbg:
        b = blurbg(Clip(A).frame(30.0)).filter(ImageFilter.GaussianBlur(14))
        _gbg["b"] = Image.blend(b, BGIMG, .55)
    return _gbg["b"].copy()

def title(d, t, s, y=130, size=64, col=INK):
    f = HX(size); ls = wrap(f, s, W - 2 * M)
    for i, ln in enumerate(ls):
        b = ease(seg(t, .1 + i * .1, .6 + i * .1)); d.text((M, y + i * int(size * 1.18) + int(24 * (1 - b))), ln, font=f, fill=mix(b, col))
    y += len(ls) * int(size * 1.18) + 18
    d.rectangle([M, y, M + int(200 * ease(seg(t, .4, 1.0))), y + 6], fill=RED)
    return y + 40

# ---------- scene 2 extra: counters ----------
def s2_extra(im, t, D):
    y0 = 900; panel(im, [M, y0, W - M, y0 + 300], 205); d = ImageDraw.Draw(im)
    counter(d, M + 36, y0 + 30, t, .3, 1142, "", "incidents", GOLD)
    counter(d, W // 2 + 20, y0 + 30, t, .9, 1697, "", "injured", CYAN)
    b = ease(seg(t, 1.8, 2.4)); d.text((M + 36, y0 + 220), "Data to 28 December", font=TX(30, "Medium"), fill=mix(b, DIM, (8, 10, 14)))

# ---------- scene 3: rising violence bars ----------
YEARS = [("2021", 38), ("2022", 15), ("2023", 56), ("2024", 67), ("2025", 34), ("2026", 11)]
def s_rise(t, D):
    im = darkbg(); d = ImageDraw.Draw(im); brand(im)
    y = title(d, t, "Sixth straight year of rising violence")
    d.text((M, y - 10), "Change in deaths from the year before", font=TX(30, "Medium"), fill=mix(ease(seg(t, .5, 1.0)), SOFT))
    y += 50; gap = 112; x0 = M + 150; maxw = W - M - x0 - 150
    for i, (yr, p) in enumerate(YEARS):
        s0 = .7 + i * .4; b = ease(seg(t, s0, s0 + .7)); yy = y + i * gap; last = yr == "2026"
        col = RED if last else GOLD
        d.text((M, yy + 12), yr, font=HX(48), fill=mix(min(1, b * 2), INK))
        d.rounded_rectangle([x0, yy + 14, x0 + maxw, yy + 64], radius=10, fill=(26, 32, 44))
        bw = int(maxw * p / 70 * b)
        if bw > 4: d.rounded_rectangle([x0, yy + 14, x0 + bw, yy + 64], radius=10, fill=col)
        d.text((x0 + bw + 18, yy + 10), f"+{int(round(p * b))}%", font=HK(50), fill=mix(min(1, b * 2), col))
    yf = y + 6 * gap + 30; b = ease(seg(t, 3.6, 4.2))
    panel(im, [M, yf, W - M, yf + 100], int(220 * b)); d = ImageDraw.Draw(im)
    s = "2015: 4,366 killed  ·  2026: 3,801"; f = HX(44)
    d.text(((W - tw(f, s)) // 2, yf + 24 + int(16 * (1 - b))), s, font=f, fill=mix(b, INK, (8, 10, 14)))
    return im

# ---------- scene 4: map ----------
CS = .866
_g = {}
def geo():
    if not _g: _g["pk"] = mapdata.provinces()
    return _g
def s_map(t, D):
    im = darkbg(); d = ImageDraw.Draw(im); brand(im)
    G = geo(); k = 55; cx, cy, oy = 69.3, 30.35, 735
    P = lambda lon, lat: (W / 2 + (lon - cx) * k * CS, oy - (lat - cy) * k)
    hb = ease(seg(t, .6, 1.6)); pulse = .85 + .15 * math.sin(t * 4) if hb >= 1 else hb
    for nm, polys in G["pk"].items():
        for p in polys:
            if nm == "Baluchistan": d.polygon([P(x, y) for x, y in p], fill=mix(pulse, (200, 34, 34), (32, 40, 56)), outline=(255, 120, 120))
            else: d.polygon([P(x, y) for x, y in p], fill=(32, 40, 56), outline=(78, 90, 112))
    f = TX(24, "SemiBold"); d.text((W - M - tw(f, "Map: The Pakistan Daily"), 40), "Map: The Pakistan Daily", font=f, fill=DIM)
    # label on Balochistan
    lx, ly = P(65.6, 28.0); b = ease(seg(t, 1.0, 1.5))
    s = "BALOCHISTAN"; fl = HX(34); d.text((lx - tw(fl, s) // 2, ly - 20), s, font=fl, fill=mix(b, INK, (200, 34, 34)))
    # top text: counter
    y = 120; panel(im, [M, y, W - M, y + 230], 210); d = ImageDraw.Draw(im)
    b = ease(seg(t, .2, 1.6)); n = int(round(1926 * b))
    d.text((M + 32, y + 18), f"Balochistan: {n:,} killed", font=HX(66), fill=mix(min(1, b * 3), INK, (8, 10, 14)))
    b2 = ease(seg(t, 1.6, 2.2)); d.text((M + 32, y + 112), "more than double 2025 (956)", font=TX(42, "SemiBold"), fill=mix(b2, GOLD, (8, 10, 14)))
    # bottom comparison bars
    yb = 1110; panel(im, [M, yb, W - M, yb + 170], 200); d = ImageDraw.Draw(im); mx = W - 2 * M - 330
    for i, (lab, v, col, s0) in enumerate([("2025", 956, DIM, 2.4), ("2026", 1926, RED, 3.0)]):
        bb = ease(seg(t, s0, s0 + .8)); yy = yb + 28 + i * 66
        d.text((M + 28, yy), lab, font=HX(40), fill=mix(min(1, bb * 2), INK, (8, 10, 14)))
        bw = int(mx * v / 1926 * bb); d.rounded_rectangle([M + 150, yy + 4, M + 150 + max(bw, 6), yy + 46], radius=8, fill=col)
        d.text((M + 150 + bw + 16, yy), f"{int(round(v * bb)):,}", font=HX(40), fill=mix(min(1, bb * 2), col if col != DIM else SOFT, (8, 10, 14)))
    return im

# ---------- scene 7: donut ----------
def s_split(t, D):
    im = darkbg(); d = ImageDraw.Draw(im); brand(im)
    y = title(d, t, "Who was killed in 2026", size=60)
    cx, cy, r, ri = W // 2, y + 250, 230, 150
    p = ease(seg(t, .6, 2.6)); a_m = 360 * .622 * p; a_c = 360 * .378 * p
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(26, 32, 44))
    if a_m > 0: d.pieslice([cx - r, cy - r, cx + r, cy + r], -90, -90 + a_m, fill=GOLD)
    if a_c > 0: d.pieslice([cx - r, cy - r, cx + r, cy + r], -90 + 360 * .622, -90 + 360 * .622 + a_c, fill=RED)
    d.ellipse([cx - ri, cy - ri, cx + ri, cy + ri], fill=(14, 19, 28))
    s = f"{int(round(3801 * p)):,}"; f = HK(64); d.text((cx - tw(f, s) // 2, cy - 52), s, font=f, fill=INK)
    f2 = TX(28, "SemiBold"); d.text((cx - tw(f2, "killed") // 2, cy + 22), "killed", font=f2, fill=SOFT)
    y2 = cy + r + 40; colw = (W - 2 * M - 30) // 2
    for i, (col, val, pc, lab, extra, s0) in enumerate([
            (GOLD, 2364, "62%", "militants killed", "in at least 389 security operations", 1.4),
            (RED, 1437, "38%", "civilians and security personnel", None, 2.4)]):
        b = ease(seg(t, s0, s0 + 1.0)); x = M + i * (colw + 30)
        panel(im, [x, y2, x + colw, y2 + 300], int(210 * min(1, b * 2))); d = ImageDraw.Draw(im)
        d.rectangle([x, y2, x + 8, y2 + 300], fill=col)
        d.text((x + 28, y2 + 16), f"{int(round(val * b)):,}", font=HK(78), fill=mix(min(1, b * 2), col, (8, 10, 14)))
        d.text((x + 28 + tw(HK(78), f"{val:,}") + 14, y2 + 46), f"({pc})", font=HX(38), fill=mix(min(1, b * 2), INK, (8, 10, 14)))
        yy = y2 + 112
        for ln in wrap(TX(32, "Bold"), lab, colw - 50):
            d.text((x + 28, yy), ln, font=TX(32, "Bold"), fill=mix(min(1, b * 2), INK, (8, 10, 14))); yy += 40
        if extra:
            b3 = ease(seg(t, s0 + .8, s0 + 1.4))
            for ln in wrap(TX(28, "Medium"), extra, colw - 50):
                d.text((x + 28, yy + 6), ln, font=TX(28, "Medium"), fill=mix(b3, SOFT, (8, 10, 14))); yy += 36
    return im

# ---------- scene 10 extra: 96% bar ----------
def s10_extra(im, t, D):
    y0 = 1040; panel(im, [M, y0, W - M, y0 + 150], 205); d = ImageDraw.Draw(im)
    b = ease(seg(t, .6, 2.4)); x0, x1 = M + 30, W - M - 30
    d.rounded_rectangle([x0, y0 + 30, x1, y0 + 80], radius=10, fill=(40, 46, 60))
    d.rounded_rectangle([x0, y0 + 30, x0 + max(8, int((x1 - x0) * .962 * b)), y0 + 80], radius=10, fill=RED)
    s = f"{96 * b:.0f}%"; d.text((x0 + 12, y0 + 30), s, font=HX(40), fill=INK)
    bb = ease(seg(t, 1.0, 1.6)); f = TX(25, "Medium")
    d.text((x0, y0 + 96), "Source: Centre for Research and Security Studies (CRSS)", font=f, fill=mix(bb, SOFT, (8, 10, 14)))

def s8_extra(im, t, D):
    y0 = 1010; panel(im, [M, y0, M + 520, y0 + 150], 210); d = ImageDraw.Draw(im)
    b = ease(seg(t, .4, 1.6)); n = int(round(15 + 22 * b))
    d.text((M + 28, y0 + 14), f"{n}", font=HK(96), fill=RED)
    d.text((M + 28 + tw(HK(96), "37") + 24, y0 + 30), "killed in 2026", font=TX(34, "Bold"), fill=INK)
    d.text((M + 28 + tw(HK(96), "37") + 24, y0 + 78), "15 in 2025", font=TX(30, "Medium"), fill=SOFT)

def pti_prep(fr): return fr.crop((0, 0, fr.width, 390))  # keep the PTI watermark (top right), drop the floor strip

def s_end(t, D):
    im = BGIMG.copy(); d = ImageDraw.Draw(im)
    c = ease(seg(t, .1, .8)); lg = LOGO_IM.resize((300, 300), Image.LANCZOS)
    im.paste(fadeimg(lg, c), ((W - 300) // 2, 400 + int(30 * (1 - c))))
    b = ease(seg(t, .5, 1.2)); f = HX(46); s = "thepakistandaily.com"
    d.text(((W - tw(f, s)) // 2, 780), s, font=f, fill=mix(b, INK))
    d.rectangle([(W - 160) // 2, 860, (W - 160) // 2 + int(160 * ease(seg(t, .8, 1.4))), 866], fill=RED)
    return im

COVER_T = 22.5
def cover_img(w=None, h=None, story=False):
    global W, H
    w0, h0 = W, H
    if w: W, H = w, h
    try:
        src = Clip(A).frame(COVER_T); im = plate(src, 1.0)
        kw = dict(kicker="CRSS REPORT · 2026", animate=False, big="3,801 killed")
        if story:
            brand(im); headline(im, "Pakistan's deadliest year since 2015", 0, y=170, size=64, bigsize=150, **kw)
            d = ImageDraw.Draw(im); f = HX(40); s = "thepakistandaily.com"
            lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([(W - tw(f, s)) // 2 - 30, H - 330, (W + tw(f, s)) // 2 + 30, H - 260], radius=12, fill=(8, 10, 14, 215))
            im.paste(lay, (0, 0), lay); d.text(((W - tw(f, s)) // 2, H - 318), s, font=f, fill=INK)
            credit(im, "Video: Express News", H - 200)
        else:
            brand(im); headline(im, "Pakistan's deadliest year since 2015", 0, size=62, bigsize=140, **kw); credit(im, "Video: Express News")
        return im
    finally: W, H = w0, h0
COVER = None
def s_cover(t, D):
    global COVER
    if COVER is None: COVER = cover_img()
    return COVER

SCENES = [("s1", 7.0, footage(CA, 1.0, CR_A, "2026 was Pakistan's deadliest year since 2015", kicker="CRSS ANNUAL SECURITY REPORT",
                                animate=False, big="3,801 killed", bigsize=124, size=50)),
          ("s2", 7.0, footage(CA, 16.0, CR_A, "Violence across Pakistan in 2026", extra=s2_extra, size=52)),
          ("rise", 7.0, s_rise),
          ("map", 7.0, s_map),
          ("kp", 7.0, photo(IM_DUNYA, CR_DUNYA, "Khyber Pakhtunkhwa: over 1,730 killed", sub="down about 26% from 2,331", subsize=40)),
          ("trib", 7.0, photo(IM_TRIB, CR_TRIB, "1,437 civilians and security personnel killed", sub="in about 753 attacks", subsize=40, z1=1.08)),
          ("split", 7.0, s_split),
          ("isb", 4.0, footage(CB, 13.0, CR_B, "Islamabad: 37 killed, up from 15", prep=pti_prep, extra=s8_extra, z1=1.04, anchor=(.97, .05))),
          ("tarlai", 4.0, photo(IM_TAHIR, CR_TAHIR, "Most in the 6 February Tarlai imambargah bombing", z1=1.10, anchor=(.45, .55))),
          ("s10", 7.0, footage(CA, 39.5, CR_A, "Balochistan and KP: over 96% of all deaths", extra=s10_extra)),
          ("end", 3.0, s_end),
          ("cover", 0.6, s_cover)]
STARTS = np.cumsum([0] + [D for _, D, _ in SCENES]).tolist(); TR = .25; DUR = STARTS[-1]

def gen():
    prev = None
    for i, (n, D, fn) in enumerate(SCENES):
        N = int(round(D * FPS)); last = None
        for k in range(N):
            tl = k / FPS; im = fn(tl, D)
            if prev is not None and tl < TR and n != "cover": im = Image.blend(prev, im, ease(tl / TR))
            last = im; yield im
        prev = last
def at(t):
    for i, (n, D, fn) in enumerate(SCENES):
        if t < STARTS[i + 1] or i == len(SCENES) - 1: return fn(min(t - STARTS[i], D - 1e-3), D)

ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", str(FPS)]
if __name__ == "__main__":
    os.makedirs(SCR, exist_ok=True)
    if sys.argv[2] == "stills":
        for s in map(float, sys.argv[3:]): at(s).save(os.path.join(SCR, f"st_{s:05.1f}.png"))
        sys.exit()
    if sys.argv[2] == "covers":
        cover_img().save(sys.argv[3]); cover_img(1080, 1920, story=True).save(sys.argv[4]); sys.exit()
    out = sys.argv[2]; silent = os.path.join(SCR, f"{MODE}_silent.mp4")
    if not (len(sys.argv) > 3 and sys.argv[3] == "audio-only"):
        pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + ENC + [silent], stdin=subprocess.PIPE)
        for im in gen(): pr.stdin.write(im.tobytes())
        pr.stdin.close(); assert pr.wait() == 0
    # audio: Express natural sound (s1, s2, s10), PTI natural sound (isb), DarkTimes bed from 0 s (up on graphics/photos/end)
    XF = .15
    ASEG = [(2, 1.0, 7.0, 0.0), (2, 16.0, 7.0, 7.0), (3, 13.0, 4.0, 49.0), (2, 39.5, 7.0, 57.0)]
    fc = []
    for i, (inp, s0, d0, at_) in enumerate(ASEG):
        fin = f"afade=t=in:d={XF}," if i else ""
        fc.append(f"[{inp}:a]atrim={s0}:{s0 + d0 + XF},asetpts=PTS-STARTPTS,volume=1.0,{fin}afade=t=out:st={d0:.2f}:d={XF},adelay={int(at_ * 1000)}:all=1[a{i}]")
    up = lambda t0: f"clip((t-{t0})/0.6,0,1)"
    g = f"0.30+0.70*{up(13.7)}-0.62*{up(48.7)}+0.62*{up(52.7)}-0.62*{up(56.7)}+0.62*{up(63.7)}"
    fc.append(f"[1:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,volume='{g}':eval=frame,afade=t=out:st={DUR - 0.7}:d=0.7[m]")
    fc.append("".join(f"[a{i}]" for i in range(len(ASEG))) + f"[m]amix=inputs={len(ASEG) + 1}:duration=longest:normalize=0,atrim=0:{DUR},loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", os.path.join(HERE, "audio/DarkTimes.mp3"), "-i", A, "-i", B,
                    "-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-t", f"{DUR}", "-movflags", "+faststart", out], check=True)
    print("done", DUR)
