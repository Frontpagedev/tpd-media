import sys, subprocess, numpy as np
sys.path.insert(0, "/home/claude/tpd-media/toolkit")
from tpdkit import *
from PIL import Image, ImageDraw
OUT = sys.argv[1]; DUR = 9.0; N = int(DUR * FPS)
src = Image.open("/home/claude/tpd-media/2026-12-03/naqvi-linchpin-photo-uk-home-office-ccby2.jpg").convert("RGB")
PH = 800
base = src.crop((860, 120, 860 + 780, 120 + int(780 * PH / W)))
FADE = Image.fromarray(np.clip((np.clip((np.arange(PH) - 330) / 250, 0, 1) ** 1.3) * 255, 0, 255).astype(np.uint8)[:, None].repeat(W, 1), "L")
lg = LOGO_IM.resize((58, 58), Image.LANCZOS)
QUOTE = "“If it were not for this one person, the system might have *collapsed long ago.”*"
qf = HK(70)
_l = wrap_rich(qf, QUOTE, W - 96); lines = []
for l in _l:
    row = []
    for i, part in enumerate(l.split("*")):
        row += [(w, bool(i % 2)) for w in part.split()]
    lines.append(row)
def frame(t):
    im = BGI.copy()
    z = 1.0 + .07 * t / DUR; bw, bh = base.size; cw, ch = int(bw / z), int(bh / z)
    x0 = (bw - cw) // 2; y0 = int((bh - ch) * .35)
    ph = base.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, PH), Image.BICUBIC)
    a = ease(seg(t, 0, .5))
    ph = Image.blend(BGI.crop((0, 0, W, PH)), ph, a)
    im.paste(ph, (0, 0)); im.paste(BGI.crop((0, 0, W, PH)), (0, 0), FADE)
    im.paste(BLACK.crop((0, 0, W, 190)), (0, 0), TOPG)
    d = ImageDraw.Draw(im)
    im.paste(lg, (48, 44), lg if lg.mode == "RGBA" else None); d.text((122, 55), "THE PAKISTAN DAILY", font=HX(32), fill=INK)
    d.text((W - 48, 62), "File photo: UK Home Office (CC BY 2.0)", font=TX(19), fill=(225, 228, 235), anchor="ra", stroke_width=2, stroke_fill=(0, 0, 0))
    # kicker
    k = ease(seg(t, .3, .8)); y = 598
    d.rectangle([48, y, 53, y + 32], fill=mix(k, ACC)); d.text((66, y + 1), "MOHSIN NAQVI  ·  ISLAMABAD, THURSDAY", font=HX(27), fill=mix(k, ACC))
    # quote, word by word
    y = 650; wi = 0
    for ln in lines:
        x = 48
        for word, hi in ln:
            st = .6 + wi * .11; c = ease(seg(t, st, st + .35)); dy = int(18 * (1 - c))
            col = GOLD if hi else INK
            if c > 0: d.text((x, y + dy), word, font=qf, fill=mix(c, col))
            x += d.textlength(word + " ", font=qf); wi += 1
        y += 82
    c = ease(seg(t, 2.6, 3.1)); y += 14
    d.text((50, y), "Mohsin Naqvi, Interior Minister, on PM Shehbaz Sharif", font=TX(30, "Bold"), fill=mix(c, INK))
    d.text((50, y + 42), "Lawyers Complex inauguration · translated from Urdu", font=TX(25, "Medium"), fill=mix(c, SOFT))
    y += 104
    for i, (lab, col, txt, st) in enumerate([
        ("IN JULY, HE SAID", RED, "The governance system had collapsed.", 3.7),
        ("ON THURSDAY", BLUE, "Shehbaz is “the linchpin of this entire system.”", 5.0)]):
        c = ease(seg(t, st, st + .45)); bx = (48, y + int(20 * (1 - c)), W - 48, y + 112 + int(20 * (1 - c)))
        if c > 0:
            card(im, bx, c); d = ImageDraw.Draw(im)
            d.rounded_rectangle([bx[0], bx[1], bx[0] + 8, bx[3]], radius=4, fill=mix(c, col, CARD))
            d.text((bx[0] + 30, bx[1] + 16), lab, font=HX(22), fill=mix(c, col, CARD))
            d.text((bx[0] + 30, bx[1] + 50), txt, font=TX(35, "Bold"), fill=mix(c, INK, CARD))
        y += 126
    d.rectangle([0, H - 8, int(W * t / DUR), H], fill=ACC)
    return im
def wrap_check(): print([[w for w, _ in l] for l in lines])
wrap_check()
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + ENC + ["-movflags", "+faststart", OUT + "-4x5.mp4"], stdin=subprocess.PIPE)
for i in range(N):
    f = frame(i / FPS)
    p.stdin.write(f.tobytes())
last = frame(DUR - 1 / FPS)
for i in range(18): p.stdin.write(last.tobytes())      # cover as the last 0.6 s
p.stdin.close(); p.wait()
last.save(OUT + "-cover-4x5.png")
import clip
clip.story(last).save(OUT + "-story.png")
for tt in (1.0, 3.2): frame(tt).resize((432, 540)).save(f"chk_{tt}.jpg")
