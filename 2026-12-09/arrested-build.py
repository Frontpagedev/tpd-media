"""Clip run 9 Dec (14:47 PKT firing) fallback card: Maryam Nawaz's 'Arrested.' reply to a bribery complaint,
and the complainant saying the man arrested is not the patwari he named. Animated thread card, 10 s, silent.
Sources: WE News (wenews.pk/news/540055), Ummat News (ummat.net/1028689). No footage exists."""
import os, sys, subprocess
BASE = os.path.dirname(os.path.abspath(__file__)); TK = os.path.join(BASE, "..", "toolkit"); sys.path.insert(0, TK)
from PIL import Image, ImageDraw
from tpdkit import *
from clip import story

D = 10.0; OUT = os.path.join(BASE, "maryam-arrested-reply-wrong-patwari")
GREEN = (0, 150, 90)

def bubble(im, box, a, who, tag, col, outline):
    card(im, box, a, outline=outline)
    d = ImageDraw.Draw(im)
    if a > 0:
        x0, y0 = box[0], box[1]
        d.ellipse([x0 + 28, y0 + 24, x0 + 72, y0 + 68], fill=mix(a, col, CARD))
        d.text((x0 + 88, y0 + 24), who, font=TX(28, "Bold"), fill=mix(a, INK, CARD))
        d.text((x0 + 88, y0 + 58), tag, font=TX(20, "Medium"), fill=mix(a, DIM, CARD))
    return d

def frame(t):
    im = BGI.copy()
    chrome(im, "PUNJAB", col=GOLD); d = ImageDraw.Draw(im)
    rise(d, 40, 140, "\"Arrested.\" Then: wrong man, he says", HK(50), t, .1)
    rise(d, 40, 222, "A bribery complaint, the Chief Minister's reply, and a twist", TX(31, "SemiBold"), t, .3, col=SOFT)
    # 1: complaint
    a1 = ease(seg(t, .8, 1.3)); y = 330
    bubble(im, (40, y, W - 40, y + 250), a1, "A citizen in Sheikhupura", "on X, tagging CM Maryam Nawaz", (120, 130, 150), None)
    d = ImageDraw.Draw(im)
    if a1 > 0:
        rise(d, 70, y + 104, "Says a patwari in Hanjarwala asked him for *Rs40,000* for the land record of a 3-marla plot", TX(34, "SemiBold"), t, 1.0, maxw=W - 150, bg=CARD)
    # 2: Maryam's reply (verbatim)
    a2 = ease(seg(t, 3.0, 3.5)); y = 610
    bubble(im, (40, y, W - 40, y + 230), a2, "Maryam Nawaz", "Chief Minister of Punjab, replying on X", GREEN, GREEN if a2 > 0 else None)
    d = ImageDraw.Draw(im)
    if a2 > 0:
        k = back(seg(t, 3.2, 3.7)); f = HK(int(64 * max(k, .2)))
        d.text((70, y + 104), "“Arrested.", font=f, fill=mix(a2, GOLD, CARD))
        rise(d, 70, y + 176, "Thank you for reporting.”", TX(34, "SemiBold"), t, 3.6, bg=CARD)
    # 3: the twist
    a3 = ease(seg(t, 5.6, 6.1)); y = 870
    bubble(im, (40, y, W - 40, y + 300), a3, "The same citizen, hours later", "on X", (120, 130, 150), RED if a3 > 0 else None)
    d = ImageDraw.Draw(im)
    if a3 > 0:
        rise(d, 70, y + 104, "Thanks her, but says the man arrested *is not the patwari he complained about*", TX(36, "Bold"), t, 5.8, maxw=W - 150, hi=RED, bg=CARD)
        rise(d, 70, y + 214, "He says he wants work done without bribes, not anyone jailed", TX(28, "Medium"), t, 6.6, col=SOFT, maxw=W - 150, bg=CARD)
    srcline(d, "WE News, Ummat News (9 Dec)")
    d.rectangle([0, H - 8, int(W * t / D), H], fill=GOLD)
    return im

if __name__ == "__main__":
    n = int(D * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + ENC + ["-an", "-movflags", "+faststart", OUT + ".mp4"], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    cov = frame(9.0); cov.save(OUT + "_cover.png"); story(cov).save(OUT + "-story.png")
    print("ok", OUT, "thumbnailOffset_ms", 9000)
