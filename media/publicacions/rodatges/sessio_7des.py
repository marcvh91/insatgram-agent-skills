"""Sessió de rodatge dl 7/12 (reserva dt 8/12): Reel «4 errors» (dc 9/12), Reel «3 regles» (dv 11/12)
i ganxo del Reel promo (dv 18/12). Estàndard nou: segon 0 = tu, títol ≤ 5 paraules, 15–20 s, subtítols."""
import pathlib, sys
D = pathlib.Path(__file__).parent; sys.path.insert(0, str(D))
from lib import *
R = D / "ref"
def r(f, alt): return img(R / f, alt)

CAP_ERR = """4 errors que fa gairebé tothom que comença a córrer 👇

1️⃣ Allargar de cop: una sortida més d'un 10 % més llarga que la teva més llarga del mes ja augmenta el risc de lesió [1].
2️⃣ Oblidar les lesions d'abans: és el factor de risc que més es repeteix [2].
3️⃣ Córrer un sol dia per setmana: amb menys de 2 sortides, més lesions [3].
4️⃣ Triar la bamba «pel tipus de peu»: cap estudi demostra que funcioni [4]. Tria la més còmoda [5].

💬 Quin d'aquests fas tu? Digues-m'ho als comentaris.
💾 Guarda't el vídeo i passa'l a qui està començant.

Referències
[1] Frandsen JSB et al. Br J Sports Med. 2025. doi:10.1136/bjsports-2024-109380
[2] van Poppel D et al. J Sport Health Sci. 2021;10(1):14-28. doi:10.1016/j.jshs.2020.06.006
[3] Abrahamson J et al. Scand J Med Sci Sports. 2025;35(1):e70004. doi:10.1111/sms.70004
[4] Relph N et al. Cochrane Database Syst Rev. 2022. doi:10.1002/14651858.CD013368.pub2
[5] Malisoux L et al. Eur J Sport Sci. 2025. doi:10.1002/ejsc.70063

#running #corredors #comencaracorrer #fisioterapia #tarragona #campdetarragona"""

CAP_REG = """Vols començar a córrer al gener? 3 regles perquè no et lesionis 👇

1️⃣ Comença alternant caminar i córrer: qui comença es lesiona més que qui ja té experiència [1].
2️⃣ Dona-li temps: els programes per començar duren de 9 a 12 setmanes [2][3].
3️⃣ Afegeix força: en corredors que començaven, un programa de força guiat va reduir un 39 % les lesions per sobrecàrrega [4].

📌 Dimarts publico la guia completa pas a pas al perfil.
💾 Desa't el vídeo i envia'l a qui vulgui començar amb tu.

Referències
[1] Kemler E et al. BMJ Open Sport Exerc Med. 2022;8(1):e001255. doi:10.1136/bmjsem-2021-001255
[2] Relph N et al. Int J Environ Res Public Health. 2023;20(17):6682. doi:10.3390/ijerph20176682
[3] Neason C et al. Br J Sports Med. 2025;59(2):99-108. doi:10.1136/bjsports-2024-108245
[4] Leppänen M et al. Br J Sports Med. 2024;58(13):722-32. doi:10.1136/bjsports-2023-107926

#running #corredors #comencaracorrer #fisioterapia #tarragona #campdetarragona"""

GUIO = [
 ("<b>A · 4 errors</b> (dc 9/12)", "0–3 s", "E1 tu entrant al pla, 4 dits", "<b>4 ERRORS DE PRINCIPIANT</b>"),
 ("A", "3–7 s", "E2 · dit 1 → passeig corrent", "1 · Allargar de cop (+10 %)"),
 ("A", "7–11 s", "E3 · dit 2 → foto al banc, mà al genoll", "2 · Oblidar lesions d'abans"),
 ("A", "11–15 s", "E4 · dit 3 → llibreta R1", "3 · Un sol dia per setmana"),
 ("A", "15–20 s", "E5 · dit 4, bamba a la mà", "4 · Bamba «pel tipus de peu»"),
 ("A", "20–21 s", "Congelat del teu somriure", "Quin fas tu? 👇"),
 ("<b>B · 3 regles</b> (dv 11/12)", "0–3 s", "T1 tu a càmera, 3 dits", "<b>COMENÇAR SENSE LESIONAR-TE</b>"),
 ("B", "3–7 s", "T2 → passeig caminant/corrent", "1 · Camina i corre"),
 ("B", "7–11 s", "T3 → calendari / llibreta", "2 · 9–12 setmanes"),
 ("B", "11–16 s", "T4 → planxa (25/11)", "3 · Força: −39 % lesions"),
 ("B", "16–18 s", "T5 assenyalant avall", "Guia completa dimarts 👇"),
 ("<b>C · Promo</b> (dv 18/12)", "0–2 s", "H1 tu a càmera", "<b>VOLS CÓRRER I NO SAPS COM?</b>"),
]

N = "Pla A · 1,5 m, cintura amunt"
SHOTS = [
 shot("E1", "Ganxo errors", N, r("polo_tonus_kiprun_somriu_1.jpg", "Cintura amunt a càmera"),
      "Entres caminant ja parlant i a «quatre» ensenyes 4 dits.", "Espai buit a dalt del cap.", "Reel A, segon 0",
      "Quatre errors que fa <b>gairebé tothom</b> que comença a córrer."),
 shot("E2", "Error 1", N, r("polo_tonus_kiprun_somriu_1.jpg", "Cintura amunt"),
      "Dit 1. Ràpid, sense pausa.", "Igual que E1.", "Reel A", "U: allargar de cop. Més d'un <b>deu per cent</b> ja és risc."),
 shot("E3", "Error 2", "Pla B · 1 m, 45°", r("tonus_camilla_tauleta_serios.jpg", "Pla de 45 graus"),
      "Dit 2, cara seriosa.", "Més a prop, girat 45°.", "Reel A", "Dos: oblidar les <b>lesions d'abans</b>."),
 shot("E4", "Error 3", N, r("polo_tonus_kiprun_somriu_1.jpg", "Cintura amunt"),
      "Dit 3. A «dos o tres», ensenya 2 i 3 dits.", "Igual que E1.", "Reel A", "Tres: córrer <b>un sol dia</b>. Millor dos o tres."),
 shot("E5", "Error 4", "Pla B · 1 m, 45°", r("tonus_camilla_tauleta_somriu.jpg", "Bamba a la mà"),
      "Dit 4 amb una bamba a la mà; a «la més còmoda», somrius.", "Bamba a l'altura del pit.", "Reel A",
      "Quatre: triar la bamba <b>pel peu</b>. Tria la <b>més còmoda</b>."),
 shot("T1", "Ganxo 3 regles", N, r("polo_tonus_kiprun_somriu_1.jpg", "Cintura amunt"),
      "Ja en moviment; a «tres» ensenyes 3 dits.", "Espai buit a dalt.", "Reel B, segon 0",
      "Vols començar a córrer al gener? <b>Tres regles</b> perquè no et lesionis."),
 shot("T2", "Regla 1", N, r("polo_tonus_kiprun_somriu_1.jpg", "Cintura amunt"),
      "Dit 1.", "Igual.", "Reel B", "U: comença <b>alternant caminar i córrer</b>."),
 shot("T3", "Regla 2", N, r("polo_tonus_kiprun_somriu_1.jpg", "Cintura amunt"),
      "Dit 2.", "Igual.", "Reel B", "Dos: dona-li <b>de nou a dotze setmanes</b>."),
 shot("T4", "Regla 3", "Pla B · 1 m, 45°", r("tonus_camilla_tauleta_serios.jpg", "Pla de 45 graus"),
      "Dit 3, mà al genoll a «lesions».", "Més a prop, 45°.", "Reel B",
      "Tres: <b>força</b>. En principiants va reduir un <b>39 %</b> les lesions per sobrecàrrega."),
 shot("T5", "Tancament", N, r("polo_tonus_kiprun_somriu_1.jpg", "Assenyalant avall"),
      "Somrius i assenyales avall.", "Igual.", "Reel B, final", "La guia completa, <b>dimarts</b> al meu perfil."),
 shot("H1", "Ganxo promo", N, r("polo_tonus_kiprun_somriu_1.jpg", "Pregunta a càmera"),
      "Pregunta directa, cella aixecada; 1 s quiet després.", "Espai buit a dalt.", "Reel promo dv 18/12, segon 0",
      "Fa temps que vols córrer… i <b>no saps per on començar</b>?"),
 shot("R1", "Llibreta (recurs)", "Zenital", ph("Mòbil des de dalt"),
      "Escrius «Dl 20' · Dc 20' · Ds 30'». 6 s. Sense parlar.", "Vista des de dalt.", "Reels A i B"),
]

HAVES = [
 have(r("b_mar.jpg", "Corrent al passeig"), "Corrent al passeig (26/11)", "E2 i T2"),
 have(r("running_banc_genoll_dolor_camera.jpg", "Al banc, mà al genoll"), "Al banc amb mà al genoll (26/11)", "E3"),
 have(r("s_planxa.jpg", "Planxa"), "Planxa (25/11)", "T4"),
 have(r("b_caminant.jpg", "Caminant"), "Caminant al passeig", "T2"),
]

NORMES = [
 "<b>Segon 0 = tu ja parlant i en moviment.</b> Mai comencis quiet ni amb «hola».",
 "<b>Frases curtes, ritme ràpid</b> (+30 % d'energia). Cada clip ≤ 4 s. Si t'equivoques, repeteix-la sencera.",
 "Polo de Tonus. Mòbil vertical al trípode, càmera del darrere 1×, bloqueig AE/AF a la cara, llum de cara.",
 "3 preses de cada clip. <a href=\"https://claude.ai/artifact/R7YG1p1joGQxv3WmdBRCzw\" style=\"color:var(--lime)\">Obre el teleprompter</a>",
 "Jo hi poso <b>subtítols paraula per paraula</b> i el títol (≤ 5 paraules) a dalt, mai sobre la cara.",
 "Envia cada clip adjuntat al xat. Temps total: ~20 min.",
]

EXTRA = """<section><h2><span>+</span> Per què així</h2><div class="box"><ul>
<li>Els Reels que obren amb text sol perden el 70 % de la gent als 3 s; amb tu parlant, el 50 %.</li>
<li>La gent mira 6–11 s de mitjana: per això 20 s i una idea per clip.</li>
<li>El Reel B anuncia el carrusel del dimarts 15/12: sèrie, la gent torna al perfil.</li></ul></div></section>"""

if __name__ == "__main__":
    html_ = page("Rodatge dl 7 des", "Rodatge <em>dl 7/12 · 13:00</em>",
        "A la consulta · reserva dt 8/12 · 3 Reels en una sola sessió: «4 errors» (dc 9/12), «3 regles» (dv 11/12) i el ganxo del promo (dv 18/12).",
        NORMES, GUIO, ["Reel", "Temps", "Imatge", "Text a pantalla"], SHOTS, HAVES,
        "── REEL A · 4 errors (dc 9/12) ──\n\n" + CAP_ERR + "\n\n── REEL B · 3 regles (dv 11/12) ──\n\n" + CAP_REG, [],
        extra=EXTRA)
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else D / "out" / "sessio_7des.html"
    out.write_text(html_); print(out, len(CAP_ERR), len(CAP_REG))
