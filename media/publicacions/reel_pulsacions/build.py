import asyncio, subprocess, pathlib
from playwright.async_api import async_playwright
W = pathlib.Path('work'); W.mkdir(exist_ok=True)
CSS = '''<link href="https://fonts.googleapis.com/css2?family=Inter:wght@500;800;900&display=swap" rel="stylesheet"><style>
body{margin:0;width:1080px;height:1920px;background:transparent;font-family:Inter,sans-serif;color:#fff}
.gt{position:absolute;left:0;right:0;top:0;height:760px;background:linear-gradient(to bottom,rgba(11,15,18,.85),rgba(11,15,18,.55) 70%,rgba(11,15,18,0))}
.gb{position:absolute;left:0;right:0;bottom:0;height:980px;background:linear-gradient(to top,rgba(11,15,18,.85),rgba(11,15,18,.6) 70%,rgba(11,15,18,0))}
.t{position:absolute;left:80px;right:80px}
h1{font-weight:900;font-size:104px;line-height:1;margin:0;letter-spacing:-1px} h1 span{color:#D4FF3F}
p{font-weight:800;font-size:58px;line-height:1.12;margin:0} p span{color:#D4FF3F}
small{display:block;font-weight:500;font-size:36px;color:#cfd6db;margin-top:18px}
</style>'''
OV = {
 'a': '<div class="gt"></div><div class="t" style="top:300px"><h1>CORRES<br><span>A CEGUES?</span></h1></div>',
 'b': '<div class="gt"></div><div class="t" style="top:300px"><p>«220 − edat» pot fallar<br><span>±20 pulsacions</span></p><small>Les zones del rellotge poden no ser les teves [1]</small></div>',
 'c': '<div class="gt"></div><div class="t" style="top:300px"><p>Sense rellotge:<br>si pots parlar sense<br>tallar-te, <span>vas suau</span></p><small>Test de la parla [3]</small></div>',
 'd': '<div class="gb"></div><div class="t" style="top:1180px"><p>Pujada dura?<br><span>Camina.</span></p><small>Així no se t\'escapen les pulsacions</small></div>',
 'e': '<div class="gb"></div><div class="t" style="top:1180px"><p>Comenta <span>ZONES</span> 👇</p><small>i t\'explico com calculo les teves</small></div>',
}
async def gen():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1920})
        for k, h in OV.items():
            await pg.set_content(CSS + h); await pg.wait_for_timeout(900)
            await pg.screenshot(path=str(W/f'ov_{k}.png'), omit_background=True)
        await b.close()
asyncio.run(gen())
B = '/home/claude/broll/'; Z = '/home/claude/media/stories/zona2/IMG_4408.mov'
V = 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30'
SEG = [  # (src, start, dur, overlay, extra filter)
 (B+'IMG_4224.mov', 2.9, 1.3, 'a', V),
 (B+'IMG_4220.mov', 3.9, 2.4, 'b', V),
 (B+'IMG_4222.mov', 3.4, 3.8, 'c', V),
 (Z, 3.0, 5.0, 'd', 'crop=1662:2954:420:400,scale=1080:1920,setsar=1,fps=30'),
]
parts = []
for i, (src, ss, d, ov, vf) in enumerate(SEG):
    out = W/f'p{i}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-i',str(W/f'ov_{ov}.png'),'-filter_complex',
        f'[0:v]trim={ss}:{ss+d},setpts=PTS-STARTPTS,{vf}[v];[v][1:v]overlay=0:0,format=yuv420p[o]',
        '-map','[o]','-an','-c:v','libx264','-preset','veryfast','-crf','18',str(out)], check=True)
    parts.append(out)
# final freeze: last frame of p3 with overlay e, 2.2 s
subprocess.run(['ffmpeg','-v','error','-y','-ss','7.95','-i',Z,'-frames:v','1','-vf','crop=1662:2954:420:400,scale=1080:1920',str(W/'last.png')], check=True)
subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-t','2.2','-i',str(W/'last.png'),'-i',str(W/'ov_e.png'),'-filter_complex',
    '[0:v]fps=30,format=rgba[bg];[bg][1:v]overlay=0:0,format=yuv420p[o]','-map','[o]','-c:v','libx264','-preset','veryfast','-crf','18',str(W/'p4.mp4')], check=True)
parts.append(W/'p4.mp4')
(W/'list.txt').write_text(''.join(f"file '{p.resolve()}'\n" for p in parts))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(W/'list.txt'),'-f','lavfi','-t','17','-i','anullsrc=r=44100:cl=stereo',
    '-shortest','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','aac','-movflags','+faststart','reel_pulsacions.mp4'], check=True)
