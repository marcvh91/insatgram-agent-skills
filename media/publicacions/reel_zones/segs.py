# Detecta trams de veu (finestres de 50 ms) i retorna intervals a conservar (talla silencis > 0.35 s)
import subprocess, numpy as np
def speech(f, pad=0.10, gap=0.35):
    raw = subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-af','highpass=f=200,lowpass=f=3500','-f','s16le','-'],capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(float); w = 800
    db = 20*np.log10(np.array([np.sqrt(np.mean(a[i*w:(i+1)*w]**2)) for i in range(len(a)//w)])+1)
    db = np.convolve(db, np.ones(3)/3, 'same')
    fl, sp = np.percentile(db, 10), np.percentile(db, 90); th = fl + (sp-fl)*0.40
    on = db > th; iv = []; i = 0
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j]: j += 1
            iv.append([i*0.05, j*0.05]); i = j
        else: i += 1
    iv = [x for x in iv if x[1]-x[0] >= 0.1]
    m = [iv[0]]
    for s, e in iv[1:]:
        if s - m[-1][1] < gap: m[-1][1] = e
        else: m.append([s, e])
    return [[max(0, s-pad), e+pad] for s, e in m]
if __name__ == '__main__':
    import sys
    for f in sys.argv[1:]: print(f, [[round(s,2), round(e,2)] for s, e in speech(f)])
