"""TPD 28 Nov: Fazl's home sealed, he answers with a Faiz poem (kit v3, full-bleed 4:5, recitation voice bed).
usage: python3 render31_fazl_faiz.py stills t1 t2 ... | cover out.png | story cover.png out.png | render out.mp4 cover.png"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/home/claude/tpd_video")
from tpdkit import *
from tpdkit import _topmask
SCR = "/tmp/claude-0/-home-claude/37e4f5ba-b231-5239-bb92-920998530b68/scratchpad/v31"
FT = "/home/claude/tpd_video/footage/fazl-saga/"
FONTS = "/home/claude/tpd_video/fonts/"
def AN(s): return F_ext(FONTS + "Anton-Regular.ttf", s)
_fe = {}
def F_ext(p, s):
    if (p, s) not in _fe: _fe[(p, s)] = ImageFont.truetype(p, s)
    return _fe[(p, s)]
M = 70  # safe margin
J = lambda n: FT + f"juipakofficial_{n}.mp4"
VOICE = FT + "MoulanaOfficial_2126641018275766305.mp4"
FILL = f"crop=ih*4/5:ih,scale={W}:{H}:flags=lanczos"
def full(path): return Clip(path, FILL, W, H)
PCROP = "176:220:224:50"  # Fazl portrait only: excludes the burned-in verse (left) and the Sargodha mark (bottom-left)
CW, CH = 600, 750
class Portrait:
    def __init__(self):
        self.card = Clip(VOICE, f"crop={PCROP},scale={CW}:{CH}:flags=lanczos,unsharp=5:5:0.9", CW, CH)
        self.bg = Clip(VOICE, f"crop={PCROP},scale=108:135,gblur=sigma=4", 108, 135)
# shots: (clip path, source in, source out)
SH1 = (J("2126350610694074716"), 2.0, 7.0)    # Kohat
SH2 = (J("2126344753625403792"), 38.0, 43.0)  # Karachi
SH3 = (VOICE, 10.0, 18.0)                     # Fazl portrait (video only; voice runs continuously)
SH4 = (J("2126543486568599878"), 10.0, 18.0)  # CCTV, silent
SH5 = (J("2126325668573261830"), 30.0, 38.0)  # Tharparkar
SH6 = (J("2126334278434975932"), 2.0, 9.0)    # Jacobabad
SH7 = (J("2126322912634519668"), 2.0, 9.0)    # North Waziristan
SH8 = (J("2126315213528182876"), 5.0, 13.0)   # Quetta, no audio
C1, C2, C4, C5, C6, C7, C8 = full(SH1[0]), full(SH2[0]), full(SH4[0]), full(SH5[0]), full(SH6[0]), full(SH7[0]), full(SH8[0])
PT = Portrait()
LOW = Image.fromarray(np.clip(np.clip((np.linspace(0, 1, H) - .30) / .55, 0, 1) ** 1.1 * 235, 0, 255).astype(np.uint8)[:, None].repeat(W, 1), "L")

def foot(im, clip, st, zoom=1.0, shade=LOW):
    fr = clip.frame(st)
    if zoom > 1.001:
        zw, zh = int(W * zoom), int(H * zoom); fr = fr.resize((zw, zh), Image.BILINEAR).crop(((zw - W) // 2, (zh - H) // 2, (zw - W) // 2 + W, (zh - H) // 2 + H))
    im.paste(fr, (0, 0)); im.paste(BGI, (0, 0), shade)
def credit(im, s):
    d = ImageDraw.Draw(im); f = TX(25, "SemiBold"); w_ = tw(f, s)
    d.rounded_rectangle([M - 12, H - 84, M + w_ + 12, H - 44], radius=6, fill=(0, 0, 0)); d.text((M, H - 80), s, font=f, fill=(235, 235, 235))
def top(im, kicker=None):
    chrome(im, kicker, GOLD)
def lines(d, y, ls, font, cols, t, start=0, step=.12, dur=.4, lh=None, x=M, slide=60):
    lh = lh or int(font.size * 1.12)
    for i, (ln, c) in enumerate(zip(ls, cols)):
        a = ease(seg(t, start + i * step, start + i * step + dur))
        if a > 0: d.text((x - int(slide * (1 - a)), y + i * lh), ln, font=font, fill=mix(a, c, (12, 14, 20)))
    return y + len(ls) * lh
def wl(font, s, mw=W - 2 * M): return wrap(font, s, mw)

# ---------- scenes ----------
def s1(im, t, D):
    foot(im, C1, SH1[1] + t, 1 + .06 * t / D); d = ImageDraw.Draw(im)
    f = AN(112); a1 = wl(f, "HIS HOME WAS SEALED."); a2 = wl(f, "HE ANSWERED WITH A FAIZ POEM.")
    y = 1225 - (len(a1) + len(a2)) * 122
    lines(d, y, a1 + a2, f, [INK] * len(a1) + [GOLD] * len(a2), t, start=-.12, step=.14, dur=.32, lh=122)
    top(im, "VOICE: MAULANA FAZLUR REHMAN")
    credit(im, "Video: @juipakofficial on X · JUI-F protest, Kohat, 27 Nov")
def s2(im, t, D):
    foot(im, C2, SH2[1] + t, 1.06 - .06 * t / D); d = ImageDraw.Draw(im)
    f2 = TX(54, "Bold"); b = wl(f2, "The video went up on the JUI-F chief's own account")
    y = 1225 - len(b) * 64 - 120
    lines(d, y, ["Saturday, 28 November"], AN(96), [GOLD], t, start=.15)
    lines(d, y + 120, b, f2, [INK] * len(b), t, start=.9, step=.1, lh=64)
    top(im); credit(im, "Video: @juipakofficial on X · JUI-F protest, Karachi, 27 Nov")
def s3(im, t, D):
    st = SH3[1] + t
    im.paste(PT.bg.frame(st).resize((W, H), Image.BICUBIC), (0, 0)); im.paste(BGI, (0, 0), Image.new("L", (W, H), 200))
    fr = PT.card.frame(st); z = 1 + .10 * t / D; zw, zh = int(CW * z), int(CH * z)
    fr = fr.resize((zw, zh), Image.LANCZOS).crop(((zw - CW) // 2, (zh - CH) // 2 - int(20 * t / D), (zw - CW) // 2 + CW, (zh - CH) // 2 - int(20 * t / D) + CH))
    a = ease(seg(t, 0, .4)); x0, y0 = (W - CW) // 2, 150 + int(30 * (1 - a))
    d = ImageDraw.Draw(im); d.rectangle([x0 - 6, y0 - 6, x0 + CW + 5, y0 + CH + 5], fill=GOLD); im.paste(fr, (x0, y0)); d = ImageDraw.Draw(im)
    y = 918
    y = lines(d, y, ["MAULANA FAZLUR REHMAN"], AN(84), [INK], t, start=.3, lh=112)
    y = lines(d, y, ["recites Faiz Ahmed Faiz"], TX(46, "Bold"), [GOLD], t, start=.7, lh=62) + 14
    f = TX(37, "SemiBold"); b = wl(f, "The poem's message: endure a little longer, the days of oppression are numbered.")
    lines(d, y, b, f, [SOFT] * len(b), t, start=2.2, lh=46)
    top(im); credit(im, "Video: @MoulanaOfficial on X")
TL = [(.6, "27 NOV", "JUI-F says Fazl was detained in Lahore. Police deny it."), (3.2, "28 NOV", "CDA seals his Islamabad residence.")]
def s4(im, t, D):
    foot(im, C4, SH4[1] + t, 1 + .05 * t / D); d = ImageDraw.Draw(im)
    a = ease(seg(t, .1, .4)); f = TX(28, "Bold"); s_ = "CCTV released by JUI-F"
    d.rounded_rectangle([M, 160, M + tw(f, s_) + 28 + int(0 * a), 206], radius=6, fill=mix(a, RED)); d.text((M + 14, 166), s_, font=f, fill=mix(a, INK, RED))
    f2 = TX(42, "Bold"); y = 820
    hs = [len(wl(f2, s_, W - 2 * M - 70)) * 52 + 76 for _, _, s_ in TL]
    u = ease(seg(t, .5, 4.2)); d.line([(M + 12, y + 16), (M + 12, y + 16 + int((sum(hs) - 40) * u))], fill=GOLD, width=4)
    for (s0, dt, s_), hh in zip(TL, hs):
        a = ease(seg(t, s0, s0 + .45)); dx = int(50 * (1 - a))
        if a > 0:
            d.ellipse([M, y + 4, M + 24, y + 28], fill=mix(a, GOLD)); d.text((M + 50 + dx, y - 10), dt, font=AN(52), fill=mix(a, GOLD))
            for j, ln in enumerate(wl(f2, s_, W - 2 * M - 70)): d.text((M + 50 + dx, y + 62 + j * 52), ln, font=f2, fill=mix(a, INK))
        y += hh
    top(im); credit(im, "Video: @juipakofficial on X")
TWO = [(.4, "JUI-F SAYS:", "his son Asjad Mahmood was arrested during the sealing.", ACC), (3.0, "ISLAMABAD POLICE SAY:", "he was not arrested.", RED)]
def s5(im, t, D):
    foot(im, C5, SH5[1] + t, 1 + .05 * t / D, shade=vgrad(H, .25, .85, 1.0)); d = ImageDraw.Draw(im)
    y = 560; f = TX(44, "Bold")
    for s0, hd, s_, col in TWO:
        ls = wl(f, s_, W - 2 * M - 70); hh = 100 + len(ls) * 56 + 30
        a = ease(seg(t, s0, s0 + .45)); dx = int((-1 if col == ACC else 1) * 200 * (1 - a))
        if a > 0:
            card(im, (M + dx, y, W - M + dx, y + hh), a, outline=col); d = ImageDraw.Draw(im)
            d.rectangle([M + dx, y + 20, M + dx + 8, y + hh - 20], fill=mix(a, col, CARD))
            d.text((M + 36 + dx, y + 22), hd, font=AN(54), fill=mix(a, col, CARD))
            for j, ln in enumerate(ls): d.text((M + 36 + dx, y + 100 + j * 56), ln, font=f, fill=mix(a, INK, CARD))
        y += hh + 30
    top(im); credit(im, "Video: @juipakofficial on X · JUI-F protest, Tharparkar, 27 Nov")
def s6(im, t, D):
    foot(im, C6, SH6[1] + t, 1.05 - .05 * t / D, shade=vgrad(H, .30, .88, 1.0)); d = ImageDraw.Draw(im)
    y = 420; a = ease(seg(t, .1, .4)); n = int(45000 * ease(seg(t, .2, 2.2)))
    if a > 0:
        s_ = f"{n:,}" + ("+" if n >= 45000 else ""); d.text((M, y + int(20 * (1 - a))), s_, font=AN(170), fill=mix(a, GOLD))
        lines(d, y + 215, ["views on his account within hours"], TX(44, "Bold"), [INK], t, start=.5)
    fq = LORA(50); q = wl(fq, "“Maulana Fazlur Rehman turns out to be a Faiz fan too.”", W - 2 * M - 80)
    a = ease(seg(t, 3.0, 3.5)); y = 780; hh = 50 + len(q) * 64 + 80
    if a > 0:
        card(im, (M, y + int(30 * (1 - a)), W - M, y + int(30 * (1 - a)) + hh), a, outline=GOLD); d = ImageDraw.Draw(im); yy = y + int(30 * (1 - a)) + 34
        for ln in q: d.text((M + 40, yy), ln, font=fq, fill=mix(a, INK, CARD)); yy += 64
        d.text((M + 40, yy + 10), "Hamid Mir, journalist, on X", font=TX(32, "Bold"), fill=mix(a, GOLD, CARD))
    top(im); credit(im, "Video: @juipakofficial on X · JUI-F protest, Jacobabad, 27 Nov")
def s7(im, t, D):
    foot(im, C7, SH7[1] + t, 1 + .06 * t / D); d = ImageDraw.Draw(im)
    f = TX(60, "Bold"); b = wl(f, "His party has protested for days against what it calls *his illegal house arrest.*")
    y = 1225 - len(b) * 72
    for i, ln in enumerate(b):
        a = ease(seg(t, .3 + i * .12, .7 + i * .12))
        if a > 0: draw_rich(d, M - int(60 * (1 - a)), y + i * 72, ln, f, INK, GOLD, a, (12, 14, 20))
    top(im); credit(im, "Video: @juipakofficial on X · JUI-F march, North Waziristan, 27 Nov")
def s8(im, t, D):
    foot(im, C8, SH8[1] + t, 1 + .06 * t / D, shade=vgrad(H, .35, .9, 1.0)); d = ImageDraw.Draw(im)
    f = AN(118); a1 = wl(f, "A POEM ABOUT PATIENCE."); a2 = wl(f, "WHAT IS FAZL SIGNALLING?")
    y = 520
    y = lines(d, y, a1, f, [INK] * len(a1), t, start=.3, lh=130) + 20
    for i, ln in enumerate(a2):
        k = back(seg(t, 1.6 + i * .15, 2.2 + i * .15)); a = ease(seg(t, 1.6 + i * .15, 2.0 + i * .15))
        if a > 0:
            fs = AN(max(20, int(118 * (.7 + .3 * k)))); d.text((M, y + i * 130), ln, font=fs, fill=mix(a, GOLD))
    y += len(a2) * 130 + 30
    lines(d, y, ["Tell us in the comments."], TX(46, "Bold"), [INK], t, start=3.2)
    top(im); credit(im, "Video: @juipakofficial on X · JUI-F protest, Quetta, 27 Nov")
def s9(im, t, D):
    d = ImageDraw.Draw(im); c = ease(seg(t, .2, .8)); lg = LOGO_IM.resize((190, 190), Image.LANCZOS); y = 480 + int(30 * (1 - c))
    im.paste(fadeimg(lg, c), ((W - 190) // 2, y), fadeimg(lg, c)); f = HX(62); s_ = "thepakistandaily.com"
    d.text(((W - tw(f, s_)) // 2, y + 240), s_, font=f, fill=mix(ease(seg(t, .5, 1.1)), INK))
SCENES = [("kohat", 5.0, s1), ("karachi", 5.0, s2), ("portrait", 8.0, s3), ("cctv", 8.0, s4), ("thar", 8.0, s5), ("jacob", 7.0, s6),
          ("nwaz", 7.0, s7), ("quetta", 8.0, s8), ("end", 5.0, s9)]
SH = Show(SCENES)

def cover(path):
    raw = os.path.join(SCR, "cover_src.png"); os.makedirs(SCR, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "12.0", "-i", VOICE, "-frames:v", "1", "-vf", f"crop={PCROP},scale=680:850:flags=lanczos,unsharp=5:5:0.9", raw], check=True)
    pr = Image.open(raw).convert("RGB"); im = pr.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(30)); im.paste(BGI, (0, 0), Image.new("L", (W, H), 205))
    d = ImageDraw.Draw(im); x0, y0 = (W - 680) // 2, 140; d.rectangle([x0 - 6, y0 - 6, x0 + 685, y0 + 855], fill=GOLD); im.paste(pr, (x0, y0))
    g = Image.fromarray(np.clip(np.clip((np.linspace(0, 1, H) - .55) / .2, 0, 1) * 235, 0, 255).astype(np.uint8)[:, None].repeat(W, 1), "L"); im.paste(BGI, (0, 0), g)
    im.paste(BLACK, (0, 0), _topmask); d = ImageDraw.Draw(im)
    im.paste(LOGO_IM.resize((64, 64), Image.LANCZOS), (M, 44)); d.text((M + 80, 56), "THE PAKISTAN DAILY", font=HX(34), fill=INK)
    f = AN(118); a = wl(f, "HOME SEALED."); b = wl(f, "FAZL ANSWERS WITH FAIZ."); y = H - 90 - (len(a) + len(b)) * 128
    for ln in a: d.text((M, y), ln, font=f, fill=INK); y += 128
    for ln in b: d.text((M, y), ln, font=f, fill=GOLD); y += 128
    fc = TX(24); c = "Photo: @MoulanaOfficial on X"; d.text((W - M - tw(fc, c), H - 62), c, font=fc, fill=SOFT)
    im.save(path)
def story(cov, path):
    SW, SHh = 1080, 1920; im = Image.new("RGB", (SW, SHh), BG); c = Image.open(cov).convert("RGB")
    bgc = c.resize((SW, int(SW * 1.25))).filter(ImageFilter.GaussianBlur(40)); im.paste(bgc, (0, (SHh - bgc.height) // 2)); im.paste(Image.new("RGB", (SW, SHh), BG), (0, 0), Image.new("L", (SW, SHh), 190))
    cw = int(SW * .75); ch = int(cw * 1.25); c = c.resize((cw, ch), Image.LANCZOS); x, y = (SW - cw) // 2, 300
    d = ImageDraw.Draw(im); d.rectangle([x - 4, y - 4, x + cw + 3, y + ch + 3], fill=GOLD); im.paste(c, (x, y))
    f = HX(48); s_ = "NEW VIDEO · thepakistandaily"; d.text(((SW - tw(f, s_)) // 2, y + ch + 60), s_, font=f, fill=INK)
    im.save(path)

def render(out, cover_png):
    os.makedirs(SCR, exist_ok=True); parts = [os.path.join(SCR, f"p{i}.mp4") for i in range(len(SCENES))]
    import multiprocessing as mp
    with mp.Pool(5) as pool: pool.starmap(SH._scene, list(enumerate(parts)))
    cp = os.path.join(SCR, "cover.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", cover_png, "-t", "0.6", "-vf", f"scale={W}:{H},fps={FPS}"] + ENC + [cp], check=True)
    lst = os.path.join(SCR, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts + [cp]))
    silent = os.path.join(SCR, "silent.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent], check=True)
    DUR = SH.DUR + .6; st = {n: SH.start(n) for n, _, _ in SCENES}
    ins = ["-i", silent, "-i", "/home/claude/tpd_video/audio/Undaunted.mp3", "-i", VOICE, "-i", VOICE]
    amb = [(SH1, st["kohat"]), (SH2, st["karachi"]), (SH5, st["thar"]), (SH6, st["jacob"]), (SH7, st["nwaz"])]
    for (p, _, _), _ in amb: ins += ["-i", p]
    v2a = st["nwaz"]; V2 = (36.5, 44.5)
    voiced = f"between(t,0,24)+between(t,{v2a:.2f},{v2a + V2[1] - V2[0]:.2f})"
    fc = [f"[1:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,aresample=44100,volume='if({voiced},0.14,0.42)':eval=frame,afade=t=out:st={DUR - 1.2:.2f}:d=1.2[m]",
          # voice A: from source 0 at t=0, full to 22 s, fades out by 26 s
          f"[2:a]atrim=0:26,asetpts=PTS-STARTPTS,aresample=44100,volume=2.0,afade=t=out:st=22:d=4[va]",
          # voice B: from source 36.5 s at scene 7, full level, tail fades into Quetta scene
          f"[3:a]atrim={V2[0]}:{V2[1]},asetpts=PTS-STARTPTS,aresample=44100,volume=2.0,afade=t=in:d=0.3,afade=t=out:st={V2[1] - V2[0] - 1.5}:d=1.5,adelay={int(v2a * 1000)}:all=1[vb]"]
    for i, ((p, a0, a1), at) in enumerate(amb):
        fc.append(f"[{4 + i}:a]atrim={a0}:{a1},asetpts=PTS-STARTPTS,aresample=44100,volume=0.16,afade=t=in:d=0.15,afade=t=out:st={a1 - a0 - .25:.2f}:d=0.25,adelay={int(at * 1000)}:all=1[c{i}]")
    fc.append("[va][vb][m]" + "".join(f"[c{i}]" for i in range(len(amb))) + f"amix=inputs={3 + len(amb)}:duration=longest:normalize=0,atrim=0:{DUR},alimiter=limit=0.89[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p", "-r", str(FPS),
                    "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", f"{DUR}", "-movflags", "+faststart", out], check=True)
    print("starts", {k: round(v, 2) for k, v in st.items()}, "DUR", DUR, "cover still from ms", int(SH.DUR * 1000))

if __name__ == "__main__":
    if sys.argv[1] == "stills": SH.stills(SCR, list(map(float, sys.argv[2:]))); sys.exit()
    if sys.argv[1] == "cover": cover(sys.argv[2]); sys.exit()
    if sys.argv[1] == "story": story(sys.argv[2], sys.argv[3]); sys.exit()
    render(sys.argv[1], sys.argv[2])
