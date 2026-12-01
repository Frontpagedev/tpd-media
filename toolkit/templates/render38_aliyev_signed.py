"""TPD 1 Dec (late): Trump-Aliyev charter signed, Section 907 determination (footage + graphics, no voiceover, 4:5,
music bed + natural sound). Follow-up to render36_aliyev.py.
usage: python3 render38_aliyev_signed.py stills t1 t2 ... | cover out.png | story cover.png out.png | render out.mp4 cover.png"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/home/claude/tpd_video")
from tpdkit import *
from tpdkit import _topmask
SCR = "/tmp/claude-0/-home-claude/11b4cd18-534d-56c9-bc97-e5565d22bfa9/scratchpad/v38"
FT = "/home/claude/footage/aliyev/"
SIGN, ARR = FT + "wh_signing.mov", FT + "arrival.mov"
MUSIC = "/home/claude/tpd_video/audio/Stormfront.mp3"
FONTS = "/home/claude/tpd_video/fonts/"
_fe = {}
def AN(s):
    if s not in _fe: _fe[s] = ImageFont.truetype(FONTS + "Anton-Regular.ttf", s)
    return _fe[s]
M = 70; TB = (12, 14, 20)
KICK = "WHITE HOUSE · 1 DEC"; CRED = "Video: The White House"

# ---- footage. Signing feed is 1280x720 with a White House banner below y=565: every crop stays above y=560.
_c = {}
def clip(key):
    if key not in _c:
        vf = {"arr": "crop=1080:1350:0:330",                                   # vertical arrival clip, full-bleed 4:5
              "arr2": "crop=864:1080:108:560,scale=1080:1350:flags=lanczos",     # tighter, for the second arrival shot
              "trump": "crop=448:560:660:0,scale=1080:1350:flags=lanczos",
              "aliyev": "crop=448:560:104:0,scale=1080:1350:flags=lanczos"}[key]
        _c[key] = Clip(ARR if key.startswith("arr") else SIGN, vf, W, H)
    return _c[key]
LOW = vgrad(H, .0, .9, 2.0)
def foot(im, key, st, shade=LOW):
    im.paste(clip(key).frame(st), (0, 0)); im.paste(BGI, (0, 0), shade)
_s = {}
def two(key="two"):
    if key not in _s: _s[key] = Src(SIGN, crop="1000:560:140:0", ph=700)
    return _s[key]
_bl = {}
def blurbg(im, a=.8):
    if "b" not in _bl:
        p = os.path.join(SCR, "bg.png")
        if not os.path.exists(p): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "47", "-i", SIGN, "-frames:v", "1", "-vf", "crop=448:560:416:0,scale=135:169,gblur=sigma=3,scale=1080:1350", p], check=True)
        _bl["b"] = Image.open(p).convert("RGB")
    im.paste(_bl["b"], (0, 0)); im.paste(BGI, (0, 0), Image.new("L", (W, H), int(255 * a)))
def credit(im, s=CRED):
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
YB = H - 110
def lower(im, t, text, size=58, start=.3):
    d = ImageDraw.Draw(im); f = TX(size, "Bold"); ls = wl(f, text); lh = int(size * 1.2)
    y = YB - len(ls) * lh; bar(d, M, y - 30, t, start - .15, w=140, h=9); rl(d, y, ls, f, t, start, lh=lh)

HEAD = ["TRUMP MOVES TO", "LIFT US CURBS ON", "*AZERBAIJAN*"]
def s1(im, t, D):
    foot(im, "arr", t); d = ImageDraw.Draw(im); f = AN(118)
    y = 1180 - len(HEAD) * 128 - 40
    rl(d, y, HEAD, f, t, -.4, step=.08, dur=.5, lh=128)
    yb = y + len(HEAD) * 128 + 24; d.rectangle([M, yb + 8, M + 10, yb + 50], fill=GOLD)
    rl(d, yb, ["Aliyev at the White House, 1 December"], TX(44, "Bold"), t, .3, x=M + 28)
    top(im)
def s2(im, t, D):
    foot(im, "trump", 31 + t); top(im)
    lower(im, t, "Trump signed a determination telling Congress that Azerbaijan has met the conditions of a *1992 law*.")
    credit(im)
def s3(im, t, D):
    y = stage(im, two(), 43.5 + t, CRED); d = ImageDraw.Draw(im)
    y = rl(d, y + 50, ["ALSO SIGNED"], AN(96), t, .2, col=GOLD) + 26; bar(d, M, y, t, .5, w=220, h=8)
    f = TX(52, "Bold"); rl(d, y + 36, wl(f, "A *Charter on Comprehensive Strategic Partnership* between the two governments."), f, t, .8, lh=66)
    top(im)
def s4(im, t, D):
    blurbg(im); d = ImageDraw.Draw(im)
    rl(d, 300, ["WHAT IS"], AN(90), t, .1); rl(d, 400, ["SECTION 907?"], AN(150), t, .25, col=GOLD); bar(d, M, 580, t, .6, w=260, h=10)
    f = TX(50, "Bold")
    y = rl(d, 630, wl(f, "A US law passed by Congress in *1992*, during the first Karabakh war."), f, t, 1.0, lh=64) + 30
    y = rl(d, y, wl(f, "It bars most US government aid to Azerbaijan’s government."), f, t, 2.4, lh=64) + 30
    rl(d, y, wl(f, "Presidents waived it *year by year*. No more annual waivers are needed now."), f, t, 3.8, lh=64)
    top(im); credit(im, "Sources: JAMnews, The National News Desk with AP")
def quote(im, t, text, who, y0):
    d = ImageDraw.Draw(im); fq = LORA(62); q = wl(fq, text, W - 2 * M - 30)
    a = ease(seg(t, .3, .8))
    if a > 0.05: d.rectangle([M, y0 + 6, M + 9, y0 + 6 + int((len(q) * 78 - 16) * a)], fill=GOLD)
    for j, ln in enumerate(q):
        k = ease(seg(t, .4 + j * .12, .9 + j * .12))
        if k > 0: draw_rich(d, M + 34 - int(50 * (1 - k)), y0 + j * 78, ln, fq, INK, GOLD, k, TB)
    rl(d, y0 + len(q) * 78 + 22, [who], TX(38, "Bold"), t, 1.4, col=GOLD, x=M + 34)
def s5(im, t, D):
    foot(im, "aliyev", 8 + t, vgrad(H, .1, .93, 1.5)); top(im)
    quote(im, t, "“What you signed with this pen was really the *end of injustice*.”", "ILHAM ALIYEV, to Trump", 800); credit(im)
def s6(im, t, D):
    y = stage(im, two("two2"), 53.5 + t, CRED)
    quote(im, t, "“Today’s action will establish the United States as the *preferred partner* of Azerbaijan.”", "DONALD TRUMP", y + 56); top(im)
def s7(im, t, D):
    blurbg(im, .84); d = ImageDraw.Draw(im)
    rl(d, 250, ["THE CATCH"], AN(110), t, .1, col=GOLD); bar(d, M, 404, t, .4, w=200, h=8)
    f = TX(52, "Bold"); y = rl(d, 446, wl(f, "Section 907 is *still federal law*. A presidential determination does not repeal an act of Congress."), f, t, .7, lh=66)
    fq = TX(44, "Bold"); q = wl(fq, "A full repeal still needs a vote in *Congress*.", W - 2 * M - 80)
    a = ease(seg(t, 3.0, 3.5)); yy = y + 70; hh = 70 + len(q) * 60
    if a > 0:
        yy += int(30 * (1 - a)); card(im, (M, yy, W - M, yy + hh), a, outline=GOLD); d = ImageDraw.Draw(im)
        for j, ln in enumerate(q): draw_rich(d, M + 40, yy + 34 + j * 60, ln, fq, INK, GOLD, a, CARD)
    top(im); credit(im, "Source: RFE/RL")
def s8(im, t, D):
    foot(im, "arr2", 11 + t, vgrad(H, .5, .95, 1.0)); d = ImageDraw.Draw(im)
    rl(d, 330, ["WHY IT MATTERS", "FOR PAKISTAN"], AN(104), t, .1, lh=116); bar(d, M, 580, t, .5, w=220, h=8)
    f = TX(50, "Bold"); y = rl(d, 620, wl(f, "Pakistan signed a contract to sell *JF-17 Block-III* jets to Azerbaijan, ISPR said in 2024."), f, t, .9, lh=64) + 30
    rl(d, y, wl(f, "Closer US defence ties could open Baku to *US arms* too."), f, t, 2.6, lh=64)
    top(im); credit(im, "Sources: Dawn, Daily Pakistan")
def s9(im, t, D):
    d = ImageDraw.Draw(im); c = ease(seg(t, .2, .8)); lg = LOGO_IM.resize((190, 190), Image.LANCZOS); y = 480 + int(30 * (1 - c))
    im.paste(fadeimg(lg, c), ((W - 190) // 2, y), fadeimg(lg, c)); f = HX(62); s_ = "thepakistandaily.com"
    d.text(((W - tw(f, s_)) // 2, y + 240), s_, font=f, fill=mix(ease(seg(t, .5, 1.1)), INK))
SCENES = [("s1", 5.5, s1), ("s2", 7.0, s2), ("s3", 7.0, s3), ("s4", 8.0, s4), ("s5", 7.0, s5), ("s6", 7.0, s6),
          ("s7", 7.5, s7), ("s8", 7.0, s8), ("end", 3.4, s9)]
SH = Show(SCENES)
# natural sound under the music: (path, src t0, src t1, at)
AMB = [(ARR, 0, 5.5, 0), (SIGN, 31, 38, 5.5), (SIGN, 43.5, 50.5, 12.5), (SIGN, 8, 15, 27.5), (SIGN, 53.5, 60.5, 34.5), (ARR, 11, 18, 49)]

def cover(path):
    im = Image.new("RGB", (W, H), BG); im.paste(clip("arr").frame(1.3), (0, 0)); im.paste(BGI, (0, 0), vgrad(H, .0, .92, 2.2))
    im.paste(BLACK, (0, 0), _topmask); d = ImageDraw.Draw(im)
    im.paste(LOGO_IM.resize((64, 64), Image.LANCZOS), (M, 44)); d.text((M + 80, 56), "THE PAKISTAN DAILY", font=HX(34), fill=INK)
    f = AN(118); y = H - 120 - 70 - len(HEAD) * 128
    for ln in HEAD: draw_rich(d, M, y, ln, f, INK, GOLD); y += 128
    d.rectangle([M, y + 18, M + 10, y + 56], fill=GOLD); d.text((M + 28, y + 12), "Section 907: what Trump signed", font=TX(42, "Bold"), fill=INK)
    im.save(path)
def story(cov, path):
    SW, SHh = 1080, 1920; im = Image.new("RGB", (SW, SHh), BG); c = Image.open(cov).convert("RGB")
    bgc = c.resize((SW, int(SW * 1.25))).filter(ImageFilter.GaussianBlur(40)); im.paste(bgc, (0, (SHh - bgc.height) // 2)); im.paste(Image.new("RGB", (SW, SHh), BG), (0, 0), Image.new("L", (SW, SHh), 190))
    cw = int(SW * .75); ch = int(cw * 1.25); c = c.resize((cw, ch), Image.LANCZOS); x, y = (SW - cw) // 2, 300
    d = ImageDraw.Draw(im); d.rectangle([x - 4, y - 4, x + cw + 3, y + ch + 3], fill=GOLD); im.paste(c, (x, y))
    f = HX(48); s_ = "NEW VIDEO · thepakistandaily"; d.text(((SW - tw(f, s_)) // 2, y + ch + 60), s_, font=f, fill=INK)
    im.save(path)

if __name__ == "__main__":
    os.makedirs(SCR, exist_ok=True)
    if sys.argv[1] == "stills": SH.stills(SCR, list(map(float, sys.argv[2:]))); sys.exit()
    if sys.argv[1] == "cover": cover(sys.argv[2]); sys.exit()
    if sys.argv[1] == "story": story(sys.argv[2], sys.argv[3]); sys.exit()
    SH.render(sys.argv[2], sys.argv[3], SCR, MUSIC, [], AMB, mvol=(.17, .17))
