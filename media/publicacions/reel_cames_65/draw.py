import cairocffi as cairo, math, random
W=H=1080
BG=(0.043,0.059,0.071); LIME=(0.831,1,0.247)
groups=[  # key, title, sub, volume ml (glutis+quàdriceps+bessons/soli), fat level (ordre del paper)
 ('ya','ATLETA','24 anys',5758,1),
 ('yc','NO FA ESPORT','29 anys',4781,2),
 ('ma','ATLETA','65 anys',5285,2),
 ('oc','NO FA ESPORT','67 anys',4379,3)]
A0=360  # semieix muscular del grup de referència (px)
def rad(th,a):
    return a*(1+0.07*math.cos(2*th)+0.05*math.sin(th)-0.03*math.cos(3*th))
def shape(ctx,cx,cy,a,n=240):
    for i in range(n+1):
        th=2*math.pi*i/n; r=rad(th,a)
        x,y=cx+r*math.cos(th)*1.08,cy-r*math.sin(th)*0.92
        ctx.move_to(x,y) if i==0 else ctx.line_to(x,y)
    ctx.close_path()
def text(ctx,s,x,y,size,col,weight=cairo.FONT_WEIGHT_BOLD,anchor='c'):
    ctx.select_font_face('Montserrat',cairo.FONT_SLANT_NORMAL,weight); ctx.set_font_size(size)
    xb,yb,ew,eh,_,_=ctx.text_extents(s); xx={'c':x-ew/2-xb,'l':x}[anchor]
    ctx.set_source_rgb(*col); ctx.move_to(xx,y); ctx.show_text(s); return ew
def panel(key,title,sub,vol,fat,fn):
    random.seed(7)
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
    c.set_source_rgb(*BG); c.paint()
    cx,cy=W/2,H/2+40
    a=A0*math.sqrt(vol/5758); T=34  # greix subcutani constant (no inventem diferències)
    # pell + greix subcutani
    shape(c,cx,cy,a+T+6); c.set_source_rgb(0.86,0.62,0.52); c.fill()
    shape(c,cx,cy,a+T); c.set_source_rgb(0.95,0.87,0.74); c.fill()
    # múscul
    shape(c,cx,cy,a); c.set_source_rgb(0.60,0.09,0.17); c.fill_preserve(); c.save(); c.clip()
    for _ in range(9000):  # textura de fibres
        th=random.uniform(0,2*math.pi); r=math.sqrt(random.random())*a*1.1
        x,y=cx+r*math.cos(th)*1.08,cy-r*math.sin(th)*0.92
        k=random.uniform(-0.07,0.07); c.set_source_rgba(0.60+k,0.09+k/3,0.17+k/3,0.9)
        c.arc(x,y,random.uniform(1.5,3.2),0,2*math.pi); c.fill()
    fx,fy=cx+0.10*a,cy-0.05*a; fr=44
    # fàscies / greix intermuscular (gruix segons nivell)
    lw={1:2.5,2:5,3:8}[fat]
    c.set_source_rgba(0.97,0.90,0.82,0.95); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for ang in [55,118,152,178,207,243,280,318,350]:
        th=math.radians(ang+random.uniform(-6,6)); r0=fr*1.9 if random.random()<0.6 else random.uniform(0.35,0.5)*a; c.move_to(fx+r0*math.cos(th),fy-r0*math.sin(th))
        r1=rad(th,a)*1.02; bend=math.radians(random.uniform(-22,22))
        mx,my=fx+0.6*r1*math.cos(th+bend)*1.08,fy-0.6*r1*math.sin(th+bend)*0.92
        c.curve_to(mx,my,mx,my,cx+r1*math.cos(th)*1.08,cy-r1*math.sin(th)*0.92); c.stroke()
    c.arc(fx,fy,fr*1.9,0,2*math.pi); c.stroke()          # vast intermedi
    rx,ry=cx+0.02*a,cy-0.68*a                           # recte femoral
    c.save(); c.translate(rx,ry); c.scale(1.25,0.85); c.arc(0,0,0.21*a,0,2*math.pi); c.restore(); c.stroke()
    # greix intramuscular (orientatiu)
    n={1:25,2:110,3:260}[fat]
    for _ in range(n):
        th=random.uniform(0,2*math.pi); r=random.uniform(0.3,0.97)*rad(th,a)
        x,y=cx+r*math.cos(th)*1.08,cy-r*math.sin(th)*0.92
        if math.hypot(x-fx,y-fy)<fr*2.1: continue
        c.set_source_rgba(0.97,0.90,0.82,0.9); c.save(); c.translate(x,y); c.rotate(random.uniform(0,3.14))
        c.scale(1,0.55); c.arc(0,0,random.uniform(2.5,6.5),0,2*math.pi); c.restore(); c.fill()
    c.restore()
    # fèmur
    c.arc(fx,fy,fr,0,2*math.pi); c.set_source_rgb(0.97,0.97,0.93); c.fill()
    c.arc(fx,fy,fr*0.55,0,2*math.pi); c.set_source_rgb(0.90,0.80,0.55); c.fill()
    # rètols
    col=LIME if title=='ATLETA' else (1,1,1)
    text(c,title,W/2,98,64,col,anchor='c')
    text(c,sub,W/2,165,46,(1,1,1),cairo.FONT_WEIGHT_NORMAL)
    text(c,f'{vol/1000:.1f} L de múscul a les cames*'.replace('.',','),W/2,H-118,48,col)
    text(c,'*Natges + quàdriceps + bessons i soli · mitjana del grup',W/2,H-62,22,(0.6,0.65,0.68),cairo.FONT_WEIGHT_NORMAL)
    text(c,'Il·lustració a escala amb dades de RM · Zange et al., J Physiol 2026',W/2,H-28,22,(0.6,0.65,0.68),cairo.FONT_WEIGHT_NORMAL)
    s.write_to_png(fn)
for g in groups: panel(*g,f'cuixa_{g[0]}.png')
