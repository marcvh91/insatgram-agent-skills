import pathlib
from playwright.sync_api import sync_playwright
D = pathlib.Path(__file__).parent
html = f'''<html><head><meta charset=utf-8><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@800;900&display=swap"></head>
<body style="margin:0"><div style="width:1080px;height:1920px;position:relative;background:url({(D/'cover_frame.jpg').as_uri()}) center/cover;font-family:Inter,sans-serif">
<div style="position:absolute;left:0;right:0;top:0;height:720px;background:linear-gradient(180deg,rgba(11,15,18,.92) 0%,rgba(11,15,18,.8) 58%,rgba(11,15,18,0) 100%)"></div>
<div style="position:absolute;top:285px;left:60px;right:60px;text-align:center;font-weight:900;font-size:96px;line-height:.98;letter-spacing:-3px;text-transform:uppercase;color:#fff">Pla d'atac<br>per córrer</div>
<div style="position:absolute;top:500px;left:60px;right:60px;text-align:center;font-weight:800;font-size:46px;color:#D4FF3F;letter-spacing:-1px">amb seguiment setmanal</div>
</div></body></html>'''
(D/'_c.html').write_text(html)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width':1080,'height':1920}); pg.goto((D/'_c.html').as_uri()); pg.wait_for_timeout(1200)
    pg.screenshot(path=str(D/'portada.jpg'), type='jpeg', quality=92); b.close()
(D/'_c.html').unlink()
