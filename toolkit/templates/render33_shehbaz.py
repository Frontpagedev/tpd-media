"""TPD 29 Nov: PM Shehbaz Sharif, "bitter decisions" on debt (kit v3, full-bleed 4:5, natural-sound bed under music).
usage: python3 render33_shehbaz.py stills t1 t2 ... | cover out.png | story cover.png out.png | render out.mp4 cover.png"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/home/claude/tpd_video")
from tpdkit import *
from tpdkit import _topmask
SCR = "/tmp/claude-0/-home-claude/8c95626b-b45e-56bb-b215-cdcd39b30889/scratchpad/v33"
FT = "/home/claude/footage/"
FONTS = "/home/claude/tpd_video/fonts/"
def AN(s): return F_ext(FONTS + "Anton-Regular.ttf", s)
_fe = {}
def F_ext(p, s):
    if (p, s) not in _fe: _fe[(p, s)] = ImageFont.truetype(p, s)
    return _fe[(p, s)]
M = 70  # safe margin
G = lambda n: FT + f"shehbaz_{n}.mp4"
def full(path, dx=0): return Clip(path, f"crop=ih*4/5:ih:(iw-ih*4/5)/2+{dx}:0,scale={W}:{H}:flags=lanczos", W, H)
CRED = "Video: @GovtofPakistan on X"; KICK = "NATIONAL SECURITY WORKSHOP · ISLAMABAD"
# shots: (clip path, source in, source out) -- each a distinct segment, cut points from ffmpeg scene detection
SH1 = (G("2127020078919000299"), 159.5, 164.5)   # PM close-up gesturing
SH2 = (G("2127005851525247397"), 20.3, 24.8)     # wide hall, PM at the table (4.5 s, played at 0.6x to fill 7.5 s; overlay shot starts ~24.9)
SH3 = (G("2127018087526305825"), 204.0, 211.4)   # audience wide, then audience row
SH4 = (G("2127021740077228065"), 95.0, 103.0)    # PM, two-hand gestures
SH5 = (G("2127015917225652436"), 150.0, 157.5)   # woman questioner with microphone
SH6 = (G("2127005851525247397"), 2.0, 9.5)       # questioner in a suit with microphone
SH7 = (G("2127021740077228065"), 132.1, 139.2)   # front rows wide, then closer audience row
SH8 = (G("2127018087526305825"), 42.3, 50.3)     # PM, raised hand
SLOW2 = SCR + "/slow2.mp4"; K2 = 7.5 / (SH2[2] - SH2[1])
def prep():
    os.makedirs(SCR, exist_ok=True)
    if not os.path.exists(SLOW2):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(SH2[1]), "-t", str(SH2[2] - SH2[1]), "-i", SH2[0], "-an", "-vf", f"setpts={K2:.4f}*PTS,fps={FPS}", "-c:v", "libx264", "-crf", "12", "-preset", "fast", SLOW2], check=True)
prep()
C1, C2, C3, C4 = full(SH1[0]), full(SLOW2, -420), full(SH3[0]), full(SH4[0])
C5, C6, C7, C8 = full(SH5[0], 60), full(SH6[0]), full(SH7[0]), full(SH8[0])
LOW = Image.fromarray(np.clip(np.clip((np.linspace(0, 1, H) - .30) / .55, 0, 1) ** 1.1 * 235, 0, 255).astype(np.uint8)[:, None].repeat(W, 1), "L")

def foot(im, clip, st, zoom=1.0, shade=LOW):
    fr = clip.frame(st)
    if zoom > 1.001:
        zw, zh = int(W * zoom), int(H * zoom); fr = fr.resize((zw, zh), Image.BILINEAR).crop(((zw - W) // 2, (zh - H) // 2, (zw - W) // 2 + W, (zh - H) // 2 + H))
    im.paste(fr, (0, 0)); im.paste(BGI, (0, 0), shade)
def credit(im, s):
    d = ImageDraw.Draw(im); f = TX(25, "SemiBold"); w_ = tw(f, s)
    d.rounded_rectangle([M - 12, H - 84, M + w_ + 12, H - 44], radius=6, fill=(0, 0, 0)); d.text((M, H - 80), s, font=f, fill=(235, 235, 235))
def top(im, kicker=None):
    chrome(im, kicker, GOLD)
def lines(d, y, ls, font, cols, t, start=0, step=.12, dur=.4, lh=None, x=M, slide=60):
    lh = lh or int(font.size * 1.12)
    for i, (ln, c) in enumerate(zip(ls, cols)):
        a = ease(seg(t, start + i * step, start + i * step + dur))
        if a > 0: d.text((x - int(slide * (1 - a)), y + i * lh), ln, font=font, fill=mix(a, c, (12, 14, 20)))
    return y + len(ls) * lh
def wl(font, s, mw=W - 2 * M): return wrap(font, s, mw)

# ---------- scenes ----------
TB = (12, 14, 20)
def bar(d, x, y, t, start, w=150, h=10):
    a = ease(seg(t, start, start + .5)); 
    if a > 0: d.rectangle([x, y, x + int(w * a), y + h], fill=GOLD)
def rich_lines(d, y, ls, font, t, start, step=.12, dur=.4, lh=None, col=INK, slide=60):
    lh = lh or int(font.size * 1.12)
    for i, ln in enumerate(ls):
        a = ease(seg(t, start + i * step, start + i * step + dur))
        if a > 0: draw_rich(d, M - int(slide * (1 - a)), y + i * lh, ln, font, col, GOLD, a, TB)
    return y + len(ls) * lh
def s1(im, t, D):
    foot(im, C1, SH1[1] + t, 1.02 + .06 * t / D); d = ImageDraw.Draw(im)
    f = AN(132); q = ["\u201cWE WILL HAVE", "TO TAKE *BITTER*", "*DECISIONS.\u201d*"]
    y = 1150 - len(q) * 142 - 40
    rich_lines(d, y, q, f, t, -.45, step=.08, dur=.5, lh=142)
    yb = y + len(q) * 142 + 8; d.rectangle([M, yb + 8, M + 10, yb + 52], fill=GOLD)
    lines(d, yb, ["PM Shehbaz Sharif, on Pakistan's debt"], TX(44, "Bold"), [INK], t, start=.2, x=M + 28)
    top(im, KICK); credit(im, CRED)
def s2(im, t, D):
    foot(im, C2, t, 1.0 + .05 * t / D); d = ImageDraw.Draw(im)
    f2 = TX(52, "Bold"); b = wl(f2, "The Prime Minister told the National Security Workshop the country must get rid of its loans.")
    y = 1215 - len(b) * 64 - 130
    lines(d, y, ["Sunday, Islamabad."], AN(96), [GOLD], t, start=.15)
    bar(d, M, y + 112, t, .4, w=220, h=8)
    lines(d, y + 138, b, f2, [INK] * len(b), t, start=.8, step=.12, lh=64)
    top(im, KICK); credit(im, CRED)
def s3(im, t, D):
    foot(im, C3, SH3[1] + t, 1.06 - .06 * t / D); d = ImageDraw.Draw(im)
    f = TX(72, "Bold"); a = wl(f, "He called for political unity."); b = wl(f, "And for tough choices.")
    y = 1215 - (len(a) + len(b)) * 84 - 30
    y = lines(d, y, a, f, [INK] * len(a), t, start=.3, lh=84) + 30
    bar(d, M, y - 18, t, 1.6, w=120, h=8)
    lines(d, y, b, f, [GOLD] * len(b), t, start=1.8, lh=84, slide=120)
    top(im, KICK); credit(im, CRED)
def s4(im, t, D):
    foot(im, C4, SH4[1] + t, 1.0 + .06 * t / D, shade=vgrad(H, .15, .9, 1.2)); d = ImageDraw.Draw(im)
    y = 560; a = ease(seg(t, .2, .5)); n = round(6 * ease(seg(t, .3, 1.6)))
    lines(d, y - 50, ["GROWTH TARGET"], TX(40, "Bold"), [GOLD], t, start=.1, x=M + 28); d.rectangle([M, y - 44, M + 10, y - 6], fill=mix(a, GOLD, TB))
    if a > 0: d.text((M, y + int(30 * (1 - a))), f"{n}%", font=AN(300), fill=mix(a, INK, TB))
    fq = LORA(50); q = wl(fq, "\u201cWe have to touch minimum 6% as early as possible.\u201d", W - 2 * M - 80)
    a = ease(seg(t, 2.0, 2.5)); y = 980; hh = 60 + len(q) * 64
    if a > 0:
        yy = y + int(30 * (1 - a)); card(im, (M, yy, W - M, yy + hh), a, outline=GOLD); d = ImageDraw.Draw(im)
        for ln in q: d.text((M + 40, yy + 26), ln, font=fq, fill=mix(a, INK, CARD)); yy += 64
    top(im, KICK); credit(im, CRED)
def s5(im, t, D):
    foot(im, C5, SH5[1] + t, 1.0 + .05 * t / D, shade=vgrad(H, .2, .92, 1.1)); d = ImageDraw.Draw(im)
    y = 640; a = ease(seg(t, .2, .5)); n = int(900 * ease(seg(t, .3, 2.0)))
    if a > 0: d.text((M, y + int(30 * (1 - a))), f"Rs{n}", font=AN(190), fill=mix(a, GOLD, TB)); 
    lines(d, y + 215, ["BILLION"], AN(96), [INK], t, start=.6)
    bar(d, M, y + 335, t, 1.0, w=180, h=8)
    f = TX(46, "Bold"); b = wl(f, "recovered through tax enforcement, he said. A first for Pakistan, by his account.")
    lines(d, y + 365, b, f, [INK] * len(b), t, start=1.4, step=.12, lh=58)
    top(im, KICK); credit(im, CRED)
ROWS = [(.4, "PAK PWD"), (1.5, "UTILITY STORES CORPORATION")]
def s6(im, t, D):
    foot(im, C6, SH6[1] + t, 1.0 + .06 * t / D, shade=vgrad(H, .2, .9, 1.0)); d = ImageDraw.Draw(im)
    y = 560; fn = AN(70); ft = TX(28, "Bold")
    for s0, nm in ROWS:
        ls = wl(fn, nm, W - 2 * M - 70); hh = 90 + len(ls) * 84 + 20
        a = ease(seg(t, s0, s0 + .45)); dx = int(260 * (1 - a))
        if a > 0:
            card(im, (M + dx, y, W - M + dx, y + hh), a, outline=RED); d = ImageDraw.Draw(im)
            k = back(seg(t, s0 + .35, s0 + .8)); tw_ = tw(ft, "CLOSED") + 32
            if k > 0:
                d.rounded_rectangle([M + 36 + dx, y + 26, M + 36 + dx + int(tw_ * min(1, k)), y + 70], radius=6, fill=RED)
                if k > .8: d.text((M + 52 + dx, y + 32), "CLOSED", font=ft, fill=INK)
            for j, ln in enumerate(ls): d.text((M + 36 + dx, y + 86 + j * 84), ln, font=fn, fill=mix(a, INK, CARD))
        y += hh + 26
    lines(d, y + 20, wl(TX(50, "Bold"), "Both shut to save money, he said."), TX(50, "Bold"), [GOLD, GOLD], t, start=3.0, lh=62)
    top(im, KICK); credit(im, CRED)
def s7(im, t, D):
    foot(im, C7, SH7[1] + t, 1.05 - .05 * t / D, shade=vgrad(H, .2, .9, 1.0)); d = ImageDraw.Draw(im)
    y = 600; a = ease(seg(t, .2, .5)); n = round(8 * ease(seg(t, .3, 1.5)))
    lines(d, y - 10, ["EXPORTS UP"], AN(96), [INK], t, start=.1)
    if a > 0: d.text((M + tw(AN(96), "EXPORTS UP") + 26, y - 10 + int(20 * (1 - a))), f"{n}%", font=AN(96), fill=mix(a, GOLD, TB))
    f = TX(50, "Bold"); b = wl(f, "Exports are up *8%*, he said. His next aim: turn diplomatic and military successes into economic gains.")
    bar(d, M, y + 110, t, .8, w=200, h=8)
    rich_lines(d, y + 140, wl_rich(f, "Exports are up *8%*, he said. His next aim: turn diplomatic and military successes into *economic gains.*"), f, t, 1.0, lh=64)
    top(im, KICK); credit(im, CRED)
def wl_rich(f, s): return wrap_rich(f, s, W - 2 * M)
def s8(im, t, D):
    foot(im, C8, SH8[1] + t, 1.12 + .10 * t / D, shade=vgrad(H, .3, .92, 1.0)); d = ImageDraw.Draw(im)
    f = AN(150); y = 640
    for i, ln in enumerate(["BITTER", "DECISIONS."]):
        k = back(seg(t, .3 + i * .18, .9 + i * .18)); a = ease(seg(t, .3 + i * .18, .7 + i * .18))
        if a > 0: d.text((M, y + i * 160), ln, font=AN(max(20, int(150 * (.7 + .3 * k)))), fill=mix(a, GOLD, TB))
    y += 2 * 160 + 30; bar(d, M, y, t, 1.4, w=260, h=10)
    fq = TX(62, "Bold"); b = wl(fq, "Which ones would you accept?")
    for i, ln in enumerate(b):
        a = ease(seg(t, 1.9 + i * .12, 2.4 + i * .12))
        if a > 0: d.text((M, y + 40 + i * 74 + int(40 * (1 - a))), ln, font=fq, fill=mix(a, INK, TB))
    top(im, KICK); credit(im, CRED)
def s9(im, t, D):
    d = ImageDraw.Draw(im); c = ease(seg(t, .2, .8)); lg = LOGO_IM.resize((190, 190), Image.LANCZOS); y = 480 + int(30 * (1 - c))
    im.paste(fadeimg(lg, c), ((W - 190) // 2, y), fadeimg(lg, c)); f = HX(62); s_ = "thepakistandaily.com"
    d.text(((W - tw(f, s_)) // 2, y + 240), s_, font=f, fill=mix(ease(seg(t, .5, 1.1)), INK))
SCENES = [("s1", 5.0, s1), ("s2", 7.5, s2), ("s3", 7.4, s3), ("s4", 8.0, s4), ("s5", 7.5, s5), ("s6", 7.5, s6),
          ("s7", 7.1, s7), ("s8", 8.0, s8), ("end", 3.6, s9)]
SH = Show(SCENES)

def cover(path):
    raw = os.path.join(SCR, "cover_src.png"); os.makedirs(SCR, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "162.0", "-i", SH1[0], "-frames:v", "1", "-vf", f"crop=760:950:580:40,scale={W}:{H}:flags=lanczos,unsharp=5:5:0.8", raw], check=True)
    im = Image.open(raw).convert("RGB")
    g = Image.fromarray(np.clip(np.clip((np.linspace(0, 1, H) - .42) / .3, 0, 1) * 240, 0, 255).astype(np.uint8)[:, None].repeat(W, 1), "L"); im.paste(BGI, (0, 0), g)
    im.paste(BLACK, (0, 0), _topmask); d = ImageDraw.Draw(im)
    im.paste(LOGO_IM.resize((64, 64), Image.LANCZOS), (M, 44)); d.text((M + 80, 56), "THE PAKISTAN DAILY", font=HX(34), fill=INK)
    f = AN(124); q = ["\u201cWE WILL HAVE", "TO TAKE *BITTER*", "*DECISIONS\u201d*"]; y = H - 120 - 70 - len(q) * 134
    for ln in q: draw_rich(d, M, y, ln, f, INK, GOLD); y += 134
    d.rectangle([M, y + 18, M + 10, y + 56], fill=GOLD); d.text((M + 28, y + 12), "PM Shehbaz Sharif on Pakistan's debt", font=TX(42, "Bold"), fill=INK)
    fc = TX(24); d.text((M, H - 62), CRED, font=fc, fill=SOFT)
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
    with mp.Pool(5) as pool: pool.starmap(SH._scene, list(enumerate(parts)))
    cp = os.path.join(SCR, "cover.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", cover_png, "-t", "0.6", "-vf", f"scale={W}:{H},fps={FPS}"] + ENC + [cp], check=True)
    lst = os.path.join(SCR, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts + [cp]))
    silent = os.path.join(SCR, "silent.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent], check=True)
    DUR = SH.DUR + .6; MS = 108.0  # music from its strong section
    nat = [(SH1, "s1", 5.0), ((SH2[0], SH2[1], SH2[1] + 7.5), "s2", 7.5), (SH3, "s3", 7.4), (SH4, "s4", 8.0), (SH5, "s5", 7.5), (SH6, "s6", 7.5), (SH7, "s7", 7.1), (SH8, "s8", 8.0)]
    ins = ["-i", silent, "-i", "/home/claude/tpd_video/audio/Undaunted.mp3"]
    for (p, *_), *_ in nat: ins += ["-i", p]
    fc = [f"[1:a]atrim={MS}:{MS + DUR},asetpts=PTS-STARTPTS,aresample=44100,volume=0.55,afade=t=out:st={DUR - 1.5:.2f}:d=1.5[m]"]
    for i, ((p, a0, _), nm, dd) in enumerate(nat):
        at = SH.start(nm)
        fc.append(f"[{2 + i}:a]atrim={a0}:{a0 + dd},asetpts=PTS-STARTPTS,aresample=44100,pan=stereo|c0=c0|c1=c0,dynaudnorm=f=150,volume=0.28,afade=t=in:d=0.06,afade=t=out:st={dd - .15:.2f}:d=0.15,adelay={int(at * 1000)}:all=1[n{i}]")
    fc.append("[m]" + "".join(f"[n{i}]" for i in range(len(nat))) + f"amix=inputs={1 + len(nat)}:duration=longest:normalize=0,atrim=0:{DUR},alimiter=limit=0.89[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS),
                    "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", f"{DUR}", "-movflags", "+faststart", out], check=True)
    print("starts", {n: round(SH.start(n), 2) for n, _, _ in SCENES}, "DUR", round(DUR, 2), "thumbnailOffset_ms", int((SH.DUR + .3) * 1000))

if __name__ == "__main__":
    if sys.argv[1] == "stills": SH.stills(SCR, list(map(float, sys.argv[2:]))); sys.exit()
    if sys.argv[1] == "cover": cover(sys.argv[2]); sys.exit()
    if sys.argv[1] == "story": story(sys.argv[2], sys.argv[3]); sys.exit()
    render(sys.argv[1], sys.argv[2])
