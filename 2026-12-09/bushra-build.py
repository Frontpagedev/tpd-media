"""TPD 9 Dec: IHC orders a fresh medical exam for Bushra Bibi. Adapted from render39 (4:5, footage + graphics, music +
natural sound from frame 1). Footage: PTI official X account (01 = Niazullah Niazi, 02 = Latif Khosa), credit "Video: PTI on X".
Crops stay above PTI's burned-in Urdu subtitle box and the mic flags at the bottom of the frame.
usage: python3 render45_bushra.py stills t1 t2 ... | cover out.png | story cover.png out.png | render out.mp4 cover.png"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/home/claude/tpd_video")
from tpdkit import *
from tpdkit import _topmask
SCR = "/tmp/claude-0/-home-claude/f1f18657-757c-5c4f-bbc6-ff8cd13b4471/scratchpad/v45"
FT = "/home/claude/footage/imran/"
A, B = FT + "01.mp4", FT + "02.mp4"
MUSIC = "/home/claude/tpd_video/audio/Undaunted.mp3"
FONTS = "/home/claude/tpd_video/fonts/"
_fe = {}
def AN(s):
    if s not in _fe: _fe[s] = ImageFont.truetype(FONTS + "Anton-Regular.ttf", s)
    return _fe[s]
M = 70; TB = (12, 14, 20)
KICK = "IMRAN KHAN · BUSHRA BIBI · IHC"
CRED = "Video: PTI on X"; LBL = "PTI lawyers outside Islamabad High Court, 9 Dec"
# key: (file, crop w:h:x:y, source start s, duration) -- every range distinct and non-overlapping
SHOTS = {"a_wide": (A, (832, 340, 0, 0), 6.0), "b_tight": (B, (480, 338, 220, 10), 60.0), "a_tight": (A, (480, 330, 180, 0), 138.0),
         "b_wide": (B, (832, 364, 0, 0), 200.0), "a_med": (A, (640, 340, 150, 0), 165.0)}
_s = {}
def src(key):
    if key not in _s:
        p, (cw, ch, cx, cy), _ = SHOTS[key]; _s[key] = Src(p, crop=f"{cw}:{ch}:{cx}:{cy}", ph=int(round(W * ch / cw / 2)) * 2)
    return _s[key]
_bl = {}
def blurbg(im, a=.84):
    if "b" not in _bl:
        p = os.path.join(SCR, "bg.png")
        if not os.path.exists(p): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "100", "-i", A, "-frames:v", "1", "-vf", "crop=272:340:280:0,scale=135:169,gblur=sigma=3,scale=1080:1350", p], check=True)
        _bl["b"] = Image.open(p).convert("RGB")
    im.paste(_bl["b"], (0, 0)); im.paste(BGI, (0, 0), Image.new("L", (W, H), int(255 * a)))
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
def foot(im, key, t, D, label=True):
    """Blurred live backdrop + sharp panel with a slow push-in; credit on every shot, place/date label."""
    s = src(key); st = SHOTS[key][2] + t
    y = stage(im, s, st, CRED, zoom=1.0 + .07 * t / D)
    if label:
        d = ImageDraw.Draw(im); f = TX(21, "SemiBold"); w_ = tw(f, LBL)
        d.rectangle([0, y - 34, w_ + 26, y], fill=(0, 0, 0)); d.rectangle([0, y - 34, 5, y], fill=GOLD); d.text((15, y - 29), LBL, font=f, fill=(228, 226, 220))
    return y

def s1(im, t, D):
    y = foot(im, "a_wide", t, D); d = ImageDraw.Draw(im); f = HX(96)
    y = rl(d, y + 56, wl(f, "Court orders a fresh *medical exam* for *Bushra Bibi*"), f, t, -.4, step=.08, dur=.5, lh=106)
    bar(d, M, y + 22, t, .3, w=200, h=8)
    rl(d, y + 56, ["Islamabad High Court, Wednesday 9 December"], TX(42, "Bold"), t, .5, col=SOFT)
    top(im)
def s2(im, t, D):
    y = foot(im, "b_tight", t, D); d = ImageDraw.Draw(im); f = HX(60)
    y = rl(d, y + 34, wl(f, "*Five more specialists* join her medical board"), f, t, .15, lh=70) + 24
    x = M; fc = TX(34, "Bold")
    for i, s_ in enumerate(["Eye specialist", "Neurologist", "Gynaecologist"]):
        s0 = 1.0 + i * .35; k = back(seg(t, s0, s0 + .45)); a = ease(seg(t, s0, s0 + .3)); w_ = tw(fc, s_) + 40
        if a > 0:
            cx, cy = x + w_ / 2, y + 30; hw, hh = w_ / 2 * max(k, .01), 30 * max(k, .01)
            d.rounded_rectangle([cx - hw, cy - hh, cx + hw, cy + hh], radius=int(min(28, hh)), fill=mix(a, GOLD, TB))
            if k > .7: d.text((x + 20, y + 9), s_, font=fc, fill=BG)
        x += w_ + 16
    top(im)
def node(d, cx, cy, r, a, label, f, below=True):
    rr = int(r * back(a)) if a > 0 else 0
    if rr > 0: d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=GOLD); d.ellipse([cx - rr + 9, cy - rr + 9, cx + rr - 9, cy + rr - 9], fill=TB)
    if a > .3:
        w_ = tw(f, label); d.text((cx - w_ / 2, cy + r + 18 if below else cy - r - 64), label, font=f, fill=mix(ease((a - .3) / .7), INK, TB))
def s3(im, t, D):
    blurbg(im); d = ImageDraw.Draw(im); f = HX(80)
    y = rl(d, 260, wl(f, "The board must examine her inside *Adiala Jail*"), f, t, .1, lh=94) + 24
    bar(d, M, y, t, .5, w=220, h=8)
    rl(d, y + 40, wl(TX(56, "Bold"), "and send its report to the court"), TX(56, "Bold"), t, 1.0, col=SOFT)
    # path motif: Adiala Jail -> IHC, a report travelling along the line
    y0 = 980; x0, x1 = 200, W - 200; fl = TX(40, "Bold")
    node(d, x0, y0, 46, seg(t, 1.6, 2.1), "Adiala Jail", fl)
    p = ease(seg(t, 2.1, 4.6)); xe = x0 + 46 + (x1 - 46 - x0 - 46) * p
    for xx in range(x0 + 46, int(xe), 30): d.rectangle([xx, y0 - 3, min(xx + 16, xe), y0 + 3], fill=GOLD)
    node(d, x1, y0, 46, seg(t, 4.4, 4.9), "IHC", fl)
    if 2.1 < t:
        dx = xe if t < 4.6 else x1; dy = y0 - 120 - int(10 * math.sin(t * 5)) if t < 4.6 else y0 - 120
        a = min(ease(seg(t, 2.1, 2.4)), 1.0); col = mix(a, INK, TB)
        d.rounded_rectangle([dx - 32, dy - 40, dx + 32, dy + 40], radius=6, fill=col)
        for k in range(4): d.rectangle([dx - 20, dy - 24 + k * 15, dx + (20 if k < 3 else 4), dy - 18 + k * 15], fill=mix(a, TB, INK))
        d.polygon([(dx - 12, dy + 52), (dx + 12, dy + 52), (dx, dy + 66)], fill=mix(a, GOLD, TB))
    if t > 4.9:
        k = ease(seg(t, 4.9, 5.4)); fz = TX(30, "Bold"); s_ = "REPORT"; w_ = tw(fz, s_) + 28
        d.rounded_rectangle([x1 - w_ / 2, y0 + 140, x1 + w_ / 2, y0 + 186], radius=8, fill=mix(k, GOLD, TB)); d.text((x1 - w_ / 2 + 14, y0 + 147), s_, font=fz, fill=mix(k, BG, GOLD))
    top(im)
def s4(im, t, D):
    y = foot(im, "a_tight", t, D); d = ImageDraw.Draw(im)
    y = rl(d, y + 30, ["Why: her *eyesight*"], HX(72), t, .15, lh=82) + 18
    f = TX(42, "Bold"); rl(d, y, wl(f, "She had asked to be moved to a specialist hospital, saying her eyesight had deteriorated"), f, t, .8, lh=54, col=SOFT)
    top(im)
ROWS = [("21 Nov", "A medical board examines her in jail"), ("4 Dec", "Its report: she refused the proposed eye surgery"), ("9 Dec", "Court orders a fresh, wider exam")]
def s5(im, t, D):
    blurbg(im); d = ImageDraw.Draw(im)
    y = 250; xl = M + 22; fd = AN(88); ft = TX(52, "Bold")
    ln = ease(seg(t, .3, 4.4)); d.rectangle([xl - 3, y + 44, xl + 3, y + 44 + int(700 * ln)], fill=(70, 78, 96))
    for i, (dt, s_) in enumerate(ROWS):
        s0 = .3 + i * 1.6; k = ease(seg(t, s0, s0 + .5)); yy = y + i * 330
        if k > 0:
            r = int(16 * back(seg(t, s0, s0 + .45))); last = i == 2
            d.ellipse([xl - r, yy + 52 - r, xl + r, yy + 52 + r], fill=GOLD if last else INK)
            draw_rich(d, xl + 50 + int(50 * (1 - k)), yy, dt, fd, GOLD if last else INK, GOLD, k, TB)
            for j, l_ in enumerate(wl(ft, s_, W - xl - 50 - M)): draw_rich(d, xl + 50 + int(50 * (1 - k)), yy + 118 + j * 64, l_, ft, INK if last else SOFT, GOLD, k, TB)
    top(im)
def s6(im, t, D):
    y = foot(im, "b_wide", t, D); d = ImageDraw.Draw(im); f = HX(62)
    y = rl(d, y + 40, wl(f, "The order came in the hearing of *Imran Khan* and *Bushra Bibi*’s appeals"), f, t, .15, lh=72) + 20
    f2 = TX(42, "Bold"); rl(d, y, wl(f2, "against their convictions in the *£190 million Al-Qadir Trust* case"), f2, t, 1.2, lh=54, col=SOFT)
    top(im)
def s7(im, t, D):
    y = foot(im, "a_med", t, D); d = ImageDraw.Draw(im); f = HX(88)
    rl(d, y + 70, wl(f, "Bench headed by IHC Chief Justice *Sarfraz Dogar*"), f, t, .2, lh=102)
    top(im)
def s8(im, t, D):
    blurbg(im); d = ImageDraw.Draw(im)
    rl(d, 330, ["WHAT NEXT"], AN(150), t, .1, col=GOLD); bar(d, M, 530, t, .4, w=280, h=10)
    f = HX(76); y = rl(d, 600, wl(f, "The board reports back to the court."), f, t, .7, lh=90) + 40
    rl(d, y, wl(f, "No date yet for the *next hearing*."), f, t, 1.6, lh=90)
    top(im)
def s9(im, t, D):
    d = ImageDraw.Draw(im); c = ease(seg(t, .1, .7)); lg = LOGO_IM.resize((190, 190), Image.LANCZOS); y = 480 + int(30 * (1 - c))
    im.paste(fadeimg(lg, c), ((W - 190) // 2, y), fadeimg(lg, c)); f = HX(62); s_ = "thepakistandaily.com"
    d.text(((W - tw(f, s_)) // 2, y + 240), s_, font=f, fill=mix(ease(seg(t, .3, .9)), INK))
SCENES = [("s1", 7.0, s1), ("s2", 7.0, s2), ("s3", 7.5, s3), ("s4", 7.5, s4), ("s5", 7.5, s5), ("s6", 7.5, s6),
          ("s7", 7.5, s7), ("s8", 5.5, s8), ("end", 2.4, s9)]
SH = Show(SCENES)
FOOT = {"s1": "a_wide", "s2": "b_tight", "s4": "a_tight", "s6": "b_wide", "s7": "a_med"}
AMB = [(SHOTS[k][0], SHOTS[k][2], SHOTS[k][2] + dict((n, D) for n, D, _ in SCENES)[s], SH.start(s)) for s, k in FOOT.items()]

def cover(path):
    im = Image.new("RGB", (W, H), BG)
    fr = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", "141", "-i", A, "-frames:v", "1", "-vf", "crop=520:340:170:0,scale=1144:748:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    ph = Image.frombytes("RGB", (1144, 748), fr); mk = Image.fromarray(np.clip(np.r_[np.full(548, 255.), np.linspace(255, 0, 200)], 0, 255).astype(np.uint8)[:, None].repeat(1144, 1), "L")
    im.paste(ph, (-32, 0), mk); im.paste(BGI, (0, 0), vgrad(H, .0, .55, 2.0))
    im.paste(BLACK, (0, 0), _topmask); d = ImageDraw.Draw(im)
    im.paste(LOGO_IM.resize((64, 64), Image.LANCZOS), (M, 44)); d.text((M + 80, 56), "THE PAKISTAN DAILY", font=HX(34), fill=INK)
    f = AN(118); ls = wl(f, "COURT ORDERS FRESH *MEDICAL EXAM* FOR *BUSHRA BIBI*"); y = H - 110 - len(ls) * 126
    fk = TX(34, "Bold"); s_ = "ISLAMABAD HIGH COURT"; kw = tw(fk, s_) + 32
    d.rounded_rectangle([M, y - 80, M + kw, y - 26], radius=8, fill=GOLD); d.text((M + 16, y - 74), s_, font=fk, fill=BG)
    for ln in ls: draw_rich(d, M, y, ln, f, INK, GOLD); y += 126
    d.text((M, H - 66), CRED, font=TX(26, "SemiBold"), fill=SOFT)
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
    DUR = SH.DUR + .6; ins = ["-i", silent, "-i", MUSIC]
    for p_, *_ in AMB: ins += ["-i", p_]
    fc = [f"[1:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,volume=0.42,afade=t=out:st={DUR - 2.0}:d=2.0[m]"]
    for i, (p_, b0, b1, a) in enumerate(AMB):
        fc.append(f"[{2 + i}:a]atrim={b0}:{b1},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,dynaudnorm,volume=0.35,afade=t=in:d=0.06,afade=t=out:st={b1 - b0 - .25:.2f}:d=0.25,adelay={int(a * 1000)}:all=1[b{i}]")
    fc.append("[m]" + "".join(f"[b{i}]" for i in range(len(AMB))) + f"amix=inputs={len(AMB) + 1}:duration=first:normalize=0,atrim=0:{DUR},loudnorm=I=-15:TP=-1.5,aresample=44100:first_pts=0[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", f"{DUR}", "-movflags", "+faststart", out], check=True)
    print("done", round(DUR, 2), "thumbnailOffset_ms", int((SH.DUR + .3) * 1000))

if __name__ == "__main__":
    os.makedirs(SCR, exist_ok=True)
    if sys.argv[1] == "stills": SH.stills(SCR, list(map(float, sys.argv[2:]))); sys.exit()
    if sys.argv[1] == "cover": cover(sys.argv[2]); sys.exit()
    if sys.argv[1] == "story": story(sys.argv[2], sys.argv[3]); sys.exit()
    render(sys.argv[2], sys.argv[3])
