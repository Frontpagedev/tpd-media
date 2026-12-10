import json, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/tpd-media/'; P=R+'2026-12-10/'
sys.path.insert(0,R+'toolkit')
ID="/usr/share/fonts/opentype/inter/"
HK=lambda s: ImageFont.truetype(ID+"InterDisplay-Black.otf",s); HX=lambda s: ImageFont.truetype(ID+"InterDisplay-ExtraBold.otf",s)
TX=lambda s,w="SemiBold": ImageFont.truetype(ID+f"Inter-{w}.otf",s)
W,PH=1080,820
BG=(12,16,24); PANEL=(22,30,44); INK=(244,244,240); SOFT=(186,194,206); GRN=(0,170,100); GOLD=(236,192,96); RED=(214,48,48)
def base():
    c=Image.new('RGB',(W,PH),BG); return c,ImageDraw.Draw(c)

# 1 cover: two letters, zero replies
c,d=base()
d.text((90,180),"PTA'S LETTERS TO NETFLIX",font=TX(28,"Bold"),fill=GRN)
for i,(dt,lab,st,col) in enumerate([("30 NOV","Letter 1","No reply",RED),("10 DEC","Letter 2","Awaited",GOLD)]):
    x=90+i*460; d.rounded_rectangle([x,230,x+440,590],18,fill=PANEL); d.rectangle([x,230,x+440,240],fill=col)
    d.text((x+40,275),lab.upper(),font=TX(26,"Bold"),fill=SOFT)
    d.text((x+40,315),dt,font=HK(104),fill=INK)
    d.rounded_rectangle([x+40,480,x+260,540],30,fill=col); d.text((x+150,510),st,font=HX(28),fill=(14,10,10),anchor='mm')
c.save(P+'nf_p1.png')

# 2 timeline
c,d=base()
d.text((90,180),"HOW IT ESCALATED",font=TX(28,"Bold"),fill=GRN)
rows=[("MAY 2025","India","Advisory: streaming platforms told to stop Pakistani-origin content"),
      ("LATE NOV","AICWA","Film workers' union asks Modi government to stop a Pakistani Netflix series"),
      ("30 NOV","PTA","Asks Netflix to suspend Indian content in Pakistan; 3 working days to reply"),
      ("10 DEC","PTA","Second letter after no reply; matter raised with Netflix senior management")]
for i,(a,who,t) in enumerate(rows):
    y=226+i*94; d.rounded_rectangle([90,y,990,y+84],12,fill=PANEL); d.rectangle([90,y,100,y+84],fill=RED if who!="PTA" else GRN)
    d.text((122,y+12),a,font=HX(24),fill=GOLD); d.text((122,y+46),who,font=TX(24,"Bold"),fill=INK)
    from render2 import wrap
    ls=wrap(TX(23),t,620)
    for k,ln in enumerate(ls[:2]): d.text((330,y+(14 if len(ls)>1 else 28)+k*30),ln,font=TX(23),fill=SOFT)
c.save(P+'nf_p2.png')

# 3 what PTA asked for
c,d=base()
d.text((90,180),"WHAT PTA ASKED NETFLIX TO DO",font=TX(28,"Bold"),fill=GRN)
for i,t in enumerate(["Suspend Indian films, dramas, web series and documentaries in Pakistan",
                      "Explain the restrictions on Pakistani content in India",
                      "Reply within three working days"]):
    y=232+i*118; d.rounded_rectangle([90,y,990,y+100],12,fill=PANEL)
    d.text((140,y+50),str(i+1),font=HK(56),fill=GOLD,anchor='mm')
    from render2 import wrap
    ls=wrap(TX(28,"Bold"),t,760)
    for k,ln in enumerate(ls[:2]): d.text((200,y+(50-18*len(ls))+k*36),ln,font=TX(28,"Bold"),fill=INK)
c.save(P+'nf_p3.png')

# 4 the show at the centre
c,d=base()
d.text((90,180),"THE SHOW AT THE CENTRE",font=TX(28,"Bold"),fill=GRN)
d.rounded_rectangle([90,230,990,590],18,fill=PANEL)
d.text((540,330),"Jo Bachay Hain",font=HK(76),fill=INK,anchor='mm')
d.text((540,420),"Sang Samait Lo",font=HK(76),fill=INK,anchor='mm')
d.text((540,520),"A Pakistani series made for Netflix",font=TX(30,"Bold"),fill=GOLD,anchor='mm')
c.save(P+'nf_p4.png')

# 5 PTA warning
c,d=base()
d.text((90,180),"PTA'S WARNING",font=TX(28,"Bold"),fill=GRN)
d.rectangle([90,250,104,540],fill=RED)
d.text((140,250),"If the matter is not",font=HX(60),fill=INK)
d.text((140,325),"resolved, PTA says it may",font=HX(60),fill=INK)
d.text((140,400),"take further measures",font=HX(60),fill=INK)
d.text((140,475),"under Pakistani law",font=HX(60),fill=GOLD)
c.save(P+'nf_p5.png')

# 6 what we don't know
c,d=base()
d.text((90,180),"WHAT WE DON'T KNOW YET",font=TX(28,"Bold"),fill=GOLD)
for i,t in enumerate(["Whether Netflix will reply, or comply","What 'further measures' PTA has in mind","Whether Indian titles will leave Pakistan's catalogue"]):
    y=232+i*112; d.rounded_rectangle([90,y,990,y+96],12,fill=PANEL)
    d.text((130,y+48),"?",font=HK(52),fill=GOLD,anchor='lm'); d.text((190,y+48),t,font=TX(30,"Bold"),fill=INK,anchor='lm')
c.save(P+'nf_p6.png')

slides=[
 {"img":P+"nf_p1.png","kick":"PAKISTAN vs INDIA · STREAMING ROW","head":"Two letters to Netflix. No reply yet.","body":"The PTA has written to Netflix again over Indian content in Pakistan after its first letter went unanswered, the regulator says."},
 {"img":P+"nf_p2.png","kick":"THE TIMELINE","head":"From a ban in India to a demand in Pakistan","body":"Pakistan's regulator says it is asking for reciprocity: Pakistani content is restricted in India, Indian content is not restricted here."},
 {"img":P+"nf_p3.png","kick":"THE DEMAND","head":"Suspend Indian content and explain why","body":"The PTA set the deadline in its first letter on 30 November. It says Netflix did not reply in time."},
 {"img":P+"nf_p4.png","kick":"THE TRIGGER","head":"A Pakistani show kept off Indian screens","body":"The PTA says Netflix decided not to release the series in India, after an Indian film workers' union asked for it to be stopped."},
 {"img":P+"nf_p5.png","kick":"WHAT PTA SAYS NOW","head":"Matter raised with Netflix's top management","body":"The PTA says it supports cultural exchange, but on the basis of mutual respect, equal treatment and non-discrimination."},
 {"img":P+"nf_p6.png","kick":"WHAT'S NEXT","head":"The ball is in Netflix's court","body":"We found no public statement from Netflix on the dispute at the time of posting. We will update if it responds."},
]
json.dump(slides,open(P+'netflix-slides.json','w'),indent=1)
subprocess.run(['python3',R+'toolkit/carousel.py',P+'netflix-slides.json',P+'pta-netflix-indian-content-second-letter'],check=True)
from clip import story
story(Image.open(P+'pta-netflix-indian-content-second-letter_1.png')).save(P+'pta-netflix-indian-content-second-letter-story.png')
