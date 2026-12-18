from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
def font(sz,w='Black'):
    f=ImageFont.truetype(F,sz)
    try: f.set_variation_by_name(w)
    except Exception: f.set_variation_by_name('Bold')
    return f
BG=(11,15,18); LIME=(212,255,63); WHITE=(255,255,255); GREY=(150,165,172)
# comparison card 40 vs 70 (single thigh each = left half of the panel)
def comp():
    a=Image.open('w0.png'); b=Image.open('w2.png')
    a=a.crop((0,0,a.size[0]//2,a.size[1])); b=b.crop((0,0,b.size[0]//2,b.size[1]))
    pw=490
    a=a.resize((pw,int(a.size[1]*pw/a.size[0])),Image.LANCZOS); b=b.resize((pw,int(b.size[1]*pw/b.size[0])),Image.LANCZOS)
    h=max(a.size[1],b.size[1]); H=150+h+120
    c=Image.new('RGB',(1080,H),BG); d=ImageDraw.Draw(c)
    for i,(im,age) in enumerate([(a,'40 anys'),(b,'70 anys')]):
        x=40+i*(pw+20)
        f=font(54); t='TRIATLETA'; w=d.textlength(t,font=f); d.text((x+(pw-w)/2,22),t,font=f,fill=LIME)
        f=font(38,'Regular'); w=d.textlength(age,font=f); d.text((x+(pw-w)/2,92),age,font=f,fill=WHITE)
        c.paste(im,(x,150))
    f=font(32,'SemiBold'); t='Fosc = múscul · Blanc = greix'; w=d.textlength(t,font=f); d.text(((1080-w)/2,150+h+18),t,font=f,fill=WHITE)
    f=font(24,'Regular'); t='RM: Wroblewski AP et al. Phys Sportsmed 2011;39(3):172-8'; w=d.textlength(t,font=f); d.text(((1080-w)/2,150+h+66),t,font=f,fill=GREY)
    c.save('rm_comp.png'); print('comp',c.size)
comp()
