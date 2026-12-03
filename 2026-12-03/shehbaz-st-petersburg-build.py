"""TPD: PM Shehbaz's last day in Russia (St Petersburg, 3 Dec). No-voiceover, tpdkit v3 house look.
python3 shehbaz-st-petersburg-build.py [stills t ...]"""
import os, sys, subprocess, math
sys.path.insert(0, "/home/claude/tpd_video")
from tpdkit import *
from PIL import Image, ImageDraw, ImageFilter
import clip as CK
ENC[ENC.index("-crf") + 1] = "21"  # keep the MP4 well under 40 MB

FT = "/home/claude/footage/spb"; OUTD = "/home/claude/tpd-media/2026-12-03"; NAME = "shehbaz-st-petersburg"
SCR = "/tmp/claude-0/-home-claude/c9bd23b4-3222-5083-9b99-9a307fa16b2c/scratchpad/spb"
MUSIC = "/home/claude/tpd_video/audio/Undaunted.mp3"
CREDIT = "Video: Prime Minister's Office"; KK = "ST PETERSBURG"
PH = 608  # full 848x478 landscape frame, no side crop (faces stay in frame)
def S(n): return Src(os.path.join(FT, n), ph=PH, sharpen=True)
WR, MQ, TT = S("wreath.mp4"), S("mosque.mp4"), S("tatarstan.mp4")
# separate decoders per scene so the parallel pool never shares a stream
def src(n): return S(n)

TY = PY + PH + 46  # text area top

def stamp(im, t, s, st=0.0):
    """Small location stamp, pops in over the panel's top-left corner."""
    a = clamp(seg(t, st, st + .45)); k = back(a) if a < 1 else 1
    if a <= 0: return
    f = HX(30); w_ = tw(f, s) + 84; h_ = 58; x0, y0 = 36, PY + 22
    lay = Image.new("RGBA", (w_ + 8, h_ + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([0, 0, w_, h_], radius=12, fill=GOLD + (int(250 * clamp(a * 2)),))
    cx, cy = 32, h_ // 2  # map pin
    d.ellipse([cx - 13, cy - 17, cx + 13, cy + 9], fill=BG); d.polygon([(cx - 11, cy - 1), (cx + 11, cy - 1), (cx, cy + 19)], fill=BG)
    d.ellipse([cx - 5, cy - 9, cx + 5, cy + 1], fill=GOLD)
    d.text((58, 11), s, font=f, fill=BG)
    sw, sh = max(1, int(lay.width * k)), max(1, int(lay.height * k)); lay = lay.resize((sw, sh), Image.BICUBIC)
    im.paste(lay, (x0, y0), lay)

def base(im, s, st, t, stp=None, stp_anim=True):
    stage(im, s, st, CREDIT); chrome(im, KK)
    if stp: stamp(im, t, stp, .25 if stp_anim else -1)
    return ImageDraw.Draw(im)

def body(d, t, s, st=.25, size=54, y=None):
    y = y or TY; d.rectangle([40, y + 6, 48, y + 50], fill=ACC)
    return rise(d, 70, y, s, HX(size), t, st, INK, maxw=W - 110, lh=int(size * 1.2))

def mkscene(fname, t0, text=None, stp=None, stp_anim=True, size=54):
    s = src(fname)
    def fn(im, t, D):
        d = base(im, s, t0 + t, t, stp, stp_anim)
        if text: body(d, t, text, size=size)
    return fn

def s_open(im, t, D):
    s = WR_OPEN; d = base(im, s, 36.0 + t, t)
    y = TY - 6; d.rectangle([40, y + 8, 50, y + 160], fill=ACC)
    f = HK(78)
    for i, ln in enumerate(wrap(f, "PM SHEHBAZ'S LAST DAY IN RUSSIA", W - 120)): d.text((72, y + i * 88), ln, font=f, fill=INK)
    rise(d, 72, y + 196, "St Petersburg, Thursday 3 December", TX(38, "SemiBold"), t, .35, GOLD)
WR_OPEN = src("wreath.mp4")

def s_next(im, t, D):
    s = WR_FLAME; stage(im, s, 4.45 + t, CREDIT); chrome(im, KK); d = ImageDraw.Draw(im)
    a = ease(seg(t, .2, .8)); x = 40 + int(220 * (1 - a)); y0 = TY - 20
    if a > 0:
        card(im, (x, y0, x + W - 80, y0 + 330), a, outline=GOLD); d = ImageDraw.Draw(im)
        b = ease(seg(t, .5, 1.0)); d.text((x + 40, y0 + 34), "NEXT", font=HX(34), fill=mix(b, GOLD, CARD))
        d.rectangle([x + 40, y0 + 82, x + 40 + int(110 * b), y0 + 86], fill=mix(b, GOLD, CARD))
        c = ease(seg(t, .8, 1.4)); d.text((x + 36 + int(40 * (1 - c)), y0 + 100), "TEHRAN", font=HK(124), fill=mix(c, INK, CARD))
        e = ease(seg(t, 1.3, 1.9)); d.text((x + 40, y0 + 258 + int(12 * (1 - e))), "18th ECO Summit, Friday 4 December", font=TX(38, "SemiBold"), fill=mix(e, SOFT, CARD))
WR_FLAME = src("wreath.mp4")

def s_end(im, t, D):
    d = ImageDraw.Draw(im); c = ease(seg(t, .1, .7)); lg = LOGO_IM.resize((200, 200), Image.LANCZOS)
    k = .85 + .15 * back(seg(t, .1, .7)); sz = max(1, int(200 * k)); lg = fadeimg(lg.resize((sz, sz), Image.LANCZOS), c)
    im.paste(lg, ((W - sz) // 2, 470 + (200 - sz) // 2), lg)
    e = ease(seg(t, .5, 1.1)); f = HX(58); s = "thepakistandaily.com"
    d.text(((W - tw(f, s)) // 2, 720 + int(16 * (1 - e))), s, font=f, fill=mix(e, INK))

SCENES = [
    ("open", 6.0, s_open),                                                                  # wreath 36.0-42.0
    ("wreath", 7.0, mkscene("wreath.mp4", 62.8, "A wreath at the Motherland Monument, Piskaryovskoye Memorial Cemetery", "STOP 1")),
    ("silence", 7.0, mkscene("wreath.mp4", 85.1, "A moment of silence for the soldiers and civilians who died in the Siege of Leningrad", "STOP 1", False)),
    ("band", 7.0, mkscene("wreath.mp4", 106.0, "The national anthems of Pakistan and Russia were played", "STOP 1", False)),
    ("imam", 7.0, mkscene("mosque.mp4", 6.15, "Petersburg Cathedral Mosque", "STOP 2", size=62)),
    ("brief", 7.0, mkscene("mosque.mp4", 22.1, "The Prime Minister was briefed on the mosque's construction and history", "STOP 2", False)),
    ("pics", 5.0, mkscene("mosque.mp4", 42.0, None, "STOP 2", False)),
    ("tomb", 7.0, mkscene("mosque.mp4", 56.9, "The tomb of Peter the Great, at the Peter and Paul Cathedral", "STOP 3")),
    ("tatar", 7.0, mkscene("tatarstan.mp4", 48.6, "He also met Rustam Minnikhanov, head of Russia's Republic of Tatarstan, and invited a Tatarstan business delegation to the next Pakistan-Russia Business Forum", size=44)),
    ("next", 5.7, s_next),                                                                  # wreath 4.45-10.15
    ("end", 2.5, s_end),
]
SHOW = Show(SCENES)

def make_cover():
    fr = subprocess.run(["ffmpeg", "-v", "error", "-ss", "39.5", "-i", os.path.join(FT, "wreath.mp4"), "-frames:v", "1", "-vf",
                         f"scale={W}:{PH}:flags=lanczos,unsharp=5:5:0.7", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    ph = Image.frombytes("RGB", (W, PH), fr); py = 140
    im = ph.resize((108, 135)).filter(ImageFilter.GaussianBlur(4)).resize((W, H)); im = Image.blend(im, BGI, .7)
    im.paste(ph, (0, py)); ov = CK.overlay("X", CREDIT.replace("Video", "Photo"), py, PH); im.paste(ov, (0, 0), ov)
    d = ImageDraw.Draw(im); top = py + PH + 4; d.rectangle([0, top, W, H], fill=BG); y = top + 50
    f = HK(76); ls = wrap(f, "SHEHBAZ'S LAST DAY IN RUSSIA", W - 120)
    d.rectangle([40, y + 8, 50, y + len(ls) * 86 - 6], fill=ACC)
    for i, ln in enumerate(ls): d.text((72, y + i * 86), ln, font=f, fill=INK)
    y += len(ls) * 86 + 26
    for ln in wrap(TX(38, "SemiBold"), "A wreath, a mosque, a tsar's tomb. Next stop: Tehran", W - 120): d.text((72, y), ln, font=TX(38, "SemiBold"), fill=GOLD); y += 48
    d.text((40, H - 48), "Music: Kevin MacLeod, \"Undaunted\" (CC BY 4.0)", font=TX(18, "Medium"), fill=DIM)
    return im

def _part(i, path): SHOW._scene(i, path)

def render(out, cover_png):
    import multiprocessing as mp
    os.makedirs(SCR, exist_ok=True); parts = [os.path.join(SCR, f"p{i}.mp4") for i in range(len(SCENES))]
    with mp.get_context("fork").Pool(4) as pool: pool.starmap(_part, list(enumerate(parts)))
    cp = os.path.join(SCR, "cover.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", cover_png, "-t", "0.6", "-vf", f"scale={W}:{H},fps={FPS}"] + ENC + [cp], check=True)
    lst = os.path.join(SCR, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts + [cp]))
    silent = os.path.join(SCR, "silent.mp4"); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent], check=True)
    DUR = SHOW.DUR + .6
    # natural sound: one continuous stretch of the wreath ceremony (85.0 s to the end, band + anthems) under the whole video
    fc = (f"[1:a]atrim=85.0:{85.0 + DUR},asetpts=PTS-STARTPTS,aresample=44100,dynaudnorm=f=250,volume=1.0[n];"
          f"[2:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,aresample=44100,volume=0.16,afade=t=out:st={DUR - 2.5}:d=2.5[m];"
          f"[n][m]amix=inputs=2:duration=first:normalize=0,afade=t=out:st={DUR - 1.2}:d=1.2,atrim=0:{DUR},asetpts=PTS-STARTPTS,loudnorm=I=-15:TP=-1.5,aresample=44100[a]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", silent, "-i", os.path.join(FT, "wreath.mp4"), "-i", MUSIC, "-filter_complex", fc,
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-t", f"{DUR}", "-movflags", "+faststart", out], check=True)
    print("done", round(DUR, 2), "cover frame at ms", int((SHOW.DUR + .3) * 1000))

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        SHOW.stills(SCR, [float(x) for x in sys.argv[2:]]); sys.exit()
    cov = make_cover(); cp = os.path.join(OUTD, NAME + "-cover.png"); cov.save(cp)
    CK.story(cov).save(os.path.join(OUTD, NAME + "-story.png"))
    render(os.path.join(OUTD, NAME + ".mp4"), cp)
