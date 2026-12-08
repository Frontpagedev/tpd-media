import subprocess, json, math
from PIL import Image, ImageDraw, ImageFont
T='/home/claude/tpd_video/'
W,H,TOP,FH,FPS=1080,1350,120,608,30
def F(n,s): return ImageFont.truetype(T+'fonts/'+n,s)
AN=lambda s:F('Anton-Regular.ttf',s); OS=lambda s:F('Oswald.ttf',s)
BG=(8,10,20); GOLD=(232,184,72); GREEN=(80,220,120); GREY=(190,196,210); RED=(214,48,58); WHITE=(255,255,255)
def run(c): subprocess.run(c,check=True)
logo=Image.open(T+'logo.png').convert('RGBA'); logo.thumbnail((70,70))
MAP=Image.open('map.png'); MJ=json.load(open('map.json'))
def ease(t): t=max(0,min(1,t)); return 1-(1-t)**3
def pr(t,a,b): return ease((t-a)/(b-a))
def col(c,p): return c+(int(255*max(0,min(1,p))),)
def wrapw(g,s,f,w):
    out=[];cur=''
    for x in s.split():
        n=(cur+' '+x).strip()
        if g.textlength(n,font=f)<=w: cur=n
        else: out.append(cur); cur=x
    out.append(cur); return out
def para(g,y,s,f,c,p,lh,w=960,x=60):
    for ln in wrapw(g,s,f,w): g.text((x,y+int((1-p)*24)),ln,font=f,fill=col(c,p)); y+=lh
    return y
def top(im,g,t,tot):
    g.rectangle((0,0,W,TOP),fill=BG+(255,)); im.alpha_composite(logo,(40,26)); g.text((122,42),'THE PAKISTAN DAILY',font=OS(33),fill='white'); g.text((W-40,46),'REKO DIQ',font=OS(30),fill=GOLD,anchor='ra')
    g.rectangle((0,TOP-4,int(W*t/tot),TOP),fill=GOLD+(255,))
FOOT='Footage: Government of Pakistan handout. Sources: Dawn, HUM, Nukta, AP, Khaama Press. Music: Kevin MacLeod (CC BY 4.0)'
D=[15.2,8,8,8.5,8,8]; TOT=sum(D); ST=[sum(D[:i]) for i in range(len(D))]
def kick(g,s,p,y=None):
    y=y or TOP+80; g.rectangle((60,y+6,72,y+40),fill=col(GREEN,p)); g.text((86,y),s,font=OS(30),fill=col(GREEN,p))
def frame(k,t):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(im)
    if k==0:
        g.rectangle((0,TOP+FH,W,H),fill=BG+(255,)); g.rectangle((0,TOP+FH,W,TOP+FH+6),fill=(200,30,40,255))
        g.rectangle((40,TOP+20,330,TOP+62),fill=(200,30,40,230)); g.text((56,TOP+24),'STRIKE FOOTAGE · NIMROZ',font=OS(26),fill='white')
        y=TOP+FH+44; kick(g,'OPERATION GHAZAB LIL HAQ',1,y); y+=66
        if t<7.6:
            y=para(g,y,'Pakistan strikes Reko Diq attack planners inside Afghanistan',AN(70),WHITE,1,84)
            para(g,y+14,'Over three dozen terrorists killed in Nimroz overnight, the government says',OS(38),GREY,1,52)
        else:
            q=pr(t,7.6,8.0)
            y=para(g,y,'A "planning and facilitation complex" hit on the night of 7/8 December',AN(66),WHITE,q,80)
            para(g,y+14,'Footage released by the government. The strike was announced by Information Minister Attaullah Tarar',OS(36),GREY,pr(t,8.2,8.8),50)
    else:
        g.rectangle((0,TOP,W,H),fill=BG+(255,))
        for x in range(0,W,60): g.line((x,TOP,x,H),fill=(14,18,34,255))
        for y in range(TOP,H,60): g.line((0,y,W,y),fill=(14,18,34,255))
        if k==1:
            kick(g,'THE GOVERNMENT\'S TOLL',pr(t,0,.4))
            v=36*pr(t,.3,2.2); g.text((60,TOP+150),f'{int(v)}+',font=AN(300),fill=col(GOLD,pr(t,.2,.6)))
            y=para(g,TOP+540,'"More than three dozen terrorists" killed, including "high-value targets"',OS(46),WHITE,pr(t,1.4,2.0),62)
            para(g,y+20,'The terrorists were planning another attack inside Pakistan from Afghan soil, the statement says',OS(38),GREY,pr(t,2.6,3.2),52)
        if k==2:
            kick(g,'WHERE',pr(t,0,.4))
            ox,oy=W-MJ['w']-40,TOP+130; im.alpha_composite(MAP,(ox,oy)); g=ImageDraw.Draw(im)
            px,py=ox+MJ['px'],oy+MJ['py']
            p=pr(t,.3,.8); g.ellipse((px-12,py-12,px+12,py+12),fill=col(GOLD,p)); g.text((px+22,py-4),'REKO DIQ',font=OS(28),fill=col(WHITE,p))
            sx,sy=px-40,py-110
            p2=pr(t,1.2,2.4)
            for i in range(30):
                f=i/30
                if f>p2: break
                x=px+(sx-px)*f; y=py+(sy-py)*f; g.ellipse((x-3,y-3,x+3,y+3),fill=col(RED,1))
            if p2>=1:
                r=14+8*abs(math.sin(t*4)); g.ellipse((sx-r,sy-r,sx+r,sy+r),outline=(255,90,90,255),width=4); g.ellipse((sx-8,sy-8,sx+8,sy+8),fill=RED+(255,))
                g.text((sx,sy-30),'NIMROZ, AFGHANISTAN',font=AN(40),fill=col(WHITE,pr(t,2.4,2.9)),anchor='md')
            para(g,TOP+820,'Nimroz borders Chagai district, where the Reko Diq camp was attacked on 4-5 December',OS(40),WHITE,pr(t,3.0,3.6),56)
        if k==3:
            kick(g,'WHO WAS TARGETED',pr(t,0,.4))
            g.text((60,TOP+150),'SUDAIS',font=AN(170),fill=col(WHITE,pr(t,.2,.7))); g.text((60,TOP+340),'BALOCH',font=AN(170),fill=col(RED,pr(t,.4,.9)))
            y=para(g,TOP+580,'The government says he was the main link between India\'s RAW and the Afghan Taliban, and helped plan the Reko Diq attack',OS(42),WHITE,pr(t,1.2,1.8),58)
            para(g,y+20,'The Pakistan Daily could not independently verify these claims',OS(34),GOLD,pr(t,2.6,3.2),48)
        if k==4:
            kick(g,'THE AFGHAN SIDE',pr(t,0,.4))
            g.text((60,TOP+150),'3',font=AN(300),fill=col(RED,pr(t,.2,.6))); g.text((300,TOP+250),'security personnel killed',font=AN(64),fill=col(WHITE,pr(t,.6,1.1)))
            g.text((300,TOP+340),'and 4 injured',font=AN(64),fill=col(WHITE,pr(t,.8,1.3)))
            y=para(g,TOP+560,'Nimroz officials say Pakistani aircraft hit a security post. Taliban spokesman Zabihullah Mujahid confirmed the deaths, AP and Khaama Press reported',OS(40),WHITE,pr(t,1.6,2.2),56)
        if k==5:
            kick(g,'WHAT IS GHAZAB LIL HAQ',pr(t,0,.4))
            y=para(g,TOP+150,'Pakistan\'s 2026 campaign against militant havens in Afghanistan',AN(76),WHITE,pr(t,.2,.8),90)
            y=para(g,y+30,'The Reko Diq attack killed eight hostages, including three foreign nationals. Pakistan vows those involved "will be brought to justice, wherever they may be"',OS(40),GREY,pr(t,1.4,2.0),56)
            g.text((W-60,H-130),'thepakistandaily.com',font=OS(38),fill=col(WHITE,pr(t,3,3.6)),anchor='ra')
    top(im,g,ST[k]+t,TOT)
    g.text((60,H-46),FOOT,font=OS(19),fill=(140,145,160,255))
    return im
# base: footage seg + black
run(['ffmpeg','-v','error','-y','-i','src.mp4','-vf',f"fps=30,crop=840:473:4:2,scale=1080:608,zoompan=z='1+0.0006*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x608:fps={FPS},pad={W}:{H}:0:{TOP}:color=0x080a14,setsar=1,format=yuv420p",'-t',str(D[0]),'-an','-c:v','libx264','-preset','veryfast','-crf','18','s0.mp4'])
run(['ffmpeg','-v','error','-y','-f','lavfi','-t',str(TOT-D[0]),'-i',f'color=c=0x080a14:s={W}x{H}:r={FPS}','-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','s1.mp4'])
open('l.txt','w').write("file 's0.mp4'\nfile 's1.mp4'\n")
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','l.txt','-c','copy','base.mp4'])
p=subprocess.Popen(['ffmpeg','-v','error','-y','-i','base.mp4','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',T+'audio/Stormfront.mp3','-filter_complex',f"[0:v][1:v]overlay=0:0:shortest=1,format=yuv420p[v];[2:a]atrim=0:{TOT},afade=t=in:d=0.3,afade=t=out:st={TOT-2.5}:d=2.5,loudnorm=I=-17:TP=-1.5:LRA=11,aresample=44100[a]",'-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','aac','-ac','2','-t',str(TOT),'-threads','2','main.mp4'],stdin=subprocess.PIPE)
for k,d in enumerate(D):
    for i in range(int(round(d*FPS))): p.stdin.write(frame(k,i/FPS).tobytes())
    frame(k,d-.1).save(f'k{k}.png')
p.stdin.close(); p.wait()
run(['ffmpeg','-v','error','-y','-ss','13','-i','base.mp4','-frames:v','1','cb.png'])
cv=Image.open('cb.png').convert('RGBA'); cv.alpha_composite(frame(0,3)); cv.convert('RGB').save('cover.png')
run(['ffmpeg','-v','error','-y','-i','main.mp4','-loop','1','-t','0.6','-i','cover.png','-f','lavfi','-t','0.6','-i','anullsrc=r=44100:cl=stereo','-filter_complex','[1:v]fps=30,setsar=1,format=yuv420p[cv];[0:v]setsar=1[mv];[mv][0:a][cv][2:a]concat=n=2:v=1:a=1[v][a]','-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','aac','-movflags','+faststart','TPD_Nimroz_Strike.mp4'])
run(['ffmpeg','-v','error','-y','-i','cover.png','-filter_complex',"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:10,eq=brightness=-0.3[bg];[0:v]scale=810:-1[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2",'-frames:v','1','story.png'])
print(TOT)
