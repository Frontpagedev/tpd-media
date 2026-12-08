import sys, json, subprocess
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/tpd-media/'; sys.path.insert(0,R+'toolkit')
ID="/usr/share/fonts/opentype/inter/"
HK=lambda s: ImageFont.truetype(ID+"InterDisplay-Black.otf",s); HX=lambda s: ImageFont.truetype(ID+"InterDisplay-ExtraBold.otf",s)
TX=lambda s,w="SemiBold": ImageFont.truetype(ID+f"Inter-{w}.otf",s)
W,PH=1080,820
BG=(6,18,24); SLATE=(14,44,54); TEAL=(40,210,190); INK=(240,248,250); SOFT=(160,196,204); AMB=(250,190,80); CARD=(20,58,70)
def panel():
    c=Image.new('RGB',(W,PH),BG); d=ImageDraw.Draw(c)
    for i in range(0,PH,4): d.line([(0,i),(W,i)],fill=tuple(int(BG[k]+(SLATE[k]-BG[k])*i/PH) for k in range(3)))
    return c,d
P=R+'2026-12-08/'
# 1 phone + contactless waves
c,d=panel()
d.rounded_rectangle([300,175,500,585],36,outline=INK,width=8); d.rounded_rectangle([365,192,435,206],7,fill=INK)
d.text((400,380),"TAP",font=HK(54),fill=TEAL,anchor='mm')
for i,r in enumerate([70,120,170]):
    d.arc([540-r,380-r,540+r,380+r],-50,50,fill=TEAL,width=14)
d.text((760,300),"LIVE",font=HK(110),fill=INK,anchor='lm') if False else None
d.text((745,330),"LIVE",font=HK(96),fill=INK,anchor='lm'); d.text((745,425),"8 DEC",font=HK(72),fill=AMB,anchor='lm')
c.save(P+'ap_p1.png')
# 2 who supports
c,d=panel()
d.text((90,180),"CONFIRMED SO FAR",font=TX(28,"Bold"),fill=TEAL)
rows=[("Faysal Bank","Debit, Noor, Prepaid"),("UBL","Eligible debit cards"),("JazzCash","Mastercard debit"),("Meezan Bank","Debit cards")]
y=230
for k,v in rows:
    d.rounded_rectangle([90,y,990,y+76],14,fill=CARD)
    d.text((120,y+38),k,font=HX(38),fill=INK,anchor='lm'); d.text((960,y+38),v,font=TX(28,"SemiBold"),fill=AMB,anchor='rm'); y+=90
c.save(P+'ap_p2.png')
# 3 steps
c,d=panel()
steps=[("1","Open Wallet, tap +"),("2","Add an eligible card"),("3","Tap phone or watch to pay")]
y=200
for n,t in steps:
    d.ellipse([110,y,200,y+90],fill=TEAL); d.text((155,y+45),n,font=HK(56),fill=BG,anchor='mm')
    d.text((235,y+45),t,font=HX(46),fill=INK,anchor='lm'); y+=130
c.save(P+'ap_p3.png')
# 4 security
c,d=panel()
d.rounded_rectangle([200,200,880,420],28,fill=CARD,outline=TEAL,width=4)
d.text((250,260),"CARD NUMBER",font=TX(26,"Bold"),fill=SOFT,anchor='lm')
d.text((250,340),"•••• •••• •••• ••••",font=HX(56),fill=INK,anchor='lm')
d.line([(230,450),(850,170)],fill=AMB,width=0)
d.text((W//2,500),"NOT SHARED WITH THE SHOP",font=HX(44),fill=AMB,anchor='mm')
d.text((W//2,560),"Face ID  ·  Touch ID  ·  Passcode",font=TX(30,"Bold"),fill=TEAL,anchor='mm')
c.save(P+'ap_p4.png')
# 5 timeline
c,d=panel()
ev=[("OCT 2014","Apple Pay launches in the US"),("MAR 2025","Google Wallet arrives in Pakistan"),("SEP 2026","Apple TV and Apple Music arrive"),("8 DEC 2026","Apple Pay goes live in Pakistan")]
d.line([(160,215),(160,560)],fill=SOFT,width=4); y=215
for i,(a,b) in enumerate(ev):
    last=i==3; d.ellipse([146,y-14,174,y+14],fill=AMB if last else TEAL)
    d.text((205,y-20),a,font=HK(36),fill=AMB if last else TEAL,anchor='lm'); d.text((205,y+22),b,font=TX(30,"SemiBold"),fill=INK,anchor='lm'); y+=115
c.save(P+'ap_p5.png')
# 6 unknowns
c,d=panel()
d.text((90,180),"STILL UNCLEAR",font=TX(28,"Bold"),fill=AMB)
qs=["The full list of banks","PayPak cards: reports differ","When more banks join"]
y=235
for q in qs:
    d.rounded_rectangle([90,y,990,y+92],14,outline=AMB,width=3)
    d.text((130,y+46),"?",font=HK(52),fill=AMB,anchor='lm'); d.text((200,y+46),q,font=HX(40),fill=INK,anchor='lm'); y+=115
c.save(P+'ap_p6.png')
S=[
 {"img":P+"ap_p1.png","kick":"WHAT WE KNOW","head":"Apple Pay is now live in Pakistan","body":"IT Minister Shaza Fatima Khawaja welcomed the launch on X on Tuesday. What we know, and what we don't."},
 {"img":P+"ap_p2.png","kick":"WHO IS IN","head":"The banks and wallets named so far","body":"Reports say at least six banks are in the first phase. These four have been named.","credit":"Sources: Business Recorder, Profit, 24 News"},
 {"img":P+"ap_p3.png","kick":"HOW IT WORKS","head":"Tap your phone, not your card","body":"On iPhone and Apple Watch, at contactless terminals, and in apps and on websites."},
 {"img":P+"ap_p4.png","kick":"SECURITY","head":"Your card number stays private","body":"Payments use a device-specific number instead of the card number, and each one needs Face ID, Touch ID or a passcode."},
 {"img":P+"ap_p5.png","kick":"THE WAIT","head":"Twelve years after the US launch","body":"It follows Apple TV and Apple Music, which arrived in Pakistan in September."},
 {"img":P+"ap_p6.png","kick":"WHAT WE DON'T KNOW","head":"More banks are due in later phases","body":"Have you added your card yet? Tell us in the comments."}]
json.dump(S,open(P+'applepay-slides.json','w'),indent=1)
subprocess.run(['python3',R+'toolkit/carousel.py',P+'applepay-slides.json',P+'applepay'],check=True)
from clip import story
story(Image.open(P+'applepay_1.png').convert('RGB')).save(P+'applepay-story.png')
