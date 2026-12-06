"""Rodatge al gimnàs (dv 18/12): Reel «5 exercicis de força per córrer» (dt 29/12)
+ fotos per al carrusel «Els 3 pilars de la força per córrer» (dc 30/12)."""
import pathlib, sys
D = pathlib.Path(__file__).parent; sys.path.insert(0, str(D))
from lib import *
R = D / "ref"
def r(f, alt): return img(R / f, alt)
def g(f, alt): return img(f"img/{f}", alt)   # il·lustracions de la guia d'exercicis (copiades al publicar)

GANXO = "Si corres i et queixes del <b>genoll</b>, potser no necessites repòs: necessites aquests <b>cinc</b>."

CAPTION = """El teu genoll no sempre necessita repòs: potser necessita força 💪

1️⃣ Esquat pesat: la càrrega alta millora el temps i l'economia de cursa [1][2].
2️⃣ Pes mort a una cama: glutis i isquiotibials treballant a una cama, com quan corres [3].
3️⃣ Isomètric en gambada: empènyer 3–5 s a tota força. Força i tendó rotulià [4][5].
4️⃣ De frenar a rebotar: primer aprendre a aterrar, després salts reactius [6].
5️⃣ Salts a una cama: el gest més semblant a la passa de córrer [7].

Combinar força i salts és el que més millora el rendiment [2].

💬 Quin d'aquests 5 no fas mai? Digues-m'ho als comentaris.
💾 Desa't el vídeo per a la teva propera sessió.

Referències
[1] Llanos-Lagos C et al. Sports Med. 2024;54(4):895-932. doi:10.1007/s40279-023-01978-y
[2] Llanos-Lagos C et al. Sports Med. 2024;54(7):1801-33. doi:10.1007/s40279-024-02018-z
[3] Trowell D et al. Sports Med. 2020
[4] Lum D et al. Res Q Exerc Sport. 2023;94(1):263-71. doi:10.1080/02701367.2021.1969330
[5] Lazarczuk SL et al. Sports Med. 2022;52(10):2405-29. doi:10.1007/s40279-022-01695-y
[6] Eihara Y et al. Eur J Sport Sci. 2024
[7] Greenwood D et al. 2020

#forçapercórrer #running #corredors #fisioteràpia #tarragona #runningtarragona"""

REFS = ["Les referències [3], [6] i [7] es completen amb el DOI verificat abans de programar.",
        "Matís que no diem malament: els isomètrics no milloren l'economia en conjunt (Llanos-Lagos 2024) → al Reel els presentem com a força i tendó."]

GUIO = [
 ("0–3 s", "G · Tu a càmera, de cintura amunt", "<b>EL TEU GENOLL VOL FORÇA</b>", "–"),
 ("3–9 s", "C1 · Esquat amb barra", "<b>Esquat pesat</b> · càrrega alta = millor temps", "[1][2]"),
 ("9–15 s", "C2 · Pes mort romanès a una cama", "<b>Pes mort a una cama</b>", "[3]"),
 ("15–21 s", "C3 · Isomètric en gambada al multipower", "<b>Empeny 3–5 s a tota força</b>", "[4][5]"),
 ("21–29 s", "C4 · Caure i frenar → caure i rebotar → salt al calaix", "<b>De frenar a rebotar</b>", "[6]"),
 ("29–34 s", "C5 · Salts llargs alternant + peu coix", "<b>Salts a una cama</b>", "[7]"),
 ("34–38 s", "M1 · Tu corrent d'esquena pel passeig (ja el tinc)", "<b>Força + salts = el que més millora el rendiment</b> · «Desa-ho per a la teva propera sessió»", "[2]"),
]

SHOTS = [
 shot("G", "Ganxo (teleprompter: «Força»)", "Gimnàs · roba de córrer", r("pro_retrat_bracos_creuats_frontal.jpg", "Referència: de cintura amunt a càmera"),
      "Mira a càmera i, en acabar, assenyala amunt (allà hi va el títol). 3 preses.",
      "De cintura amunt, espai buit a dalt.", "Reel 0–3 s", say=GANXO),
 shot("C1", "Esquat amb barra", "Gimnàs", g("esquat_1.jpg", "Esquat: posició baixa"),
      "2–3 repeticions amb càrrega alta. Genolls en la línia dels peus, talons a terra.",
      "De 3/4 davant, cos sencer, 2 s de marge.", "Reel 3–9 s · <b>i foto de la diapositiva 4 del carrusel</b> (posició baixa)"),
 shot("C2", "Pes mort romanès a una cama", "Gimnàs", g("pesmort_1.jpg", "Pes mort a una cama"),
      "2–3 per cama, kettlebell a la mà contrària. Pelvis plana, esquena recta.",
      "De perfil, cos sencer.", "Reel 9–15 s"),
 shot("C3", "Isomètric en gambada al multipower", "Gimnàs", g("isomgambada_1.jpg", "Isomètric en gambada"),
      "Topalls posats, empeny amunt a tota força 3–5 s.",
      "De 3/4; que es vegin la barra i els topalls.", "Reel 15–21 s"),
 shot("C4", "Caure i frenar · caure i rebotar · salt al calaix", "Gimnàs", g("saltcalaix_1.jpg", "Salt al calaix"),
      "Tres clips curts (2–3 s cadascun), calaix de 30–50 cm.",
      "De 3/4, calaix i aterratge dins el pla.", "Reel 21–29 s · <b>i foto de la diapositiva 5</b> (a l'aire, saltant al calaix)"),
 shot("C5", "Salts llargs alternant + peu coix", "Gimnàs o carrer", g("bounding_1.jpg", "Salts llargs alternant"),
      "4–6 salts llargs alternant cames; després 3–4 salts a peu coix per cama.",
      "De perfil, cos sencer, que hi càpiga tot el recorregut.", "Reel 29–34 s"),
 shot("F1", "Portada del carrusel", "Gimnàs · polo Tonus", r("polo_tonus_kiprun_somriu_1.jpg", "Referència: retrat amb objecte a les mans"),
      "Amb el polo de Tonus, un disc o una kettlebell a les mans, somrient. Fes-ne també una seriosa.",
      "De cintura amunt, <b>un terç buit a dalt</b> per al títol.", "Carrusel 30/12 · diapositiva 1 (substitueix la foto del pijama negre si el contracte White Dragon no està signat)"),
 shot("F2", "Cadira a la paret", "Gimnàs · roba de córrer", r("q_paret.jpg", "Referència: cadira a la paret"),
      "Esquena a la paret, genolls a 90°, aguanta 20 s.",
      "De perfil, cos sencer.", "Carrusel 30/12 · diapositiva 3 (exemple de tendons)"),
]

HAVES = [
 have(r("b_esquena.jpg", "Corrent d'esquena"), "M1 · Corrent d'esquena pel passeig (26/11)", "Final del Reel"),
 have(r("trail_utmb_vallaran_2026_vertical.jpg", "Trail"), "M2 · Foto de trail (UTMB Vall d'Aran)", "Diapositiva 8 del carrusel (ja feta, sense telèfons)"),
 have(r("q_esquat.jpg", "Il·lustració 3D"), "M3 · Il·lustracions 3D actuals", "Es queden al carrusel si no hi ha fotos noves"),
]

EXTRA = """<section><h2><span>+</span> Carrusel del dc 30/12: què canvia amb les fotos</h2><div class="tw"><table>
<thead><tr><th>Diap.</th><th>Ara</th><th>Amb el rodatge</th></tr></thead><tbody>
<tr><td>1</td><td>Foto amb pijama negre (cal el contracte White Dragon)</td><td><b>F1</b> amb el polo de Tonus</td></tr>
<tr><td>2 i 6</td><td>Icones 3D</td><td>Retalls de F2, C1 i C4</td></tr>
<tr><td>3</td><td>«Exemple» 3D cadira a la paret</td><td><b>F2</b></td></tr>
<tr><td>4</td><td>«Exemple» 3D esquat</td><td>Fotograma de <b>C1</b></td></tr>
<tr><td>5</td><td>«Exemple» 3D salts</td><td>Fotograma de <b>C4</b></td></tr>
<tr><td>8</td><td>Contactes</td><td>Ja canviat (2/12): «Comenta FORÇA», sense telèfons</td></tr>
</tbody></table></div><p class="lead">Si el 18/12 no es pot gravar, el carrusel es publica igualment amb les il·lustracions 3D: ja està programat.</p></section>"""

PROMPTER = [("G", "Ganxo", "0–3 s", "", "", GANXO, "Mira a càmera i assenyala amunt al final.", "")]

if __name__ == "__main__":
    html_ = page("Rodatge força al gimnàs",
        "Rodatge <em>força al gimnàs</em>",
        "Dv 18/12 a les 13:00 · ~40 min · roba de córrer (i el polo de Tonus per a F1) · Reel «5 exercicis de força per córrer» (dt 29/12) + 2 fotos per al carrusel «Els 3 pilars de la força» (dc 30/12).",
        NORMES_BASE + ["Exercicis: cos sencer i 2 s de marge abans i després de cada clip.", "Material: barra i discos, kettlebell, multipower amb topalls, calaix de 30–50 cm."],
        GUIO, ["Temps", "Imatge", "Text a pantalla", "Ref."], SHOTS, HAVES, CAPTION, REFS, extra=EXTRA)
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else D / "forca.html"
    out.write_text(html_); print(out, len(html_), "car. peu:", len(CAPTION))
