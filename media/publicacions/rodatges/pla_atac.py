"""Rodatge del carrusel «Pla d'atac: com començar a córrer des de zero» (es publica dc 16/12)."""
import pathlib, sys
D = pathlib.Path(__file__).parent; sys.path.insert(0, str(D))
from lib import *
R = D / "ref"
def r(f, alt): return img(R / f, alt)

CAPTION = """Vols començar a córrer aquest 2027 i no saps per on començar? 🏃

ABANS DE COMENÇAR
❤️ Més de 35 anys i factors de risc cardiovascular o símptomes? Revisió mèdica abans de fer exercici intens [1].
🩹 Les lesions que ja has tingut són el factor de risc que més es repeteix: explica-les al teu fisio [2].

EL PLA
🚶 Comença alternant caminar i córrer: qui comença es lesiona més que qui ja té experiència [3].
📅 Els programes per començar duren entre 9 i 12 setmanes [4][5]. En un assaig de 12 setmanes: 3 sessions de 30 min per setmana alternant caminar i córrer, amb una mica més de córrer cada setmana [5].
🧩 No hi ha cap progressió perfecta demostrada [6], i els plans massa rígids s'abandonen més [4]: ajusta-la a com respon el teu cos.

LES DUES REGLES
📏 Cap sortida més d'un 10 % més llarga que la teva sortida més llarga dels últims 30 dies [7].
🔁 Mínim 2 sortides per setmana: amb menys, més lesions [8].

I LA FORÇA?
💪 Un programa de força de maluc i core guiat va reduir un 39 % les lesions per sobrecàrrega en corredors que començaven [9].

A la consulta: valoro lesions prèvies, força i càrrega actual, pauto la progressió a mida i hi sumo força guiada, ajustant-ho cada setmana.

💬 Comenta «CÓRRER» si comences aquest gener.
💾 Desa't el carrusel per tenir el pla a mà.

Referències
[1] Pelliccia A et al. Eur Heart J. 2021;42(1):17-96. doi:10.1093/eurheartj/ehaa605
[2] van Poppel D et al. J Sport Health Sci. 2021;10(1):14-28. doi:10.1016/j.jshs.2020.06.006
[3] Kemler E et al. BMJ Open Sport Exerc Med. 2022;8(1):e001255. doi:10.1136/bmjsem-2021-001255
[4] Relph N et al. Int J Environ Res Public Health. 2023;20(17):6682. doi:10.3390/ijerph20176682
[5] Neason C et al. Br J Sports Med. 2025;59(2):99-108. doi:10.1136/bjsports-2024-108245
[6] Fredette A et al. J Athl Train. 2022;57(7):650-71. doi:10.4085/1062-6050-0195.21
[7] Frandsen JSB et al. Br J Sports Med. 2025. doi:10.1136/bjsports-2024-109380
[8] Abrahamson J et al. Scand J Med Sci Sports. 2025;35(1):e70004. doi:10.1111/sms.70004
[9] Leppänen M et al. Br J Sports Med. 2024;58(13):722-32. doi:10.1136/bjsports-2023-107926

#running #començaracórrer #fisioteràpia #tarragona #runningtarragona #campdetarragona"""

REFS = [
 "Pelliccia 2021 · guia ESC de cardiologia de l'esport (diap. 2)",
 "van Poppel 2021 · revisió sistemàtica, factors de risc (diap. 3)",
 "Kemler 2022 · els que comencen es lesionen més (diap. 4)",
 "Relph 2023 · Couch-to-5k de 9 setmanes: abandonament per lesió i disseny rígid (diap. 5 i 7)",
 "Neason 2025 · assaig de 12 setmanes, 3 × 30 min caminar-córrer (diap. 5 i 6). <b>Matís:</b> eren adults amb mal d'esquena crònic; és l'assaig recent més clar amb aquest format.",
 "Fredette 2022 · revisió sistemàtica: no hi ha una progressió òptima demostrada (diap. 7)",
 "Frandsen 2025 · regla del 10 % sobre la sortida més llarga del mes (diap. 8)",
 "Abrahamson 2025 · menys de 2 sortides/setmana, més lesions (diap. 8)",
 "Leppänen 2024 · força de maluc i core guiada, −39 % lesions per sobrecàrrega (diap. 9)",
]

def T(s): return f"<b>{s}</b>"
NEW = '<span class="tag">nou</span>'; OLD = '<span class="tag old">ja el tinc</span>'
GUIO = [
 ("1", T("PLA D'ATAC: COM COMENÇAR A CÓRRER DES DE ZERO"), "Portada amb el títol a dalt", f"{NEW} P1"),
 ("2", T("ABANS: EL COR"), "Més de 35 anys i factors de risc o símptomes → revisió mèdica [1]", f"{NEW} P2"),
 ("3", T("ABANS: LESIONS PRÈVIES"), "El factor de risc que més es repeteix: explica-les al teu fisio [2]", f"{NEW} P3"),
 ("4", T("COMENÇA CAMINANT I CORRENT"), "Els que comencen es lesionen més que els experimentats [3]", f"{OLD} M1 + M2"),
 ("5", T("QUANT DE TEMPS? 9–12 SETMANES"), "Durada dels programes per començar [4][5] + línia de 12 setmanes", f"{OLD} M3"),
 ("6", T("COM? 3 × 30 MIN PER SETMANA"), "Alternant caminar i córrer; cada setmana una mica més de córrer [5] + gràfic de barres", f"{NEW} P4"),
 ("7", T("AJUSTA-HO A TU"), "Cap progressió perfecta demostrada [6]; massa rígid = més abandonament [4] + exemple orientatiu (setm. 1–3: 1' córrer / 2' caminar ×8 · 4–6: 3'/1' ×6 · 7–9: 8'/1' ×3 · 10–12: 20–30' seguits)", f"{NEW} P5"),
 ("8", T("LES 2 REGLES"), "Cap sortida &gt;10 % més llarga que la més llarga del mes [7] · mínim 2 sortides/setmana [8]", f"{NEW} P6"),
 ("9", T("FORÇA GUIADA"), "Maluc i core guiats: −39 % lesions per sobrecàrrega en qui comença [9]", f"{NEW} P7 (o {OLD} M4)"),
 ("10", T("COM HO TREBALLO A LA CONSULTA"), "1) Valoro lesions, força i càrrega · 2) Pauto la progressió a mida · 3) Força guiada i ajust setmanal · «Comenta CÓRRER»", f"{NEW} P8 + P3 + P4"),
]

SHOTS = [
 shot("P1", "Portada", "Consulta · polo", r("polo_tonus_kiprun_somriu_1.jpg", "Referència: amb la bamba a les mans"),
      "Dret, amb unes bambes a les mans o cordant-te-les. Fes-ne una seriosa i una somrient.",
      "De cintura amunt, centrat, amb <b>un terç buit a dalt</b> per al títol.", "Diapositiva 1"),
 shot("P2", "El cor", "Consulta · polo", ph("Dos dits al coll o al canell, mirant el rellotge"),
      "Pren-te el pols: dos dits al coll (o al canell) mirant el rellotge, cara concentrada.",
      "Pla mitjà (pit amunt). Espai a dalt.", "Diapositiva 2"),
 shot("P3", "Valoració de lesions", "Consulta · polo", r("tonus_camilla_tauleta_serios.jpg", "Referència: a la camilla"),
      "Un company/a assegut a la camilla i tu explorant-li el genoll amb les mans. Si no hi ha ningú, ja tinc la foto de la tauleta a la camilla.",
      "De 3/4. <b>La cara del company fora de pla</b> (només cames). Tu mirant el genoll.", "Diapositives 3 i 10"),
 shot("P4", "Planificant", "Consulta · polo", ph("Mans escrivint el pla a la llibreta, vist des de dalt"),
      "Escriu a la llibreta: «Set. 1 · 1' córrer / 2' caminar ×8». Grava les mans des de dalt i després un pla mitjà teu escrivint.",
      "Zenital (mòbil des de dalt) + pla mitjà.", "Diapositives 6 i 10"),
 shot("P5", "Explicant", "Consulta · polo", ph("Mirant a càmera amb una mà oberta, com explicant"),
      "Mira a càmera amb una mà oberta, com si expliquessis el pla; la tauleta a l'altra mà.",
      "De cintura amunt, una mica a un costat (deixa lloc per a la taula de l'exemple).", "Diapositiva 7"),
 shot("P6", "El rellotge", "Consulta · polo", ph("Primer pla del canell amb el rellotge GPS"),
      "Toca la pantalla del rellotge GPS com si miressis la sortida més llarga del mes.",
      "Primer pla del canell; la teva cara desenfocada al fons.", "Diapositiva 8"),
 shot("P7", "Força guiada", "Consulta · polo", r("s_planxa.jpg", "Referència: planxa lateral a la consulta"),
      "Un company/a fa pont de glutis o planxa lateral i tu li corregeixes el maluc amb la mà. Si estàs sol, ja tinc la teva planxa lateral a contrallum (M4).",
      "De costat, cos sencer del company; tu agenollat al costat.", "Diapositiva 9"),
 shot("P8", "Tancament", "Consulta · polo", r("tonus_camilla_bracos_creuats.jpg", "Referència: retrat a la consulta"),
      "Retrat somrient, braços creuats o recolzat a la camilla.",
      "De cintura amunt, espai a dalt.", "Diapositiva 10"),
]

HAVES = [
 have(r("b_caminant.jpg", "Arribant pel passeig"), "M1 · Arribant pel passeig (26/11)", "Diapositiva 4"),
 have(r("b_cara.jpg", "Corrent cap a càmera"), "M2 · Corrent cap a càmera, palmeres", "Diapositiva 4"),
 have(r("b_esquena.jpg", "Corrent d'esquena"), "M3 · Corrent d'esquena pel passeig", "Diapositiva 5"),
 have(r("s_planxa.jpg", "Planxa lateral"), "M4 · Planxa lateral a contrallum", "Diapositiva 9 si no hi ha company"),
 have(r("running_banc_genoll_dolor_camera.jpg", "Banc, mà al genoll"), "M5 · Al banc amb la mà al genoll", "Recurs per a lesions"),
]

NOTES = "<b>Abans de gravar:</b> mira l'exemple orientatiu de la diapositiva 7 (setmanes i minuts). No surt de cap estudi concret, és pauta clínica teva: canvia-ho si ho fas diferent."

if __name__ == "__main__":
    html_ = page("Rodatge Pla d'atac",
        "Rodatge <em>Pla d'atac: començar a córrer</em>",
        "Dc 9/12 a les 13:00 a la consulta · ~20 min · polo de Tonus · 8 plans (fotos) · es publica el dc 16/12 a les 10:00 (carrusel de 10 diapositives).",
        NORMES_BASE + ["Si et falta un company per a P3 i P7, fes-les igualment amb el que hi hagi: tinc alternatives del banc (secció 3)."],
        GUIO, ["#", "Títol", "Missatge (ref.)", "Imatge"], SHOTS, HAVES, CAPTION, REFS, NOTES)
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else D / "pla_atac.html"
    out.write_text(html_); print(out, len(html_), "car. peu:", len(CAPTION))
