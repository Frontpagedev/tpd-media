"""TPD 2 Dec: Imran Khan / Bushra Bibi GBP190m appeal hearing at the Islamabad High Court. PTI's own media-talk videos
(Salman Safdar, Noreen Niazi bites; Gohar and Khosa as silent picture) + graphics, 4:5, music bed. All crops stay above the
channel mic flags. usage: python3 render40_imran_190m.py stills t1 t2 ... | cover out.png | story cover.png out.png | render out.mp4 cover.png"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/home/claude/tpd_video")
from tpdkit import *
from tpdkit import _topmask
SCR = "/tmp/claude-0/-home-claude/6beb1324-de3d-5537-8cbf-550af4e95fb5/scratchpad/v40"
FT = "/home/claude/footage/ihc/"
S, N, G, K = FT + "2128074121879724536.mp4", FT + "2128071325855957501.mp4", FT + "2128045600818033082.mp4", FT + "2128112115139445103.mp4"
MUSIC = "/home/claude/tpd_video/audio/DarkTimes.mp3"
FONTS = "/home/claude/tpd_video/fonts/"
_fe = {}
def AN(s):
    if s not in _fe: _fe[s] = ImageFont.truetype(FONTS + "Anton-Regular.ttf", s)
    return _fe[s]
M = 70; TB = (12, 14, 20)
KICK = "ISLAMABAD HIGH COURT · 2 DEC"
SC = ",scale=1080:1350:flags=lanczos"
VF = {"s_tight": (S, "crop=316:395:262:0" + SC), "s_late": (S, "crop=300:375:270:10" + SC), "n_tight": (N, "crop=320:400:70:0" + SC)}
_c = {}
def clip(key):
    if key not in _c: _c[key] = Clip(VF[key][0], VF[key][1], W, H)
    return _c[key]
LOW = vgrad(H, .0, .9, 2.0)
def foot(im, key, st, shade=LOW):
    im.paste(clip(key).frame(st), (0, 0)); im.paste(BGI, (0, 0), shade)
_s = {}
def pan(key):
    if key not in _s: _s[key] = {"s": Src(S, crop="832:395:0:0", ph=513), "k": Src(K, crop="832:380:0:0", ph=494), "g": Src(G, crop="832:440:0:0", ph=540)}[key]
    return _s[key]
_bl = {}
def blurbg(im, a=.82):
    if "b" not in _bl:
        p = os.path.join(SCR, "bg.png")
        if not os.path.exists(p): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "60", "-i", S, "-frames:v", "1", "-vf", "crop=316:395:262:0,scale=135:169,gblur=sigma=3,scale=1080:1350", p], check=True)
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


HEAD = ["IMRAN'S *£190M*", "APPEAL: DEFENCE", "SAYS *NO LOSS*"]
LAWYER = "SALMAN SAFDAR, Imran Khan's lawyer"
def s1(im, t, D):
    foot(im, "s_tight", 51.0 + t, vgrad(H, .0, .93, 1.7)); top(im)
    bite(im, t + 1, 900, [(0, 6.0, "“Pakistan did not lose *even one rupee*.”")], LAWYER)  # +1 s: tag and subtitle already in on frame 0
    credit(im, "Video: PTI")
def s2(im, t, D):
    y = stage(im, pan("s"), 56.0 + t, "Video: PTI"); top(im)
    bite(im, t + 1, y + 56, [(0, 6.0, "“Not 14 rupees, *not even 14 paise*.”")], LAWYER)
def s3(im, t, D):
    blurbg(im); d = ImageDraw.Draw(im); top(im)
    who(d, 260, t, LAWYER)
    k = back(seg(t, .1, .7)); fz = AN(int(230 * max(k, .01)))
    if k > 0: d.text((M, 350), "14 YEARS", font=fz, fill=GOLD)
    f = HX(58); kk = ease(seg(t, .3, .55))
    for i, ln in enumerate(wrap_rich(f, "“But a *14-year sentence* was handed down, without bail.”", W - 2 * M)): draw_rich(d, M, 700 + i * 68 + int(14 * (1 - kk)), ln, f, INK, GOLD, kk, TB)
    credit(im, "Video: PTI")
def s4(im, t, D):
    y = stage(im, pan("k"), 120.0 + t, "Video: PTI"); d = ImageDraw.Draw(im)
    y = rl(d, y + 46, ["THE APPEAL"], AN(92), t, .2, col=GOLD) + 26; bar(d, M, y, t, .5, w=200, h=8)
    f = TX(46, "Bold"); rl(d, y + 32, wl(f, "Imran Khan and Bushra Bibi's appeals against their convictions in the *£190 million case* were heard today by Chief Justice *Sarfraz Dogar* and Justice *Muhammad Asif*."), f, t, .8, lh=58)
    top(im)
BUL = ["The money was *“clean”*, not proceeds of crime", "More than *£200 million* is still with the state", "Bushra Bibi's role: *signing the trust deed*"]
def s5(im, t, D):
    blurbg(im); d = ImageDraw.Draw(im)
    y = rl(d, 220, wl(AN(96), "WHAT THE DEFENCE ARGUED"), AN(96), t, .1, col=GOLD, lh=108) + 24; bar(d, M, y, t, .4, w=240, h=8)
    f = TX(50, "Bold"); y += 70
    for i, s in enumerate(BUL):
        s0 = .9 + i * 1.3; k = ease(seg(t, s0, s0 + .4)); ls = wl(f, s, W - 2 * M - 52)
        if k > 0:
            r = int(12 * back(seg(t, s0, s0 + .45))); d.ellipse([M + 12 - r, y + 30 - r, M + 12 + r, y + 30 + r], fill=GOLD)
            for j, ln in enumerate(ls): draw_rich(d, M + 52 + int(50 * (1 - k)), y + j * 62, ln, f, INK, GOLD, k, TB)
        y += len(ls) * 62 + 46
    top(im); credit(im, "Sources: Dawn, 24NewsHD, Daily Qudrat")
def s6(im, t, D):
    foot(im, "n_tight", 18.6 + t, vgrad(H, .0, .93, 1.7)); top(im)
    bite(im, t, 900, [(.1, 2.9, "“We have no hope from *any court*, only from Allah.”"), (2.9, 7.4, "“God willing, Allah alone will *vindicate Imran Khan*.”")], "NOREEN NIAZI, Imran Khan's sister")
    credit(im, "Video: PTI")
def s7(im, t, D):
    y = stage(im, pan("g"), 30.0 + t, "Video: PTI"); d = ImageDraw.Draw(im)
    y = rl(d, y + 46, ["THE CONVICTION"], AN(92), t, .2, col=GOLD) + 26; bar(d, M, y, t, .5, w=200, h=8)
    f = TX(44, "Bold"); rl(d, y + 32, wl(f, "An accountability court convicted them in *January 2025*: *14 years* for Imran Khan, *7 years* for Bushra Bibi. *NAB*, which prosecuted, says the deal cost the state."), f, t, .8, lh=56)
    top(im)
def s8(im, t, D):
    foot(im, "s_late", 144.0 + t, vgrad(H, .0, .93, 1.7)); top(im)
    bite(im, t, 900, [(.1, 5.4, "“Live streaming of the Al-Qadir Trust case is *very necessary*, very important.”")], "SALMAN SAFDAR")
    credit(im, "Video: PTI")
def s9(im, t, D):
    blurbg(im); d = ImageDraw.Draw(im)
    rl(d, 300, ["WHAT NEXT"], AN(110), t, .1, col=GOLD); bar(d, M, 450, t, .4, w=220, h=8)
    f = TX(54, "Bold"); y = rl(d, 500, wl(f, "The hearing was adjourned until *next week*."), f, t, .6, lh=70) + 40
    rl(d, y, wl(f, "Safdar says he will ask again for the appeal to be *live-streamed*."), f, t, 2.4, lh=70)
    top(im)
def s10(im, t, D):
    d = ImageDraw.Draw(im); c = ease(seg(t, .2, .8)); lg = LOGO_IM.resize((190, 190), Image.LANCZOS); y = 480 + int(30 * (1 - c))
    im.paste(fadeimg(lg, c), ((W - 190) // 2, y), fadeimg(lg, c)); f = HX(62); s_ = "thepakistandaily.com"
    d.text(((W - tw(f, s_)) // 2, y + 240), s_, font=f, fill=mix(ease(seg(t, .5, 1.1)), INK))
SCENES = [("s1", 5.0, s1), ("s2", 5.0, s2), ("s3", 5.2, s3), ("s4", 7.2, s4), ("s5", 7.5, s5), ("s6", 7.4, s6),
          ("s7", 7.0, s7), ("s8", 5.4, s8), ("s9", 7.4, s9), ("end", 3.4, s10)]
SH = Show(SCENES)
BITES = [(S, 51.0, 66.2, 0.0), (N, 18.6, 25.9, SH.start("s6") + .05), (S, 144.0, 149.2, SH.start("s8") + .05)]
AMB = [(K, 120.0, 127.2, SH.start("s4")), (G, 30.0, 37.0, SH.start("s7"))]
MSTART = 4.0  # DarkTimes is silent for its first ~3 s

def cover(path):
    im = Image.new("RGB", (W, H), BG); im.paste(clip("s_tight").frame(53), (0, 0)); im.paste(BGI, (0, 0), vgrad(H, .0, .92, 2.2))
    im.paste(BLACK, (0, 0), _topmask); d = ImageDraw.Draw(im)
    im.paste(LOGO_IM.resize((64, 64), Image.LANCZOS), (M, 44)); d.text((M + 80, 56), "THE PAKISTAN DAILY", font=HX(34), fill=INK)
    f = AN(112); y = H - 120 - 70 - len(HEAD) * 122
    for ln in HEAD: draw_rich(d, M, y, ln, f, INK, GOLD); y += 122
    d.rectangle([M, y + 18, M + 10, y + 56], fill=GOLD); d.text((M + 28, y + 12), "Islamabad High Court · adjourned to next week", font=TX(40, "Bold"), fill=INK)
    d.text((M, H - 62), "Video: PTI", font=TX(24), fill=SOFT)
    im.save(path)
def story(cov, path):
    SW, SHh = 1080, 1920; im = Image.new("RGB", (SW, SHh), BG); c = Image.open(cov).convert("RGB")
    bgc = c.resize((SW, int(SW * 1.25))).filter(ImageFilter.GaussianBlur(40)); im.paste(bgc, (0, (SHh - bgc.height) // 2)); im.paste(Image.new("RGB", (SW, SHh), BG), (0, 0), Image.new("L", (SW, SHh), 190))
    cw = int(SW * .75); ch = int(cw * 1.25); c = c.resize((cw, ch), Image.LANCZOS); x, y = (SW - cw) // 2, 300
    d = ImageDraw.Draw(im); d.rectangle([x - 4, y - 4, x + cw + 3, y + ch + 3], fill=GOLD); im.paste(c, (x, y))
    f = HX(48); s_ = "NEW VIDEO · thepakistandaily"; d.text(((SW - tw(f, s_)) // 2, y + ch + 60), s_, font=f, fill=INK)
    im.save(path)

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
    fc = [f"[1:a]atrim={MSTART}:{MSTART + DUR},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,volume='if({duck},0.10,0.40)':eval=frame,afade=t=out:st={DUR - 2.5}:d=2.5[m]"]
    for i, (p_, b0, b1, a) in enumerate(allb):
        vol = 1.3 if i < len(BITES) else 0.32
        fc.append(f"[{2 + i}:a]atrim={b0}:{b1},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,dynaudnorm,volume={vol},afade=t=in:d={0.03 if i == 0 else 0.08},afade=t=out:st={b1 - b0 - .2:.2f}:d=0.2,adelay={int(a * 1000)}:all=1[b{i}]")
    fc.append("[m]" + "".join(f"[b{i}]" for i in range(len(allb))) + f"amix=inputs={len(allb) + 1}:duration=first:normalize=0,atrim=0:{DUR},loudnorm=I=-15:TP=-1.5,aresample=44100:first_pts=0[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", f"{DUR}", "-movflags", "+faststart", out], check=True)
    print("done", round(DUR, 1), "thumbnailOffset_ms", int((SH.DUR + .3) * 1000))

if __name__ == "__main__":
    os.makedirs(SCR, exist_ok=True)
    if sys.argv[1] == "stills": SH.stills(SCR, list(map(float, sys.argv[2:]))); sys.exit()
    if sys.argv[1] == "cover": cover(sys.argv[2]); sys.exit()
    if sys.argv[1] == "story": story(sys.argv[2], sys.argv[3]); sys.exit()
    render(sys.argv[2], sys.argv[3])
