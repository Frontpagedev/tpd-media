import sys; sys.path.insert(0,'/home/claude/wb')
import anim as A
from anim import *
SRC='Sources: APP, HUM News, Geo, Dunya News, 24NewsHD, Daily Qudrat'
MUS='Music: Kevin MacLeod, "Impact Andante" (CC BY 4.0)'
def wrap(d,s,f,w):
    out=[];cur=''
    for x in s.split():
        n=(cur+' '+x).strip()
        if d.textlength(n,font=f)<=w: cur=n
        else: out.append(cur); cur=x
    out.append(cur); return out
def block(d,y,s,f,col,t0,t,lh,step=.15):
    for i,ln in enumerate(wrap(d,s,f,960)): txt(d,(60,y),ln,f,col,prog(t,t0+i*step,t0+.6+i*step)); y+=lh
    return y
def house(d,name,p):
    w=d.textlength(name,font=OS(30))+40; d.rounded_rectangle((W-60-w,180,W-60,228),24,outline=fade(GOLD,p),width=2); txt(d,(W-80,186),name,OS(30),GOLD,p,0,'ra')
def s1(t):
    t=t+2.5; im,d=base(t-2.5,TOT); kicker(d,'PARLIAMENT ON REKO DIQ',1); house(d,'7 DECEMBER',1)
    txt(d,(60,300),'SENATE',AN(170),WHITE,1); txt(d,(60,490),'UNANIMOUS',AN(170),RED,1)
    y=block(d,720,'A cross-party resolution condemned the Reko Diq attack and called on the UN to act against state-sponsored terrorism',OS(46),WHITE,0,t,62)
    txt(d,(60,y+30),'Both houses set aside their agenda to debate it',OS(38),GREY,prog(t-2.5,.8,1.4))
    foot(d,SRC); return im
def s2(t):
    im,d=base(t+7,TOT); kicker(d,'TALAL CHAUDHRY IN THE SENATE',prog(t,0,.4)); house(d,'SENATE',prog(t,0,.4))
    v=int(1702*prog(t,.3,2.4)); txt(d,(60,290),f'{v:,}',AN(240),GOLD,prog(t,.2,.6))
    txt(d,(60,560),'people were at the camp when it was attacked',OS(44),WHITE,prog(t,1.0,1.6))
    v2=int(341*prog(t,2.2,3.8)); txt(d,(60,700),f'{v2}',AN(200),RED,prog(t,2.1,2.5))
    txt(d,(60,930),'of them foreign nationals, the interior minister of state said',OS(40),WHITE,prog(t,3.0,3.6))
    txt(d,(60,1010),'The attackers aimed to take them hostage, he told senators',OS(36),GREY,prog(t,3.8,4.4))
    foot(d,SRC); return im
def s3(t):
    im,d=base(t+15,TOT); kicker(d,'MOHSIN NAQVI IN THE NATIONAL ASSEMBLY',prog(t,0,.4))
    txt(d,(60,290),'2,000 kg',AN(200),GOLD,prog(t,.2,.7)); txt(d,(60,520),'of explosives in the attackers\' vehicle',OS(44),WHITE,prog(t,.8,1.4))
    p=prog(t,1.6,3.0); d.rounded_rectangle((60,620,1020,660),20,fill=DIM)
    d.rounded_rectangle((60,620,60+int(960*p),660),20,fill=GREEN)
    txt(d,(60,690),'1,693',AN(160),GREEN,prog(t,1.6,2.1)); txt(d,(470,745),'of 1,702 people rescued',OS(44),WHITE,prog(t,2.2,2.8),0)
    txt(d,(60,920),'Security forces engaged the vehicle about 150 metres out,',OS(38),GREY,prog(t,3.2,3.8))
    txt(d,(60,975),'before it could reach the camp, ministers said',OS(38),GREY,prog(t,3.4,4.0))
    foot(d,SRC); return im
def s4(t):
    im,d=base(t+23,TOT); kicker(d,'NAQVI\'S ALLEGATION',prog(t,0,.4)); house(d,'NATIONAL ASSEMBLY',prog(t,0,.4))
    txt(d,(60,260),'"',AN(260),RED,prog(t,.1,.5),0)
    y=block(d,420,'How did an Indian TV channel get exclusive footage of the attack?',AN(84),WHITE,.3,t,100)
    y=block(d,y+40,'Naqvi said the banned group had not released that video, and that India was clearly involved.',OS(38),GREY,2.0,t,52)
    foot(d,SRC); return im
def s5(t):
    im,d=base(t+31,TOT); kicker(d,'KHAWAJA ASIF',prog(t,0,.4)); house(d,'DEFENCE MINISTER',prog(t,0,.4))
    y=block(d,280,'Officers who refuse postings in Balochistan and KP should quit',AN(90),WHITE,.2,t,105)
    y=block(d,y+40,'He asked whether any soldier had ever refused to serve there, and urged parties to show solidarity over Reko Diq',OS(40),GREY,1.8,t,56)
    foot(d,SRC); return im
def s6(t):
    im,d=base(t+39,TOT); kicker(d,'THE QUESTIONS',prog(t,0,.4))
    y=block(d,270,'Lawmakers asked how the attackers got in',AN(90),WHITE,.2,t,105)
    pts=[('PPP\'s Naveed Qamar','asked what the government will do to stop it happening again'),('Opposition members','blamed worsening security in Balochistan and sought a closed-door briefing')]
    y+=40
    for i,(a,b) in enumerate(pts):
        p=prog(t,1.6+i*1.2,2.2+i*1.2); d.rectangle((60,y+8,68,y+108),fill=fade(GOLD,p))
        txt(d,(90,y),a,OS(40),GOLD,p,0); 
        for j,ln in enumerate(wrap(d,b,OS(36),900)): txt(d,(90,y+52+j*46),ln,OS(36),WHITE,p,0)
        y+=200
    foot(d,SRC); return im
def s7(t):
    im,d=base(t+47,TOT); kicker(d,'WHAT THE SENATE RESOLUTION SAYS',prog(t,0,.4))
    items=['Condemns the attack on the Reko Diq project','Blames a network the state says India backs','Asks the UN and the world to reject state-sponsored terrorism','Offers condolences to the victims\' families']
    y=300
    for i,s in enumerate(items):
        p=prog(t,.3+i*.9,.9+i*.9); r=int(16*ease(p))
        if r: d.ellipse((76-r,y+30-r,76+r,y+30+r),fill=fade(GREEN,p))
        for j,ln in enumerate(wrap(d,s,OS(44),880)): txt(d,(120,y+j*56),ln,OS(44),WHITE,p,0)
        y+=170
    txt(d,(W-60,1180),'thepakistandaily.com',OS(36),WHITE,prog(t,4.0,4.6),0,'ra')
    foot(d,SRC); return im
SC=[(s1,7),(s2,8),(s3,8),(s4,8),(s5,8),(s6,8),(s7,7)]
TOT=sum(x[1] for x in SC); A.TOT=TOT
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',T+'audio/Impact_Andante.mp3',
  '-filter_complex',f"[1:a]atrim=0:{TOT},afade=t=in:d=0.3,afade=t=out:st={TOT-2.5}:d=2.5,loudnorm=I=-17:TP=-1.5:LRA=11,aresample=44100[a]",'-map','0:v','-map','[a]',
  '-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-ac','2','-t',str(TOT),'main.mp4'],stdin=subprocess.PIPE)
prev=None
for fn,dur in SC:
    n=int(dur*FPS)
    for i in range(n):
        im=fn(i/FPS)
        if i<6 and prev is not None: im=Image.blend(prev,im,(i+1)/7)
        p.stdin.write(im.tobytes()); last=im
    prev=last
p.stdin.close(); p.wait()
s1(4).save('cover.png')
for k,(fn,dur) in enumerate(SC): fn(dur-.1).save(f'k{k}.png')
run=lambda c: subprocess.run(c,check=True)
run(['ffmpeg','-v','error','-y','-i','main.mp4','-loop','1','-t','0.6','-i','cover.png','-f','lavfi','-t','0.6','-i','anullsrc=r=44100:cl=stereo','-filter_complex','[1:v]fps=30,setsar=1,format=yuv420p[cv];[0:v]setsar=1[mv];[mv][0:a][cv][2:a]concat=n=2:v=1:a=1[v][a]','-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','aac','-movflags','+faststart','TPD_Parliament_RekoDiq.mp4'])
run(['ffmpeg','-v','error','-y','-i','cover.png','-filter_complex',"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:10,eq=brightness=-0.3[bg];[0:v]scale=810:-1[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2",'-frames:v','1','story.png'])
print(TOT)
