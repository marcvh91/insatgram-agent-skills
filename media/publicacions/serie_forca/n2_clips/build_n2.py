import subprocess, json
from PIL import Image, ImageDraw
exec(open('/home/claude/cames/assets.py').read().split('# comparison')[0])
M=json.load(open('motion.json')); L=6.0; FPS=30
REELS={
 'genoll_n2':('FORÇA DE GENOLL',[('4760','ESQUAT GOBLET'),('4762','BÚLGARA AMB PES'),('4764','STEP-UP ALT'),('4765','HIP THRUST'),('4767','PES MORT A UNA CAMA'),('4768','SPANISH SQUAT')]),
 'plio_n2':('PLIOMETRIA',[('4769','POGO JUMPS'),('4770','CANVI DE POSICIÓ'),('4772',"SALT DES D'ASSEGUT"),('4773','BÚLGARA AMB SALT'),('4774','DEPTH JUMP'),('4775','SKATER JUMPS')]),
}
START={'4768':4.0}
def overlay(title,labels,fn):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rectangle((0,870,1080,1050),fill=LIME+(255,))
    f=font(92); w=d.textlength(title,font=f); d.text(((1080-w)/2,878),title,font=f,fill=(11,15,18,255))
    f2=font(30); t='NIVELL 2 · INTERMEDI'; w=d.textlength(t,font=f2)
    d.rounded_rectangle(((1080-w)/2-18,990,(1080+w)/2+18,1036),radius=12,fill=(11,15,18,255)); d.text(((1080-w)/2,996),t,font=f2,fill=LIME+(255,))
    for i,lab in enumerate(labels):
        cx=180+360*(i%3); y=802 if i<3 else 1066
        for sz in (30,28,26,24):
            f3=font(sz); w=d.textlength(lab,font=f3)
            if w<=320: break
        d.rounded_rectangle((cx-w/2-14,y,cx+w/2+14,y+sz+20),radius=12,fill=(40,46,50,235)); d.text((cx-w/2,y+8),lab,font=f3,fill=(255,255,255,255))
    for x in (360,720): d.line((x,0,x,870),fill=(11,15,18,255),width=4); d.line((x,1050,x,1920),fill=(11,15,18,255),width=4)
    im.save(fn)
for name,(title,items) in REELS.items():
    overlay(title,[l for _,l in items],f'ov_{name}.png')
    for c,_ in items:
        st=START.get(c,M[c]['start']); st=min(st,M[c]['dur']-L-0.05)
        x0=int(min(129,max(0,M[c]['xc']*489-180)))
        vf=f'scale=489:870:flags=lanczos,crop=360:870:{x0}:0,fps={FPS},setsar=1,split[a][b];[a][b]concat=n=2:v=1,trim=0:{2*L},setpts=PTS-STARTPTS'
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(st),'-t',str(L),'-i',f'src/IMG_{c}.mov','-filter_complex',f'[0:v]{vf}[o]','-map','[o]','-an','-c:v','libx264','-crf','14','-preset','fast',f't_{c}.mp4'],check=True)
    ins=[]
    for c,_ in items: ins+=['-i',f't_{c}.mp4']
    lay='0_0|360_0|720_0|0_1050|360_1050|720_1050'
    fc=f"color=c=0x0B0F12:s=1080x1920:r={FPS}:d={2*L}[bg];"+''.join(f'[{i}:v]' for i in range(6))+f"xstack=inputs=6:layout={lay}:fill=0x0B0F12[g];[bg][g]overlay=0:0[g2];[g2][6:v]overlay=0:0,format=yuv420p[o]"
    subprocess.run(['ffmpeg','-v','error','-y']+ins+['-i',f'ov_{name}.png','-filter_complex',fc,'-map','[o]','-t',f'{2*L}','-c:v','libx264','-crf','18','-preset','medium','-movflags','+faststart',f'reel_{name}.mp4'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-ss','2.0','-i',f'reel_{name}.mp4','-frames:v','1','-q:v','2',f'cover_{name}.jpg'],check=True)
    print(name,'ok',flush=True)
