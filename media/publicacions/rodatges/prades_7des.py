"""Rodatge a Prades dl 7/12 — versió simple: només les publicacions d'aquesta setmana, sense codis.
Opcional al final: material per al futur."""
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
 ("Dl 7 · 18:00", "Story", "Enquesta «Què et frena per començar a córrer?»", "Foto 1"),
 ("Dc 9 · 10:00", "Reel", "«4 errors de principiant»", "Clips 4 a 10"),
 ("Dc 9 · 19:00", "Story", "Zona 2 + enquesta «Corres amb pulsòmetre?»", "Ja feta (vídeo d'avui)"),
 ("Dv 11 · 10:00", "Reel", "«Corres a cegues?» (pulsacions)", "Clips 11 a 13"),
 ("Ds 12 · 18:00", "Story", "«Diumenge corro la Riera de Gaià. Qui hi ve?»", "Clip 14"),
 ("Dg 13 · 19:00", "Reel", "Cursa en col·laboració", "Es grava a la cursa"),
 ("Dv 18 · 10:00", "Reel", "Promo «Pla d'atac»", "Clips 2 i 3"),
]

def P(n, name, where, do, use, say=None, frame="Cintura amunt, espai buit a dalt del cap."):
    return shot(str(n), name, where, ph(name), do, frame, use, say)

NEG = "Samarreta NEGRA"; BLA = "Samarreta BLANCA"; TRA = "Samarreta de TRAIL (la d'avui)"
SHOTS = [
 P(1, "Retrat somrient amb les bambes a la mà", NEG, "Foto (ràfega de 10). Somrient, bambes a l'altura del pit, muntanya al fons.", "Story de dilluns 18:00"),
 P(2, "Pregunta a càmera", NEG, "Fas 2 passes cap a càmera i pares. Cella aixecada.", "Inici del Reel promo (dv 18)",
   "Fa temps que vols córrer… i <b>no saps per on començar</b>?"),
 P(3, "Caminar i arrencar a trotar", NEG, "Véns caminant cap a càmera i a mig camí arrenques a trotar suau. 8 s, sense parlar.", "Reel promo (dv 18)", frame="Cos sencer, de cara."),
 P(4, "Error 1 · ganxo", BLA, "Pista plana. Véns corrent des de 6 m, pares davant de càmera i ensenyes 4 dits.", "Reel 4 errors (inici)",
   "<b>Quatre errors</b> de principiant.", frame="Comença cos sencer, acaba cintura amunt."),
 P(5, "Error 1", BLA, "Trotant suau cap a càmera, 1 dit.", "Reel 4 errors", "U: <b>allargar de cop</b>."),
 P(6, "Error 2", BLA, "Aturat, mà al genoll, 2 dits.", "Reel 4 errors", "Dos: oblidar <b>lesions d'abans</b>."),
 P(7, "Error 3", BLA, "Caminant cap a càmera, 3 dits.", "Reel 4 errors", "Tres: córrer <b>un sol dia</b>."),
 P(8, "Error 4", BLA, "Assegut en una roca, bamba a la mà, 4 dits. Acabes somrient 2 s.", "Reel 4 errors (final)", "Quatre: triar la bamba <b>pel peu</b>."),
 P(9, "Mirar el rellotge corrent", BLA, "Corrent, mires el rellotge com dient «m'he passat». 4 s, sense parlar.", "Reel 4 errors (imatge de l'error 1)"),
 P(10, "Bamba de prop", BLA, "Gires la bamba a la mà, molt a prop de la càmera. 4 s, sense parlar.", "Reel 4 errors (imatge de l'error 4)", frame="Molt a prop."),
 P(11, "Pregunta a la pujada", TRA, "Càmera més avall. Puges caminant ràpid, arribes esbufegant i preguntes.", "Reel pulsacions (inici)",
   "Surts a córrer mirant <b>les pulsacions</b>… o a cegues?"),
 P(12, "Rellotge de prop", TRA, "Primer pla del rellotge amb les pulsacions a la pantalla. 4 s, sense parlar.", "Reel pulsacions", frame="Molt a prop."),
 P(13, "Trotar parlant", TRA, "Pista plana. Trotant molt suau cap a càmera i parlant sense tallar-te; pares i somrius.", "Reel pulsacions (final)",
   "Si pots parlar així, sense tallar-te, <b>vas en zona 2</b>.", frame="Comença cos sencer, acaba cintura amunt."),
 P(14, "Anunci de la cursa", TRA, "Somrient; al final assenyales avall.", "Story de dissabte + inici del Reel de la cursa",
   "Diumenge corro el trail de la <b>Riera de Gaià</b>. Qui hi ve?"),
]

NORMES = [
 "<b>Ordre:</b> primer tot el de la samarreta negra (1–3), després la blanca (4–10) i al final la de trail (11–14). Uns 40 minuts.",
 "Comença a gravar 2 segons abans de moure't o parlar.",
 "3 preses de cada. Si t'equivoques, repeteix la frase sencera.",
 "Mòbil vertical al trípode. Sol de cara o de costat.",
 "<b>Abans de les 16:00</b> envia'm la foto 1 i els clips 4 a 10, amb el número de cada un.",
]

EXTRA = """<section><h2><span>+</span> Si et sobra temps (per a futures publicacions)</h2><div class="box"><ul>
<li><b>Fotos de portada</b>, canviant de samarreta: retrat somrient amb muntanya · retrat seriós · cos sencer en un mirador · assegut en una roca · assegut amb la mà al genoll · saltant una pedra (ràfega) · foto horitzontal amb tu a un costat.</li>
<li><b>Frases curtes a càmera</b> (3 s cadascuna) per a Reels futurs: «Estirar abans de córrer prevé lesions?» · «Córrer destrossa els genolls?» · «Et fa mal la planta del peu quan et lleves?» · «El teu Aquil·les no vol repòs.» · «Si et fa mal, has de parar del tot?» · al final d'una baixada: «Baixes i et cremen els quàdriceps?»</li>
<li><b>Dimarts, si vas a córrer:</b> pujades i baixades gravades de cara, de costat i els peus de prop, i un primer pla cordant-te les bambes. Seran per a la sèrie de Prades del gener.</li>
</ul></div></section>
<section><h2><span>+</span> Text del Reel pulsacions (dv 11)</h2><div class="box"><pre style="white-space:pre-wrap;margin:0;font:inherit">""" + e(CAP_PULS) + """</pre></div></section>"""

if __name__ == "__main__":
    html_ = page("Rodatge Prades 7 des", "Prades <em>dilluns 7/12</em>",
        "Tot el que cal gravar per a les publicacions d'aquesta setmana, en 14 passos numerats. Al final, què més pots gravar si et sobra temps.",
        NORMES, GUIO, ["Quan", "Tipus", "Publicació", "Què graves"], SHOTS, [],
        "── REEL 4 errors (dc 9/12) ──\n\n" + S.CAP_ERR, [], extra=EXTRA)
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else D / "out" / "prades_7des.html"
    out.write_text(html_); print(out)
