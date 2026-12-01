"""TPD 2 Dec: Pakistan-Russia outcomes (what was signed, the joint statement, quotes). Footage + graphics + three Shehbaz
sound bites with subtitles, 4:5, music bed. Clips supplied by the editor: a = Kremlin.ru (watermark top right, x>739),
b = RT (logo top right), c = Sputnik (logo top right). Every crop stays clear of the logos.
usage: python3 render39_russia_outcomes.py stills t1 t2 ... | cover out.png | story cover.png out.png | render out.mp4 cover.png"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/home/claude/tpd_video")
from tpdkit import *
from tpdkit import _topmask
SCR = "/tmp/claude-0/-home-claude/11b4cd18-534d-56c9-bc97-e5565d22bfa9/scratchpad/v39"
FT = "/home/claude/footage/russia/"
A, B, C = FT + "a.mov", FT + "b.mp4", FT + "c.mov"
MUSIC = "/home/claude/tpd_video/audio/Crusade.mp3"
FONTS = "/home/claude/tpd_video/fonts/"
_fe = {}
def AN(s):
    if s not in _fe: _fe[s] = ImageFont.truetype(FONTS + "Anton-Regular.ttf", s)
    return _fe[s]
M = 70; TB = (12, 14, 20)
KICK = "KREMLIN · 1 DEC"
SC = ",scale=1080:1350:flags=lanczos"
VF = {"a_hall": (A, "crop=432:540:264:0" + SC), "a_lead": (A, "crop=432:540:274:0" + SC), "a_tab": (A, "crop=432:540:200:0" + SC), "a_putin": (A, "crop=432:540:216:0" + SC),
      "c_ss": (C, "crop=864:1080:298:0" + SC), "b_putin": (B, "crop=506:632:464:86" + SC)}
_c = {}
def clip(key):
    if key not in _c: _c[key] = Clip(VF[key][0], VF[key][1], W, H)
    return _c[key]
LOW = vgrad(H, .0, .9, 2.0)
def foot(im, key, st, shade=LOW):
    im.paste(clip(key).frame(st), (0, 0)); im.paste(BGI, (0, 0), shade)
_s = {}
def pan(key):
    if key not in _s: _s[key] = {"b": Src(B, crop="1280:634:0:86", ph=560), "c": Src(C, crop="1920:972:0:108", ph=560)}[key]
    return _s[key]
_bl = {}
def blurbg(im, a=.82):
    if "b" not in _bl:
        p = os.path.join(SCR, "bg.png")
        if not os.path.exists(p): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "26", "-i", C, "-frames:v", "1", "-vf", "crop=778:972:571:108,scale=135:169,gblur=sigma=3,scale=1080:1350", p], check=True)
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

HEAD = ["WHAT PAKISTAN", "AND RUSSIA *SIGNED*", "AT THE *KREMLIN*"]
HEAD1 = ["WHAT PAKISTAN AND RUSSIA", "*SIGNED* AT THE *KREMLIN*"]
LOW1 = vgrad(H, .0, .92, 5.0)
def s1(im, t, D):
    foot(im, "a_hall", t, LOW1); d = ImageDraw.Draw(im); f = AN(70); y = 1096
    rl(d, y, HEAD1, f, t, -.4, step=.08, dur=.5, lh=80)
    rl(d, y + 168, ["Shehbaz-Putin talks: the outcomes"], TX(32, "Bold"), t, .3, col=SOFT)
    top(im)
    f2 = TX(21, "SemiBold"); s_ = "Video: Kremlin.ru"; w_ = tw(f2, s_); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W - M - w_ - 20, 120, W - M, 154], radius=6, fill=(0, 0, 0)); d.text((W - M - w_ - 10, 124), s_, font=f2, fill=(235, 235, 235))
def s2(im, t, D):
    foot(im, "c_ss", t, vgrad(H, .0, .93, 1.7)); top(im)
    bite(im, t, 900, [(.2, 4.2, "“I would like to invite Your Excellency"), (4.2, 8.2, "to visit *Pakistan* at your convenience.”")], "SHEHBAZ SHARIF, to Putin")
    credit(im, "Video: Sputnik")
ITEMS = ["Peaceful use of *outer space*", "Transport and transit", "Communications and IT", "Tax administration", "Nuclear and radiation *safety regulation*", "Higher education", "Culture", "Labour inspection and jobs"]
def s3(im, t, D):
    blurbg(im); d = ImageDraw.Draw(im)
    rl(d, 200, ["SIGNED IN MOSCOW"], AN(104), t, .1, col=GOLD); bar(d, M, 346, t, .4, w=240, h=8)
    rl(d, 380, ["Memorandums and agreements on:"], TX(40, "Bold"), t, .5, col=SOFT)
    f = TX(46, "Bold"); y = 468
    for i, s in enumerate(ITEMS):
        s0 = .9 + i * .42; k = ease(seg(t, s0, s0 + .4))
        if k > 0:
            r = int(11 * back(seg(t, s0, s0 + .45))); d.ellipse([M + 12 - r, y + 28 - r, M + 12 + r, y + 28 + r], fill=GOLD)
            draw_rich(d, M + 52 + int(50 * (1 - k)), y, s, f, INK, GOLD, k, TB)
        y += 86
    top(im); credit(im, "Sources: Dawn, Aaj English")
def s4(im, t, D):
    y = stage(im, pan("b"), t, "Video: RT"); d = ImageDraw.Draw(im)
    y = rl(d, y + 50, ["THE JOINT STATEMENT"], AN(92), t, .2, col=GOLD) + 26; bar(d, M, y, t, .5, w=220, h=8)
    f = TX(50, "Bold"); rl(d, y + 36, wl(f, "Closer *counter-terrorism* cooperation, and a call for action so *Afghan soil* is not used by terrorist groups."), f, t, .8, lh=64)
    top(im)
def s5(im, t, D):
    foot(im, "a_lead", 7.5 + t, vgrad(H, .55, .95, 1.0)); d = ImageDraw.Draw(im)
    rl(d, 250, ["TRADE"], AN(90), t, .1)
    k = back(seg(t, .3, .9)); fz = AN(int(210 * max(k, .01)))
    if k > 0: d.text((M, 350), "$5 BILLION", font=fz, fill=GOLD)
    f = TX(50, "Bold"); y = rl(d, 690, wl(f, "The bilateral trade target for *2030*, under a programme signed last week."), f, t, 1.2, lh=64) + 34
    rl(d, y, wl(f, "Both sides agreed to help resolve *payment problems*, the joint statement says, per TASS."), f, t, 3.2, lh=64)
    top(im); credit(im, "Sources: Dawn, Arab News, TASS · Video: Kremlin.ru")
def s6(im, t, D):
    y = stage(im, pan("c"), 14.2 + t, "Video: Sputnik"); top(im)
    bite(im, t, y + 56, [(.1, 4.3, "“I’d like to extend an invitation to you, a very warm invitation,"), (4.3, 8.7, "to attend *SCO* conference next year in Pakistan.”")], "SHEHBAZ SHARIF")
def s7(im, t, D):
    foot(im, "a_putin", 17.8 + t, vgrad(H, .2, .94, 1.3)); d = ImageDraw.Draw(im); top(im)
    rl(d, 640, ["VLADIMIR PUTIN"], AN(100), t, .1, col=GOLD); bar(d, M, 788, t, .4, w=220, h=8)
    f = TX(52, "Bold"); y = rl(d, 826, wl(f, "He called Pakistan Russia’s *“long-standing partner”*"), f, t, .7, lh=66) + 26
    rl(d, y, wl(f, "and the package of agreements *“impressive”*."), f, t, 2.4, lh=66)
    credit(im, "Sources: APP, Arab News, Dawn · Video: Kremlin.ru")
def s8(im, t, D):
    foot(im, "b_putin", 16.9 + t, vgrad(H, .0, .93, 1.7)); top(im)
    bite(im, t, 900, [(.1, 4.7, "“We would like to work together to promote *peace, prosperity and progress*.”")], "SHEHBAZ SHARIF, to Putin")
    credit(im, "Video: RT")
def s9(im, t, D):
    y = stage(im, pan("c"), 23.2 + t, "Video: Sputnik"); d = ImageDraw.Draw(im)
    y = rl(d, y + 46, ["NOT SIGNED"], AN(92), t, .2, col=GOLD) + 26; bar(d, M, y, t, .5, w=200, h=8)
    f = TX(48, "Bold"); y = rl(d, y + 34, wl(f, "No new *oil or gas supply* contract was announced, Arab News reports."), f, t, .8, lh=60) + 26
    rl(d, y, wl(f, "*Next:* a business forum in Moscow on 2 December, then St Petersburg."), f, t, 3.0, lh=60)
    top(im)
def s10(im, t, D):
    d = ImageDraw.Draw(im); c = ease(seg(t, .2, .8)); lg = LOGO_IM.resize((190, 190), Image.LANCZOS); y = 480 + int(30 * (1 - c))
    im.paste(fadeimg(lg, c), ((W - 190) // 2, y), fadeimg(lg, c)); f = HX(62); s_ = "thepakistandaily.com"
    d.text(((W - tw(f, s_)) // 2, y + 240), s_, font=f, fill=mix(ease(seg(t, .5, 1.1)), INK))
SCENES = [("s1", 7.5, s1), ("s2", 8.2, s2), ("s3", 7.5, s3), ("s4", 7.0, s4), ("s5", 7.5, s5), ("s6", 8.8, s6),
          ("s7", 6.5, s7), ("s8", 4.8, s8), ("s9", 7.4, s9), ("end", 3.4, s10)]
SH = Show(SCENES)
BITES = [(C, 0, 8.1, SH.start("s2") + .1), (C, 14.2, 22.9, SH.start("s6") + .05), (B, 16.7, 21.2, SH.start("s8") + .1)]
AMB = [(B, 0, 7, SH.start("s4")), (C, 23.2, 30.6, SH.start("s9"))]

def cover(path):
    im = Image.new("RGB", (W, H), BG); im.paste(clip("a_lead").frame(9), (0, 0)); im.paste(BGI, (0, 0), vgrad(H, .0, .92, 2.2))
    im.paste(BLACK, (0, 0), _topmask); d = ImageDraw.Draw(im)
    im.paste(LOGO_IM.resize((64, 64), Image.LANCZOS), (M, 44)); d.text((M + 80, 56), "THE PAKISTAN DAILY", font=HX(34), fill=INK)
    f = AN(112); y = H - 120 - 70 - len(HEAD) * 122
    for ln in HEAD: draw_rich(d, M, y, ln, f, INK, GOLD); y += 122
    d.rectangle([M, y + 18, M + 10, y + 56], fill=GOLD); d.text((M + 28, y + 12), "Shehbaz-Putin talks: the outcomes", font=TX(42, "Bold"), fill=INK)
    d.text((M, H - 62), "Video: Kremlin.ru", font=TX(24), fill=SOFT)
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
    fc = [f"[1:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,volume='if({duck},0.10,0.42)':eval=frame,afade=t=out:st={DUR - 2.5}:d=2.5[m]"]
    for i, (p_, b0, b1, a) in enumerate(allb):
        vol = 1.3 if i < len(BITES) else 0.32
        fc.append(f"[{2 + i}:a]atrim={b0}:{b1},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,dynaudnorm,volume={vol},afade=t=in:d=0.08,afade=t=out:st={b1 - b0 - .2:.2f}:d=0.2,adelay={int(a * 1000)}:all=1[b{i}]")
    fc.append("[m]" + "".join(f"[b{i}]" for i in range(len(allb))) + f"amix=inputs={len(allb) + 1}:duration=first:normalize=0,atrim=0:{DUR},loudnorm=I=-15:TP=-1.5,aresample=44100:first_pts=0[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", f"{DUR}", "-movflags", "+faststart", out], check=True)
    print("done", round(DUR, 1), "thumbnailOffset_ms", int((SH.DUR + .3) * 1000))

if __name__ == "__main__":
    os.makedirs(SCR, exist_ok=True)
    if sys.argv[1] == "stills": SH.stills(SCR, list(map(float, sys.argv[2:]))); sys.exit()
    if sys.argv[1] == "cover": cover(sys.argv[2]); sys.exit()
    if sys.argv[1] == "story": story(sys.argv[2], sys.argv[3]); sys.exit()
    render(sys.argv[2], sys.argv[3])
