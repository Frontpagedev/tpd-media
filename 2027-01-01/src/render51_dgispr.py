"""TPD: DG ISPR warns Afghan Taliban of retribution. 4:5 1080x1350, no VO. Usage: render51_dgispr.py out.mp4 cover.png story.png"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from render2 import clamp, ease, seg, tw, wrap, LOGO_IM, fadeimg

HERE = os.path.dirname(os.path.abspath(__file__)); SRC = "/home/claude/foot"; SCR = "/tmp/claude-0/dg"
FPS = 30; W, H = 1080, 1350; TOP = 24; Y0 = 100
BG = (10, 14, 20); BG2 = (20, 30, 44); INK = (244, 246, 250); SOFT = (176, 186, 204); DIM = (92, 104, 128)
ACC = (0, 170, 110); GOLD = (232, 190, 96); RED = (225, 60, 60)
ID = "/usr/share/fonts/opentype/inter/"; _f = {}
def F(n, s):
    if (n, s) not in _f: _f[(n, s)] = ImageFont.truetype(ID + n, s)
    return _f[(n, s)]
HK = lambda s: F("InterDisplay-Black.otf", s); HX = lambda s: F("InterDisplay-ExtraBold.otf", s)
TX = lambda s, w="Medium": F(f"Inter-{w}.otf", s)
LORA = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf", s)
def mix(a, c, bg=BG): return tuple(int(bg[j] + (c[j] - bg[j]) * clamp(a)) for j in range(3))

_g = np.linspace(0, 1, H)[:, None, None]
BGIMG = Image.fromarray((np.array(BG) * (1 - _g) + np.array(BG2) * _g).repeat(W, 1).astype(np.uint8))
rng = np.random.default_rng(51); PART = rng.random((110, 4))
def background(t):
    im = BGIMG.copy(); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for x, y, sp, sz in PART:
        px = (x * W + t * (6 + sp * 16)) % W; py = (y * H + math.sin(t * .4 + x * 9) * 30) % H; r = 1.5 + sz * 3.5
        d.ellipse([px - r, py - r, px + r, py + r], fill=(170, 190, 210, int(8 + sp * 18)))
    im.paste(lay, (0, 0), lay); return im

class Seg:
    """Pre-decoded clip segment: src a..b stretched to D seconds, scaled to w x h."""
    def __init__(self, path, crop, a, b, D, w, h):
        self.w, self.h = w, h; sp = (b - a) / D
        vf = (f"crop={crop}," if crop else "") + f"scale={w}:{h}:flags=lanczos,setpts=PTS/{sp:.5f},fps={FPS}"
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", path, "-vf", vf,
                              "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, check=True).stdout
        n = len(raw) // (w * h * 3); self.fr = np.frombuffer(raw[:n * w * h * 3], np.uint8).reshape(n, h, w, 3)
    def frame(self, t, z=1.0):
        im = Image.fromarray(self.fr[min(len(self.fr) - 1, int(t * FPS))])
        if z > 1.001:
            cw, ch = self.w / z, self.h / z; x0, y0 = (self.w - cw) / 2, (self.h - ch) / 2
            im = im.resize((self.w, self.h), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
        return im

def chrome(im):
    d = ImageDraw.Draw(im); im.paste(LOGO_IM.resize((50, 50), Image.LANCZOS), (40, TOP))
    d.text((104, TOP + 7), "THE PAKISTAN DAILY", font=HX(28), fill=INK)
def caption(img, text):
    d = ImageDraw.Draw(img); f = TX(20, "SemiBold"); w_ = tw(f, text) + 26
    d.rectangle([img.width - w_, img.height - 34, img.width, img.height], fill=(0, 0, 0)); d.text((img.width - w_ + 13, img.height - 29), text, font=f, fill=(225, 220, 214))
def rise(d, x, y, text, font, t, start=0, col=INK, maxw=W - 80, lh=None):
    ls = wrap(font, text, maxw); lh = lh or int(font.size * 1.18)
    for i, ln in enumerate(ls):
        a = 1 if start is None else ease(seg(t, start + i * .1, start + i * .1 + .5))
        if a > 0: d.text((x, y + i * lh + int(16 * (1 - a))), ln, font=font, fill=mix(a, col))
    return y + len(ls) * lh
def kick(d, y, s, t, col=ACC, st=0):
    a = ease(seg(t, st, st + .4)); f = TX(26, "Bold"); w_ = int((tw(f, s) + 28) * a)
    if w_ > 4: d.rounded_rectangle([40, y, 40 + w_, y + 42], radius=8, fill=col)
    if a > .6: d.text((54, y + 7), s, font=f, fill=BG if col != RED else INK)
    return y + 62
def footage(im, seg_, t, D, y, cap=None, z0=1.0, z1=1.07):
    v = seg_.frame(t, z0 + (z1 - z0) * t / D)
    if cap: caption(v, cap)
    im.paste(v, (0, y)); return y + v.height

TAR = os.path.join(SRC, "tarar.mp4")
CR_TAR = "Video: @TararAttaullah on X, 8 Dec"
class Still:
    """Ken Burns still: zoom z0->z1, pan from (px0,py0) to (px1,py1) in 0..1 of slack."""
    def __init__(self, path, w, h, z0, z1, p0=(.5, .5), p1=(.5, .5)):
        self.im = Image.open(os.path.join(SRC, path)).convert("RGB"); self.w, self.h = w, h
        self.z0, self.z1, self.p0, self.p1 = z0, z1, p0, p1
        iw, ih = self.im.size; r = w / h
        if iw / ih > r: self.bw, self.bh = ih * r, ih
        else: self.bw, self.bh = iw, iw / r
    def frame(self, t, D):
        u = ease(t / D) * .35 + (t / D) * .65; z = self.z0 + (self.z1 - self.z0) * u
        cw, ch = self.bw / z, self.bh / z; iw, ih = self.im.size
        px = self.p0[0] + (self.p1[0] - self.p0[0]) * u; py = self.p0[1] + (self.p1[1] - self.p0[1]) * u
        x0 = (iw - cw) * px; y0 = (ih - ch) * py
        return self.im.resize((self.w, self.h), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))

S = {}
def build():
    S["A"] = Seg(TAR, None, 0.0, 7.5, 7.5, 1080, 606)
    S["B"] = Seg(TAR, None, 7.5, 15.2, 7.5, 1080, 606)
    S["trib"] = Still("trib_dg_big.png", 1080, 810, 1.02, 1.16, (.5, .4), (.5, .3))
    S["dawn"] = Still("dawn_dg.png", 1080, 648, 1.12, 1.12, (.0, .5), (1.0, .5))
    S["p24"] = Still("24_dg.png", 1080, 810, 1.0, 1.14, (.5, .5), (.5, .3))
TAR_BITES = [(0.0, 7.5, 0.0), (7.5, 15.0, 37.5)]  # src a, b, at

def still(im, key, t, D, y, cap):
    v = S[key].frame(t, D); caption(v, cap); im.paste(v, (0, y)); return y + v.height

def s1(im, t, D):  # key quote on frame one (no animation delay)
    d = ImageDraw.Draw(im); y = Y0 + 4
    f = TX(26, "Bold"); lab = "PAKISTAN ARMY TO THE AFGHAN TALIBAN"
    d.rounded_rectangle([40, y, 40 + tw(f, lab) + 28, y + 42], radius=8, fill=RED); d.text((54, y + 7), lab, font=f, fill=INK)
    y += 66
    y = rise(d, 40, y, "“Don’t send them to us. There will be retribution.”", HX(80), t, None, INK, lh=92) + 20
    footage(im, S["A"], t, D, max(y, 470), CR_TAR, 1.0, 1.08); chrome(im)

def s2(im, t, D):
    y = still(im, "trib", t, D, Y0, "Screengrab: The Correspondent via Express Tribune") + 34; d = ImageDraw.Draw(im)
    a = ease(seg(t, .1, .6)); d.rectangle([40, y, 40 + int(10 * a), y + 118], fill=ACC)
    rise(d, 66, y - 4, "Lt Gen Ahmed Sharif Chaudhry", HX(54), t, .1)
    rise(d, 66, y + 64, "Director General, ISPR", TX(40, "SemiBold"), t, .3, GOLD)
    rise(d, 40, y + 150, "Interview with The Correspondent, released Friday 1 Jan", TX(36, "Medium"), t, .7, SOFT)
    chrome(im)

def s3(im, t, D):
    d = ImageDraw.Draw(im); a = ease(seg(t, 0, .6))
    d.text((30, 140 - int(40 * (1 - a))), "“", font=HK(420), fill=mix(a * .9, GOLD))
    f = HX(84); words = "“Don’t harbour these terrorists and don’t send them to us.”".split(" ")
    x, y, lh = 40, 520, 100
    for i, w_ in enumerate(words):
        wd = tw(f, w_ + " ")
        if x + tw(f, w_) > W - 40: x, y = 40, y + lh
        b = ease(seg(t, .3 + i * .22, .7 + i * .22))
        if b > 0: d.text((x, y + int(20 * (1 - b))), w_, font=f, fill=mix(b, INK))
        x += wd
    c = ease(seg(t, .3 + len(words) * .22, .8 + len(words) * .22)); y += lh + 50
    d.rectangle([40, y, 40 + int(80 * c), y + 6], fill=GOLD)
    d.text((40, y + 24), "— DG ISPR, 1 Jan 2027", font=TX(40, "SemiBold"), fill=mix(c, SOFT))
    chrome(im)

def s4(im, t, D):
    y = still(im, "dawn", t, D, Y0, "Screengrab: The Correspondent via Dawn") + 30; d = ImageDraw.Draw(im)
    y = kick(d, y, "ON THE AFGHAN TALIBAN", t, GOLD)
    rise(d, 40, y, "“We have got nothing against you … you just need to control them.”", LORA(76), t, .2, INK, lh=90)
    chrome(im)

def s5(im, t, D):
    d = ImageDraw.Draw(im); b = ease(seg(t, .2, 2.2)); n = int(round(24 * b))
    f = HK(300); s = f"{n}" + ("+" if b > .99 else ""); sw = tw(f, "24+")
    d.text((W // 2 - sw // 2, 170), s, font=f, fill=mix(min(1, b * 4), GOLD))
    c = ease(seg(t, 1.6, 2.4)); d.rectangle([W // 2 - int(120 * c), 540, W // 2 + int(120 * c), 548], fill=GOLD)
    y = 590; fT = HX(54)
    for i, ln in enumerate(wrap(fT, "terrorist organisations harboured in Afghanistan, according to the UN and the international community", W - 120)):
        a = ease(seg(t, 2.0 + i * .12, 2.5 + i * .12)); d.text((W // 2 - tw(fT, ln) // 2, y + int(16 * (1 - a))), ln, font=fT, fill=mix(a, INK)); y += 66
    y += 50; fS = TX(40, "SemiBold"); e = ease(seg(t, 3.6, 4.2)); s2_ = "A violation of the Doha agreement, he said"
    for ln in wrap(fS, s2_, W - 120):
        d.text((W // 2 - tw(fS, ln) // 2, y), ln, font=fS, fill=mix(e, ACC)); y += 52
    chrome(im)

def s6(im, t, D):
    d = ImageDraw.Draw(im); y = kick(d, Y0, "NIGHT OF 7/8 DECEMBER", t, RED)
    y = rise(d, 40, y, "Pakistan struck what it called a ‘terrorist planning and facilitation complex’ in Nimroz, Afghanistan", HX(56), t, .2, INK, lh=66) + 24
    footage(im, S["B"], t, D, max(y, 470), CR_TAR, 1.0, 1.06); chrome(im)

def s7(im, t, D):
    d = ImageDraw.Draw(im); cw = 480
    cols = [(40, GOLD, "PAKISTAN", "‘more than three dozen’ terrorists killed", "— Information Minister Attaullah Tarar", -1, .1),
            (W - 40 - cw, RED, "KABUL", "3 of its security personnel killed", "— Afghan officials", 1, .9)]
    for x, col, hd, body, src, dr, st in cols:
        a = ease(seg(t, st, st + .7)); x = x + int(dr * 80 * (1 - a)); y0 = 300
        if a <= 0: continue
        d.rounded_rectangle([x, y0, x + cw, y0 + 700], radius=22, fill=mix(a, (24, 32, 46)), outline=mix(a, col), width=3)
        d.rectangle([x + 30, y0 + 40, x + 30 + int(90 * a), y0 + 48], fill=col)
        d.text((x + 30, y0 + 74), hd, font=HK(64), fill=mix(a, col)); y = y0 + 180
        for ln in wrap(HX(60), body, cw - 60): d.text((x + 30, y), ln, font=HX(60), fill=mix(a, INK)); y += 72
        y += 30
        for ln in wrap(TX(36, "SemiBold"), src, cw - 60): d.text((x + 30, y), ln, font=TX(36, "SemiBold"), fill=mix(a, SOFT)); y += 46
    chrome(im)

def s8(im, t, D):
    y = still(im, "p24", t, D, Y0, "File photo: 24 News") + 34; d = ImageDraw.Draw(im)
    rise(d, 40, y, "“We are showing our teeth, but in a very calibrated manner.”", LORA(76), t, .2, INK, lh=90)
    chrome(im)

def s_end(im, t, D):
    d = ImageDraw.Draw(im); c = ease(seg(t, 0, .6)); lg = LOGO_IM.resize((220, 220), Image.LANCZOS)
    im.paste(fadeimg(lg, c), (W // 2 - 110, 430 - int(30 * (1 - c))))
    f = HX(56); s = "thepakistandaily.com"; d.text((W // 2 - tw(f, s) // 2, 700), s, font=f, fill=mix(c, INK))
    d.rectangle([W // 2 - int(80 * c), 800, W // 2 + int(80 * c), 806], fill=ACC); chrome(im)

SCENES = [("A", 7.5, s1), ("trib", 7.5, s2), ("quote", 7.5, s3), ("dawn", 7.5, s4), ("count", 7.5, s5),
          ("B", 7.5, s6), ("split", 7.5, s7), ("p24", 7.5, s8), ("end", 3.5, s_end)]
STARTS = np.cumsum([0] + [D for _, D, _ in SCENES]).tolist(); TR = .2; COVER_D = .6

def cover_canvas(h):
    im = Image.new("RGB", (W, h), BG); src = Image.open(os.path.join(SRC, "trib_dg_big.png")).convert("RGB")
    bh = int(h * .72); r = W / bh; iw, ih = src.size
    bw_, bh_ = (ih * r, ih) if iw / ih > r else (iw, iw / r)
    x0 = (iw - bw_) / 2; y0 = (ih - bh_) * .35
    im.paste(src.resize((W, bh), Image.LANCZOS, box=(x0, y0, x0 + bw_, y0 + bh_)), (0, 0))
    g = np.linspace(0, 1, h)[:, None]; a = np.clip((g - .35) / .35, 0, 1) * .95
    arr = np.array(im).astype(float); arr = arr * (1 - a[..., None]) + np.array(BG) * a[..., None]
    return Image.fromarray(arr.astype(np.uint8))
def cover_text(im, y, big=110):
    d = ImageDraw.Draw(im)
    y = kick(d, y, "DG ISPR", 9, RED)
    y = rise(d, 40, y, "“There will be retribution”", HK(big), 9, None, INK, lh=int(big * 1.1)) + 14
    rise(d, 40, y, "DG ISPR warns the Afghan Taliban", HX(54), 9, None, GOLD)
def make_cover():
    im = cover_canvas(H); d = ImageDraw.Draw(im); d.rectangle([0, 0, W, 100], fill=BG)
    cover_text(im, 820); caption(im, "Screengrab: The Correspondent via Express Tribune"); chrome(im); return im
def make_story():
    im = cover_canvas(1920); d = ImageDraw.Draw(im); d.rectangle([0, 0, W, 240], fill=BG)
    im.paste(LOGO_IM.resize((90, 90), Image.LANCZOS), (60, 110)); d.text((168, 130), "THE PAKISTAN DAILY", font=HX(44), fill=INK)
    cover_text(im, 1180, 120)
    f = HX(44); s = "thepakistandaily.com"; d.text((540 - tw(f, s) // 2, 1640), s, font=f, fill=SOFT)
    f2 = TX(24, "SemiBold"); c = "Screengrab: The Correspondent via Express Tribune"; w_ = tw(f2, c) + 26
    d.rectangle([W - 40 - w_, 1100 - 44, W - 40, 1100 - 6], fill=(0, 0, 0)); d.text((W - 40 - w_ + 13, 1100 - 39), c, font=f2, fill=(225, 220, 214))
    return im

def render(out, cover_png, story_png):
    build(); os.makedirs(SCR, exist_ok=True)
    cov = make_cover(); cov.save(cover_png); make_story().save(story_png)
    silent = os.path.join(SCR, "silent.mp4")
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-r", str(FPS), silent], stdin=subprocess.PIPE)
    prev = None
    for i, (n, D, fn) in enumerate(SCENES):
        for k in range(int(round(D * FPS))):
            tl = k / FPS; im = background(STARTS[i] + tl); fn(im, tl, D)
            if prev is not None and tl < TR: im = Image.blend(prev, im, ease(tl / TR))
            pr.stdin.write(im.tobytes()); last = im
        prev = last
    for k in range(int(round(COVER_D * FPS))): pr.stdin.write(cov.tobytes())
    pr.stdin.close(); assert pr.wait() == 0
    DUR = STARTS[-1] + COVER_D
    ins = ["-i", silent, "-i", os.path.join(HERE, "..", "audio/DarkTimes.mp3")] + sum([["-i", TAR] for _ in TAR_BITES], [])
    fc = [f"[1:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,volume=0.30,afade=t=out:st={DUR - 1.2}:d=1.2,asetpts=N/SR/TB[m]"]
    for i, (a, b, at) in enumerate(TAR_BITES):
        fc.append(f"[{2 + i}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,volume=0.8,afade=t=out:st={b - a - .3:.2f}:d=0.3,adelay={int(at * 1000)}:all=1,asetpts=N/SR/TB[b{i}]")
    fc.append("".join(f"[b{i}]" for i in range(len(TAR_BITES))) + f"[m]amix=inputs={len(TAR_BITES) + 1}:duration=longest:normalize=0,atrim=0:{DUR},loudnorm=I=-15:TP=-1.5[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", f"{DUR}", "-movflags", "+faststart", out], check=True)
    print("done", DUR, "starts", STARTS, "thumbnailOffset_ms", int(round(STARTS[-1] * 1000)))

if __name__ == "__main__":
    if sys.argv[1] == "stills":
        build(); make_cover().save(f"{SCR}/cover_test.png"); make_story().save(f"{SCR}/story_test.png")
        for s in map(float, sys.argv[2:]):
            i = max(j for j in range(len(SCENES)) if STARTS[j] <= s); im = background(s); SCENES[i][2](im, s - STARTS[i], SCENES[i][1]); im.save(f"{SCR}/st_{s:05.1f}.png")
        sys.exit()
    render(*sys.argv[1:4])
