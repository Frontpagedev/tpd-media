import subprocess
from PIL import Image, ImageDraw, ImageFont
T='/home/claude/tpd_video/'
W,H,TOP,FH,FPS=1080,1350,120,608,30
def F(n,s): return ImageFont.truetype(T+'fonts/'+n,s)
AN=lambda s:F('Anton-Regular.ttf',s); OS=lambda s:F('Oswald.ttf',s)
BG=(8,10,20); GOLD=(232,184,72); GREEN=(80,220,120); GREY=(190,196,210); RED=(214,48,58); WHITE=(255,255,255)
def run(c): subprocess.run(c,check=True)
logo=Image.open(T+'logo.png').convert('RGBA'); logo.thumbnail((70,70))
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
A0=5.8
SUBS=[(0,11.3,'"On 4 December, terrorists who have Afghanistan\'s full support,"'),(11.3,16.0,'"and others who are Pakistan\'s enemies,"'),(16.0,23.4,'"who are also fully backing these terrorists,"'),(23.4,34.3,'"carried out terrorism there, in which Pakistanis were martyred,"'),(34.3,50.1,'"along with foreigners working there: two from South Africa and one from Australia."'),(50.1,58.5,'"The whole nation strongly condemned it,"'),(58.5,65.8,'"and today the entire cabinet condemns it in the strongest terms."')]
D=[65.7,8.5,9]; TOT=sum(D); ST=[0,D[0],D[0]+D[1]]
CR='Video: PM Office / PTV handout. Sources: Dunya News, HUM News, Dawn, AP. Music: Kevin MacLeod (CC BY 4.0)'
def top(im,g,tt):
    g.rectangle((0,0,W,TOP),fill=BG+(255,)); im.alpha_composite(logo,(40,26)); g.text((122,42),'THE PAKISTAN DAILY',font=OS(33),fill='white'); g.text((W-40,46),'FEDERAL CABINET',font=OS(30),fill=GOLD,anchor='ra')
    g.rectangle((0,TOP-4,int(W*tt/TOT),TOP),fill=GOLD+(255,))
def kick(g,s,p,y):
    g.rectangle((60,y+6,72,y+40),fill=col(GREEN,p)); g.text((86,y),s,font=OS(30),fill=col(GREEN,p))
def frame(k,t):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(im)
    if k==0:
        g.rectangle((0,TOP+FH,W,H),fill=BG+(255,)); g.rectangle((0,TOP+FH,W,TOP+FH+6),fill=(200,30,40,255))
        nm,rl='SHEHBAZ SHARIF','Prime Minister | Federal cabinet, 8 December'
        CUT=[(0,2.15),(32.8,35.1),(40.9,43.0),(59.6,63.7)]
        if not any(a<=t<b for a,b in CUT):
          g.rectangle((40,TOP+FH-92,40+max(g.textlength(nm,font=AN(40)),g.textlength(rl,font=OS(24)))+40,TOP+FH-18),fill=(8,10,20,215))
          g.text((60,TOP+FH-88),nm,font=AN(40),fill='white'); g.text((60,TOP+FH-42),rl,font=OS(24),fill=GOLD)
        y=TOP+FH+40; kick(g,'PM: AFGHANISTAN FULLY BACKED REKO DIQ ATTACKERS',1,y); y+=70
        cur=[s for s in SUBS if s[0]<=t<s[1]]
        if cur:
            s0,s1,tx=cur[0]; q=1 if s0==0 else pr(t,s0,s0+.25)
            for ln in wrapw(g,tx,AN(60),960): g.text((60,y),ln,font=AN(60),fill=col(WHITE,q)); y+=76
        g.text((60,H-40),'Translation from Urdu: The Pakistan Daily',font=OS(22),fill=(150,155,170,255))
    else:
        g.rectangle((0,TOP,W,H),fill=BG+(255,))
        for x in range(0,W,60): g.line((x,TOP,x,H),fill=(14,18,34,255))
        if k==1:
            kick(g,'THE CABINET',pr(t,0,.4),TOP+80)
            g.text((60,TOP+150),'UNANIMOUS',font=AN(190),fill=col(RED,pr(t,.2,.7)))
            y=para(g,TOP+410,'The federal cabinet adopted a resolution strongly condemning the Reko Diq attack',OS(46),WHITE,pr(t,1.0,1.6),62)
            y=para(g,y+30,'The PM also accused India of being fully involved, and urged the world to turn condemnation into concrete support against terrorism',OS(40),GREY,pr(t,2.4,3.0),56)
            g.text((60,H-46),CR,font=OS(19),fill=(140,145,160,255))
        if k==2:
            kick(g,'HOURS EARLIER',pr(t,0,.4),TOP+80)
            y=para(g,TOP+150,'Pakistan says it struck Reko Diq attack planners in Afghanistan\'s Nimroz',AN(76),WHITE,pr(t,.2,.8),90)
            y=para(g,y+30,'The government says more than three dozen terrorists were killed. Nimroz officials say three Afghan security personnel died',OS(40),GREY,pr(t,1.6,2.2),56)
            y=para(g,y+30,'Kabul has not responded to the PM\'s cabinet remarks',OS(36),GOLD,pr(t,3.2,3.8),50) if False else y
            g.text((W-60,H-130),'thepakistandaily.com',font=OS(38),fill=col(WHITE,pr(t,3,3.6)),anchor='ra')
            g.text((60,H-46),CR,font=OS(19),fill=(140,145,160,255))
    top(im,g,ST[k]+t)
    return im
z="if(lt(mod(t\\,16)\\,8)\\,1\\,1.1)"
run(['ffmpeg','-v','error','-y','-ss',str(A0),'-t',str(D[0]),'-i','src.mp4','-vf',f"scale=1080:608,scale=w='trunc(1080*{z}/2)*2':h='trunc(608*{z}/2)*2':eval=frame,crop=1080:608,pad={W}:{H}:0:{TOP}:color=0x080a14,setsar=1,fps={FPS},format=yuv420p",'-af','loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100','-ac','2','-c:v','libx264','-preset','veryfast','-crf','18','-c:a','aac','s0.mp4'])
run(['ffmpeg','-v','error','-y','-f','lavfi','-t',str(D[1]+D[2]),'-i',f'color=c=0x080a14:s={W}x{H}:r={FPS}','-ss','20','-t',str(D[1]+D[2]),'-i',T+'audio/Stormfront.mp3','-map','0:v','-map','1:a','-af',f'afade=t=in:d=0.4,afade=t=out:st={D[1]+D[2]-2}:d=2,loudnorm=I=-20,aresample=44100','-ac','2','-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-c:a','aac','-shortest','s1.mp4'])
open('l.txt','w').write("file 's0.mp4'\nfile 's1.mp4'\n")
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','l.txt','-c:v','libx264','-preset','veryfast','-crf','18','-c:a','aac','base.mp4'])
p=subprocess.Popen(['ffmpeg','-v','error','-y','-i','base.mp4','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-filter_complex','[0:v][1:v]overlay=0:0:shortest=1,format=yuv420p[v]','-map','[v]','-map','0:a','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','copy','-threads','2','main.mp4'],stdin=subprocess.PIPE)
for k,d in enumerate(D):
    for i in range(int(round(d*FPS))): p.stdin.write(frame(k,i/FPS).tobytes())
    frame(k,d-.1).save(f'k{k}.png')
p.stdin.close(); p.wait()
run(['ffmpeg','-v','error','-y','-ss','3','-i','base.mp4','-frames:v','1','cb.png'])
cv=Image.open('cb.png').convert('RGBA'); cv.alpha_composite(frame(0,1)); cv.convert('RGB').save('cover.png')
run(['ffmpeg','-v','error','-y','-i','main.mp4','-loop','1','-t','0.6','-i','cover.png','-f','lavfi','-t','0.6','-i','anullsrc=r=44100:cl=stereo','-filter_complex','[1:v]fps=30,setsar=1,format=yuv420p[cv];[0:v]setsar=1[mv];[mv][0:a][cv][2:a]concat=n=2:v=1:a=1[v][a]','-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','aac','-movflags','+faststart','TPD_PM_Cabinet_RekoDiq.mp4'])
run(['ffmpeg','-v','error','-y','-i','cover.png','-filter_complex',"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:10,eq=brightness=-0.3[bg];[0:v]scale=810:-1[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2",'-frames:v','1','story.png'])
print(TOT)
