from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
def font(sz,w='Bold'):
    f=ImageFont.truetype(F,sz)
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f
BG=(11,15,18); LIME=(212,255,63); GREY=(150,165,172); WHITE=(255,255,255)
def ctext(d,y,s,f,col,W=1080):
    w=d.textlength(s,font=f); d.text(((W-w)/2,y),s,font=f,fill=col)
src_w='RM: Wroblewski AP et al. Phys Sportsmed 2011;39(3):172-8'
src_e='RM: Emanuelsson EB et al. Physiol Rep 2022;10(14):e15398 · CC BY 4.0 · retallada i traduïda'
def card_w(img,title,sub,col,fn):
    im=Image.open(img)
    w=1000; h=int(im.size[1]*w/im.size[0]); im=im.resize((w,h),Image.LANCZOS)
    H=150+h+120; c=Image.new('RGB',(1080,H),BG); d=ImageDraw.Draw(c)
    ctext(d,22,title,font(62),col); ctext(d,95,sub,font(38,'Regular'),WHITE)
    c.paste(im,(40,150))
    ctext(d,150+h+18,'Fosc = múscul · Blanc = greix',font(32,'SemiBold'),WHITE)
    ctext(d,150+h+66,src_w,font(24,'Regular'),GREY)
    c.save(fn)
card_w('w0.png','TRIATLETA','40 anys',LIME,'rm_1_triatleta40.png')
card_w('w1.png','NO FA ESPORT','74 anys',WHITE,'rm_2_sedentari74.png')
card_w('w2.png','TRIATLETA','70 anys',LIME,'rm_3_triatleta70.png')
# Emanuelsson
ps=[Image.open(f'e{i}.png') for i in range(3)]
pw=336; ph=int(ps[0].size[1]*pw/ps[0].size[0]); ps=[p.resize((pw,ph),Image.LANCZOS) for p in ps]
H=165+52+ph+60+120; c=Image.new('RGB',(1080,H),BG); d=ImageDraw.Draw(c)
ctext(d,22,'HOMES DE ~40 ANYS',font(56),WHITE); ctext(d,92,'15 anys o més entrenant (o no)',font(36,'Regular'),WHITE)
labs=[('NO ENTRENA',WHITE,'~30 cm²'),('RESISTÈNCIA',WHITE,'~40 cm²'),('FORÇA',LIME,'~46 cm²')]
for i,(p,(l,col,v)) in enumerate(zip(ps,labs)):
    x=18+i*(pw+18); f=font(34); w=d.textlength(l,font=f); d.text((x+(pw-w)/2,170),l,font=f,fill=col)
    c.paste(p,(x,222))
    f2=font(40); w=d.textlength(v,font=f2); d.text((x+(pw-w)/2,222+ph+12),v,font=f2,fill=col)
ctext(d,222+ph+70,'Groc = quàdriceps · Fosc = múscul · Blanc = greix',font(30,'SemiBold'),WHITE)
ctext(d,222+ph+118,src_e,font(22,'Regular'),GREY)
c=c.crop((0,0,1080,222+ph+160)); c.save('rm_4_forca40.png')
for f in ['rm_1_triatleta40.png','rm_2_sedentari74.png','rm_3_triatleta70.png','rm_4_forca40.png']: print(f,Image.open(f).size)
