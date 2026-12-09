import asyncio, base64
from playwright.async_api import async_playwright
from icons import DEF, ICONS
def svg(b): return f'<svg width="600" height="600" viewBox="0 0 560 560">{DEF}{b}</svg>'
I = dict(ICONS)
I['cor'] = svg('''<g filter="url(#sh)"><defs><radialGradient id="hh" cx="40%" cy="30%" r="75%"><stop offset="0" stop-color="#FF7A6B"/><stop offset=".55" stop-color="#E5383B"/><stop offset="1" stop-color="#9B1B25"/></radialGradient></defs>
<path d="M280 452 C150 360 92 296 92 214 C92 150 140 104 200 104 C236 104 264 122 280 150 C296 122 324 104 360 104 C420 104 468 150 468 214 C468 296 410 360 280 452Z" fill="url(#hh)"/>
<path d="M150 170 C160 140 190 126 214 130" stroke="#FFD4CC" stroke-width="16" fill="none" stroke-linecap="round" opacity=".8"/></g>
<polyline points="40,290 170,290 200,250 225,330 255,180 285,380 312,290 360,290 380,265 400,290 520,290" fill="none" stroke="#D4FF3F" stroke-width="20" stroke-linejoin="round" stroke-linecap="round"/>''')
SHOE = lambda x, y, s, c: f'''<g transform="translate({x} {y}) scale({s})"><path d="M0 60 Q2 18 44 18 L92 22 Q120 26 150 52 Q170 70 152 84 L14 84 Q-4 84 0 66Z" fill="{c}"/><path d="M6 84 L158 84 Q162 98 146 102 L14 102 Q-2 100 6 84Z" fill="#0B0F12" opacity=".55"/><path d="M48 24 L96 28" stroke="#0B0F12" stroke-width="6" opacity=".35"/></g>'''
I['camina'] = svg('<g filter="url(#sh)">' + SHOE(40, 280, 1.45, 'url(#white)') + SHOE(260, 150, 1.45, 'url(#lime)') + '''</g>
<g stroke="#D4FF3F" stroke-width="14" stroke-linecap="round"><path d="M196 196 h46"/><path d="M210 232 h34"/></g>
<path d="M250 360 q50 -40 100 -50" stroke="#9AA8B2" stroke-width="10" fill="none" stroke-dasharray="4 18" stroke-linecap="round"/>''')
I['setmanes'] = svg('''<g filter="url(#sh)"><rect x="110" y="130" width="340" height="320" rx="34" fill="url(#white)"/>
<path d="M110 164 a34 34 0 0 1 34 -34 h272 a34 34 0 0 1 34 34 v46 h-340z" fill="#D4FF3F"/>
<rect x="180" y="100" width="22" height="70" rx="11" fill="#2C3A42"/><rect x="358" y="100" width="22" height="70" rx="11" fill="#2C3A42"/>
<text x="280" y="352" font-family="Inter" font-weight="900" font-size="130" fill="#0B0F12" text-anchor="middle" letter-spacing="-6">9–12</text>
<rect x="150" y="390" width="260" height="22" rx="11" fill="#DCE3E7"/><rect x="150" y="390" width="190" height="22" rx="11" fill="#A9CC1F"/></g>''')
I['crono'] = svg('''<g filter="url(#sh)"><rect x="252" y="96" width="56" height="40" rx="10" fill="#D4FF3F"/><rect x="268" y="126" width="24" height="30" fill="#9AA8B2"/>
<circle cx="280" cy="300" r="150" fill="url(#white)"/><circle cx="280" cy="300" r="124" fill="#F5F7F8" stroke="#0B0F12" stroke-width="8"/>
<path d="M280 300 L280 176 A124 124 0 0 1 280 424 Z" fill="#D4FF3F"/>
<text x="280" y="332" font-family="Inter" font-weight="900" font-size="92" fill="#0B0F12" text-anchor="middle" letter-spacing="-4">30'</text></g>
<circle cx="420" cy="420" r="62" fill="#FF4B3E"/><text x="420" y="442" font-family="Inter" font-weight="900" font-size="58" fill="#fff" text-anchor="middle">×3</text>''')
B = [(1/3,'1–3'),(3/4,'4–6'),(8/9,'7–9'),(1,'10–12')]
bars = ''.join(f'<rect x="{110+i*92}" y="140" width="66" height="{280*(1-f):.0f}" rx="8" fill="#5C6B73"/><rect x="{110+i*92}" y="{140+280*(1-f):.0f}" width="66" height="{280*f:.0f}" rx="8" fill="url(#lime)"/><text x="{143+i*92}" y="460" font-family="Inter" font-weight="900" font-size="30" fill="#fff" text-anchor="middle">{t}</text>' for i,(f,t) in enumerate(B))
I['ajusta'] = svg(f'<g filter="url(#sh)">{bars}</g>')
F = '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@600;800;900&display=swap" rel="stylesheet">'
CSS = F + '''<style>body{margin:0;width:1080px;height:1350px;font-family:Inter,sans-serif;overflow:hidden;position:relative}
.lime{background:#D4FF3F;color:#0B0F12}.t{position:absolute;left:70px;right:70px;top:120px;text-align:center}
.pill{display:inline-block;background:#0B0F12;color:#D4FF3F;font-weight:900;font-size:34px;letter-spacing:1px;padding:10px 26px;border-radius:40px}
h1{font-size:112px;font-weight:900;margin:26px 0 0;line-height:.95;letter-spacing:-4px;text-wrap:balance}
.ic{position:absolute;left:240px;top:620px}
.pg{position:absolute;right:60px;bottom:44px;font-size:26px;font-weight:800;letter-spacing:2px;opacity:.55}
.leg{position:absolute;left:60px;bottom:44px;font-size:28px;font-weight:800}.leg i{display:inline-block;width:26px;height:26px;border-radius:6px;vertical-align:-4px;margin:0 10px 0 0}
.bg{position:absolute;inset:0;background-size:cover;background-position:center 30%}
.gt{position:absolute;left:0;right:0;top:0;height:760px;background:linear-gradient(#0B0F12 0%,rgba(11,15,18,.85) 45%,rgba(11,15,18,0))}
.cv{position:absolute;left:70px;right:70px;top:90px;color:#fff}.cv .pill{background:#D4FF3F;color:#0B0F12}.cv h1{font-size:120px;color:#D4FF3F;text-align:left}.cv h2{font-size:52px;font-weight:900;margin:10px 0 0;line-height:1.02;letter-spacing:-1.5px}
</style>'''
img = 'data:image/png;base64,' + base64.b64encode(open('cover_src.png','rb').read()).decode()
S = {1: f'<div class=bg style="background-image:url({img})"></div><div class=gt></div><div class=cv><span class=pill>CÓRRER AMB CAP</span><h1>PLA D\'ATAC</h1><h2>Com començar a córrer des de zero</h2></div><div class=pg style="color:#fff">1/8 →</div>'}
L = {2:('ABANS DE COMENÇAR','Revisa el cor','cor'),3:('PAS 1','Comença caminant i corrent','camina'),4:('PAS 2','Dona-li <span style="white-space:nowrap">9–12 setmanes</span>','setmanes'),
     5:('PAS 3','3 × 30 min per setmana','crono'),6:('EXEMPLE ORIENTATIU','Ajusta-ho a tu','ajusta'),7:('PAS 4','Afegeix força guiada','forca')}
for n,(p,t,k) in L.items():
    S[n] = f'<div class="t"><span class=pill>{p}</span><h1>{t}</h1></div><div class=ic>{I[k]}</div><div class=pg>{n}/8</div>' + ('<div class=leg><i style="background:#D4FF3F;outline:3px solid #0B0F12"></i>córrer &nbsp; <i style="background:#5C6B73"></i>caminar</div>' if k=='ajusta' else '')
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1350})
        for n, h in S.items():
            await pg.set_content(CSS + f'<body class="{"" if n==1 else "lime"}">{h}</body>'); await pg.wait_for_timeout(1200)
            await pg.screenshot(path=f'car/pla_atac_{n}.jpg', type='jpeg', quality=93)
        await b.close()
import os; os.makedirs('car', exist_ok=True); asyncio.run(main())
