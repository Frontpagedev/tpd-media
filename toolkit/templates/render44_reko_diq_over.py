"""TPD 5 Dec night: government statement, Reko Diq operation over, 8 hostages killed. Graphics-led; one APP bite. Was: recut of the Quetta presser with Bugti on the Reko Diq attack. No voiceover: Bugti sound bites with English
subtitles + graphics, 4:5, music bed. Single source: APP social video (app_bugti.mp4). Only the clean inset is used:
inset interior is x 46-1030, y 66-~708 with a white fade from y~560; every crop stays inside x 80-1000, y 90-540.
usage: python3 render42_quetta.py stills t1 t2 ... | cover out.png | story cover.png out.png | render out.mp4 cover.png"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/home/claude/tpd_video"); sys.path.insert(0, "/home/claude/tpd_video/geo")
from tpdkit import *
from tpdkit import _topmask
SCR = "/tmp/claude-0/-home-claude-tpd-media/3d6ed7ed-63f5-5a89-b6d8-38f327dc4e48/scratchpad/v44"
A = "/home/claude/ev/app_bugti.mp4"   # APP X 2129221766803337677
N = "/home/claude/ev/app_naqvi.mp4"   # APP X 2129223237397807407
MUSIC = "/home/claude/tpd_video/audio/DarkTimes.mp3"
FONTS = "/home/claude/tpd_video/fonts/"
_fe = {}
def AN(s):
    if s not in _fe: _fe[s] = ImageFont.truetype(FONTS + "Anton-Regular.ttf", s)
    return _fe[s]
M = 70; TB = (12, 14, 20)
KICK = "REKO DIQ: OPERATION OVER"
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
# ---------- scenes ----------

NQ = "Mohsin Naqvi, Interior Minister"
def opener(im, y, t):
    d = ImageDraw.Draw(im); a = ease(seg(t + .5, 0, .35)); f = AN(64); s_ = "REKO DIQ ATTACK"; w_ = tw(f, s_)
    d.rectangle([0, y + 26, int((M + w_ + 30) * a), y + 116], fill=RED)
    if a > .6: d.text((M, y + 28), s_, font=f, fill=INK)
def counter(d, x, y, n, t, start, font, col=GOLD):
    k = ease(seg(t, start, start + 1.4)); v = int(round(n * k))
    if k > 0: d.text((x, y), f"{v:,}", font=font, fill=mix(min(1, k * 3), col, TB))
GS = "Source: Government of Pakistan statement"
def s1(im, t, D):
    blurbg(im, .93); d = ImageDraw.Draw(im)
    a = ease(seg(t, 0, .35)); f = AN(60); s_ = "OPERATION OVER"; w_ = tw(f, s_)
    d.rectangle([0, 190, int((M + w_ + 30) * a), 280], fill=RED)
    if a > .6: d.text((M, 194), s_, font=f, fill=INK)
    k = ease(seg(t, .4, 1.6)); v = int(round(8 * k)); F = AN(330)
    if k > 0: d.text((M - 6, 300), f"{v}", font=F, fill=mix(min(1, k * 3), RED, TB))
    rl(d, 700, ["HOSTAGES KILLED"], AN(120), t, .9, slide=90)
    f2 = HX(56); y = rl(d, 875, wl(f2, "*3 foreign employees* and *5 Pakistanis*, the government says."), f2, t, 1.8, lh=68)
    rl(d, y + 40, wl(TX(36, "SemiBold"), "Attackers killed them after making propaganda videos, the statement says."), TX(36, "SemiBold"), t, 3.0, lh=46, col=SOFT)
    top(im); credit(im, GS)
def s2(im, t, D):
    blurbg(im); d = ImageDraw.Draw(im); f = TX(42, "Bold"); F = AN(190)
    k = ease(seg(t, .2, 1.6)); v = int(round(1000 * k))
    if k > 0: d.text((M, 140), f"{v:,}+", font=F, fill=mix(min(1, k * 3), GOLD, TB))
    bar(d, M, 380, t, .5, w=200, h=8); rl(d, 404, ["employees evacuated, with no casualties", "in the rescue, the government says"], f, t, .6, lh=50)
    counter(d, M, 540, 7, t, 2.0, F); bar(d, M, 780, t, 2.3, w=200, h=8)
    rl(d, 804, ["attackers killed: all of them, it says"], f, t, 2.4)
    counter(d, M, 890, 1, t, 3.6, F, col=RED); bar(d, M, 1130, t, 3.9, w=200, h=8, col=RED)
    rl(d, 1154, ["soldier killed in the first firefight"], f, t, 4.0)
    top(im); credit(im, GS)
def s3(im, t, D):
    blurbg(im, .95); v, to = mapview(t); Y0 = 140; im.paste(v, (0, Y0))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    x, y = to(SITE); y += Y0; a = ease(seg(t, 2.6, 3.1))
    if a > 0:
        for ph in (0, .5):
            p = ((t * .9 + ph) % 1.0); r = 14 + 60 * p; od.ellipse([x - r, y - r, x + r, y + r], outline=RED + (int(220 * (1 - p) * a),), width=5)
    im.paste(ov, (0, 0), ov); d = ImageDraw.Draw(im)
    if a > 0:
        r = 13 * back(seg(t, 2.6, 3.0)); d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=INK, width=3)
        d.text((x + 34 - int(30 * (1 - a)), y - 70), "REKO DIQ", font=HK(46), fill=mix(a, INK)); d.text((x + 36 - int(30 * (1 - a)), y - 18), "Chagai district", font=TX(28), fill=mix(a, GOLD))
    d.rectangle([0, Y0 + MH, W, Y0 + MH + 3], fill=(0, 0, 0))
    f = TX(44, "Bold"); yy = rl(d, Y0 + MH + 40, wl(f, "Militants tried to enter the camp on the night of 4-5 December and took local and foreign workers hostage."), f, t, .4, lh=56) + 20
    rl(d, yy, wl(TX(36, "SemiBold"), "The army's Special Service Group (SSG) led the rescue, the government says."), TX(36, "SemiBold"), t, 3.4, lh=46, col=SOFT)
    top(im)
S4A, S4B = 61.2, 68.6
def s4(im, t, D):
    y = stage(im, src("n_wide2"), S4A + t, zoom=1 + .1 * t / D); top(im); d = ImageDraw.Draw(im)
    f = TX(28, "Bold"); s_ = "EARLIER ON SATURDAY, IN QUETTA"; w_ = tw(f, s_); a = ease(seg(t, .1, .5))
    if a > 0: d.rounded_rectangle([M, y + 22, M + w_ + 28, y + 66], radius=8, fill=mix(a, (40, 46, 60), TB)); d.text((M + 14, y + 29), s_, font=f, fill=mix(a, INK, TB))
    bite(im, t, y + 92, [(0, 3.2, "At this time our priority is only one:"), (3.2, D, "the security and safety of the hostages.")], NQ)
    credit(im)
def s5(im, t, D):
    blurbg(im); d = ImageDraw.Draw(im); y = 230
    items = ["The government blames what it calls the *Indian-sponsored Fitna-ul-Hindustan*.",
             "It says everyone who planned, supported or carried out the attack will be pursued."]
    for i, s_ in enumerate(items):
        st = .3 + i * 2.0; f = HX(58); a = ease(seg(t, st, st + .5))
        if a > 0: d.rectangle([M, y + 8, M + 10, y + 8 + int(60 * a)], fill=GOLD)
        y = rl(d, y, wl(f, s_, W - 2 * M - 40), f, t, st, lh=70, slide=120, x=M + 40) + 80
    top(im); credit(im, GS)
def s6(im, t, D):
    blurbg(im); d = ImageDraw.Draw(im)
    rl(d, 220, ["NOT YET KNOWN"], AN(110), t, .2)
    bar(d, M, 360, t, .5, w=200, h=8, col=RED); y = 410
    for i, s_ in enumerate(["The names and nationalities of the foreign employees killed.", "Whether the 8 include the 4 civilians reported killed earlier on Saturday."]):
        st = .9 + i * 1.6; f = HX(54); a = ease(seg(t, st, st + .5))
        if a > 0: d.rectangle([M, y + 8, M + 10, y + 8 + int(56 * a)], fill=GOLD)
        y = rl(d, y, wl(f, s_, W - 2 * M - 40), f, t, st, lh=66, slide=120, x=M + 40) + 70
    top(im)
def s10(im, t, D):
    d = ImageDraw.Draw(im); c = ease(seg(t, .2, .8)); lg = LOGO_IM.resize((190, 190), Image.LANCZOS); y = 480 + int(30 * (1 - c))
    im.paste(fadeimg(lg, c), ((W - 190) // 2, y), fadeimg(lg, c)); f = HX(62); s_ = "thepakistandaily.com"
    d.text(((W - tw(f, s_)) // 2, y + 240), s_, font=f, fill=mix(ease(seg(t, .5, 1.1)), INK))
SCENES = [("s1", 7.5, s1), ("s2", 7.5, s2), ("s3", 7.5, s3), ("s4", S4B - S4A, s4), ("s5", 7.0, s5), ("s6", 7.5, s6), ("end", 2.5, s10)]
SH = Show(SCENES)
BITES = [(N, S4A, S4B, SH.start("s4"))]
AMB = []

def cover(path):
    im = Image.new("RGB", (W, H), BG); blurbg(im, .9); d = ImageDraw.Draw(im)
    im.paste(BLACK, (0, 0), _topmask); d = ImageDraw.Draw(im)
    im.paste(LOGO_IM.resize((64, 64), Image.LANCZOS), (M, 40)); d.text((M + 80, 52), "THE PAKISTAN DAILY", font=HX(34), fill=INK)
    d.rectangle([0, 200, M + tw(AN(60), "REKO DIQ: OPERATION OVER") + 30, 290], fill=RED); d.text((M, 204), "REKO DIQ: OPERATION OVER", font=AN(60), fill=INK)
    d.text((M - 6, 320), "8", font=AN(330), fill=RED)
    d.text((M, 720), "HOSTAGES KILLED", font=AN(120), fill=INK)
    y = 880
    for ln in wl(HX(60), "*3 foreign employees* and *5 Pakistanis*, the government says"): draw_rich(d, M, y, ln, HX(60), INK, GOLD); y += 72
    d.rectangle([M, y + 30, M + 10, y + 70], fill=GOLD); d.text((M + 28, y + 26), "7 attackers killed, 1,000+ evacuated", font=TX(40, "Bold"), fill=INK)
    d.text((M, H - 64), GS, font=TX(24), fill=SOFT)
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
    fc = [f"[1:a]atrim=3.6:{DUR + 3.6},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,volume='if({duck},0.10,0.42)':eval=frame,afade=t=out:st={DUR - 2.0}:d=2.0[m]"]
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
