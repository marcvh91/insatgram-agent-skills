"""Rodatge dv 8/01: Reel «Pliometria per córrer» (dl 11/01) + Reel «Core en posició de córrer» (dl 18/01).
Format graella 2×4 (clips horitzontals)."""
import pathlib, sys
D = pathlib.Path(__file__).parent; sys.path.insert(0, str(D))
from lib import *
R = D / "ref"
def g(f, alt): return img(f"img/{f}", alt)

PLIO = [  # codi, nom, img, què fas, enquadra
 ("PL1", "Salts de turmell", "pogo_1.jpg", "Salts petits i ràpids sobre la punta dels peus, genolls gairebé estirats.", "De 3/4 · 4 s"),
 ("PL2", "Salt de corda", "corda_1.jpg", "Salt petit; la corda passa per sota dels peus, colzes a prop del cos.", "De 3/4 · 4 s"),
 ("PL3", "Caure i frenar", "caurefrenar_1.jpg", "Des del calaix, aterra amb les dues cames i aguanta 2 s quiet.", "De 3/4 · calaix dins el pla"),
 ("PL4", "Peu coix endavant", "peucoix_1.jpg", "3 salts endavant aterrant amb la mateixa cama.", "De perfil"),
 ("PL5", "Salt en gambada alternant", "gambada_1.jpg", "Salta i canvia de cama a l'aire, 3–4 salts.", "De 3/4"),
 ("PL6", "Salts de tanca a una cama", "tanca_1.jpg", "2–3 tanques baixes (20–30 cm) a una cama.", "De 3/4"),
 ("PL7", "Caure i rebotar", "cauererebotar_1.jpg", "Del calaix, rebota amunt amb el contacte més curt possible.", "De 3/4"),
 ("PL8", "Salts llargs alternant", "bounding_1.jpg", "4–6 salts llargs alternant cames.", "De perfil, recorregut sencer"),
]
CORE = [
 ("CO1", "Llenyataire amb goma", "llenyataire_1.jpg", "Un genoll a terra, estira la goma en diagonal; el gir surt del tronc.", "De 3/4 · 2–3 rep."),
 ("CO2", "Pallof dret a una cama", "pallof_1.jpg", "A una cama, braços endavant 2 s sense deixar-te girar.", "De cara"),
 ("CO3", "Planxa lateral aixecant la cama", "planxalat_1.jpg", "Aixeca la cama de dalt sense que el maluc caigui.", "De cara · 3 rep."),
 ("CO4", "Marxa amb pes a una mà", "marxapes_1.jpg", "Genoll contrari a 90° sense inclinar-te cap al pes.", "De cara · 4 passes"),
 ("CO5", "Swing amb kettlebell", "swing_1.jpg", "Estén el maluc amb força; la kettlebell puja per inèrcia.", "De perfil · 3 rep."),
 ("CO6", "Planxa passant la kettlebell", "planxakb_1.jpg", "Passa-la per sota del cos sense girar el maluc.", "De costat · 2 passades"),
 ("CO7", "Escalador lent amb goma", "escalador_1.jpg", "Genoll al pit lentament contra la goma.", "De costat · 4 rep."),
 ("CO8", "Marxa amb kettlebell al pit", "marxagoblet_1.jpg", "Genoll a 90°, tronc recte.", "De cara · 4 passes"),
]
IMGS = [x[2] for x in PLIO + CORE]

SHOTS = ([shot(c, n, "Pliometria · horitzontal", g(f, n), do, fr, f"Reel pliometria (dl 11/01) · casella {i+1}") for i, (c, n, f, do, fr) in enumerate(PLIO)] +
         [shot(c, n, "Core · horitzontal", g(f, n), do, fr, f"Reel core (dl 18/01) · casella {i+1}") for i, (c, n, f, do, fr) in enumerate(CORE)])

GUIO = [
 ("Pliometria", "0–1,5 s", "Graella + franja lima <b>PLIOMETRIA PER CÓRRER</b> (portada)", "–"),
 ("Pliometria", "1,5–12 s", "Els 8 clips en bucle, de suau a intens, amb etiqueta", "[1]–[6]"),
 ("Pliometria", "12–16 s", "«Millora el temps en 2–5 km i l'economia» · «Més de 7 setmanes, 2 dies/setmana» · «De suau a intens» · <b>«Desa-ho per al teu proper entrenament»</b> (sense contactes)", "[7][8][9]"),
 ("Core", "0–1,5 s", "Graella + franja lima <b>CORE EN POSICIÓ DE CÓRRER</b> (portada)", "–"),
 ("Core", "1,5–12 s", "Els 8 clips en parelles (moviment · anti-moviment)", "–"),
 ("Core", "12–16 s", "«Sol, no et fa més ràpid» · «Dins d'un programa: −47 % lesions, 2–4 cops/setmana, 15–30 min» · <b>«Desa-ho per al teu proper entrenament»</b> (sense contactes)", "[1][3]"),
]

CAPTION = """PLIOMETRIA (dl 11/01) · esborrany
Saltar també és entrenar per córrer 🦘 8 exercicis, de suau a intens.
La pliometria millora el temps en 2–5 km i l'economia de cursa [7][8], amb més de 7 setmanes i 2 dies per setmana [9].
💬 Quin fas ja? Digues-m'ho als comentaris.
💾 Desa-ho per al teu proper entrenament.

CORE (dl 18/01) · esborrany
Core per córrer: dret, a una cama i resistint girs 🧱
Sol, no et fa més ràpid [1]. Però un assaig amb 264 corredors populars: fer 2–4 cops per setmana 15–30 min d'exercicis de core, flexibilitat i control del moviment va reduir les lesions un 47 % en 9 mesos [3].
💬 Quin d'aquests no has fet mai?
💾 Desa-ho per al teu proper entrenament.

(Les referències completes amb DOI s'afegeixen al muntatge, abans de programar.)"""

REFS = ["Pliometria: [1] Engeroff 2023 · [2] García-Pinillos 2020 · [3] Eihara 2024 · [4] Lum 2022 · [5] Eihara 2026 · [6] Greenwood 2020 · [7] Ramírez-Campillo 2021 · [8] Llanos-Lagos 2024 · [9] Dudagoitia Barrio 2023",
        "Core: [1] Dong 2023 · [2] Leppänen 2024 · [3] Naderi 2026 doi:10.1080/15438627.2025.2558950",
        "Matís: «caure i frenar» no té estudis propis en corredors (és el pas previ); el core es presenta com a programa en conjunt, no exercici per exercici."]

HAVES = []

if __name__ == "__main__":
    html_ = page("Rodatge pliometria i core",
        "Rodatge <em>pliometria + core</em>",
        "Dv 8/01 a les 13:00 · ~45 min · roba de córrer · 16 clips per a dos Reels en graella: pliometria (dl 11/01) i core (dl 18/01).",
        ["Mòbil <b>HORITZONTAL</b> al trípode, a l'altura del maluc i a 3–4 m: cada clip va en una casella apaïsada.",
         "Cos sencer i material dins del pla; mateix fons i llum per a tots.",
         "3–4 s per clip (2–3 repeticions) i 1 s de marge abans i després.",
         "Material: calaix, tanques baixes, corda, gomes, kettlebell.",
         "Envia cada clip adjuntat al xat."],
        GUIO, ["Reel", "Temps", "Pantalla", "Ref."], SHOTS, HAVES, CAPTION, REFS)
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else D / "plio_core.html"
    out.write_text(html_); print(out, len(html_))
