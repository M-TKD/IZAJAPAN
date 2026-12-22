# 第2記事の見出し画像（写真版）。元写真: Canvaの画像生成（石造りのワインセラー、樽の上の琥珀色のグラスと貴腐ぶどう、ラベル・ロゴなし）。
# 使い方: FONT=/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf python3 compose_hero_photo_tokaji-aszu.py <元写真> <出力 hero.png>
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FONT=os.environ.get('FONT','/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf')
src=Image.open(sys.argv[1]).convert('RGB').resize((1280,670),Image.LANCZOS)
W,H=src.size
ov=Image.new('L',(W,H),0); px=ov.load()
for x in range(W):
    t=max(0.0,1-x/(W*0.66)); a=int(215*(t**1.1))
    for y in range(H):
        b=int(60*max(0,(y-H*0.6)/(H*0.4)))
        px[x,y]=min(235,a+b)
img=Image.composite(Image.new('RGB',(W,H),(18,9,6)),src,ov)
def F(s): return ImageFont.truetype(FONT,s)
gold=(240,200,120); white=(255,250,240); soft=(235,220,200)
x=70
d=ImageDraw.Draw(img)
tag='貴腐ワイン発祥の地 ハンガリー'; ft=F(28)
tw=d.textlength(tag,font=ft)
d.rounded_rectangle((x,130,x+tw+40,180),radius=25,fill=(176,32,48))
d.text((x+20,155),tag,font=ft,fill=white,anchor='lm',stroke_width=1,stroke_fill=white)
lines=[('トカイ・アスーは',70,270),('なぜ“王のワイン”',70,365),('なのか',70,460)]
sh=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(sh)
for s,sz,yy in lines: sd.text((x+3,yy+4),s,font=F(sz),fill=(0,0,0,180),anchor='lm',stroke_width=2,stroke_fill=(0,0,0,180))
sh=sh.filter(ImageFilter.GaussianBlur(5))
img=img.convert('RGBA'); img.alpha_composite(sh); img=img.convert('RGB'); d=ImageDraw.Draw(img)
for s,sz,yy in lines:
    col=gold if 'ワイン' in s else white
    d.text((x,yy),s,font=F(sz),fill=white,anchor='lm',stroke_width=2,stroke_fill=white)
d.line((x,550,x+90,550),fill=gold,width=3)
d.text((x,595),'ハンガリーワイン｜王のワイン、ワインの王',font=F(24),fill=soft,anchor='lm')
img.save(sys.argv[2],optimize=True)
print(img.size)
