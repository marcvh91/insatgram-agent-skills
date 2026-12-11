import sys, json, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
EX='/home/claude/r3d/ex'; F='/usr/share/fonts/opentype/inter/'
def f(n,s): return ImageFont.truetype(F+n,s)
W,H=1080,1920; LIME=(212,255,63); BG=(8,10,12); WHITE=(245,247,248)
FPS=30; DUR=6.0
def ctext(d,y,t,font,fill,x0=0,x1=W):
    w=d.textlength(t,font=font); d.text((x0+(x1-x0-w)/2,y),t,font=font,fill=fill); return w
def wrap(d,t,font,maxw):
    out=[];cur=''
    for w in t.split():
        c=(cur+' '+w).strip()
        if d.textlength(c,font=font)<=maxw: cur=c
        else: out.append(cur); cur=w
    out.append(cur); return out
def build(spec,out):
    base=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(base)
    d.text((48,48),'@marcvallfisio',font=f('Inter-SemiBold.otf',34),fill=WHITE)
    d.line((48,104,700,104),fill=LIME,width=3)
    fb=f('Inter-BlackItalic.otf',34); bt=spec['badge']; bw=d.textlength(bt,font=fb)
    d.rounded_rectangle((W-48-bw-44,40,W-48,100),radius=14,fill=LIME); d.text((W-48-bw-22,48),bt,font=fb,fill=BG)
    ft=f('Inter-BlackItalic.otf',spec.get('tsize',104)); y=140
    ctext(d,y,spec['title'],ft,WHITE); y+=spec.get('tsize',104)+22
    ls=128
    while True:
        fl=f('Inter-BlackItalic.otf',ls); lw=d.textlength(spec['level'],font=fl)
        if lw<=W-220: break
        ls-=4
    x0=(W-lw)/2-40; x1=(W+lw)/2+40
    d.polygon([(x0+24,y),(x1+24,y),(x1-24,y+150),(x0-24,y+150)],fill=LIME)
    ctext(d,y+2,spec['level'],fl,BG); y+=172
    fs=f('Inter-ExtraBoldItalic.otf',44); sw=d.textlength(spec['sub'],font=fs)
    ctext(d,y,spec['sub'],fs,WHITE); d.line(((W-sw)/2-120,y+28,(W-sw)/2-30,y+28),fill=LIME,width=4); d.line(((W+sw)/2+30,y+28,(W+sw)/2+120,y+28),fill=LIME,width=4)
    gy=y+90; M=34; G=18; tw=(W-2*M-2*G)//3; th=(H-gy-(250 if spec.get('warn') else 170)-G)//2
    fn=f('Inter-ExtraBoldItalic.otf',33); fd=f('Inter-Black.otf',32); fc=f('Inter-Medium.otf',27); fnum=f('Inter-Black.otf',34)
    tiles=[]
    for i,e in enumerate(spec['ex']):
        cx=M+(i%3)*(tw+G); cy=gy+(i//3)*(th+G)
        d.rounded_rectangle((cx,cy,cx+tw,cy+th),radius=22,outline=LIME,width=4,fill=(14,17,20))
        isz=tw-24; ih=th-24-238; ix=cx+12; iy=cy+12
        tiles.append((ix,iy,isz,ih,e['img'],e.get('z',1.3)))
        ty=iy+ih+10
        lines=wrap(d,e['name'],fn,tw-24)
        for l in lines: ctext(d,ty,l,fn,WHITE,cx,cx+tw); ty+=40
        dw=d.textlength(e['dose'],font=fd); px=cx+(tw-dw)/2
        d.rounded_rectangle((px-18,ty+6,px+dw+18,ty+54),radius=12,fill=LIME); d.text((px,ty+10),e['dose'],font=fd,fill=BG); ty+=66
        for l in wrap(d,e['cue'],fc,tw-30): ctext(d,ty,l,fc,WHITE,cx,cx+tw); ty+=33
        assert ty<=cy+th-4, ('OVERFLOW',spec['title'],e['name'],ty-(cy+th))
    # number badges drawn after images (overlay), keep list
    fy=H-(200 if spec.get('warn') else 150)
    if spec.get('warn'):
        fw=f('Inter-BlackItalic.otf',54); t='⚠ ALTA EXIGÈNCIA'; t='ALTA EXIGÈNCIA'
        d.rounded_rectangle((120,fy-40,W-120,fy+40),radius=30,outline=LIME,width=4)
        tw2=d.textlength(t,font=fw); d.rounded_rectangle(((W-tw2)/2-30,fy-32,(W+tw2)/2+30,fy+32),radius=20,fill=LIME); ctext(d,fy-30,t,fw,BG)
        fy+=70
    ff=f('Inter-ExtraBoldItalic.otf',40); t='Nom · dosi · com es fa'; w=ctext(d,fy,t,ff,LIME)
    d.line(((W-w)/2-130,fy+24,(W-w)/2-30,fy+24),fill=LIME,width=4); d.line(((W+w)/2+30,fy+24,(W+w)/2+130,fy+24),fill=LIME,width=4)
    # tile images
    imgs=[]
    def load(p,w,h,z):
        im=Image.open(p).convert('RGB'); S=im.width; cw=S/z; ch=cw*h/w
        if ch>S: ch=S; cw=ch*w/h
        x0=(S-cw)/2; y0=(S-ch)/2
        return np.asarray(im.crop((x0,y0,x0+cw,y0+ch)).resize((w,h),Image.LANCZOS)).astype(np.float32)
    for (ix,iy,isz,ih,name,z) in tiles:
        imgs.append((ix,iy,isz,ih,load(f'{EX}/{name}_0.png',isz,ih,z),load(f'{EX}/{name}_1.png',isz,ih,z)))
    bnp=np.asarray(base).copy()
    over=Image.new('RGBA',(W,H),(0,0,0,0)); od=ImageDraw.Draw(over)
    for i,(ix,iy,isz,ih,_,_) in enumerate(imgs):
        od.rounded_rectangle((ix+6,iy+6,ix+60,iy+60),radius=10,fill=LIME+(255,)); t=str(i+1); tw3=od.textlength(t,font=fnum); od.text((ix+33-tw3/2,iy+12),t,font=fnum,fill=BG+(255,))
    ov=np.asarray(over).astype(np.float32); oa=ov[...,3:4]/255
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
    N=int(FPS*DUR); per=2.0
    for k in range(N):
        t=(k/FPS)%per; 
        al=0 if t<0.7 else (t-0.7)/0.3 if t<1.0 else 1 if t<1.7 else 1-(t-1.7)/0.3
        al=max(0,min(1,al)); al=al*al*(3-2*al)
        fr=bnp.astype(np.float32)
        for (ix,iy,isz,ih,a,b) in imgs: fr[iy:iy+ih,ix:ix+isz]=a*(1-al)+b*al
        fr=fr*(1-oa)+ov[...,:3]*oa
        p.stdin.write(fr.clip(0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
    Image.fromarray(fr.clip(0,255).astype(np.uint8)).save(out.replace('.mp4','_portada.jpg'),quality=92)
if __name__=='__main__':
    S=json.load(open(sys.argv[1]))
    for k in sys.argv[2:]: build(S[k],f'{k}.mp4')
