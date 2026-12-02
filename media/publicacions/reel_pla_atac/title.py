"""Títol fix a dalt del Reel (no tapa: la banda queda per sobre del cap)."""
import pathlib
from playwright.sync_api import sync_playwright
D = pathlib.Path(__file__).parent
def band(extra):
    return f'''<html><head><meta charset=utf-8><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@800;900&display=swap"></head>
<body style="margin:0;background:transparent"><div style="width:1080px;height:1920px;position:relative;font-family:Inter,sans-serif">
<div style="position:absolute;left:0;right:0;top:0;height:600px;background:linear-gradient(180deg,rgba(11,15,18,.88) 0%,rgba(11,15,18,.7) 55%,rgba(11,15,18,0) 100%)"></div>
<div style="position:absolute;top:165px;left:60px;right:60px;text-align:center;font-weight:900;font-size:84px;line-height:.98;letter-spacing:-3px;text-transform:uppercase;color:#fff">Pla d'atac<br>per córrer</div>
<div style="position:absolute;top:338px;left:60px;right:60px;text-align:center;font-weight:800;font-size:44px;color:#D4FF3F;letter-spacing:-1px">amb seguiment setmanal</div>
{extra}</div></body></html>'''
PILL = '<div style="position:absolute;top:405px;left:0;right:0;text-align:center"><span style="display:inline-block;background:#D4FF3F;color:#0B0F12;font-weight:900;font-size:38px;padding:10px 26px;border-radius:999px">Tota la info al peu 👇</span></div>'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width':1080,'height':1920})
    for name, extra in (("t_titol", ""), ("t_peu", PILL)):
        (D/'_t.html').write_text(band(extra)); pg.goto((D/'_t.html').as_uri()); pg.wait_for_timeout(1000)
        pg.screenshot(path=str(D/f'{name}.png'), omit_background=True)
    b.close()
(D/'_t.html').unlink()
