# Reel «Les zones: què és suau?» · dj 7/01 10:00 · rodatge 14/12 (passeig, selfie)
import asyncio, subprocess, pathlib, re
from playwright.async_api import async_playwright
RAW = pathlib.Path('/home/claude/rawzones'); W = pathlib.Path('w'); W.mkdir(exist_ok=True)
FPS = 30
def run(c): subprocess.run(c, check=True)

# ---- overlays (part de dalt, no tapen la cara)
CSS = '''<style>@font-face{font-family:I;src:local("Inter Black"),local("Inter")}
body{margin:0;width:1080px;height:1920px;background:transparent;font-family:Inter,sans-serif;color:#fff}
.g{position:absolute;left:0;right:0;top:0;height:640px;background:linear-gradient(to bottom,rgba(11,15,18,.8),rgba(11,15,18,.45) 65%,rgba(11,15,18,0))}
.t{position:absolute;left:70px;right:70px;top:150px;text-align:center}
h1{font-weight:900;font-size:118px;line-height:1;margin:0;letter-spacing:-2px;text-transform:uppercase} h1 span{color:#D4FF3F}
.k{display:inline-block;background:#D4FF3F;color:#0B0F12;font-weight:900;font-size:64px;border-radius:18px;padding:8px 26px;text-transform:uppercase}
.bars{position:absolute;left:90px;right:90px;top:1270px;display:flex;flex-direction:column;gap:14px}
.b{display:flex;justify-content:space-between;align-items:center;border-radius:18px;padding:16px 28px;font-weight:900;font-size:58px;background:rgba(21,27,32,.85);color:#5d6a73;border:3px solid #25303A}
.b small{font-size:36px;font-weight:700}
.b.on{background:#D4FF3F;color:#0B0F12;border-color:#D4FF3F}
.b.was{color:#F3F6F7;border-color:#D4FF3F}
.l{font-weight:800;font-size:30px;color:#D4FF3F;text-align:center;letter-spacing:.08em;text-transform:uppercase;margin:-4px 0}
</style>'''
def bars(n):
    rows = [('INTENS', 'sèries'), ('MODERAT', 'mitja · marató'), ('SUAU', 'la base')]
    out = []
    for i, (a, b) in enumerate(rows):
        idx = 3 - i  # SUAU=1, MODERAT=2, INTENS=3
        cls = 'on' if idx == n else ('was' if idx < n else '')
        out.append(f'<div class="b {cls}">{a}<small>{b}</small></div>')
        if i == 0: out.append('<div class="l">— 2n llindar —</div>')
        if i == 1: out.append('<div class="l">— 1r llindar —</div>')
    return '<div class="g" style="top:auto;bottom:0;height:900px;background:linear-gradient(to top,rgba(11,15,18,.85),rgba(11,15,18,.5) 60%,rgba(11,15,18,0))"></div><div class="bars">' + ''.join(out) + '</div>'
OV = {
    'hook': '<div class="g"></div><div class="t"><h1>Què és<br><span>suau?</span></h1></div>',
    'zones': '<div class="g"></div><div class="t"><h1><span>5</span> zones<br>o <span>3</span>?</h1></div>',
    'z1': bars(1), 'z2': bars(2), 'z3': bars(3),
    'parla': '<div class="g"></div><div class="t"><span class="k">Test de la parla</span></div>',
    'pct': '<div class="g"></div><div class="t"><h1><span>70–80 %</span><br>suau</h1></div>',
    'cta': '<div class="g" style="height:900px"></div><div class="t" style="top:200px"><h1 style="font-size:92px">Quina part del teu entrenament és <span>suau?</span> 👇</h1></div>',
}
async def _gen():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        for k, h in OV.items():
            await pg.set_content(CSS + h); await pg.wait_for_timeout(300)
            await pg.screenshot(path=str(W / f'ov_{k}.png'), omit_background=True)
        await b.close()
asyncio.run(_gen())

# ---- plans: (clip, [(in, out, overlay, text del tros)])
# Text exacte del guió, repartit pels trams de veu detectats (segs.py)
PLANS = [
 ('IMG_4567.mp4', [(0.50, 2.70, 'hook', 'Els *corredors més ràpids*'), (2.85, 4.85, 'hook', 'fan més quilòmetres *suaus*.'),
                   (5.35, 5.95, 'hook', 'Però què és'), (6.15, 6.85, 'hook', '*suau*'), (7.15, 8.60, 'hook', 'per a *tu*?')]),
 ('IMG_4569.mov', [(0.70, 2.95, 'zones', 'El rellotge té *5 zones*,'), (3.20, 6.25, 'zones', 'però la ciència en fa servir *3*,'),
                   (6.70, 9.00, 'zones', 'separades pels teus *dos llindars*.')]),
 ('IMG_4572.mp4', [(0.60, 4.85, 'z1', 'Per sota del primer llindar, *suau*: la base.'), (5.35, 8.20, 'z2', 'Entre els dos, *moderat*:'),
                   (8.45, 11.90, 'z2', 'el ritme de mitja o de marató.'), (12.35, 16.85, 'z3', 'Per sobre del segon, *intens*: les sèries.')]),
 ('IMG_4573.mov', [(0.70, 3.50, 'parla', 'Vas *suau* si pots dir *frases senceres*,'), (3.60, 4.45, 'parla', 'com ara.')]),
 ('IMG_4576.mp4', [(0.85, 3.65, 'pct', 'Fes-ne la *majoria suau*,'), (4.00, 5.35, 'pct', 'una part *moderada*'), (5.55, 6.65, 'pct', 'i poca *intensa*.'),
                   (7.20, 10.70, 'pct', 'La proporció exacta depèn de *tu* i del teu objectiu.')]),
]
END = ('IMG_4577.mov', 1.5, 4.8)  # tu passant corrent + CTA

V = f'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps={FPS}'
pieces, auds, subs, t = [], [], [], 0.0
def syl(s): return max(1, len(re.findall(r'[aeiouàèéíòóúïü]+', s.lower().replace('*', ''))))
for clip, cuts in PLANS:
    for (a, b, ov, txt) in cuts:
        d = b - a; out = W / f'p{len(pieces):02d}.mp4'
        run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-t', f'{d:.3f}', '-i', str(RAW / clip), '-i', str(W / f'ov_{ov}.png'),
             '-filter_complex', f'[0:v]{V}[v];[v][1:v]overlay=0:0,format=yuv420p[o];[0:a]aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.03,afade=t=out:st={d-0.04:.3f}:d=0.04[a]',
             '-map', '[o]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-c:a', 'pcm_s16le', '-t', f'{d:.3f}', str(out.with_suffix('.mkv'))])
        pieces.append(out.with_suffix('.mkv'))
        # subtítols: trossos de ~3 paraules, temps proporcional a les síl·labes, dins del tram (sense els 0,1 s de marge)
        words = txt.split(); ch = []; cur = []
        for w_ in words:
            cur.append(w_)
            if len(' '.join(cur).replace('*', '')) >= 14 or w_.endswith((',', ':', '.', '?')): ch.append(' '.join(cur)); cur = []
        if cur: ch.append(' '.join(cur))
        while len(ch) > 1 and len(ch[-1].replace('*', '')) < 8: ch[-2:] = [ch[-2] + ' ' + ch[-1]]
        s0, s1 = t + 0.08, t + d - 0.05; tot = sum(syl(c) for c in ch); x = s0
        for c in ch:
            dd = (s1 - s0) * syl(c) / tot; subs.append((x, x + dd, c, ov.startswith('z'))); x += dd
        t += d
ea, eb = END[1], END[2]; d = eb - ea
run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ea), '-t', str(d), '-i', str(RAW / END[0]), '-i', str(W / 'ov_cta.png'),
     '-filter_complex', f'[0:v]{V}[v];[v][1:v]overlay=0:0,format=yuv420p[o];[0:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=0.35,afade=t=out:st={d-0.5}:d=0.5[a]',
     '-map', '[o]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-c:a', 'pcm_s16le', '-t', str(d), str(W / 'pend.mkv')])
pieces.append(W / 'pend.mkv'); TOT = t + d

lst = W / 'list.txt'; lst.write_text(''.join(f"file '{p.resolve()}'\n" for p in pieces))
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', str(W / 'cat.mkv')])

def ts(x): return f'{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}'
HL, WH = '{\\c&H3FFFD4&}', '{\\c&HFFFFFF&}'
def hl(s):
    while '*' in s: s = s.replace('*', HL, 1).replace('*', WH, 1)
    return s
# una paraula marcada que creua trossos: tanca/obre el color a cada tros
fixed, open_ = [], False
for s, e, c, low in subs:
    c2 = (('*' if open_ else '') + c); n = c2.count('*')
    if n % 2: c2 += '*'; open_ = True
    else: open_ = False
    fixed.append((s, e, c2, low))
hdr = '''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,Inter Black,92,&H00FFFFFF,&H00FFFFFF,&H00120F0B,&H80000000,-1,0,0,0,100,100,-1,0,1,6,3,2,70,70,330,1
Style: U,Inter Black,92,&H00FFFFFF,&H00FFFFFF,&H00120F0B,&H80000000,-1,0,0,0,100,100,-1,0,1,6,3,2,70,70,700,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
body = ''.join(f'Dialogue: 0,{ts(s)},{ts(e)},{"U" if low else "S"},,0,0,0,,{{\\fscx85\\fscy85\\t(0,90,\\fscx100\\fscy100)}}{hl(c)}\n' for s, e, c, low in fixed)
(W / 'subs.ass').write_text(hdr + body)
run(['ffmpeg', '-v', 'error', '-y', '-i', str(W / 'cat.mkv'), '-vf', f"ass={W / 'subs.ass'}",
     '-af', 'highpass=f=90,afftdn=nf=-25,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000',
     '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', 'reel_zones.mp4'])
# portada (la que ha fet Marc) a 1080×1920
run(['ffmpeg', '-v', 'error', '-y', '-i', str(RAW / 'portada.png'), '-vf', 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920', '-q:v', '2', 'portada_zones.jpg'])
print('TOT', round(TOT, 2))
