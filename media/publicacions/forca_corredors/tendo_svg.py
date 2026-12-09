import random, asyncio
from playwright.async_api import async_playwright
random.seed(7)
def leg(ox, healthy):
    g=[f'<g transform="translate({ox},20)">']
    # silueta de la cama (perfil, mirant a la dreta)
    g.append('<path d="M70,0 C40,70 22,170 30,250 C38,330 62,380 74,430 C78,452 60,470 52,492 C46,512 54,530 76,534 L214,538 C232,538 236,520 222,512 L170,490 C150,478 142,460 142,436 C142,300 150,150 156,0 Z" fill="#EFE0CF" stroke="#FFF6EC" stroke-width="5"/>')
    # ossos: tíbia, calcani i peu
    g.append('<path d="M118,0 L132,420 C134,440 146,452 160,456" fill="none" stroke="#D9C2A6" stroke-width="5" opacity=".9"/>')
    g.append('<path d="M74,470 C66,490 66,512 82,520 L128,518 C138,500 132,478 116,468 Z" fill="#E6D2BA" stroke="#C9AE8E" stroke-width="3"/>')
    for x0 in (132,152,172,192): g.append(f'<path d="M{x0},{486+(x0-132)*.25} L{x0+22},{514+(x0-132)*.1}" stroke="#C9AE8E" stroke-width="3" fill="none"/>')
    # tendó d'Aquil·les
    if healthy:
        top_l,top_r,bot_l,bot_r=54,108,66,88; col='#D4FF3F'; edge='#9CC21A'
    else:
        top_l,top_r,bot_l,bot_r=66,96,70,80; col='#B9C98A'; edge='#7E8B55'
    g.append(f'<path d="M{top_l},290 C{top_l+4},370 {bot_l-2},440 {bot_l},486 L{bot_r},486 C{bot_r+2},430 {top_r-14},360 {top_r},290 Z" fill="{col}" stroke="{edge}" stroke-width="3"/>')
    n=7 if healthy else 6
    for i in range(n):
        t=(i+.5)/n; xt=top_l+(top_r-top_l)*t; xb=bot_l+(bot_r-bot_l)*t
        if healthy:
            g.append(f'<path d="M{xt:.1f},296 C{xt+(xb-xt)*.3:.1f},380 {xb-(xb-xt)*.2:.1f},440 {xb:.1f},482" stroke="#6E8A0E" stroke-width="2.2" fill="none"/>')
        else:
            pts=[(xt,296)]
            for k in range(1,6):
                y=296+k*36; xx=xt+(xb-xt)*k/6+random.uniform(-5,5)
                pts.append((xx,y))
            pts.append((xb+random.uniform(-3,3),482))
            d='M'+' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)
            g.append(f'<path d="{d}" stroke="#55603A" stroke-width="2" fill="none" stroke-linejoin="round"/>')
            # trossos de fibra trencats / creuats
            for _ in range(2):
                y=random.uniform(345,470); x=xt+(xb-xt)*(y-296)/186+random.uniform(-4,4)
                a=random.uniform(-14,14)
                g.append(f'<path d="M{x-5:.1f},{y-a/2:.1f} L{x+5:.1f},{y+a/2:.1f}" stroke="#55603A" stroke-width="1.8"/>')
    # múscul (bessó) amb fibres
    m='M86,28 C34,92 26,232 66,338 C92,312 112,214 112,40 Z'
    g.append(f'<path d="{m}" fill="#8B2324" stroke="#5E1516" stroke-width="3"/>')
    for i in range(7):
        t=i/6; x=46+t*58
        g.append(f'<path d="M{86+t*24:.0f},34 C{x-10:.0f},120 {x-8:.0f},230 {60+t*30:.0f},{330-t*20:.0f}" stroke="#D9706B" stroke-width="2.4" fill="none" opacity=".85"/>')
    g.append('</g>')
    return ''.join(g)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="980" height="1280" viewBox="0 0 490 640">
<defs><radialGradient id="bg" cx="50%" cy="40%" r="75%"><stop offset="0" stop-color="#1A232A"/><stop offset="1" stop-color="#0B0F12"/></radialGradient></defs>
<rect width="490" height="640" fill="url(#bg)"/>
<g transform="translate(0,6) scale(.92)">{leg(8,False)}{leg(270,True)}</g></svg>'''
open('3d/q_aquil_svg.svg','w').write(svg)
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':980,'height':1280})
        await pg.set_content(f'<body style="margin:0">{svg}</body>');await pg.screenshot(path='3d/q_aquil2.png');await b.close()
asyncio.run(m())
