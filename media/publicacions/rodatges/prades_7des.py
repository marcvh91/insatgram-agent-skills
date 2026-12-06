"""Rodatge + sessió de fotos a Prades dl 7 i dt 8/12. Sense fotos de referència antigues: només esquemes.
Alimenta: story dl 7/12, Reel 4 errors (dc 9/12), story zona 2 (dc 9/12), Reel pulsacions (dv 11/12),
promo (dv 18/12), sèrie Prades (gener) i banc de portades."""
import pathlib, sys
D = pathlib.Path(__file__).parent; sys.path.insert(0, str(D))
from lib import *
import sessio_7des as S

CAP_PULS = """Corres mirant les pulsacions… o a cegues? ⌚

1️⃣ La fórmula «220 − edat» pot equivocar-se unes ±20 pulsacions en una persona concreta [1]. Les zones del rellotge poden no ser les teves.
2️⃣ En corredors, el primer llindar cau de mitjana cap al 85 % de la freqüència màxima, però varia molt d'una persona a una altra [2].
3️⃣ Sense rellotge: si pots dir frases senceres sense tallar-te, vas suau. El test de la parla s'ajusta bé al primer llindar [3].
4️⃣ No és perdre el temps: els maratonians més ràpids són els que fan més proporció de quilòmetres suaus [4].

⛰️ Pujada dura? Camina. Si no, se t'escapen les pulsacions i deixa de ser un entrenament suau.

💬 Tu corres amb pulsòmetre o a sensacions? Comenta «ZONES» i t'explico com calculo les teves.
💾 Desa-ho per a la propera sortida suau.

Referències
[1] Martin J et al. PLoS One. 2025;20(10):e0335842. doi:10.1371/journal.pone.0335842
[2] Esteve-Lanao J et al. Sports. 2026;14(1):29. doi:10.3390/sports14010029
[3] Bok D et al. Sports Med. 2022;52(9):2085-109. doi:10.1007/s40279-022-01690-3
[4] Muniz-Pumares D et al. Sports Med. 2025;55(4):1023-35. doi:10.1007/s40279-024-02137-7

#running #trailrunning #zona2 #pulsacions #corredors #fisioterapia #prades #campdetarragona"""

GUIO = [
 ("<b>Dl 7 · 18:00 · Story</b>", "–", "R1 (foto d'avui)", "«Què et frena per començar a córrer?» + enquesta"),
 ("<b>Dc 9 · 10:00 · Reel 4 errors</b>", "0–3 s", "E1", "<b>4 ERRORS DE PRINCIPIANT</b>"),
 ("", "3–5 s", "E2", "1 · Allargar de cop (+10 %)"),
 ("", "5–8 s", "E3", "2 · Oblidar lesions d'abans"),
 ("", "8–11 s", "E4", "3 · Un sol dia per setmana"),
 ("", "11–14 s", "E5 (congelat al final)", "4 · Bamba «pel tipus de peu» · Quin fas tu? 👇"),
 ("<b>Dc 9 · 19:00 · Story</b>", "8 s", "Pujada en zona 2 (6/12)", "«Pujada dura? Camino. I tu?» + enquesta «Corres amb pulsòmetre?»"),
 ("<b>Dv 11 · 10:00 · Reel pulsacions</b>", "0–3 s", "C7", "<b>CORRES A CEGUES?</b>"),
 ("", "3–7 s", "W1", "«220 − edat»: ±20 pulsacions d'error"),
 ("", "7–12 s", "C8", "Si pots parlar, vas suau"),
 ("", "12–16 s", "Pujada en zona 2 (6/12)", "Pujada dura? <b>Camina</b>"),
 ("", "16–18 s", "C8 congelat somrient", "Comenta ZONES 👇"),
 ("<b>Ds 12 · Story</b>", "–", "Foto teva amb el dorsal (dissabte)", "«Demà, Riera de Gaià» + ubicació + compte de la cursa"),
 ("<b>Dg 13 · 19:00 · Reel cursa</b>", "15–20 s", "Escalfament + sortida + arribada (diumenge)", "En col·laboració amb la cursa"),
]

A = "Dl 7 · bloc A"
SHOTS = [
 shot("H1", "Ganxo promo", f"{A} · camí ample", ph("Cintura amunt · 2 passes i pares"),
      "Fas 2 passes cap a càmera i pares; pregunta directa. 1 s quiet al final.", "Cintura amunt, espai buit a dalt.",
      "Reel promo dv 18/12, segon 0", "Fa temps que vols córrer… i <b>no saps per on començar</b>?"),
 shot("E1", "4 errors · ganxo", f"{A} · pista plana", ph("Véns corrent des de 6 m i pares"),
      "Véns corrent, pares a 1,5 m i ho dius ensenyant 4 dits.", "Comença cos sencer, acaba cintura amunt.",
      "Reel dc 9/12, segon 0", "<b>Quatre errors</b> de principiant."),
 shot("E2", "Error 1", f"{A} · pista plana", ph("Trotant · 1 dit"), "Trotant suau cap a càmera, 1 dit.", "Cintura amunt.", "Reel dc 9/12", "U: <b>allargar de cop</b>."),
 shot("E3", "Error 2", f"{A} · girat 45°", ph("Aturat · mà al genoll"), "Aturat, mà al genoll, 2 dits.", "Cintura amunt.", "Reel dc 9/12", "Dos: oblidar <b>lesions d'abans</b>."),
 shot("E4", "Error 3", f"{A} · pista plana", ph("Caminant · 3 dits"), "Caminant cap a càmera, 3 dits.", "Cintura amunt.", "Reel dc 9/12", "Tres: córrer <b>un sol dia</b>."),
 shot("E5", "Error 4", f"{A} · roca", ph("Assegut · bamba a la mà"), "Assegut, bamba a la mà, 4 dits; acabes somrient 2 s.", "Pla mitjà.", "Reel dc 9/12, final", "Quatre: triar la bamba <b>pel peu</b>."),
 shot("C7", "Ganxo pulsacions", f"{A} · dalt d'una pujada", ph("Càmera més avall · arribes esbufegant"),
      "Puges caminant ràpid, arribes a 1,5 m i ho preguntes esbufegant.", "Cintura amunt.", "Reel dv 11/12, segon 0",
      "Surts a córrer mirant <b>les pulsacions</b>… o a cegues?"),
 shot("W1", "Rellotge", f"{A} · qualsevol lloc", ph("Primer pla del rellotge"), "Mires el rellotge amb les pulsacions a la pantalla. 4 s, sense parlar.", "Molt a prop.", "Reel dv 11/12"),
 shot("C8", "Test de la parla", f"{A} · pista plana", ph("Trotant molt suau i parlant"),
      "Trotant MOLT suau cap a càmera, parlant sense tallar-te; pares i somrius 2 s.", "Cos sencer → cintura amunt.", "Reel dv 11/12",
      "Si pots parlar així, sense tallar-te, <b>vas en zona 2</b>."),
]
B = "Dl 7 · bloc B · fotos"
FOTOS = [
 ("R1", "Retrat amb paisatge", "De cintura amunt, somrient, la muntanya al fons. Espai buit a dalt.", "Story d'avui 18:00 + portades"),
 ("R2", "Retrat seriós", "Mateix pla, mirada concentrada.", "Portades de lesions i mites"),
 ("R3", "Cos sencer en un mirador", "Dret, mirant a càmera.", "Portades de curses i força"),
 ("R4", "Assegut en una roca", "Mirant l'horitzó, braços als genolls.", "Carrusels, tancaments"),
 ("R5", "Assegut amb molèstia", "Mà al genoll o al turmell.", "Portades de lesions"),
 ("R6", "Acció congelada", "Ràfega saltant una pedra o corrent de cara.", "Portades dinàmiques"),
 ("R7", "Horitzontal amb espai lateral", "Tu a un costat, paisatge a l'altre.", "Portades amb text al costat"),
]
SHOTS += [shot(c, n, B, ph(n), d, "Vertical (R7 horitzontal) · ràfega de 5–10", u) for c, n, d, u in FOTOS]
C = "Dt 8 · recursos per a la sèrie Prades"
BROLL = [
 ("U1", "Pujada corrent de cara", "Passa curta i ràpida cap a la càmera. 10 s."),
 ("U2", "Pujada caminant ràpid", "Mans als genolls, després braços actius. De costat. 10 s."),
 ("U4", "Peus en pujada", "Primer pla dels peus, de costat, càmera lenta. 5 s."),
 ("U5", "Pujada des de dalt", "Càmera a dalt de tot, pla obert. 10 s."),
 ("U6", "Arribada a dalt", "Arribes, respires, mires el paisatge, somrius. 6 s."),
 ("B1", "Baixada tècnica de cara", "Mòbil a terra al final de la baixada. 10 s."),
 ("B2", "Peus en baixada", "Primer pla, càmera lenta. 5 s."),
 ("B3", "Baixada corredora", "De costat a 5 m, braços oberts. 10 s."),
 ("B4", "Baixada malament vs bé", "Mateix pla: 1a frenant de talons; 2a cos endavant, passes curtes."),
 ("P2", "Cordar-se les bambes", "Primer pla. 5 s (inici del Reel «un dia amb mi»)."),
]
SHOTS += [shot(c, n, C, ph(n), d, "Vertical · 2–3 preses", "Sèrie Prades (gener)") for c, n, d in BROLL]

NORMES = [
 "<b>Roba de trail.</b> Dl 7: primer el bloc A (clips parlats, ~25 min), després el bloc B (fotos, ~20 min). Dt 8: recursos (~40 min).",
 "<b>Segon 0 = ja en moviment:</b> comences a gravar 2 s abans de moure't o parlar.",
 "Frases curtes, amb energia. <b>3 preses de cada clip.</b> Si t'equivoques, repeteix-la sencera.",
 "Mòbil vertical al trípode, càmera del darrere 1×, bloqueig AE/AF a la cara. Sol de cara o de costat.",
 "Espai buit a dalt del cap: hi va el títol.",
 "<b>Envia'm abans de les 16:00 de dl 7</b>: R1 (story de les 18:00) i E1–E5 (Reel de dc 9). La resta, quan puguis. Codi a cada clip.",
 "Marca cada pla aquí; els de dt 8 també queden marcats a la <a href=\"https://claude.ai/artifact/SbKkp21WiK4VL9ifRrQK7b\" style=\"color:var(--lime)\">guia de Prades</a>.",
]

EXTRA = """<section><h2><span>+</span> Peu del Reel pulsacions (dv 11/12)</h2><div class="box"><pre style="white-space:pre-wrap;margin:0;font:inherit">""" + e(CAP_PULS) + """</pre></div></section>"""

if __name__ == "__main__":
    html_ = page("Rodatge Prades 7 des", "Prades <em>dl 7 i dt 8/12</em>",
        "Clips per als Reels de dc 9 i dv 11, sessió de fotos de portada i recursos per a la sèrie de gener. Al final, el pla de publicacions fins a la cursa de la Riera de Gaià.",
        NORMES, GUIO, ["Publicació", "Temps", "Material", "Text a pantalla"], SHOTS, [],
        "── REEL 4 errors (dc 9/12) ──\n\n" + S.CAP_ERR, [], extra=EXTRA)
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else D / "out" / "prades_7des.html"
    out.write_text(html_); print(out)
