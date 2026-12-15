"""TPD 15 Dec: the PSL outbids the IPL. Mitchell Marsh to Hyderabad Kingsmen ($8.4m, reported 3-year deal), Harry Brook,
Sikandar Raza, Jake Fraser-McGurk, Kusal Mendis, PSL 12 overseas registration. Adapted from render45 (render39 audio mix),
no narration: natural sound of the IPL clip under music for scenes 1-2, music throughout.
marsh_clip: IPL broadcast via @Qamar5618 on X (1920x1080, natural audio). Shown fit-to-width (IPL logo + scorebar kept).
usage: python3 render46_psl.py stills t1 t2 ... | cover out.png | story cover.png out.png | render out.mp4 cover.png"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/home/claude/tpd_video")
from tpdkit import *
from tpdkit import _topmask
SCR = "/tmp/claude-0/-home-claude/2cf8a7c1-de15-5a90-87a3-4682bd6549ec/scratchpad/v46"
FT = "/home/claude/tpd_video/footage/psl/"
MC = FT + "marsh_clip.mp4"
MUSIC = "/home/claude/tpd_video/audio/Nonstop.mp3"
FONTS = "/home/claude/tpd_video/fonts/"
_fe = {}
def AN(s):
    if s not in _fe: _fe[s] = ImageFont.truetype(FONTS + "Anton-Regular.ttf", s)
    return _fe[s]
M = 70; TB = (12, 14, 20)
KICK = "PSL vs IPL"
CR_V = "Video: IPL via @Qamar5618 on X"
PANY, PANH = 420, 608          # fit-to-width clip panel (1080x608): whole broadcast frame incl. top-left IPL logo and scorebar
_src = {}
def src():
    if "m" not in _src: _src["m"] = Src(MC, ph=PANH)
    return _src["m"]
def clipstage(im, st, zoom=1.0):
    s = src(); backdrop(im, s, st, vgrad(H, .55, .85, .8)); return panel(im, s, st, y=PANY, zoom=zoom)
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
    """Blurred, enlarged copy of a still as full-frame background (cached)."""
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
    """Lines rise into place one after another."""
    lh = lh or int(font.size * 1.18)
    for i, ln in enumerate(ls):
        a = ease(seg(t, start + i * step, start + i * step + dur))
        if a > 0: draw_rich(d, x, y + i * lh + int(lift * (1 - a)), ln, font, col, GOLD, a, TB)
    return y + len(ls) * lh
def bar(d, x, y, t, start, w=150, h=10, col=GOLD):
    a = ease(seg(t, start, start + .5))
    if a > 0: d.rectangle([x, y, x + int(w * a), y + h], fill=col)
def chip(d, x, y, s, t, start=.1, col=GOLD, fg=BG):
    a = ease(seg(t, start, start + .35)); f = TX(28, "Bold"); w_ = tw(f, s)
    if a > 0: d.rounded_rectangle([x, y, x + w_ + 30, y + 48], radius=8, fill=mix(a, col, TB)); d.text((x + 15, y + 8), s, font=f, fill=mix(a, fg, col))
    return y + 48
LOW = vgrad(H, .0, .92, 2.2)

# ---- scenes ----
def s1(im, t, D):
    clipstage(im, t); d = ImageDraw.Draw(im); top(im)
    # frame 0 already carries the fact: headline + $8.4 MILLION fully drawn at t=0
    f = TX(46, "Bold"); d.text((M, 128), "The PSL just outbid the IPL", font=f, fill=INK)
    k = 1 + .06 * math.sin(min(t, 1.2) / 1.2 * math.pi)          # punch on the number, never hidden
    fb = AN(int(150 * k)); s = "$8.4 MILLION"; d.text((M, 196 - int(8 * (k - 1) * 10)), s, font=fb, fill=GOLD)
    bar(d, M, PANY - 22, t, 0, w=240, h=8, col=INK)
    up(d, PANY + PANH + 30, ["Mitchell Marsh, reported 3-year deal"], TX(44, "Bold"), t, .4)
    credit(im, CR_V)
def s2(im, t, D):
    clipstage(im, 7.5 + t); d = ImageDraw.Draw(im); top(im)
    f = AN(78); up(d, 140, wl(f, "Australia’s T20 captain *quit the IPL*"), f, t, .15, lh=92)
    f2 = TX(46, "Bold"); up(d, PANY + PANH + 30, wl(f2, "and signed with *Hyderabad Kingsmen*"), f2, t, .9, lh=56)
    credit(im, CR_V)
def s3(im, t, D):
    kbox(im, "ptv_marsh.jpg", (0, 0, 818, 1022.5), (82, 70, 736, 887.5), t, D, shade=vgrad(H, .0, .95, 2.6)); d = ImageDraw.Draw(im); top(im)
    y = up(d, 905, ["A RECORD PSL DEAL"], AN(96), t, .2, col=GOLD, lh=112); bar(d, M, y + 4, t, .5, w=200, h=8)
    f = TX(44, "Bold"); up(d, y + 34, wl(f, "*$8.4m* over three years, as reported by Reuters and Wisden"), f, t, .8, lh=56)
    credit(im, "Photo: PTV Sports on X")
def s4(im, t, D):
    blurbg(im, "brook_dailystar.jpg"); ph = 608
    kbox(im, "brook_dailystar.jpg", (0, 0, 754, 424.5), (150, 10, 650, 291.5), t, D, dest=(0, 150, W, 150 + ph))
    d = ImageDraw.Draw(im); d.rectangle([0, 150 + ph, W, 150 + ph + 6], fill=GOLD); top(im)
    f = TX(52, "Bold"); y = up(d, 800, wl(f, "England captain *Harry Brook* was offered about *$10m* by Multan Sultans"), f, t, .2, lh=64)
    f2 = TX(40, "SemiBold"); up(d, y + 30, wl(f2, "The ECB said no: the PSL clashes with the county season"), f2, t, 1.6, col=SOFT, lh=52)
    credit(im, "Photo via The Daily Star")
def s5(im, t, D):
    kbox(im, "cricinfo_raza.jpg", (180, 0, 900, 900), (290, 70, 790, 695), t, D, shade=vgrad(H, .0, .95, 2.4)); d = ImageDraw.Draw(im); top(im)
    f = AN(84); y = up(d, 880, wl(f, "Sikandar Raza turned down *other offers*"), f, t, .2, lh=98)
    f2 = TX(46, "Bold"); up(d, y + 18, ["to stay with *Lahore Qalandars*"], f2, t, .9)
    credit(im, "Photo: ESPNcricinfo on X")
ITEMS = [("Jake Fraser-McGurk", "pulled out of the IPL auction, joined Multan Sultans"), ("Kusal Mendis", "Peshawar Zalmi, reported 3-year deal")]
def s6(im, t, D):
    # ABC Sport image: photo area only (above its own headline), push-in in a top panel
    blurbg(im, "abc_marsh.jpg", (0, 0, 1080, 540)); ph = 540
    kbox(im, "abc_marsh.jpg", (0, 0, 1080, 540), (120, 20, 960, 440), t, D, dest=(0, 150, W, 150 + ph))
    d = ImageDraw.Draw(im); d.rectangle([0, 150 + ph, W, 150 + ph + 6], fill=GOLD); top(im)
    fp = TX(28, "Bold"); lp = "Pictured: Mitchell Marsh"; py = 150 + ph - 66   # photo ID label, whole scene
    d.rounded_rectangle([M - 14, py, M + tw(fp, lp) + 14, py + 46], radius=23, fill=(0, 0, 0)); d.text((M, py + 6), lp, font=fp, fill=(255, 255, 255))
    y = up(d, 735, ["Also choosing the PSL:"], AN(70), t, .1, col=GOLD, lh=92)
    for i, (n, s) in enumerate(ITEMS):
        st = .7 + i * 1.3; a = ease(seg(t, st, st + .45))
        if a <= 0: y += 190; continue
        r = 11; cx, cy = M + r, y + 30; d.ellipse([cx - r * a, cy - r * a, cx + r * a, cy + r * a], fill=GOLD)
        x = M + 40; f = TX(46, "Bold"); d.text((x + int(40 * (1 - a)), y + 2), n, font=f, fill=mix(a, INK, TB))
        f2 = TX(36, "SemiBold"); up(d, y + 62, wl(f2, s, W - x - M), f2, t, st + .25, x=x, col=SOFT, lh=46)
        y += 190
    credit(im, "Photo: ABC Sport on X")
def s7(im, t, D):
    blurbg(im, "mufaddal.jpg", dark=.5); k = ease(clamp(t / D)) * .6 + clamp(t / D) * .4
    cw = int(900 + 80 * k); chh = int(cw * 415 / 739); x0 = (W - cw) // 2; y0 = 250 - int(20 * k)
    d = ImageDraw.Draw(im); d.rectangle([x0 - 8, y0 - 8, x0 + cw + 8, y0 + chh + 8], fill=INK)
    im.paste(photo("mufaddal.jpg").resize((cw, chh), Image.BILINEAR), (x0, y0)); top(im)
    d = ImageDraw.Draw(im); y = 830
    a = ease(seg(t, .2, .55)); d.text((M + int(40 * (1 - a)), y), "In India, one post comparing PSL fees drew", font=TX(40, "Bold"), fill=mix(a, INK, TB))
    c = ease(seg(t, .6, 2.0)); n = int(round(432000 * c / 1000)) * 1000
    fb = AN(150); d.text((M, y + 60), f"{n:,}", font=fb, fill=mix(ease(seg(t, .5, .8)), GOLD, TB))
    up(d, y + 250, ["views on X"], TX(46, "Bold"), t, 1.6)
    credit(im, "Image: @mufaddal_vohra on X")
def s8(im, t, D):
    d = ImageDraw.Draw(im)
    for i in range(-H, W, 90):                       # drifting diagonal stripes
        o = int((t * 60) % 90); d.line([(i + o, 0), (i + o + H, H)], fill=(16, 21, 31), width=30)
    k = back(seg(t, .05, .6)); f = AN(max(8, int(260 * k)))
    if k > 0: d.text((M - 6, 140), "PSL 12", font=f, fill=(34, 44, 62))
    top(im); d = ImageDraw.Draw(im)
    f = TX(54, "Bold"); y = up(d, 470, wl(f, "PCB opened registration for *PSL 12 overseas players* on Tuesday"), f, t, .15, lh=68)
    bar(d, M, y + 30, t, .8, w=220, h=8)
    a = back(seg(t, 1.2, 1.7)); f2 = AN(96)
    if a > 0:
        for i, ln in enumerate(["Who should the PSL", "sign next?"]):
            d.text((M, y + 80 + i * 116 + int(40 * (1 - clamp(a)))), ln, font=f2, fill=mix(clamp(a), GOLD, BG))
def send(im, t, D):
    d = ImageDraw.Draw(im); c = ease(seg(t, .15, .7)); lg = LOGO_IM.resize((220, 220), Image.LANCZOS); y = 440 + int(30 * (1 - c))
    im.paste(fadeimg(lg, c), ((W - 220) // 2, y), fadeimg(lg, c)); f = HX(62); s_ = "thepakistandaily.com"
    d.text(((W - tw(f, s_)) // 2, y + 270 + int(20 * (1 - ease(seg(t, .4, 1.0))))), s_, font=f, fill=mix(ease(seg(t, .4, 1.0)), INK))
SCENES = [("s1", 7.5, s1), ("s2", 7.5, s2), ("s3", 7.5, s3), ("s4", 7.5, s4), ("s5", 7.5, s5), ("s6", 7.5, s6), ("s7", 7.0, s7), ("s8", 3.5, s8), ("end", 2.1, send)]
SH = Show(SCENES)

def cover(path):
    im = Image.new("RGB", (W, H), BG); s = src(); st = 8.0
    im.paste(s.bg.frame(st).resize((W, H), Image.BICUBIC), (0, 0)); im.paste(BGI, (0, 0), vgrad(H, .6, .85))
    im.paste(s.panel.frame(st), (0, 430)); im.paste(BLACK, (0, 0), _topmask); d = ImageDraw.Draw(im)
    d.rectangle([0, 426, W, 429], fill=GOLD); d.rectangle([0, 430 + PANH, W, 433 + PANH], fill=GOLD)
    im.paste(LOGO_IM.resize((64, 64), Image.LANCZOS), (M, 40)); d.text((M + 80, 52), "THE PAKISTAN DAILY", font=HX(34), fill=INK)
    f = AN(118); y = 128
    for ln in ["THE PSL JUST", "OUTBID THE *IPL*"]: draw_rich(d, M, y, ln, f, INK, GOLD); y += 134
    d.rectangle([M, 1080, M + 10, 1140], fill=GOLD); d.text((M + 30, 1072), "$8.4m for Mitchell Marsh", font=TX(56, "Bold"), fill=INK)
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
    with mp.Pool(int(os.environ.get("NP", "3"))) as pool: pool.starmap(SH._scene, list(enumerate(parts)))
    cp = os.path.join(SCR, "cover.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", cover_png, "-t", "0.6", "-vf", f"scale={W}:{H},fps={FPS}"] + ENC + [cp], check=True)
    lst = os.path.join(SCR, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts + [cp]))
    silent = os.path.join(SCR, "silent.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent], check=True)
    DUR = SH.DUR + .6; NAT = SH.start("s3"); FE = SH.start("end")
    # music: under the natural sound for scenes 1-2, full after, fades from the end card to a low floor (never silent)
    mv = f"if(lt(t,{NAT - .3}),0.20,0.42)*if(gt(t,{FE}),max(0.12,1-(t-{FE})/{DUR - FE}),1)"
    fc = [f"[1:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,volume='{mv}':eval=frame[m]",
          f"[2:a]atrim=0:{NAT},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,volume=1.15,afade=t=out:st={NAT - .45}:d=0.45[n]",
          f"[m][n]amix=inputs=2:duration=first:normalize=0,atrim=0:{DUR},loudnorm=I=-15:TP=-1.5,aresample=44100:first_pts=0[a]"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", MUSIC, "-i", MC, "-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", f"{DUR}", "-movflags", "+faststart", out], check=True)
    print("done", round(DUR, 2), "thumbnailOffset_ms", int((SH.DUR + .3) * 1000))
    print("starts", {n: round(SH.start(n), 2) for n, _, _ in SCENES})

if __name__ == "__main__":
    os.makedirs(SCR, exist_ok=True)
    if sys.argv[1] == "stills": SH.stills(SCR, list(map(float, sys.argv[2:]))); sys.exit()
    if sys.argv[1] == "cover": cover(sys.argv[2]); sys.exit()
    if sys.argv[1] == "story": story(sys.argv[2], sys.argv[3]); sys.exit()
    if sys.argv[1] == "info": print(SH.DUR, {n: round(SH.start(n), 2) for n, _, _ in SCENES}); sys.exit()
    render(sys.argv[2], sys.argv[3])
