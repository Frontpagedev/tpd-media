"""17:47 clip run 9 Dec: Transparency International Pakistan, National Corruption Perception Survey 2026 (released 9 Dec).
Animated survey card with percentage bars, 9 s, silent. Every figure on screen is in at least two of:
Daily Pakistan (9 Dec), Aaj News (9 Dec), Dunya News (9 Dec), ProPakistani (9 Dec headlines).
4,000 respondents, fieldwork 8-24 Sep 2026. 71% pharma incentives (DP, Aaj, Dunya); 47% strict action (DP, Aaj);
police/judiciary/contracts top the list (DP, ProPakistani); 44% Maryam Nawaz best CM (Dunya, ProPakistani, The News)."""
import os, sys, subprocess
BASE = os.path.dirname(os.path.abspath(__file__)); TK = os.path.join(BASE, "..", "toolkit"); sys.path.insert(0, TK)
from PIL import ImageDraw
from tpdkit import *
from clip import story

D = 9.0; OUT = os.path.join(BASE, "corruption-survey-2026-71-percent-doctors")
VIO = (150, 110, 235)

def bar(im, y, t, start, pct, head, body, col):
    a = ease(seg(t, start, start + .5))
    if a <= 0: return
    card(im, (40, y, W - 40, y + 200), a)
    d = ImageDraw.Draw(im)
    k = ease(seg(t, start + .2, start + 1.2))
    d.text((70, y + 22), f"{round(pct * k)}%", font=HK(84), fill=mix(a, col, CARD))
    rise(d, 300, y + 34, head, TX(33, "Bold"), t, start + .2, maxw=W - 360, bg=CARD)
    rise(d, 300, y + 84, body, TX(25, "Medium"), t, start + .35, col=SOFT, maxw=W - 360, bg=CARD)
    d.rounded_rectangle([70, y + 150, W - 70, y + 172], 11, fill=mix(a, (40, 50, 70), CARD))
    x1 = 70 + int((W - 140) * pct / 100 * k)
    if x1 > 82: d.rounded_rectangle([70, y + 150, x1, y + 172], 11, fill=mix(a, col, CARD))

def frame(t):
    im = BGI.copy()
    chrome(im, "SURVEY", col=VIO); d = ImageDraw.Draw(im)
    rise(d, 40, 136, "What Pakistanis told Transparency International", HK(44), t, .1, maxw=W - 80)
    # key number 71%
    k = ease(seg(t, .5, 1.7)); f = HK(int(230 * max(back(seg(t, .4, 1.0)), .2)))
    d.text((40, 236), f"{round(71 * k)}%", font=f, fill=GOLD)
    a = ease(seg(t, 1.2, 1.7))
    if a > 0:
        d.text((540, 262), "say drug companies'", font=TX(36, "Bold"), fill=mix(a, INK))
        d.text((540, 308), "perks influence what", font=TX(36, "Bold"), fill=mix(a, INK))
        d.text((540, 354), "doctors prescribe", font=TX(36, "Bold"), fill=mix(a, INK))
    bar(im, 500, t, 2.3, 47, "want strict action", "against corrupt officials", RED)
    bar(im, 720, t, 3.5, 44, "rate Maryam Nawaz", "the best-performing chief minister", ACC)
    a = ease(seg(t, 4.7, 5.2))
    if a > 0:
        card(im, (40, 940, W - 40, 1120), a); d = ImageDraw.Draw(im)
        d.text((70, 962), "TOP CORRUPTION CONCERNS", font=TX(26, "Bold"), fill=mix(a, VIO, CARD))
        for i, s in enumerate(["1  Police", "2  Judiciary", "3  Government contracts"]):
            b = ease(seg(t, 5.0 + .3 * i, 5.4 + .3 * i))
            if b > 0: d.text((70 + i * 0, 1006 + i * 34), s, font=TX(30, "Bold"), fill=mix(b, INK, CARD))
    a = ease(seg(t, 6.3, 6.8))
    if a > 0:
        d.text((40, 1150), "4,000 people surveyed nationwide, 8-24 September 2026.", font=TX(26, "SemiBold"), fill=mix(a, SOFT))
    srcline(d, "Transparency International Pakistan NCPS 2026, via Daily Pakistan, Aaj News, Dunya News")
    d.rectangle([0, H - 8, int(W * t / D), H], fill=VIO)
    return im

if __name__ == "__main__":
    n = int(D * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + ENC + ["-an", "-movflags", "+faststart", OUT + ".mp4"], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    cov = frame(8.5); cov.save(OUT + "_cover.png"); story(cov).save(OUT + "-story.png")
    print("ok", OUT, "thumbnailOffset_ms", 8500)
