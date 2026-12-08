"""TPD 8 Dec: Imran Khan's sisters turned away at Adiala again (weekly Tuesday family meeting). PTI's own videos (@PTIofficial),
4:5, music bed from frame 0, Noreen Niazi bites with English subtitles. Built from render41 (bites + graphics) with render39/41 audio mix.
3.mp4 carries PTI's burned-in Urdu subtitle bar at source y >= ~366: every crop of 3.mp4 stays above y = 350.
1.mp4 has no audio track: scenes on 1.mp4 carry music only. 5.mp4 was not supplied: scene 4 runs over a different segment of 1.mp4.
usage: python3 imran-sisters-build.py stills t1 t2 ... | cover out.png | story cover.png out.png | render out.mp4 cover.png"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/home/claude/tpd_video")
from tpdkit import *
from tpdkit import _topmask
SCR = "/tmp/claude-0/-home-claude/9199e265-f25f-5bd1-b6de-a98b72e9791c/scratchpad/v45"
FT = "/home/claude/tpd_video/ft/imran_sisters/"
V1, V3, V4, V7, V8 = (FT + f"{n}.mp4" for n in (1, 3, 4, 7, 8))
MUSIC = "/home/claude/tpd_video/audio/Undaunted.mp3"   # no leading silence
FONTS = "/home/claude/tpd_video/fonts/"
_fe = {}
def AN(s):
    if s not in _fe: _fe[s] = ImageFont.truetype(FONTS + "Anton-Regular.ttf", s)
    return _fe[s]
M = 70; TB = (12, 14, 20)
KICK = "TUESDAY, 8 DEC"
NOREEN = "NOREEN NIAZI · IMRAN KHAN'S SISTER"
CRED = "Video: PTI (@PTIofficial) on X"
_s = {}
def pan(key):
    """panel framings: (file, crop w:h:x:y). Source is 832x464."""
    P = {"c1": (V1, "720:464:56:0"), "w4": (V4, "760:464:36:0"),
         "n3a": (V3, "640:350:190:0"), "n3b": (V3, "500:300:260:20"), "n3c": (V3, "580:340:220:0"),
         "n8a": (V8, "700:464:132:0"), "n8b": (V8, "600:390:230:0"),
         "p7": (V7, "720:464:56:0"), "c1b": (V1, "720:464:56:0"), "g1": (V1, "720:464:56:0")}
    if key not in _s:
        f, cr = P[key]; w, h = map(int, cr.split(":")[:2]); _s[key] = Src(f, crop=cr, ph=int(round(W * h / w / 2)) * 2)
    return _s[key]
def panel2(im, src, st, z0=1.0, z1=1.06, dx=0, k=0.0, y=PY):
    fr = src.panel.frame(st); z = z0 + (z1 - z0) * k
    zw, zh = int(W * z), int(src.ph * z); fr = fr.resize((zw, zh), Image.BILINEAR)
    ox = (zw - W) // 2 + int(dx * (k - .5)); ox = max(0, min(zw - W, ox))
    fr = fr.crop((ox, (zh - src.ph) // 2, ox + W, (zh - src.ph) // 2 + src.ph))
    im.paste(fr, (0, y)); d = ImageDraw.Draw(im)
    d.rectangle([0, y - 4, W, y - 1], fill=(0, 0, 0)); d.rectangle([0, y + src.ph, W, y + src.ph + 3], fill=(0, 0, 0))
    return y + src.ph
def shot(im, key, st, k, z0=1.0, z1=1.06, dx=0):
    src = pan(key); backdrop(im, src, st); return panel2(im, src, st, z0, z1, dx, k)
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
def who(d, y, t, s):
    a = ease(seg(t, .1, .5)); f = TX(30, "Bold"); w_ = tw(f, s)
    if a > 0: d.rounded_rectangle([M, y, M + w_ + 32, y + 52], radius=8, fill=mix(a, GOLD, TB)); d.text((M + 16, y + 9), s, font=f, fill=BG)
def bite(im, t, y, items, name):
    d = ImageDraw.Draw(im); who(d, y, t, name)
    for a0, a1, s in items:
        if a0 <= t < a1:
            f = HX(56); k = ease(seg(t, a0, a0 + .22))
            for i, ln in enumerate(wrap_rich(f, s, W - 2 * M)): draw_rich(d, M, y + 78 + i * 66 + int(14 * (1 - k)), ln, f, INK, GOLD, k, TB)

# ---- source cut points (faster-whisper medium word timings) ----
S1 = 1.0                      # 1.mp4 crowd round the car (no audio track)
S2 = 0.5                      # 4.mp4 sisters waiting
N3A, N3B, N3E = 13.90, 17.85, 22.85   # 3.mp4 "they never tell us there won't be a meeting ... we find out"
N5A, N5AE = 27.95, 29.80      # 8.mp4 "about six months"
N5B, N5BE = 33.18, 37.58      # 8.mp4 "gave it in writing ..."
N6, N6E = 37.38, 43.98        # 3.mp4 "courts helpless, which court ..."
S4 = 18.0                     # 1.mp4 women in the crowd (graphic background, blurred)
S7 = 60.0                     # 7.mp4 press talk
S7B = 34.0                    # 1.mp4 sisters walking out

HEAD1 = ["IMRAN KHAN'S SISTERS", "TURNED AWAY AT", "ADIALA *AGAIN*"]
def s1(im, t, D):
    y = shot(im, "c1", S1 + t, t / D, 1.0, 1.07, dx=50); top(im); d = ImageDraw.Draw(im)
    rl(d, y + 30, HEAD1, AN(96), t, -.45, step=.07, dur=.5, lh=104)
    credit(im)
def s2(im, t, D):
    y = shot(im, "w4", S2 + t, t / D, 1.02, 1.09, dx=-40); top(im); d = ImageDraw.Draw(im)
    f = TX(54, "Bold"); yy = rl(d, y + 44, wl(f, "Tuesday is *family meeting day* at Adiala Jail."), f, t, .2, step=.12, lh=68) + 24
    rl(d, yy, wl(f, "Today, *no one was allowed in.*"), f, t, 2.6, step=.12, lh=68)
    credit(im)
SUB3 = [(0.0, 2.95, "“Now they don't tell us that the meeting won't happen."),
        (2.95, 6.85, "We come because they have never said so. They say there will be a meeting."),
        (6.85, 99, "When we get here, we find out it won't happen.”")]
def s3a(im, t, D):
    y = shot(im, "n3a", N3A + t, t / D, 1.0, 1.05, dx=30); top(im)
    bite(im, t + .6, y + 40, [(a + .6, b + .6, s) for a, b, s in SUB3], NOREEN); credit(im)
def s3b(im, t, D):
    y = shot(im, "n3b", N3B + t, t / D, 1.02, 1.08, dx=-30); top(im); o = N3B - N3A
    bite(im, t + 1, y + 40, [(a - o + 1, b - o + 1, s) for a, b, s in SUB3], NOREEN); credit(im)
def s4(im, t, D):
    src = pan("g1"); backdrop(im, src, S4 + t, vgrad(H, .70, .92, 1.0)); d = ImageDraw.Draw(im)
    y = label(d, 300, "LAST MEETING WITH IMRAN KHAN", GOLD, t); bar(d, M, y - 6, t, .2, w=220, h=8)
    k = back(seg(t, .4, 1.0))
    if k > 0:
        f = AN(int(250 * max(k, .02))); d.text((M, y + 30), "6 MONTHS", font=f, fill=GOLD)
    rl(d, y + 340, ["about six months ago"], TX(58, "Bold"), t, 1.1)
    rl(d, y + 440, ["— Noreen Niazi, his sister"], LORA(50), t, 1.8, col=SOFT)
    top(im); credit(im)
def s5a(im, t, D):
    y = shot(im, "n8a", N5A + t, t / D, 1.0, 1.04); top(im)
    bite(im, t + .6, y + 40, [(.6, 99, "“I don't know, it's been about *six months*.”")], NOREEN); credit(im)
def s5b(im, t, D):
    y = shot(im, "n8b", N5B + t, t / D, 1.03, 1.09, dx=40); top(im)
    bite(im, t + 1, y + 40, [(1, 99, "“I don't know. Even though we had given it to them *in writing* that we would say nothing, tell nothing.”")], NOREEN); credit(im)
def s6(im, t, D):
    y = shot(im, "n3c", N6 + t, t / D, 1.0, 1.06, dx=-40); top(im)
    bite(im, t + 1, y + 40, [(1, 2.8, "“The courts, poor things, are helpless themselves."), (2.8, 4.15, "Which court is there?"),
                             (4.15, 99, "You can lament the state Pakistan has reached.”")], NOREEN); credit(im)
def s7(im, t, D):
    y = shot(im, "p7", S7 + t, t / D, 1.0, 1.06, dx=40); top(im); d = ImageDraw.Draw(im)
    f = TX(56, "Bold"); rl(d, y + 44, wl(f, "The scheduled meeting time *ended without permission.*"), f, t, .3, step=.14, lh=70)
    credit(im)
def s7b(im, t, D):
    y = shot(im, "c1b", S7B + t, t / D, 1.02, 1.08, dx=-50); top(im); d = ImageDraw.Draw(im)
    rl(d, y + 40, ["SISTERS LEAVE ADIALA", "*WITHOUT A MEETING*"], AN(84), t, .2, step=.1, lh=94)
    credit(im)
def s10(im, t, D):
    d = ImageDraw.Draw(im); c = ease(seg(t, .2, .8)); lg = LOGO_IM.resize((190, 190), Image.LANCZOS); y = 480 + int(30 * (1 - c))
    im.paste(fadeimg(lg, c), ((W - 190) // 2, y), fadeimg(lg, c)); f = HX(62); s_ = "thepakistandaily.com"
    d.text(((W - tw(f, s_)) // 2, y + 240), s_, font=f, fill=mix(ease(seg(t, .5, 1.1)), INK))
SCENES = [("s1", 7.0, s1), ("s2", 7.0, s2), ("s3a", N3B - N3A, s3a), ("s3b", N3E - N3B, s3b), ("s4", 7.0, s4),
          ("s5a", N5AE - N5A, s5a), ("s5b", N5BE - N5B, s5b), ("s6", N6E - N6, s6), ("s7", 7.0, s7), ("s7b", 4.0, s7b), ("end", 3.6, s10)]
SCENES = [(n, round(D * FPS) / FPS, f) for n, D, f in SCENES]
SH = Show(SCENES)
BITES = [(V3, N3A, N3E, SH.start("s3a")), (V8, N5A, N5AE, SH.start("s5a")), (V8, N5B, N5BE, SH.start("s5b")), (V3, N6, N6E, SH.start("s6"))]
AMB = [(V4, S2, S2 + 7.0, SH.start("s2")), (V7, S7, S7 + 7.0, SH.start("s7"))]
DUCK, OPEN = 0.10, 0.42

HEADC = ["IMRAN KHAN'S SISTERS", "TURNED AWAY AT", "ADIALA *AGAIN*"]
def cover(path):
    im = Image.new("RGB", (W, H), BG)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "28.6", "-i", V8, "-frames:v", "1", "-vf", "crop=600:464:180:0,scale=1080:835:flags=lanczos", os.path.join(SCR, "cov_src.png")], check=True)
    ph = Image.open(os.path.join(SCR, "cov_src.png")).convert("RGB"); im.paste(ph, (0, 0))
    m = Image.new("L", (W, H), 0); m.paste(Image.fromarray((np.linspace(0, 1, 300) ** 1.2 * 255).astype(np.uint8)[:, None].repeat(W, 1), "L"), (0, 835 - 300)); m.paste(255, (0, 835, W, H))
    im.paste(BGI, (0, 0), m); im.paste(BLACK, (0, 0), _topmask); d = ImageDraw.Draw(im)
    im.paste(LOGO_IM.resize((64, 64), Image.LANCZOS), (M, 44)); d.text((M + 80, 56), "THE PAKISTAN DAILY", font=HX(34), fill=INK)
    f2 = TX(22, "Bold"); kw = tw(f2, KICK) + 30; d.rounded_rectangle([W - M - kw, 52, W - M, 96], radius=9, fill=GOLD); d.text((W - M - kw + 15, 61), KICK, font=f2, fill=BG)
    sz = 120
    while max(tw(AN(sz), ln.replace("*", "")) for ln in HEADC) > W - 2 * M: sz -= 2
    f = AN(sz); lh = int(sz * 1.09); y = H - 120 - 70 - len(HEADC) * lh
    for ln in HEADC: draw_rich(d, M, y, ln, f, INK, GOLD); y += lh
    sub = "No family meeting again this Tuesday"; d.rectangle([M, y + 18, M + 10, y + 56], fill=GOLD); d.text((M + 28, y + 12), sub, font=TX(40, "Bold"), fill=INK)
    d.text((M, H - 62), CRED, font=TX(24), fill=SOFT)
    im.save(path)
def story(cov, path):
    from clip import story as cstory
    cstory(Image.open(cov).convert("RGB")).save(path)

def render(out, cover_png, video=True):
    """Audio mixed with ffmpeg from t=0 (render39/41 approach): music bed from frame 0, bites duck it."""
    import multiprocessing as mp
    parts = [os.path.join(SCR, f"p{i}.mp4") for i in range(len(SCENES))]
    silent = os.path.join(SCR, "silent.mp4")
    if video:
        with mp.Pool(2) as pool: pool.starmap(SH._scene, list(enumerate(parts)))
        cp = os.path.join(SCR, "cover.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", cover_png, "-t", "0.6", "-vf", f"scale={W}:{H},fps={FPS}"] + ENC + [cp], check=True)
        lst = os.path.join(SCR, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts + [cp]))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent], check=True)
    DUR = SH.DUR + .6; allb = BITES + AMB; ins = ["-i", silent, "-i", MUSIC]
    for p_, *_ in allb: ins += ["-i", p_]
    duck = "+".join(f"between(t,{a:.2f},{a + (b1 - b0):.2f})" for _, b0, b1, a in BITES)
    fc = [f"[1:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,volume='if({duck},{DUCK},{OPEN})':eval=frame,afade=t=out:st={DUR - 2.5}:d=2.5[m]"]
    for i, (p_, b0, b1, a) in enumerate(allb):
        vol = 1.3 if i < len(BITES) else 0.32
        fc.append(f"[{2 + i}:a]atrim={b0}:{b1},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,dynaudnorm,volume={vol},afade=t=in:d=0.06,afade=t=out:st={b1 - b0 - .15:.2f}:d=0.15,adelay={int(a * 1000)}:all=1[b{i}]")
    fc.append("[m]" + "".join(f"[b{i}]" for i in range(len(allb))) + f"amix=inputs={len(allb) + 1}:duration=first:normalize=0,atrim=0:{DUR},loudnorm=I=-15:TP=-1.5,aresample=44100:first_pts=0[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", f"{DUR}", "-movflags", "+faststart", out], check=True)
    print("done", round(DUR, 2), "thumbnailOffset_ms", int(SH.DUR * 1000))

if __name__ == "__main__":
    os.makedirs(SCR, exist_ok=True)
    if sys.argv[1] == "stills": SH.stills(SCR, list(map(float, sys.argv[2:]))); sys.exit()
    if sys.argv[1] == "cover": cover(sys.argv[2]); sys.exit()
    if sys.argv[1] == "story": story(sys.argv[2], sys.argv[3]); sys.exit()
    if sys.argv[1] == "audio": render(sys.argv[2], sys.argv[3], video=False); sys.exit()
    render(sys.argv[2], sys.argv[3])
