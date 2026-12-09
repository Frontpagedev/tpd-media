"""16:13 card run 9 Dec: DRAP's deadline to phase out reusable (manual) syringes. Animated key-number card, 8 s, silent.
Sources: Dawn 9 Dec (dawn.com/news/2049925, Drap at Senate health committee), ARY News (DRAP notification, 18 Jul),
Bloom Pakistan (4 Jul). All three: phase-out by 31 Dec 2026, only reuse-prevention syringes after that."""
import os, sys, subprocess
BASE = os.path.dirname(os.path.abspath(__file__)); TK = os.path.join(BASE, "..", "toolkit"); sys.path.insert(0, TK)
from PIL import Image, ImageDraw
from tpdkit import *
from clip import story

D = 8.0; OUT = os.path.join(BASE, "syringe-ban-31-december-what-changes")
TEAL = (60, 190, 200)

def row(im, y, t, start, date, head, body, col):
    a = ease(seg(t, start, start + .5))
    if a <= 0: return
    card(im, (40, y, W - 40, y + 190), a)
    d = ImageDraw.Draw(im)
    d.rectangle([40, y, 50, y + 190], fill=mix(a, col, CARD))
    d.text((80, y + 26), date, font=TX(26, "Bold"), fill=mix(a, col, CARD))
    rise(d, 80, y + 66, head, TX(36, "Bold"), t, start + .1, maxw=W - 160, bg=CARD)
    rise(d, 80, y + 118, body, TX(27, "Medium"), t, start + .3, col=SOFT, maxw=W - 160, bg=CARD)

def frame(t):
    im = BGI.copy()
    chrome(im, "HEALTH", col=TEAL); d = ImageDraw.Draw(im)
    rise(d, 40, 136, "Old-style syringes: the clock is running", HK(46), t, .1)
    # key number: counts down 31 -> 22 (days from 9 Dec to 31 Dec)
    k = ease(seg(t, .5, 1.8)); n = round(31 - 9 * k)
    f = HK(int(250 * max(back(seg(t, .4, 1.0)), .2)))
    d.text((40, 190), f"{n}", font=f, fill=GOLD)
    a = ease(seg(t, 1.2, 1.7))
    if a > 0:
        d.text((370, 262), "DAYS LEFT", font=HK(64), fill=mix(a, INK))
        d.text((372, 340), "to phase them out, DRAP says", font=TX(30, "SemiBold"), fill=mix(a, SOFT))
    row(im, 470, t, 2.2, "BY 31 DECEMBER 2026", "Makers and importers must switch",
        "to syringes that cannot be reused", GOLD)
    row(im, 680, t, 3.3, "FROM 1 JANUARY 2027", "Only auto-lock syringes allowed",
        "They lock after one injection and can't be used again", TEAL)
    row(im, 890, t, 4.4, "WHY", "Reused needles spread HIV",
        "The regulator wants to stop reuse after repeated HIV outbreaks", RED)
    a = ease(seg(t, 5.4, 5.9))
    if a > 0:
        d.text((40, 1108), "DRAP repeated the deadline to the Senate health committee this week.", font=TX(26, "SemiBold"), fill=mix(a, SOFT))
    srcline(d, "Dawn (9 Dec), ARY News, Bloom Pakistan")
    d.rectangle([0, H - 8, int(W * t / D), H], fill=TEAL)
    return im

if __name__ == "__main__":
    n = int(D * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + ENC + ["-an", "-movflags", "+faststart", OUT + ".mp4"], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    cov = frame(7.5); cov.save(OUT + "_cover.png"); story(cov).save(OUT + "-story.png")
    print("ok", OUT, "thumbnailOffset_ms", 7500)
