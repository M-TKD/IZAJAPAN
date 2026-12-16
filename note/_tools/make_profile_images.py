from PIL import Image, ImageDraw, ImageFont, ImageFilter
FD='/home/claude/fonts/'; O='/home/claude/prof/'
def F(n,s): return ImageFont.truetype(FD+n,s)
gold=(232,196,120); white=(252,248,240)
src=Image.open('/home/claude/hero-dl/icon_src.png').convert('RGB')  # 660x660

def spaced(d,xy,text,font,fill,sp,anchor_center=True):
    widths=[d.textlength(ch,font=font) for ch in text]
    total=sum(widths)+sp*(len(text)-1)
    x=xy[0]-total/2; y=xy[1]
    for ch,w in zip(text,widths):
        d.text((x,y),ch,font=font,fill=fill,anchor='lm'); x+=w+sp

def shadowed(img,draw_fn):
    sh=Image.new('RGBA',img.size,(0,0,0,0)); draw_fn(ImageDraw.Draw(sh),(0,0,0,200))
    sh=sh.filter(ImageFilter.GaussianBlur(4))
    img=img.convert('RGBA'); img.alpha_composite(sh); img=img.convert('RGB')
    draw_fn(ImageDraw.Draw(img),None); return img

def glass_scaled(scale, dy):
    # shrink the photo around the glass and put it on the same dark backdrop
    bg=Image.new('RGB',(660,660),(10,1,0))
    # vertical gradient backdrop matching the photo (dark wine red top -> black)
    px=bg.load()
    for y in range(660):
        t=y/659; c=(int(92*(1-t)+8*t),int(0),int(9*(1-t)+0*t))
        for x in range(660): px[x,y]=c
    s=src.resize((int(660*scale),)*2,Image.LANCZOS)
    m=Image.new('L',s.size,0); ImageDraw.Draw(m).ellipse((40,0,s.size[0]-40,s.size[1]),fill=255)
    m=m.filter(ImageFilter.GaussianBlur(40))
    bg.paste(s,((660-s.size[0])//2,dy),m); return bg

# A: photo as is, white serif "Hungarywine", gold rule
def A():
    img=src.copy()
    f=F('serif600.ttf',62)
    def dr(d,sh):
        off=(2,3) if sh else (0,0); col=sh or white
        spaced(d,(330+off[0],545+off[1]),'Hungarywine',f,col,2)
    img=shadowed(img,dr)
    return img
# B: glass a bit smaller and higher, gold serif text larger
def B():
    img=src.copy()
    f=F('serif600.ttf',58)
    def dr(d,sh):
        off=(2,3) if sh else (0,0); col=sh or gold
        spaced(d,(330+off[0],545+off[1]),'Hungarywine',f,col,2)
    img=shadowed(img,dr)
    return img
# C: gold ring frame + white sans text, clean modern
def C():
    img=src.resize((560,560),Image.LANCZOS)
    bg=Image.new('RGB',(660,660),(0,0,0)); px=bg.load()
    for y in range(660):
        t=min(1,max(0,(y-50)/560)); c=src.getpixel((5,min(659,max(0,int(y*1.0)))))
        for x in range(660): px[x,y]=c
    bg.paste(img,(50,20)); img=bg
    d=ImageDraw.Draw(img)
    d.ellipse((22,22,638,638),outline=gold,width=4)
    f=F('latin400.ttf',46)
    def dr(d,sh):
        off=(2,3) if sh else (0,0); col=sh or white
        spaced(d,(330+off[0],520+off[1]),'HUNGARYWINE',f,col,5)
    img=shadowed(img,dr)
    return img

def round_preview(img):
    big=img.resize((330,330),Image.LANCZOS)
    m=Image.new('L',(330,330),0); ImageDraw.Draw(m).ellipse((0,0,329,329),fill=255)
    out=Image.new('RGB',(330,330),(255,255,255)); out.paste(big,(0,0),m); return out

icons={'A':A(),'B':B(),'C':C()}
sheet=Image.new('RGB',(3*380+20,420),(255,255,255)); sd=ImageDraw.Draw(sheet)
for i,(k,im) in enumerate(icons.items()):
    im.save(O+f'icon-{k}.png')
    sheet.paste(round_preview(im),(20+i*380,20))
    sd.text((20+i*380+165,385),f'案{k}',font=F('sans700.ttf',28),fill=(40,40,40),anchor='mm')
sheet.save(O+'icon-options-preview.png')

# headers
hsrc=Image.open('/home/claude/hero-dl/header_src.png').convert('RGB')   # 1340x670
H1=hsrc.crop((30,0,1310,670))
H1.save(O+'header-1-vineyard.png')
# 2: vineyard + display name in the centre band
img=H1.copy(); W,H=img.size
ov=Image.new('L',(W,H),0); ImageDraw.Draw(ov).rectangle((0,250,W,420),fill=150)
ov=ov.filter(ImageFilter.GaussianBlur(60))
img=Image.composite(Image.new('RGB',(W,H),(20,8,6)),img,ov)
f1=F('serif600.ttf',64); f2=F('sans400.ttf',28)
def dr(d,sh):
    off=(2,3) if sh else (0,0)
    d.text((W/2+off[0],315+off[1]),'ハンガリーワイン',font=f1,fill=sh or white,anchor='mm')
    d.text((W/2+off[0],385+off[1]),'王のワイン、ワインの王',font=f2,fill=sh or gold,anchor='mm')
img=shadowed(img,dr); img.save(O+'header-2-vineyard-title.png')
# 3: the article hero photo without its title
st=Image.open('/home/claude/hero-dl/stitched.png').convert('RGB').crop((0,3,1340,671))
st.crop((30,0,1310,668)).resize((1280,670),Image.LANCZOS).save(O+'header-3-hero-photo.png')
print('ok')
