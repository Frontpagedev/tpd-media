# 7 Dec 16:13 card run: animated key-number card on Nepra's Rs1.19/unit quarterly adjustment
import sys, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = '/home/claude/tpd-media/'; OUT = R + '2026-12-07/power-tariff'
sys.path.insert(0, R + 'toolkit'); import clip
ID = "/usr/share/fonts/opentype/inter/"
HK = lambda s: ImageFont.truetype(ID + "InterDisplay-Black.otf", s)
HX = lambda s: ImageFont.truetype(ID + "InterDisplay-ExtraBold.otf", s)
TX = lambda s, w="SemiBold": ImageFont.truetype(ID + f"Inter-{w}.otf", s)
W, H, M = 1080, 1350, 76
BG = (12, 14, 22); INK = (244, 246, 250); SOFT = (178, 186, 200); AMBER = (255, 184, 48); RED = (240, 92, 70)
LINE = (40, 46, 60); CARD = (22, 26, 38); DIM = (112, 120, 136)
LOGO = Image.open(R + 'toolkit/logo.png').convert('RGBA').resize((54, 54))
FPS, DUR = 30, 9.0
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def mix(c, a): return tuple(int(BG[i] + (c[i] - BG[i]) * max(0, min(1, a))) for i in range(3))
ROWS = [(100, 119), (200, 239), (300, 358), (500, 597)]
def frame(t):
    c = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(c)
    # glow behind the number
    g = Image.new('L', (W, H), 0); ImageDraw.Draw(g).ellipse((120, 230, 960, 640), fill=int(70 * ease(t / 1.2)))
    c.paste(Image.new('RGB', (W, H), (120, 70, 0)), (0, 0), g.filter(ImageFilter.GaussianBlur(90))); d = ImageDraw.Draw(c)
    c.paste(LOGO, (M, M - 14), LOGO); d.text((M + 68, M - 6), "THE PAKISTAN DAILY", font=HX(28), fill=INK)
    d.rectangle((M, M + 56, W - M, M + 58), fill=LINE)
    a = ease(t / .5)
    d.rectangle((M, 182, M + 14, 202), fill=mix(AMBER, a)); d.text((M + 28, 176), "YOUR ELECTRICITY BILL · DEC TO FEB", font=TX(26, "Bold"), fill=mix(AMBER, a))
    # big number counting up
    v = 1.19 * ease((t - .2) / 1.3)
    d.text((M - 6, 222), "+Rs", font=HK(88), fill=mix(INK, ease(t / .4)))
    d.text((M + 178, 196), f"{v:.2f}", font=HK(250), fill=mix(AMBER, ease(t / .4)))
    d.text((M, 470), "more per unit, approved by Nepra", font=TX(40, "Bold"), fill=mix(INK, ease((t - 1.2) / .5)))
    # bill rows
    y0 = 560; d.text((M, y0), "WHAT IT ADDS TO A MONTHLY BILL (BEFORE TAX)", font=TX(23, "Bold"), fill=mix(SOFT, ease((t - 1.8) / .4)))
    for i, (u, rs) in enumerate(ROWS):
        st = 2.1 + i * .45; a = ease((t - st) / .5); y = y0 + 50 + i * 102
        if a <= 0: continue
        d.rounded_rectangle((M, y, W - M, y + 86), 18, fill=mix(CARD, a))
        d.text((M + 28, y + 22), f"{u} units", font=TX(36, "SemiBold"), fill=mix(INK, a))
        bw = int(330 * u / 500 * a); d.rounded_rectangle((M + 270, y + 30, M + 270 + max(bw, 8), y + 56), 8, fill=mix(RED, a))
        d.text((W - M - 28, y + 18), f"+Rs{rs}", font=HX(44), fill=mix(AMBER, a), anchor='ra')
    # facts
    fa = ease((t - 4.2) / .6); y = 1030
    for s in ["Quarterly adjustment for July to September, Rs20.8bn in all",
              "Applies across Pakistan, K-Electric customers included",
              "Lifeline and prepaid consumers are exempt"]:
        d.ellipse((M, y + 14, M + 12, y + 26), fill=mix(AMBER, fa)); d.text((M + 28, y), s, font=TX(30, "Medium"), fill=mix(INK, fa)); y += 50
    d.text((M, H - 92), "Rows: The Pakistan Daily's arithmetic at Rs1.19 a unit; taxes add more.", font=TX(20, "Medium"), fill=DIM)
    d.text((M, H - 64), "Sources: Nepra decision via Arab News, HUM News, Pakistan Times", font=TX(20, "Medium"), fill=DIM)
    return c
if __name__ == '__main__':
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT + '.mp4'], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    cov = frame(DUR); cov.save(OUT + '-cover.png'); clip.story(cov).save(OUT + '-story.png')
