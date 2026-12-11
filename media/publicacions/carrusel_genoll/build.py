from PIL import Image, ImageDraw, ImageFont, ImageFilter
import statistics, os
D=os.path.dirname(os.path.abspath(__file__)); S=D+'/src'
W,H=1080,1350; N=7
F='/usr/share/fonts/opentype/inter/'
def f(n,s): return ImageFont.truetype(F+n,s)
BG=(207,250,90); INK=(11,15,18)

def edgecol(im,x,y0,y1):
    px=[im.getpixel((x,y)) for y in range(y0,y1,4)]
    return tuple(int(statistics.median(c)) for c in zip(*px))

def header(d,i):
    d.text((44,30),"MARCVALLFISIO",font=f('Inter-Black.otf',30),fill=INK)
    t="CÓRRER AMB CAP · %d/%d"%(i,N); ft=f('Inter-Bold.otf',22)
    w=d.textlength(t,font=ft); d.text((W-44-w,36),t,font=ft,fill=INK)

def wipe(im,band):
    d=ImageDraw.Draw(im)
    for y in range(band):
        c=edgecol(im,3,min(band+2,im.height-1),min(band+40,im.height-1))
        d.line([(0,y),(im.width,y)],fill=c)

def patch(im,box,lines,font,fill=INK,lh=None,italic=False):
    x0,y0,x1,y1=box
    c=edgecol(im,x0-4,y0,y1)
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).rectangle(box,fill=255); m=m.filter(ImageFilter.GaussianBlur(5))
    im.paste(Image.new('RGB',im.size,c),(0,0),m)
    d=ImageDraw.Draw(im)
    y=y0
    for l in lines:
        d.text((x0,y),l,font=font,fill=fill); y+=lh

def slide(name,band,i,fit='h',fix=None):
    im=Image.open(f'{S}/{name}.png').convert('RGB')
    wipe(im,band)
    if fix: fix(im)
    if fit=='h':
        s=H/im.height
    else:
        s=W/im.width
    im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    cv=Image.new('RGB',(W,H),edgecol(im,2,0,im.height-1))
    cv.paste(im,((W-im.width)//2,(H-im.height)//2))
    header(ImageDraw.Draw(cv),i); return cv

def fix_passes(im):
    patch(im,(56,1276,334,1398),["Activar i reforçar","el gluti mitjà, que ajuda","a estabilitzar el maluc","quan corres."],f('Inter-Medium.otf',23),lh=29)
def fix_step(im):
    patch(im,(826,1368,1050,1400),["(manuella o disc)."],f('Inter-SemiBoldItalic.otf',24),lh=30)

out=[]
# 1 portada
src=Image.open(f'{S}/esquat.png').convert('RGB')
src.paste(src.crop((845,555,1005,625)),(845,625))
fig=src.crop((560,540,1000,1215)); s=1.42; fig=fig.resize((round(fig.width*s),round(fig.height*s)),Image.LANCZOS)
CB=edgecol(fig,2,0,fig.height-1)
cv=Image.new('RGB',(W,H),CB); d=ImageDraw.Draw(cv); header(d,1)
fm=Image.new('L',fig.size,0); ImageDraw.Draw(fm).rectangle((30,0,fig.width,fig.height),fill=255); fm=fm.filter(ImageFilter.GaussianBlur(14))
cv.paste(fig,(W-fig.width+80,H-fig.height),fm)
kick="ET FA MAL EL GENOLL QUAN CORRES?"; fk=f('Inter-BlackItalic.otf',34)
kw=d.textlength(kick,font=fk); d.rectangle((44,110,44+kw+36,166),fill=INK); d.text((62,117),kick,font=fk,fill=CB)
ft=f('Inter-BlackItalic.otf',150)
for j,l in enumerate(["EL TEU","GENOLL","VOL","FORÇA"]):
    d.text((40,190+j*150),l,font=ft,fill=INK)
fb=f('Inter-ExtraBold.otf',36)
fl=f('Inter-Black.otf',40); tl="NIVELL 1 · BÀSIC"; wl=d.textlength(tl,font=fl)
d.rectangle((44,H-236,44+wl+44,H-172),fill=INK); d.text((66,H-229),tl,font=fl,fill=CB)
d.rectangle((44,H-150,470,H-88),fill=INK); d.text((64,H-143),"5 EXERCICIS  ›››",font=fb,fill=CB)
cv.save(f'{D}/genoll_1.jpg',quality=94)
# 2-6
specs=[('esquat',108,'h',None),('bulgara',90,'h',None),('stepdown',104,'h',fix_step),('pont',155,'w',None),('passes',82,'h',fix_passes)]
for k,(n,b,fit,fx) in enumerate(specs,start=2):
    slide(n,b,k,fit,fx).save(f'{D}/genoll_{k}.jpg',quality=94)
# 7 tancament
cv=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(cv); header(d,7)
ft=f('Inter-BlackItalic.otf',104)
for j,l in enumerate(["NO SÓN","OBLIGATORIS","PER A TOTHOM"]):
    d.text((40,170+j*112),l,font=ft,fill=INK)
fm=f('Inter-Medium.otf',38); y=560
for l in ["Són exemples que adapto a cada","corredor. La dosi depèn del teu","dolor, de la càrrega i de la teva força."]:
    d.text((44,y),l,font=fm,fill=INK); y+=52
fs=f('Inter-ExtraBold.otf',42)
d.text((44,y+40),"Si el dolor no millora, el valorem.",font=fs,fill=INK)
d.rectangle((44,900,W-44,1040),fill=INK)
fc=f('Inter-BlackItalic.otf',64); t="COMENTA «FORÇA»"; w=d.textlength(t,font=fc)
d.text(((W-w)//2,930),t,font=fc,fill=BG)
fn=f('Inter-Bold.otf',30); t="I T'HO PAUTO A MIDA"; w=d.textlength(t,font=fn); d.text(((W-w)//2,1080),t,font=fn,fill=INK)
fp=f('Inter-ExtraBold.otf',30)
d.text((44,H-110),"DIVENDRES  →  PLIOMETRIA NIVELL 1",font=fp,fill=INK)
cv.save(f'{D}/genoll_7.jpg',quality=94)
