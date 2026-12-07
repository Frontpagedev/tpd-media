import subprocess, textwrap
from PIL import Image, ImageDraw, ImageFont
T='/home/claude/tpd_video/'
W,H,TOP,FH,FPS=1080,1350,120,606,30
def F(n,s): return ImageFont.truetype(T+'fonts/'+n,s)
AN=lambda s:F('Anton-Regular.ttf',s); OS=lambda s:F('Oswald.ttf',s)
BG=(8,10,20); GOLD=(232,184,72); GREEN=(80,220,120); GREY=(200,205,215); RED=(222,44,54)
def run(c): subprocess.run(c,check=True)
# (file, crop box) A=1280x800, B=1280x827
SH=[('A.jpg',(0,60,1280,780),7),('B.jpg',(0,70,1280,790),7),('A.jpg',(330,90,830,371),7),('B.jpg',(0,250,640,610),7),('M.jpg',(0,0,1080,608),7),('A.jpg',(560,0,1280,405),7.5)]
for i,(f,b,d) in enumerate(SH):
    im=Image.open(f).convert('RGB').crop(b).resize((W*2,FH*2),Image.LANCZOS); im.save(f'st{i}.png')
    n=int(round(d*FPS)); z=f"1+0.08*on/{n}" if i%2==0 else f"1.08-0.08*on/{n}"
    run(['ffmpeg','-v','error','-y','-i',f'st{i}.png','-vf',f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{FH}:fps={FPS},pad={W}:{H}:0:{TOP}:color=0x080a14,setsar=1,format=yuv420p",'-frames:v',str(n),'-c:v','libx264','-preset','veryfast','-crf','17','-threads','2',f'seg{i}.mp4'])
open('list.txt','w').write(''.join(f"file 'seg{i}.mp4'\n" for i in range(len(SH))))
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','list.txt','-c','copy','base.mp4'])
logo=Image.open(T+'logo.png').convert('RGBA'); logo.thumbnail((70,70))
def ease(t): t=max(0,min(1,t)); return 1-(1-t)**3
def pr(t,a,b): return ease((t-a)/(b-a))
def col(c,p): return c+(int(255*max(0,min(1,p))),)
CR='Photos: PM Office handout. Music: Kevin MacLeod, "Impact Andante" (CC BY 4.0)'
D=[d for _,_,d in SH]
S=[('ISLAMABAD | REKO DIQ ATTACK','PM condoles at Australian and South African missions','Shehbaz Sharif visited both high commissions on Monday, the PM Office said',None),
('THE VICTIMS','One Australian and two South Africans killed','Australian Shane Hudson and South Africans John Enslin and Rudi Rossouw died in the attack',None),
('THE MESSAGE','"Cowardly terrorist attack"','He vowed to bring those responsible to justice. Ishaq Dar and Attaullah Tarar went with him',None),
('THE TOLL','__8__','killed: 5 Pakistanis and 3 foreigners, plus one soldier. All 7 attackers died, the government says',None),
('WHERE','Reko Diq, Chagai, Balochistan','One of the world\'s largest copper and gold deposits. Barrick has suspended all operations',None),
('WHAT NEXT','Pakistan tries to reassure foreign workers and investors','The PM reaffirmed the resolve to fight terrorism. Full story: thepakistandaily.com',None)]
def panel(k,t):
    if k==0: t=t+3
    im=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(im)
    g.rectangle((0,0,W,TOP),fill=BG+(255,)); g.rectangle((0,TOP+FH,W,H),fill=BG+(255,))
    g.rectangle((0,TOP+FH,int(W*min(1,(t-(3 if k==0 else 0))/0.6)),TOP+FH+6),fill=(200,30,40,255))
    im.alpha_composite(logo,(40,26)); g.text((122,42),'THE PAKISTAN DAILY',font=OS(33),fill='white'); g.text((W-40,46),'REKO DIQ',font=OS(30),fill=GOLD,anchor='ra')
    kk,hh,ss,_=S[k]; y=TOP+FH+56
    p=pr(t,0,.35); g.rectangle((60,y+6,72,y+40),fill=col(GREEN,p)); g.text((86,y),kk,font=OS(30),fill=col(GREEN,p)); y+=60
    if hh=='__8__':
        p=pr(t,.1,.5); g.text((60,y-10+int((1-p)*30)),'8',font=AN(170),fill=col(RED,p)); y+=200; hh=None
    else:
        for n,ln in enumerate(textwrap.wrap(hh,27)):
            p=pr(t,.1+n*.15,.6+n*.15); g.text((60,y+int((1-p)*30)),ln,font=AN(68),fill=col((255,255,255),p)); y+=84
    y+=14
    for n,ln in enumerate(textwrap.wrap(ss,50)):
        p=pr(t,.8+n*.15,1.4+n*.15); g.text((60,y),ln,font=OS(34),fill=col(GREY,p)); y+=48
    assert y<H-60,(k,y)
    g.text((60,H-46),CR,font=OS(21),fill=(140,145,160,255))
    return im
TOT=sum(D)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-i','base.mp4','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',T+'audio/Impact_Andante.mp3',
 '-filter_complex',f"[0:v][1:v]overlay=0:0:shortest=1,format=yuv420p[v];[2:a]atrim=0:{TOT},afade=t=in:d=0.3,afade=t=out:st={TOT-2.5}:d=2.5,loudnorm=I=-17:TP=-1.5:LRA=11,aresample=44100[a]",
 '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','aac','-ac','2','-t',str(TOT),'-threads','2','main.mp4'],stdin=subprocess.PIPE)
for k,d in enumerate(D):
    for i in range(int(round(d*FPS))): p.stdin.write(panel(k,i/FPS).tobytes())
p.stdin.close(); p.wait()
run(['ffmpeg','-v','error','-y','-ss','2','-i','base.mp4','-frames:v','1','cbase.png'])
cv=Image.open('cbase.png').convert('RGBA'); cv.alpha_composite(panel(0,7)); cv.convert('RGB').save('cover.png')
run(['ffmpeg','-v','error','-y','-i','main.mp4','-loop','1','-t','0.6','-i','cover.png','-f','lavfi','-t','0.6','-i','anullsrc=r=44100:cl=stereo','-filter_complex','[1:v]fps=30,setsar=1,format=yuv420p[cv];[0:v]setsar=1[mv];[mv][0:a][cv][2:a]concat=n=2:v=1:a=1[v][a]','-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','aac','-movflags','+faststart','TPD_PM_HighCommissions.mp4'])
run(['ffmpeg','-v','error','-y','-i','cover.png','-filter_complex',"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:10,eq=brightness=-0.3[bg];[0:v]scale=810:-1[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2",'-frames:v','1','story.png'])
print(TOT)
