import asyncio
from playwright.async_api import async_playwright
H='''<html><head><link href="https://fonts.googleapis.com/css2?family=Inter:wght@500;800;900&display=swap" rel="stylesheet"><style>
body{margin:0;width:1080px;height:1920px;background:transparent;font-family:Inter,sans-serif}
.g{position:absolute;left:0;right:0;top:960px;height:960px;background:linear-gradient(to bottom,rgba(11,15,18,0) 0%,rgba(11,15,18,.72) 22%,rgba(11,15,18,.80) 100%)}
.t{position:absolute;left:80px;right:80px;top:1060px;color:#fff}
.p{display:inline-block;background:#D4FF3F;color:#0B0F12;font-weight:800;font-size:34px;padding:10px 22px;border-radius:40px;letter-spacing:1px}
h1{font-weight:900;font-size:68px;line-height:1.02;margin:26px 0 0}
h1 span{color:#D4FF3F}
p{font-weight:500;font-size:42px;line-height:1.25;margin:22px 0 0;color:#e8ecef}
</style></head><body><div class="g"></div><div class="t">
<div class="p">ENTRENAMENT EN Z2</div>
<h1>Em trobo una<br>pujada dura…<br><span>jo camino.</span></h1>
<p>I tu? Mantens les pulsacions baixes i camines… o se t'escapen?</p>
</div></body></html>'''
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
    await pg.set_content(H); await pg.wait_for_timeout(1500)
    await pg.screenshot(path='ov.png',omit_background=True); await b.close()
asyncio.run(m())
