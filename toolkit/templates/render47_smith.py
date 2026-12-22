"""TPD 22 Dec: Steve Smith, 3 more PSL seasons with Multan Sultans (reported A$4.5m, 7NEWS / Dawn). Adapted from render46
(same look + audio mix). ms_signing: Multan Sultans' own X video (Mar 2026), 1440x2560 vertical, natural audio; shown
full-frame (crop 1440x1800 from the top so the Multan Sultans logo bug stays in). Natural sound under music for scenes 1-3,
music ducked under Smith's words (whisper small int8), music full after.
usage: python3 render47_smith.py stills t1 t2 ... | cover out.png | story cover.png out.png | info | render out.mp4 cover.png"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/home/claude/tpd_video")
from tpdkit import *
from tpdkit import _topmask
import tpdkit
ENC[ENC.index("-preset") + 1] = "veryfast"; ENC[ENC.index("-crf") + 1] = "21"
SCR = "/tmp/claude-0/-home-claude/93f03f9f-cb70-5e02-a274-4158e98f59cf/scratchpad/v47"
FT = "/home/claude/tpd_video/smith/"
MC = FT + "ms_signing.mp4"
MUSIC = "/home/claude/tpd_video/audio/Nonstop.mp3"
FONTS = "/home/claude/tpd_video/fonts/"
_fe = {}
def AN(s):
    if s not in _fe: _fe[s] = ImageFont.truetype(FONTS + "Anton-Regular.ttf", s)
    return _fe[s]
M = 70; TB = (12, 14, 20)
KICK = "PSL 2027"
CR_V = "Video: Multan Sultans on X (March 2026)"
CR_P = "Photo: Multan Sultans on X"
_src = {}
def src():
    if "m" not in _src: _src["m"] = Src(MC, crop="1440:1800:0:0", ph=H)
    return _src["m"]
def vid(im, st, zoom=1.0):
    """Full-frame fill of the vertical clip (top-aligned crop keeps the Multan logo bug top right)."""
    s = src(); fr = s.panel.frame(st)
    if zoom > 1.001:
        zw, zh = int(W * zoom), int(H * zoom); fr = fr.resize((zw, zh), Image.BILINEAR).crop(((zw - W) // 2, (zh - H) // 2, (zw - W) // 2 + W, (zh - H) // 2 + H))
    im.paste(fr, (0, 0))
def band(y0, y1, a):
    v = np.clip((np.arange(H) - y0) / max(1, y1 - y0), 0, 1) * a
    return Image.fromarray((v * 255).astype(np.uint8)[:, None].repeat(W, 1), "L")
SH_LOW = band(700, 1010, .9); SH_MID = band(560, 900, .88); SH_SUB = band(880, 1150, .55)
_ph = {}
def photo(name):
    if name not in _ph: _ph[name] = Image.open(FT + name).convert("RGB")
    return _ph[name]
def boxlerp(b0, b1, k): return tuple(b0[i] + (b1[i] - b0[i]) * k for i in range(4))
def kbox(im, name, b0, b1, t, D, dest=(0, 0, W, H), shade=None):
    """Push-in on a still: source box b0 -> b1 (same aspect as dest), eased over the scene."""
    p = photo(name); b = boxlerp(b0, b1, ease(clamp(t / D)) * .6 + clamp(t / D) * .4)
    x0, y0, x1, y1 = dest; im.paste(p.resize((x1 - x0, y1 - y0), Image.BILINEAR, box=b), (x0, y0))
    if shade is not None: im.paste(BGI, (0, 0), shade)
_bl = {}
def blurbg(im, name, box=None, dark=.62):
    k = (name, box, dark)
    if k not in _bl:
        p = photo(name); p = p.crop(box) if box else p; pw, ph_ = p.size; s = max(W / pw, H / ph_)
        q = p.resize((int(pw * s) + 1, int(ph_ * s) + 1), Image.BILINEAR); q = q.crop(((q.width - W) // 2, (q.height - H) // 2, (q.width - W) // 2 + W, (q.height - H) // 2 + H))
        q = q.resize((108, 135), Image.BILINEAR).filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BICUBIC)
        q.paste(BGI, (0, 0), Image.new("L", (W, H), int(255 * dark))); _bl[k] = q
    im.paste(_bl[k], (0, 0))
def credit(im, s):
    d = ImageDraw.Draw(im); f = TX(23, "SemiBold"); w_ = tw(f, s)
    d.rounded_rectangle([M - 12, H - 80, M + w_ + 12, H - 42], radius=6, fill=(0, 0, 0)); d.text((M, H - 76), s, font=f, fill=(235, 235, 235))
def top(im): chrome(im, KICK, GOLD)
def wl(f, s, mw=W - 2 * M): return wrap_rich(f, s, mw)
def up(d, y, ls, font, t, start, step=.1, dur=.45, lh=None, col=INK, lift=40, x=M):
    lh = lh or int(font.size * 1.18)
    for i, ln in enumerate(ls):
        a = ease(seg(t, start + i * step, start + i * step + dur))
        if a > 0: draw_rich(d, x, y + i * lh + int(lift * (1 - a)), ln, font, col, GOLD, a, TB)
    return y + len(ls) * lh
def bar(d, x, y, t, start, w=150, h=10, col=GOLD):
    a = ease(seg(t, start, start + .5))
    if a > 0: d.rectangle([x, y, x + int(w * a), y + h], fill=col)
def chip(d, x, y, s, t, start=.1, col=GOLD, fg=BG, size=28):
    a = ease(seg(t, start, start + .35)); f = TX(size, "Bold"); w_ = tw(f, s)
    if a > 0: d.rounded_rectangle([x, y, x + w_ + 30, y + size + 20], radius=8, fill=mix(a, col, TB)); d.text((x + 15, y + 8), s, font=f, fill=mix(a, fg, col))
    return y + size + 20
# Smith's words, Multan Sultans video 13.4-22.9 s (faster-whisper small int8; "Maltaan" -> Multan)
SUBS = [(13.40, 15.75, "Great to finally be here in Pakistan,"), (15.85, 18.35, "looking forward to the tournament starting,"),
        (18.38, 21.20, "looking forward to representing the people of Multan"), (21.20, 23.40, "and hopefully we have a really exciting season.")]
def subtitle(im, st, y=1100, size=50):
    for a0, a1, s in SUBS:
        if a0 <= st < a1:
            f = HX(size); ls = wrap_rich(f, s, W - 2 * M - 40); k = ease(seg(st, a0, a0 + .2)); lh = int(size * 1.22)
            hgt = len(ls) * lh + 28; yy = y + (2 * lh + 28 - hgt) // 2
            lay = Image.new("RGBA", (W - 2 * M + 20, hgt), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.rounded_rectangle([0, 0, lay.width - 1, hgt - 1], radius=14, fill=(0, 0, 0, int(200 * k))); im.paste(lay, (M - 10, yy), lay)
            d = ImageDraw.Draw(im)
            for i, ln in enumerate(ls):
                d.text(((W - tw(f, ln)) // 2, yy + 10 + i * lh + int(10 * (1 - k))), ln, font=f, fill=mix(k, INK, (0, 0, 0)))

# ---- scenes ----
def s1(im, t, D):
    vid(im, t, zoom=1.10 - .08 * ease(clamp(t / D))); im.paste(BGI, (0, 0), SH_LOW); top(im); d = ImageDraw.Draw(im)
    # frame 0 already carries the fact: headline fully drawn at t=0, punch + gold bar sweep for motion
    k = 1 + .05 * math.sin(min(t, 1.0) / 1.0 * math.pi); f = AN(int(110 * k)); y = 810 - int(30 * (k - 1) * 10)
    d.text((M, y), "STEVE SMITH:", font=f, fill=INK); d.text((M, y + int(128 * k)), "3 MORE PSL SEASONS", font=f, fill=INK)
    d.rectangle([M, 1092, M + int(300 * (.25 + .75 * ease(seg(t, 0, .6)))), 1100], fill=GOLD)
    d.text((M, 1118), "Multan Sultans · 2027, 2028, 2029", font=TX(46, "Bold"), fill=GOLD)
    credit(im, CR_V)
def s2(im, t, D):
    st = 7.0 + t; vid(im, st, zoom=1.0 + .06 * ease(clamp(t / D))); im.paste(BGI, (0, 0), SH_MID); top(im); d = ImageDraw.Draw(im)
    up(d, 720, ["Reported deal:"], TX(50, "Bold"), t, .15)
    a = back(seg(t, .35, .85)); f = AN(max(8, int(150 * clamp(a, 0, 1.2))))
    if a > 0: d.text((M, 790 + int(40 * (1 - clamp(a)))), "A$4.5 million", font=f, fill=mix(clamp(a), GOLD, TB))
    bar(d, M, 990, t, .8, w=260, h=8, col=INK)
    up(d, 1012, wl(TX(34, "SemiBold"), "about A$1.5m a season · 7NEWS (Tom Morris)"), TX(34, "SemiBold"), t, 1.1, col=SOFT)
    subtitle(im, st, y=1090, size=44)
    credit(im, CR_V)
def s3(im, t, D):
    st = 15.0 + t; vid(im, st, zoom=1.0 + .05 * ease(clamp(t / D))); im.paste(BGI, (0, 0), SH_SUB); top(im); d = ImageDraw.Draw(im)
    chip(d, M, 140, "March 2026, on joining Multan", t, .1, col=(0, 0, 0), fg=INK, size=26)
    subtitle(im, st, y=1060)
    credit(im, CR_V)
def s4(im, t, D):
    kbox(im, "ms2.jpg", (0, 0, 1638, 2048), (170, 110, 1450, 1710), t, D, shade=band(640, 980, .9)); d = ImageDraw.Draw(im); top(im)
    f = AN(96); y = up(d, 880, wl(f, "*Dawn:* franchise sources confirm the commitment"), f, t, .2, lh=112)
    bar(d, M, y + 16, t, .9, w=220, h=8)
    credit(im, CR_P)
def s5(im, t, D):
    sw = 3.75; k = ease(seg(t, sw - .15, sw + .2))
    blurbg(im, "psl.jpg" if k < .5 else "geosuper.jpg", dark=.55)
    # card 1: PSL graphic (4:5), card 2: Geo Super graphic (square); slide-swap
    x1 = (W - 640) // 2 - int(W * k); kb = ease(clamp(t / sw))
    if k < 1:
        p = photo("psl.jpg"); b = boxlerp((0, 0, 2400, 3000), (90, 60, 2310, 2835), kb)
        d = ImageDraw.Draw(im); d.rectangle([x1 - 6, 144, x1 + 646, 956], fill=GOLD); im.paste(p.resize((640, 800), Image.BILINEAR, box=b), (x1, 150))
    if k > 0:
        x2 = (W - 800) // 2 + int(W * (1 - k)); kg = ease(clamp((t - sw) / (D - sw)))
        p = photo("geosuper.jpg"); b = boxlerp((0, 0, 4096, 4096), (150, 120, 3946, 3916), kg)
        d = ImageDraw.Draw(im); d.rectangle([x2 - 6, 144, x2 + 806, 956], fill=GOLD); im.paste(p.resize((800, 800), Image.BILINEAR, box=b), (x2, 150))
    top(im); d = ImageDraw.Draw(im)
    f = AN(64); up(d, 985, wl(f, "Debut PSL season, 2026: *fifties* v Quetta and Rawalpindiz"), f, t, .25, lh=76)
    credit(im, "Photo: PSL on X" if t < sw else "Photo: Geo Super on X")
def s6(im, t, D):
    blurbg(im, "cricinfo.jpg", (0, 0, 1080, 560)); ph = 600
    kbox(im, "cricinfo.jpg", (0, 0, 1080, 600), (80, 25, 1000, 536), t, D, dest=(0, 150, W, 150 + ph))
    d = ImageDraw.Draw(im); d.rectangle([0, 150 + ph, W, 150 + ph + 6], fill=GOLD); top(im)
    y = up(d, 790, ["His opening partner"], TX(44, "Bold"), t, .15, col=SOFT)
    y = up(d, y + 4, ["Sahibzada Farhan:"], AN(96), t, .4, col=GOLD, lh=112)
    f = LORA(66); up(d, y + 14, wl(f, "“I am learning from him.”"), f, t, 1.0, lh=80)
    credit(im, "Photo: ESPNcricinfo on X")
def s7(im, t, D):
    blurbg(im, "ms1.jpg", dark=.5); d = ImageDraw.Draw(im)
    for i in range(-H, W, 90):
        o = int((t * 50) % 90); d.line([(i + o, 0), (i + o + H, H)], fill=(20, 26, 38), width=6)
    a = back(seg(t, .1, .6)); y0 = 360 + int(80 * (1 - clamp(a)))
    if a > 0:
        card(im, (M - 20, y0, W - M + 20, y0 + 540), clamp(a), outline=GOLD)
    top(im); d = ImageDraw.Draw(im)
    up(d, y0 + 50, ["Next target?"], AN(130), t, .4, col=GOLD, lh=150)
    bar(d, M + 20, y0 + 225, t, .8, w=220, h=8, col=INK)
    f = TX(56, "Bold"); up(d, y0 + 270, wl(f, "Multan have reportedly made *Travis Head* a record offer from 2028", W - 2 * M - 40), f, t, 1.0, lh=70, x=M + 20)
    credit(im, CR_P)
def s8(im, t, D):
    kbox(im, "ms1.jpg", (0, 0, 1638, 2048), (200, 90, 1438, 1637.5), t, D, shade=band(600, 860, .93)); d = ImageDraw.Draw(im); top(im)
    a = ease(seg(t, .15, .5)); y0 = 840 + int(50 * (1 - a))
    if a > 0: card(im, (M - 20, y0, W - M + 20, y0 + 330), a, outline=RED)
    d = ImageDraw.Draw(im); chip(d, M + 10, y0 + 36, "Not yet confirmed:", t, .35, col=RED, fg=INK, size=34)
    f = TX(54, "Bold"); up(d, y0 + 130, wl(f, "no official word from Multan Sultans or Smith", W - 2 * M - 40), f, t, .6, lh=66, x=M + 10)
    credit(im, CR_P)
def send(im, t, D):
    d = ImageDraw.Draw(im); c = ease(seg(t, .15, .7)); lg = LOGO_IM.resize((220, 220), Image.LANCZOS); y = 440 + int(30 * (1 - c))
    im.paste(fadeimg(lg, c), ((W - 220) // 2, y), fadeimg(lg, c)); f = HX(62); s_ = "thepakistandaily.com"
    d.text(((W - tw(f, s_)) // 2, y + 270 + int(20 * (1 - ease(seg(t, .4, 1.0))))), s_, font=f, fill=mix(ease(seg(t, .4, 1.0)), INK))
SCENES = [("s1", 7.0, s1), ("s2", 8.0, s2), ("s3", 8.2, s3), ("s4", 7.5, s4), ("s5", 7.5, s5), ("s6", 7.5, s6), ("s7", 7.5, s7), ("s8", 6.0, s8), ("end", 2.6, send)]
SH = Show(SCENES)

def cover(path):
    im = Image.new("RGB", (W, H), BG); s = src()
    im.paste(s.panel.frame(13.5), (0, 0)); im.paste(BGI, (0, 0), band(680, 1000, .9)); im.paste(BLACK, (0, 0), _topmask); d = ImageDraw.Draw(im)
    im.paste(LOGO_IM.resize((64, 64), Image.LANCZOS), (M, 40)); d.text((M + 80, 52), "THE PAKISTAN DAILY", font=HX(34), fill=INK)
    f = AN(116); y = 800
    for ln in ["STEVE SMITH:", "3 MORE PSL SEASONS"]: d.text((M, y), ln, font=f, fill=INK); y += 134
    d.rectangle([M, 1094, M + 10, 1154], fill=GOLD); d.text((M + 30, 1090), "Multan Sultans · reported A$4.5m", font=TX(50, "Bold"), fill=GOLD)
    credit(im, CR_V); im.save(path)
def story(cov, path):
    SW, SHh = 1080, 1920; im = Image.new("RGB", (SW, SHh), BG); c = Image.open(cov).convert("RGB")
    bgc = c.resize((SW, int(SW * 1.25))).filter(ImageFilter.GaussianBlur(40)); im.paste(bgc, (0, (SHh - bgc.height) // 2)); im.paste(Image.new("RGB", (SW, SHh), BG), (0, 0), Image.new("L", (SW, SHh), 190))
    cw = int(SW * .8); ch = int(cw * 1.25); c = c.resize((cw, ch), Image.LANCZOS); x, y = (SW - cw) // 2, 260
    d = ImageDraw.Draw(im); d.rectangle([x - 5, y - 5, x + cw + 4, y + ch + 4], fill=GOLD); im.paste(c, (x, y))
    f = HX(48); s_ = "NEW VIDEO · thepakistandaily"; d.text(((SW - tw(f, s_)) // 2, y + ch + 70), s_, font=f, fill=INK)
    im.save(path)

def render(out, cover_png):
    import multiprocessing as mp
    parts = [os.path.join(SCR, f"p{i}.mp4") for i in range(len(SCENES))]
    with mp.Pool(int(os.environ.get("NP", "2"))) as pool: pool.starmap(SH._scene, list(enumerate(parts)))
    cp = os.path.join(SCR, "cover.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", cover_png, "-t", "0.6", "-vf", f"scale={W}:{H},fps={FPS}"] + ENC + [cp], check=True)
    lst = os.path.join(SCR, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts + [cp]))
    silent = os.path.join(SCR, "silent.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent], check=True)
    DUR = SH.DUR + .6; NAT = SH.start("s4"); FE = SH.start("end"); SP = 13.3
    # natural sound (1:1 with timeline) full from frame 0 to end of scene 3; music under it, ducked under Smith's words,
    # full after, fades from the end card to a low floor (never silent)
    mv = f"if(lt(t,{SP}),0.20,if(lt(t,{NAT - .3}),0.09,0.42))*if(gt(t,{FE}),max(0.12,1-(t-{FE})/{DUR - FE}),1)"
    fc = [f"[1:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,volume='{mv}':eval=frame[m]",
          f"[2:a]atrim=0:{NAT},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,volume=1.15,afade=t=out:st={NAT - .35}:d=0.35[n]",
          f"[m][n]amix=inputs=2:duration=first:normalize=0,atrim=0:{DUR},loudnorm=I=-15:TP=-1.5,aresample=44100:first_pts=0[a]"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", MUSIC, "-i", MC, "-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", f"{DUR}", "-movflags", "+faststart", out], check=True)
    print("done", round(DUR, 2), "thumbnailOffset_ms", int(SH.DUR * 1000))
    print("starts", {n: round(SH.start(n), 2) for n, _, _ in SCENES})

if __name__ == "__main__":
    os.makedirs(SCR, exist_ok=True)
    if sys.argv[1] == "stills": SH.stills(SCR, list(map(float, sys.argv[2:]))); sys.exit()
    if sys.argv[1] == "cover": cover(sys.argv[2]); sys.exit()
    if sys.argv[1] == "story": story(sys.argv[2], sys.argv[3]); sys.exit()
    if sys.argv[1] == "info": print(SH.DUR, {n: round(SH.start(n), 2) for n, _, _ in SCENES}); sys.exit()
    render(sys.argv[2], sys.argv[3])
