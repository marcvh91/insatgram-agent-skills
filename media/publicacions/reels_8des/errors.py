from kit import *
B = '<div class="gb"></div><div class="t" style="top:1230px">'
overlays({
 'h': B + '<h1>4 ERRORS DE<br><span>PRINCIPIANT</span></h1></div>',
 'e1': B + '<div class="n">1</div><p>Allargar <span>de cop</span></p></div>',
 'e2': B + '<div class="n">2</div><p>Oblidar <span>lesions d\'abans</span></p></div>',
 'e3': B + '<div class="n">3</div><p>Córrer <span>un sol dia</span></p></div>',
 'e4': B + '<div class="n">4</div><p>Bamba <span>«pel teu peu»</span></p></div>',
 'f': B + '<p>I tu, <span>quin fas?</span> 👇</p></div>',
})
H, E = R/'IMG_4446.mov', R/'IMG_4451.mov'
parts = [seg('eh', H, 2.6, 3.65, 'h'), seg('e1', E, 1.0, 2.35, 'e1'), seg('e2', E, 5.6, 2.7, 'e2'),
         seg('e3', E, 11.0, 2.75, 'e3'), seg('e4', E, 16.3, 4.0, 'e4')]
grab(E, 20.25, W/'e_last.png')
parts.append(freeze('ef', W/'e_last.png', 1.8, 'f'))
concat(parts, 'reel_4errors.mp4')
grab(H, 5.4, W/'e_cover_bg.png')
