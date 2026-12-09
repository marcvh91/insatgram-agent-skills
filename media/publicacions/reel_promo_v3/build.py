import subprocess, pathlib
W = pathlib.Path('w'); RAW = pathlib.Path('raw'); B8 = pathlib.Path('/home/claude/raw812')
FOT = pathlib.Path('/home/claude/insatgram-agent-skills/media/fotos_standard')
FPS = 30
def run(c): subprocess.run(c, check=True)
def nf(d): return round(d * FPS)
pieces = []
def piece(name, inputs, fc, d):
    out = W / f'p_{len(pieces):02d}_{name}.mp4'
    run(['ffmpeg', '-v', 'error', '-y'] + inputs + ['-filter_complex', fc, '-map', '[o]', '-an', '-frames:v', str(nf(d)),
         '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', str(FPS), str(out)])
    pieces.append(out)
def face(src, ss, d, z=1.0, ov=None):
    vf = f'scale={int(1080*z)}:{int(1920*z)},crop=1080:1920:(iw-1080)/2:(ih-1920)*0.3,setsar=1,fps={FPS}'
    ins = ['-ss', f'{ss:.3f}', '-i', str(src)] + (['-i', str(W / f'ov_{ov}.png')] if ov else [])
    fc = f'[0:v]{vf}[v];' + ('[v][1:v]overlay=0:0[o]' if ov else '[v]null[o]')
    piece('face', ins, fc, d)
def still(src, t, d, ov):
    img = W / 'still.png'; run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', str(src), '-frames:v', '1', '-vf', 'scale=1080:1920', str(img)])
    piece('still', ['-loop', '1', '-i', str(img), '-i', str(W / f'ov_{ov}.png')], f'[0:v]fps={FPS},setsar=1[v];[v][1:v]overlay=0:0,format=yuv420p[o]', d)
def card(k, d):
    fc = (f"[0:v]scale=1080:1920,fps={FPS},scale=w='1080*(1+0.03*t/{d})':h=-2:eval=frame,crop=1080:1920[b];"
          f"[1:v]scale=w='560*min(1,0.5+0.5*t/0.2)':h=-1:eval=frame[i];[b][i]overlay=x=(W-w)/2:y=860+(560-h)/2:eval=frame,format=yuv420p[o]")
    piece('card_' + k, ['-loop', '1', '-t', str(d + .1), '-i', str(W / f'card_{k}.png'), '-loop', '1', '-t', str(d + .1), '-i', str(W / f'icon_{k}.png')], fc, d)
def broll(src, ss, d, ov):
    fc = f'[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps={FPS}[v];[v][1:v]overlay=0:0[o]'
    piece('broll', ['-ss', str(ss), '-i', str(src), '-i', str(W / f'ov_{ov}.png')], fc, d)
def photo(img, d, ov, y0=0.5):
    n = nf(d)
    fc = (f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920:(iw-1080)/2:(ih-1920)*{y0},scale=2160:3840,"
          f"zoompan=z='1+0.08*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s=1080x1920:fps={FPS}[v];[v][1:v]overlay=0:0,format=yuv420p[o]")
    piece('photo', ['-loop', '1', '-i', str(img), '-i', str(W / f'ov_{ov}.png')], fc, d)

# ---- clips (in, durada)
C = dict(A=('IMG_4473', 1.05, 2.70), B=('IMG_4475', 0.85, 3.85), C=('IMG_4476', 0.55, 3.80), D=('IMG_4481', 0.75, 8.10),
         E=('IMG_4490', 0.80, 3.70), F=('IMG_4486', 0.60, 4.40))
src = lambda k: RAW / f'{C[k][0]}.mov'
a, d = C['A'][1], C['A'][2]; still(src('A'), 0.433, 0.35, 'hook'); face(src('A'), a + 0.35, d - 0.35, 1.0, 'hook')
b = C['B'][1]; card('dolor', 1.30); card('comencar', 1.44); card('temps', 3.85 - 2.74)
c = C['C'][1]; face(src('C'), c, 3.80, 1.12)
dd = C['D'][1]; face(src('D'), dd, 0.94, 1.0); broll(B8 / 'IMG_4457.mov', 1.35, 2.55 - 0.94, 'b_caminar')
card('dies', 4.96 - 2.55); card('forca', 5.85 - 4.96); face(src('D'), dd + 5.85, 8.10 - 5.85, 1.12)
e = C['E'][1]; face(src('E'), e, 0.94, 1.0); photo(FOT / 'pro_camilla_bracos_creuats_vertical.jpg', 1.00, 'b_fisio', 0.3)
photo(FOT / 'trail_utmb_vallaran_2026_vertical.jpg', 3.70 - 1.94, 'b_trail', 0.25)
f = C['F'][1]; face(src('F'), f, 4.40, 1.08)
card('cta', 1.6)

lst = W / 'list.txt'; lst.write_text(''.join(f"file '{p.resolve()}'\n" for p in pieces))
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', str(W / 'video.mp4')])

# ---- àudio
ins, fcs = [], []
for i, k in enumerate('ABCDEF'):
    n, s0, dur = C[k]; ins += ['-i', str(RAW / f'{n}.mov')]
    fcs.append(f'[{i}:a]atrim={s0}:{s0+dur},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.02,afade=t=out:st={dur-0.03}:d=0.03[a{i}]')
fcs.append('anullsrc=r=48000:cl=stereo,atrim=0:1.6[a6]')
T0 = {}; t = 0
for k in 'ABCDEF': T0[k] = t; t += C[k][2]
T0['G'] = t; TOT = t + 1.6
fcs.append(''.join(f'[a{i}]' for i in range(7)) + 'concat=n=7:v=0:a=1,highpass=f=90,afftdn=nf=-25,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000[voice]')
wh = [T0['B'], T0['B'] + 1.30, T0['B'] + 2.74, T0['D'] + 0.94, T0['D'] + 2.55, T0['D'] + 4.96, T0['E'] + 0.94, T0['E'] + 1.94, T0['G']]
for j, w in enumerate(wh):
    fcs.append(f"anoisesrc=d=0.32:c=pink:r=48000:a=0.5,highpass=f=1200,lowpass=f=7000,afade=t=in:d=0.08,afade=t=out:st=0.1:d=0.22,volume=0.22,adelay={int((w-0.08)*1000)}|{int((w-0.08)*1000)},aformat=channel_layouts=stereo[w{j}]")
fcs.append('[voice]' + ''.join(f'[w{j}]' for j in range(len(wh))) + f'amix=inputs={len(wh)+1}:normalize=0:duration=first[out]')
run(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', ';'.join(fcs), '-map', '[out]', '-t', f'{TOT:.3f}', '-c:a', 'aac', '-b:a', '192k', str(W / 'audio.m4a')])

# ---- subtítols (ASS)
def ts(x): h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60; return f'{h}:{m:02d}:{s:05.2f}'
HL = '{\\c&H3FFFD4&}'; WH = '{\\c&HFFFFFF&}'
def chunks(t0, span, parts, tail=0.15):
    s0, s1 = span; tot = sum(len(p.replace('*', '')) for p in parts); t = s0; ev = []
    for p in parts:
        dur = (s1 - s0) * len(p.replace('*', '')) / tot
        txt = p
        while '*' in txt: txt = txt.replace('*', HL, 1).replace('*', WH, 1)
        ev.append((t0 + t, t0 + t + dur, txt)); t += dur
    ev[-1] = (ev[-1][0], ev[-1][1] + tail, ev[-1][2]); return ev
EV = []
EV += chunks(T0['A'], (0.35, 2.45), ['Què et *frena*', 'per començar', 'a córrer?'])
EV += chunks(T0['C'], (0.30, 3.50), ['La majoria', 'de la gent', 'surt *sense pla*…', 'i al cap de', 'poques setmanes', '*ho deixa*.'])
EV += chunks(T0['D'], (0.20, 0.92), ['El que *funciona*:'], 0)
EV += chunks(T0['D'], (5.85, 6.35), ['i algú'])
EV += chunks(T0['D'], (6.55, 7.80), ["que t'ho ajusti", '*cada setmana*.'])
EV += chunks(T0['E'], (0.30, 0.93), ['Sóc el *Marc*,'], 0)
EV += chunks(T0['F'], (0.30, 4.15), ['Et faig', "el *pla d'atac*", 'i el revisem', 'cada setmana.', 'Comenta', '*PLA PERSONAL*'])
hdr = '''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,Inter Black,104,&H00FFFFFF,&H00FFFFFF,&H00120F0B,&H80000000,-1,0,0,0,100,100,-1,0,1,6,3,2,60,60,560,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
body = ''.join(f'Dialogue: 0,{ts(s)},{ts(min(e, nxt))},S,,0,0,0,,{{\\fscx85\\fscy85\\t(0,90,\\fscx100\\fscy100)}}{t}\n'
               for (s, e, t), nxt in zip(EV, [x[0] for x in EV[1:]] + [99]))
(W / 'subs.ass').write_text(hdr + body)
run(['ffmpeg', '-v', 'error', '-y', '-i', str(W / 'video.mp4'), '-i', str(W / 'audio.m4a'), '-vf', f"ass={W/'subs.ass'}",
     '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'copy',
     '-shortest', '-movflags', '+faststart', 'reel_promo_v3.mp4'])
print('TOT', TOT, {k: round(v, 2) for k, v in T0.items()})
