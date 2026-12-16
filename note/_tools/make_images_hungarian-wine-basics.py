import sys
from PIL import Image, ImageDraw, ImageFont
import os
# 使い方: FONT_DIR=フォントの場所/ python3 make_images_hungarian-wine-basics.py 出力先フォルダ
# 必要なフォント（Google Fonts）: Noto Serif JP 600=serif600.ttf, Noto Sans JP 400/700=sans400.ttf/sans700.ttf, Noto Sans 400=latin400.ttf
FD=os.environ.get('FONT_DIR','fonts/')
OUT=sys.argv[1]
S=2  # supersample
def F(name,size): return ImageFont.truetype(FD+name,size*S)
BORD=(90,20,37); WINE=(110,26,51); GOLD=(212,162,78); WHITE=(250,246,242); INK=(51,38,34); GREEN=(67,111,77); RED=(205,42,62); MUTED=(140,120,110)
def ctext(d,xy,t,f,fill,anchor='mm'): d.text((xy[0]*S,xy[1]*S),t,font=f,fill=fill,anchor=anchor)
def rr(d,box,r,fill=None,outline=None,width=1): d.rounded_rectangle([v*S for v in box],r*S,fill=fill,outline=outline,width=width*S)
def finish(im,w,h,name): im.resize((w,h),Image.LANCZOS).save(OUT+'/'+name,optimize=True)

# ---- hero 1280x670
W,H=1280,670
im=Image.new('RGB',(W*S,H*S),BORD); d=ImageDraw.Draw(im)
# subtle vertical gradient
for y in range(H*S):
    t=y/(H*S); c=tuple(int(BORD[i]*(1-t)+WINE[i]*t) for i in range(3)); d.line([(0,y),(W*S,y)],fill=c)
# gold frame
rr(d,(36,36,W-36,H-36),18,outline=GOLD,width=2)
# wine glass (right side)
gx,gy=1035,300
pts=[]
import math as _m
for k in range(0,181):
    a=_m.radians(k); x=gx-85*_m.cos(a); y=gy-150+190*_m.sin(a)**1.0
    pts.append((x,y))
# bowl outline: straight-ish sides then rounded bottom
bowl=[(gx-80,gy-150)]+[(gx-80*_m.cos(_m.radians(t)), gy-60+100*_m.sin(_m.radians(t))) for t in range(0,181,3)]+[(gx+80,gy-150)]
bowl=[(gx-78,gy-150),(gx-88,gy-70)]+[(gx-88*_m.cos(_m.radians(t)), gy-70+110*_m.sin(_m.radians(t))) for t in range(0,181,3)]+[(gx+88,gy-70),(gx+78,gy-150)]
im2=Image.new('RGBA',im.size,(0,0,0,0)); d2=ImageDraw.Draw(im2)
wine=[(gx-88,gy-40)]+[(gx-88*_m.cos(_m.radians(t)), gy-70+110*_m.sin(_m.radians(t))) for t in range(16,165,3)]+[(gx+88,gy-40)]
wine=[p for p in [(gx-88*_m.cos(_m.radians(t)), gy-70+110*_m.sin(_m.radians(t))) for t in range(16,165,2)]]
d2.polygon([(x*S,y*S) for x,y in wine],fill=(232,200,120,215))
im.paste(im2,(0,0),im2); d=ImageDraw.Draw(im)
d.line([(x*S,y*S) for x,y in bowl],fill=GOLD,width=4*S,joint='curve')
d.line([gx*S,(gy+40)*S,gx*S,(gy+170)*S],fill=GOLD,width=4*S)
d.ellipse([(gx-65)*S,(gy+162)*S,(gx+65)*S,(gy+182)*S],outline=GOLD,width=4*S)
# grapes cluster (left of glass)
import math
cx,cy=845,250
pos=[(0,0),(-26,0),(26,0),(-13,24),(13,24),(-39,24),(39,24),(0,48),(-26,48),(26,48),(-13,72),(13,72),(0,96)]
for dx,dy in pos:
    x,y=cx+dx,cy+dy; d.ellipse([(x-14)*S,(y-14)*S,(x+14)*S,(y+14)*S],fill=(212,162,78),outline=BORD,width=2*S)
d.line([cx*S,(cy-14)*S,(cx+8)*S,(cy-44)*S],fill=GOLD,width=4*S)
d.ellipse([(cx+8)*S,(cy-62)*S,(cx+52)*S,(cy-36)*S],fill=GREEN)
# flag stripe
for i,c in enumerate([RED,WHITE,GREEN]): d.rectangle([90*S,(120+i*8)*S,150*S,(128+i*8)*S],fill=c)
ctext(d,(165,132),'入門編',F('sans700.ttf',26),GOLD,'lm')
ctext(d,(90,228),'【初心者向け】',F('serif600.ttf',40),WHITE,'lm')
ctext(d,(90,310),'ハンガリーワインとは？',F('serif600.ttf',66),WHITE,'lm')
ctext(d,(90,395),'最初の1本の選び方',F('serif600.ttf',52),GOLD,'lm')
d.line([90*S,455*S,560*S,455*S],fill=GOLD,width=2*S)
ctext(d,(90,500),'甘口の名酒トカイと、ふだん飲みの辛口フルミント',F('sans400.ttf',26),WHITE,'lm')
ctext(d,(90,590),'ハンガリーワイン｜王のワイン、ワインの王',F('sans400.ttf',22),(230,210,190),'lm')
finish(im,W,H,'hero.png')

# ---- grapes diagram 1280x720
W,H=1280,720
im=Image.new('RGB',(W*S,H*S),WHITE); d=ImageDraw.Draw(im)
ctext(d,(W/2,70),'覚えておきたい、ぶどうの名前3つ',F('serif600.ttf',44),BORD)
cards=[('フルミント','Furmint','白',(232,214,150),['トカイの主役','辛口から甘口まで','いろいろなワインになる']),
       ('ハールシュレヴェリュー','Hárslevelű','白',(225,220,160),['フルミントと組み合わせる','名前の意味は','「菩提樹の葉」']),
       ('ケークフランコシュ','Kékfrankos','赤',(150,40,70),['ハンガリーで最も多い黒ぶどう','別名ブラウフレンキッシュ','「牛の血」の中心'])]
cw=360; gap=40; x0=(W-3*cw-2*gap)/2
for i,(ja,hu,col,gc,lines) in enumerate(cards):
    x=x0+i*(cw+gap); y=140
    rr(d,(x,y,x+cw,y+520),20,fill=(255,255,255),outline=(225,210,200),width=2)
    # grape icon
    cx,cy=x+cw/2,y+95
    for dx,dy in [(0,0),(-22,0),(22,0),(-11,20),(11,20),(0,40)]:
        d.ellipse([(cx+dx-13)*S,(cy+dy-33)*S,(cx+dx+13)*S,(cy+dy-7)*S],fill=gc,outline=BORD,width=2*S)
    rr(d,(x+cw/2-34,y+150,x+cw/2+34,y+186),18,fill=BORD if col=='赤' else GOLD)
    ctext(d,(x+cw/2,y+168),col,F('sans700.ttf',22),WHITE)
    fs=34 if len(ja)<=7 else 27
    ctext(d,(x+cw/2,y+235),ja,F('serif600.ttf',fs),INK)
    ctext(d,(x+cw/2,y+280),hu,F('latin400.ttf',24),MUTED)
    d.line([(x+40)*S,(y+315)*S,(x+cw-40)*S,(y+315)*S],fill=(230,215,205),width=2*S)
    for j,l in enumerate(lines): ctext(d,(x+cw/2,y+360+j*44),l,F('sans400.ttf',24),INK)
finish(im,W,H,'grapes.png')

# ---- label words 1280x720
W,H=1280,720
im=Image.new('RGB',(W*S,H*S),WHITE); d=ImageDraw.Draw(im)
ctext(d,(W/2,70),'ラベルで見る、甘さの4語',F('serif600.ttf',44),BORD)
words=[('Száraz','サーラズ','辛口'),('Félszáraz','フェールサーラズ','やや辛口'),('Félédes','フェールエーデシュ','やや甘口'),('Édes','エーデシュ','甘口')]
cw=255; gap=28; x0=(W-4*cw-3*gap)/2
for i,(hu,kana,ja) in enumerate(words):
    x=x0+i*(cw+gap); y=170
    hi=(i==0)
    rr(d,(x,y,x+cw,y+300),20,fill=(253,244,226) if hi else (255,255,255),outline=GOLD if hi else (225,210,200),width=4 if hi else 2)
    ctext(d,(x+cw/2,y+80),hu,F('serif600.ttf',38 if len(hu)<8 else 32),BORD)
    ctext(d,(x+cw/2,y+140),kana,F('sans400.ttf',22),MUTED)
    ctext(d,(x+cw/2,y+215),ja,F('sans700.ttf',40),INK)
# gradient bar dry -> sweet
bx0,bx1,by=x0,x0+4*cw+3*gap,520
for k in range(int((bx1-bx0)*S)):
    t=k/((bx1-bx0)*S); c=tuple(int((245,235,200)[j]*(1-t)+GOLD[j]*t) for j in range(3))
    d.line([(bx0*S+k),by*S,(bx0*S+k),(by+18)*S],fill=c)
ctext(d,(bx0,by+48),'すっきり',F('sans400.ttf',22),MUTED,'lm')
ctext(d,(bx1,by+48),'あまい',F('sans400.ttf',22),MUTED,'rm')
rr(d,(W/2-330,600,W/2+330,670),35,fill=BORD)
ctext(d,(W/2,635),'最初の1本は「Furmint」＋「Száraz」',F('sans700.ttf',28),WHITE)
finish(im,W,H,'label-words.png')
print('ok')
