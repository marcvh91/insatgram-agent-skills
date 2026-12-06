"""Pla de rodatge de trail a Prades (23–25 i 27–30/12/2026). Banc de material per a publicacions futures."""
import pathlib, sys, html
D = pathlib.Path(__file__).parent; sys.path.insert(0, str(D))
e = html.escape

ROBA = {"A": "Roba A · samarreta clara + mallot curt", "B": "Roba B · samarreta fosca + armilla d'hidratació",
        "C": "Roba C · tallavents o jaqueta de color viu", "D": "Roba D · màniga llarga tèrmica + mallot llarg"}

# codi, títol, què fas, com gravar (V vertical · H horitzontal · CL càmera lenta), per a què serveix
DIES = [
 ("dc23", "Dc 23/12", "Pujades", "A", "Tria una pujada dreta i una de suau, amb sender net.", [
  ("U1", "Pujada corrent de cara", "Puja corrent cap a la càmera, passa curta i ràpida.", "V · mòbil a terra o a l'altura del genoll, 10 s", "Reels de tècnica en pujada, ganxos"),
  ("U2", "Pujada caminant ràpid", "Mans als genolls i després braços actius, ritme fort.", "V · de costat a 3 m, 10 s", "«Caminar també és entrenar»: quan caminar és més eficient que córrer"),
  ("U3", "Pujada amb bastons", "Bastons coordinats amb les cames.", "V i H · de 3/4 davant, 10 s", "Peces sobre bastons i curses llargues"),
  ("U4", "Peus en pujada", "Passa curta, peu sota el cos.", "V · CL · primer pla dels peus, de costat, 5 s", "Tècnica de recolzament, cadència"),
  ("U5", "Pujada des de dalt", "Tu pujant cap a la càmera que és a dalt de tot.", "V · pla obert, 10 s", "Portades i ganxos amb paisatge"),
  ("U6", "Arribada a dalt", "Arribes, respires, mires el paisatge, somrius.", "V · de cintura amunt, 6 s", "Tancaments, stories, motivació"),
  ("U7", "Esprints curts en pujada", "3 esprints de 8–10 s amb recuperació caminant.", "H · de costat a 5 m (graella)", "Reel de pliometria/potència en pujada"),
 ]),
 ("dj24", "Dj 24/12", "Baixades", "B", "Tria una baixada tècnica (pedra) i una de corredora (pista).", [
  ("B1", "Baixada tècnica de cara", "Baixes cap a la càmera, passos curts i ràpids.", "V · mòbil a terra al final de la baixada, 10 s", "Reels de tècnica en baixada"),
  ("B2", "Peus en baixada tècnica", "Peus sobre pedres, cadència alta.", "V · CL · primer pla de peus, 5 s", "Recolzament en baixada, turmells"),
  ("B3", "Baixada corredora", "Baixada ràpida per pista, braços oberts per equilibri.", "V · de costat a 5 m, 10 s", "Excèntric i quàdriceps, agulletes"),
  ("B4", "Baixada «malament» vs «bé»", "1a presa: frenant de talons, cos enrere. 2a: cos endavant, passes curtes.", "V · mateix pla per a les dues preses, 8 s cadascuna", "Reel comparatiu (error vs correcte)"),
  ("B5", "Baixada des de darrere", "Corres baixada allunyant-te de la càmera.", "V · darrere teu, 10 s", "Transicions i finals"),
  ("B6", "Genolls en baixada", "Flexió del genoll a cada passa.", "V · CL · de costat a l'altura del genoll, 5 s", "Genoll, dolor rotulià, cintilla"),
 ]),
 ("dv25", "Dv 25/12", "Pla i estil de vida (dia tranquil)", "C", "Sortida suau. Plans curts, molt estètics.", [
  ("P1", "Corrent en pla amb paisatge", "Corres per un tram pla i obert.", "V i H · pla molt obert, tu petit, 10 s", "Fons de portades i carrusels"),
  ("P2", "Cordar-se les bambes", "Cordes les bambes assegut en una roca.", "V · primer pla de mans, 6 s", "Inicis de Reels, «comencem»"),
  ("P3", "Preparar la motxilla", "Poses aigua, gel i tallavents a l'armilla.", "V · zenital (des de dalt), 8 s", "Preparació de curses, nutrició"),
  ("P4", "Beure i menjar", "Beus de la flascó i obres un gel mentre camines.", "V · de 3/4, 6 s", "Hidratació i nutrició en trail"),
  ("P5", "Mirar el rellotge", "Consultes el rellotge en ple trote.", "V · primer pla del canell, 4 s", "Càrrega, ritme, regla del 10 %"),
  ("P6", "Sortida o posta de sol", "Silueta corrent a contrallum.", "V i H · contrallum, 10 s", "Portades, tancaments, stories"),
  ("P7", "Pas per l'entorn de Prades", "Corres per un carrer o camí del poble (pedra vermella).", "V · 8 s", "Identitat local, Camp de Tarragona"),
 ]),
 ("dg27", "Dg 27/12", "Força i salts a la muntanya", "D", "Busca una roca estable i un tram de pujada curt.", [
  ("F1", "Salts en pujada", "Salts llargs alternant cames costa amunt, 6 salts.", "H · de costat a 4 m", "Reel de pliometria, graella"),
  ("F2", "Peu coix en pujada", "3 salts a una cama costa amunt, cada cama.", "H · de costat", "Pliometria a una cama"),
  ("F3", "Pujar a la roca a una cama", "Step-up a una roca de 40 cm, 5 per cama.", "V · de 3/4", "Força a una cama, genoll"),
  ("F4", "Talons a la roca", "Elevacions de taló a una cama a la vora d'una roca.", "V · de costat, primer pla del turmell", "Aquil·les, bessó, sòleo"),
  ("F5", "Esquat búlgar a la roca", "Peu del darrere sobre la roca, 5 per cama.", "V · de costat", "Força per córrer, glutis"),
  ("F6", "Planxa lateral a terra", "Planxa lateral aixecant la cama, amb paisatge al fons.", "H · de costat", "Core, cintilla, gluti mitjà"),
  ("F7", "Caure i frenar d'una roca", "Baixes d'un salt d'una roca baixa i aguantes 2 s.", "V · de 3/4", "Aterratges, prevenció"),
 ]),
 ("dl28", "Dl 28/12", "Clips teus a càmera (sense text)", "A o B", "Mòbil al trípode o a una roca, de cintura amunt, espai buit a dalt.", [
  ("C1", "Assenyalant amunt", "Mires a càmera i assenyales amunt (allà hi anirà un títol).", "V · 4 s · 3 preses", "Ganxos de qualsevol Reel"),
  ("C2", "Assentint / no", "Fas «sí» amb el cap i, en una altra presa, «no» amb el dit.", "V · 3 s cadascun", "Mites i veritats"),
  ("C3", "Cara de cansament", "Arribes esbufegant, mans als genolls, i després somrius.", "V · 6 s", "Humor, ganxos, càrrega"),
  ("C4", "Comptar amb els dits", "1, 2, 3, 4 i 5 amb els dits (un clip per número).", "V · 2 s cadascun", "Llistes («5 errors…»)"),
  ("C5", "Mà al genoll / turmell / Aquil·les", "Aturat al sender, cara de molèstia (un clip per zona).", "V · 5 s cadascun", "Reels de lesions"),
  ("C6", "Gest d'«escolta»", "Mà a l'orella, com dient «escolta això».", "V · 3 s", "Inicis de Reels"),
  ("C7", "Ganxo pulsacions", "En una pujada, mires a càmera esbufegant i dius: «Surts a córrer mirant les pulsacions… o a cegues?»", "V · 4 s · 3 preses", "Reel pulsacions (dv 8/01), segon 0"),
  ("C8", "Test de la parla", "Corrent suau cap a càmera, dius una frase sencera sense tallar-te: «Si pots parlar així, vas en zona 2».", "V · 6 s · 2 preses", "Reel pulsacions (dv 8/01)"),
  ("E1", "4 errors · ganxo", "En una pista plana, véns corrent cap a càmera, pares i dius: «Quatre errors de principiant.» Ensenyes 4 dits.", "V · 3 s · 3 preses", "Reel 4 errors (dt 5/01), segon 0"),
  ("E2", "Error 1", "Corrent cap a càmera, 1 dit: «U: allargar de cop.»", "V · 2–3 s", "Reel 4 errors"),
  ("E3", "Error 2", "Aturat, mà al genoll, 2 dits: «Dos: oblidar lesions d'abans.»", "V · 3 s", "Reel 4 errors"),
  ("E4", "Error 3", "Caminant cap a càmera, 3 dits: «Tres: córrer un sol dia.»", "V · 3 s", "Reel 4 errors"),
  ("E5", "Error 4", "Assegut a una roca, bamba a la mà, 4 dits: «Quatre: triar la bamba pel peu.» Somrius.", "V · 3 s", "Reel 4 errors, final"),
 ]),
 ("dt29", "Dt 29/12", "Sessió de fotos (portades)", "C i D", "Fotos o 3–4 s de vídeo. Deixa sempre un terç buit a dalt per al títol.", [
  ("R1", "Retrat amb paisatge", "De cintura amunt, somrient, la muntanya al fons.", "V · espai buit a dalt", "Portades de carrusel"),
  ("R2", "Retrat seriós", "Mateix pla, mirada concentrada.", "V", "Portades de lesions o mites"),
  ("R3", "Cos sencer amb bastons", "Dret, bastons a la mà, en un cim o mirador.", "V i H", "Portades de curses i força"),
  ("R4", "Assegut en una roca", "Assegut, mirant l'horitzó, braços als genolls.", "V i H", "Carrusels, tancaments"),
  ("R5", "Assegut amb molèstia", "A la roca, mà al genoll o al turmell.", "V", "Portades de lesions"),
  ("R6", "Acció congelada", "Ràfega mentre saltes una pedra o corres de cara.", "V · ràfega", "Portades dinàmiques"),
  ("R7", "Horitzontal amb espai lateral", "Tu a un costat, paisatge a l'altre (per posar-hi text).", "H", "Portades amb text al costat"),
 ]),
 ("dc30", "Dc 30/12", "Reserva i el que falti", "La que menys hagis fet servir", "Repeteix el que no hagi sortit bé i grava la story del dia.", [
  ("X1", "Plans pendents", "Repeteix els plans que no tinguin la casella marcada.", "–", "Completar el banc"),
  ("X2", "Foto per a la story del 30/12", "Corrent de cara o al cim, somrient (story «2027: quin és el teu objectiu corrent?» a les 18:00).", "V · espai a baix per a l'adhesiu", "Story del 30/12"),
  ("X3", "Timelapse", "Mòbil fix 20–30 s amb núvols o posta (tu passant pel mig).", "H i V", "Transicions, fons"),
  ("X4", "Grup o companys (si n'hi ha)", "Tu corrent amb algú, d'esquena o de costat.", "V", "Comunitat, clubs"),
 ]),
]

def esc_use(t): return e(t)

def page():
    css = (D / "lib.py").read_text().split("<style>")[1].split("</style>")[0].replace("{{", "{").replace("}}", "}")
    total = sum(len(s) for *_, s in DIES)
    days = []
    for key, dia, tema, roba, intro, shots in DIES:
        items = "".join(f'''<li class="row"><label class="chk"><input type="checkbox" data-k="{c}"><span>{c}</span></label>
<div class="rt"><b>{e(n)}</b><p>{e(do)}</p><p class="m"><span class="pill set">{e(how)}</span> <span class="use">→ {e(use)}</span></p></div></li>''' for c, n, do, how, use in shots)
        days.append(f'''<section id="{key}"><h2><span>{e(dia)} ·</span> {e(tema)}</h2>
<p class="lead">Roba: <b>{e(roba)}</b> · {e(intro)} <span class="cnt" data-day="{key}"></span></p><ol class="rows" data-day="{key}">{items}</ol></section>''')
    nav = "".join(f'<a href="#{k}">{e(d)}</a>' for k, d, *_ in DIES)
    roba = "".join(f"<li>{e(v)}</li>" for v in ROBA.values())
    return f'''<title>Rodatge trail a Prades</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@500;600;800;900&display=swap">
<style>{css}
nav{{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}} nav a{{color:var(--fg);text-decoration:none;border:1px solid var(--line);border-radius:99px;padding:6px 12px;font-weight:700;font-size:13px}}
nav a:focus-visible,nav a:hover{{border-color:var(--lime);color:var(--lime)}}
.prog{{margin-top:14px;height:10px;background:var(--panel2);border-radius:99px;overflow:hidden;border:1px solid var(--line)}} .prog i{{display:block;height:100%;width:0;background:var(--lime)}}
.ptxt{{color:var(--mute);font-size:13px;margin-top:6px;font-variant-numeric:tabular-nums}}
ol.rows{{list-style:none;margin:0;padding:0;display:grid;gap:10px}}
.row{{display:grid;grid-template-columns:auto 1fr;gap:12px;background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:12px 14px;align-items:start}}
.row:has(input:checked){{opacity:.55}} .rt{{min-width:0}} .rt p{{margin:3px 0 0;font-size:14px}} .m{{display:flex;flex-wrap:wrap;gap:6px;align-items:center}} .use{{color:var(--mute);font-size:13px}}
.cnt{{color:var(--lime);font-weight:800}}
section h2{{margin-bottom:4px}} section .lead{{margin:0 0 10px}}
</style>
<main class="wrap">
<header><h1>Rodatge <em>trail a Prades</em></h1>
<p class="lead">23, 24 i 25/12 i 27–30/12. Un tema per dia: pujades, baixades, pla i estil de vida, força a la muntanya, clips teus a càmera, fotos de portada i reserva. Marca cada pla quan el tinguis.</p>
<div class="prog"><i id="bar"></i></div><p class="ptxt" id="ptxt">0 de {total} plans</p>
<nav>{nav}</nav></header>
<section><h2>Normes</h2><div class="box"><ul>
<li><b>V</b> = mòbil vertical (Reels i portades). <b>H</b> = horitzontal (graelles i portades amb text al costat). <b>CL</b> = càmera lenta (només per a tècnica; ho marco com a tal al muntatge).</li>
<li>De cada pla: <b>2–3 preses</b>, comença a gravar 2 s abans i para 2 s després.</li>
<li>Millor llum: primera hora o 1 h abans de la posta (a Prades es pon cap a les 17:45). Evita el migdia amb el sol a sobre.</li>
<li>Canvia de roba segons el dia (a sota). <b>Sense marques ni dorsals grans visibles</b> si pots.</li>
<li>Mòbil a terra, sobre una roca o en un trípode petit. Si va algú amb tu, que et segueixi de costat en els plans de pujada i baixada.</li>
<li>Envia-ho per dies, adjuntat al xat, i digues el codi del pla (p. ex. «U3 bona»).</li>
<li>Seguretat: a l'hivern hi pot haver gel a les baixades de pedra; fes els plans tècnics on el terra estigui sec.</li>
</ul></div></section>
<section><h2>Què en sortirà: sèrie «Trail a Prades» (3 Reels)</h2><div class="box"><ul>
<li><b>Dc 13/01 · «Un dia d'entrenament amb mi a Prades»</b> (20 s): P2 bambes → U1–U3 pujades → B1 baixada → P6 contrallum. Veu teva en off o C3 cansament al final.</li>
<li><b>Dc 20/01 · «Baixar sense destrossar-te els quàdriceps»</b> (20 s): ganxo C1 + B1–B6 (passa curta, mirada lluny, braços oberts).</li>
<li><b>Dc 27/01 · «Pujades: bastons i passa curta»</b> (20 s): ganxo C1 + U1–U7.</li>
<li><b>Dt 5/01 · «4 errors de principiant»</b> (~14 s): E1–E5 en una pista plana o camí ample (que sembli assequible per a qui comença, no un sender tècnic). Frases de ≤ 5 paraules; el detall va en text.</li>
<li>Totes amb el segon 0 amb tu en moviment, títol ≤ 5 paraules i ubicació «Prades».</li>
</ul></div></section>
<section><h2>Roba</h2><div class="box"><ul>{roba}</ul></div></section>
{"".join(days)}
<p class="lead">Les marques es guarden i les veig jo també: així sé quins plans tens.</p>
</main>
<script>
(function(){{var K='rodatge:prades';var st={{}};try{{st=JSON.parse(localStorage.getItem(K)||'{{}}')}}catch(_){{}}
var all=[].slice.call(document.querySelectorAll('input[data-k]'));var col=null;
function upd(){{var n=all.filter(function(i){{return i.checked}}).length;document.getElementById('bar').style.width=(100*n/all.length)+'%';document.getElementById('ptxt').textContent=n+' de '+all.length+' plans';
document.querySelectorAll('ol.rows').forEach(function(o){{var b=o.querySelectorAll('input'),c=[].filter.call(b,function(i){{return i.checked}}).length;var s=document.querySelector('.cnt[data-day="'+o.dataset.day+'"]');if(s)s.textContent='· '+c+'/'+b.length}})}}
function apply(){{all.forEach(function(i){{i.checked=!!st[i.dataset.k]}});upd()}}
all.forEach(function(i){{i.addEventListener('change',function(){{st[i.dataset.k]=i.checked;try{{localStorage.setItem(K,JSON.stringify(st))}}catch(_){{}}upd();
if(col){{col.doc(i.dataset.k).set({{done:i.checked}}).catch(function(){{}})}}}})}});apply();
if(window.claude&&claude.use){{claude.use('db').then(function(db){{if(!db)return;col=db.collection('shots');
col.onSnapshot(function(snap){{snap.docs.forEach(function(d){{var v=d.data();if(v)st[d.id]=!!v.done}});apply()}},function(){{}})}}).catch(function(){{}})}}
}})();
</script>'''

if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else D / "prades.html"
    out.write_text(page()); print(out)
