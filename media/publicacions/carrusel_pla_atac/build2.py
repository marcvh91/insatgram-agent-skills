import asyncio, base64, pathlib
from playwright.async_api import async_playwright
R = pathlib.Path('/home/claude/r3d/pla'); O = pathlib.Path('out'); O.mkdir(exist_ok=True)
def b64(p): return 'data:image/png;base64,' + base64.b64encode(open(p,'rb').read()).decode()
CSS = '''<link href="https://fonts.googleapis.com/css2?family=Inter:wght@600;800;900&display=swap" rel="stylesheet"><style>
*{box-sizing:border-box}body{margin:0;width:1080px;height:1350px;font-family:Inter,sans-serif;color:#fff;background:#0B0F12;position:relative;overflow:hidden}
.im{position:absolute;left:0;bottom:0;width:1080px;height:1080px;background-size:cover}
.fade{position:absolute;left:0;right:0;top:270px;height:260px;background:linear-gradient(#0B0F12,rgba(11,15,18,0))}
.box{position:absolute;left:84px;right:84px;top:92px}
.pill{display:inline-block;background:#D4FF3F;color:#0B0F12;font-weight:900;font-size:30px;letter-spacing:1px;padding:8px 20px;border-radius:40px}
h1{font-weight:900;font-size:86px;line-height:1.02;margin:22px 0 0;letter-spacing:-1.5px;text-wrap:balance} h1 span{color:#D4FF3F}
.pg{position:absolute;right:84px;bottom:52px;font-size:24px;color:#9aa8b2;font-weight:600;letter-spacing:2px}
.leg{position:absolute;left:84px;bottom:52px;font-size:28px;font-weight:800;color:#c9d2d8}.leg i{display:inline-block;width:26px;height:26px;border-radius:6px;vertical-align:-4px;margin:0 10px 0 0}
</style>'''
def sl(n, img, pill, title, extra=''):
    return f'{CSS}<div class="im" style="background-image:url({b64(R/img)})"></div><div class="fade"></div><div class="box"><span class="pill">{pill}</span><h1>{title}</h1></div><div class="pg">{n}/8</div>{extra}'
SL = [
 sl(1,'cover.png','CÓRRER AMB CAP','PLA D\'ATAC: <span>començar a córrer des de zero</span>'),
 sl(2,'cor.png','ABANS DE COMENÇAR','Revisa <span>el cor</span>'),
 sl(3,'caminacorre.png','PAS 1','Comença <span>caminant i corrent</span>'),
 sl(4,'setmanes.png','PAS 2','Dona-li <span style="white-space:nowrap">9–12 setmanes</span>'),
 sl(5,'dies.png','PAS 3','<span>3 × 30 min</span> per setmana'),
 sl(6,'ajusta.png','EXEMPLE ORIENTATIU','Ajusta-ho <span>a tu</span>','<div class="leg"><i style="background:#D4FF3F"></i>córrer &nbsp;&nbsp;<i style="background:#4A565E"></i>caminar</div>'),
 sl(7,'forca.png','PAS 4','Afegeix <span>força guiada</span>'),
]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1350})
        for i, h in enumerate(SL, 1):
            await pg.set_content(h); await pg.wait_for_timeout(1200)
            await pg.screenshot(path=str(O/f'pla_atac_{i}.jpg'), type='jpeg', quality=93)
        await b.close()
asyncio.run(main())
