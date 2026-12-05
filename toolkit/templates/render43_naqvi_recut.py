"""TPD 5 Dec (2nd cut): Naqvi-led recut of the Quetta presser with Bugti on the Reko Diq attack. No voiceover: Bugti sound bites with English
subtitles + graphics, 4:5, music bed. Single source: APP social video (app_bugti.mp4). Only the clean inset is used:
inset interior is x 46-1030, y 66-~708 with a white fade from y~560; every crop stays inside x 80-1000, y 90-540.
usage: python3 render42_quetta.py stills t1 t2 ... | cover out.png | story cover.png out.png | render out.mp4 cover.png"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/home/claude/tpd_video"); sys.path.insert(0, "/home/claude/tpd_video/geo")
from tpdkit import *
from tpdkit import _topmask
SCR = "/tmp/claude-0/-home-claude-tpd-media/3d6ed7ed-63f5-5a89-b6d8-38f327dc4e48/scratchpad/v43"
A = "/home/claude/ev/app_bugti.mp4"   # APP X 2129221766803337677
N = "/home/claude/ev/app_naqvi.mp4"   # APP X 2129223237397807407
MUSIC = "/home/claude/tpd_video/audio/DarkTimes.mp3"
FONTS = "/home/claude/tpd_video/fonts/"
_fe = {}
def AN(s):
    if s not in _fe: _fe[s] = ImageFont.truetype(FONTS + "Anton-Regular.ttf", s)
    return _fe[s]
M = 70; TB = (12, 14, 20)
KICK = "REKO DIQ ATTACK"
CR = "Video: APP"
# source timings (s) from faster-whisper word timestamps
S1A, S1B = float(os.environ.get("S1A", "32.76")), None
S7SPLIT = float(os.environ.get("S7SPLIT", "59.22"))
_s = {}
def src(key):
    if key not in _s:
        _s[key] = {"wide": lambda: Src(A, crop="920:450:80:90", ph=528, sharpen=True),
                   "wide2": lambda: Src(A, crop="840:420:110:110", ph=540, sharpen=True),
                   "bugti": lambda: Src(A, crop="470:331:80:200", ph=760, sharpen=True),
                   "naqvi": lambda: Src(A, crop="470:331:530:200", ph=760, sharpen=True),
                   "bugti2": lambda: Src(A, crop="427:300:80:230", ph=760, sharpen=True),
                   "n_naqvi": lambda: Src(N, crop="470:331:530:200", ph=760, sharpen=True),
                   "n_naqvi2": lambda: Src(N, crop="427:300:573:230", ph=760, sharpen=True),
                   "n_wide": lambda: Src(N, crop="920:450:80:90", ph=528, sharpen=True),
                   "n_wide2": lambda: Src(N, crop="840:420:110:110", ph=540, sharpen=True),
                   "n_close": lambda: Src(N, crop="380:268:590:215", ph=760, sharpen=True),
                   "n_mid": lambda: Src(N, crop="640:420:360:120", ph=640, sharpen=True)}[key]()
    return _s[key]
_bl = {}
def blurbg(im, a=.84):
    if "b" not in _bl:
        p = os.path.join(SCR, "bg.png")
        if not os.path.exists(p): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "20", "-i", A, "-frames:v", "1", "-vf", "crop=920:450:80:90,scale=135:169,gblur=sigma=3,scale=1080:1350", p], check=True)
        _bl["b"] = Image.open(p).convert("RGB")
    im.paste(_bl["b"], (0, 0)); im.paste(BGI, (0, 0), Image.new("L", (W, H), int(255 * a)))
def credit(im, s=CR):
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
def who(d, y, t, s, col=GOLD):
    a = ease(seg(t, .1, .5)); f = TX(30, "Bold"); w_ = tw(f, s)
    if a > 0: d.rounded_rectangle([M, y, M + w_ + 32, y + 52], radius=8, fill=mix(a, col, TB)); d.text((M + 16, y + 9), s, font=f, fill=BG)
def bite(im, t, y, items, name=None, size=56):
    d = ImageDraw.Draw(im)
    if name: who(d, y, t, name); y += 78
    for a0, a1, s in items:
        if a0 <= t < a1:
            f = HX(size); k = ease(seg(t, a0, a0 + .22))
            for i, ln in enumerate(wrap_rich(f, s, W - 2 * M)): draw_rich(d, M, y + i * int(size * 1.17) + int(14 * (1 - k)), ln, f, INK, GOLD, k, TB)

# ---------- scenes ----------
NQ = "Mohsin Naqvi, Interior Minister"
def opener(im, y, t):
    d = ImageDraw.Draw(im); a = ease(seg(t + .5, 0, .35)); f = AN(64); s_ = "REKO DIQ ATTACK"; w_ = tw(f, s_)
    d.rectangle([0, y + 26, int((M + w_ + 30) * a), y + 116], fill=RED)
    if a > .6: d.text((M, y + 28), s_, font=f, fill=INK)
S1A0, S1A1, S1B1 = 61.2, 66.2, 71.0
def s1a(im, t, D):
    y = stage(im, src("n_naqvi"), S1A0 + t); top(im); opener(im, y, t)
    bite(im, t + .6, y + 140, [(0, 64.4 - S1A0 + .6, "But right now we have only one priority:"), (64.4 - S1A0 + .6, D + 1, "the security and safety of the hostages")], NQ)
    credit(im)
def s1b(im, t, D):
    y = stage(im, src("n_wide"), S1A1 + t, zoom=1 + .10 * t / D); top(im)
    bite(im, t, y + 40, [(0, D, "and bringing the operation to a good end.")], NQ); credit(im)
def counter(d, x, y, n, t, start, font, col=GOLD):
    k = ease(seg(t, start, start + 1.4)); v = int(round(n * k))
    if k > 0: d.text((x, y), f"{v:,}", font=font, fill=mix(min(1, k * 3), col, TB))
def s2(im, t, D):
    blurbg(im); d = ImageDraw.Draw(im); f = TX(42, "Bold"); F = AN(190)
    counter(d, M, 140, 4, t, .2, F); bar(d, M, 380, t, .5, w=200, h=8)
    rl(d, 404, ["militants killed so far, Naqvi says"], f, t, .6)
    counter(d, M, 500, 950, t, 1.8, F); bar(d, M, 740, t, 2.1, w=200, h=8)
    rl(d, 764, ["people brought to safety, Naqvi says"], f, t, 2.2)
    k = ease(seg(t, 3.6, 4.2))
    if k > 0: d.text((M - int(60 * (1 - k)), 860), "TWO DOZEN", font=F, fill=mix(min(1, k * 2), RED, TB))
    bar(d, M, 1100, t, 3.9, w=200, h=8, col=RED)
    rl(d, 1124, ["still held, Bugti says, some of them", "foreign nationals"], f, t, 4.0, lh=50)
    top(im); credit(im)
S3A, S3B = 36.0, 43.0
def s3(im, t, D):
    y = stage(im, src("n_naqvi2"), S3A + t); top(im)
    bite(im, t, y + 24, [(0, 41.4 - S3A, "We are in constant contact with the countries whose nationals are among the hostages,"), (41.4 - S3A, D, "and we keep updating them.")], NQ, size=52)
    credit(im)
S4A, S4B = 17.0, 23.6
def s4(im, t, D):
    y = stage(im, src("n_wide2"), S4A + t, zoom=1.12 - .12 * t / D); top(im)
    bite(im, t, y + 40, [(0, 20.3 - S4A, "As [the chief minister] said himself, incidents do happen,"), (20.3 - S4A, D, "but nations always give them a befitting response.")], NQ, size=54)
    credit(im)
S5A = 32.76; D5 = 7.5; T5B = 6.0
def s5(im, t, D):
    y = stage(im, src("bugti2"), S5A + t); top(im)
    bite(im, t, y + 24, [(0, T5B, "They have nothing to do with the Baloch."), (T5B, D + 1, "They are only terrorists.")], "Sarfraz Bugti, Chief Minister of Balochistan")
    credit(im)
# map
from mapdata import provinces, topo_countries
MW, MH, MS = 1080, 760, 3          # map viewport, supersample
LON0, LON1, LATC = 59.0, 79.0, 30.2
SITE = (62.07, 29.10); QUETTA = (66.95, 30.18)
_map = {}
def merc(la): return math.degrees(math.log(math.tan(math.pi / 4 + math.radians(la) / 2)))
def basemap():
    if "m" in _map: return _map["m"]
    LAND = (30, 38, 52); PK = (44, 56, 76); BAL = (20, 96, 70); EDGE = (90, 104, 128)
    Wb, Hb = MW * MS, MH * MS; k = Wb / (LON1 - LON0)
    pr = lambda lo, la: ((lo - LON0) * k, Hb / 2 - (merc(la) - merc(LATC)) * k)
    im = Image.new("RGB", (Wb, Hb), (10, 14, 22)); d = ImageDraw.Draw(im)
    P = provinces(); C = topo_countries({"Pakistan", "Afghanistan", "Iran", "India", "Turkmenistan", "Oman", "Uzbekistan", "Tajikistan", "China"})
    bal = [n for n in P if n.lower().startswith("bal")][0]
    for n, polys in C.items():
        for poly in polys: d.polygon([pr(*p) for p in poly], fill=PK if n == "Pakistan" else LAND, outline=EDGE)
    for n, polys in P.items():
        for poly in polys:
            pts = [pr(*p) for p in poly]
            if n == bal: d.polygon(pts, fill=BAL)
            d.line(pts + [pts[0]], fill=EDGE, width=2 * MS)
    for txt, lo, la, sz, col in (("IRAN", 60.6, 32.6, 30, SOFT), ("AFGHANISTAN", 65.6, 34.2, 30, SOFT), ("PAKISTAN", 72.4, 31.0, 36, INK), ("BALOCHISTAN", 65.4, 27.4, 28, (190, 235, 215)), ("INDIA", 76.8, 27.4, 30, SOFT)):
        d.text(pr(lo, la), txt, font=TX(sz * MS, "Bold"), fill=col, anchor="mm")
    _map["m"] = (im, pr); return _map["m"]
def mapview(t):
    im, pr = basemap(); Wb, Hb = im.size
    e = ease(seg(t, .6, 3.2)); z = 1 + 1.2 * e                      # zoom factor
    fx, fy = pr(64.5, 29.4); cx = Wb / 2 + (fx - Wb / 2) * e; cy = Hb / 2 + (fy - Hb / 2) * e
    cw, ch = Wb / z, Hb / z; box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
    v = im.resize((MW, MH), Image.BILINEAR, box=box)
    to = lambda p: ((pr(*p)[0] - box[0]) / cw * MW, (pr(*p)[1] - box[1]) / ch * MH)
    return v, to
def s6(im, t, D):
    blurbg(im, .95); v, to = mapview(t); Y0 = 140; im.paste(v, (0, Y0))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    x, y = to(SITE); y += Y0
    a = ease(seg(t, 2.6, 3.1))
    if a > 0:
        for ph in (0, .5):
            p = ((t * .9 + ph) % 1.0); r = 14 + 60 * p; od.ellipse([x - r, y - r, x + r, y + r], outline=RED + (int(220 * (1 - p) * a),), width=5)
    im.paste(ov, (0, 0), ov); d = ImageDraw.Draw(im)
    if a > 0:
        r = 13 * back(seg(t, 2.6, 3.0)); d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=INK, width=3)
        d.text((x + 34 - int(30 * (1 - a)), y - 70), "REKO DIQ", font=HK(46), fill=mix(a, INK)); d.text((x + 36 - int(30 * (1 - a)), y - 18), "Chagai district", font=TX(28), fill=mix(a, GOLD))
    d.rectangle([0, Y0 + MH, W, Y0 + MH + 3], fill=(0, 0, 0))
    # ownership bar
    yb = Y0 + MH + 40; f = TX(34, "Bold"); f2 = TX(28, "SemiBold")
    rl(d, yb, ["Who owns the Reko Diq project"], TX(40, "Bold"), t, .4)
    parts = [(.50, GOLD, "Barrick Mining", "50%"), (.25, (60, 150, 230), "Pakistani state firms", "25%"), (.25, (20, 150, 100), "Balochistan govt", "25%")]
    x0 = M; BW = W - 2 * M; yy = yb + 70
    for i, (fr, col, lab, pc) in enumerate(parts):
        k = ease(seg(t, 1.0 + i * .5, 1.6 + i * .5)); w_ = int(BW * fr)
        if k > 0:
            d.rectangle([x0, yy, x0 + int((w_ - 6) * k), yy + 70], fill=col)
            d.text((x0 + 16, yy + 12), pc, font=AN(44), fill=mix(k, BG))
            ly = yy + 92 + i * 44; d.rectangle([M, ly + 8, M + 22, ly + 30], fill=mix(k, col, TB)); d.text((M + 36, ly), f"{lab}  {pc}", font=f2, fill=mix(k, INK))
        x0 += w_
    rl(d, yy + 236, ["Production has not started yet."], TX(36, "SemiBold"), t, 3.4, col=SOFT)
    top(im)
S7A, S7S, S7E = 47.6, 53.0, 60.9
def s7a(im, t, D):
    y = stage(im, src("n_mid"), S7A + t, zoom=1 + .1 * t / D); top(im)
    bite(im, t, y + 30, [(0, 2.6, "*Four terrorists* have been killed so far."), (2.6, D, "God willing,")], NQ)
    credit(im)
def s7b(im, t, D):
    y = stage(im, src("n_close"), S7S + t, zoom=1.08 - .08 * t / D); top(im)
    bite(im, t, y + 30, [(0, 59.0 - S7S, "we will very soon brief the whole nation"), (59.0 - S7S, D, "with all the details.")], NQ)
    credit(im)
def s10(im, t, D):
    d = ImageDraw.Draw(im); c = ease(seg(t, .2, .8)); lg = LOGO_IM.resize((190, 190), Image.LANCZOS); y = 480 + int(30 * (1 - c))
    im.paste(fadeimg(lg, c), ((W - 190) // 2, y), fadeimg(lg, c)); f = HX(62); s_ = "thepakistandaily.com"
    d.text(((W - tw(f, s_)) // 2, y + 240), s_, font=f, fill=mix(ease(seg(t, .5, 1.1)), INK))
SCENES = [("s1a", S1A1 - S1A0, s1a), ("s1b", S1B1 - S1A1, s1b), ("s2", 7.5, s2), ("s3", S3B - S3A, s3), ("s4", S4B - S4A, s4),
          ("s5", D5, s5), ("s6", 7.0, s6), ("s7a", S7S - S7A, s7a), ("s7b", S7E - S7S, s7b), ("end", 2.5, s10)]
SH = Show(SCENES)
BITES = [(N, S1A0, S1B1, 0.0), (N, S3A, S3B, SH.start("s3")), (N, S4A, S4B, SH.start("s4")), (A, S5A, S5A + D5 - .02, SH.start("s5")),
         (N, S7A, S7E, SH.start("s7a"))]
AMB = []

def cover(path):
    im = Image.new("RGB", (W, H), BG)
    fr = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", "62", "-i", N, "-frames:v", "1", "-vf", "crop=810:450:135:90,scale=1080:600:flags=lanczos,unsharp=5:5:0.6", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    im.paste(Image.frombytes("RGB", (1080, 600), fr), (0, 130)); d = ImageDraw.Draw(im); d.rectangle([0, 730, W, 733], fill=(0, 0, 0))
    im.paste(BLACK, (0, 0), _topmask); d = ImageDraw.Draw(im)
    im.paste(LOGO_IM.resize((64, 64), Image.LANCZOS), (M, 40)); d.text((M + 80, 52), "THE PAKISTAN DAILY", font=HX(34), fill=INK)
    f = AN(90); y = 758
    for ln in ["NAQVI ON REKO DIQ:", "HOSTAGES' SAFETY", "*COMES FIRST*"]: draw_rich(d, M, y, ln, f, INK, GOLD); y += 104
    d.rectangle([M, y + 22, M + 10, y + 62], fill=GOLD); d.text((M + 28, y + 16), "4 militants killed, about 950 rescued", font=TX(40, "Bold"), fill=INK)
    d.text((M, H - 64), "Video: APP", font=TX(24), fill=SOFT)
    im.save(path)
def story(cov, path):
    # layout as clip.py story(): blurred dark bg, card at 75% width, centred, thin black frame
    cover = Image.open(cov).convert("RGB")
    st = cover.resize((1080, 1350)).resize((108, 192)).filter(ImageFilter.GaussianBlur(6)).resize((1080, 1920))
    st = Image.blend(st, Image.new("RGB", (1080, 1920), BG), .62)
    cw = 810; ch = int(cw * H / W); card = cover.resize((cw, ch), Image.LANCZOS)
    ImageDraw.Draw(st).rectangle([135 - 3, (1920 - ch) // 2 - 3, 135 + cw + 2, (1920 - ch) // 2 + ch + 2], fill=(0, 0, 0))
    st.paste(card, (135, (1920 - ch) // 2)); st.save(path)

def render(out, cover_png):
    import multiprocessing as mp
    parts = [os.path.join(SCR, f"p{i}.mp4") for i in range(len(SCENES))]
    with mp.Pool(4) as pool: pool.starmap(SH._scene, list(enumerate(parts)))
    cp = os.path.join(SCR, "cover.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", cover_png, "-t", "0.6", "-vf", f"scale={W}:{H},fps={FPS}"] + ENC + [cp], check=True)
    lst = os.path.join(SCR, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts + [cp]))
    silent = os.path.join(SCR, "silent.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent], check=True)
    DUR = SH.DUR + .6; allb = BITES + AMB; ins = ["-i", silent, "-i", MUSIC]
    for p_, *_ in allb: ins += ["-i", p_]
    duck = "+".join(f"between(t,{a:.2f},{a + (b1 - b0):.2f})" for _, b0, b1, a in BITES)
    fc = [f"[1:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,volume='if({duck},0.10,0.42)':eval=frame,afade=t=out:st={DUR - 2.0}:d=2.0[m]"]
    for i, (p_, b0, b1, a) in enumerate(allb):
        vol = 1.3 if i < len(BITES) else 0.32
        fc.append(f"[{2 + i}:a]atrim={b0}:{b1},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,dynaudnorm,volume={vol},afade=t=in:d=0.05,afade=t=out:st={b1 - b0 - .2:.2f}:d=0.2,adelay={int(a * 1000)}:all=1[b{i}]")
    fc.append("[m]" + "".join(f"[b{i}]" for i in range(len(allb))) + f"amix=inputs={len(allb) + 1}:duration=first:normalize=0,atrim=0:{DUR},loudnorm=I=-15:TP=-1.5,aresample=44100:first_pts=0[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", f"{DUR}", "-movflags", "+faststart", out], check=True)
    print("done", round(DUR, 2), "thumbnailOffset_ms", int((SH.DUR + .3) * 1000))
    for n, _, _ in SCENES: print(n, round(SH.start(n), 2))

if __name__ == "__main__":
    os.makedirs(SCR, exist_ok=True)
    if sys.argv[1] == "stills": SH.stills(SCR, list(map(float, sys.argv[2:]))); sys.exit()
    if sys.argv[1] == "cover": cover(sys.argv[2]); sys.exit()
    if sys.argv[1] == "story": story(sys.argv[2], sys.argv[3]); sys.exit()
    render(sys.argv[2], sys.argv[3])
