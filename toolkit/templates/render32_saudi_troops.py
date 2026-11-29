"""TPD 29 Nov: Pakistan Army troops head to Saudi Arabia (adapted from render31; four ISPR stills, Ken Burns, map, timeline).
usage: python3 render32_saudi_troops.py stills t1 t2 ... | cover out.png | story cover.png out.png | render out.mp4 cover.png"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/home/claude/tpd_video")
from tpdkit import *
from tpdkit import _topmask
sys.path.insert(0, "/home/claude/tpd_video/geo")
from mapdata import topo_countries
SCR = "/tmp/claude-0/-home-claude/37e4f5ba-b231-5239-bb92-920998530b68/scratchpad/v32"
FT = "/home/claude/tpd_video/footage/saudi-troops/"
FONTS = "/home/claude/tpd_video/fonts/"
MUSIC = "/home/claude/tpd_video/audio/Crusade.mp3"
_fe = {}
def AN(s):
    if s not in _fe: _fe[s] = ImageFont.truetype(FONTS + "Anton-Regular.ttf", s)
    return _fe[s]
M = 70  # safe margin
CREDIT = "Photo: ISPR"

# ---------- stills: pre-upscaled 2x (lanczos) so the Ken Burns crops stay crisp ----------
_ph = {}
def PH(n):
    if n not in _ph:
        im = Image.open(FT + f"ph{n}.jpg").convert("RGB"); _ph[n] = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    return _ph[n]
def box(n, cx, cy, w):
    """4:5 crop box in source px (1280-wide coords), clamped inside the photo."""
    sw, sh = PH(n).width / 2, PH(n).height / 2; h = w * 1.25
    if h > sh: h = sh; w = h * .8
    cx = min(max(cx, w / 2), sw - w / 2); cy = min(max(cy, h / 2), sh - h / 2)
    return cx, cy, w
def kb(im, n, a, b, k):
    """Ken Burns between framings a=(cx,cy,w) and b at progress k."""
    cx, cy, w = [a[i] + (b[i] - a[i]) * k for i in range(3)]; cx, cy, w = box(n, cx, cy, w); h = w * 1.25
    fr = PH(n).transform((W, H), Image.EXTENT, (2 * (cx - w / 2), 2 * (cy - h / 2), 2 * (cx + w / 2), 2 * (cy + h / 2)), Image.BICUBIC)
    im.paste(fr, (0, 0))
def shade(im, m): im.paste(BGI, (0, 0), m)
LOW = Image.fromarray(np.clip(np.clip((np.linspace(0, 1, H) - .30) / .55, 0, 1) ** 1.1 * 235, 0, 255).astype(np.uint8)[:, None].repeat(W, 1), "L")
MID = Image.fromarray(np.clip(np.clip((np.linspace(0, 1, H) - .22) / .38, 0, 1) * 225, 0, 255).astype(np.uint8)[:, None].repeat(W, 1), "L")
LOW6 = Image.fromarray(np.clip(np.clip((np.linspace(0, 1, H) - .36) / .2, 0, 1) * 225, 0, 255).astype(np.uint8)[:, None].repeat(W, 1), "L")
lin = lambda t, D: t / D

def credit(im, s=CREDIT):
    d = ImageDraw.Draw(im); f = TX(28, "SemiBold"); w_ = tw(f, s)
    d.rounded_rectangle([M - 12, H - 88, M + w_ + 12, H - 44], radius=6, fill=(0, 0, 0)); d.text((M, H - 84), s, font=f, fill=(235, 235, 235))
def top(im, kicker=None): chrome(im, kicker, GOLD)
def lines(d, y, ls, font, cols, t, start=0, step=.12, dur=.4, lh=None, x=M, slide=60):
    lh = lh or int(font.size * 1.12)
    for i, (ln, c) in enumerate(zip(ls, cols)):
        a = ease(seg(t, start + i * step, start + i * step + dur))
        if a > 0: d.text((x - int(slide * (1 - a)), y + i * lh), ln, font=font, fill=mix(a, c, (12, 14, 20)))
    return y + len(ls) * lh
def rich(d, y, s, font, t, start, lh, step=.1, col=INK, x=M, mw=W - 2 * M):
    ls = wrap_rich(font, s, mw)
    for i, ln in enumerate(ls):
        a = ease(seg(t, start + i * step, start + i * step + .4))
        if a > 0: draw_rich(d, x - int(50 * (1 - a)), y + i * lh, ln, font, col, GOLD, a, (12, 14, 20))
    return y + len(ls) * lh
def wl(font, s, mw=W - 2 * M): return wrap(font, s, mw)

# ---------- scenes ----------
# Scene 1: ph2. Shot A wide crowd with a fast punch-in on the first beat; shot B tight pan Asif -> ambassador.
CUT1 = 2.7
def s1(im, t, D):
    if t < CUT1:
        p = .55 * ease(seg(t, 0, .35)) + .45 * seg(t, .35, CUT1)   # fast punch then slow creep
        kb(im, 2, (640, 426, 681), (665, 410, 540), p)
    else:
        kb(im, 2, (600, 440, 440), (730, 425, 395), seg(t, CUT1, D))
    shade(im, LOW); d = ImageDraw.Draw(im)
    f = AN(118); a1 = wl(f, "PAKISTAN ARMY TROOPS"); a2 = wl(f, "ARE HEADING TO SAUDI ARABIA.")
    y = 1235 - (len(a1) + len(a2)) * 126
    lines(d, y, a1 + a2, f, [INK] * len(a1) + [GOLD] * len(a2), t, start=-.1, step=.12, dur=.3, lh=126, slide=90)
    top(im, "ISPR · 29 NOV 2026"); credit(im)
# Scene 2: ph1. Shot A pan across the stage; shot B push-in on the ambassador and Asif.
CUT2 = 3.4
def s2(im, t, D):
    if t < CUT2: kb(im, 1, (330, 397, 635), (600, 397, 600), seg(t, 0, CUT2))
    else: kb(im, 1, (640, 417, 500), (650, 398, 425), seg(t, CUT2, D))
    shade(im, LOW); d = ImageDraw.Draw(im)
    if t < CUT2:
        f = HX(64); b = wl(f, "The send-off was held on Saturday, 28 November.")
        lines(d, 1235 - len(b) * 76, b, f, [INK] * len(b), t, start=.15, lh=76)
    else:
        f = TX(52, "Bold"); s_ = "Chief guest: Defence Minister *Khawaja Asif.* Saudi Ambassador *Dr Rajeh Tami Albugamy* attended."
        n = len(wrap_rich(f, s_, W - 2 * M)); rich(d, 1235 - n * 66, s_, f, t, CUT2 + .1, 66)
    top(im); credit(im)

# Scene 3: map
LON0, LAT1, KX = 33.0, 39.5, 20.4
def proj(lon, lat): return (M + (lon - LON0) * KX, 250 + (LAT1 - lat) * KX / .906)
_map = {}
def basemap():
    if "b" in _map: return _map["b"]
    d0 = json.load(open("/home/claude/tpd_video/geo/world50.json")); names = {g["properties"].get("name") for g in d0["objects"]["countries"]["geometries"]}
    cs = topo_countries(names); im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    hl = {"Pakistan": (0, 150, 90), "Saudi Arabia": (190, 150, 60)}
    for nm, polys in cs.items():
        for p in polys:
            xy = [proj(x, y) for x, y in p]
            if max(x for x, _ in xy) < -50 or min(x for x, _ in xy) > W + 50: continue
            if max(y for _, y in xy) < 0 or min(y for _, y in xy) > H: continue
            d.polygon(xy, fill=hl.get(nm, (30, 38, 54)), outline=(255, 235, 170) if nm == "Saudi Arabia" else (120, 255, 190) if nm == "Pakistan" else (62, 74, 96))
    _map["b"] = im; return im
import json
PK, SA = (69.5, 30.0), (44.8, 23.8)
def bez(p0, p1, c, u): return tuple((1 - u) ** 2 * p0[i] + 2 * (1 - u) * u * c[i] + u * u * p1[i] for i in range(2))
def s3(im, t, D):
    z = 1.0 + .07 * t / D; cx, cy = W / 2, 560
    bm = basemap(); w_, h_ = W / z, H / z
    im.paste(bm.transform((W, H), Image.EXTENT, (cx - w_ / 2, cy - h_ / 2, cx + w_ / 2, cy + h_ / 2), Image.BICUBIC), (0, 0))
    T = lambda p: ((p[0] - cx) * z + cx, (p[1] - cy) * z + cy)
    d = ImageDraw.Draw(im)
    p0, p1 = proj(*PK), proj(*SA); c = ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - 210)
    u = ease(seg(t, .6, 3.0))
    if u > 0:
        pts = [T(bez(p0, p1, c, u * k / 60)) for k in range(61)]
        d.line(pts, fill=GOLD, width=7, joint="curve")
        hx, hy = pts[-1]; r = 13 + 5 * math.sin(t * 9)
        d.ellipse([hx - r - 8, hy - r - 8, hx + r + 8, hy + r + 8], fill=(90, 70, 30)); d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=INK)
        if u >= 1:  # after landing, a dot keeps travelling the route
            v = ((t - 3.0) / 1.6) % 1; q = T(bez(p0, p1, c, ease(v))); d.ellipse([q[0] - 10, q[1] - 10, q[0] + 10, q[1] + 10], fill=GOLD)
    sx, sy = T(p0); d.ellipse([sx - 11, sy - 11, sx + 11, sy + 11], fill=INK)
    for (lon, lat), s_, col, t0 in [((63.2, 22.3), "PAKISTAN", (70, 230, 150), .3), ((39.0, 19.8), "SAUDI ARABIA", GOLD, .5)]:
        a = ease(seg(t, t0, t0 + .4))
        if a > 0:
            x, y = T(proj(lon, lat)); f = AN(50); w2 = tw(f, s_)
            d.rounded_rectangle([x - 16, y - 8 + int(20 * (1 - a)), x + w2 + 16, y + 66 + int(20 * (1 - a))], radius=8, fill=mix(a, (0, 0, 0)))
            d.text((x, y - 2 + int(20 * (1 - a))), s_, font=f, fill=mix(a, col, (0, 0, 0)))
    # label + text
    a = ease(seg(t, 0, .3)); f = AN(54); s_ = "ISPR SAYS"; d.rounded_rectangle([M, 150, M + tw(f, s_) + 36, 226], radius=8, fill=mix(a, RED))
    d.text((M + 18, 150 + int(10 * (1 - a))), s_, font=f, fill=mix(a, INK, RED))
    d.rectangle([0, 915, W, H], fill=BG)
    f = TX(48, "Bold"); y = 945
    y = rich(d, y, "The troops will serve *“within Saudi territory”*", f, t, .9, 60) + 14
    rich(d, y, "to strengthen the Kingdom’s defences amid *“emerging security concerns”.*", f, t, 3.2, 60)
    top(im)

# Scene 4: ph3. Shot A wide pan over the seated rows; shot B tight on the front-row officers.
CUT4 = 3.0
NOT = ["How many troops are going", "Where in Saudi Arabia they will be based", "How long they will stay"]
def s4(im, t, D):
    if t < CUT4: kb(im, 3, (380, 426, 681), (720, 426, 640), seg(t, 0, CUT4))
    else: kb(im, 3, (860, 540, 480), (1000, 520, 430), seg(t, CUT4, D))
    shade(im, MID); d = ImageDraw.Draw(im)
    y = lines(d, 690, ["WHAT ISPR DID NOT SAY"], AN(100), [GOLD], t, start=.1, lh=140)
    f = TX(50, "Bold")
    for i, s_ in enumerate(NOT):
        t0 = 1.0 + i * 1.15; a = ease(seg(t, t0, t0 + .4)); ls = wl(f, s_, W - 2 * M - 60)
        if a > 0:
            dx = int(60 * (1 - a)); d.rectangle([M + dx, y + 10, M + dx + 12, y + 10 + len(ls) * 62 - 16], fill=mix(a, RED, (12, 14, 20)))
            for j, ln in enumerate(ls): d.text((M + 40 + dx, y + j * 62), ln, font=f, fill=mix(a, INK, (12, 14, 20)))
        y += len(ls) * 62 + 30
    top(im); credit(im)

# Scene 5: timeline over unrecognisably blurred ph4
TL = [("SEP 2025", "Pakistan and Saudi Arabia sign a Strategic Mutual Defence Agreement."),
      ("AUG 2026", "Pakistan, Saudi Arabia and Turkiye sign the Makkah defence pact: an attack on one is an attack on all."),
      ("27 NOV", "The three allies meet in Islamabad and condemn Houthi attacks on Saudi Arabia."),
      ("28 NOV", "The troops are given their send-off.")]
TLT = [.7, 2.6, 4.9, 7.1]
def blurbg():
    if "bl" not in _map:
        s = Image.open(FT + "ph4.jpg").convert("RGB").resize((40, 22), Image.BILINEAR).resize((1300, 1620), Image.BICUBIC).filter(ImageFilter.GaussianBlur(60))
        _map["bl"] = s
    return _map["bl"]
def s5(im, t, D):
    b = blurbg(); k = t / D; ox, oy = int(40 + 140 * k), int(60 + 120 * k)
    im.paste(b.crop((ox, oy, ox + W, oy + H)), (0, 0)); im.paste(BGI, (0, 0), Image.new("L", (W, H), 175)); d = ImageDraw.Draw(im)
    lines(d, 165, ["HOW WE GOT HERE"], AN(96), [GOLD], t, start=.05, lh=130)
    f2 = TX(42, "Bold"); y = 340
    hs = [len(wl(f2, s_, W - 2 * M - 70)) * 52 + 92 for _, s_ in TL]
    u = ease(seg(t, .5, 7.6)); d.line([(M + 12, y + 16), (M + 12, y + 16 + int((sum(hs) - 60) * u))], fill=GOLD, width=4)
    for (dt, s_), hh, s0 in zip(TL, hs, TLT):
        a = ease(seg(t, s0, s0 + .45)); dx = int(50 * (1 - a))
        if a > 0:
            d.ellipse([M, y + 4, M + 24, y + 28], fill=mix(a, GOLD)); d.text((M + 50 + dx, y - 12), dt, font=AN(50), fill=mix(a, GOLD))
            for j, ln in enumerate(wl(f2, s_, W - 2 * M - 70)): d.text((M + 50 + dx, y + 58 + j * 52), ln, font=f2, fill=mix(a, INK))
        y += hh
    top(im)

# Scene 6: ph4 sharp. Shot A tilts/pushes from the flags down to the troops; shot B tight on the seated front row.
CUT6 = 3.2
def s6(im, t, D):
    if t < CUT6: kb(im, 4, (600, 300, 480), (630, 420, 410), seg(t, 0, CUT6))
    else: kb(im, 4, (620, 470, 400), (650, 470, 345), seg(t, CUT6, D))
    shade(im, LOW6); d = ImageDraw.Draw(im)
    fq = TX(46, "Bold"); q = "ISPR: Pakistan stands by the Kingdom’s *“sovereignty and territorial integrity”.*"
    nq = len(wrap_rich(fq, q, W - 2 * M)); fb = AN(104); qq = wl(fb, "WHAT DO YOU MAKE OF THE DEPLOYMENT?")
    y = 1225 - 60 - 24 - len(qq) * 116 - 30 - nq * 58
    y = rich(d, y, q, fq, t, .2, 58) + 30
    for i, ln in enumerate(qq):
        kk = back(seg(t, CUT6 + .1 + i * .14, CUT6 + .7 + i * .14)); a = ease(seg(t, CUT6 + .1 + i * .14, CUT6 + .5 + i * .14))
        if a > 0: d.text((M, y + i * 116 + int(30 * (1 - kk))), ln, font=fb, fill=mix(a, GOLD, (12, 14, 20)))
    y += len(qq) * 116 + 24
    lines(d, y, ["Tell us in the comments."], TX(44, "Bold"), [INK], t, start=CUT6 + 1.0)
    top(im); credit(im)
def s7(im, t, D):
    d = ImageDraw.Draw(im); c = ease(seg(t, .15, .7)); sc = 1 + .04 * t / D; L = int(210 * sc); lg = LOGO_IM.resize((L, L), Image.LANCZOS); y = 470 + int(30 * (1 - c))
    im.paste(fadeimg(lg, c), ((W - L) // 2, y), fadeimg(lg, c)); f = HX(62); s_ = "thepakistandaily.com"
    d.text(((W - tw(f, s_)) // 2, y + L + 50), s_, font=f, fill=mix(ease(seg(t, .4, 1.0)), INK))
    d.rectangle([(W - int(300 * ease(seg(t, .6, 1.4)))) // 2, y + L + 150, (W + int(300 * ease(seg(t, .6, 1.4)))) // 2, y + L + 156], fill=GOLD)
SCENES = [("open", 6.0, s1), ("stage", 7.0, s2), ("map", 8.0, s3), ("unsaid", 7.0, s4), ("timeline", 10.0, s5), ("flags", 7.0, s6), ("end", 4.6, s7)]
SH = Show(SCENES)

def cover(path):
    im = Image.new("RGB", (W, H), BG); kb(im, 2, (690, 502, 560), (690, 502, 560), 0)
    g = Image.fromarray(np.clip(np.clip((np.linspace(0, 1, H) - .55) / .25, 0, 1) * 235, 0, 255).astype(np.uint8)[:, None].repeat(W, 1), "L"); im.paste(BGI, (0, 0), g)
    im.paste(BLACK, (0, 0), _topmask); d = ImageDraw.Draw(im)
    im.paste(LOGO_IM.resize((64, 64), Image.LANCZOS), (M, 44)); d.text((M + 80, 56), "THE PAKISTAN DAILY", font=HX(34), fill=INK)
    sz = next(z for z in range(124, 60, -2) if tw(AN(z), "PAKISTAN SENDS TROOPS") <= W - 2 * M); f = AN(sz); lh = int(sz * 1.1)
    a = wl(f, "PAKISTAN SENDS TROOPS"); b = wl(f, "TO SAUDI ARABIA."); y = H - 110 - (len(a) + len(b)) * lh
    for ln in a: d.text((M, y), ln, font=f, fill=INK); y += lh
    for ln in b: d.text((M, y), ln, font=f, fill=GOLD); y += lh
    fc = TX(24); c = "Photo: ISPR"; d.text((W - M - tw(fc, c), H - 56), c, font=fc, fill=SOFT)
    im.save(path)
def story(cov, path):
    SW, SHh = 1080, 1920; im = Image.new("RGB", (SW, SHh), BG); c = Image.open(cov).convert("RGB")
    bgc = c.resize((SW, int(SW * 1.25))).filter(ImageFilter.GaussianBlur(40)); im.paste(bgc, (0, (SHh - bgc.height) // 2)); im.paste(Image.new("RGB", (SW, SHh), BG), (0, 0), Image.new("L", (SW, SHh), 190))
    cw = int(SW * .75); ch = int(cw * 1.25); c = c.resize((cw, ch), Image.LANCZOS); x, y = (SW - cw) // 2, 300
    d = ImageDraw.Draw(im); d.rectangle([x - 4, y - 4, x + cw + 3, y + ch + 3], fill=GOLD); im.paste(c, (x, y))
    f = HX(48); s_ = "NEW VIDEO · thepakistandaily"; d.text(((SW - tw(f, s_)) // 2, y + ch + 60), s_, font=f, fill=INK)
    im.save(path)

def render(out, cover_png):
    os.makedirs(SCR, exist_ok=True); parts = [os.path.join(SCR, f"p{i}.mp4") for i in range(len(SCENES))]
    import multiprocessing as mp
    with mp.Pool(7) as pool: pool.starmap(SH._scene, list(enumerate(parts)))
    cp = os.path.join(SCR, "cover.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", cover_png, "-t", "0.6", "-vf", f"scale={W}:{H},fps={FPS}"] + ENC + [cp], check=True)
    lst = os.path.join(SCR, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts + [cp]))
    silent = os.path.join(SCR, "silent.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent], check=True)
    DUR = SH.DUR + .6
    fc = f"[1:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,aresample=44100,volume=0.70,afade=t=out:st={DUR - 1.2:.2f}:d=1.2,alimiter=limit=0.89[a]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", MUSIC, "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS),
                    "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", f"{DUR}", "-movflags", "+faststart", out], check=True)
    print("starts", {n: round(SH.start(n), 2) for n, _, _ in SCENES}, "DUR", round(DUR, 2), "cover still from ms", int(round(SH.DUR * 1000)))

if __name__ == "__main__":
    if sys.argv[1] == "stills": SH.stills(SCR, list(map(float, sys.argv[2:]))); sys.exit()
    if sys.argv[1] == "cover": cover(sys.argv[2]); sys.exit()
    if sys.argv[1] == "story": story(sys.argv[2], sys.argv[3]); sys.exit()
    render(sys.argv[1], sys.argv[2])
