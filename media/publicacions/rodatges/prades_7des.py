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

def P(n, name, do, use="", say=None, frame="Cintura amunt, espai buit a dalt del cap."):
    return shot(str(n), name, "", ph(name), do, frame, use, say)

def taula(rows):
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in x) + "</tr>" for x in rows)
    return f'<div class="tw"><table><thead><tr><th>Temps</th><th>Imatge</th><th>Text a pantalla</th></tr></thead><tbody>{r}</tbody></table></div>'

def pub(num, title, when, shirt, shots=(), guio=None, text=None, note=""):
    g = f"<h3 style='margin:14px 0 8px'>Com quedarà</h3>{taula(guio)}" if guio else ""
    sh = f"<h3 style='margin:14px 0 8px'>Què has de gravar</h3><ol class='clips'>{''.join(shots)}</ol>" if shots else ""
    t = f"<h3 style='margin:14px 0 8px'>Text</h3><pre class='cap'>{e(text)}</pre>" if text else ""
    n = f"<p class='lead'>{note}</p>" if note else ""
    return f"<section><h2><span>{num} ·</span> {title}</h2><p class='lead'><b>{when}</b> · {shirt}</p>{n}{sh}{g}{t}</section>"

PUBS = "".join([
 pub(1, "Story «Què et frena per començar a córrer?»", "Dilluns 7 · 18:00", "Samarreta NEGRA",
     [P(1, "Retrat amb les bambes a la mà", "Foto en ràfega. Somrient, bambes a l'altura del pit, muntanya al fons.", "La imatge de la story")],
     text="Text: «QUÈ ET FRENA PER COMENÇAR A CÓRRER?»\nEnquesta: Por a lesionar-me · No sé per on començar · No tinc temps",
     note="Envia-me la foto abans de les 16:00 i et preparo la story."),
 pub(2, "Reel promo «Pla d'atac amb seguiment»", "Divendres 18 · 10:00 (ja programat; hi afegeixo aquests clips)", "Samarreta NEGRA",
     [P(1, "Pregunta a càmera", "Fas 2 passes cap a càmera i pares. Cella aixecada.", "Inici del Reel",
        "Fa temps que vols córrer… i <b>no saps per on començar</b>?"),
      P(2, "Caminar i arrencar a trotar", "Véns caminant cap a càmera i a mig camí arrenques a trotar suau. 8 s, sense parlar.", "Després de la pregunta", frame="Cos sencer, de cara.")]),
 pub(3, "Reel «4 errors de principiant»", "Dimecres 9 · 10:00", "Samarreta BLANCA",
     [P(1, "Ganxo", "Pista plana. Véns corrent des de 6 m, pares davant de càmera i ensenyes 4 dits.", "", "<b>Quatre errors</b> de principiant.", "Comença cos sencer, acaba cintura amunt."),
      P(2, "Error 1", "Trotant suau cap a càmera, 1 dit.", "", "U: <b>allargar de cop</b>."),
      P(3, "Error 2", "Aturat, mà al genoll, 2 dits.", "", "Dos: oblidar <b>lesions d'abans</b>."),
      P(4, "Error 3", "Caminant cap a càmera, 3 dits.", "", "Tres: córrer <b>un sol dia</b>."),
      P(5, "Error 4", "Assegut en una roca, bamba a la mà, 4 dits. Acabes somrient 2 s.", "", "Quatre: triar la bamba <b>pel peu</b>."),
      P(6, "Mirar el rellotge corrent", "Corrent, mires el rellotge com dient «m'he passat». 4 s, sense parlar.", "Imatge de l'error 1"),
      P(7, "Bamba de prop", "Gires la bamba a la mà, molt a prop. 4 s, sense parlar.", "Imatge de l'error 4", frame="Molt a prop.")],
     guio=[("0–3 s", "Clip 1", "<b>4 ERRORS DE PRINCIPIANT</b>"), ("3–5 s", "Clips 2 + 6", "1 · Allargar de cop (+10 %)"),
           ("5–8 s", "Clip 3", "2 · Oblidar lesions d'abans"), ("8–11 s", "Clip 4", "3 · Un sol dia per setmana"),
           ("11–14 s", "Clips 7 + 5", "4 · Bamba «pel tipus de peu» → Quin fas tu? 👇")],
     text=S.CAP_ERR, note="Envia-me aquests clips abans de les 16:00 de dilluns."),
 pub(4, "Reel «Corres a cegues?» (pulsacions)", "Divendres 11 · 10:00", "Samarreta de TRAIL (la d'avui)",
     [P(1, "Pregunta a la pujada", "Càmera més avall. Puges caminant ràpid, arribes esbufegant i preguntes.", "", "Surts a córrer mirant <b>les pulsacions</b>… o a cegues?"),
      P(2, "Rellotge de prop", "Primer pla del rellotge amb les pulsacions a la pantalla. 4 s, sense parlar.", "", frame="Molt a prop."),
      P(3, "Trotar parlant", "Pista plana. Trotant molt suau cap a càmera i parlant sense tallar-te; pares i somrius.", "", "Si pots parlar així, sense tallar-te, <b>vas en zona 2</b>.", "Comença cos sencer, acaba cintura amunt.")],
     guio=[("0–3 s", "Clip 1", "<b>CORRES A CEGUES?</b>"), ("3–7 s", "Clip 2", "«220 − edat»: ±20 pulsacions d'error"),
           ("7–12 s", "Clip 3", "Si pots parlar, vas suau"), ("12–16 s", "Pujada caminant d'avui (ja la tinc)", "Pujada dura? <b>Camina</b>"),
           ("16–18 s", "Final del clip 3", "Comenta ZONES 👇")],
     text=CAP_PULS),
 pub(5, "Story «Diumenge corro la Riera de Gaià»", "Dissabte 12 · 18:00", "Samarreta de TRAIL",
     [P(1, "Anunci de la cursa", "Somrient; al final assenyales avall.", "La story i l'inici del Reel de la cursa", "Diumenge corro el trail de la <b>Riera de Gaià</b>. Qui hi ve?")],
     text="Ubicació: Riera de Gaià · etiqueta el compte de la cursa"),
 pub(6, "Ja fet o es grava un altre dia", "", "",
     note="<b>Dc 9 · 19:00 · Story zona 2</b> amb l'enquesta «Corres amb pulsòmetre?»: ja la tens feta (vídeo d'avui).<br><b>Dc 9 o dj 10 · consulta</b>: 2 fotos amb el polo de Tonus per al carrusel del dt 15 (portada amb les bambes a la mà i retrat al costat de la llitera).<br><b>Dg 13 · a la cursa</b>: grava l'escalfament parlant 10 s, la sortida i l'arribada per al Reel de les 19:00."),
])

NORMES = [
 "<b>Ordre:</b> publicacions 1 i 2 amb la samarreta negra → 3 amb la blanca → 4 i 5 amb la de trail. Uns 40 minuts.",
 "Comença a gravar 2 segons abans de moure't o parlar. 3 preses de cada. Mòbil vertical al trípode, sol de cara o de costat.",
 "Envia'm cada clip amb el nom de la publicació i el número (p. ex. «4 errors · 3»).",
]

EXTRA = PUBS + """<section><h2><span>+</span> Si et sobra temps (per a futures publicacions)</h2><div class="box"><ul>
<li><b>Fotos de portada</b>, canviant de samarreta: retrat somrient amb muntanya · retrat seriós · cos sencer en un mirador · assegut en una roca · assegut amb la mà al genoll · saltant una pedra (ràfega) · foto horitzontal amb tu a un costat.</li>
<li><b>Frases curtes a càmera</b> (3 s cadascuna): «Estirar abans de córrer prevé lesions?» · «Córrer destrossa els genolls?» · «Et fa mal la planta del peu quan et lleves?» · «El teu Aquil·les no vol repòs.» · «Si et fa mal, has de parar del tot?» · al final d'una baixada: «Baixes i et cremen els quàdriceps?»</li>
<li><b>Dimarts, si vas a córrer:</b> pujades i baixades de cara, de costat i els peus de prop, i un primer pla cordant-te les bambes (sèrie de Prades del gener).</li>
</ul></div></section>"""

if __name__ == "__main__":
    import re
    html_ = page("Rodatge Prades 7 des", "Prades <em>dilluns 7/12</em>",
        "Publicació per publicació: què graves, com quedarà i el text. En l'ordre de les samarretes.",
        NORMES, [], [], [], [], "", [], extra=EXTRA)
    html_ = re.sub(r'<section><h2><span>1 ·</span> Guió</h2>.*?</section>', '', html_, flags=re.S)
    html_ = re.sub(r'<section><h2><span>2 ·</span> Plans a gravar</h2>.*?</section>', '', html_, flags=re.S)
    html_ = re.sub(r'<section><h2><span>4 ·</span> Text de la publicació</h2>.*?</section>', '', html_, flags=re.S)
    html_ = html_.replace('<span class="pill set"></span>', '').replace('<dt>Va a</dt><dd></dd>', '')
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else D / "out" / "prades_7des.html"
    out.write_text(html_); print(out)
