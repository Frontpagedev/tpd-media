import subprocess, math, os
from PIL import Image, ImageDraw, ImageFont
T='/home/claude/tpd_video/'
W,H,TOP,FH,FPS=1080,1350,120,608,30
def F(n,s): return ImageFont.truetype(T+'fonts/'+n,s)
AN=lambda s:F('Anton-Regular.ttf',s); OS=lambda s:F('Oswald.ttf',s)
BG=(8,10,20); GOLD=(232,184,72); GREEN=(80,220,120); GREY=(190,196,210); RED=(214,48,58); WHITE=(255,255,255); DIM=(40,48,70)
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
PARADE=os.path.exists('parade.jpg') and os.path.getsize('parade.jpg')>50000
# kind: photo / clip / anim
SC=[('photo','blue_hour_at_pakistan_monument.jpg',7.5),('anim','line',7.5),('anim','ladder',8.5),('clip',('/mnt/user-data/uploads/trim_5E395324-15D8-4B03-B500-63A3C1B151A8.mp4',8,'scale=1080:608'),8),
('anim','bars',10),('clip',('/home/claude/cab/src.mp4',7,'scale=1080:608'),6.5),('photo','faisal_mosque_fountain_area.jpg',8),('anim','end',7.5)]
D=[s[2] for s in SC]; TOT=sum(D); ST=[sum(D[:i]) for i in range(len(D))]
fs=[]
for i,(k,src,d) in enumerate(SC):
    o=f's{i}.mp4'; n=int(round(d*FPS))
    if k=='photo':
        im=Image.open(src).convert('RGB'); w,h=im.size; tw=int(h*1080/608)
        if tw<=w: im=im.crop(((w-tw)//2,0,(w-tw)//2+tw,h))
        else: th=int(w*608/1080); im=im.crop((0,(h-th)//2,w,(h-th)//2+th))
        im.resize((2160,1216),Image.LANCZOS).save(f'p{i}.png')
        run(['ffmpeg','-v','error','-y','-i',f'p{i}.png','-vf',f"zoompan=z='1+0.10*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x608:fps={FPS},pad={W}:{H}:0:{TOP}:color=0x080a14,setsar=1,format=yuv420p",'-frames:v',str(n),'-c:v','libx264','-preset','veryfast','-crf','17',o])
    elif k=='clip':
        p,a,vf=src
        run(['ffmpeg','-v','error','-y','-ss',str(a),'-i',p,'-t',str(d),'-vf',f"{vf},pad={W}:{H}:0:{TOP}:color=0x080a14,setsar=1,fps={FPS},format=yuv420p",'-an','-frames:v',str(n),'-c:v','libx264','-preset','veryfast','-crf','18',o])
    else:
        run(['ffmpeg','-v','error','-y','-f','lavfi','-t',str(d),'-i',f'color=c=0x080a14:s={W}x{H}:r={FPS}','-frames:v',str(n),'-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast',o])
    fs.append(o)
open('l.txt','w').write(''.join(f"file '{f}'\n" for f in fs))
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','l.txt','-c','copy','base.mp4'])
CR='Photos: Muhammad Ashar, Shahzaib Damn Cruze / Wikimedia Commons (CC BY-SA 4.0). Video: PM Office handout. Data: Lowy Institute'
def top(im,g,tt):
    g.rectangle((0,0,W,TOP),fill=BG+(255,)); im.alpha_composite(logo,(40,26)); g.text((122,42),'THE PAKISTAN DAILY',font=OS(33),fill='white'); g.text((W-40,46),'ASIA POWER INDEX 2026',font=OS(30),fill=GOLD,anchor='ra')
    g.rectangle((0,TOP-4,int(W*tt/TOT),TOP),fill=GOLD+(255,))
def kick(g,s,p,y): g.rectangle((60,y+6,72,y+40),fill=col(GREEN,p)); g.text((86,y),s,font=OS(30),fill=col(GREEN,p))
def lower(im,g,t,kk,hh,ss,first=False,hs=66):
    g.rectangle((0,TOP+FH,W,H),fill=BG+(255,)); g.rectangle((0,TOP+FH,W,TOP+FH+6),fill=(200,30,40,255))
    y=TOP+FH+44; kick(g,kk,1 if first else pr(t,0,.4),y); y+=64
    for n,ln in enumerate(wrapw(g,hh,AN(hs),960)):
        p=1 if first else pr(t,.1+n*.15,.6+n*.15); g.text((60,y+int((1-p)*30)),ln,font=AN(hs),fill=col(WHITE,p)); y+=hs+16
    para(g,y+12,ss,OS(36),GREY,pr(t,.4,1.0) if first else pr(t,.9,1.5),50)
def grid(g):
    g.rectangle((0,TOP,W,H),fill=BG+(255,))
    for x in range(0,W,60): g.line((x,TOP,x,H),fill=(14,18,34,255))
    for y in range(TOP,H,60): g.line((0,y,W,y),fill=(14,18,34,255))
def frame(k,t):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(im); kind,src,d=SC[k]
    if k==0: lower(im,g,t,'LOWY INSTITUTE | 8 DECEMBER','Pakistan is now a "middle power" in Asia','It ranks 16th of 27 countries in the Asia Power Index 2026, crossing the 15-point line that marks a middle power',True)
    elif src=='line':
        grid(g); kick(g,'THE SCORE',pr(t,0,.4),TOP+70)
        x0,x1=140,940; yb=TOP+760; sc=lambda v: yb-(v-13.6)*330
        g.line((x0,sc(15),x1+60,sc(15)),fill=col(GOLD,pr(t,.2,.8)),width=3)
        g.text((x0,sc(15)-44),'MIDDLE POWER LINE: 15',font=OS(30),fill=col(GOLD,pr(t,.4,1)))
        p=pr(t,1.0,3.2); xa,ya=x0+80,sc(14.4); xb,yb2=x1-80,sc(15.0)
        xe=xa+(xb-xa)*p; ye=ya+(yb2-ya)*p
        g.line((xa,ya,xe,ye),fill=GREEN+(255,),width=10); g.ellipse((xa-14,ya-14,xa+14,ya+14),fill=WHITE+(255,))
        g.text((xa,ya+26),'2025',font=OS(30),fill=GREY+(255,),anchor='ma'); g.text((xa,ya-80),'14.4',font=AN(60),fill=WHITE+(255,),anchor='ma')
        if p>.98:
            r=16+6*abs(math.sin(t*4)); g.ellipse((xb-r,yb2-r,xb+r,yb2+r),fill=GREEN+(255,))
            g.text((xb,yb2-150),'15.0',font=AN(120),fill=col(GREEN,pr(t,3.2,3.6)),anchor='ma'); g.text((xb,yb2+30),'2026',font=OS(30),fill=GREY+(255,),anchor='ma')
        y=para(g,TOP+830,'Pakistan gained 0.6 points in a year',AN(64),WHITE,pr(t,3.6,4.2),80)
        para(g,y+6,'Lowy says it "punched above its weight" in 2026',OS(38),GREY,pr(t,4.4,5.0),52)
    elif src=='ladder':
        grid(g); kick(g,'WHERE PAKISTAN SITS',pr(t,0,.4),TOP+70)
        rows=[('SUPER POWERS','70+ points','United States, China',2,RED),('MAJOR POWER','40+ points','India, on 40.5',1,GOLD),('MIDDLE POWERS','15+ points','13 countries, now including Pakistan',13,GREEN),('MINOR POWERS','under 15','11 countries',11,GREY)]
        y=TOP+150
        for i,(a,b,c,n,cc) in enumerate(rows):
            p=pr(t,.3+i*.8,.9+i*.8); hl=(i==2)
            g.rounded_rectangle((60,y,60+int(960*p),y+150),16,fill=(22,28,48,255) if not hl else (20,54,40,255),outline=col(cc,p),width=3 if hl else 1)
            g.text((90,y+18),a,font=AN(50),fill=col(cc,p)); g.text((W-90,y+26),b,font=OS(32),fill=col(GREY,p),anchor='ra'); g.text((90,y+90),c,font=OS(36),fill=col(WHITE,p))
            y+=172
        p=pr(t,4.2,4.9)
        g.text((60,y+20),'15th Philippines',font=OS(38),fill=col(GREY,p)); g.text((W//2,y+14),'16th PAKISTAN',font=AN(48),fill=col(GREEN,p),anchor='ma'); g.text((W-60,y+20),'17th North Korea',font=OS(38),fill=col(GREY,p),anchor='ra')
        para(g,y+100,'Pakistan now ranks ahead of North Korea, and one place behind the Philippines',OS(34),GREY,pr(t,5.0,5.6),48)
    elif k==3:
        g.rectangle((40,TOP+20,560,TOP+62),fill=(8,10,20,220)); g.text((56,TOP+24),'PM Sharif arrives in Tehran, December 2026',font=OS(26),fill='white')
        lower(im,g,t,'WHY: DIPLOMACY','Diplomatic influence jumped 2.8 points','Lowy credits Pakistan\'s shuttle diplomacy and its role in US-Iran ceasefire talks, the "Islamabad Memorandum"')
    elif src=='bars':
        grid(g); kick(g,'PAKISTAN\'S RANK ON EACH MEASURE (OF 27)',pr(t,0,.4),TOP+60)
        M=[('Future resources',6,''),('Military capability',10,'+0.9'),('Resilience',14,'+0.5'),('Defence networks',14,''),('Diplomatic influence',15,'+2.8'),('Economic capability',18,''),('Economic relationships',20,''),('Cultural influence',21,'+0.7')]
        y=TOP+140
        for i,(nm,r,ch) in enumerate(M):
            p=pr(t,.3+i*.45,.9+i*.45); c=GREEN if r<=10 else (GOLD if r<=15 else RED)
            g.text((60,y+4),nm,font=OS(36),fill=col(WHITE,p))
            wmax=430; wv=int(wmax*(28-r)/27*p); g.rounded_rectangle((470,y+6,470+wmax,y+50),10,fill=DIM+(255,)); 
            if wv>12: g.rounded_rectangle((470,y+6,470+wv,y+50),10,fill=col(c,1))
            g.text((925,y-4),f'{r}',font=AN(52),fill=col(c,p)); 
            if ch: g.text((W-40,y+6),ch,font=OS(34),fill=col(GREEN,p),anchor='ra')
            y+=96
        para(g,y+20,'Strongest on future resources and military. Weakest on trade and cultural reach',OS(38),WHITE,pr(t,4.4,5.0),52)
    elif k==5: lower(im,g,t,'LEADERSHIP','Experts rated PM Shehbaz Sharif\'s leadership more highly','Military capability also rose 0.9 points, to 10th in the region',hs=58)
    elif k==6: lower(im,g,t,'THE WARNING','Lowy expects the diplomatic gain to be short-lived','Hostilities resumed within a month of the ceasefire. Pakistan\'s economy ranks only 18th, and it "yields less power than expected"',hs=60)
    else:
        grid(g); kick(g,'THE BIGGER PICTURE',pr(t,0,.4),TOP+70)
        g.text((60,TOP+150),'5.3',font=AN(260),fill=col(GOLD,pr(t,.2,.7))); g.text((440,TOP+220),'points now separate',font=AN(56),fill=col(WHITE,pr(t,.6,1.1))); g.text((440,TOP+296),'the US and China',font=AN(56),fill=col(WHITE,pr(t,.7,1.2)))
        y=para(g,TOP+500,'The smallest US lead since the index began in 2018',OS(42),GREY,pr(t,1.4,2.0),56)
        y=para(g,y+30,'India is the only "major power", on 40.5 points',OS(42),WHITE,pr(t,2.4,3.0),56)
        y=para(g,y+30,'Lowy\'s caution for Pakistan: the diplomatic gain may not last',OS(42),GREEN,pr(t,3.4,4.0),56)
        g.text((W-60,H-120),'Full story: thepakistandaily.com',font=OS(36),fill=col(WHITE,pr(t,4.4,5)),anchor='ra')
    top(im,g,ST[k]+t); g.text((60,H-46),CR,font=OS(18),fill=(140,145,160,255))
    return im
p=subprocess.Popen(['ffmpeg','-v','error','-y','-i','base.mp4','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',T+'audio/Undaunted.mp3','-filter_complex',f"[0:v][1:v]overlay=0:0:shortest=1,format=yuv420p[v];[2:a]atrim=0:{TOT},afade=t=in:d=0.3,afade=t=out:st={TOT-2.5}:d=2.5,loudnorm=I=-17:TP=-1.5:LRA=11,aresample=44100[a]",'-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','aac','-ac','2','-t',str(TOT),'-threads','2','main.mp4'],stdin=subprocess.PIPE)
for k,d in enumerate(D):
    for i in range(int(round(d*FPS))): p.stdin.write(frame(k,i/FPS).tobytes())
    frame(k,d-.1).save(f'k{k}.png')
p.stdin.close(); p.wait()
run(['ffmpeg','-v','error','-y','-ss','6','-i','base.mp4','-frames:v','1','cb.png'])
cv=Image.open('cb.png').convert('RGBA'); cv.alpha_composite(frame(0,7)); cv.convert('RGB').save('cover.png')
run(['ffmpeg','-v','error','-y','-i','main.mp4','-loop','1','-t','0.6','-i','cover.png','-f','lavfi','-t','0.6','-i','anullsrc=r=44100:cl=stereo','-filter_complex','[1:v]fps=30,setsar=1,format=yuv420p[cv];[0:v]setsar=1[mv];[mv][0:a][cv][2:a]concat=n=2:v=1:a=1[v][a]','-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','aac','-movflags','+faststart','TPD_Pakistan_Middle_Power.mp4'])
run(['ffmpeg','-v','error','-y','-i','cover.png','-filter_complex',"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:10,eq=brightness=-0.3[bg];[0:v]scale=810:-1[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2",'-frames:v','1','story.png'])
print(TOT)
