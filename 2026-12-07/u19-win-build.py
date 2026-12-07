"""TPD 7 Dec evening: Pakistan U19 beat England U19 by 5 wickets, captain Farhan Yousaf 101*. No voiceover: PCB footage
(PCB's own X posts) with natural stadium sound under a music bed (Nonstop, Kevin MacLeod, CC BY 4.0), 4:5. Built from render44.
usage: python3 u19-win-build.py prep | stills t1 t2 ... | cover out.png | story cover.png out.png | render out.mp4 cover.png"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/home/claude/tpd_video")
from tpdkit import *
from tpdkit import _topmask
SCR = "/tmp/claude-0/v_u19"
FT = "/home/claude/tpd_video/ft/"
V = {k: FT + f"u19win_{k}.mp4" for k in range(1, 7)}
V7A, V7B = SCR + "/s7a.mp4", SCR + "/s7b.mp4"   # u19win_7 (4K) 0-7.6 s and 48-55.6 s, pre-scaled to 1920x1080 by `prep`
MUSIC = "/home/claude/tpd_video/audio/Nonstop.mp3"
FONTS = "/home/claude/tpd_video/fonts/"
_fe = {}
def AN(s):
    if s not in _fe: _fe[s] = ImageFont.truetype(FONTS + "Anton-Regular.ttf", s)
    return _fe[s]
M = 70; TB = (12, 14, 20)
KICK = "PAKISTAN U19 v ENGLAND U19"
CR = "Video: PCB"
# crops stay clear of the scorebug / lower-third (y > ~895) and the series badge (x < 170, y < 150); 1250x880 -> panel 1080x760
C = "1250:880:335:0"
_s = {}
def src(key):
    if key not in _s:
        _s[key] = {"s1": lambda: Src(V[1], crop="1250:694:335:110", ph=600, sharpen=True),
                   "7a": lambda: Src(V7A, crop="1250:880:300:110", ph=760),
                   "7b": lambda: Src(V7B, crop="1250:880:300:110", ph=760)}.get(key, lambda: Src(V[int(key)], crop=C, ph=760, sharpen=True))()
    return _s[key]
def credit(im, s=CR):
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
def pop(im, x, y, s, font, t, start, col=GOLD):
    """Pop-in (scale overshoot) for a big Anton word."""
    k = seg(t, start, start + .35)
    if k <= 0: return
    sc = back(k); bw, bh = int(tw(font, s) + 20), int(font.size * 1.5)
    lay = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); ImageDraw.Draw(lay).text((6, 0), s, font=font, fill=col + (255,))
    if abs(sc - 1) > .01:
        zw, zh = max(1, int(bw * sc)), max(1, int(bh * sc)); lay = lay.resize((zw, zh), Image.BILINEAR)
        x -= (zw - bw) // 2; y -= (zh - bh) // 2
    im.paste(lay, (x, y), lay)

# ---------- scenes: (source key, source in, duration) ----------
IN = {"s1": 14.0, "s2": 0.0, "s3": 0.0, "s4": 0.0, "s5": 1.0, "s6": 24.0, "s7": 0.0, "s8": 8.5, "s9": 0.0, "s10": 0.0}
def foot(im, key, sk, t, D, z=.08):
    y = stage(im, src(key), IN[sk] + t, zoom=1 + z * t / D); top(im); credit(im); return y
def s1(im, t, D):
    y = foot(im, "s1", "s1", t, D, .06); d = ImageDraw.Draw(im)
    # key fact is fully on screen at frame 1 (no fade-in), a slight settle only
    k = ease(seg(t, 0, .5)); f = AN(250); s_ = "101*"
    d.text((M - 4, y + 4 - int(10 * (1 - k))), s_, font=f, fill=GOLD)
    x2 = M + tw(f, s_) + 30; d.rectangle([x2, y + 100, x2 + 10, y + 300], fill=GOLD)
    f2 = HX(50)
    for i, ln in enumerate(wl(f2, "Captain Farhan Yousaf's century beats England", W - x2 - 40 - M)):
        draw_rich(d, x2 + 34, y + 90 + i * 60, ln, f2, INK, GOLD, 1.0, TB)
def txt1(sk, key, line, size=64):
    def fn(im, t, D):
        y = foot(im, key, sk, t, D); d = ImageDraw.Draw(im); bar(d, M, y + 40, t, .2, w=160, h=8)
        rl(d, y + 70, wl(HX(size), line), HX(size), t, .35, lh=int(size * 1.15))
    return fn
def txt2(sk, key, l1, l2):
    def fn(im, t, D):
        y = foot(im, key, sk, t, D); d = ImageDraw.Draw(im); bar(d, M, y + 36, t, .2, w=160, h=8)
        yy = rl(d, y + 62, wl(HX(56), l1), HX(56), t, .35, lh=64)
        rl(d, yy + 18, wl(TX(40, "SemiBold"), l2), TX(40, "SemiBold"), t, 1.4, lh=50, col=SOFT)
    return fn
def s5(im, t, D):
    y = foot(im, "5", "s5", t, D); d = ImageDraw.Draw(im); bar(d, M, y + 40, t, .2, w=160, h=8)
    f = HX(64); rl(d, y + 70, ["The captain reaches"], f, t, .35); pop(im, M + tw(f, "The captain reaches ") - 6, y + 52, "50", AN(110), t, .9)
def s8(im, t, D):
    y = foot(im, "3", "s8", t, D); d = ImageDraw.Draw(im)
    a = ease(seg(t, .2, .55)); f = AN(118); s_ = "WON BY 5 WICKETS"; w_ = tw(f, s_)
    d.rectangle([0, y + 40, int((M + w_ + 34) * a), y + 220], fill=GRN2)
    if a > .6: pop(im, M - 6, y + 40, s_, f, t, .45, col=INK)
def s11(im, t, D):
    d = ImageDraw.Draw(im); c = ease(seg(t, .2, .8)); lg = LOGO_IM.resize((190, 190), Image.LANCZOS); y = 480 + int(30 * (1 - c))
    im.paste(fadeimg(lg, c), ((W - 190) // 2, y), fadeimg(lg, c)); f = HX(62); s_ = "thepakistandaily.com"
    d.text(((W - tw(f, s_)) // 2, y + 240), s_, font=f, fill=mix(ease(seg(t, .5, 1.1)), INK))
SCENES = [("s1", 7.5, s1),
          ("s2", 7.5, txt1("s2", "2", "8 fours, 3 sixes", 72)),
          ("s3", 7.0, txt1("s3", "4", "Chasing 211 in 45 overs")),
          ("s4", 7.5, txt1("s4", "6", "Openers Usman Khan 28, Hayam Khan 20", 60)),
          ("s5", 7.0, s5),
          ("s6", 7.5, txt1("s6", "1", "101 not out off 86 balls")),
          ("s7", 7.0, txt1("s7", "3", "213-5 in the 38th over")),
          ("s8", 7.0, s8),
          ("s9", 7.5, txt2("s9", "7a", "England 210-8 in 45 overs", "Farhan Ahmed 54 · Hammad Aziz 3 wickets")),
          ("s10", 7.5, txt2("s10", "7b", "Pakistan lead the series 1-0", "First one-day was washed out")),
          ("end", 3.0, s11)]
SH = Show(SCENES)
# natural sound: (file, source in, source out, timeline at) - same segments as the pictures
NAT = [(V[1], 14.0, 21.5, 0), (V[2], 0, 7.5, 0), (V[4], 0, 7.0, 0), (V[6], 0, 7.5, 0), (V[5], 1.0, 8.0, 0), (V[1], 24.0, 31.5, 0),
       (V[3], 0, 7.0, 0), (V[3], 8.5, 15.5, 0), (V7A, 0, 7.5, 0), (V7B, 0, 7.5, 0)]
NAT = [(p, a, b, SH.ST[i]) for i, (p, a, b, _) in enumerate(NAT)]

def cover(path):
    im = Image.new("RGB", (W, H), BG)
    fr = os.path.join(SCR, "cov_src.png")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "18.6", "-i", V[1], "-frames:v", "1", "-vf", "crop=1200:778:250:40", fr], check=True)
    ph = Image.open(fr).convert("RGB"); bg = ph.resize((108, 135)).filter(ImageFilter.GaussianBlur(3)).resize((W, H)); im.paste(bg, (0, 0)); im.paste(BGI, (0, 0), SHADE)
    ph = ph.resize((W, 700), Image.LANCZOS); im.paste(ph, (0, 140)); d = ImageDraw.Draw(im)
    d.rectangle([0, 136, W, 139], fill=(0, 0, 0)); d.rectangle([0, 840, W, 843], fill=(0, 0, 0))
    im.paste(BLACK, (0, 0), _topmask); d = ImageDraw.Draw(im)
    im.paste(LOGO_IM.resize((64, 64), Image.LANCZOS), (M, 40)); d.text((M + 80, 52), "THE PAKISTAN DAILY", font=HX(34), fill=INK)
    f = AN(250); d.text((M - 4, 830), "101*", font=f, fill=GOLD)
    x2 = M + tw(f, "101*") + 30; d.rectangle([x2, 905, x2 + 10, 1150], fill=GOLD); y = 890
    for ln in wl(AN(78), "CAPTAIN'S CENTURY BEATS ENGLAND", W - x2 - 34 - M): d.text((x2 + 34, y), ln, font=AN(78), fill=INK); y += 92
    f3 = TX(30, "Bold"); s_ = KICK; d.rounded_rectangle([M, 1200, M + tw(f3, s_) + 30, 1252], radius=8, fill=GOLD); d.text((M + 15, 1208), s_, font=f3, fill=BG)
    d.text((M, H - 64), "Video: PCB", font=TX(24), fill=SOFT)
    im.save(path)
def story(cov, path):
    # layout as clip.py story(): blurred dark bg, card at 75% width, centred, thin black frame
    cover = Image.open(cov).convert("RGB")
    st = cover.resize((1080, 1350)).resize((108, 192)).filter(ImageFilter.GaussianBlur(6)).resize((1080, 1920))
    st = Image.blend(st, Image.new("RGB", (1080, 1920), BG), .62)
    cw = 810; ch = int(cw * H / W); card = cover.resize((cw, ch), Image.LANCZOS)
    ImageDraw.Draw(st).rectangle([135 - 3, (1920 - ch) // 2 - 3, 135 + cw + 2, (1920 - ch) // 2 + ch + 2], fill=(0, 0, 0))
    st.paste(card, (135, (1920 - ch) // 2)); st.save(path)

ENC2 = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", str(FPS)]
ENC[:] = ENC2   # tpdkit Show._scene uses this list; spec asks -preset veryfast
def prep():
    for out, ss in ((V7A, 0), (V7B, 48)):
        if not os.path.exists(out): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(ss), "-t", "7.6", "-i", FT + "u19win_7.mp4", "-vf", "scale=1920:1080", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "16", "-c:a", "aac", "-b:a", "192k", out], check=True)
def _rs(i, p): SH._scene(i, p)   # module-level so the pool pickles it (scene fns are closures)
def render(out, cover_png):
    import multiprocessing as mp
    prep(); parts = [os.path.join(SCR, f"p{i}.mp4") for i in range(len(SCENES))]
    with mp.Pool(6) as pool: pool.starmap(_rs, list(enumerate(parts)))
    cp = os.path.join(SCR, "cover.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", cover_png, "-t", "0.6", "-vf", f"scale={W}:{H},fps={FPS}"] + ENC + [cp], check=True)
    lst = os.path.join(SCR, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts + [cp]))
    silent = os.path.join(SCR, "silent.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent], check=True)
    DUR = SH.DUR + .6; ins = ["-i", silent, "-i", MUSIC]
    for p_, *_ in NAT: ins += ["-i", p_]
    # music from t=0 (Nonstop has no silent intro), ~-20 dB under the natural sound; louder alone on the end card
    E = SH.start("end")
    fc = [f"[1:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,volume='if(lt(t,{E - .3}),0.10,0.45)':eval=frame,afade=t=out:st={DUR - 1.8}:d=1.8[m]"]
    for i, (p_, b0, b1, a) in enumerate(NAT):
        fc.append(f"[{2 + i}:a]atrim={b0}:{b1 + .25},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,volume=1.0,afade=t=in:d={0.01 if i == 0 else 0.15},afade=t=out:st={b1 - b0:.2f}:d=0.25,adelay={int(a * 1000)}:all=1[b{i}]")
    fc.append("[m]" + "".join(f"[b{i}]" for i in range(len(NAT))) + f"amix=inputs={len(NAT) + 1}:duration=first:normalize=0,atrim=0:{DUR},loudnorm=I=-15:TP=-1.5,aresample=44100:first_pts=0[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", f"{DUR}", "-movflags", "+faststart", out], check=True)
    print("done", round(DUR, 2), "thumbnailOffset_ms", int(SH.DUR * 1000))
    for n, _, _ in SCENES: print(n, round(SH.start(n), 2))

if __name__ == "__main__":
    os.makedirs(SCR, exist_ok=True)
    if sys.argv[1] == "prep": prep(); sys.exit()
    if sys.argv[1] == "stills": SH.stills(SCR, list(map(float, sys.argv[2:]))); sys.exit()
    if sys.argv[1] == "cover": cover(sys.argv[2]); sys.exit()
    if sys.argv[1] == "story": story(sys.argv[2], sys.argv[3]); sys.exit()
    render(sys.argv[2], sys.argv[3])
