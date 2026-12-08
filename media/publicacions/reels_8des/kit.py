import asyncio, subprocess, pathlib
from playwright.async_api import async_playwright
R = pathlib.Path('/home/claude/raw812'); W = pathlib.Path('work'); W.mkdir(exist_ok=True)
CSS = '''<link href="https://fonts.googleapis.com/css2?family=Inter:wght@500;600;800;900&display=swap" rel="stylesheet"><style>
body{margin:0;width:1080px;height:1920px;background:transparent;font-family:Inter,sans-serif;color:#fff}
.gt{position:absolute;left:0;right:0;top:0;height:760px;background:linear-gradient(to bottom,rgba(11,15,18,.85),rgba(11,15,18,.5) 70%,rgba(11,15,18,0))}
.gb{position:absolute;left:0;right:0;bottom:0;height:900px;background:linear-gradient(to top,rgba(11,15,18,.9),rgba(11,15,18,.65) 60%,rgba(11,15,18,0))}
.t{position:absolute;left:80px;right:80px}
h1{font-weight:900;font-size:100px;line-height:1;margin:0;letter-spacing:-1px} h1 span{color:#D4FF3F}
p{font-weight:800;font-size:64px;line-height:1.1;margin:0} p span{color:#D4FF3F}
.n{display:inline-block;background:#D4FF3F;color:#0B0F12;font-weight:900;font-size:44px;border-radius:14px;padding:4px 18px;margin-bottom:16px}
small{display:block;font-weight:600;font-size:38px;line-height:1.25;color:#e3e8ec;margin-top:18px}
</style>'''
async def _gen(d):
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1920})
        for k, h in d.items():
            await pg.set_content(CSS + h); await pg.wait_for_timeout(900)
            await pg.screenshot(path=str(W/f'ov_{k}.png'), omit_background=True)
        await b.close()
def overlays(d): asyncio.run(_gen(d))
V = 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30'
def seg(name, src, ss, d, ov=None, vf=V, audio=True, vol=1.0):
    out = W/f'{name}.mp4'
    ins = ['-i', str(src)] + (['-i', str(W/f'ov_{ov}.png')] if ov else [])
    vchain = f'[0:v]trim={ss}:{ss+d},setpts=PTS-STARTPTS,{vf}[v]' + (';[v][1:v]overlay=0:0,format=yuv420p[o]' if ov else ';[v]format=yuv420p[o]')
    achain = f';[0:a]atrim={ss}:{ss+d},asetpts=PTS-STARTPTS,volume={vol},aformat=sample_rates=48000:channel_layouts=stereo[a]' if audio else ''
    cmd = ['ffmpeg','-v','error','-y'] + ins
    if not audio: cmd += ['-f','lavfi','-t',str(d),'-i','anullsrc=r=48000:cl=stereo']
    cmd += ['-filter_complex', vchain + achain, '-map','[o]','-map', '[a]' if audio else f'{2 if ov else 1}:a',
            '-c:v','libx264','-preset','veryfast','-crf','18','-c:a','aac','-ar','48000','-t',str(d), str(out)]
    subprocess.run(cmd, check=True); return out
def freeze(name, img, d, ov=None):
    out = W/f'{name}.mp4'
    ins = ['-loop','1','-t',str(d),'-i',str(img)] + (['-i', str(W/f'ov_{ov}.png')] if ov else [])
    fc = '[0:v]scale=1080:1920,fps=30,format=rgba[b]' + (';[b][1:v]overlay=0:0,format=yuv420p[o]' if ov else ';[b]format=yuv420p[o]')
    subprocess.run(['ffmpeg','-v','error','-y'] + ins + ['-f','lavfi','-t',str(d),'-i','anullsrc=r=48000:cl=stereo','-filter_complex',fc,
        '-map','[o]','-map',f'{2 if ov else 1}:a','-c:v','libx264','-preset','veryfast','-crf','18','-c:a','aac','-ar','48000','-t',str(d),str(out)], check=True)
    return out
def grab(src, t, out, vf=V):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(src),'-frames:v','1','-vf',vf.replace(',fps=30',''),str(out)], check=True); return out
def concat(parts, out, loud=True):
    lst = W/f'{pathlib.Path(out).stem}_list.txt'
    lst.write_text(''.join(f"file '{p.resolve()}'\n" for p in parts))
    af = ['-af','loudnorm=I=-16:TP=-1.5'] if loud else []
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(lst)] + af + ['-c:v','libx264','-preset','veryfast','-crf','19',
        '-c:a','aac','-b:a','160k','-movflags','+faststart',str(out)], check=True)
def sheet(video, times, out):
    ims = []
    for i, t in enumerate(times):
        f = W/f'_s{i}.jpg'; subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(video),'-frames:v','1','-vf','scale=216:-2',str(f)], check=True); ims += ['-i', str(f)]
    subprocess.run(['ffmpeg','-v','error','-y'] + ims + ['-filter_complex', f'hstack={len(times)}', str(out)], check=True)
