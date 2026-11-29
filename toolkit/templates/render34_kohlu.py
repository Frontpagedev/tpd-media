"""TPD 29 Nov: 11 coal miners killed in Kohlu, Balochistan (adapted from render32; motion graphics only, no footage/photos).
usage: python3 render34_kohlu.py stills t1 t2 ... | cover out.png | story cover.png out.png | render out.mp4 cover.png"""
import os, sys, math, subprocess, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/home/claude/tpd_video")
from tpdkit import *
from tpdkit import _topmask
sys.path.insert(0, "/home/claude/tpd_video/geo")
from mapdata import provinces
SCR = "/tmp/claude-0/-home-claude/8c95626b-b45e-56bb-b215-cdcd39b30889/scratchpad/v34"
FONTS = "/home/claude/tpd_video/fonts/"
MUSIC = "/home/claude/tpd_video/audio/DarkTimes.mp3"; MUSIC_SS = 4.3   # track is silent for its first ~4.1 s
_fe = {}
def AN(s):
    if s not in _fe: _fe[s] = ImageFont.truetype(FONTS + "Anton-Regular.ttf", s)
    return _fe[s]
M = 70  # safe margin
KICK = "BALOCHISTAN · KOHLU"
def credit(im, s="Map: The Pakistan Daily"):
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

# ---------- map (pk-all province outlines; no district shapes available, Kohlu shown as a marker) ----------
from mapdata import topo_countries
KOHLU, QUETTA = (69.25, 29.90), (67.00, 30.18)
CS = .866  # cos(30 deg)
_g = {}
def geo():
    if not _g:
        _g["pk"] = provinces()
        d0 = json.load(open("/home/claude/tpd_video/geo/world50.json")); names = {g["properties"].get("name") for g in d0["objects"]["countries"]["geometries"]}
        cs = topo_countries(names - {"Pakistan"}); keep = []
        for nm, polys in cs.items():
            for p in polys:
                xs = [x for x, _ in p]; ys = [y for _, y in p]
                if max(xs) > 50 and min(xs) < 90 and max(ys) > 15 and min(ys) < 45: keep.append(p)
        _g["nb"] = keep
        b = _g["pk"]["Baluchistan"]; ring = max(b, key=len); L = [0]
        for i in range(1, len(ring)): L.append(L[-1] + math.dist(ring[i - 1], ring[i]))
        _g["bring"], _g["blen"] = ring, L
    return _g
def V(cx, cy, k, oy):
    return lambda lon, lat: (W / 2 + (lon - cx) * k * CS, oy - (lat - cy) * k)
BAL_F, PK_F, NB_F, BAL_O, PK_O = (40, 54, 74), (25, 32, 46), (15, 19, 27), (150, 162, 182), (58, 68, 88)
def drawmap(im, P, draw_on=1.0, bal_fill=1.0):
    G = geo(); d = ImageDraw.Draw(im)
    for p in G["nb"]: d.polygon([P(x, y) for x, y in p], fill=NB_F, outline=(30, 36, 48))
    for nm, polys in G["pk"].items():
        if nm == "Baluchistan": continue
        for p in polys: d.polygon([P(x, y) for x, y in p], fill=PK_F, outline=PK_O)
    for p in G["pk"]["Baluchistan"]: d.polygon([P(x, y) for x, y in p], fill=mix(bal_fill, BAL_F, PK_F))
    ring, L = G["bring"], G["blen"]; n = max(2, int(np.searchsorted(L, L[-1] * clamp(draw_on))))
    if draw_on > 0: d.line([P(x, y) for x, y in ring[:n]], fill=BAL_O, width=3, joint="curve")
    return d
def marker(d, P, t, r0=10, ring=True):
    x, y = P(*KOHLU)
    if ring:
        ph = (t % 1.6) / 1.6; r = r0 + 34 * ph; c = mix(1 - ph, GOLD, BAL_F)
        d.ellipse([x - r, y - r, x + r, y + r], outline=c, width=3)
    d.ellipse([x - r0 - 4, y - r0 - 4, x + r0 + 4, y + r0 + 4], fill=BG); d.ellipse([x - r0, y - r0, x + r0, y + r0], fill=GOLD)
    return x, y
def maplabel(d):
    f = TX(22, "SemiBold"); s_ = "Map: The Pakistan Daily"; d.text((W - M - tw(f, s_), 118), s_, font=f, fill=SOFT)
def tag(d, x, y, s_, f, col, a=1.0):
    w_ = tw(f, s_); d.rounded_rectangle([x - 12, y - 6, x + w_ + 12, y + f.size + 14], radius=7, fill=mix(a * .85, (0, 0, 0), BAL_F)); d.text((x, y), s_, font=f, fill=mix(a, col, (0, 0, 0)))
FADE = Image.fromarray(np.clip(np.clip((np.linspace(0, 1, H) - .62) / .12, 0, 1) * 255, 0, 255).astype(np.uint8)[:, None].repeat(W, 1), "L")
FADE2 = Image.fromarray(np.clip(np.clip((np.linspace(0, 1, H) - .60) / .08, 0, 1) * 255, 0, 255).astype(np.uint8)[:, None].repeat(W, 1), "L")
def headfit(s_, mw=W - 2 * M, hi=130):
    return next(z for z in range(hi, 50, -2) if tw(AN(z), s_.replace("*", "")) <= mw)

# Scene 1: Pakistan, Balochistan highlighted, slow zoom towards Kohlu; headline on frame 0
def s1(im, t, D):
    k = ease(t / D); P = V(69.0 + .2 * k, 30.3 - .35 * k, 58 + 26 * k, 520)
    d = drawmap(im, P); marker(d, P, t)
    im.paste(BGI, (0, 0), FADE); d = ImageDraw.Draw(im)
    f = AN(headfit("11 COAL MINERS KILLED")); y = 905
    y = rich(d, y, "*11* COAL MINERS KILLED", f, t, -1, int(f.size * 1.15)) + 18
    y = rich(d, y, "Kohlu district, Balochistan ·", TX(42, "Bold"), t, -1, 54, col=SOFT)
    rich(d, y, "Sunday, 29 November", TX(42, "Bold"), t, -1, 54, col=SOFT)
    top(im, KICK); maplabel(ImageDraw.Draw(im))
# Scene 2: zoomed map, Kohlu ring draws on and fills softly, pulsing marker, Quetta for reference
def s2(im, t, D):
    k = t / D; P = V(68.25, 29.85, 172 + 16 * k, 500)
    d = drawmap(im, P); x, y = P(*KOHLU); R = 64
    a = ease(seg(t, .4, 1.8))
    if a > 0:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.ellipse([x - R, y - R, x + R, y + R], fill=GOLD + (int(46 * ease(seg(t, 1.2, 2.4))),))
        dl.arc([x - R, y - R, x + R, y + R], -90, -90 + 360 * a, fill=GOLD + (235,), width=4); im.paste(lay, (0, 0), lay); d = ImageDraw.Draw(im)
    marker(d, P, t, r0=9)
    qa = ease(seg(t, .2, .7)); qx, qy = P(*QUETTA); d.ellipse([qx - 9, qy - 9, qx + 9, qy + 9], fill=mix(qa, INK, BAL_F))
    if qa > 0: tag(d, qx - 40, qy + 26, "Quetta", TX(34, "Bold"), INK, qa)
    ka = ease(seg(t, .9, 1.4))
    if ka > 0: tag(d, x + R + 22, y - 30, "KOHLU", AN(48), GOLD, ka)
    im.paste(BGI, (0, 0), FADE2); d = ImageDraw.Draw(im)
    rich(d, 880, "The men worked at the *Chamalang coal mines.* They were travelling to Duki when armed men stopped their two pickup trucks, police say.", TX(46, "Bold"), t, .9, 60)
    top(im, KICK); maplabel(d)
# Scene 3: three-step vertical sequence
STEPS = [("STOPPED", "on the road"), ("TAKEN", "to a nearby mountainous area"), ("SHOT DEAD", "")]
def s3(im, t, D):
    d = ImageDraw.Draw(im); ys = [260, 600, 940]; T0 = [.3, 1.7, 3.1]; nx = M + 22
    u = ease(seg(t, .4, 3.2)); d.line([(nx, ys[0] + 40), (nx, ys[0] + 40 + int((ys[2] - ys[0]) * u))], fill=(70, 80, 100), width=5)
    for (w1, w2), y, s0 in zip(STEPS, ys, T0):
        a = ease(seg(t, s0, s0 + .5)); dy = int(30 * (1 - a))
        if a <= 0: continue
        d.ellipse([nx - 20, y + 20, nx + 20, y + 60], fill=mix(a, GOLD)); d.ellipse([nx - 9, y + 31, nx + 9, y + 49], fill=BG)
        d.text((nx + 60, y - 10 + dy), w1, font=AN(104), fill=mix(a, GOLD if w1 == "SHOT DEAD" else INK))
        if w2:
            for j, ln in enumerate(wl(TX(44, "Bold"), w2, W - M - nx - 60)): d.text((nx + 62, y + 136 + dy + j * 54), ln, font=TX(44, "Bold"), fill=mix(a, SOFT))
    a = ease(seg(t, 4.0, 4.5)); d.rectangle([M, 1150, M + 6, 1190], fill=mix(a, DIM)); d.text((M + 24, 1152), "According to Kohlu police", font=TX(34, "SemiBold"), fill=mix(a, SOFT))
    top(im, KICK)
# Scene 4: big number
def s4(im, t, D):
    d = ImageDraw.Draw(im); a = ease(seg(t, 0, .4))
    d.text((M, 200 + int(20 * (1 - a))), "AT LEAST", font=AN(80), fill=mix(a, SOFT))
    n = int(round(11 * ease(seg(t, .3, 1.6)))); f = AN(420); d.text((M - 10, 250), str(n), font=f, fill=GOLD)
    b = ease(seg(t, 1.4, 1.9)); d.text((M, 760 + int(20 * (1 - b))), "WORKERS KILLED", font=AN(96), fill=mix(b, INK))
    d.rectangle([M, 900, M + int(180 * ease(seg(t, 1.6, 2.4))), 905], fill=GOLD)
    rich(d, 945, "Police say the attackers were unidentified armed men. A search operation is under way and the area has been cordoned off.", TX(44, "Bold"), t, 2.1, 58, col=INK)
    top(im, KICK)
# Scene 5: reactions, two stacked cards sliding in
REACT = [("PM SHEHBAZ SHARIF", "called the killing of innocent workers *“inhumane”* and ordered that those responsible be identified and brought to justice.", .2),
         ("INTERIOR MINISTER MOHSIN NAQVI", "called it an act of *“brutality”.*", 3.2)]
def s5(im, t, D):
    y = 200; fb = TX(44, "Bold")
    for nm, tx, s0 in REACT:
        ls = wrap_rich(fb, tx, W - 2 * M - 80); h = 60 + 70 + len(ls) * 58 + 40
        a = ease(seg(t, s0, s0 + .6)); dx = int(120 * (1 - a))
        if a > 0:
            card(im, (M + dx, y, W - M + dx, y + h), a); d = ImageDraw.Draw(im)
            d.rectangle([M + dx, y + 30, M + dx + 6, y + h - 30], fill=mix(a, GOLD, CARD))
            d.text((M + 40 + dx, y + 40), nm, font=AN(56), fill=mix(a, GOLD, CARD))
            for i, ln in enumerate(ls): draw_rich(d, M + 40 + dx, y + 130 + i * 58, ln, fb, INK, GOLD, a, CARD)
        y += h + 40
    top(im, KICK)
# Scene 6: Balochistan in full, outline draws on, Kohlu marked
def s6(im, t, D):
    k = t / D; P = V(65.6 + .25 * k, 28.5, 100 + 6 * k, 545)
    d = drawmap(im, P, draw_on=ease(seg(t, 0, 2.2)), bal_fill=.35 + .65 * ease(seg(t, .3, 2.0)))
    x, y = marker(d, P, t)
    if t > .6: tag(d, x - 70, y + 34, "KOHLU", AN(44), GOLD, ease(seg(t, .6, 1.1)))
    qx, qy = P(*QUETTA); qa = ease(seg(t, .8, 1.3)); d.ellipse([qx - 8, qy - 8, qx + 8, qy + 8], fill=mix(qa, INK, BAL_F))
    if qa > 0: tag(d, qx - 50, qy + 24, "Quetta", TX(32, "Bold"), INK, qa)
    im.paste(BGI, (0, 0), FADE); d = ImageDraw.Draw(im)
    y = rich(d, 950, "It is the latest attack on labourers in Balochistan.", TX(50, "Bold"), t, .6, 64) + 24
    rich(d, y, "The bodies were being moved to the district hospital in Kohlu.", TX(44, "SemiBold"), t, 2.8, 58, col=SOFT)
    top(im, KICK); maplabel(d)
def s7(im, t, D):
    d = ImageDraw.Draw(im); c = ease(seg(t, .1, .6)); sc = 1 + .04 * t / D; L = int(210 * sc); lg = LOGO_IM.resize((L, L), Image.LANCZOS); y = 470 + int(30 * (1 - c))
    im.paste(fadeimg(lg, c), ((W - L) // 2, y), fadeimg(lg, c)); f = HX(62); s_ = "thepakistandaily.com"
    d.text(((W - tw(f, s_)) // 2, y + L + 50), s_, font=f, fill=mix(ease(seg(t, .3, .9)), INK))
    d.rectangle([(W - int(300 * ease(seg(t, .5, 1.3)))) // 2, y + L + 150, (W + int(300 * ease(seg(t, .5, 1.3)))) // 2, y + L + 156], fill=GOLD)
SCENES = [("open", 5.0, s1), ("zoom", 6.0, s2), ("steps", 6.0, s3), ("count", 6.0, s4), ("react", 7.0, s5), ("bal", 7.0, s6), ("end", 3.2, s7)]
SH = Show(SCENES)

def cover(path):
    im = Image.new("RGB", (W, H), BG); P = V(68.6, 29.6, 96, 470); d = drawmap(im, P); x, y = marker(d, P, 0, r0=12, ring=False)
    d.ellipse([x - 30, y - 30, x + 30, y + 30], outline=GOLD, width=3); tag(d, x + 44, y - 30, "KOHLU", AN(46), GOLD)
    im.paste(BGI, (0, 0), FADE2); im.paste(BLACK, (0, 0), _topmask); d = ImageDraw.Draw(im)
    im.paste(LOGO_IM.resize((64, 64), Image.LANCZOS), (M, 44)); d.text((M + 80, 56), "THE PAKISTAN DAILY", font=HX(34), fill=INK)
    f = AN(headfit("11 COAL MINERS KILLED", hi=124)); lh = int(f.size * 1.12)
    ls = wrap_rich(f, "*11* COAL MINERS KILLED IN BALOCHISTAN", W - 2 * M); fs = TX(42, "Bold"); y = H - 90 - 56 - 20 - len(ls) * lh
    for ln in ls: draw_rich(d, M, y, ln, f, INK, GOLD); y += lh
    d.text((M, y + 20), "Abducted and shot in Kohlu district, police say", font=fs, fill=SOFT)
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
    fc = f"[1:a]atrim={MUSIC_SS}:{MUSIC_SS + DUR},asetpts=PTS-STARTPTS,aresample=44100,volume=0.55,afade=t=out:st={DUR - 1.2:.2f}:d=1.2,alimiter=limit=0.89[a]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", MUSIC, "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS),
                    "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", f"{DUR}", "-movflags", "+faststart", out], check=True)
    print("starts", {n: round(SH.start(n), 2) for n, _, _ in SCENES}, "DUR", round(DUR, 2), "cover still from ms", int(round(SH.DUR * 1000)))

if __name__ == "__main__":
    if sys.argv[1] == "stills": SH.stills(SCR, list(map(float, sys.argv[2:]))); sys.exit()
    if sys.argv[1] == "cover": cover(sys.argv[2]); sys.exit()
    if sys.argv[1] == "story": story(sys.argv[2], sys.argv[3]); sys.exit()
    render(sys.argv[2], sys.argv[3])
