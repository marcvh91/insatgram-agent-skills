import json, subprocess, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
SR = 48000; FPS = 30
edl = json.load(open('edl.json'))
parts = []
for j, s in enumerate(edl):
    a = s['a']; n = s['n']
    contig_prev = j > 0 and edl[j-1]['c'] == s['c'] and abs(edl[j-1]['b'] - s['a']) < 0.02
    contig_next = j < len(edl)-1 and edl[j+1]['c'] == s['c'] and abs(edl[j+1]['a'] - s['b']) < 0.02
    # read exact sample range
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', f"{s['a']:.4f}", '-i', f"px/{s['c']}.mp4", '-t', f"{n / FPS:.4f}",
                                   '-vn', '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'])
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    L = int(round(n / FPS * SR))
    x = np.pad(x, (0, max(0, L - len(x))))[:L]
    f = int(0.008 * SR); r = np.linspace(0, 1, f)
    if not contig_prev: x[:f] *= r
    if not contig_next: x[-f:] *= r[::-1]
    parts.append(x)
voice = np.concatenate(parts)
# gentle voice EQ: high-pass 90 Hz
voice = sosfilt(butter(2, 90, 'hp', fs=SR, output='sos'), voice)

def whoosh(dur=0.42, up=True, seed=0):
    rng = np.random.default_rng(seed); n = int(dur * SR)
    noise = rng.standard_normal(n)
    out = np.zeros(n); seg = 512
    for i in range(0, n, seg):
        t = i / n
        fc = 300 + (5000 if up else 3000) * (t if up else (1 - t)) ** 1.5 + 200
        sos = butter(2, [max(80, fc * 0.6), min(SR / 2 - 100, fc * 1.6)], 'bp', fs=SR, output='sos')
        out[i:i + seg] = sosfilt(sos, noise[i:i + seg])
    env = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    return out * env / (np.abs(out).max() + 1e-9)

def pop(dur=0.09):
    n = int(dur * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (900 - 500 * t / dur) * t) * np.exp(-t * 45)

fx = np.zeros_like(voice)
def add(sig, center_s, gain):
    i0 = int(center_s * SR - len(sig) / 2)
    i0 = max(0, i0); i1 = min(len(fx), i0 + len(sig))
    fx[i0:i1] += sig[:i1 - i0] * gain

# shoe catch at the hook + pops on step badges
add(pop(0.12), 0.11, 0.22)
for i in [11, 12, 16]:
    add(pop(), edl[i]['o'] / FPS + 0.05, 0.18)
mix = voice + fx
wavfile.write('mix_raw.wav', SR, (np.clip(mix, -1, 1) * 32767).astype(np.int16))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.0:LRA=9', '-ar', '48000', 'mix.wav'], check=True)
print('audio', len(mix) / SR, 's')
