import asyncio, base64, pathlib
from playwright.async_api import async_playwright
S = pathlib.Path('src'); O = pathlib.Path('out'); O.mkdir(exist_ok=True)
def b64(p): return 'data:image/%s;base64,' % ('png' if str(p).endswith('png') else 'jpeg') + base64.b64encode(open(p,'rb').read()).decode()
CSS = '''<link href="https://fonts.googleapis.com/css2?family=Inter:wght@500;600;800;900&display=swap" rel="stylesheet"><style>
*{box-sizing:border-box}body{margin:0;width:1080px;height:1350px;font-family:Inter,sans-serif;color:#fff;background:#0B0F12;position:relative;overflow:hidden}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.gb{position:absolute;left:0;right:0;bottom:0;height:820px;background:linear-gradient(to top,rgba(11,15,18,.96) 0%,rgba(11,15,18,.85) 45%,rgba(11,15,18,0))}
.gt{position:absolute;left:0;right:0;top:0;height:760px;background:linear-gradient(to bottom,rgba(11,15,18,.95) 0%,rgba(11,15,18,.8) 45%,rgba(11,15,18,0))}
.box{position:absolute;left:84px;right:84px}
.pill{display:inline-block;background:#D4FF3F;color:#0B0F12;font-weight:900;font-size:30px;letter-spacing:1px;padding:8px 20px;border-radius:40px}
h1{font-weight:900;font-size:84px;line-height:1.02;margin:22px 0 0;letter-spacing:-1px} h1 span{color:#D4FF3F}
p{font-weight:500;font-size:40px;line-height:1.3;margin:22px 0 0;color:#e8edf0} p b{color:#fff;font-weight:800}
.ref{position:absolute;right:84px;bottom:56px;font-size:24px;color:#9aa8b2;font-weight:600}
.pg{position:absolute;left:84px;bottom:56px;font-size:24px;color:#9aa8b2;font-weight:600;letter-spacing:2px}
table{border-collapse:collapse;width:100%;margin-top:34px;font-size:38px}
td{padding:22px 0;border-bottom:2px solid #25303A} td:first-child{color:#D4FF3F;font-weight:900;width:260px} td:last-child{font-weight:600}
</style>'''
def photo(n, img, pill, title, body, ref, pos='b', extra='', bgs='cover;background-position:center'):
    g = 'gb' if pos == 'b' else 'gt'
    place = 'bottom:120px' if pos == 'b' else 'top:90px'
    return f'''{CSS}<div class="bg" style="background-image:url({b64(S/img)});background-repeat:no-repeat;background-size:{bgs}"></div><div class="{g}"></div>
<div class="box" style="{place}"><span class="pill">{pill}</span><h1>{title}</h1>{f"<p>{body}</p>" if body else ""}{extra}</div>
<div class="pg">{n}/8</div>{f'<div class="ref">{ref}</div>' if ref else ''}'''
SL = [
 photo(1, 'c_1.jpg', 'CÓRRER AMB CAP', 'PLA D\'ATAC:<br><span>com començar a córrer des de zero</span>', 'Llisca i desa\'t el pla →', ''),
 photo(2, 'c_2.jpg', 'ABANS DE COMENÇAR', 'Revisa <span>el cor</span>', 'Més de 35 anys i factors de risc cardiovascular o símptomes? <b>Revisió mèdica</b> abans de fer exercici intens.', 'Ref. [1]'),
 photo(3, 'c_3.jpg', 'PAS 1', 'Comença <span>caminant i corrent</span>', 'Qui comença es lesiona més que qui ja té experiència. No vulguis córrer seguit des del primer dia.', 'Ref. [2]'),
 photo(4, 'c_4.jpg', 'PAS 2', 'Dona-li <span>9–12 setmanes</span>', 'És el que duren els programes per començar. El cos s\'adapta més a poc a poc que les ganes.', 'Ref. [3][4]'),
 photo(5, 'c_5.jpg', 'PAS 3', '<span>3 × 30 min</span> per setmana', 'Alternant caminar i córrer, i cada setmana <b>una mica més de córrer</b>.', 'Ref. [4]', pos='t'),
 f'''{CSS}<div class="box" style="top:110px"><span class="pill">EXEMPLE ORIENTATIU</span><h1>Ajusta-ho <span>a tu</span></h1>
<table><tr><td>Setm. 1–3</td><td>1' córrer · 2' caminar × 8</td></tr><tr><td>Setm. 4–6</td><td>3' córrer · 1' caminar × 6</td></tr>
<tr><td>Setm. 7–9</td><td>8' córrer · 1' caminar × 3</td></tr><tr><td>Setm. 10–12</td><td>20–30' seguits</td></tr></table>
<p style="font-size:36px">No hi ha cap progressió perfecta demostrada. Si un dia et fa mal o vas molt cansat, <b>repeteix la setmana</b>.</p></div>
<div class="pg">6/8</div><div class="ref">Ref. [5]</div>''',
 photo(7, 'c_7.png', 'PAS 4', 'Afegeix <span>força guiada</span>', 'Un programa de força de maluc i core <b>guiat</b> va reduir un <b>39 %</b> les lesions per sobrecàrrega en corredors que començaven.', 'Ref. [6]', bgs='1080px auto;background-position:center -60px'),
 photo(8, 'c_8.jpg', 'CÓRRER AMB CAP', 'Els 4 errors <span>ja els coneixes.</span>', 'Vols fer-ho <b>amb seguiment</b>? El dimarts 29 t\'explico com.<br>💾 Desa\'t el carrusel.', ''),
]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1350})
        for i, h in enumerate(SL, 1):
            await pg.set_content(h); await pg.wait_for_timeout(1200)
            await pg.screenshot(path=str(O/f'pla_atac_{i}.jpg'), type='jpeg', quality=93)
        await b.close()
asyncio.run(main())
