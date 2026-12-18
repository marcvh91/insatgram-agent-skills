import numpy as np, subprocess, wave
import subprocess as sp
N=[int(sp.run(["ffprobe","-v","error","-count_frames","-select_streams","v","-show_entries","stream=nb_read_frames","-of","csv=p=0",f"seg/v{i:02d}.mp4"],capture_output=True,text=True).stdout) for i in range(14)]
SR=48000; out=[]; starts=[]; pos=0
for i,n in enumerate(N):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'seg/a{i:02d}.wav','-f','s16le','-ac','1','-ar','48000','-'],capture_output=True).stdout
    a=np.frombuffer(raw,np.int16).astype(np.float32)
    L=round(n/30*SR); a=a[:L]; a=np.pad(a,(0,L-len(a)))
    f=int(0.012*SR); r=np.linspace(0,1,f); a[:f]*=r; a[-f:]*=r[::-1]
    starts.append(pos); pos+=L; out.append(a)
x=np.concatenate(out)
# pops on badges of seg 12
t=np.arange(int(0.06*SR))/SR; pop=(np.sin(2*np.pi*880*t)*np.exp(-t*60)*0.18*32767).astype(np.float32)
for fr in (48,114,152):
    p=starts[12]+round(fr/30*SR); x[p:p+len(pop)]+=pop
x=np.clip(x,-32767,32767).astype(np.int16)
w=wave.open('voice.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes()); w.close()
print(len(x)/SR)
