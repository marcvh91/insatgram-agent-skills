"""Reel promo «Plans d'atac amb seguiment setmanal»: compilació de plans corrent (26/11), sense text.
El missatge va al peu (que es llegeixi mentre el vídeo fa bucle)."""
import subprocess, pathlib
B = pathlib.Path('/home/claude/broll'); C = pathlib.Path('/home/claude/cint/src')
W = pathlib.Path(__file__).parent / 'work'; W.mkdir(exist_ok=True)
SEQ = [  # font, inici, durada · ordre: cap a càmera → lateral → marxa (sense càmera lenta ni el clip de la cintilla)
 (B/'IMG_4225.mov', 2.40, 2.90),  # ve corrent, mar
 (B/'IMG_4226.mov', 3.60, 2.35),  # ve corrent i arriba a prop, palmeres
 (B/'IMG_4227.mov', 1.00, 0.95),  # passa de costat amb el mar
 (B/'IMG_4223.mov', 1.35, 3.25),  # salta per sobre la càmera i marxa
]
VF = "scale=1080:1920:flags=lanczos,setsar=1,fps=30,eq=contrast=1.04:saturation=1.06,format=yuv420p"
parts = []
for i, (src, s, d) in enumerate(SEQ):
    out = W / f'p{i}.mp4'; parts.append(out)
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',str(src),
        '-filter_complex', f"[0:v]trim=start={s}:duration={d},setpts=PTS-STARTPTS,{VF}[v];[0:a]atrim=start={s}:duration={d},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.04,afade=t=out:st={d-0.05}:d=0.05[a]",
        '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','18','-c:a','aac','-b:a','192k',str(out)], check=True)
(W/'list.txt').write_text(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','0','-i',str(W/'list.txt'),
    '-af','loudnorm=I=-20:TP=-2:LRA=11','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','aac','-b:a','192k','-movflags','+faststart',
    str(W/'base.mp4')], check=True)
P = pathlib.Path(__file__).parent
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',str(W/'base.mp4'),'-loop','1','-framerate','30','-i',str(P/'titol.png'),
    '-filter_complex','[1:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1[t];[0:v][t]overlay=shortest=1[v]','-map','[v]','-map','0:a','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','copy','-movflags','+faststart',str(P/'reel_pla_atac.mp4')], check=True)
print(sum(d for _,_,d in SEQ))
# Títol a dalt (tot el vídeo) + «Tota la info al peu» a partir d'1,2 s
P = pathlib.Path(__file__).parent
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',str(W/'base.mp4'),'-i',str(P/'t_titol.png'),'-i',str(P/'t_peu.png'),
    '-filter_complex',"[0:v][1:v]overlay=enable='lt(t,1.2)'[a];[a][2:v]overlay=enable='gte(t,1.2)',format=yuv420p[v]",
    '-map','[v]','-map','0:a','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','copy','-movflags','+faststart',str(P/'reel_pla_atac.mp4')], check=True)
