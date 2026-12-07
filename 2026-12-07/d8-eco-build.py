import subprocess, textwrap
from PIL import Image, ImageDraw, ImageFont
T='/home/claude/tpd_video/'; P='/home/claude/d8/in/'
W,H,TOP,FH,FPS=1080,1350,120,606,30
def F(n,s): return ImageFont.truetype(T+'fonts/'+n,s)
AN=lambda s:F('Anton-Regular.ttf',s); OS=lambda s:F('Oswald.ttf',s)
BG=(8,10,20); GOLD=(232,184,72); GREEN=(80,220,120); GREY=(200,205,215)
def run(c): subprocess.run(c,check=True)
C={1:(0,0,1280,720),2:(0,230,850,708),3:(0,40,696,431),4:(0,420,1200,1095),5:(0,60,1280,780),6:(0,90,1280,810),7:(0,650,1200,1325),8:(0,40,1280,760),9:(0,60,1280,780)}
def still(i,src,d,zin=True):
    im=Image.open(P+f'p{src}.jpg').convert('RGB').crop(C[src]).resize((W*2,FH*2),Image.LANCZOS); im.save(f'st{i}.png')
    n=int(round(d*FPS)); z=f"1+0.09*on/{n}" if zin else f"1.09-0.09*on/{n}"
    run(['ffmpeg','-v','error','-y','-i',f'st{i}.png','-vf',f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{FH}:fps={FPS},pad={W}:{H}:0:{TOP}:color=0x080a14,setsar=1,format=yuv420p",'-frames:v',str(n),'-c:v','libx264','-preset','veryfast','-crf','17','-threads','2',f'seg{i}.mp4'])
SH=[(8,3.5),(1,4.0),(4,7.5),(5,7.5),(3,7.5),(2,7.5),(6,7.5),(7,4.0),(9,4.0)]
for i,(s,d) in enumerate(SH): still(i,s,d,i%2==0)
open('list.txt','w').write(''.join(f"file 'seg{i}.mp4'\n" for i in range(len(SH))))
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','list.txt','-c','copy','base.mp4'])
logo=Image.open(T+'logo.png').convert('RGBA'); logo.thumbnail((70,70))
def ease(t): t=max(0,min(1,t)); return 1-(1-t)**3
def pr(t,a,b): return ease((t-a)/(b-a))
def col(c,p): return c+(int(255*max(0,min(1,p))),)
CR='Photos: D-8 Secretariat handout. Music: Kevin MacLeod, "Undaunted" (CC BY 4.0)'
D=[7.5,7.5,7.5,7.5,7.5,7.5,8]
S=[('TEHRAN | 18TH ECO SUMMIT','Two Pakistani diplomats now run two regional blocs','D-8 chief Sohail Mahmood met ECO chief Asad Majeed Khan in Tehran, the D-8 said'),
('THE MEETING','D-8 and ECO to turn their MoU into concrete projects','They discussed joint business forums, business-to-business links and private-sector ties'),
('WHO IS SOHAIL MAHMOOD','Pakistan\'s foreign secretary from 2019 to 2022','The first Pakistani to lead the D-8, in office since January 2026. Based in Istanbul'),
('WHO IS ASAD MAJEED KHAN','Former foreign secretary, ex-ambassador to the US','ECO\'s 14th secretary-general since August 2024, the third Pakistani in the job'),
('WITH IRAN\'S PRESIDENT','Briefed Pezeshkian on the next D-8 summit, in Indonesia in 2027','He also met FM Abbas Araghchi and SCO and CICA officials, the D-8 said'),
('THE OVERLAP','4 countries sit in both blocs','Pakistan, Iran, Turkiye and Azerbaijan. The summit\'s focus: trade, transport and energy links to 2035'),
('TECH TIES','He also met D-8\'s technology transfer network in Tehran','The network is based at Pardis Technology Park. Full story at thepakistandaily.com')]
def panel(k,t):
    if k==0: t=t+3
    im=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(im)
    g.rectangle((0,0,W,TOP),fill=BG+(255,)); g.rectangle((0,TOP+FH,W,H),fill=BG+(255,))
    g.rectangle((0,TOP+FH,int(W*min(1,(t-(3 if k==0 else 0))/0.6)),TOP+FH+6),fill=(200,30,40,255))
    im.alpha_composite(logo,(40,26)); g.text((122,42),'THE PAKISTAN DAILY',font=OS(33),fill='white'); g.text((W-40,46),'DIPLOMACY',font=OS(30),fill=GOLD,anchor='ra')
    kk,hh,ss=S[k]; y=TOP+FH+56
    p=pr(t,0,.35); g.rectangle((60,y+6,72,y+40),fill=col(GREEN,p)); g.text((86,y),kk,font=OS(30),fill=col(GREEN,p)); y+=60
    if k==5:
        p=pr(t,.1,.5); g.text((60,y+int((1-p)*30)),'4',font=AN(150),fill=col(GOLD,p)); g.text((180,y+52),'countries sit in both blocs',font=AN(64),fill=col((255,255,255),pr(t,.3,.8))); y+=190
    else:
        for n,ln in enumerate(textwrap.wrap(hh,27)):
            p=pr(t,.1+n*.15,.6+n*.15); g.text((60,y+int((1-p)*30)),ln,font=AN(68),fill=col((255,255,255),p)); y+=84
    y+=14
    for n,ln in enumerate(textwrap.wrap(ss,52)):
        p=pr(t,.8+n*.15,1.4+n*.15); g.text((60,y),ln,font=OS(34),fill=col(GREY,p)); y+=48
    assert y<H-60,(k,y)
    g.text((60,H-46),CR,font=OS(21),fill=(140,145,160,255))
    return im
TOT=sum(D)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-i','base.mp4','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',T+'audio/Undaunted.mp3',
 '-filter_complex',f"[0:v][1:v]overlay=0:0:shortest=1,format=yuv420p[v];[2:a]atrim=0:{TOT},afade=t=in:d=0.3,afade=t=out:st={TOT-2.5}:d=2.5,loudnorm=I=-17:TP=-1.5:LRA=11,aresample=44100[a]",
 '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','aac','-ac','2','-t',str(TOT),'-threads','2','main.mp4'],stdin=subprocess.PIPE)
for k,d in enumerate(D):
    for i in range(int(round(d*FPS))): p.stdin.write(panel(k,i/FPS).tobytes())
    panel(k,d-.1).save(f'pn{k}.png')
p.stdin.close(); p.wait()
run(['ffmpeg','-v','error','-y','-ss','9','-i','base.mp4','-frames:v','1','cbase.png'])
cv=Image.open('cbase.png').convert('RGBA'); cv.alpha_composite(panel(0,7)); cv.convert('RGB').save('cover.png')
run(['ffmpeg','-v','error','-y','-i','main.mp4','-loop','1','-t','0.6','-i','cover.png','-f','lavfi','-t','0.6','-i','anullsrc=r=44100:cl=stereo','-filter_complex','[1:v]fps=30,setsar=1,format=yuv420p[cv];[0:v]setsar=1[mv];[mv][0:a][cv][2:a]concat=n=2:v=1:a=1[v][a]','-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','aac','-movflags','+faststart','TPD_D8_ECO.mp4'])
run(['ffmpeg','-v','error','-y','-i','cover.png','-filter_complex',"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:10,eq=brightness=-0.3[bg];[0:v]scale=810:-1[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2",'-frames:v','1','story.png'])
print(TOT)
