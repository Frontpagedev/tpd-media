"""TPD 1 Dec: Putin-Shehbaz Kremlin talks (footage + graphics cards, no voiceover, 4:5, music bed + natural sound).
usage: python3 render37_putin.py stills t1 t2 ... | cover out.png | story cover.png out.png | render out.mp4 cover.png"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/home/claude/tpd_video")
from tpdkit import *
SCR = "/tmp/claude-0/-home-claude/da294040-6131-5576-9fd8-1d7317ba8225/scratchpad/v37"
FT = "/home/claude/footage/putin/"
MUSIC = "/home/claude/tpd_video/audio/Undaunted.mp3"
FONTS = "/home/claude/tpd_video/fonts/"
_fe = {}
def AN(s):
    if s not in _fe: _fe[s] = ImageFont.truetype(FONTS + "Anton-Regular.ttf", s)
    return _fe[s]
M = 90; TB = (12, 14, 20)
KICK = "MOSCOW · 1 DEC 2026"
PKG = (1, 65, 28); RUB = (0, 57, 166); RUR = (213, 43, 30); WH = (255, 255, 255)

# ---- footage: full-bleed 4:5 crops (RT logo sits at x>=1180 of 1280; every crop below stays left of x=930) ----
SRCS = {"hs": (FT + "rt_handshake.mp4", 1280, 720), "ar": (FT + "rt_kremlin_arrival.mp4", 1280, 720),
        "fo": (FT + "fo_dar_lavrov.mp4", 848, 472), "wr": (FT + "pmo_wreath.mp4", 1280, 720)}
class Shot:
    def __init__(self, key, cx):
        p, sw, sh = SRCS[key]; cw = int(sh * 4 / 5) // 2 * 2; x0 = int(min(max(cx - cw / 2, 0), sw - cw))
        self.x0, self.cw = x0, cw
        self.c = Clip(p, f"crop={cw}:{sh}:{x0}:0,scale={W}:{H}:flags=lanczos", W, H)
    def frame(self, st, z=1.0, fx=.5, fy=.5):
        fr = self.c.frame(st)
        if z > 1.001:
            zw, zh = W / z, H / z; x0 = (W - zw) * fx; y0 = (H - zh) * fy
            fr = fr.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + zw, y0 + zh))
        return fr
SH_ = {}
def shot(key, cx):
    k = (key, cx)
    if k not in SH_: SH_[k] = Shot(key, cx)
    return SH_[k]
LOW = vgrad(H, .0, .88, 2.2)
def foot(im, key, cx, st, z=1.0, fx=.5, fy=.5, shade=LOW):
    im.paste(shot(key, cx).frame(st, z, fx, fy), (0, 0)); im.paste(BGI, (0, 0), shade)

# ---- chrome ----
TOPM = vgrad(260, .7, 0)
_tm = Image.new("L", (W, H), 0); _tm.paste(TOPM, (0, 0))
def top(im, kick=None):
    im.paste(BLACK, (0, 0), _tm); d = ImageDraw.Draw(im)
    im.paste(LOGO_IM.resize((60, 60), Image.LANCZOS), (M, M)); d.text((M + 74, M + 10), "THE PAKISTAN DAILY", font=HX(30), fill=INK)
    if kick:
        f = TX(24, "Bold"); kw = tw(f, kick) + 32; d.rounded_rectangle([W - M - kw, M + 6, W - M, M + 54], radius=9, fill=GOLD); d.text((W - M - kw + 16, M + 15), kick, font=f, fill=BG)
def credit(im, s):
    d = ImageDraw.Draw(im); f = TX(24, "SemiBold"); w_ = tw(f, s)
    d.rounded_rectangle([W - M - w_ - 24, H - M - 40, W - M, H - M], radius=6, fill=(0, 0, 0)); d.text((W - M - w_ - 12, H - M - 36), s, font=f, fill=(235, 235, 235))
def wl(f, s, mw=W - 2 * M): return wrap_rich(f, s, mw)
def rl(d, y, ls, font, t, start, step=.1, dur=.4, lh=None, col=INK, slide=70, x=M):
    lh = lh or int(font.size * 1.16)
    for i, ln in enumerate(ls):
        a = ease(seg(t, start + i * step, start + i * step + dur))
        if a > 0: draw_rich(d, x - int(slide * (1 - a)), y + i * lh, ln, font, col, GOLD, a, TB)
    return y + len(ls) * lh
def bar(d, x, y, t, start, w=150, h=10, col=GOLD):
    a = ease(seg(t, start, start + .5))
    if a > 0: d.rectangle([x, y, x + int(w * a), y + h], fill=col)
YB = H - M - 70   # text blocks end above the credit line
def lower(im, t, text, size=64, start=.25):
    """Bottom caption: gold bar wipes in, then the lines slide in; bottom-anchored."""
    d = ImageDraw.Draw(im); f = HX(size); ls = wl(f, text, W - 2 * M - 10); lh = int(size * 1.18)
    y = YB - len(ls) * lh; bar(d, M, y - 30, t, start - .15, w=140, h=9)
    rl(d, y, ls, f, t, start, lh=lh)

# ---- flags (simple shapes) ----
def star(cx, cy, r, rot=-90):
    pts = []
    for i in range(10):
        rr = r if i % 2 == 0 else r * .4; a = math.radians(rot + i * 36); pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts
def flag_pk(w):
    h = int(w * 2 / 3); im = Image.new("RGB", (w, h), PKG); d = ImageDraw.Draw(im); d.rectangle([0, 0, w // 4, h], fill=WH)
    cx, cy = w * .625, h * .5; R = h * .3; d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=WH)
    ox, oy = cx + R * .28, cy - R * .2; r2 = R * .86; d.ellipse([ox - r2, oy - r2, ox + r2, oy + r2], fill=PKG)
    d.polygon(star(cx + R * .55, cy - R * .38, R * .32, -60), fill=WH); return im
def flag_ru(w):
    h = int(w * 2 / 3); im = Image.new("RGB", (w, h), WH); d = ImageDraw.Draw(im)
    d.rectangle([0, h // 3, w, 2 * h // 3], fill=RUB); d.rectangle([0, 2 * h // 3, w, h], fill=RUR); return im
FPK, FRU = flag_pk(200), flag_ru(200)
def flags(im, t, y, start=.1):
    a = ease(seg(t, start, start + .6)); b = ease(seg(t, start + .15, start + .75))
    if a > 0: im.paste(FPK, (M - int(200 * (1 - a)), y), fadeimg(FPK.convert("RGBA"), a))
    if b > 0: im.paste(FRU, (M + 230 + int(200 * (1 - b)), y), fadeimg(FRU.convert("RGBA"), b))
def gbg(im, t):
    """Moving background for graphics cards: drifting diagonal stripes + sweeping glow."""
    d = ImageDraw.Draw(im); off = int(t * 60) % 120
    for i in range(-20, 30):
        x = i * 120 + off; d.line([(x, 0), (x + H * .6, H)], fill=(16, 21, 31), width=40)
    gx = int((t * 180) % (W + 600)) - 300; d.rectangle([gx, 0, gx + 6, H], fill=(28, 36, 52))

# ---- scenes ----
def s1(im, t, D):
    foot(im, "hs", 640, .3 + t, z=1.0 + .04 * t / D)
    d = ImageDraw.Draw(im); f = AN(124); q = wl(f, "PUTIN AND SHEHBAZ SHAKE HANDS AT THE *KREMLIN*"); lh = 138
    y = YB + 10 - len(q) * lh
    rl(d, y, q, f, t, -1.0, step=.0)          # fully on screen from frame 0
    top(im, KICK); credit(im, "Video: RT")
def s2(im, t, D):
    foot(im, "hs", 560, 5.0 + t, z=1.0 + .12 * t / D, fx=.5, fy=.4)
    lower(im, t, "Their talks began *this evening* in Moscow"); top(im); credit(im, "Video: RT")
def s3(im, t, D):
    foot(im, "ar", 640, .3 + t, z=1.0 + .05 * t / D)
    lower(im, t, "Minutes earlier: PM *Shehbaz Sharif* arrives at the Kremlin"); top(im); credit(im, "Video: RT")
def s4(im, t, D):
    foot(im, "ar", 640, 7.2 + t, z=1.06 - .05 * t / D)
    lower(im, t, "Day two of a *four-day* visit to Russia"); top(im); credit(im, "Video: RT")
def s5(im, t, D):
    gbg(im, t); d = ImageDraw.Draw(im); flags(im, t, 300)
    k = ease(seg(t, .5, 2.2)); a = int(round(14 * k)); b = int(round(16 * k))
    if t > .4:
        f = AN(230); s_ = f"{a} TO {b}"; x = M; d.text((x, 470), f"{a}", font=f, fill=GOLD); x += d.textlength(f"{a} ", font=f)
        d.text((x, 470), "TO", font=f, fill=INK); x += d.textlength("TO ", font=f); d.text((x, 470), f"{b}", font=f, fill=GOLD)
    bar(d, M, 760, t, 1.0, w=W - 2 * M, h=8)
    fx = HX(62); rl(d, 800, wl(fx, "agreements and MoUs are expected to be signed during the visit"), fx, t, 1.6, lh=74)
    rl(d, YB - 10, ["Foreign Office"], TX(34, "Bold"), t, 2.6, col=SOFT)
    top(im)
def s6(im, t, D):
    if t < 3.5: foot(im, "fo", 424, 2.0 + t, z=1.0 + .04 * t / 3.5)
    else: foot(im, "fo", 424, 5.8 + (t - 3.5), z=1.04 - .04 * (t - 3.5) / 3.5)
    lower(im, t, "Earlier today: *Ishaq Dar* met *Sergey Lavrov*"); top(im); credit(im, "Video: Foreign Office")
def s7(im, t, D):
    if t < 3.5: foot(im, "fo", 330, 23.2 + t, z=1.0 + .04 * t / 3.5)
    else: foot(im, "fo", 520, 9.8 + (t - 3.5), z=1.0 + .04 * (t - 3.5) / 3.5)
    lower(im, t, "Foreign Office: they discussed *trade, energy* and *connectivity*"); top(im); credit(im, "Video: Foreign Office")
def s8(im, t, D):
    gbg(im, t); d = ImageDraw.Draw(im); flags(im, t, 260)
    k = ease(seg(t, .4, 2.0)); v = 5 * k
    f = AN(250); d.text((M, 440), f"${v:.0f}" if k >= 1 else f"${v:.1f}", font=f, fill=GOLD)
    rl(d, 720, ["BILLION"], AN(150), t, .6, col=INK)
    # growing bars
    for i in range(5):
        hh = int(40 + 30 * i) * ease(seg(t, 1.0 + i * .15, 1.6 + i * .15)); x = W - M - 5 * 46 + i * 46
        if hh > 0: d.rectangle([x, 880 - hh, x + 32, 880], fill=GOLD if i == 4 else (70, 82, 104))
    fx = HX(60); y = rl(d, 920, wl(fx, "bilateral trade target by *2030*"), fx, t, 1.6, lh=72)
    fs = TX(38, "SemiBold"); rl(d, y + 20, wl(fs, "under a 2026-2030 economic cooperation programme"), fs, t, 2.3, lh=48, col=SOFT)
    top(im)
def s9(im, t, D):
    if t < 3.5: foot(im, "wr", 520, 50.0 + t, z=1.0 + .04 * t / 3.5)
    else: foot(im, "wr", 580, 62.0 + (t - 3.5), z=1.0 + .04 * (t - 3.5) / 3.5)
    lower(im, t, "This morning: a wreath at the *Tomb of the Unknown Soldier*"); top(im); credit(im, "Video: PM Office")
def s10(im, t, D):
    foot(im, "wr", 640, 92.0 + t, z=1.0 + .05 * t / D)
    lower(im, t, "The visit comes nearly four years after *Imran Khan's* trip to Moscow in February 2022", size=58); top(im); credit(im, "Video: PM Office")
def s11(im, t, D):
    gbg(im, t); d = ImageDraw.Draw(im); flags(im, t, 340)
    # document icon sliding in
    a = ease(seg(t, .5, 1.1)); x0 = W - M - 170 + int(120 * (1 - a))
    if a > 0:
        d.rounded_rectangle([x0, 330, x0 + 150, 530], radius=10, fill=mix(a, INK, BG))
        for j in range(4): d.rectangle([x0 + 24, 370 + j * 34, x0 + 126 - (30 if j == 3 else 0), 382 + j * 34], fill=mix(a, (140, 150, 170), BG))
        d.line([(x0 + 30, 500), (x0 + 60, 485), (x0 + 90, 505), (x0 + 120, 488)], fill=mix(a, (40, 90, 200), BG), width=5)
    bar(d, M, 610, t, .8, w=W - 2 * M, h=8)
    f = AN(120); rl(d, 650, wl(f, "Signed documents are to be *exchanged* after the talks"), f, t, 1.0, lh=136)
    rl(d, YB - 10, ["Kremlin"], TX(34, "Bold"), t, 2.2, col=SOFT)
    top(im)
def s12(im, t, D):
    d = ImageDraw.Draw(im); c = ease(seg(t, .1, .6)); lg = LOGO_IM.resize((200, 200), Image.LANCZOS); y = 480 + int(30 * (1 - c))
    im.paste(fadeimg(lg, c), ((W - 200) // 2, y), fadeimg(lg, c)); f = HX(62); s_ = "thepakistandaily.com"
    d.text(((W - tw(f, s_)) // 2, y + 250), s_, font=f, fill=mix(ease(seg(t, .3, .9)), INK))
SCENES = [("s1", 3.5, s1), ("s2", 6.5, s2), ("s3", 6.0, s3), ("s4", 6.0, s4), ("s5", 7.0, s5), ("s6", 7.0, s6),
          ("s7", 7.0, s7), ("s8", 7.0, s8), ("s9", 7.0, s9), ("s10", 6.0, s10), ("s11", 5.0, s11), ("end", 2.5, s12)]
SH = Show(SCENES)

COVER_T = 8.0
def cover(path):
    fr = os.path.join(SCR, "cov_src.png")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(COVER_T), "-i", FT + "rt_handshake.mp4", "-frames:v", "1", fr], check=True)
    src = Image.open(fr).convert("RGB"); ch = 720 / 1.12; cw = ch * 4 / 5; cx, cy = 530, 380
    x0 = min(max(cx - cw / 2, 0), 930 - cw); y0 = min(max(cy - ch / 2, 0), 720 - ch)
    im = src.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))
    im.paste(BGI, (0, 0), vgrad(H, .0, .92, 2.2)); im.paste(BLACK, (0, 0), _tm); d = ImageDraw.Draw(im)
    im.paste(LOGO_IM.resize((64, 64), Image.LANCZOS), (M, 60)); d.text((M + 80, 72), "THE PAKISTAN DAILY", font=HX(34), fill=INK)
    f = AN(124); q = wl(f, "PUTIN AND SHEHBAZ SHAKE HANDS AT THE *KREMLIN*"); y = H - 110 - 70 - len(q) * 138
    for ln in q: draw_rich(d, M, y, ln, f, INK, GOLD); y += 138
    d.rectangle([M, y + 18, M + 10, y + 56], fill=GOLD); d.text((M + 28, y + 12), KICK, font=TX(42, "Bold"), fill=INK)
    d.text((M, H - 70), "Photo: RT video", font=TX(24), fill=SOFT)
    im.save(path)
def story(cov, path):
    SW, SHh = 1080, 1920; im = Image.new("RGB", (SW, SHh), BG); c = Image.open(cov).convert("RGB")
    bgc = c.resize((SW, int(SW * 1.25))).filter(ImageFilter.GaussianBlur(40)); im.paste(bgc, (0, (SHh - bgc.height) // 2)); im.paste(Image.new("RGB", (SW, SHh), BG), (0, 0), Image.new("L", (SW, SHh), 190))
    cw = int(SW * .75); ch = int(cw * 1.25); c = c.resize((cw, ch), Image.LANCZOS); x, y = (SW - cw) // 2, 300
    d = ImageDraw.Draw(im); d.rectangle([x - 4, y - 4, x + cw + 3, y + ch + 3], fill=GOLD); im.paste(c, (x, y))
    f = HX(48); s_ = "NEW VIDEO · thepakistandaily"; d.text(((SW - tw(f, s_)) // 2, y + ch + 60), s_, font=f, fill=INK)
    im.save(path)

def mix_audio(silent, out, dur):
    """Music bed at full level from t=0; RT ambience boosted under s1-s4; wreath band up under s9-s10 (music ducked)."""
    rt = [("rt_handshake.mp4", .3, 3.8, 0.0), ("rt_handshake.mp4", 5.0, 11.5, 3.5),
          ("rt_kremlin_arrival.mp4", .3, 6.3, 10.0), ("rt_kremlin_arrival.mp4", 7.2, 13.2, 16.0)]
    wr = [("pmo_wreath.mp4", 50.0, 53.5, 50.0), ("pmo_wreath.mp4", 62.0, 65.5, 53.5), ("pmo_wreath.mp4", 92.0, 98.0, 57.0)]
    ins = ["-i", silent, "-i", MUSIC]; fc = []
    fc.append(f"[1:a]atrim=0:{dur},asetpts=PTS-STARTPTS,aresample=44100,volume='if(between(t,50,63),0.12,0.32)':eval=frame,afade=t=out:st={dur - 2.2}:d=2.2[m]")
    for i, (p, a0, a1, at) in enumerate(rt + wr):
        ins += ["-i", FT + p]; boost = "volume=25dB,alimiter=limit=0.5" if i < len(rt) else "volume=0.9,alimiter=limit=0.7"
        fc.append(f"[{2 + i}:a]atrim={a0}:{a1},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,{boost},afade=t=in:d=0.05,afade=t=out:st={a1 - a0 - .12:.2f}:d=0.12,adelay={int(at * 1000)}:all=1[b{i}]")
    n = len(rt) + len(wr)
    fc.append("[m]" + "".join(f"[b{i}]" for i in range(n)) + f"amix=inputs={n + 1}:duration=first:normalize=0,atrim=0:{dur},loudnorm=I=-15:TP=-1.5,aresample=44100[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", f"{dur}", "-movflags", "+faststart", out], check=True)

def render(out, cover_png):
    import multiprocessing as mp
    parts = [os.path.join(SCR, f"p{i}.mp4") for i in range(len(SCENES))]
    with mp.Pool(6) as pool: pool.starmap(SH._scene, list(enumerate(parts)))
    cp = os.path.join(SCR, "cover.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", cover_png, "-t", "0.6", "-vf", f"scale={W}:{H},fps={FPS}"] + ENC + [cp], check=True)
    lst = os.path.join(SCR, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts + [cp]))
    silent = os.path.join(SCR, "silent.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent], check=True)
    dur = SH.DUR + .6; mix_audio(silent, out, dur)
    print("done", round(dur, 2), "thumbnailOffset_ms", int((SH.DUR + .3) * 1000))

if __name__ == "__main__":
    os.makedirs(SCR, exist_ok=True)
    if sys.argv[1] == "stills": SH.stills(SCR, list(map(float, sys.argv[2:]))); sys.exit()
    if sys.argv[1] == "cover": cover(sys.argv[2]); sys.exit()
    if sys.argv[1] == "story": story(sys.argv[2], sys.argv[3]); sys.exit()
    if sys.argv[1] == "render": render(sys.argv[2], sys.argv[3])
