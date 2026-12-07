# 7 Dec 17:47 clip run, card fallback: animated 'what happened' card on the national-flag incident in Clifton, Karachi
import sys, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = '/home/claude/tpd-media/'; OUT = R + '2026-12-07/flag-karachi'
sys.path.insert(0, R + 'toolkit'); import clip
ID = "/usr/share/fonts/opentype/inter/"
HK = lambda s: ImageFont.truetype(ID + "InterDisplay-Black.otf", s)
HX = lambda s: ImageFont.truetype(ID + "InterDisplay-ExtraBold.otf", s)
TX = lambda s, w="SemiBold": ImageFont.truetype(ID + f"Inter-{w}.otf", s)
W, H, M = 1080, 1350, 76
BG = (6, 30, 20); INK = (246, 248, 246); SOFT = (176, 206, 190); MINT = (120, 230, 170); LINE = (30, 70, 50); CARD = (14, 48, 33); DIM = (120, 156, 138)
LOGO = Image.open(R + 'toolkit/logo.png').convert('RGBA').resize((54, 54))
FPS, DUR = 30, 9.0
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def mix(c, a): return tuple(int(BG[i] + (c[i] - BG[i]) * max(0, min(1, a))) for i in range(3))
STEPS = [("POLICE", ["Case registered over the", "national flag"]),
         ("SINDH HOME MINISTER", ["Orders CCTV footage and", "a forensic check"]),
         ("MINISTER NASIR HUSSAIN SHAH", ["Those who took the flag down", "will be severely punished"])]
def frame(t):
    c = Image.new('RGB', (W, H), BG)
    g = Image.new('L', (W, H), 0); ImageDraw.Draw(g).ellipse((-200, 120, 900, 700), fill=int(80 * ease(t / 1.2)))
    c.paste(Image.new('RGB', (W, H), (0, 110, 60)), (0, 0), g.filter(ImageFilter.GaussianBlur(110))); d = ImageDraw.Draw(c)
    c.paste(LOGO, (M, M - 14), LOGO); d.text((M + 68, M - 6), "THE PAKISTAN DAILY", font=HX(28), fill=INK)
    d.rectangle((M, M + 56, W - M, M + 58), fill=LINE)
    a = ease(t / .5)
    d.rectangle((M, 182, M + 14, 202), fill=mix(MINT, a)); d.text((M + 28, 176), "CLIFTON, KARACHI", font=TX(26, "Bold"), fill=mix(MINT, a))
    # giant type, lines slide up in turn
    for i, s in enumerate(["PAKISTAN'S", "FLAG TAKEN", "DOWN"]):
        la = ease((t - .15 - i * .22) / .45); y = 222 + i * 128 + int(40 * (1 - la))
        d.text((M - 4, y), s, font=HK(128), fill=mix(INK if i < 2 else MINT, la))
    d.text((M, 630), "and a nationalist group's flag raised in its place", font=TX(36, "Bold"), fill=mix(SOFT, ease((t - 1.3) / .5)))
    # timeline
    x0 = M + 18; y0 = 730
    la = ease((t - 2.0) / 2.2); d.rectangle((x0 - 2, y0 + 20, x0 + 2, y0 + 20 + int(330 * la)), fill=LINE)
    for i, (who, lines) in enumerate(STEPS):
        st = 2.1 + i * .8; a = ease((t - st) / .5); y = y0 + i * 150
        if a <= 0: continue
        d.ellipse((x0 - 14, y + 8, x0 + 14, y + 36), fill=mix(MINT, a))
        xo = int(30 * (1 - a))
        d.text((x0 + 44 + xo, y + 4), who, font=TX(24, "Bold"), fill=mix(MINT, a))
        for j, s in enumerate(lines): d.text((x0 + 44 + xo, y + 40 + j * 44), s, font=TX(38, "SemiBold"), fill=mix(INK, a))
    d.text((M, H - 64), "Sources: Aaj News, WE News, UrduPoint, ARY News", font=TX(20, "Medium"), fill=DIM)
    return c
if __name__ == '__main__':
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT + '.mp4'], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    cov = frame(DUR); cov.save(OUT + '-cover.png'); clip.story(cov).save(OUT + '-story.png')
