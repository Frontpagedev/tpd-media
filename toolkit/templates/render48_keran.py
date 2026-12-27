"""TPD: Keran boulder kills two tourist brothers (no VO, natural sound + bed). Adapted from templates/render25.py.
Usage: render48_keran.py x out.mp4 | render48_keran.py x stills t... | render48_keran.py x covers cover.png story.png"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from render2 import clamp, ease, seg, tw, wrap, LOGO_IM, fadeimg

HERE = os.path.dirname(os.path.abspath(__file__))
SCR = "/tmp/claude-0/-home-claude/3a4c33c3-13a4-5704-b3d6-d452c75677c5/scratchpad/keran"
FPS = 30
BG = (10, 14, 20); BG2 = (20, 30, 44); INK = (246, 247, 250); SOFT = (190, 198, 214); DIM = (120, 130, 150)
ACC = (0, 170, 110); GOLD = (232, 190, 96); RED = (220, 40, 40); CYAN = (80, 190, 230)
ID = "/usr/share/fonts/opentype/inter/"
_f = {}
def F(n, s):
    k = (n, s)
    if k not in _f: _f[k] = ImageFont.truetype(ID + n, s)
    return _f[k]
HK = lambda s: F("InterDisplay-Black.otf", s); HX = lambda s: F("InterDisplay-ExtraBold.otf", s)
TX = lambda s, w="Medium": F(f"Inter-{w}.otf", s)
def mix(a, c, bg=BG): return tuple(int(bg[j] + (c[j] - bg[j]) * clamp(a)) for j in range(3))

MODE = sys.argv[1] if len(sys.argv) > 1 else "x"; R = MODE == "reel"
W, H = (1080, 1920) if R else (1080, 1350)
M = 48  # safe side margin

A = "/home/claude/ev/stonehitcar.mp4"; B = "/home/claude/ev/leepa_pj.mp4"
C = "/home/claude/tpd-media/2026-12-27/sharda-bridge-24news-L.jpg"  # -full.png is a 2-up composite; use the left photo
CR_A = "Video: Express News"; CR_B = "Video: @PakistanJannatt on X"; CR_C = "Photo: 24 News"

class Clip:
    """Sequential ffmpeg reader at native size; freezes on last good frame if the source runs out."""
    def __init__(self, path):
        self.path = path; self.p = None; self.next = None; self.last = None
        w, h = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                                        "-of", "csv=p=0", path]).decode().strip().split(",")[:2]
        self.w, self.h = int(w), int(h)
    def frame(self, st):
        idx = round(st * FPS)
        if self.p is None or self.next != idx:
            if self.p: self.p.kill()
            self.p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-ss", f"{idx / FPS:.3f}", "-i", self.path, "-vf", f"fps={FPS}",
                                       "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL); self.next = idx
        n = self.w * self.h * 3; b = self.p.stdout.read(n); self.next += 1
        if len(b) == n: self.last = Image.frombytes("RGB", (self.w, self.h), b)
        return self.last if self.last is not None else Image.new("RGB", (self.w, self.h), BG)
CA = Clip(A); CB = Clip(B); IMC = Image.open(C).convert("RGB")

def blurbg(src):
    sm = src.resize((max(1, W // 10), max(1, H // 10)), Image.BILINEAR, box=_coverbox(src))
    sm = sm.filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BILINEAR)
    return Image.blend(sm, Image.new("RGB", (W, H), (0, 0, 0)), .55)
def _coverbox(im):
    s = max(W / im.width, H / im.height); cw, ch = W / s, H / s
    return ((im.width - cw) / 2, (im.height - ch) / 2, (im.width + cw) / 2, (im.height + ch) / 2)

def plate(src, z=1.0, anchor=(.15, .88)):
    """Picture fitted whole inside the frame (contain) over a blurred, darkened copy; push-in z scales about `anchor`
    (default keeps the bottom-left watermark of A in view)."""
    im = blurbg(src); s0 = min(W / src.width, H / src.height); s = s0 * z
    pw, ph = int(round(src.width * s)), int(round(src.height * s))
    bx, by = (W - src.width * s0) / 2, (H - src.height * s0) / 2  # base position at z=1
    ax, ay = bx + anchor[0] * src.width * s0, by + anchor[1] * src.height * s0
    x, y = int(round(ax - anchor[0] * pw)), int(round(ay - anchor[1] * ph))
    im.paste(src.resize((pw, ph), Image.BILINEAR), (x, y)); return im

def brand(im):
    d = ImageDraw.Draw(im); y = 30
    im.paste(LOGO_IM.resize((46, 46), Image.LANCZOS), (M, y)); d.text((M + 58, y + 8), "THE PAKISTAN DAILY", font=HX(26), fill=INK)
def credit(im, text, y1=None):
    d = ImageDraw.Draw(im); f = TX(22, "SemiBold"); w_ = tw(f, text) + 28
    x1 = W - M; y1 = y1 or H - 40
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([x1 - w_, y1 - 36, x1, y1], radius=8, fill=(0, 0, 0, 170))
    im.paste(lay, (0, 0), lay); d.text((x1 - w_ + 14, y1 - 31), text, font=f, fill=(230, 230, 230))
def headline(im, text, t, kicker=None, start=.0, y=104, size=58, animate=True, kcol=GOLD):
    """Bold headline strip: dark plate + red accent bar; lines slide up/fade in (unless animate=False)."""
    f = HX(size); lh = int(size * 1.16); ls = wrap(f, text, W - 2 * M - 56)
    kf = TX(25, "Bold"); kh = 40 if kicker else 0
    bh = kh + len(ls) * lh + 34
    a0 = 1.0 if not animate else ease(seg(t, start, start + .35))
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rectangle([M, y, M + int((W - 2 * M) * a0), y + bh], fill=(8, 10, 14, 215))
    dl.rectangle([M, y, M + 10, y + int(bh * a0)], fill=RED + (255,))
    im.paste(lay, (0, 0), lay); d = ImageDraw.Draw(im); yy = y + 18
    if kicker:
        b = 1.0 if not animate else ease(seg(t, start + .1, start + .5))
        d.text((M + 32 + int(-30 * (1 - b)), yy), kicker, font=kf, fill=mix(b, kcol, (8, 10, 14))); yy += kh
    for i, ln in enumerate(ls):
        b = 1.0 if not animate else ease(seg(t, start + .15 + i * .1, start + .6 + i * .1))
        d.text((M + 32, yy + i * lh + int(22 * (1 - b))), ln, font=f, fill=mix(b, INK, (8, 10, 14)))
    return y + bh

def footage(clip, src0, cr, text, kicker=None, animate=True, z1=1.06, anchor=(.15, .88)):
    def fn(t, D):
        im = plate(clip.frame(src0 + t), 1.0 + (z1 - 1.0) * t / D, anchor)
        headline(im, text, t, kicker, animate=animate); brand(im); credit(im, cr); return im
    return fn

def background(t):
    g = np.linspace(0, 1, H)[:, None, None]
    return Image.fromarray((np.array(BG) * (1 - g) + np.array(BG2) * g).repeat(W, 1).astype(np.uint8))
BGIMG = background(0)

ITEMS = [("KERAN", "Boulder hits tourists' pickup, 2 killed", RED),
         ("SHARDA", "Bridge falls into Neelum River, all recovered", GOLD),
         ("LEEPA", "Vehicle caught in snow slide, 5 pulled out injured", CYAN)]
def s_list(t, D):
    im = BGIMG.copy(); d = ImageDraw.Draw(im); brand(im)
    # drifting snow
    rng = np.random.default_rng(7)
    for x, y, sp, sz in rng.random((90, 4)):
        px = (x * W + math.sin(t * .6 + y * 8) * 20) % W; py = (y * H + t * (30 + sp * 60)) % H; r = 1.5 + sz * 3
        d.ellipse([px - r, py - r, px + r, py + r], fill=mix(.25 + sp * .3, (220, 230, 240)))
    f = HX(66); y = 170
    for i, ln in enumerate(wrap(f, "A deadly weekend of snow in Azad Kashmir", W - 2 * M)):
        b = ease(seg(t, .15 + i * .1, .65 + i * .1)); d.text((M, y + i * 78 + int(24 * (1 - b))), ln, font=f, fill=mix(b, INK))
    y += 78 * len(wrap(f, "A deadly weekend of snow in Azad Kashmir", W - 2 * M)) + 40
    d.rectangle([M, y, M + int(220 * ease(seg(t, .5, 1.1))), y + 6], fill=RED); y += 60
    gap = 260; x0 = M + 30
    d.line([(x0, y + 20), (x0, y + 20 + 2 * gap * ease(seg(t, 1.0, 4.6)))], fill=(60, 72, 92), width=4)
    for i, (pl, s_, c) in enumerate(ITEMS):
        s0 = 1.0 + i * 1.5; b = ease(seg(t, s0, s0 + .5)); yy = y + i * gap
        r = 16 + (4 * abs(math.sin(t * 3)) if b >= 1 else 0)
        d.ellipse([x0 - r, yy + 20 - r, x0 + r, yy + 20 + r], fill=mix(b, c))
        d.text((x0 + 50 + int(40 * (1 - b)), yy - 2), pl, font=HK(44), fill=mix(b, c))
        fb = TX(40, "Bold")
        for j, ln in enumerate(wrap(fb, s_, W - x0 - 110)[:3]):
            d.text((x0 + 50 + int(40 * (1 - b)), yy + 60 + j * 50), ln, font=fb, fill=mix(b, INK))
    return im

def s_photo(t, D):
    k = t / D; src = IMC; z = 1.0 + .18 * k
    cw, ch = src.width / z, src.height / z; fx, fy = .45 + .1 * k, .5  # slow drift + push-in
    x0 = clamp(fx * src.width - cw / 2, 0, src.width - cw); y0 = clamp(fy * src.height - ch / 2, 0, src.height - ch)
    crop = src.resize((src.width * 2, src.height * 2), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))
    im = blurbg(src); s = W / crop.width; pw, ph = W, int(crop.height * s)
    im.paste(crop.resize((pw, ph), Image.BICUBIC), (0, (H - ph) // 2 + 60))
    headline(im, "Sharda: the iron bridge fell into the Neelum River on Saturday; all who fell were recovered", t, size=52)
    brand(im); credit(im, CR_C); return im

def s_end(t, D):
    im = BGIMG.copy(); d = ImageDraw.Draw(im)
    c = ease(seg(t, .1, .8)); lg = LOGO_IM.resize((300, 300), Image.LANCZOS)
    im.paste(fadeimg(lg, c), ((W - 300) // 2, 380 + int(30 * (1 - c))))
    b = ease(seg(t, .5, 1.2)); f = HX(46); s = "thepakistandaily.com"
    d.text(((W - tw(f, s)) // 2, 760), s, font=f, fill=mix(b, INK))
    d.rectangle([(W - 160) // 2, 840, (W - 160) // 2 + int(160 * ease(seg(t, .8, 1.4))), 846], fill=RED)
    return im

COVER_T = 20.0
def cover_img(w=None, h=None, story=False):
    global W, H
    w0, h0 = W, H
    if w: W, H = w, h
    try:
        src = Clip(A).frame(COVER_T); im = plate(src, 1.0)
        if story:
            brand(im); y = headline(im, "Boulder kills two tourist brothers in Neelum", 0, "KERAN, NEELUM VALLEY, AZAD KASHMIR", animate=False, y=150, size=72)
            d = ImageDraw.Draw(im); f = HX(40); s = "thepakistandaily.com"
            lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([(W - tw(f, s)) // 2 - 30, H - 330, (W + tw(f, s)) // 2 + 30, H - 260], radius=12, fill=(8, 10, 14, 215))
            im.paste(lay, (0, 0), lay); d.text(((W - tw(f, s)) // 2, H - 318), s, font=f, fill=INK)
            credit(im, CR_A, H - 200)  # keep it above IG story bottom UI
        else:
            brand(im); headline(im, "Boulder kills two tourist brothers in Neelum", 0, "KERAN, NEELUM VALLEY, AZAD KASHMIR", animate=False, size=68); credit(im, CR_A)
        return im
    finally: W, H = w0, h0
COVER = None
def s_cover(t, D):
    global COVER
    if COVER is None: COVER = cover_img()
    return COVER

SCENES = [("s1", 8.0, footage(CA, 18.0, CR_A, "Two brothers killed as a boulder crushes tourists' pickup",
                                kicker="KERAN, NEELUM VALLEY, AZAD KASHMIR", animate=False)),
          ("s2", 7.0, footage(CA, 0.0, CR_A, "A large rock fell on a pickup carrying tourists near Keran")),
          ("s3", 7.0, footage(CA, 26.0, CR_A, "Ali Haider and Zeeshan Haider, brothers from Sargodha, were killed")),
          ("s4", 7.0, footage(CA, 34.0, CR_A, "A third man in the vehicle was injured")),
          ("s5", 7.0, footage(CA, 41.0, CR_A, "Snow and slides have shut roads across Neelum Valley")),
          ("list", 7.0, s_list),
          ("leepa", 7.0, footage(CB, 0.0, CR_B, "Leepa Valley: five people pulled out injured from a vehicle hit by a snow slide", anchor=(.5, .5))),
          ("sharda", 7.0, s_photo),
          ("end", 5.0, s_end),
          ("cover", 0.6, s_cover)]
STARTS = np.cumsum([0] + [D for _, D, _ in SCENES]).tolist(); TR = .25; DUR = STARTS[-1]

def gen():
    prev = None
    for i, (n, D, fn) in enumerate(SCENES):
        N = int(round(D * FPS)); last = None
        for k in range(N):
            tl = k / FPS; im = fn(tl, D)
            if prev is not None and tl < TR and n != "cover": im = Image.blend(prev, im, ease(tl / TR))
            last = im; yield im
        prev = last
def at(t):
    for i, (n, D, fn) in enumerate(SCENES):
        if t < STARTS[i + 1] or i == len(SCENES) - 1: return fn(min(t - STARTS[i], D - 1e-3), D)

ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", str(FPS)]
if __name__ == "__main__":
    os.makedirs(SCR, exist_ok=True)
    if sys.argv[2] == "stills":
        for s in map(float, sys.argv[3:]): at(s).save(os.path.join(SCR, f"st_{s:05.1f}.png"))
        sys.exit()
    if sys.argv[2] == "covers":
        cover_img().save(sys.argv[3]); cover_img(1080, 1920, story=True).save(sys.argv[4]); sys.exit()
    out = sys.argv[2]; silent = os.path.join(SCR, f"{MODE}_silent.mp4")
    if not (len(sys.argv) > 3 and sys.argv[3] == "audio-only"):
        pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + ENC + [silent], stdin=subprocess.PIPE)
        for im in gen(): pr.stdin.write(im.tobytes())
        pr.stdin.close(); assert pr.wait() == 0
    # audio: A natural sound (scenes 1-5), B low (scene 7), DarkTimes bed throughout (up in 6, 8, 9, cover)
    XF = .15
    ASEG = [(18.0, 8.0, 0.0), (0.0, 7.0, 8.0), (26.0, 7.0, 15.0), (34.0, 7.0, 22.0), (41.0, 7.0, 29.0)]
    fc = []
    for i, (s0, d0, at_) in enumerate(ASEG):
        fin = f"afade=t=in:d={XF}," if i else ""
        fc.append(f"[2:a]atrim={s0}:{s0 + d0 + XF},asetpts=PTS-STARTPTS,volume=1.0,{fin}afade=t=out:st={d0:.2f}:d={XF},adelay={int(at_ * 1000)}:all=1[a{i}]")
    fc.append(f"[3:a]atrim=0:{7 + XF},asetpts=PTS-STARTPTS,volume=0.35,afade=t=in:d={XF},afade=t=out:st=7:d={XF},adelay=43000:all=1[bb]")
    up = lambda t0: f"clip((t-{t0})/0.6,0,1)"
    g = f"0.22+0.78*{up(35.7)}-0.48*{up(42.7)}+0.48*{up(49.7)}"
    fc.append(f"[1:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,volume='{g}':eval=frame,afade=t=out:st={DUR - 0.7}:d=0.7[m]")
    fc.append("".join(f"[a{i}]" for i in range(len(ASEG))) + f"[bb][m]amix=inputs={len(ASEG) + 2}:duration=longest:normalize=0,atrim=0:{DUR},loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", os.path.join(HERE, "audio/DarkTimes.mp3"), "-i", A, "-i", B,
                    "-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-t", f"{DUR}", "-movflags", "+faststart", out], check=True)
    print("done", DUR)
