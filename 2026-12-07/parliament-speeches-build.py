import subprocess, textwrap, json
from PIL import Image, ImageDraw, ImageFont
T='/home/claude/tpd_video/'; S='/home/claude/parl/sp/'
W,H,TOP,FH,FPS=1080,1350,120,608,30
def F(n,s): return ImageFont.truetype(T+'fonts/'+n,s)
AN=lambda s:F('Anton-Regular.ttf',s); OS=lambda s:F('Oswald.ttf',s)
BG=(8,10,20); GOLD=(232,184,72); GREEN=(80,220,120); GREY=(190,196,210); RED=(214,48,58); DIM=(40,48,70)
def run(c): subprocess.run(c,check=True)
logo=Image.open(T+'logo.png').convert('RGBA'); logo.thumbnail((70,70))
def ease(t): t=max(0,min(1,t)); return 1-(1-t)**3
def pr(t,a,b): return ease((t-a)/(b-a))
def col(c,p): return c+(int(255*max(0,min(1,p))),)
c3=[(0,5.8,'"We are only asking the world to put this question to India."'),(5.8,10.6,'"Leave aside the other evidence we have that India is involved."'),(10.6,15.8,'"Just answer the first question, and we won\'t talk about the rest."'),(15.8,19.4,'"How were they communicating,"'),(19.4,22.6,'"how were they taking instructions,"'),(22.6,28.6,'"and what footage were they sending from inside?"'),(28.6,32.9,'"They could not answer this in 24 hours."'),(32.9,36.9,'"I hope they will answer in the time to come,"'),(36.9,44.5,'"because it could only reach them if they had direct access to these terrorists."')]
c2=[(0,7.6,'"We keep saying Afghanistan is supporting terrorists"'),(7.6,15.3,'"who operate in our country, and India is using these people."'),(15.3,23.0,'"People who worked for $200 a month are now paid $500 to $600 a month."'),(23.0,28.5,'"Whoever uploads a video is paid 2 to 5 lakh rupees."'),(28.5,38.5,'"Most important: 25 terrorist organisations are operating from Afghanistan."'),(38.5,45.3,'"We keep telling the world: for God\'s sake, deal with this,"'),(45.3,50.0,'"or the world will face a major tragedy. We face it every day,"'),(50.0,53.5,'"and we will keep facing it, because this is our fight."'),(53.5,59.5,'"But the day it happens elsewhere, you will all come to us to deal with it."'),(59.5,65.5,'"So deal with it first, with whoever is running these terrorists."'),(65.5,74.5,'"We must unite the world. Pakistan has built a wall against these terrorists."'),(74.5,80.5,'"For God\'s sake, the world must not let this wall weaken."'),(80.5,85.0,'"God willing, we will win our fight."')]
c1=[(0,4.2,'"Our forces and paramilitaries are giving their lives."'),(4.2,8.6,'"If someone is posted to Siachen, no one can refuse."'),(8.6,11.8,'"But our civilian bureaucracy refuses."'),(11.8,18.8,'"This is absolutely unacceptable."'),(18.8,25.3,'"Our civil servants, whether in police, DMG or anywhere else,"'),(25.3,31.7,'"did not descend from the sky. They are not Pakistan\'s sons-in-law."'),(31.7,35.1,'"Serve where you are posted, or leave the job."'),(35.1,41.5,'"Leave the job. Our children are being martyred there,"'),(41.5,47.4,'"and they refuse to go. For God\'s sake, have some shame."'),(47.4,51.6,'"They eat the salt of this land."')]
SEG=[('clip','c3.mov',0,44.5,c3,'MOHSIN NAQVI','Interior Minister | National Assembly','NAQVI\'S QUESTION TO INDIA'),
('card','A',None,8,None,None,None,None),
('clip','c2.mp4',0,85.0,c2,'MOHSIN NAQVI','Interior Minister | National Assembly','"25 TERRORIST GROUPS IN AFGHANISTAN"'),
('card','B',None,8,None,None,None,None),
('clip','c1.mp4',0,51.6,c1,'KHAWAJA ASIF','Defence Minister | National Assembly','"SERVE IN BALOCHISTAN OR QUIT"'),
('card','C',None,9,None,None,None,None)]
CROP={'c1.mp4':'crop=988:556:100:0','c2.mp4':'crop=640:360:11:0','c3.mov':'crop=622:350:0:5'}
files=[]
for i,(kind,src,a,d,*_ ) in enumerate(SEG):
    out=f'seg{i}.mp4'
    if kind=='clip':
        # punch-in every 8 s for movement
        z="if(lt(mod(t\\,16)\\,8)\\,1\\,1.12)"
        vf=f"{CROP[src]},scale=1080:608,scale=w='trunc(1080*{z}/2)*2':h='trunc(608*{z}/2)*2':eval=frame,crop=1080:608,pad={W}:{H}:0:{TOP}:color=0x080a14,setsar=1,fps={FPS},format=yuv420p"
        run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(d),'-i',S+src,'-vf',vf,'-af','loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100','-ac','2','-c:v','libx264','-preset','veryfast','-crf','18','-c:a','aac',out])
    else:
        off={'A':10,'B':40,'C':80}[src]
        run(['ffmpeg','-v','error','-y','-f','lavfi','-t',str(d),'-i',f'color=c=0x080a14:s={W}x{H}:r={FPS}','-ss',str(off),'-t',str(d),'-i',T+'audio/Impact_Andante.mp3','-map','0:v','-map','1:a','-af',f'afade=t=in:d=0.4,afade=t=out:st={d-0.6}:d=0.6,loudnorm=I=-22,aresample=44100','-ac','2','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-shortest',out])
    files.append(out)
open('list.txt','w').write(''.join(f"file '{f}'\n" for f in files))
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','list.txt','-c:v','libx264','-preset','veryfast','-crf','18','-c:a','aac','base.mp4'])
def wrapw(g,s,f,w):
    out=[];cur=''
    for x in s.split():
        n=(cur+' '+x).strip()
        if g.textlength(n,font=f)<=w: cur=n
        else: out.append(cur); cur=x
    out.append(cur); return out
CR='Video: National Assembly of Pakistan (NATV). Music: Kevin MacLeod (CC BY 4.0)'
def top(im,g,tag):
    g.rectangle((0,0,W,TOP),fill=BG+(255,)); im.alpha_composite(logo,(40,26)); g.text((122,42),'THE PAKISTAN DAILY',font=OS(33),fill='white'); g.text((W-40,46),tag,font=OS(30),fill=GOLD,anchor='ra')
def clip_panel(t,subs,name,role,head,first):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(im); top(im,g,'PARLIAMENT')
    g.rectangle((0,TOP+FH,W,H),fill=BG+(255,)); g.rectangle((0,TOP+FH,W,TOP+FH+6),fill=(200,30,40,255))
    # name strap on video
    g.rectangle((40,TOP+FH-92,40+max(g.textlength(name,font=AN(40)),g.textlength(role,font=OS(24)))+40,TOP+FH-18),fill=(8,10,20,215))
    g.text((60,TOP+FH-88),name,font=AN(40),fill='white'); g.text((60,TOP+FH-42),role,font=OS(24),fill=GOLD)
    y=TOP+FH+40; p=1 if first else pr(t,0,.5)
    g.rectangle((60,y+6,72,y+40),fill=col(GREEN,p)); g.text((86,y),head,font=OS(30),fill=col(GREEN,p)); y+=70
    cur=[s for s in subs if s[0]<=t<s[1]]
    if cur:
        s0,s1,tx=cur[0]; q=1 if (first and s0==0) else pr(t,s0,s0+.25)
        for ln in wrapw(g,tx,AN(58),960): g.text((60,y),ln,font=AN(58),fill=col((255,255,255),q)); y+=74
    g.text((60,H-46),CR,font=OS(21),fill=(140,145,160,255))
    return im
CARDS={'A':('THE SENATE','UNANIMOUS',RED,['Senators passed a cross-party resolution condemning the Reko Diq attack','It asks the UN and the world to reject state-sponsored terrorism','Talal Chaudhry: 1,702 people, 341 of them foreign, were at the camp']),
'B':('NAQVI\'S FIGURES','1,693',GREEN,['of 1,702 people at the camp were rescued, Naqvi told the National Assembly','The attackers\' vehicle carried 2,000 kg of explosives, ministers said','India has not commented on the allegations made in the House' if False else 'The claims about India and Afghanistan are the government\'s; TPD could not verify them']),
'C':('THE QUESTIONS','WHY?',GOLD,['Lawmakers asked how the attackers got through several security layers','PPP\'s Naveed Qamar asked what the government will do to stop it happening again','Full story: thepakistandaily.com'])}
def card(t,key):
    kk,big,c,lines=CARDS[key]
    im=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(im)
    for x in range(0,W,60): g.line((x,TOP,x,H),fill=(14,18,34,255))
    top(im,g,'PARLIAMENT')
    p=pr(t,0,.4); g.rectangle((60,196,72,230),fill=col(GREEN,p)); g.text((86,190),kk,font=OS(32),fill=col(GREEN,p))
    p=pr(t,.2,.8); g.text((60,270+int((1-p)*40)),big,font=AN(230),fill=col(c,p))
    y=600
    for i,s in enumerate(lines):
        p=pr(t,1.0+i*1.4,1.6+i*1.4); g.rectangle((60,y+10,68,y+60),fill=col(c,p))
        for ln in wrapw(g,s,OS(42),900): g.text((90,y+int((1-p)*20)),ln,font=OS(42),fill=col((255,255,255),p)); y+=58
        y+=40
    g.text((60,H-46),'Sources: APP, HUM News, Geo, Dunya News, 24NewsHD. Music: Kevin MacLeod (CC BY 4.0)',font=OS(21),fill=(140,145,160,255))
    return im
TOT=sum(s[3] for s in SEG)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-i','base.mp4','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-filter_complex','[0:v][1:v]overlay=0:0:shortest=1,format=yuv420p[v]','-map','[v]','-map','0:a','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','copy','-threads','2','main.mp4'],stdin=subprocess.PIPE)
for k,(kind,src,a,d,subs,name,role,head) in enumerate(SEG):
    for i in range(int(round(d*FPS))):
        t=i/FPS
        im=clip_panel(t,subs,name,role,head,k==0) if kind=='clip' else card(t,src)
        p.stdin.write(im.tobytes())
p.stdin.close(); p.wait()
run(['ffmpeg','-v','error','-y','-ss','2','-i','base.mp4','-frames:v','1','cb.png'])
cv=Image.open('cb.png').convert('RGBA'); cp=clip_panel(2,[(0,9,'"How did an Indian TV channel get the footage?" Naqvi asks India')],'MOHSIN NAQVI','Interior Minister | National Assembly','PARLIAMENT ON REKO DIQ',True); cv.alpha_composite(cp); cv.convert('RGB').save('lcover.png')
run(['ffmpeg','-v','error','-y','-i','main.mp4','-loop','1','-t','0.6','-i','lcover.png','-f','lavfi','-t','0.6','-i','anullsrc=r=44100:cl=stereo','-filter_complex','[1:v]fps=30,setsar=1,format=yuv420p[cv];[0:v]setsar=1[mv];[mv][0:a][cv][2:a]concat=n=2:v=1:a=1[v][a]','-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','aac','-movflags','+faststart','TPD_Parliament_Speeches.mp4'])
run(['ffmpeg','-v','error','-y','-i','lcover.png','-filter_complex',"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:10,eq=brightness=-0.3[bg];[0:v]scale=810:-1[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2",'-frames:v','1','lstory.png'])
print(TOT)
