import asyncio
from playwright.async_api import async_playwright
from icons import ICONS
F='<link href="https://fonts.googleapis.com/css2?family=Inter:wght@800;900&display=swap" rel="stylesheet">'
BASE=F+'<style>body{margin:0;width:1080px;height:1920px;font-family:Inter,sans-serif;overflow:hidden}</style>'
CARD=BASE+'<style>body{background:#D4FF3F}.t{position:absolute;left:60px;right:60px;top:430px;text-align:center;color:#0B0F12}h2{font-size:66px;font-weight:900;margin:0;letter-spacing:-1px}h1{font-size:150px;font-weight:900;margin:0;line-height:.95;letter-spacing:-5px}</style>'
CARDS={'dolor':('POR DE','FER-TE MAL'),'comencar':('NO SAPS','PER ON COMENÇAR'),'temps':('NO TENS','TEMPS'),'dies':('3 DIES','PER SETMANA'),'forca':('I','FORÇA'),'cta':('COMENTA','PLA PERSONAL')}
OV=BASE+'<style>body{background:transparent}.o{position:absolute;left:50px;right:50px;text-align:center;font-weight:900;color:#D4FF3F;letter-spacing:-4px;line-height:.92;text-shadow:0 6px 24px rgba(0,0,0,.65),0 2px 4px rgba(0,0,0,.8)}.o small{display:block;font-size:64px;letter-spacing:-1px;color:#fff}.g{position:absolute;left:0;right:0;bottom:0;height:1000px;background:linear-gradient(to top,rgba(11,15,18,.75),rgba(11,15,18,0))}.top{position:absolute;left:60px;right:60px;top:250px;text-align:center}.pill{display:inline-block;background:#D4FF3F;color:#0B0F12;font-weight:900;font-size:84px;letter-spacing:-2px;padding:14px 34px;border-radius:24px;line-height:1.05}</style>'
OVS={'b_caminar':'<div class=g></div><div class=o style="top:1180px;font-size:140px">CAMINAR<small>i córrer</small></div>',
     'b_fisio':'<div class=g></div><div class=o style="top:1220px;font-size:118px">FISIOTERAPEUTA</div>',
     'b_trail':'<div class=g></div><div class=o style="top:1180px;font-size:132px">CORREDOR<small>de muntanya</small></div>',
     'hook':'<div class=top><span class=pill>VOLS COMENÇAR<br>A CÓRRER?</span></div>'}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1920})
        for k,(a,c) in CARDS.items():
            await pg.set_content(CARD+f'<div class=t><h2>{a}</h2><h1>{c}</h1></div>');await pg.wait_for_timeout(900)
            await pg.screenshot(path=f'w/card_{k}.png')
            await pg.set_content(BASE+'<style>body{background:transparent;width:560px;height:560px}</style>'+ICONS[k]);await pg.set_viewport_size({'width':560,'height':560});await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'w/icon_{k}.png',omit_background=True);await pg.set_viewport_size({'width':1080,'height':1920})
        for k,h in OVS.items():
            await pg.set_content(OV+h);await pg.wait_for_timeout(900);await pg.screenshot(path=f'w/ov_{k}.png',omit_background=True)
        await b.close()
asyncio.run(main())
