from kit import *
overlays({'s': '<div class="gb" style="height:1100px"></div><div class="t" style="top:1020px"><p style="font-size:76px">Què et frena per<br><span>començar a córrer?</span></p></div>'})
parts = [seg('s1', R/'IMG_4454.mov', 0.4, 2.6, 's'), seg('s2', R/'IMG_4453.mov', 0.6, 2.8, 's', vol=.5)]
concat(parts, 'story_que_et_frena.mp4')
