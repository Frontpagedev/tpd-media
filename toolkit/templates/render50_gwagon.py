"""TPD: reported G-Wagon wedding gift / Azma Bokhari. 4:5 1080x1350, no VO. Usage: render50_gwagon.py out.mp4 cover.png story.png"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render2 import clamp, ease, seg, tw, wrap, LOGO_IM, fadeimg

HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(HERE, "src_gw"); SCR = "/tmp/claude-0/gw"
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
rng = np.random.default_rng(50); PART = rng.random((110, 4))
def background(t):
    im = BGIMG.copy(); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for x, y, sp, sz in PART:
        px = (x * W + t * (6 + sp * 16)) % W; py = (y * H + math.sin(t * .4 + x * 9) * 30) % H; r = 1.5 + sz * 3.5
        d.ellipse([px - r, py - r, px + r, py + r], fill=(170, 190, 210, int(8 + sp * 18)))
    im.paste(lay, (0, 0), lay); return im

BOK = os.path.join(SRC, "bokhari_render.mp4"); RUK = os.path.join(SRC, "rukhsati_render.mp4")
BOK_CROP = "1080:614:0:135"          # 16:9 band incl. burned credit + DGPR/Exact Press watermark
RUK_CROP = "1080:780:0:120"          # footage only: no old logo (y<110), no old captions (y>900)
RUK_CROP24 = "980:708:100:40"        # 24 News segment: keeps 24 News bug, drops old TPD logo
class Seg:
    """Pre-decoded clip segment: src a..b stretched to D seconds, scaled to w x h."""
    def __init__(self, path, crop, a, b, D, w, h):
        self.w, self.h = w, h; sp = (b - a) / D
        vf = f"crop={crop},scale={w}:{h}:flags=lanczos,setpts=PTS/{sp:.5f},fps={FPS}"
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

S = {}
def build():
    S["bride"] = Seg(RUK, RUK_CROP, 8.5, 15.5, 7, 1080, 780)
    S["wide"] = Seg(BOK, BOK_CROP, 11.0, 18.0, 7, 1080, 614)
    S["cu1"] = Seg(BOK, BOK_CROP, 21.0, 28.0, 7, 1080, 614)
    S["cu2"] = Seg(BOK, BOK_CROP, 33.0, 40.0, 7, 1080, 614)
    S["maryam"] = Seg(RUK, RUK_CROP, 29.6, 36.1, 7, 1080, 780)
    S["cu3"] = Seg(BOK, BOK_CROP, 47.0, 54.0, 7, 1080, 614)
    S["guests"] = Seg(RUK, RUK_CROP24, 0.6, 7.6, 7, 1080, 780)
BOK_BITES = [(11.0, 18.0, 7.0), (21.0, 28.0, 14.0), (33.0, 40.0, 21.0), (47.0, 54.0, 49.0)]  # src a, b, at

def s1(im, t, D):  # key fact on frame one
    d = ImageDraw.Draw(im); y = Y0 + 4
    pulse = .75 + .25 * abs(math.sin(t * 3))
    d.rounded_rectangle([40, y, 40 + tw(TX(26, "Bold"), "REPORTED") + 28, y + 42], radius=8, fill=mix(pulse, RED)); d.text((54, y + 7), "REPORTED", font=TX(26, "Bold"), fill=INK)
    y += 60; f = HX(74); ls = wrap(f, "Maryam Nawaz gave her daughter a G-Wagon as a wedding gift", W - 80)
    hl = ease(seg(t, .3, 1.3))
    for i, ln in enumerate(ls):
        d.text((40, y + i * 86), ln, font=f, fill=INK if "G-Wagon" not in ln else INK)
        if "G-Wagon" in ln:
            x = 40 + tw(f, ln[:ln.index("G-Wagon")]); gw = tw(f, "G-Wagon")
            d.rectangle([x - 4, y + i * 86 + 76, x - 4 + int((gw + 8) * hl), y + i * 86 + 84], fill=ACC)
    y += len(ls) * 86 + 18
    footage(im, S["bride"], t, D, max(y, 470), "Video: @MNS_Updates on X", 1.0, 1.10); chrome(im)
def bok_scene(key, cap):
    def fn(im, t, D):
        y = footage(im, S[key], t, D, Y0, None, 1.0, 1.06) + 30; d = ImageDraw.Draw(im); cap(im, d, y, t); chrome(im)
    return fn
def c2(im, d, y, t):
    y = kick(d, y, "LAHORE · TODAY", t, ACC)
    rise(d, 40, y, "Today, Punjab's information minister was asked: is it true, and where did the money come from?", HX(60), t, .2)
def c3(im, d, y, t):
    y = kick(d, y, "AZMA BOKHARI", t, GOLD)
    y = rise(d, 40, y, "“For God's sake, leave daughters alone.”", LORA(92), t, .2, INK, lh=106) + 18
    a = ease(seg(t, 1.2, 1.7)); d.rectangle([40, y + 4, 40 + int(60 * a), y + 8], fill=GOLD)
    rise(d, 40, y + 20, "Azma Bokhari, Punjab Information Minister", TX(30, "SemiBold"), t, 1.2, SOFT)
def c4(im, d, y, t):
    y = kick(d, y, "HER ANSWER", t, ACC)
    rise(d, 40, y, "She called it a personal matter: what parents give a daughter is not the Punjab government's concern", HX(56), t, .2)
def c8(im, d, y, t):
    y = kick(d, y, "AZMA BOKHARI", t, GOLD)
    rise(d, 40, y, "Not related to the Punjab government, she said", HX(76), t, .2)

MZ = Image.open(os.path.join(SRC, "mz2.jpg")).convert("RGB")
def s5(im, t, D):
    d = ImageDraw.Draw(im); y = kick(d, Y0, "THE REPORT", t, ACC)
    cw, ch = 560, 700; z = 1.0 + .08 * t / D; a = ease(seg(t, 0, .6))
    sw, sh = MZ.width / z, MZ.height / z; x0, y0 = (MZ.width - sw) / 2, (MZ.height - sh) * .3
    card = MZ.resize((cw, ch), Image.LANCZOS, box=(x0, y0, x0 + sw, y0 + sh))
    cx = W // 2 - cw // 2 + int(60 * (1 - a)); cy = y + 4
    d.rounded_rectangle([cx - 10, cy - 10, cx + cw + 10, cy + ch + 10], radius=16, fill=(28, 38, 54), outline=(70, 86, 110), width=2)
    im.paste(card, (cx, cy))
    f = TX(21, "SemiBold"); lab = "The report as posted by Murtaza Ali Shah on X (graphic)"; lw = tw(f, lab) + 24
    d.rectangle([W // 2 - lw // 2, cy + ch + 16, W // 2 + lw // 2, cy + ch + 50], fill=(0, 0, 0)); d.text((W // 2 - lw // 2 + 12, cy + ch + 21), lab, font=f, fill=(225, 220, 214))
    y = cy + ch + 70
    rise(d, 40, y, "Journalist Murtaza Ali Shah reported the gift on 30 Dec, citing sources. His post: 270,000+ views", HX(44), t, .5)
    chrome(im)
def s6(im, t, D):
    d = ImageDraw.Draw(im); y = kick(d, Y0, "WHAT IT COSTS", t, GOLD)
    a = ease(seg(t, .1, .8)); dx = int(-80 * (1 - a)) + int(14 * math.sin(t * .9)); dy = int(8 * math.sin(t * .7))
    x0, y0, x1, y1 = 60 + dx, y + 30 + dy, W - 60 + dx, y + 900 + dy
    d.rounded_rectangle([x0, y0, x1, y1], radius=28, fill=mix(a, (24, 32, 46)), outline=mix(a, GOLD), width=4)
    d.rectangle([x0 + 40, y0 + 40, x0 + 40 + int(120 * a), y0 + 48], fill=GOLD)
    d.text((x0 + 40, y0 + 70), "Mercedes-AMG G63", font=HX(64), fill=mix(a, INK))
    b = ease(seg(t, .8, 2.6)); n = int(200000 * b)
    d.text((x0 + 40, y0 + 190), f"£{n:,}" + ("+" if b > .99 else ""), font=HK(130), fill=mix(min(1, b * 3), GOLD))
    d.text((x0 + 44, y0 + 350), "can cost, depending on specification", font=TX(32, "SemiBold"), fill=mix(min(1, b * 3), SOFT))
    c = ease(seg(t, 3.0, 4.6)); m = int(70 * c)
    d.line([(x0 + 40, y0 + 440), (x0 + 40 + int((x1 - x0 - 80) * c), y0 + 440)], fill=(70, 86, 110), width=2)
    d.text((x0 + 40, y0 + 480), f"≈ Rs{m} million", font=HK(100), fill=mix(min(1, c * 3), ACC))
    for j, ln in enumerate(wrap(TX(32, "SemiBold"), "his estimate, before import duties and taxes", x1 - x0 - 80)):
        d.text((x0 + 44, y0 + 610 + j * 42), ln, font=TX(32, "SemiBold"), fill=mix(min(1, c * 3), SOFT))
    chrome(im)
def rk_scene(key, cap, label, text, col=ACC, size=60):
    def fn(im, t, D):
        y = footage(im, S[key], t, D, Y0, cap, 1.0, 1.07) + 26; d = ImageDraw.Draw(im)
        y = kick(d, y, label, t, col); rise(d, 40, y, text, HX(size), t, .2); chrome(im)
    return fn
def s_end(im, t, D):
    d = ImageDraw.Draw(im); c = ease(seg(t, 0, .6)); lg = LOGO_IM.resize((220, 220), Image.LANCZOS)
    im.paste(fadeimg(lg, c), (W // 2 - 110, 430 - int(30 * (1 - c))))
    f = HX(56); s = "thepakistandaily.com"; d.text((W // 2 - tw(f, s) // 2, 700), s, font=f, fill=mix(c, INK))
    d.rectangle([W // 2 - int(80 * c), 800, W // 2 + int(80 * c), 806], fill=ACC)

SCENES = [("bride", 7, s1), ("wide", 7, bok_scene("wide", c2)), ("cu1", 7, bok_scene("cu1", c3)), ("cu2", 7, bok_scene("cu2", c4)),
          ("post", 7, s5), ("price", 7, s6),
          ("maryam", 7, rk_scene("maryam", "Video: @MNS_Updates on X", "NO COMMENT", "Neither Maryam Nawaz nor her family has confirmed or commented", RED)),
          ("cu3", 7, bok_scene("cu3", c8)),
          ("guests", 7, rk_scene("guests", "Video: 24 News", "THE WEDDING", "Mahnoor Safdar married Azan Jabbar at Jati Umra, Lahore, last week", ACC)),
          ("end", 3, s_end)]
STARTS = np.cumsum([0] + [D for _, D, _ in SCENES]).tolist(); TR = .2; COVER_D = .6

def make_cover():
    im = background(0); v = S["cu1"].frame(1.0)  # Bokhari close-up
    im.paste(v, (0, Y0)); d = ImageDraw.Draw(im); y = Y0 + v.height + 34
    y = kick(d, y, "REPORTED G-WAGON GIFT", 9, RED)
    y = rise(d, 40, y, "“Leave daughters alone”:", LORA(82), 9, None, GOLD, lh=94)
    rise(d, 40, y + 6, "Punjab minister on reported G-Wagon gift", HX(62), 9, None, INK)
    chrome(im); return im

def render(out, cover_png, story_png):
    build(); os.makedirs(SCR, exist_ok=True)
    cov = make_cover(); cov.save(cover_png)
    st = Image.fromarray((np.array(BG) * (1 - np.linspace(0, 1, 1920)[:, None, None]) + np.array(BG2) * np.linspace(0, 1, 1920)[:, None, None]).repeat(1080, 1).astype(np.uint8))
    sc = cov.resize((900, 1125), Image.LANCZOS); ds = ImageDraw.Draw(st)
    st.paste(LOGO_IM.resize((90, 90), Image.LANCZOS), (90, 150)); ds.text((198, 172), "THE PAKISTAN DAILY", font=HX(44), fill=INK)
    ds.rounded_rectangle([82, 320, 998, 1461], radius=18, fill=(40, 52, 70)); st.paste(sc, (90, 328))
    f = HX(44); s = "thepakistandaily.com"; ds.text((540 - tw(f, s) // 2, 1560), s, font=f, fill=SOFT); st.save(story_png)
    silent = os.path.join(SCR, "silent.mp4")
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), silent], stdin=subprocess.PIPE)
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
    ins = ["-i", silent, "-i", os.path.join(HERE, "audio/Stormfront.mp3")] + sum([["-i", BOK] for _ in BOK_BITES], [])
    duck = "+".join(f"between(t,{at:.2f},{at + b - a:.2f})" for a, b, at in BOK_BITES)
    fc = [f"[1:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,volume='if({duck},0.045,0.22)':eval=frame,afade=t=in:st=0:d=0.05,afade=t=out:st={DUR - 1.0}:d=1.0,asetpts=N/SR/TB[m]"]
    for i, (a, b, at) in enumerate(BOK_BITES):
        fc.append(f"[{2 + i}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,dynaudnorm,volume=1.2,afade=t=in:d=0.15,afade=t=out:st={b - a - .25:.2f}:d=0.25,adelay={int(at * 1000)}:all=1,asetpts=N/SR/TB[b{i}]")
    fc.append("".join(f"[b{i}]" for i in range(len(BOK_BITES))) + f"[m]amix=inputs={len(BOK_BITES) + 1}:duration=longest:normalize=0,atrim=0:{DUR},loudnorm=I=-15:TP=-1.5[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", f"{DUR}", "-movflags", "+faststart", out], check=True)
    print("done", DUR, "starts", STARTS)

if __name__ == "__main__":
    if sys.argv[1] == "stills":
        build(); make_cover().save(f"{SCR}/cover_test.png")
        for s in map(float, sys.argv[2:]):
            i = max(j for j in range(len(SCENES)) if STARTS[j] <= s); im = background(s); SCENES[i][2](im, s - STARTS[i], SCENES[i][1]); im.save(f"{SCR}/st_{s:05.1f}.png")
        sys.exit()
    render(*sys.argv[1:4])
