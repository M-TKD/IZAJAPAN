# 第3記事（フルミント）の銘柄例画像。元写真は武田さん共有のGoogleドライブ（IZA取扱銘柄の写真、使用OKと12/22確認）。
# 使い方: python3 make_images_furmint.py <Götz写真> <Steigler写真> <出力>
import os, sys
from PIL import Image, ImageDraw, ImageFont
FONT=os.environ.get('FONT','/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf')
def F(s): return ImageFont.truetype(FONT,s)
W,H=1280,720; CREAM=(250,246,242); INK=(51,38,34); BORD=(90,20,37); MUTED=(140,120,110); GOLD=(212,162,78)
im=Image.new('RGB',(W,H),CREAM); d=ImageDraw.Draw(im)
d.text((W/2,52),'たとえば、こんなフルミント',font=F(36),fill=BORD,anchor='mm',stroke_width=1,stroke_fill=BORD)
d.line((W/2-60,88,W/2+60,88),fill=GOLD,width=3)
items=[(sys.argv[1],'Götz ワイナリー','トカイ産・辛口','ラベルに「FURMINT」と「SZÁRAZ（辛口）」'),
       (sys.argv[2],'Steigler（シュテイグラー）','ショプロン産・プレミアム','ハンガリー西部の産地のフルミント')]
for i,(p,name,sub,note) in enumerate(items):
    cx=W*(1+2*i)/4
    ph=Image.open(p).convert('RGB')
    # trim white margins
    bg=Image.new('RGB',ph.size,(255,255,255)); from PIL import ImageChops
    bbox=ImageChops.difference(ph,bg).getbbox() or (0,0,*ph.size); ph=ph.crop(bbox)
    h=460; w=int(ph.width*h/ph.height); ph=ph.resize((w,h),Image.LANCZOS)
    card=(int(cx-250),110,int(cx+250),700)
    d.rounded_rectangle(card,20,fill=(255,255,255),outline=GOLD,width=2)
    im.paste(ph,(int(cx-w/2),125))
    d.text((cx,612),name,font=F(28),fill=INK,anchor='mm',stroke_width=1,stroke_fill=INK)
    d.text((cx,648),sub,font=F(22),fill=BORD,anchor='mm')
    d.text((cx,680),note,font=F(18),fill=MUTED,anchor='mm')
im.save(sys.argv[3],optimize=True); print('ok')
