import subprocess, json, sys
from PIL import Image, ImageDraw
exec(open('/home/claude/cames/assets.py').read().split('# comparison')[0])
exec(open('build_n2.py').read().split('for name,(title,items)')[0].split("REELS={")[0])  # imports, M, L, FPS
FPS=30; G=3.5; S=5.0
GEN=[('4760','ESQUAT GOBLET','3×8','Colzes endavant, pit alt'),
 ('4762','BÚLGARA AMB PES','3×8/cama','Genoll alineat, baixa recte'),
 ('4764','STEP-UP ALT AMB PES','3×8/cama','Puja amb la cama de dalt'),
 ('4765','HIP THRUST AMB PES','3×10',"Pausa d'1 s a dalt"),
 ('4767','PES MORT A UNA CAMA','3×8/cama','Maluc enrere, esquena recta'),
 ('4768','SPANISH SQUAT AMB GOMA','3×45″','Tíbies verticals, empeny la goma')]
PLIO=[('4769','POGO JUMPS','3×20″','Turmell rígid, rebot curt'),
 ('4770','LUNGE AMB SALT','3×20″',"Canvia les cames a l'aire"),
 ('4772',"SALT DES D'ASSEGUT",'3×5','Salta al màxim i torna a seure'),
 ('4773','BÚLGARA AMB SALT','3×5/cama','Salta i aterra amortint'),
 ('4774','DEPTH JUMP','3×5','Cau del calaix i salta al màxim'),
 ('4775','SKATER JUMPS','3×6/costat',"D'un peu a l'altre i aguanta")]
NAME=sys.argv[1] if len(sys.argv)>1 else 'genoll_n2'
ITEMS=GEN if NAME=='genoll_n2' else PLIO
HDR='FORÇA DE GENOLL · NIVELL 2' if NAME=='genoll_n2' else 'PLIOMETRIA · NIVELL 2'
START={'4768':4.0}
M=json.load(open('motion.json'))
def run(a): subprocess.run(['ffmpeg','-v','error','-y']+a,check=True)
if NAME=='genoll_n2':
  pass
# 1) hip thrust tile, zoomed out: full width, aligned at bottom of the cell
if NAME=='genoll_n2':
 c='4765'; st=M[c]['start']
 vf=f'split[x][y];[x]scale=-2:870,crop=360:870,boxblur=20:2,eq=brightness=-0.12[bgb];[y]scale=360:640:flags=lanczos[fg];[bgb][fg]overlay=0:230,fps={FPS},setsar=1,split[a][b];[a][b]concat=n=2:v=1,trim=0:{2*L},setpts=PTS-STARTPTS'
 run(['-ss',str(st),'-t',str(L),'-i',f'src/IMG_{c}.mov','-filter_complex',f'[0:v]{vf}[o]','-map','[o]','-an','-c:v','libx264','-crf','14','-preset','fast',f't_{c}.mp4'])
# 2) grid (same layout as before), G seconds
ins=[]
for c,*_ in ITEMS: ins+=['-i',f't_{c}.mp4']
lay='0_0|360_0|720_0|0_1050|360_1050|720_1050'
fc=f"color=c=0x0B0F12:s=1080x1920:r={FPS}:d={G}[bg];"+''.join(f'[{i}:v]' for i in range(6))+f"xstack=inputs=6:layout={lay}:fill=0x0B0F12[g];[bg][g]overlay=0:0[g2];[g2][6:v]overlay=0:0,format=yuv420p[o]"
run(ins+['-i',f'ov_{NAME}.png','-filter_complex',fc,'-map','[o]','-t',str(G),'-c:v','libx264','-crf','14','-preset','fast',f's_grid_{NAME}.mp4'])
# 3) full-screen segments
def ov(i,name,sets,cue,fn):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    f0=font(34); t=HDR; w=d.textlength(t,font=f0)
    d.rounded_rectangle(((1080-w)/2-20,230,(1080+w)/2+20,284),radius=14,fill=(11,15,18,230)); d.text(((1080-w)/2,238),t,font=f0,fill=LIME+(255,))
    for sz in (70,64,58,52):
        f1=font(sz); lab=f'{i}  {name}'; w=d.textlength(lab,font=f1)
        if w<=960: break
    d.rounded_rectangle(((1080-w)/2-26,304,(1080+w)/2+26,304+sz+34),radius=18,fill=LIME+(255,)); d.text(((1080-w)/2,314),lab,font=f1,fill=(11,15,18,255))
    f2=font(40); t2=f'{sets} · {cue}'; w=d.textlength(t2,font=f2)
    y=304+sz+50
    d.rounded_rectangle(((1080-w)/2-20,y,(1080+w)/2+20,y+62),radius=14,fill=(11,15,18,230)); d.text(((1080-w)/2,y+8),t2,font=f2,fill=(255,255,255,255))
    im.save(fn)
def wrap(d,text,f,maxw):
    out=[];cur=''
    for w in text.split():
        t=(cur+' '+w).strip()
        if d.textlength(t,font=f)<=maxw or not cur: cur=t
        else: out.append(cur); cur=w
    out.append(cur); return out
SIDE={'4770':'R'}
def ov_corner(i,name,sets,cue,fn,c):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    MAXW={'4772':440}.get(c,360); X=40; y=110
    def place(w): return X if SIDE.get(c,'L')=='L' else 1080-X-w
    f0=font(28); t=HDR; w=d.textlength(t,font=f0); x=place(w+32)
    d.rounded_rectangle((x,y,x+w+32,y+46),radius=12,fill=(11,15,18,230)); d.text((x+16,y+7),t,font=f0,fill=LIME+(255,)); y+=58
    f1=font(54); lines=wrap(d,f'{i}  {name}',f1,MAXW); w=max(d.textlength(l,font=f1) for l in lines); x=place(w+40)
    h=len(lines)*64+24
    d.rounded_rectangle((x,y,x+w+40,y+h),radius=16,fill=LIME+(255,))
    for k,l in enumerate(lines): d.text((x+20,y+10+k*64),l,font=f1,fill=(11,15,18,255))
    y+=h+12
    f2=font(32); lines=wrap(d,f'{sets} · {cue}',f2,MAXW); w=max(d.textlength(l,font=f2) for l in lines); x=place(w+32)
    h=len(lines)*42+18
    d.rounded_rectangle((x,y,x+w+32,y+h),radius=12,fill=(11,15,18,230))
    for k,l in enumerate(lines): d.text((x+16,y+8+k*42),l,font=f2,fill=(255,255,255,255))
    im.save(fn)
segs=[f's_grid_{NAME}.mp4']
for k,(c,name,sets,cue) in enumerate(ITEMS,1):
    (ov(f'{k}/6',name,sets,cue,f'ovf_{c}.png') if NAME=='genoll_n2' else ov_corner(f'{k}/6',name,sets,cue,f'ovf_{c}.png',c))
    st=START.get(c,M[c]['start']); st=min(st,M[c]['dur']-S-0.05)
    run(['-ss',str(st),'-t',str(S),'-i',f'src/IMG_{c}.mov','-i',f'ovf_{c}.png','-filter_complex',f'[0:v]scale=1080:1920:flags=lanczos,fps={FPS},setsar=1[v];[v][1:v]overlay=0:0,format=yuv420p[o]','-map','[o]','-an','-t',str(S),'-c:v','libx264','-crf','14','-preset','fast',f's_{c}.mp4'])
    segs.append(f's_{c}.mp4')
ins=[]
for s in segs: ins+=['-i',s]
fc=''.join(f'[{i}:v]' for i in range(len(segs)))+f'concat=n={len(segs)}:v=1[o]'
run(ins+['-filter_complex',fc,'-map','[o]','-c:v','libx264','-crf','21','-maxrate','14M','-bufsize','28M','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',f'reel_{NAME}.mp4'])
run(['-ss','2.0','-i',f'reel_{NAME}.mp4','-frames:v','1','-q:v','2',f'cover_{NAME}.jpg'])
print('ok')
