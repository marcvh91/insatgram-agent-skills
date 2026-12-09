DEF = '''<defs>
<radialGradient id="bg" cx="50%" cy="38%" r="70%"><stop offset="0" stop-color="#243139"/><stop offset="1" stop-color="#0B0F12"/></radialGradient>
<linearGradient id="skin" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F2C9A5"/><stop offset="1" stop-color="#C98B62"/></linearGradient>
<radialGradient id="pain" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FF4B3E" stop-opacity=".95"/><stop offset=".6" stop-color="#FF4B3E" stop-opacity=".35"/><stop offset="1" stop-color="#FF4B3E" stop-opacity="0"/></radialGradient>
<linearGradient id="lime" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E6FF8A"/><stop offset="1" stop-color="#A9CC1F"/></linearGradient>
<linearGradient id="white" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#D9E0E4"/></linearGradient>
<linearGradient id="metal" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4A5860"/><stop offset=".5" stop-color="#1A2228"/><stop offset="1" stop-color="#0B0F12"/></linearGradient>
<filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="16" stdDeviation="14" flood-color="#000" flood-opacity=".5"/></filter>
<clipPath id="cc"><circle cx="280" cy="280" r="268"/></clipPath></defs><circle cx="280" cy="280" r="270" fill="url(#bg)"/>'''
def svg(body): return f'<svg width="560" height="560" viewBox="0 0 560 560">{DEF}{body}</svg>'
ICONS = {
# cama doblegada amb dolor al genoll
'dolor': svg('''<g clip-path="url(#cc)"><g filter="url(#sh)">
<path d="M140 150 L272 250" stroke="url(#skin)" stroke-width="92" stroke-linecap="round"/>
<path d="M272 250 L232 392" stroke="url(#skin)" stroke-width="70" stroke-linecap="round"/>
<circle cx="276" cy="250" r="44" fill="#E9B48C"/>
<path d="M92 112 L190 186" stroke="#2C3A42" stroke-width="112" stroke-linecap="round"/>
<path d="M170 400 Q172 372 210 372 L258 376 Q300 380 332 404 Q350 420 332 432 L186 432 Q166 432 170 414Z" fill="url(#white)"/>
<path d="M176 432 L338 432 Q342 446 326 450 L184 450 Q168 448 176 432Z" fill="#D4FF3F"/></g>
<circle cx="276" cy="250" r="110" fill="url(#pain)"/>
<g stroke="#FF4B3E" stroke-width="14" stroke-linecap="round" fill="none"><path d="M352 176 l34 -26"/><path d="M372 250 l46 0"/><path d="M352 324 l34 26"/></g>
<path d="M300 168 l-28 50 h32 l-26 54" stroke="#FFD23F" stroke-width="12" fill="none" stroke-linejoin="round" stroke-linecap="round"/></g>'''),
# senyal amb fletxes i interrogant
'comencar': svg('''<g filter="url(#sh)"><rect x="268" y="150" width="24" height="300" rx="8" fill="#9AA8B2"/>
<path d="M150 170 h190 l40 34 -40 34 h-190z" fill="url(#lime)"/>
<path d="M410 260 h-190 l-40 34 40 34 h190z" fill="url(#white)"/>
<rect x="210" y="440" width="140" height="22" rx="11" fill="#2C3A42"/></g>
<text x="280" y="140" font-family="Inter" font-weight="900" font-size="120" fill="#D4FF3F" text-anchor="middle">?</text>'''),
# despertador
'temps': svg('''<g filter="url(#sh)"><circle cx="170" cy="150" r="46" fill="#D4FF3F"/><circle cx="390" cy="150" r="46" fill="#D4FF3F"/>
<path d="M200 420 l-36 46 M360 420 l36 46" stroke="#9AA8B2" stroke-width="20" stroke-linecap="round"/>
<circle cx="280" cy="300" r="150" fill="url(#white)"/><circle cx="280" cy="300" r="122" fill="#F5F7F8" stroke="#D4FF3F" stroke-width="10"/>
<path d="M280 300 V210 M280 300 L344 336" stroke="#0B0F12" stroke-width="18" stroke-linecap="round"/><circle cx="280" cy="300" r="14" fill="#FF4B3E"/></g>
<g stroke="#FFD23F" stroke-width="12" stroke-linecap="round"><path d="M110 250 l-34 -10"/><path d="M450 250 l34 -10"/></g>'''),
# calendari amb 3 dies marcats
'dies': svg('''<g filter="url(#sh)"><rect x="110" y="130" width="340" height="320" rx="34" fill="url(#white)"/>
<path d="M110 164 a34 34 0 0 1 34 -34 h272 a34 34 0 0 1 34 34 v46 h-340z" fill="#D4FF3F"/>
<rect x="180" y="100" width="22" height="70" rx="11" fill="#2C3A42"/><rect x="358" y="100" width="22" height="70" rx="11" fill="#2C3A42"/>''' +
''.join(f'<rect x="{140+(i%4)*74}" y="{236+(i//4)*96}" width="58" height="70" rx="12" fill="{"#0B0F12" if i in (0,2,5) else "#DCE3E7"}"/>' for i in range(8)) +
''.join(f'<path d="M{152+(i%4)*74} {272+(i//4)*96} l12 14 l24 -30" stroke="#D4FF3F" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for i in (0,2,5)) + '</g>'),
# kettlebell
'forca': svg('''<g filter="url(#sh)"><path d="M200 230 Q200 120 280 120 Q360 120 360 230" stroke="url(#metal)" stroke-width="40" fill="none"/>
<path d="M200 230 Q200 120 280 120 Q360 120 360 230" stroke="#5C6B73" stroke-width="10" fill="none" opacity=".6"/>
<ellipse cx="280" cy="330" rx="150" ry="140" fill="url(#metal)"/><ellipse cx="240" cy="280" rx="40" ry="26" fill="#fff" opacity=".18"/>
<rect x="190" y="320" width="180" height="56" rx="28" fill="#D4FF3F"/>
<text x="280" y="362" font-family="Inter" font-weight="900" font-size="40" fill="#0B0F12" text-anchor="middle">16 KG</text></g>'''),
# bombolla de comentari
'cta': svg('''<g filter="url(#sh)"><path d="M120 150 h320 a40 40 0 0 1 40 40 v170 a40 40 0 0 1 -40 40 h-190 l-70 64 v-64 h-60 a40 40 0 0 1 -40 -40 v-170 a40 40 0 0 1 40 -40z" fill="url(#white)"/>
<text x="280" y="262" font-family="Inter" font-weight="900" font-size="58" fill="#0B0F12" text-anchor="middle">PLA</text>
<text x="280" y="328" font-family="Inter" font-weight="900" font-size="58" fill="#0B0F12" text-anchor="middle">PERSONAL</text></g>
<circle cx="440" cy="150" r="44" fill="#FF4B3E"/><text x="440" y="168" font-family="Inter" font-weight="900" font-size="48" fill="#fff" text-anchor="middle">1</text>'''),
}
