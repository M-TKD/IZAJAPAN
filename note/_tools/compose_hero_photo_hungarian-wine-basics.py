# 第1記事の見出し画像（写真版, 2026-12-15採用）を作る。
# 元写真: Canvaの画像生成で新規作成（夕日のぶどう畑と白ワインのグラス、ラベル・ロゴなし）。1340x668〜670の書き出しを入力にする。
# 使い方: FONT_DIR=fonts/ python3 compose_hero_photo_hungarian-wine-basics.py <元写真.png> <出力 hero.png>
# 注意: make_images_hungarian-wine-basics.py も hero.png を書き出す（旧イラスト版）。再実行時は上書きに注意。
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FD=os.environ.get('FONT_DIR','fonts/')
src=Image.open(sys.argv[1]).convert('RGB')
# trim the 3-row border on top, then fit to 1280x670
src=src.crop((0,3,1340,671))            # 1340x668
src=src.crop((30,0,1310,668)).resize((1280,670),Image.LANCZOS)
W,H=src.size
# left-to-right dark gradient on the left ~60%, plus a soft bottom shade
ov=Image.new('L',(W,H),0); px=ov.load()
for x in range(W):
    t=max(0.0,1-x/(W*0.62)); a=int(205*(t**1.15))
    for y in range(H):
        b=int(70*max(0,(y-H*0.55)/(H*0.45)))
        px[x,y]=min(235,a+b)
shade=Image.new('RGB',(W,H),(22,10,8))
img=Image.composite(shade,src,ov)
d=ImageDraw.Draw(img)
def F(n,s): return ImageFont.truetype(FD+n,s)
gold=(240,200,120); white=(255,250,240); soft=(235,220,200)
x=70
# tag pill
tag='初心者向け'; ft=F('sans700.ttf',28)
tw=d.textlength(tag,font=ft)
d.rounded_rectangle((x,150,x+tw+36,198),radius=24,fill=(176,32,48))
d.text((x+18,174),tag,font=ft,fill=white,anchor='lm')
# main title with soft shadow
title='ハンガリーワイン'; title2='とは？'
fT=F('serif600.ttf',84)
sh=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(sh)
for (s,yy) in ((title,280),(title2,385)):
    sd.text((x+3,yy+4),s,font=fT,fill=(0,0,0,170),anchor='lm')
sh=sh.filter(ImageFilter.GaussianBlur(5))
img=img.convert('RGBA'); img.alpha_composite(sh); img=img.convert('RGB'); d=ImageDraw.Draw(img)
d.text((x,280),title,font=fT,fill=white,anchor='lm')
d.text((x,385),title2,font=fT,fill=white,anchor='lm')
# subtitle
fS=F('sans700.ttf',38)
d.text((x,480),'最初の1本の選び方',font=fS,fill=gold,anchor='lm')
# thin rule + account name
d.line((x,560,x+90,560),fill=gold,width=3)
d.text((x,600),'ハンガリーワイン｜王のワイン、ワインの王',font=F('sans400.ttf',24),fill=soft,anchor='lm')
img.save(sys.argv[2])
print(img.size)
