"""Rodatge a Prades dl 7/12 (reserva dt 8/12): Reel «4 errors» (dt 5/01), Reel pulsacions (dv 8/01),
ganxo del Reel promo (dv 18/12). Estàndard: segon 0 = tu en moviment, frases ≤ 5–8 paraules, 3 preses."""
import pathlib, sys
D = pathlib.Path(__file__).parent; sys.path.insert(0, str(D))
from lib import *
import sessio_7des as S
R = D / "ref"
def r(f, alt): return img(R / f, alt)

GUIO = [
 ("<b>A · Promo</b> (dv 18/12)", "0–2 s", "H1 tu a càmera, cintura amunt", "<b>VOLS CÓRRER I NO SAPS COM?</b>"),
 ("<b>B · 4 errors</b> (dt 5/01)", "0–3 s", "E1 véns corrent i pares, 4 dits", "<b>4 ERRORS DE PRINCIPIANT</b>"),
 ("B", "3–5 s", "E2 trotant cap a càmera, 1 dit", "1 · Allargar de cop (+10 %)"),
 ("B", "5–8 s", "E3 aturat, mà al genoll, 2 dits", "2 · Oblidar lesions d'abans"),
 ("B", "8–11 s", "E4 caminant cap a càmera, 3 dits", "3 · Un sol dia per setmana"),
 ("B", "11–14 s", "E5 assegut, bamba a la mà, 4 dits", "4 · Bamba «pel tipus de peu»"),
 ("<b>C · Pulsacions</b> (dv 8/01)", "0–3 s", "C7 arribes esbufegant a la pujada", "<b>CORRES A CEGUES?</b>"),
 ("C", "3–7 s", "W1 rellotge de prop", "«220 − edat»: ±20 pulsacions d'error"),
 ("C", "7–12 s", "C8 trotant i parlant", "Si pots parlar, vas suau"),
]

SHOTS = [
 shot("H1", "Ganxo promo", "Camí ample · trípode a 1,2 m, altura del pit", r("b_caminant.jpg", "Caminant cap a càmera"),
      "Fas 2 passes cap a càmera i pares; pregunta directa, cella aixecada. 1 s quiet al final.",
      "Cintura amunt, espai buit a dalt.", "Reel promo dv 18/12, segon 0",
      "Fa temps que vols córrer… i <b>no saps per on començar</b>?"),
 shot("E1", "4 errors · ganxo", "Pista plana · trípode a 1 m d'altura", r("b_cara.jpg", "Corrent de cara"),
      "Surts a 6 m, véns corrent, pares a 1,5 m i ho dius ensenyant 4 dits.",
      "Comença cos sencer, acaba cintura amunt.", "Reel B, segon 0", "<b>Quatre errors</b> de principiant."),
 shot("E2", "Error 1", "Mateix lloc", r("b_cara.jpg", "Trotant"),
      "Trotant suau cap a càmera, 1 dit enlaire.", "Cintura amunt.", "Reel B", "U: <b>allargar de cop</b>."),
 shot("E3", "Error 2", "Mateix lloc · 45°", r("running_banc_genoll_dolor_camera.jpg", "Mà al genoll"),
      "Aturat, mà al genoll, 2 dits, cara seriosa.", "Cintura amunt, girat 45°.", "Reel B", "Dos: oblidar <b>lesions d'abans</b>."),
 shot("E4", "Error 3", "Mateix lloc", r("b_caminant.jpg", "Caminant"),
      "Caminant cap a càmera, 3 dits.", "Cintura amunt.", "Reel B", "Tres: córrer <b>un sol dia</b>."),
 shot("E5", "Error 4", "Roca o banc · trípode a 1 m", r("b_peus.jpg", "Bamba"),
      "Assegut, bamba a la mà, 4 dits; acabes somrient (pla congelat del final).",
      "Pla mitjà, bamba a l'altura del pit.", "Reel B, final", "Quatre: triar la bamba <b>pel peu</b>."),
 shot("C7", "Ganxo pulsacions", "Pujada · trípode més avall, càmera mirant amunt", r("trail_utmb_vallaran_2026_vertical.jpg", "Pujada"),
      "Puges caminant ràpid, arribes a 1,5 m esbufegant i ho preguntes a càmera.",
      "Cintura amunt, cel o arbres darrere.", "Reel C, segon 0",
      "Surts a córrer mirant <b>les pulsacions</b>… o a cegues?"),
 shot("W1", "Rellotge (recurs)", "Qualsevol lloc · mòbil a la mà", ph("Primer pla del rellotge"),
      "Mires el rellotge amb les pulsacions a la pantalla. 4 s, sense parlar.", "Molt a prop.", "Reel C"),
 shot("C8", "Test de la parla", "Pista plana · trípode a 1 m", r("b_cara.jpg", "Trotant parlant"),
      "Trotant MOLT suau cap a càmera i parlant sense tallar-te; pares al final.",
      "Comença cos sencer, acaba cintura amunt.", "Reel C",
      "Si pots parlar així, sense tallar-te, <b>vas en zona 2</b>."),
]

HAVES = [
 have(r("b_mar.jpg", "Passeig"), "Corrent pel passeig (26/11)", "Reel promo (la resta)"),
 have(r("b_peus.jpg", "Peus"), "Peus corrent", "Reel B, recurs"),
]

NORMES = [
 "<b>Roba de córrer</b> (la de trail). Sense gorra que faci ombra a la cara.",
 "<b>Segon 0 = ja en moviment</b>: comences a gravar 2 s abans d'entrar o de parlar.",
 "Frases curtes i amb energia. <b>3 preses de cada</b>. Si t'equivoques, repeteix-la sencera.",
 "Mòbil vertical al trípode, càmera del darrere 1×, bloqueig AE/AF a la cara (toca i mantén). Sol de cara o de costat, mai darrere.",
 "Espai buit a dalt del cap: hi va el títol.",
 "Temps total: ~25 min. Envia cada clip adjuntat al xat amb el codi (H1, E1…).",
]

if __name__ == "__main__":
    html_ = page("Rodatge Prades 7 des", "Rodatge <em>Prades · dl 7/12</em>",
        "Reserva dt 8/12 · 3 Reels: ganxo del promo (dv 18/12), «4 errors de principiant» (dt 5/01) i pulsacions (dv 8/01).",
        NORMES, GUIO, ["Reel", "Temps", "Imatge", "Text a pantalla"], SHOTS, HAVES,
        "── REEL B · 4 errors (dt 5/01) ──\n\n" + S.CAP_ERR, [])
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else D / "out" / "prades_7des.html"
    out.write_text(html_); print(out)
