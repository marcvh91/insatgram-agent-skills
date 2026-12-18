import cv2, numpy as np, subprocess, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
exec(open('assets.py').read().split('# comparison')[0])
W,H=1080,1920; FPS=30
SC=1.0  # crops in intermediate coords
import json
CROPS={int(k):v for k,v in json.load(open('crops.json')).items()}

def card(fn):
    im=cv2.imread(fn); return im
CARDS={k:card(f) for k,f in [('c1','rm_1_triatleta40.png'),('c2','rm_2_sedentari74.png'),('c3','rm_3_triatleta70.png'),('c4','rm_4_forca40.png'),('cc','rm_comp.png')]}
CARDY={'c1':96,'c2':96,'c3':104,'c4':180,'cc':104}
SPLIT_Y=900
# ---------- overlays ----------
def txtimg(lines,size=96,stroke=7):
    # lines: list of (text,color,size)
    fs=[font(s if s else size) for _,_,s in lines]
    tmp=ImageDraw.Draw(Image.new('RGBA',(10,10)))
    ws=[tmp.textlength(t,font=f) for (t,_,_),f in zip(lines,fs)]
    hs=[f.size*1.12 for f in fs]
    w=int(max(ws))+4*stroke+20; h=int(sum(hs))+4*stroke+20
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); y=2*stroke+6
    for (t,c,_),f,tw,th in zip(lines,fs,ws,hs):
        d.text(((w-tw)/2,y),t,font=f,fill=c+(255,),stroke_width=stroke,stroke_fill=(0,0,0,255)); y+=th
    sh=im.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda v:int(v*0.55))
    out=Image.new('RGBA',(w,h),(0,0,0,0)); out.paste(Image.new('RGBA',(w,h),(0,0,0,255)),(0,6),sh); out.alpha_composite(im)
    return out
def pill(lines,size=46,fill=LIME,fg=(11,15,18),pad=(34,18),num=None):
    f=font(size); tmp=ImageDraw.Draw(Image.new('RGBA',(10,10)))
    tw=max(tmp.textlength(t,font=f) for t in lines); lh=size*1.18
    nw=0
    if num: nw=int(size*1.25)+16
    w=int(tw+2*pad[0]+nw); h=int(lh*len(lines)+2*pad[1])
    im=Image.new('RGBA',(w+12,h+12),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((6,10,w+6,h+10),radius=min(h//2,40),fill=(0,0,0,110))
    d.rounded_rectangle((4,4,w+4,h+4),radius=min(h//2,40),fill=fill+(255,))
    x0=4+pad[0]
    if num:
        r=int(size*0.62); cx=x0+r; cy=4+h//2
        d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(11,15,18,255)); fn=font(int(size*0.85))
        nw_=d.textlength(num,font=fn); d.text((cx-nw_/2,cy-fn.size*0.62),num,font=fn,fill=LIME+(255,)); x0+=nw
    y=4+pad[1]
    for t in lines:
        d.text((x0,y),t,font=f,fill=fg+(255,)); y+=lh
    return im
def foot(t,size=30):
    return txtimg([(t,WHITE,size)],stroke=4)
def rgba(pil): a=np.array(pil); return cv2.cvtColor(a,cv2.COLOR_RGBA2BGRA)
# segment specs
exec(open('segs.py').read())
SPEC=[
 dict(mode='split',card='c1',anim=False,crop=(230,250,1700)),
 dict(mode='split',card='c1',crop=(80,85,2000)),
 dict(mode='split',card='c2',anim=True,crop=(215,1197,1600)),
 dict(mode='split',card='c2',crop=(440,1331,1500),ov=[(pill(['GREIX'],44),(205,96+150+190),8),(pill(['MÚSCUL'],44,fill=WHITE),(330,96+150+330),45)]),
 dict(mode='split',card='c3',anim=True,crop=(180,612,1800)),
 dict(mode='split',card='cc',anim=True,crop=(0,373,2160)),
 dict(mode='full',crop=(130,0,1900),ov=[(txtimg([('NO CAL FER',WHITE,92),('TRIATLÓ',LIME,120)]),(540,1330),3)]),
 dict(mode='split',card='c4',anim=True,crop=(80,28,2000),ov=[(pill(['+50 % de quàdriceps'],46),(760,868),75)]),
 dict(mode='full',crop=(80,0,2000),ov=[(txtimg([('NOMÉS PER',WHITE,92),('AL MIRALL?',LIME,112)]),(540,1230),3)]),
 dict(mode='full',crop=(0,0,2160),ov=[(txtimg([('EL MÚSCUL',WHITE,92),('ES PERD',LIME,112),("SI NO L'UTILITZES",WHITE,74)]),(540,1450),3)]),
 dict(mode='full',crop=(0,0,2160),ov=[(txtimg([('CUIXES FORTES',LIME,100),('VIDA MÉS LLARGA*',WHITE,84)]),(540,1210),3),(txtimg([('*Associació en estudis observacionals',WHITE,32),('Jayedi 2020 · Momma 2022',WHITE,32)],stroke=4),(540,1400),12)]),
 dict(mode='full',crop=(265,928,1500),ov=[(txtimg([('30–60 MIN',LIME,124),('DE FORÇA A LA SETMANA',WHITE,64)]),(540,1180),3),(foot('Momma et al., Br J Sports Med 2022',30),(540,1345),12)]),
 dict(mode='full',crop=None,ov=[(txtimg([('NO ÉS NOMÉS PER',WHITE,78),("VEURE'T MILLOR",LIME,96)]),(540,1000),3),
      (pill(['PUJAR ESCALES'],50,num='1'),(540,1200),48),(pill(['AIXECAR-TE DE LA CADIRA'],50,num='2'),(540,1320),114),(pill(['CÓRRER ALS 70'],50,num='3'),(540,1440),152)]),
 dict(mode='full',crop=None,ov=[(txtimg([("NO ESPERIS A PERDRE'L",WHITE,60),('COMENÇA ARA',LIME,112)]),(540,960),3),(pill(['Envia-ho a qui diu','que la força no és per a ell'],44),(540,1200),14)]),
]
for s in SPEC:
    s['ov']=[(rgba(p),c,f0) for p,c,f0 in s.get('ov',[])]
def ease(t): return 1-(1-t)**3
def blend(dst,ov,cx,cy,scale=1.0,alpha=1.0):
    if scale!=1.0:
        ov=cv2.resize(ov,None,fx=scale,fy=scale,interpolation=cv2.INTER_LINEAR)
    h,w=ov.shape[:2]; x=int(cx-w/2); y=int(cy-h/2)
    x0,y0=max(x,0),max(y,0); x1,y1=min(x+w,dst.shape[1]),min(y+h,dst.shape[0])
    if x1<=x0 or y1<=y0: return
    o=ov[y0-y:y1-y,x0-x:x1-x]; a=(o[:,:,3:4].astype(np.float32)/255.0)*alpha
    roi=dst[y0:y1,x0:x1].astype(np.float32)
    dst[y0:y1,x0:x1]=(o[:,:,:3]*a+roi*(1-a)).astype(np.uint8)
def popscale(k):
    if k<0: return None
    if k<4: return 0.75+0.3*(k/4)
    if k<7: return 1.05-0.05*((k-4)/3)
    return 1.0
def vframe(src,crop,mode,zoom):
    x0,y0,cw=[v*SC for v in crop]
    asp=(1080/1020) if mode=='split' else 9/16
    ch=cw/asp
    # zoom around crop center
    cx,cy=x0+cw/2,y0+ch/2; cw2,ch2=cw/zoom,ch/zoom
    xa,ya=cx-cw2/2,cy-ch2/2
    M=np.float32([[ (1080)/cw2,0,-xa*1080/cw2],[0,(1020 if mode=='split' else 1920)/ch2,-ya*(1020 if mode=='split' else 1920)/ch2]])
    out=(1080,1020) if mode=='split' else (1080,1920)
    return cv2.warpAffine(src,M,out,flags=cv2.INTER_AREA if cw2>1080 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def frames(only=None):
    prev_card=None
    for i,s in enumerate(SPEC):
        cap=cv2.VideoCapture(f'seg/v{i:02d}.mp4'); n=int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        k=0
        while True:
            ok,fr=cap.read()
            if not ok: break
            if only is not None and (i,k) not in only: k+=1; continue
            z=1.0+0.035*(k/max(n-1,1))
            canvas=np.empty((H,W,3),np.uint8); canvas[:]=(18,15,11)
            if s['mode']=='split':
                canvas[SPLIT_Y:]=vframe(fr,CROPS[i],'split',z)
                c=CARDS[s['card']]; ch_=c.shape[0]; yf=CARDY[s['card']]
                if s.get('anim') and k<8: y=int(-ch_+(yf+ch_)*ease(k/8))
                else: y=yf
                ya,yb=max(y,0),min(y+ch_,SPLIT_Y)
                if yb>ya: canvas[ya:yb]=c[ya-y:yb-y]
                cv2.line(canvas,(0,SPLIT_Y),(W,SPLIT_Y),(63,255,212),4)
            else:
                canvas[:]=vframe(fr,CROPS[i],'full',z)
            for ov,(cx,cy),f0 in s['ov']:
                sc=popscale(k-f0)
                if sc is None: continue
                blend(canvas,ov,cx,cy,sc,min(1,(k-f0+1)/3))
            yield i,k,canvas
            k+=1
        cap.release()
if __name__=='__main__':
    if sys.argv[1]=='stills':
        want={(i,int(round(f))) for i in range(len(SPEC)) for f in [40]} | {(0,0),(12,160),(13,60),(11,200),(9,90),(7,100),(3,60)}
        for i,k,c in frames(want): cv2.imwrite(f'st2/s{i:02d}_{k:03d}.jpg',c,[cv2.IMWRITE_JPEG_QUALITY,80])
    else:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p','video_only.mp4'],stdin=subprocess.PIPE)
        for i,k,c in frames(): p.stdin.write(c.tobytes())
        p.stdin.close(); p.wait()
