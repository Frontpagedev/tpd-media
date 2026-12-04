"""TPD 4 Dec: Bilawal Bhutto-Zardari at the Maryam Bashir Dawood Children's Hospital opening, Karachi. PPP Media Cell's own
podium video: three sound bites (ppp_talk2) + two graphics over silent picture (ppp_hospital), 4:5, music bed.
Every crop stays above the coloured mic flags (source y >= ~650). Built from render40.
usage: python3 render41_bilawal.py stills t1 t2 ... | cover out.png | story cover.png out.png | render out.mp4 cover.png"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/home/claude/tpd_video")
from tpdkit import *
from tpdkit import _topmask
SCR = "/tmp/claude-0/-home-claude/9c3cf0ff-7888-5597-9575-217c08522fc4/scratchpad/v41"
FT = "/home/claude/footage/bilawal/"
T, HH = FT + "ppp_talk2.mp4", FT + "ppp_hospital.mp4"
MUSIC = "/home/claude/tpd_video/audio/Undaunted.mp3"
FONTS = "/home/claude/tpd_video/fonts/"
_fe = {}
def AN(s):
    if s not in _fe: _fe[s] = ImageFont.truetype(FONTS + "Anton-Regular.ttf", s)
    return _fe[s]
M = 70; TB = (12, 14, 20)
KICK = "KARACHI · 4 DEC"
WHO = "BILAWAL BHUTTO-ZARDARI · PPP CHAIRMAN"
CRED = "Video: PPP Media Cell on X"
SC = ",scale=1080:1350:flags=lanczos"
# full-frame 4:5 crops for the silent graphics picture (bottom edge above the mic flags)
VF = {"h1": (HH, "crop=440:550:700:20" + SC), "h2": (HH, "crop=456:570:735:10" + SC)}
_c = {}
def clip(key):
    if key not in _c: _c[key] = Clip(VF[key][0], VF[key][1], W, H)
    return _c[key]
LOW = vgrad(H, .0, .9, 2.0)
def foot(im, key, st, shade=LOW):
    im.paste(clip(key).frame(st), (0, 0)); im.paste(BGI, (0, 0), shade)
# panel framings from T: crop w:h:x:y (y+h <= 610 everywhere, the flags start at ~650)
PAN = {"a1": ("1040:500:420:100"), "a2": ("720:450:470:120"), "a3": ("900:600:600:10"),
       "b1": ("1120:610:330:0"), "b2": ("700:440:430:130"),
       "c1": ("1040:610:320:0"), "c2": ("760:475:440:110"), "c3a": ("900:580:640:30"), "c3b": ("1000:560:330:50")}
_s = {}
def pan(key):
    if key not in _s:
        w, h = map(int, PAN[key].split(":")[:2]); _s[key] = Src(T, crop=PAN[key], ph=int(round(W * h / w / 2)) * 2)
    return _s[key]
def panel2(im, src, st, z0=1.0, z1=1.06, dx=0, k=0.0, y=PY):
    """panel with slow push-in (z0->z1) and horizontal drift dx px over k in 0..1"""
    fr = src.panel.frame(st); z = z0 + (z1 - z0) * k
    zw, zh = int(W * z), int(src.ph * z); fr = fr.resize((zw, zh), Image.BILINEAR)
    ox = (zw - W) // 2 + int(dx * (k - .5)); ox = max(0, min(zw - W, ox))
    fr = fr.crop((ox, (zh - src.ph) // 2, ox + W, (zh - src.ph) // 2 + src.ph))
    im.paste(fr, (0, y)); d = ImageDraw.Draw(im)
    d.rectangle([0, y - 4, W, y - 1], fill=(0, 0, 0)); d.rectangle([0, y + src.ph, W, y + src.ph + 3], fill=(0, 0, 0))
    return y + src.ph
def shot(im, key, st, k, z0=1.0, z1=1.06, dx=0):
    src = pan(key); backdrop(im, src, st); return panel2(im, src, st, z0, z1, dx, k)
_bl = {}
def blurbg(im, a=.82):
    if "b" not in _bl:
        p = os.path.join(SCR, "bg.png")
        if not os.path.exists(p): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "40", "-i", T, "-frames:v", "1", "-vf", "crop=480:600:600:0,scale=135:169,gblur=sigma=3,scale=1080:1350", p], check=True)
        _bl["b"] = Image.open(p).convert("RGB")
    im.paste(_bl["b"], (0, 0)); im.paste(BGI, (0, 0), Image.new("L", (W, H), int(255 * a)))
def credit(im, s):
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
def who(d, y, t, s):
    a = ease(seg(t, .1, .5)); f = TX(30, "Bold"); w_ = tw(f, s)
    if a > 0: d.rounded_rectangle([M, y, M + w_ + 32, y + 52], radius=8, fill=mix(a, GOLD, TB)); d.text((M + 16, y + 9), s, font=f, fill=BG)
def bite(im, t, y, items, name):
    d = ImageDraw.Draw(im); who(d, y, t, name)
    for a0, a1, s in items:
        if a0 <= t < a1:
            f = HX(58); k = ease(seg(t, a0, a0 + .22))
            for i, ln in enumerate(wrap_rich(f, s, W - 2 * M)): draw_rich(d, M, y + 78 + i * 68 + int(14 * (1 - k)), ln, f, INK, GOLD, k, TB)

# ---- source cut points in T (refined to pauses with silencedetect -30 dB / 10 ms energy) ----
A0, A1, A2, A3 = 36.75, 43.40, 50.45, 56.10
B0, B1, B2 = 59.62, 66.35, 74.10          # no silence at 59.6 (continuous speech 57.85-60.80): cut on the energy dip
C0, C1, C2, C3, C4, CE = 6.75, 13.45, 19.95, 24.00, 28.55, 29.00   # audio ends 28.55 (pause 28.38-28.57); picture holds to 29.0
HEAD1 = "*BILAWAL:* “POLITICIANS ARE MADE TO FIGHT AMONG THEMSELVES”"
def sA1(im, t, D):
    y = shot(im, "a1", A0 + t, t / D, 1.0, 1.05); top(im); d = ImageDraw.Draw(im)
    a = 1 - ease(seg(t, 5.5, 6.0)); f = AN(74)
    if a > 0:
        for i, ln in enumerate(wl(f, HEAD1)): draw_rich(d, M - int(60 * (1 - a)), y + 26 + i * 84, ln, f, INK, GOLD, a, TB)
    bite(im, t + 1, y + 290, [(0, 99, "The history of this country has been such")], WHO)   # +1 s: tag in on frame 0
    credit(im, CRED)
def sA2(im, t, D):
    y = shot(im, "a2", A1 + t, t / D, 1.02, 1.08, dx=40); top(im)
    bite(im, t + 1, y + 50, [(0, 99, "that for ten years, politicians are made to fight among themselves,")], WHO); credit(im, CRED)
def sA3(im, t, D):
    y = shot(im, "a3", A2 + t, t / D, 1.0, 1.05, dx=-50); top(im)
    bite(im, t + 1, y + 50, [(0, 99, "and after ten years the whole system is dismantled and a new system is brought in.")], WHO); credit(im, CRED)
def sB1(im, t, D):
    y = shot(im, "b1", B0 + t, t / D, 1.0, 1.06); top(im)
    bite(im, t + 1, y + 50, [(0, 99, "But this has now become a tradition,")], WHO); credit(im, CRED)
def sB2(im, t, D):
    y = shot(im, "b2", B1 + t, t / D, 1.03, 1.09, dx=40); top(im)
    bite(im, t + 1, y + 50, [(0, 99, "and somewhere, we will have to break this tradition.")], WHO); credit(im, CRED)
def gfx(im, t, D, key, st, lab, text):
    z = 1.0 + .06 * t / D; fr = clip(key).frame(st); zw, zh = int(W * z), int(H * z)
    fr = fr.resize((zw, zh), Image.BILINEAR).crop(((zw - W) // 2, (zh - H) // 2, (zw - W) // 2 + W, (zh - H) // 2 + H))
    im.paste(fr, (0, 0)); im.paste(BGI, (0, 0), vgrad(H, .62, .93, 1.0)); d = ImageDraw.Draw(im)
    y = label(d, 330, lab, GOLD, t); bar(d, M, y - 6, t, .2, w=200, h=8)
    f = TX(60, "Bold"); rl(d, y + 40, wl(f, text), f, t, .5, step=.32, dur=.5, lh=78)
    top(im); credit(im, CRED)
def sG1(im, t, D): gfx(im, t, D, "h1", 58.0 + t, "WHERE HE SAID IT", "Bilawal was opening the *Maryam Bashir Dawood Children's Hospital* in Karachi on Friday, alongside Sindh Chief Minister *Murad Ali Shah* and Mayor *Murtaza Wahab*.")
def sG2(im, t, D): gfx(im, t, D, "h2", 300.0 + t, "HIS TEST FOR POLITICS", "Parties should compete on *public service*, he said, not on how many opposition members a government can *arrest*.")
def kar(d, y, t):
    a = ease(seg(t, .1, .4)) * (1 - ease(seg(t, 2.7, 3.0)))
    if a > 0: f = TX(25, "Bold"); d.rectangle([M, y + 4, M + 6, y + 30], fill=mix(a, GOLD, TB)); d.text((M + 20, y), "ON KARACHI", font=f, fill=mix(a, GOLD, TB))
def sC1(im, t, D):
    y = shot(im, "c1", C0 + t, t / D, 1.0, 1.05); top(im); kar(ImageDraw.Draw(im), y + 26, t)
    bite(im, t, y + 80, [(.05, 99, "What were the conditions in Karachi, because of which I had to live abroad?")], WHO); credit(im, CRED)
def sC2(im, t, D):
    y = shot(im, "c2", C1 + t, t / D, 1.02, 1.08, dx=-40); top(im)
    bite(im, t + 1, y + 50, [(0, 99, "At no cost will I allow anyone")], WHO); credit(im, CRED)
def sC3a(im, t, D):
    y = shot(im, "c3a", C2 + t, t / D, 1.0, 1.05, dx=50); top(im)
    bite(im, t + 1, y + 50, [(0, 99, "to take my city back there.")], WHO); credit(im, CRED)
def sC3b(im, t, D):
    y = shot(im, "c3b", C3 + t, t / D, 1.0, 1.06); top(im)
    bite(im, t + 1, y + 50, [(0, 3.85, "to take my city back there."), (3.85, 99, "We cannot afford it.")], WHO); credit(im, CRED)
def s10(im, t, D):
    d = ImageDraw.Draw(im); c = ease(seg(t, .2, .8)); lg = LOGO_IM.resize((190, 190), Image.LANCZOS); y = 480 + int(30 * (1 - c))
    im.paste(fadeimg(lg, c), ((W - 190) // 2, y), fadeimg(lg, c)); f = HX(62); s_ = "thepakistandaily.com"
    d.text(((W - tw(f, s_)) // 2, y + 240), s_, font=f, fill=mix(ease(seg(t, .5, 1.1)), INK))
SCENES = [("a1", A1 - A0, sA1), ("a2", A2 - A1, sA2), ("a3", A3 - A2, sA3), ("b1", B1 - B0, sB1), ("b2", B2 - B1, sB2),
          ("g1", 7.0, sG1), ("g2", 7.5, sG2), ("c1", C1 - C0, sC1), ("c2", C2 - C1, sC2), ("c3a", C3 - C2, sC3a), ("c3b", CE - C3, sC3b), ("end", 3.0, s10)]
SCENES = [(n, round(D * FPS) / FPS, f) for n, D, f in SCENES]   # whole frames so the audio offsets match the picture
SH = Show(SCENES)
BITES = [(T, A0, A3, 0.0), (T, B0, B2, SH.start("b1")), (T, C0, C4, SH.start("c1"))]
AMB = []
MSTART = 0.0
DUCK, OPEN = 0.075, 0.30   # music gain under bites / under graphics + end card (set by measurement, see render())

HEADC = ["*BILAWAL:* “POLITICIANS", "ARE MADE TO FIGHT", "AMONG THEMSELVES”"]
def cover(path):
    im = Image.new("RGB", (W, H), BG)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "23.0", "-i", T, "-frames:v", "1", "-vf", "crop=864:610:440:0,scale=1080:762:flags=lanczos", os.path.join(SCR, "cov_src.png")], check=True)
    ph = Image.open(os.path.join(SCR, "cov_src.png")).convert("RGB"); im.paste(ph, (0, 0))
    im.paste(BGI, (0, 0), vgrad(H, .0, 1.0, 2.2).point(lambda v: 0 if v < 0 else v))
    m = Image.new("L", (W, H), 0); m.paste(Image.fromarray((np.clip((np.linspace(0, 1, 260)) ** 1.2, 0, 1) * 255).astype(np.uint8)[:, None].repeat(W, 1), "L"), (0, 762 - 260)); m.paste(255, (0, 762, W, H))
    im.paste(BGI, (0, 0), m)
    im.paste(BLACK, (0, 0), _topmask); d = ImageDraw.Draw(im)
    im.paste(LOGO_IM.resize((64, 64), Image.LANCZOS), (M, 44)); d.text((M + 80, 56), "THE PAKISTAN DAILY", font=HX(34), fill=INK)
    f2 = TX(22, "Bold"); kw = tw(f2, KICK) + 30; d.rounded_rectangle([W - M - kw, 52, W - M, 96], radius=9, fill=GOLD); d.text((W - M - kw + 15, 61), KICK, font=f2, fill=BG)
    sz = 112
    while max(tw(AN(sz), ln.replace("*", "")) for ln in HEADC) > W - 2 * M: sz -= 2
    f = AN(sz); lh = int(sz * 1.09); y = H - 120 - 70 - len(HEADC) * lh
    for ln in HEADC: draw_rich(d, M, y, ln, f, INK, GOLD); y += lh
    sub = "PPP chairman says the tradition must be broken"; fs = 40
    while tw(TX(fs, "Bold"), sub) > W - 2 * M - 28: fs -= 1
    d.rectangle([M, y + 18, M + 10, y + 56], fill=GOLD); d.text((M + 28, y + 12), sub, font=TX(fs, "Bold"), fill=INK)
    d.text((M, H - 62), CRED, font=TX(24), fill=SOFT)
    im.save(path)
def story(cov, path):
    SW, SHh = 1080, 1920; im = Image.new("RGB", (SW, SHh), BG); c = Image.open(cov).convert("RGB")
    bgc = c.resize((SW, int(SW * 1.25))).filter(ImageFilter.GaussianBlur(40)); im.paste(bgc, (0, (SHh - bgc.height) // 2)); im.paste(Image.new("RGB", (SW, SHh), BG), (0, 0), Image.new("L", (SW, SHh), 190))
    cw = int(SW * .75); ch = int(cw * 1.25); c = c.resize((cw, ch), Image.LANCZOS); x, y = (SW - cw) // 2, 300
    d = ImageDraw.Draw(im); d.rectangle([x - 4, y - 4, x + cw + 3, y + ch + 3], fill=GOLD); im.paste(c, (x, y))
    f = HX(48); s_ = "NEW VIDEO · thepakistandaily"; d.text(((SW - tw(f, s_)) // 2, y + ch + 60), s_, font=f, fill=INK)
    im.save(path)

def render(out, cover_png, video=True):
    """Audio mixed with ffmpeg from t=0 (render39/40 approach), not Show.render (which dropped audio before the first bite)."""
    import multiprocessing as mp
    parts = [os.path.join(SCR, f"p{i}.mp4") for i in range(len(SCENES))]
    silent = os.path.join(SCR, "silent.mp4")
    if video:
        with mp.Pool(4) as pool: pool.starmap(SH._scene, list(enumerate(parts)))
        cp = os.path.join(SCR, "cover.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", cover_png, "-t", "0.6", "-vf", f"scale={W}:{H},fps={FPS}"] + ENC + [cp], check=True)
        lst = os.path.join(SCR, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts + [cp]))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent], check=True)
    DUR = SH.DUR + .6; allb = BITES + AMB; ins = ["-i", silent, "-i", MUSIC]
    for p_, *_ in allb: ins += ["-i", p_]
    duck = "+".join(f"between(t,{a:.2f},{a + (b1 - b0):.2f})" for _, b0, b1, a in BITES)
    fc = [f"[1:a]atrim={MSTART}:{MSTART + DUR},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,volume='if({duck},{DUCK},{OPEN})':eval=frame,afade=t=out:st={DUR - 2.5}:d=2.5[m]"]
    for i, (p_, b0, b1, a) in enumerate(allb):
        fi = 0.03 if a == 0 or abs(b0 - 59.62) < .01 else 0.08
        fc.append(f"[{2 + i}:a]atrim={b0}:{b1},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,dynaudnorm,volume=1.3,afade=t=in:d={fi},afade=t=out:st={b1 - b0 - .15:.2f}:d=0.15,adelay={int(a * 1000)}:all=1[b{i}]")
    fc.append("[m]" + "".join(f"[b{i}]" for i in range(len(allb))) + f"amix=inputs={len(allb) + 1}:duration=first:normalize=0,atrim=0:{DUR},loudnorm=I=-15:TP=-1.5,aresample=44100:first_pts=0[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", f"{DUR}", "-movflags", "+faststart", out], check=True)
    print("done", round(DUR, 2), "thumbnailOffset_ms", int((SH.DUR + .3) * 1000))

if __name__ == "__main__":
    os.makedirs(SCR, exist_ok=True)
    if sys.argv[1] == "stills": SH.stills(SCR, list(map(float, sys.argv[2:]))); sys.exit()
    if sys.argv[1] == "cover": cover(sys.argv[2]); sys.exit()
    if sys.argv[1] == "story": story(sys.argv[2], sys.argv[3]); sys.exit()
    if sys.argv[1] == "audio": render(sys.argv[2], sys.argv[3], video=False); sys.exit()
    render(sys.argv[2], sys.argv[3])
