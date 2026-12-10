"""12:47 clip run 10 Dec: FIA busts a fake 'hockey team' headed to the US (announced 9 Dec, Karachi).
No clean footage found, so an animated key-number + timeline card, 10 s, silent. Every claim on screen is in both
Dawn (dawn.com/news/2050124) and Express Tribune (tribune.com.pk/story/2644721), 9 Dec 2026:
16-member group, Crescent Hockey Club Sargodha, Arizona tournament in January; written complaint from the US Consulate
in Karachi; FIA arrested six; non-players lacked basic hockey knowledge; Rs2.5 million each (four men); plan to split
from the group in the US; FIA calls it forgery; PHF says it had no connection. Left out: names (conflicting spellings
between the two), '14 lacked knowledge' (Tribune only), Rs18m sponsorship (Dawn only)."""
import os, sys, subprocess
BASE = os.path.dirname(os.path.abspath(__file__)); TK = os.path.join(BASE, "..", "toolkit"); sys.path.insert(0, TK)
from PIL import ImageDraw
from tpdkit import *
from clip import story

D = 10.0; OUT = os.path.join(BASE, "fia-fake-hockey-team-us-visa-rs2-5-million")
ORG = (240, 140, 50)

STEPS = [
    ("1", "A 16-member 'hockey team' from a Sargodha club", "applied for US visas for a January tournament in Arizona"),
    ("2", "The US Consulate in Karachi flagged it", "in a written complaint to the FIA"),
    ("3", "Some 'players' did not know the basics of hockey", "FIA: they were to split from the group in the US"),
    ("4", "FIA arrests six in a forgery case", "Hockey federation: we had nothing to do with it"),
]

def step(im, y, t, start, n, head, body):
    a = ease(seg(t, start, start + .45))
    if a <= 0: return
    card(im, (40, y, W - 40, y + 132), a); d = ImageDraw.Draw(im)
    d.ellipse([66, y + 34, 130, y + 98], fill=mix(a, ORG, CARD))
    d.text((88 if n != "1" else 91, y + 41), n, font=HK(40), fill=mix(a, BG, CARD))
    rise(d, 158, y + 24, head, TX(32, "Bold"), t, start + .1, maxw=W - 220, bg=CARD)
    rise(d, 158, y + 76, body, TX(25, "Medium"), t, start + .25, col=SOFT, maxw=W - 220, bg=CARD)

def frame(t):
    im = BGI.copy()
    chrome(im, "FIA CASE", col=ORG); d = ImageDraw.Draw(im)
    rise(d, 40, 132, "The price of a seat on a fake hockey team to the US", HK(46), t, .1, maxw=W - 80)
    k = ease(seg(t, .5, 1.6)); f = HK(int(190 * max(back(seg(t, .4, 1.0)), .2)))
    d.text((40, 250), f"Rs{2.5 * k:.1f}m", font=f, fill=GOLD)
    a = ease(seg(t, 1.3, 1.8))
    if a > 0:
        d.text((44, 470), "what each of four men allegedly agreed to pay to travel as 'players'", font=TX(29, "SemiBold"), fill=mix(a, INK))
    for i, (n, h, b) in enumerate(STEPS):
        step(im, 540 + i * 148, t, 2.2 + i * 1.1, n, h, b)
    srcline(d, "FIA press conference, 9 Dec, via Dawn and Express Tribune")
    d.rectangle([0, H - 8, int(W * t / D), H], fill=ORG)
    return im

if __name__ == "__main__":
    n = int(D * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + ENC + ["-an", "-movflags", "+faststart", OUT + ".mp4"], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    cov = frame(9.5); cov.save(OUT + "_cover.png"); story(cov).save(OUT + "-story.png")
    print("ok", OUT, "thumbnailOffset_ms", 9500)
