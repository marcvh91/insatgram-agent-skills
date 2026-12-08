from kit import *
B = '<div class="gb"></div><div class="t" style="top:1230px">'
overlays({
 'p1': B + '<h1 style="font-size:88px">VOLS CÓRRER<br><span>I NO SAPS COM?</span></h1></div>',
 'p2': B + '<p>PLA D\'ATAC<br><span>amb seguiment setmanal</span></p><small>Des de zero · després d\'una lesió · si estàs aturat o estancat</small></div>',
 'p3': B + '<p>Tota la info <span>al peu</span> 👇</p><small>Comenta «PLA PERSONAL»</small></div>',
})
parts = [
 seg('p1', R/'IMG_4456.mov', 0.6, 3.1, 'p1'),
 seg('p3', R/'IMG_4457.mov', 0.6, 3.6, 'p2', vol=.5),
 seg('p4', R/'IMG_4457.mov', 4.2, 2.8, 'p3', vol=.5),
]
concat(parts, 'reel_promo_v2.mp4')
