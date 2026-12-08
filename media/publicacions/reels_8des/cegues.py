from kit import *
B = '<div class="gb"></div><div class="t" style="top:1230px">'
overlays({
 'a': B + '<h1 style="font-size:92px">CORRES A CEGUES?</h1><p style="margin-top:14px">o et fixes en les <span>pulsacions?</span></p></div>',
 'b': B + '<p>«220 − edat» pot fallar <span>±20 pulsacions</span></p><small>Les zones del rellotge poden no ser les teves</small></div>',
 'c': B + '<div class="n">TEST DE LA PARLA</div><p>Es fa sense rellotge: si pots parlar sense tallar-te, <span>vas suau</span></p></div>',
 'd': B + '<p>Pujada dura i estàs treballant Z2?<br><span>Camina!</span></p></div>',
 'f': B + '<p>Comenta <span>ZONES</span> 👇</p><small>i t\'explico com calculo les teves</small></div>',
})
Z = '/home/claude/media/stories/zona2/IMG_4408.mov'
ZV = 'crop=1662:2954:420:400,scale=1080:1920,setsar=1,fps=30'
WV = 'crop=1215:2160:250:0,scale=1080:1920,setsar=1,fps=30'
parts = [
 seg('ca', R/'IMG_4435.mov', 0.0, 2.8, 'a', vol=0),
 seg('cb', R/'IMG_4435.mov', 3.3, 2.3, 'a', vol=0),
 seg('cc', R/'IMG_4439.mov', 0.3, 1.9, 'b', vol=0),
 seg('cd', R/'IMG_4441.mov', 0.25, 2.65, 'b', vf=WV, vol=0),
 seg('ce', R/'IMG_4439.mov', 5.5, 1.9, 'c', vol=0),
 seg('cf', R/'IMG_4443.mov', 6.0, 3.4, 'c', vol=0),
 seg('cg', Z, 3.0, 4.5, 'd', vf=ZV, vol=0),
]
grab(Z, 7.48, W/'c_last.png', vf=ZV)
parts.append(freeze('ch', W/'c_last.png', 3.0, 'f'))
concat(parts, 'reel_cegues.mp4', loud=False)
