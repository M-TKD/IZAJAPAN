# 第2記事（トカイ・アスー）の図解画像を作る。
# 使い方: FONT=/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf python3 make_images_tokaji-aszu.py 出力先フォルダ
import os, sys
from PIL import Image, ImageDraw, ImageFont
FONT=os.environ.get('FONT','/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf')
OUT=sys.argv[1]; S=2
def F(sz): return ImageFont.truetype(FONT,sz*S)
BORD=(90,20,37); WINE=(110,26,51); GOLD=(212,162,78); CREAM=(250,246,242); INK=(51,38,34); MUTED=(140,120,110); AMBER=(214,150,52)
def t(d,xy,s,sz,fill,anchor='mm',bold=False):
    d.text((xy[0]*S,xy[1]*S),s,font=F(sz),fill=fill,anchor=anchor,stroke_width=(1*S if bold else 0),stroke_fill=fill)
def rr(d,box,r,fill=None,outline=None,width=1): d.rounded_rectangle([v*S for v in box],r*S,fill=fill,outline=outline,width=width*S)
def finish(im,w,h,name): im.resize((w,h),Image.LANCZOS).save(os.path.join(OUT,name),optimize=True)

# ---- 3つの理由 1280x720
W,H=1280,720
im=Image.new('RGB',(W*S,H*S),CREAM); d=ImageDraw.Draw(im)
t(d,(W/2,80),'トカイ・アスーが「王のワイン」と呼ばれる3つの理由',40,BORD,bold=True)
d.line([(W/2-60)*S,125*S,(W/2+60)*S,125*S],fill=GOLD,width=3*S)
cards=[('1','一粒ずつ','手で摘む',['貴腐になった粒だけを','指で選んで摘む','1日10kgにも届かない']),
       ('2','当たり年にしか','造れない',['うまく造れるのは','10年に3回ほど','さらに2年以上寝かせる']),
       ('3','王様たちが','奪い合った',['ローマ教皇','ロシアの皇帝','ハプスブルク家'])]
cw,gap=360,40; x0=(W-(3*cw+2*gap))/2
for i,(n,a,b,lines) in enumerate(cards):
    x=x0+i*(cw+gap); y=170
    rr(d,(x,y,x+cw,y+480),22,fill=(255,255,255),outline=GOLD,width=2)
    d.ellipse([(x+cw/2-42)*S,(y+30)*S,(x+cw/2+42)*S,(y+114)*S],fill=WINE)
    t(d,(x+cw/2,y+72),n,44,CREAM,bold=True)
    t(d,(x+cw/2,y+170),a,34,INK,bold=True); t(d,(x+cw/2,y+218),b,34,INK,bold=True)
    d.line([(x+60)*S,(y+262)*S,(x+cw-60)*S,(y+262)*S],fill=GOLD,width=2*S)
    for k,l in enumerate(lines): t(d,(x+cw/2,y+310+k*46),l,26,MUTED)
finish(im,W,H,'three-reasons.png')

# ---- プットニョシュ 1280x720
im=Image.new('RGB',(W*S,H*S),CREAM); d=ImageDraw.Draw(im)
t(d,(W/2,80),'ラベルの「プットニョシュ」は甘さの目安',40,BORD,bold=True)
d.line([(W/2-60)*S,125*S,(W/2+60)*S,125*S],fill=GOLD,width=3*S)
# left: old way
rr(d,(70,170,610,640),22,fill=(255,255,255),outline=GOLD,width=2)
t(d,(340,215),'もともとは',28,MUTED)
t(d,(340,262),'「かご何杯分？」',34,INK,bold=True)
def basket(cx,cy):
    d.polygon([((cx-30)*S,(cy-26)*S),((cx+30)*S,(cy-26)*S),((cx+22)*S,(cy+30)*S),((cx-22)*S,(cy+30)*S)],fill=AMBER)
    for yy in (cy-10,cy+8): d.line([(cx-27)*S,yy*S,(cx+27)*S,yy*S],fill=(170,110,30),width=2*S)
    d.arc([(cx-22)*S,(cy-52)*S,(cx+22)*S,(cy-10)*S],180,360,fill=(170,110,30),width=3*S)
for k in range(5): basket(180+k*80, 360)
t(d,(340,425),'貴腐の粒を入れたかご（約25kg）を',24,INK)
t(d,(340,460),'136リットルの樽に何杯入れたか',24,INK)
t(d,(340,530),'数字が大きいほど',28,BORD,bold=True)
t(d,(340,572),'甘くて濃い',28,BORD,bold=True)
# arrow
d.polygon([(640*S,390*S),(680*S,405*S),(640*S,420*S)],fill=GOLD)
# right: now
rr(d,(700,170,1210,640),22,fill=(255,255,255),outline=GOLD,width=2)
t(d,(955,215),'2013年からは',28,MUTED)
t(d,(955,262),'この2つだけ',34,INK,bold=True)
for k,(n,g) in enumerate((('5','糖分120g/L以上'),('6','糖分150g/L以上'))):
    y=320+k*130
    rr(d,(745,y,1165,y+105),16,fill=WINE)
    t(d,(810,y+52),n,64,CREAM,bold=True)
    t(d,(1005,y+34),'プットニョシュ',26,GOLD,bold=True)
    t(d,(1005,y+72),g,26,CREAM)
t(d,(955,600),'「3」「4」は昔の表示',24,MUTED)
finish(im,W,H,'puttonyos.png')
print('ok')
