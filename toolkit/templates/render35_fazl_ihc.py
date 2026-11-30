"""TPD 30 Nov: Fazl's home sealed, sons go to IHC; Haideri + Kamran Murtaza bites (kit v3, full-bleed 4:5, x mode).
Built from templates/render33_shehbaz.py. usage: python3 render35_fazl_ihc.py stills t1 t2 ... | cover out.png | story cover.png out.png | render out.mp4 cover.png"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/home/claude/tpd_video")
from tpdkit import *
from tpdkit import _topmask
SCR = "/tmp/claude-0/-home-claude/3cb15aac-7ec0-5ef9-bd73-e4cc15535951/scratchpad/p35"
FT = "/home/claude/tpd_video/footage/2026-11-30-evening/"
FONTS = "/home/claude/tpd_video/fonts/"
KM = FT + "juipakofficial_2127349257678028938.mp4"; IHC = FT + "juipakofficial_2127349291953897645.mp4"
def AN(s): return F_ext(FONTS + "Anton-Regular.ttf", s)
_fe = {}
def F_ext(p, s):
    if (p, s) not in _fe: _fe[(p, s)] = ImageFont.truetype(p, s)
    return _fe[(p, s)]
M = 70  # safe margin
CRED = "Video: JUI-F on X"; KICK = "FAZL'S HOME SEALED"
# pre-cut segments (made by prep()): bite A starts at KM 269.05 (Haideri's first word; 267.0-269.19 is silence),
# bite B = KM 135.0-152.4; IHC angles slowed slightly to fill.
A0, A1 = 269.05, 308.25; B0, B1 = 135.0, 152.4
KMA, KMB = SCR + "/kma.mp4", SCR + "/kmb.mp4"
IH1, IH2, IH3 = SCR + "/ihc1.mp4", SCR + "/ihc2.mp4", SCR + "/ihc3.mp4"
CUTS = [(KMA, ["-ss", f"{A0}", "-i", KM, "-t", "39.6"], True), (KMB, ["-ss", f"{B0}", "-i", KM, "-t", "17.8"], True),
        (IH1, ["-ss", "0.3", "-t", "4.8", "-i", IHC, "-vf", "setpts=1.3125*PTS,fps=30"], False),
        (IH2, ["-ss", "6.0", "-t", "5.3", "-i", IHC, "-vf", "setpts=1.2642*PTS,fps=30"], False),
        (IH3, ["-ss", "12.95", "-t", "4.6", "-i", IHC, "-vf", "setpts=1.7609*PTS,fps=30"], False)]
def prep():
    os.makedirs(SCR, exist_ok=True)
    for out, args, aud in CUTS:
        if not os.path.exists(out):
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + args + ["-c:v", "libx264", "-crf", "14", "-preset", "fast"] + (["-c:a", "aac", "-b:a", "192k"] if aud else ["-an"]) + [out], check=True)
prep()
def crop(path, c, sharp=False): return Clip(path, f"crop={c},scale={W}:{H}:flags=lanczos" + (",unsharp=5:5:0.8" if sharp else ""), W, H)
C1 = crop(KMA, "544:680:148:40")             # S1 medium on Haideri
C3 = crop(KMA, "352:440:244:66", True)        # S3 tight on Haideri's face and turban
C9 = crop(KMB, "544:680:398:20")              # S9 medium on Murtaza
S4 = Src(KMA, ph=608)                          # S4 full 16:9 two-shot in the media box
S2, S6 = Src(IH1, ph=700), Src(IH2, ph=700)
S7 = Src(IH3, ph=640)
LOW = Image.fromarray(np.clip(np.clip((np.linspace(0, 1, H) - .30) / .55, 0, 1) ** 1.1 * 235, 0, 255).astype(np.uint8)[:, None].repeat(W, 1), "L")

def foot(im, clip, st, zoom=1.0, shade=LOW):
    fr = clip.frame(st)
    if zoom > 1.001:
        zw, zh = int(W * zoom), int(H * zoom); fr = fr.resize((zw, zh), Image.BILINEAR).crop(((zw - W) // 2, (zh - H) // 2, (zw - W) // 2 + W, (zh - H) // 2 + H))
    im.paste(fr, (0, 0)); im.paste(BGI, (0, 0), shade)
def credit(im, s=CRED):
    d = ImageDraw.Draw(im); f = TX(25, "SemiBold"); w_ = tw(f, s)
    d.rounded_rectangle([M - 12, H - 84, M + w_ + 12, H - 44], radius=6, fill=(0, 0, 0)); d.text((M, H - 80), s, font=f, fill=(235, 235, 235))
def top(im): chrome(im, KICK, GOLD)
def lines(d, y, ls, font, cols, t, start=0, step=.12, dur=.4, lh=None, x=M, slide=60):
    lh = lh or int(font.size * 1.12)
    for i, (ln, c) in enumerate(zip(ls, cols)):
        a = ease(seg(t, start + i * step, start + i * step + dur))
        if a > 0: d.text((x - int(slide * (1 - a)), y + i * lh), ln, font=font, fill=mix(a, c, (12, 14, 20)))
    return y + len(ls) * lh
def wl(font, s, mw=W - 2 * M): return wrap(font, s, mw)
TB = (12, 14, 20)
def bar(d, x, y, t, start, w=150, h=10, col=GOLD):
    a = ease(seg(t, start, start + .5))
    if a > 0: d.rectangle([x, y, x + int(w * a), y + h], fill=col)
def rich_lines(d, y, ls, font, t, start, step=.12, dur=.4, lh=None, col=INK, slide=60):
    lh = lh or int(font.size * 1.12)
    for i, ln in enumerate(ls):
        a = ease(seg(t, start + i * step, start + i * step + dur))
        if a > 0: draw_rich(d, M - int(slide * (1 - a)), y + i * lh, ln, font, col, GOLD, a, TB)
    return y + len(ls) * lh
def tag(im, d, x, y, s, t, start=.2, col=GOLD):
    a = ease(seg(t, start, start + .4)); f = TX(26, "Bold"); w_ = tw(f, s) + 32
    if a > 0:
        d.rounded_rectangle([x, y, x + int(w_ * a), y + 46], radius=6, fill=(0, 0, 0))
        d.rectangle([x, y, x + 6, y + 46], fill=col)
        if a > .6: d.text((x + 18, y + 9), s, font=f, fill=mix((a - .6) / .4, INK, (0, 0, 0)))

# ---------- timeline (video seconds) ----------
DURS = [("s1", 7.8), ("s2", 6.2), ("s3", 6.7), ("s4", 6.2), ("s5", 6.2), ("s6", 6.1), ("s7", 8.0), ("s8", 8.5), ("s9", 8.2), ("s10", 9.2), ("end", 3.5)]
ST = dict(zip([n for n, _ in DURS], np.cumsum([0] + [d for _, d in DURS])[:-1].tolist()))
TB_ = ST["s9"]  # bite B starts with S9
SUBS = [(0.0, 3.6, "We saw Zia-ul-Haq's martial law."), (3.6, 7.0, "People were even flogged."),
        (7.6, 12.4, "Then we saw Musharraf's martial law too."),
        (13.3, 16.4, "We were arrested as well."), (16.4, 20.2, "But such insolence, such shamelessness,"), (20.2, 25.7, "we have never seen:"),
        (27.4, 33.4, "that they come to the home of a peaceful party's leader,"), (33.4, 39.15, "shut it, seal it, and enter the house."),
        (TB_ + .2, TB_ + 2.6, "He is in Multan."), (TB_ + 2.6, TB_ + 6.5, "He was picked up near Rahim Yar Khan,"), (TB_ + 6.5, TB_ + 9.3, "arrested, and taken to Multan."),
        (TB_ + 9.3, TB_ + 13.4, "Inside the house he is free to move around."), (TB_ + 13.4, TB_ + 17.3, "But he cannot step outside.")]
SF = HX(56); SLH = 70; SBOT = H - 112
for _, _, s_ in SUBS: assert len(wrap(SF, s_, W - 2 * M - 40)) <= 2, s_
def subtitle(im, T):
    for a0, a1, s in SUBS:
        if a0 <= T < a1:
            k = 1.0 if a0 == 0 else ease(seg(T, a0, a0 + .2)); ls = wrap(SF, s, W - 2 * M - 40)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); y0 = SBOT - len(ls) * SLH
            for i, ln in enumerate(ls):
                w_ = tw(SF, ln); x = (W - w_) // 2; y = y0 + i * SLH + int(10 * (1 - k))
                d.rounded_rectangle([x - 18, y - 6, x + w_ + 18, y + SLH - 4], radius=8, fill=(0, 0, 0, int(190 * k)))
                d.text((x, y), ln, font=SF, fill=(255, 255, 255, int(255 * k)))
            im.paste(lay, (0, 0), lay)
class ShowSub(Show):
    """Subtitles go on top of the finished frame (after scene transitions), keyed to absolute video time."""
    def frame(self, i, tl):
        im = Show.frame(self, i, tl); subtitle(im, self.ST[i] + tl); return im

# ---------- scenes ----------
def s1(im, t, D):
    foot(im, C1, t, 1.0 + .07 * t / D); d = ImageDraw.Draw(im)
    f = AN(92); q = ["“Such shamelessness,", "*we have never seen”*"]; lh = 102
    y = 655
    rich_lines(d, y, q, f, t, -.45, step=.08, dur=.5, lh=lh)
    yb = y + len(q) * lh + 44; a = ease(seg(t, -.3, .2)); d.rectangle([M, yb + 4, M + 8, yb + 84], fill=mix(a, GOLD, TB))
    lines(d, yb, ["MAULANA ABDUL GHAFOOR HAIDERI"], TX(36, "Bold"), [INK], t, start=-.3, x=M + 26)
    lines(d, yb + 46, ["JUI-F secretary general, at the Islamabad High Court, 30 Nov"], TX(27, "SemiBold"), [SOFT], t, start=-.2, x=M + 26)
    top(im); credit(im)
def panel_scene(im, src, st, t, D, z0=1.0, z1=1.06):
    backdrop(im, src, st); return panel(im, src, st, None, y=PY + 10, zoom=z0 + (z1 - z0) * t / D)
def s2(im, t, D):
    y = panel_scene(im, S2, t, t, D); d = ImageDraw.Draw(im)
    tag(im, d, M, y + 30, "ISLAMABAD HIGH COURT, MONDAY", t, .25); top(im); credit(im)
def s3(im, t, D):
    foot(im, C3, ST["s3"] + t, 1.0 + .05 * t / D, shade=vgrad(H, 0, .85, 2.2)); top(im); credit(im)
def s4(im, t, D):
    st = ST["s4"] + t; backdrop(im, S4, st); panel(im, S4, st, None, y=PY + 60, zoom=1.0)
    top(im); credit(im)
def stripes(im, t, col=(18, 24, 36)):
    d = ImageDraw.Draw(im); off = int(t * 40) % 80
    for x in range(-H, W + 80, 80): d.line([(x + off, 0), (x + off + H, H)], fill=col, width=18)
def s5(im, t, D):
    stripes(im, t); d = ImageDraw.Draw(im); y = 300
    tag(im, d, M, y, "SATURDAY, 28 NOV", t, .15, RED)
    f = AN(112); ls = wl(f, "CDA SEALS MAULANA FAZLUR REHMAN'S ISLAMABAD HOME"); lh = 122; y += 90
    for i, ln in enumerate(ls):
        s0 = .55 + i * .3; k = back(seg(t, s0, s0 + .45)); a = ease(seg(t, s0, s0 + .25))
        if a <= 0: continue
        sc = 1.35 - .35 * k; fs = AN(max(20, int(112 * sc))); col = GOLD if "SEALS" in ln else INK
        d.text((M - int((sc - 1) * 60), y + i * lh - int((sc - 1) * 50)), ln, font=fs, fill=mix(a, col, BG))
    bar(d, M, y + len(ls) * lh + 24, t, .55 + len(ls) * .3 + .2, w=320, h=10, col=RED)
    top(im)
def s6(im, t, D):
    y = panel_scene(im, S6, t, t, D, 1.06, 1.0); top(im); credit(im)
def s7(im, t, D):
    st = t; backdrop(im, S7, st); y = panel(im, S7, st, None, y=PY + 10, zoom=1.0 + .07 * t / D); d = ImageDraw.Draw(im)
    y += 40; tag(im, d, M, y, "TODAY", t, .2); y += 76
    y = rise(d, M, y, "His sons take the sealing to court", HX(64), t, .5, INK, W - 2 * M) + 14
    bar(d, M, y, t, 1.1, w=200, h=8); y += 30
    rise(d, M, y, "Anas and Asjad Mehmood have petitioned the Islamabad High Court against the order.", TX(38, "SemiBold"), t, 1.4, SOFT, W - 2 * M)
    top(im); credit(im)
EVENTS = [("30 OCT", "CDA notice over alleged encroachments at the house", .6), ("28 NOV", "CDA seals the house", 2.1),
          ("29 NOV", "JUI-F says Fazl has been detained; Punjab government denies it", 3.6), ("30 NOV", "His sons go to the Islamabad High Court", 5.1)]
def s8(im, t, D):
    stripes(im, t * .5, (14, 19, 29)); d = ImageDraw.Draw(im); y = 210
    y = lines(d, y, ["HOW IT GOT HERE"], AN(96), [GOLD], t, start=.05) + 10; bar(d, M, y, t, .3, w=260, h=8); y += 60
    x0 = M + 20; gap = 230; p = ease(seg(t, .4, 5.4))
    d.line([(x0, y + 22), (x0, y + 22 + (len(EVENTS) - 1) * gap * p)], fill=(70, 82, 104), width=6)
    for i, (dt, s_, s0) in enumerate(EVENTS):
        b = ease(seg(t, s0, s0 + .5)); yy = y + i * gap; last = i == len(EVENTS) - 1
        if b <= 0: continue
        c = RED if last else GOLD; r = 16 * back(seg(t, s0, s0 + .4)) + (5 * abs(math.sin(t * 3)) if last and t > s0 + .5 else 0)
        d.ellipse([x0 - r, yy + 22 - r, x0 + r, yy + 22 + r], fill=mix(b, c))
        d.text((x0 + 50 + int(30 * (1 - b)), yy), dt, font=TX(34, "Bold"), fill=mix(b, c))
        for j, ln in enumerate(wrap(TX(44, "Bold"), s_, W - x0 - 50 - M)[:3]):
            d.text((x0 + 50 + int(40 * (1 - b)), yy + 48 + j * 54), ln, font=TX(44, "Bold"), fill=mix(b, INK))
    top(im)
def s9(im, t, D):
    foot(im, C9, t, 1.02 + .06 * t / D); d = ImageDraw.Draw(im)
    tag(im, d, M, 760, "ON WHERE FAZL IS NOW", t, .3)
    yb = 860; a = ease(seg(t, .2, .6)); d.rectangle([M, yb + 4, M + 8, yb + 84], fill=mix(a, GOLD, TB))
    lines(d, yb, ["SENATOR KAMRAN MURTAZA"], TX(40, "Bold"), [INK], t, start=.2, x=M + 26)
    lines(d, yb + 50, ["JUI-F, counsel in the petition"], TX(29, "SemiBold"), [SOFT], t, start=.35, x=M + 26)
    top(im); credit(im)
def s10(im, t, D):
    stripes(im, t); d = ImageDraw.Draw(im)
    for i, (hd, body, col, s0) in enumerate([("JUI-F SAYS", "Fazl is under house arrest in Multan", ACC, .3), ("THE GOVERNMENT SAYS", "He has not been detained", RED, 2.2)]):
        y = 230 + i * 360; a = ease(seg(t, s0, s0 + .5)); dx = int((1 - a) * (300 if i == 0 else -300))
        if a <= 0: continue
        card(im, (M + dx, y, W - M + dx, y + 320), a, outline=col); d = ImageDraw.Draw(im)
        k = ease(seg(t, s0 + .3, s0 + .7)); f = TX(32, "Bold"); w_ = tw(f, hd) + 36
        if k > 0: d.rounded_rectangle([M + 40 + dx, y + 36, M + 40 + dx + int(w_ * k), y + 88], radius=8, fill=col)
        if k > .7: d.text((M + 58 + dx, y + 44), hd, font=f, fill=INK)
        rise(d, M + 40 + dx, y + 120, body, AN(76), t, s0 + .5, INK, W - 2 * M - 80, 86, bg=CARD)
    top(im)
def s_end(im, t, D):
    d = ImageDraw.Draw(im); c = ease(seg(t, .1, .7)); lg = LOGO_IM.resize((190, 190), Image.LANCZOS); y = 480 + int(30 * (1 - c))
    im.paste(fadeimg(lg, c), ((W - 190) // 2, y), fadeimg(lg, c)); f = HX(62); s_ = "thepakistandaily.com"
    d.text(((W - tw(f, s_)) // 2, y + 240), s_, font=f, fill=mix(ease(seg(t, .4, 1.0)), INK))
FN = dict(s1=s1, s2=s2, s3=s3, s4=s4, s5=s5, s6=s6, s7=s7, s8=s8, s9=s9, s10=s10, end=s_end)
SCENES = [(n, d, FN[n]) for n, d in DURS]
SH = ShowSub(SCENES)

def cover(path, at=292.0):
    raw = os.path.join(SCR, "cover_src.png"); os.makedirs(SCR, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{at}", "-i", KM, "-frames:v", "1", "-vf", f"crop=520:650:160:40,scale={W}:{H}:flags=lanczos,unsharp=5:5:0.8", raw], check=True)
    im = Image.open(raw).convert("RGB")
    g = Image.fromarray(np.clip(np.clip((np.linspace(0, 1, H) - .38) / .3, 0, 1) * 240, 0, 255).astype(np.uint8)[:, None].repeat(W, 1), "L"); im.paste(BGI, (0, 0), g)
    im.paste(BLACK, (0, 0), _topmask); d = ImageDraw.Draw(im)
    im.paste(LOGO_IM.resize((64, 64), Image.LANCZOS), (M, 44)); d.text((M + 80, 56), "THE PAKISTAN DAILY", font=HX(34), fill=INK)
    fk = TX(28, "Bold"); kw = tw(fk, KICK) + 32
    f = AN(92); q = ["“Such shamelessness,", "*we have never seen”*"]; sl = wl(TX(40, "Bold"), "JUI-F's Haideri as Fazl's sons take the sealing to court", W - 2 * M - 30)
    y = H - 100 - len(sl) * 50 - 30 - len(q) * 134 - 70
    d.rounded_rectangle([M, y, M + kw, y + 48], radius=8, fill=GOLD); d.text((M + 16, y + 8), KICK, font=fk, fill=BG); y += 70
    for ln in q: draw_rich(d, M, y, ln, f, INK, GOLD); y += 134
    y += 22
    d.rectangle([M, y + 22, M + 8, y + 22 + len(sl) * 50 - 10], fill=GOLD)
    for ln in sl: d.text((M + 28, y + 16), ln, font=TX(40, "Bold"), fill=INK); y += 50
    d.text((M, H - 62), CRED, font=TX(24), fill=SOFT)
    for ln in q: assert tw(f, ln.replace("*", "")) <= W - 2 * M, ln
    im.save(path)
def story(cov, path):
    """Matches toolkit clip.py story(): blurred cover on the dark brand background, card at 75% width centred; logo above."""
    c = Image.open(cov).convert("RGB")
    st = c.resize((1080, 1350)).resize((108, 192)).filter(ImageFilter.GaussianBlur(6)).resize((1080, 1920))
    st = Image.blend(st, Image.new("RGB", (1080, 1920), BG), .62)
    cw = 810; ch = int(cw * H / W); cd = c.resize((cw, ch), Image.LANCZOS); y0 = (1920 - ch) // 2
    d = ImageDraw.Draw(st); d.rectangle([135 - 3, y0 - 3, 135 + cw + 2, y0 + ch + 2], fill=(0, 0, 0)); st.paste(cd, (135, y0))
    f = HX(34); s_ = "THE PAKISTAN DAILY"; lw = 64 + 16 + tw(f, s_); x = (1080 - lw) // 2; ly = y0 - 110
    st.paste(LOGO_IM.resize((64, 64), Image.LANCZOS), (x, ly)); d.text((x + 80, ly + 12), s_, font=f, fill=INK)
    st.save(path)

def render(out, cover_png):
    bites = [(KMA, 0.0, A1 - A0, ST["s1"]), (KMB, 0.0, B1 - B0, ST["s9"])]
    SH.render(out, cover_png, SCR, "/home/claude/tpd_video/audio/DarkTimes.mp3", bites, mvol=(.08, .22))
    remix(out, bites)
    print("starts", {n: round(v, 2) for n, v in ST.items()}, "DUR", round(SH.DUR + .6, 2), "thumbnailOffset_ms", int((SH.DUR + .3) * 1000))
def remix(out, bites, music="/home/claude/tpd_video/audio/DarkTimes.mp3", mvol=(.08, .22)):
    """Same mix as Show.render but with a short 0.8 s music fade, so the last 2 s window is not near-silent."""
    silent = os.path.join(SCR, "silent.mp4"); DUR = SH.DUR + .6; tmp = out + ".tmp.mp4"; ins = ["-i", silent, "-i", music]
    for p_, *_ in bites: ins += ["-i", p_]
    duck = "+".join(f"between(t,{a:.2f},{a + (b1 - b0):.2f})" for _, b0, b1, a in bites)
    fc = [f"[1:a]atrim=0:{DUR},volume='if({duck},{mvol[0]},{mvol[1]})':eval=frame,afade=t=out:st={DUR - .8:.2f}:d=0.8[m]"]
    for i, (p_, b0, b1, a) in enumerate(bites):
        fc.append(f"[{2 + i}:a]atrim={b0}:{b1},asetpts=PTS-STARTPTS,aresample=44100,dynaudnorm,volume=1.3,afade=t=in:d=0.08,afade=t=out:st={b1 - b0 - .2:.2f}:d=0.2,adelay={int(a * 1000)}:all=1[b{i}]")
    fc.append("".join(f"[b{i}]" for i in range(len(bites))) + f"[m]amix=inputs={len(bites) + 1}:duration=longest:normalize=0,atrim=0:{DUR},loudnorm=I=-15:TP=-1.5[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", f"{DUR}", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, out)

if __name__ == "__main__":
    if sys.argv[1] == "stills": SH.stills(SCR, list(map(float, sys.argv[2:]))); sys.exit()
    if sys.argv[1] == "cover": cover(sys.argv[2]); sys.exit()
    if sys.argv[1] == "story": story(sys.argv[2], sys.argv[3]); sys.exit()
    if sys.argv[1] == "render": sys.argv.pop(1)
    render(sys.argv[1], sys.argv[2])
