import random, asyncio, math
from playwright.async_api import async_playwright
random.seed(11)
DEFS='''<defs>
<radialGradient id="bg" cx="50%" cy="40%" r="75%"><stop offset="0" stop-color="#1B252C"/><stop offset="1" stop-color="#0B0F12"/></radialGradient>
<linearGradient id="skin" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#D9B194"/><stop offset=".3" stop-color="#F1D9C4"/><stop offset=".8" stop-color="#F7E6D6"/><stop offset="1" stop-color="#DDBA9C"/></linearGradient>
<linearGradient id="bone" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#B8A07C"/><stop offset=".45" stop-color="#F4EAD6"/><stop offset="1" stop-color="#C9B38F"/></linearGradient>
<radialGradient id="boneR" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#FBF3E3"/><stop offset=".7" stop-color="#DCC8A6"/><stop offset="1" stop-color="#A88F6A"/></radialGradient>
<linearGradient id="gastro" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5C0E12"/><stop offset=".3" stop-color="#A8242A"/><stop offset=".55" stop-color="#C93C3F"/><stop offset=".85" stop-color="#8E1C21"/><stop offset="1" stop-color="#5A0D11"/></linearGradient>
<linearGradient id="sol" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4A0B0E"/><stop offset=".5" stop-color="#7E1A1E"/><stop offset="1" stop-color="#4A0B0E"/></linearGradient>
<linearGradient id="tH" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#B7C9A0"/><stop offset=".3" stop-color="#F6FAEE"/><stop offset=".55" stop-color="#FFFFFF"/><stop offset=".8" stop-color="#E3EDD2"/><stop offset="1" stop-color="#9FB585"/></linearGradient>
<linearGradient id="tW" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8E8668"/><stop offset=".5" stop-color="#CFC6A2"/><stop offset="1" stop-color="#857C5E"/></linearGradient>
<radialGradient id="hl" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#D4FF3F" stop-opacity=".55"/><stop offset="1" stop-color="#D4FF3F" stop-opacity="0"/></radialGradient>
<radialGradient id="shad" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#000" stop-opacity=".6"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
<filter id="noise" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9 0.08" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .55 0"/></filter>
<filter id="soft"><feGaussianBlur stdDeviation="2.2"/></filter>
<filter id="drop" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="6" flood-color="#000" flood-opacity=".45"/></filter>
</defs>'''
SKIN='M66,0 C40,60 22,150 26,220 C30,300 44,360 58,420 C62,450 46,470 44,494 C42,526 50,548 70,552 L130,556 L228,558 C240,558 242,542 232,536 L190,512 C170,500 156,484 148,462 C144,350 150,170 160,0 Z'
GAS='M84,10 C40,60 22,150 30,222 C38,272 54,304 70,318 C84,312 96,286 102,250 C112,180 114,100 112,14 Z'
SOL='M58,160 C38,250 42,318 54,368 C64,384 88,384 96,364 C104,300 108,230 106,160 Z'
def tendon(h):
    return ('M48,312 C54,392 54,450 54,488 L80,486 C84,448 92,380 104,312 Z' if h else
            'M62,330 C66,410 64,458 62,488 L74,486 C76,456 80,410 88,330 Z')
def fibers_muscle(cid):
    out=[]
    for i in range(46):
        t=i/45; x0=84+t*26; x1=56+t*44; y1=314-abs(t-.5)*44
        cx1=24+t*70+random.uniform(-4,4); cx2=30+t*66
        op=.18+random.random()*.25; col='#F08A86' if i%2 else '#3A0508'
        out.append(f'<path d="M{x0:.1f},16 C{cx1:.1f},120 {cx2:.1f},250 {x1:.1f},{y1:.1f}" stroke="{col}" stroke-width="{random.uniform(.6,1.4):.2f}" fill="none" opacity="{op:.2f}" clip-path="url(#{cid})"/>')
    return ''.join(out)
def fibers_tendon(cid,h):
    out=[]
    if h:
        for i in range(34):
            t=i/33; x0=48+t*56; x1=54+t*26
            col='#FFFFFF' if i%2 else '#9DB07C'
            out.append(f'<path d="M{x0:.1f},312 C{x0+(x1-x0)*.35:.1f},410 {x1-(x1-x0)*.15:.1f},455 {x1:.1f},488" stroke="{col}" stroke-width="{.7 if i%2 else .9}" fill="none" opacity="{.75 if i%2 else .55}" clip-path="url(#{cid})"/>')
    else:
        for i in range(20):
            t=i/19; x0=62+t*26; x1=62+t*12
            pts=[(x0,330)]
            for k in range(1,9):
                y=330+k*17.5; base=x0+(x1-x0)*k/9
                pts.append((base+random.uniform(-4.5,4.5),y))
            pts.append((x1,488))
            d='M'+' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)
            col='#6E6548' if i%2 else '#E8E0C2'
            out.append(f'<path d="{d}" stroke="{col}" stroke-width=".9" fill="none" stroke-linejoin="round" opacity=".8" clip-path="url(#{cid})"/>')
        for _ in range(9):  # buits i microtrencaments
            y=random.uniform(372,480); x=64+random.uniform(0,12)
            out.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{random.uniform(1.5,3):.1f}" ry="{random.uniform(3,7):.1f}" fill="#4E4632" opacity=".55" clip-path="url(#{cid})"/>')
    return ''.join(out)
def leg(ox, h, k):
    gc,tc,sc=f'g{k}',f't{k}',f's{k}'
    s=[f'<g transform="translate({ox},24)">',
       f'<clipPath id="{gc}"><path d="{GAS}"/></clipPath><clipPath id="{tc}"><path d="{tendon(h)}"/></clipPath><clipPath id="{sc}"><path d="{SKIN}"/></clipPath>',
       '<ellipse cx="140" cy="566" rx="120" ry="12" fill="url(#shad)"/>',
       f'<path d="{SKIN}" fill="url(#skin)"/>',
       f'<path d="{SKIN}" fill="none" stroke="#F6E2D0" stroke-width="2.5" opacity=".8"/>',
       # ossos
       '<g filter="url(#drop)">',
       '<path d="M100,0 L128,0 C132,150 134,320 140,428 C144,446 134,456 120,452 C112,330 106,160 100,0 Z" fill="url(#bone)" stroke="#8E7856" stroke-width="1.5"/>',
       '<path d="M86,30 L96,30 C102,180 108,330 116,440 C114,452 104,452 104,442 C96,330 90,180 86,30 Z" fill="url(#bone)" stroke="#8E7856" stroke-width="1.2"/>',
       '<path d="M110,454 C122,442 148,446 152,462 C152,476 136,482 120,478 C110,474 106,464 110,454 Z" fill="url(#boneR)" stroke="#8E7856" stroke-width="1.2"/>',
       '<path d="M52,484 C46,500 52,528 76,536 L128,534 C140,522 138,498 124,484 C104,470 68,470 52,484 Z" fill="url(#boneR)" stroke="#8E7856" stroke-width="1.4"/>',
       '<path d="M150,468 C162,462 176,468 178,482 C176,494 160,496 150,488 Z" fill="url(#boneR)" stroke="#8E7856" stroke-width="1.1"/>']
    for j in range(4):
        y0=484+j*6; s.append(f'<path d="M{176+j*2},{y0} C192,{y0+12+j*2} 204,{y0+24+j*3} 214,{y0+38+j*2}" stroke="#8E7856" stroke-width="{8.5-j}" stroke-linecap="round" fill="none"/>')
        s.append(f'<path d="M{176+j*2},{y0} C192,{y0+12+j*2} 204,{y0+24+j*3} 214,{y0+38+j*2}" stroke="#EFE3CB" stroke-width="{6-j*.8}" stroke-linecap="round" fill="none"/>')
        s.append(f'<circle cx="{215}" cy="{y0+39+j*2}" r="{4.2-j*.5}" fill="#F3E9D5" stroke="#8E7856" stroke-width="1"/>')
        s.append(f'<path d="M{218},{y0+41+j*2} L{230-j*2},{y0+48+j}" stroke="#8E7856" stroke-width="{5-j*.6}" stroke-linecap="round"/><path d="M{218},{y0+41+j*2} L{230-j*2},{y0+48+j}" stroke="#EFE3CB" stroke-width="{3.4-j*.5}" stroke-linecap="round"/>')
    s.append('</g>')
    # sòleo, tendó, bessó
    s.append(f'<path d="{SOL}" fill="url(#sol)" stroke="#2E0507" stroke-width="1.5"/>')
    if h: s.append('<ellipse cx="72" cy="404" rx="46" ry="110" fill="url(#glow)"/>')
    s.append(f'<path d="{tendon(h)}" fill="url(#{"tH" if h else "tW"})" stroke="{"#7E9A52" if h else "#5E5640"}" stroke-width="1.4"/>')
    s.append(fibers_tendon(tc,h))
    s.append(f'<path d="{tendon(h)}" fill="none" stroke="{"#D4FF3F" if h else "none"}" stroke-width="1.6" opacity=".9"/>')
    s.append(f'<path d="{GAS}" fill="url(#gastro)" stroke="#3E070A" stroke-width="1.8"/>')
    s.append(f'<rect x="0" y="0" width="240" height="600" filter="url(#noise)" clip-path="url(#{gc})" opacity=".35"/>')
    s.append(fibers_muscle(gc))
    s.append(f'<ellipse cx="62" cy="170" rx="14" ry="90" fill="url(#hl)" clip-path="url(#{gc})" opacity=".55"/>')
    # aponeurosi brillant a la unió
    s.append(f'<path d="M54,308 C68,324 90,318 100,284" stroke="#F3F6EC" stroke-width="3" fill="none" opacity=".6" filter="url(#soft)"/>')
    s.append('</g>')
    return ''.join(s)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="980" height="1280" viewBox="0 0 490 640">{DEFS}
<rect width="490" height="640" fill="url(#bg)"/>
<g transform="scale(.93)">{leg(6,False,1)}{leg(268,True,2)}</g></svg>'''
open('3d/q_aquil_real.svg','w').write(svg)
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':980,'height':1280})
        await pg.set_content(f'<body style="margin:0">{svg}</body>');await pg.wait_for_timeout(300);await pg.screenshot(path='3d/q_aquil2.png');await b.close()
asyncio.run(m())
