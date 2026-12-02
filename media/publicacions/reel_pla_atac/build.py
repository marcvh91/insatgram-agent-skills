"""Reel promo «Plans d'atac amb seguiment setmanal»: compilació de plans corrent (26/11), sense text.
El missatge va al peu (que es llegeixi mentre el vídeo fa bucle)."""
import subprocess, pathlib
B = pathlib.Path('/home/claude/broll'); C = pathlib.Path('/home/claude/cint/src')
W = pathlib.Path(__file__).parent / 'work'; W.mkdir(exist_ok=True)
SEQ = [  # font, inici, durada
 (B/'IMG_4225.mov', 3.30, 2.2),   # ve corrent, mar
 (B/'IMG_4220.mov', 4.30, 1.1),   # cames de costat
 (B/'IMG_4226.mov', 4.10, 1.7),   # s'acosta i passa, palmeres
 (B/'IMG_4227.mov', 1.05, 0.75),   # passa lluny amb el mar
 (C/'IMG_4197.mov', 1.40, 1.8),   # ve de cara (passeig)
 (B/'IMG_4219.mov', 2.50, 1.4),   # peus de costat
 (B/'IMG_4224.mov', 3.55, 0.95),   # arriba a prop
 (B/'IMG_4222.mov', 3.80, 2.8),   # s'allunya (tanca el bucle)
]
VF = "scale=1080:1920:flags=lanczos,setsar=1,fps=30,eq=contrast=1.04:saturation=1.06,format=yuv420p"
parts = []
for i, (src, s, d) in enumerate(SEQ):
    out = W / f'p{i}.mp4'; parts.append(out)
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(s),'-t',str(d),'-i',str(src),'-f','lavfi','-t',str(d),'-i','anullsrc=r=48000:cl=stereo',
        '-filter_complex', f"[0:v]{VF}[v];[0:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.04,afade=t=out:st={d-0.05}:d=0.05[a]",
        '-map','[v]','-map','[a]','-t',str(d),'-c:v','libx264','-preset','veryfast','-crf','18','-c:a','aac','-b:a','192k',str(out)], check=True)
(W/'list.txt').write_text(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','0','-i',str(W/'list.txt'),
    '-af','loudnorm=I=-20:TP=-2:LRA=11','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','aac','-b:a','192k','-movflags','+faststart',
    str(pathlib.Path(__file__).parent/'reel_pla_atac.mp4')], check=True)
print(sum(d for _,_,d in SEQ))
