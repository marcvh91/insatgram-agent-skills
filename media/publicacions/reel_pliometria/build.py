import subprocess
L=3.9; FPS=30
# (clip, [(ini,fi),...], x0 crop dins de 489)
T=[('IMG_4500',[(0.80,4.85)],50),('IMG_4497',[(0.57,4.57)],0),('IMG_4496',[(2.30,6.20)],94),
   ('IMG_4498',[(1.75,5.60)],35),('IMG_4499',[(0.50,2.35),(6.00,7.60)],64),('IMG_4502',[(0.00,3.15)],64)]
for n,segs,x0 in T:
    d=sum(b-a for a,b in segs); k=L/d
    ins=[];fc=[]
    for i,(a,b) in enumerate(segs):
        ins+=['-ss',f'{a}','-t',f'{b-a}','-i',f'raw/{n}.mov']
        fc.append(f'[{i}:v]setpts=(PTS-STARTPTS)*{k:.4f},fps={FPS},scale=489:870,crop=360:870:{x0}:0,setsar=1[s{i}]')
    fc.append(''.join(f'[s{i}]' for i in range(len(segs)))+f'concat=n={len(segs)}:v=1[c];[c]split[c1][c2];[c1][c2]concat=n=2:v=1,trim=0:{2*L},setpts=PTS-STARTPTS[o]')
    subprocess.run(['ffmpeg','-v','error','-y']+ins+['-filter_complex',';'.join(fc),'-map','[o]','-an','-c:v','libx264','-crf','16','-preset','veryfast',f't_{n}.mp4'],check=True)
ins=[];
for n,_,_ in T: ins+=['-i',f't_{n}.mp4']
lay='0_0|360_0|720_0|0_1050|360_1050|720_1050'
fc=f"color=c=0x0B0F12:s=1080x1920:r={FPS}:d={2*L}[bg];"+''.join(f'[{i}:v]' for i in range(6))+f"xstack=inputs=6:layout={lay}:fill=0x0B0F12[g];[bg][g]overlay=0:0[g2];[g2][6:v]overlay=0:0,format=yuv420p[o]"
subprocess.run(['ffmpeg','-v','error','-y']+ins+['-i','ov.png','-filter_complex',fc,'-map','[o]','-t',f'{2*L}','-c:v','libx264','-crf','18','-preset','medium','-movflags','+faststart','reel_pliometria.mp4'],check=True)
