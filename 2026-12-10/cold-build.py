"""Clip run 10 Dec (fired 14:50 PKT): rain and snow across Pakistan, the north below freezing.
No clean footage found (Skardu snowfall video only on Dawn News with channel branding), so an animated
key-number + temperature-ladder card, 10 s, silent. Every claim on screen is in both Dunya News
(dunyanews.tv/en/Pakistan/987476, 10 Dec 09:05 UTC) and The Nation/NNI (nation.com.pk/10-Dec-2026/rain-snowfall-
intensify-cold-across-pakistan, 10 Dec 11:07 PKT): Kalam -6C, Upper Dir -2C, Chitral -1C, Lahore 13C; rain in Lahore
and Quetta; snow at Haji Pir Pass, Neza Pir and Mahmood Gali; PMD: rain and snow likely for two more days.
Changed from the last card (FIA timeline): a horizontal temperature ladder instead of numbered steps."""
import os, sys, subprocess
BASE = os.path.dirname(os.path.abspath(__file__)); TK = os.path.join(BASE, "..", "toolkit"); sys.path.insert(0, TK)
from PIL import ImageDraw
from tpdkit import *
from clip import story

D = 10.0; OUT = os.path.join(BASE, "kalam-minus-6-rain-snow-cold-pakistan")
ICE = (110, 190, 240); WARM = (240, 170, 80)

ROWS = [("Kalam", -6), ("Upper Dir", -2), ("Chitral", -1), ("Lahore", 13)]
X0 = 420  # x of 0 degrees on the ladder
SC = 30   # px per degree

def row(im, y, t, start, name, v):
    a = ease(seg(t, start, start + .5))
    if a <= 0: return
    d = ImageDraw.Draw(im)
    d.text((40, y + 6), name, font=TX(34, "Bold"), fill=mix(a, INK))
    k = ease(seg(t, start + .1, start + .9)); w = int(abs(v) * SC * k)
    col = ICE if v < 0 else WARM
    if v < 0: d.rectangle([X0 - w, y + 6, X0, y + 50], fill=mix(a, col))
    else: d.rectangle([X0, y + 6, X0 + w, y + 50], fill=mix(a, col))
    lab = f"{v * k:+.0f}°C".replace("+0", "0").replace("-0", "0")
    lx = (X0 + w + 16) if v >= 0 else (X0 + 16)
    d.text((lx, y + 6), lab.replace("-", "−"), font=HK(40), fill=mix(a, col))

def frame(t):
    im = BGI.copy()
    chrome(im, "WEATHER", col=ICE); d = ImageDraw.Draw(im)
    rise(d, 40, 132, "Rain and snow sweep Pakistan. The north is below freezing", HK(46), t, .1, maxw=W - 80)
    k = ease(seg(t, .5, 1.7)); f = HK(int(200 * max(back(seg(t, .4, 1.0)), .2)))
    d.text((40, 250), f"{-6 * k:.0f}°C".replace("-", "−"), font=f, fill=ICE)
    a = ease(seg(t, 1.3, 1.8))
    if a > 0:
        d.text((44, 478), "recorded in Kalam, Swat, as the cold tightens its grip", font=TX(29, "SemiBold"), fill=mix(a, INK))
    a = ease(seg(t, 2.0, 2.4))
    if a > 0: d.line([X0, 560, X0, 900], fill=mix(a, DIM), width=3)
    for i, (n, v) in enumerate(ROWS):
        row(im, 570 + i * 82, t, 2.2 + i * .7, n, v)
    rise(d, 40, 945, "Snow at Haji Pir Pass, Neza Pir and Mahmood Gali. Rain in Lahore and Quetta.", TX(30, "SemiBold"), t, 5.4, maxw=W - 80)
    a = ease(seg(t, 6.6, 7.1))
    if a > 0:
        card(im, (40, 1060, W - 40, 1170), a); d = ImageDraw.Draw(im)
        d.text((70, 1078), "Met Office: rain and snowfall likely", font=TX(34, "Bold"), fill=mix(a, GOLD, CARD))
        d.text((70, 1120), "to continue for another two days", font=TX(27, "Medium"), fill=mix(a, SOFT, CARD))
    srcline(d, "Dunya News, The Nation (NNI), 10 Dec")
    d.rectangle([0, H - 8, int(W * t / D), H], fill=ICE)
    return im

if __name__ == "__main__":
    n = int(D * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + ENC + ["-an", "-movflags", "+faststart", OUT + ".mp4"], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    cov = frame(9.5); cov.save(OUT + "_cover.png"); story(cov).save(OUT + "-story.png")
    print("ok", OUT, "thumbnailOffset_ms", 9500)
