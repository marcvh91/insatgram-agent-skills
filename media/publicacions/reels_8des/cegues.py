from kit import *
B = '<div class="gb"></div><div class="t" style="top:1230px">'
overlays({
 'a': B + '<h1>CORRES<br><span>A CEGUES?</span></h1></div>',
 'b': B + '<p>«220 − edat» pot fallar <span>±20 pulsacions</span></p><small>Les zones del rellotge poden no ser les teves</small></div>',
 'c': B + '<p>Sense rellotge: si pots parlar sense tallar-te, <span>vas suau</span></p><small>És el test de la parla</small></div>',
 'd': B + '<p>Pujada dura?<br><span>Camina.</span></p><small>Així no se t\'escapen les pulsacions</small></div>',
 'f': B + '<p>Comenta <span>ZONES</span> 👇</p><small>i t\'explico com calculo les teves</small></div>',
})
Z = '/home/claude/media/stories/zona2/IMG_4408.mov'
ZV = 'crop=1662:2954:420:400,scale=1080:1920,setsar=1,fps=30'
WV = 'crop=1215:2160:250:0,scale=1080:1920,setsar=1,fps=30'
parts = [
 seg('ca', R/'IMG_4435.mov', 0.0, 2.4, 'a', vol=0),
 seg('cb', R/'IMG_4435.mov', 3.4, 2.0, 'a', vol=0),
 seg('cc', R/'IMG_4439.mov', 0.3, 1.5, 'b', vol=0),
 seg('cd', R/'IMG_4441.mov', 0.3, 2.2, 'b', vf=WV, vol=0),
 seg('ce', R/'IMG_4439.mov', 5.6, 1.5, 'c', vol=0),
 seg('cf', R/'IMG_4443.mov', 6.0, 3.0, 'c', vol=0),
 seg('cg', Z, 3.0, 4.0, 'd', vf=ZV, vol=0),
]
grab(Z, 7.0, W/'c_last.png', vf=ZV)
parts.append(freeze('ch', W/'c_last.png', 1.8, 'f'))
concat(parts, 'reel_cegues.mp4', loud=False)
