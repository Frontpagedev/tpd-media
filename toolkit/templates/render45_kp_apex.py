"""TPD 14 Dec: PM Shehbaz at the Federal Apex Committee, Governor House Peshawar (KP security improving, Rs60bn of Rs160bn,
police pay +75%/+40%), then the same day in KP (Bajaur polio workers, Bannu drone attack). Adapted from render39.
Speech: Govt of Pakistan on X (1920x1080). pmo_apex: PM Office on X (1024x576, silent).
usage: CUT=full|x python3 render45_kp_apex.py stills t1 t2 ... | cover out.png | story cover.png out.png | render out.mp4 cover.png"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/home/claude/tpd_video"); sys.path.insert(0, "/home/claude/tpd_video/geo")
from tpdkit import *
from tpdkit import _topmask
CUT = os.environ.get("CUT", "full")
SCR = "/tmp/claude-0/-home-claude/eb116b78-16d1-5e86-a95d-977aa13dd7b5/scratchpad/v45" + ("" if CUT == "full" else "/x")
FT = "/home/claude/footage/"
SP, PA = FT + "pm_speech_govt.mp4", FT + "pmo_apex.mp4"
MUSIC = "/home/claude/tpd_video/audio/Undaunted.mp3"
FONTS = "/home/claude/tpd_video/fonts/"
_fe = {}
def AN(s):
    if s not in _fe: _fe[s] = ImageFont.truetype(FONTS + "Anton-Regular.ttf", s)
    return _fe[s]
M = 70; TB = (12, 14, 20)
KICK = "PESHAWAR · 14 DEC"
SC = ",scale=1080:1350:flags=lanczos"
CR_SP, CR_PA, CR_PH = "Video: Govt of Pakistan on X", "Video: PM Office on X", "Photo: PM Office"
CR_ET = "Photo: Express Tribune"
def slow(k): return f",setpts=PTS*{k}"
PRE = {"pa_wide": (0.0, 2.0, 2.05), "pa_munir": (4.85, 6.25, 1.75), "pa_flags": (16.05, 18.95, 1.85), "pa_end": (26.4, 30.3, 1.82)}
CX = {"pa_wide": 281, "pa_munir": 250, "pa_flags": 322, "pa_end": 281}
def pre(k):
    """Slowed PMO shots are pre-cut to their own files so every frame (and every still) is read at the right source time."""
    a, b, f = PRE[k]; p = os.path.join(SCR, k + ".mp4")
    if not os.path.exists(p):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(a), "-t", str(b - a), "-i", PA, "-an", "-vf", f"crop=461:576:{CX[k]}:0,setpts=PTS*{f},fps={FPS}"] + ENC + [p], check=True)
    return p
VF = {"sp": (SP, "crop=864:1080:528:0" + SC)}
for _k in PRE: VF[_k] = (None, "scale=1080:1350:flags=lanczos")
_c = {}
def clip(key):
    if key not in _c: _c[key] = Clip(VF[key][0] or pre(key), VF[key][1], W, H)
    return _c[key]
LOW = vgrad(H, .0, .9, 2.0)
def foot(im, key, st, shade=LOW):
    im.paste(clip(key).frame(st), (0, 0)); im.paste(BGI, (0, 0), shade)
_ph = {}
def kb(im, name, cx, t, D, z0=1.0, z1=1.12, shade=LOW, dx=0):
    """Ken Burns on a still: 4:5 crop centred on cx (source px), slow push-in."""
    if name not in _ph: _ph[name] = Image.open(FT + name).convert("RGB")
    p = _ph[name]; pw, ph_ = p.size; ch = ph_; cw = ch * W / H
    if cw > pw: cw = pw; ch = cw * H / W
    z = z0 + (z1 - z0) * ease(clamp(t / D)); w_, h_ = cw / z, ch / z
    x0 = min(max(cx + dx * t / D - w_ / 2, 0), pw - w_); y0 = (ph_ - h_) / 2
    im.paste(p.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + w_, y0 + h_)), (0, 0)); im.paste(BGI, (0, 0), shade)
def credit(im, s):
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
def who(d, y, t, s):
    a = ease(seg(t, .1, .5)); f = TX(30, "Bold"); w_ = tw(f, s)
    if a > 0: d.rounded_rectangle([M, y, M + w_ + 32, y + 52], radius=8, fill=mix(a, GOLD, TB)); d.text((M + 16, y + 9), s, font=f, fill=BG)
SUBF = 56
def bite(im, t, y, items, name="PM SHEHBAZ SHARIF"):
    d = ImageDraw.Draw(im); who(d, y, t, name)
    for a0, a1, s in items:
        if a0 <= t < a1:
            f = HX(SUBF); k = ease(seg(t, a0, a0 + .22))
            for i, ln in enumerate(wrap_rich(f, s, W - 2 * M)): draw_rich(d, M, y + 78 + i * 66 + int(14 * (1 - k)), ln, f, INK, GOLD, k, TB)
BY = 980  # bite block: name chip at 980, subtitle lines at 1058 and 1124 (clear of the credit chip at 1270)
BOT = vgrad(H, .0, .93, 1.7)

# ---- bites (source in/out on pm_speech_govt.mp4, cut on word boundaries with ~0.1 s padding) ----
X = CUT == "x"
BA = (98.30, 108.15)
BC = (119.30, 126.75) if X else (119.30, 131.20)
BB = (59.80, 65.85)
BD1 = (143.15, 154.20) if X else (140.05, 154.20)
BD2 = (154.90, 159.85)
BE = (159.82, 163.45)
OFF = .1  # bites start 0.1 s into their scene (S1: the PM's voice from frame 0, the first word lands at 0.1 s)
def rel(b, *pts): return [p - b[0] + OFF for p in pts]
SUB_A = [(0, 5.0, "“And on security, thank God,"), (5.0, 99, "I believe very good news of *improvement* is coming in.”")]
SUB_C = ([(0, 5.75, "“I pay tribute to Field Marshal *Syed Asim Munir*"), (5.75, 99, "and his whole team.”")] if X else
         [(0, 5.75, "“I pay tribute to Field Marshal *Syed Asim Munir*"), (5.75, 7.55, "and his whole team,"), (7.55, 99, "and to Governor *Faisal Kundi* and his team.”")])
SUB_B = [(0, 99, "“Of that, *Rs60 billion* has been handed to the KP government.”")]
SUB_D1 = ([(0, 2.35, "“In KP’s hard areas,"), (2.35, 99, "we have raised police pay, perks and privileges by *75%*”")] if X else
          [(0, 5.45, "“In consultation, in KP’s hard areas,"), (5.45, 99, "we have raised police pay, perks and privileges by *75%*”")])
SUB_D2 = [(0, 99, "“...and in the soft areas, a *40%* increase.”")]
SUB_E = [(0, 99, "“This is the *biggest pay package* in all of Pakistan.”")]

HEAD1 = ["PM SHEHBAZ: KP SECURITY", "*IMPROVING*"]
TOPSH = Image.fromarray(np.clip(np.concatenate([np.full(120, .78), np.linspace(.78, 0, 420), np.zeros(H - 540 - 520), np.clip(np.linspace(0, 1.7, 520), 0, 1) * .92]) * 255, 0, 255).astype(np.uint8)[:, None].repeat(W, 1), "L")
TOPSH_D = Image.fromarray(np.maximum(np.array(TOPSH), int(.5 * 255)).astype(np.uint8), "L")
def s1(im, t, D):
    if t < 4.0: foot(im, "sp", BA[0] - OFF + t, TOPSH); cr = CR_SP
    elif t < 8.0: foot(im, "pa_wide", t - 4.0, TOPSH_D); cr = CR_PA
    else: foot(im, "sp", BA[0] - OFF + t, TOPSH); cr = CR_SP
    d = ImageDraw.Draw(im); top(im)
    y = rl(d, 150, HEAD1, AN(84), t, -.4, step=.08, dur=.5, lh=96)
    bar(d, M, y + 14, t, .2, w=180, h=8)
    rl(d, y + 40, ["Two months into governor’s rule"], TX(38, "Bold"), t, .3, col=SOFT)
    bite(im, t, BY, SUB_A); credit(im, cr)
def s2(im, t, D):
    if t < 2.4: foot(im, "pa_munir", t, BOT); cr = CR_PA
    else: foot(im, "sp", BC[0] - OFF + t, BOT); cr = CR_SP
    d = ImageDraw.Draw(im); top(im)
    if t < 6.2:
        a = ease(seg(t, .2, .6)) * (1 - ease(seg(t, 5.8, 6.2))); f = TX(34, "Bold"); ls = wl(f, "Field Marshal Asim Munir at the Federal Apex Committee, Governor House Peshawar", W - 2 * M - 40)
        if a > 0:
            card(im, (M - 16, 150, W - M + 16, 150 + 30 + len(ls) * 44), a, fill=(0, 0, 0)); d = ImageDraw.Draw(im)
            d.rectangle([M - 16, 150, M - 8, 150 + 30 + len(ls) * 44], fill=mix(a, GOLD, (0, 0, 0)))
            for i, ln in enumerate(ls): d.text((M + 14, 164 + i * 44), ln, font=f, fill=mix(a, INK, (0, 0, 0)))
    bite(im, t, BY, SUB_C); credit(im, cr)
def s3(im, t, D):
    kb(im, "pmo_HZgEaC7WsAAi0tv.jpg", 800, t, D, 1.04, 1.16, vgrad(H, .55, .93, .8)); d = ImageDraw.Draw(im); top(im)
    rl(d, 200, ["DEVELOPMENT PACKAGE"], AN(70), t, .1, col=GOLD)
    f = TX(40, "Bold"); rl(d, 300, ["Rs160bn development package for KP"], f, t, .3)
    x0, x1, y0, y1 = M, W - M, 380, 470; a = ease(seg(t, .4, .9))
    if a > 0:
        d.rounded_rectangle([x0, y0, x1, y1], radius=12, outline=mix(a, INK, TB), width=3, fill=mix(a * .6, (40, 46, 60), TB))
        k = ease(seg(t, .9, 2.2)); xf = x0 + int((x1 - x0) * 60 / 160 * k)
        if xf > x0 + 10: d.rounded_rectangle([x0 + 4, y0 + 4, xf, y1 - 4], radius=9, fill=GOLD)
        f2 = HX(44); s_ = "Rs" + str(int(round(60 * k))) + "bn"
        if k > .05: d.text((x0 + 22, y0 + 18), s_, font=f2, fill=BG if xf - x0 > 200 else INK)
        f3 = HX(44); d.text((x1 - 22 - tw(f3, "Rs160bn"), y0 + 18), "Rs160bn", font=f3, fill=mix(a, SOFT, TB))
    rl(d, 492, ["Rs60bn handed over so far"], TX(36, "SemiBold"), t, 2.0, col=GOLD)
    bite(im, t, BY, SUB_B); credit(im, CR_PH)
def bignum(im, t, s, lab, y=150):
    d = ImageDraw.Draw(im); k = back(seg(t, .3, .9))
    if k > 0: d.text((M, y), s, font=AN(max(8, int(220 * k))), fill=GOLD)
    f = TX(40, "Bold"); rl(d, y + 300, wl(f, lab), f, t, .8)
def s4(im, t, D):
    foot(im, "sp", BD1[0] - OFF + t, TOPSH); top(im)
    bignum(im, t, "+75%", "Police pay and perks, ‘hard’ areas")
    bite(im, t, BY, SUB_D1); credit(im, CR_SP)
def s5(im, t, D):
    foot(im, "pa_flags", t, TOPSH); top(im)
    bignum(im, t, "+40%", "‘Soft’ areas")
    bite(im, t, BY, SUB_D2); credit(im, CR_PA)
def s6(im, t, D):
    kb(im, "pmo_HZgESo2XAAAzATm.jpg", 820, t, D, 1.02, 1.12, BOT); top(im)
    bite(im, t, BY, SUB_E); credit(im, CR_PH)
def kicker(d, t, y=180):
    a = ease(seg(t, .1, .5)); f = TX(30, "Bold"); s = "THE SAME DAY IN KP"; w_ = tw(f, s)
    if a > 0: d.rounded_rectangle([M, y, M + w_ + 32, y + 52], radius=8, fill=mix(a, RED, TB)); d.text((M + 16, y + 9), s, font=f, fill=INK)
def s7(im, t, D):
    kb(im, "bajaur.jpg", 660, t, D, 1.0, 1.12, vgrad(H, .15, .94, 1.2)); d = ImageDraw.Draw(im); top(im); kicker(d, t)
    rl(d, 840, ["BAJAUR"], AN(96), t, .3, col=GOLD); bar(d, M, 966, t, .5, w=200, h=8)
    f = TX(52, "Bold"); rl(d, 1000, wl(f, "Two *polio workers* shot dead in Khar tehsil"), f, t, .8, lh=66)
    credit(im, CR_ET)
# ---- S8 map: KP (pk-all N.W.F.P. + F.A.T.A.) with Bajaur and Bannu marked. PAK_ADM2.geojson in geo/ is not a geojson
# (an error page was saved), so districts are shown as markers at their headquarters, not as polygons.
_G = {}
KLON, KLAT, KS = 71.9, 34.0, 118.0
def mp(lon, lat): return (540 + (lon - KLON) * KS, 560 - (lat - KLAT) * KS / math.cos(math.radians(34)))
def mapbase():
    if "m" not in _G:
        from mapdata import provinces, topo_countries
        P = provinces(); C = topo_countries({"Afghanistan"}); im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
        for poly in C["Afghanistan"]: d.polygon([mp(*p) for p in poly], fill=(20, 25, 35), outline=(46, 54, 70))
        for n, polys in P.items():
            for poly in polys: d.polygon([mp(*p) for p in poly], fill=(48, 56, 72) if n not in ("N.W.F.P.", "F.A.T.A.") else (38, 92, 70), outline=(70, 80, 100))
        for n in ("N.W.F.P.", "F.A.T.A."):
            for poly in P[n]: d.line([mp(*p) for p in poly] + [mp(*poly[0])], fill=ACC, width=3)
        f = TX(26, "Bold"); d.text(mp(66.7, 34.4), "AFGHANISTAN", font=f, fill=(90, 100, 120)); d.text(mp(72.2, 31.2), "PUNJAB", font=f, fill=(110, 120, 140))
        d.text(mp(72.45, 36.3), "KHYBER", font=TX(30, "Bold"), fill=(150, 220, 190)); d.text(mp(72.45, 36.3 - .28), "PAKHTUNKHWA", font=TX(30, "Bold"), fill=(150, 220, 190))
        d.text(mp(71.45, 33.75), "Peshawar", font=TX(24), fill=SOFT); x_, y_ = mp(71.58, 34.01); d.ellipse([x_ - 6, y_ - 6, x_ + 6, y_ + 6], fill=SOFT)
        _G["m"] = im
    return _G["m"]
PINS = [("BAJAUR", 71.52, 34.68, 1.0, (-250, -40)), ("BANNU", 70.60, 32.99, 1.6, (-230, -40))]
def s8(im, t, D):
    z = 1 + .05 * ease(clamp(t / D)); b = mapbase()
    bw, bh = W / z, H / z; im.paste(b.resize((W, H), Image.BILINEAR, box=((W - bw) / 2, (H - bh) / 2 - 60 * (z - 1) * 10, (W + bw) / 2, (H + bh) / 2 - 60 * (z - 1) * 10)), (0, 0))
    im.paste(BGI, (0, 0), vgrad(H, .0, .2, 1.0)); d = ImageDraw.Draw(im)
    def zp(x, y): return (W / 2 + (x - W / 2) * z, H / 2 + (y - H / 2 + 60 * (z - 1) * 10) * z)
    for name, lon, lat, st, (ox, oy) in PINS:
        a = back(seg(t, st, st + .5)); x, y = zp(*mp(lon, lat))
        if a <= 0: continue
        ph_ = ((t - st) % 1.4) / 1.4; r = 14 + 46 * ph_
        d.ellipse([x - r, y - r, x + r, y + r], outline=mix(1 - ph_, RED, (38, 92, 70)), width=4)
        r0 = 13 * a; d.ellipse([x - r0, y - r0, x + r0, y + r0], fill=RED, outline=INK, width=3)
        f = AN(52); d.text((x + ox, y + oy), name, font=f, fill=mix(clamp(a), INK, (38, 92, 70)))
    top(im)
    f = TX(44, "Bold"); ls = wl(f, "Police say a *CTD operation* killed two suspected attackers. A policeman was martyred.")
    y0 = H - 110 - len(ls) * 56; ts = .6 if X else 2.2; card(im, (M - 20, y0 - 22, W - M + 20, y0 + len(ls) * 56 + 14), ease(seg(t, ts - .2, ts + .2)), fill=(0, 0, 0)); d = ImageDraw.Draw(im)
    rl(d, y0, ls, f, t, ts, lh=56)
def s9(im, t, D):
    kb(im, "bannu.jpg", 560, t, D, 1.0, 1.12, vgrad(H, .15, .94, 1.2)); d = ImageDraw.Draw(im); top(im); kicker(d, t)
    rl(d, 780, ["BANNU"], AN(96), t, .3, col=GOLD); bar(d, M, 906, t, .5, w=200, h=8)
    f = TX(50, "Bold"); rl(d, 940, wl(f, "*10 injured*, including a police constable, in a suspected *drone attack* near a checkpost"), f, t, .8, lh=64)
    credit(im, CR_ET)
def s10(im, t, D):
    foot(im, "pa_end", t, vgrad(H, .15, .94, 1.2)); d = ImageDraw.Draw(im); top(im)
    rl(d, 760, ["THE APEX COMMITTEE"], AN(80), t, .2, col=GOLD); bar(d, M, 870, t, .4, w=200, h=8)
    f = TX(50, "Bold"); rl(d, 904, wl(f, "The PM’s Office says the meeting also weighed *‘outstanding challenges’* and further steps."), f, t, .7, lh=64)
    credit(im, CR_PA)
def send(im, t, D):
    d = ImageDraw.Draw(im); c = ease(seg(t, .2, .8)); lg = LOGO_IM.resize((190, 190), Image.LANCZOS); y = 480 + int(30 * (1 - c))
    im.paste(fadeimg(lg, c), ((W - 190) // 2, y), fadeimg(lg, c)); f = HX(62); s_ = "thepakistandaily.com"
    d.text(((W - tw(f, s_)) // 2, y + 240), s_, font=f, fill=mix(ease(seg(t, .5, 1.1)), INK))
def dur(b, pad=.25): return round(b[1] - b[0] + OFF + pad, 2)
if X:
    SCENES = [("s1", dur(BA, .2), s1), ("s2", dur(BC, .1), s2), ("s3", dur(BB, .2), s3), ("s4", dur(BD1, .15), s4), ("s5", dur(BD2, .1), s5),
              ("s7", 5.2, s7), ("s8", 4.6, s8), ("s9", 5.2, s9), ("end", 2.3, send)]
else:
    SCENES = [("s1", dur(BA, .2), s1), ("s2", dur(BC), s2), ("s3", dur(BB, .35), s3), ("s4", dur(BD1), s4), ("s5", dur(BD2, .2), s5), ("s6", dur(BE, .6), s6),
              ("s7", 8.0, s7), ("s8", 7.0, s8), ("s9", 8.0, s9), ("s10", 7.0, s10), ("end", 3.0, send)]
SH = Show(SCENES)
BITES = [(SP, *BA, SH.start("s1") + OFF), (SP, *BC, SH.start("s2") + OFF), (SP, *BB, SH.start("s3") + OFF), (SP, *BD1, SH.start("s4") + OFF),
         (SP, *BD2, SH.start("s5") + OFF)] + ([] if X else [(SP, *BE, SH.start("s6") + OFF)])
AMB = []

def cover(path):
    im = Image.new("RGB", (W, H), BG); im.paste(clip("sp").frame(30.0), (0, 0)); im.paste(BGI, (0, 0), vgrad(H, .0, .92, 2.2))
    im.paste(BLACK, (0, 0), _topmask); d = ImageDraw.Draw(im)
    im.paste(LOGO_IM.resize((64, 64), Image.LANCZOS), (M, 44)); d.text((M + 80, 56), "THE PAKISTAN DAILY", font=HX(34), fill=INK)
    HEAD = ["PM SHEHBAZ:", "KP SECURITY", "*IMPROVING*"]
    f = AN(112); y = H - 120 - 70 - len(HEAD) * 122
    for ln in HEAD: draw_rich(d, M, y, ln, f, INK, GOLD); y += 122
    d.rectangle([M, y + 18, M + 10, y + 56], fill=GOLD); d.text((M + 28, y + 12), "Two months into governor’s rule", font=TX(42, "Bold"), fill=INK)
    d.text((M, H - 62), CR_SP, font=TX(24), fill=SOFT)
    im.save(path)
def story(cov, path):
    SW, SHh = 1080, 1920; im = Image.new("RGB", (SW, SHh), BG); c = Image.open(cov).convert("RGB")
    bgc = c.resize((SW, int(SW * 1.25))).filter(ImageFilter.GaussianBlur(40)); im.paste(bgc, (0, (SHh - bgc.height) // 2)); im.paste(Image.new("RGB", (SW, SHh), BG), (0, 0), Image.new("L", (SW, SHh), 190))
    cw = int(SW * .75); ch = int(cw * 1.25); c = c.resize((cw, ch), Image.LANCZOS); x, y = (SW - cw) // 2, 300
    d = ImageDraw.Draw(im); d.rectangle([x - 4, y - 4, x + cw + 3, y + ch + 3], fill=GOLD); im.paste(c, (x, y))
    f = HX(48); s_ = "NEW VIDEO · thepakistandaily"; d.text(((SW - tw(f, s_)) // 2, y + ch + 60), s_, font=f, fill=INK)
    im.save(path)

def render(out, cover_png):
    import multiprocessing as mp
    parts = [os.path.join(SCR, f"p{i}.mp4") for i in range(len(SCENES))]
    with mp.Pool(4) as pool: pool.starmap(SH._scene, list(enumerate(parts)))
    cp = os.path.join(SCR, "cover.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", cover_png, "-t", "0.6", "-vf", f"scale={W}:{H},fps={FPS}"] + ENC + [cp], check=True)
    lst = os.path.join(SCR, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts + [cp]))
    silent = os.path.join(SCR, "silent.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent], check=True)
    DUR = SH.DUR + .6; allb = BITES + AMB; ins = ["-i", silent, "-i", MUSIC]
    for p_, *_ in allb: ins += ["-i", p_]
    duck = "+".join(f"between(t,{a:.2f},{a + (b1 - b0):.2f})" for _, b0, b1, a in BITES)
    fc = [f"[1:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,volume='if({duck},0.10,0.42)':eval=frame,afade=t=out:st={DUR - 2.5}:d=2.5[m]"]
    for i, (p_, b0, b1, a) in enumerate(allb):
        vol = 1.3 if i < len(BITES) else 0.32
        fc.append(f"[{2 + i}:a]atrim={b0}:{b1},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,dynaudnorm,volume={vol},afade=t=in:d=0.08,afade=t=out:st={b1 - b0 - .2:.2f}:d=0.2,adelay={int(a * 1000)}:all=1[b{i}]")
    fc.append("[m]" + "".join(f"[b{i}]" for i in range(len(allb))) + f"amix=inputs={len(allb) + 1}:duration=first:normalize=0,atrim=0:{DUR},loudnorm=I=-15:TP=-1.5,aresample=44100:first_pts=0[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", f"{DUR}", "-movflags", "+faststart", out], check=True)
    print("done", round(DUR, 2), "thumbnailOffset_ms", int((SH.DUR + .3) * 1000))
    print("starts", {n: round(SH.start(n), 2) for n, _, _ in SCENES})

if __name__ == "__main__":
    os.makedirs(SCR, exist_ok=True)
    if sys.argv[1] == "stills": SH.stills(SCR, list(map(float, sys.argv[2:]))); sys.exit()
    if sys.argv[1] == "cover": cover(sys.argv[2]); sys.exit()
    if sys.argv[1] == "story": story(sys.argv[2], sys.argv[3]); sys.exit()
    if sys.argv[1] == "info": print(SH.DUR, {n: round(SH.start(n), 2) for n, _, _ in SCENES}); sys.exit()
    render(sys.argv[2], sys.argv[3])
