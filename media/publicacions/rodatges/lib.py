"""Generador de pàgines de rodatge (format estàndard per a cada publicació).
Cada pàgina: capçalera amb data i lloc · normes · guió (diapositives o seqüència) · plans a gravar
(amb imatge de referència) · material que ja tinc · text de la publicació. Caselles que es recorden
al navegador (opcional)."""
import base64, html, pathlib
e = html.escape

def img(src, alt):
    """src: fitxer local (s'incrusta) o ruta relativa publicada (comença per 'img/')."""
    if str(src).startswith("img/"):
        s = src
    else:
        p = pathlib.Path(src); mime = "image/png" if p.suffix == ".png" else "image/jpeg"
        s = f"data:{mime};base64,{base64.b64encode(p.read_bytes()).decode()}"
    return f'<img src="{s}" alt="{e(alt)}" loading="lazy">'

def ph(label):
    return f'<div class="ph" role="img" aria-label="{e(label)}"><span>{e(label)}</span></div>'

def chk(key, label):
    return f'<label class="chk"><input type="checkbox" data-k="{e(key)}"><span>{e(label)}</span></label>'

def shot(code, name, where, pic, do, frame, use, say=None):
    s = f'<p class="say">«{say}»</p>' if say else ""
    return f'''<li class="clip"><figure>{pic}</figure><div class="txt">
<div class="hd">{chk(code, code)}<b>{e(name)}</b><span class="pill set">{e(where)}</span></div>{s}
<dl><dt>Què fas</dt><dd>{do}</dd><dt>Enquadra</dt><dd>{frame}</dd><dt>Va a</dt><dd>{use}</dd></dl></div></li>'''

def have(pic, name, use):
    return f'<li class="have"><figure>{pic}</figure><div><b>{e(name)}</b><p>{use}</p></div></li>'

def page(title, h1, lead, normes, guio_rows, guio_head, shots, haves, caption, refs, notes="", extra=""):
    rows = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in guio_rows)
    head = "".join(f"<th>{e(c)}</th>" for c in guio_head)
    nor = "".join(f"<li>{n}</li>" for n in normes)
    hv = f'<section><h2><span>3 ·</span> Material que ja tinc (no cal gravar)</h2><ul class="haves">{"".join(haves)}</ul></section>' if haves else ""
    rf = "".join(f"<li>{r}</li>" for r in refs)
    nt = f'<div class="box warn">{notes}</div>' if notes else ""
    return f'''<title>{e(title)}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@500;600;800;900&display=swap">
<style>
:root{{--bg:#0B0F12;--panel:#12181C;--panel2:#171E23;--line:#263038;--fg:#E8ECEF;--mute:#9AA5AC;--lime:#D4FF3F;--warn:#FFB36B;--font:Inter,system-ui,sans-serif;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font:15px/1.5 var(--font);margin:0}}
.wrap{{max-width:780px;margin:0 auto;padding-block:28px 64px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));display:grid;gap:30px}}
h1{{font-size:clamp(28px,7vw,40px);font-weight:900;letter-spacing:-1.5px;line-height:1.02;margin:0;text-wrap:balance}} h1 em{{font-style:normal;color:var(--lime)}}
.lead{{color:var(--mute);margin:8px 0 0}}
h2{{font-size:22px;font-weight:900;letter-spacing:-.5px;margin:0 0 10px}} h2 span{{color:var(--lime)}}
section{{display:grid}}
.box{{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:16px 18px}}
.box ul{{margin:0;padding-left:18px;display:grid;gap:6px}} .box.warn{{border-color:color-mix(in srgb,var(--warn) 50%,transparent)}} .box.warn b{{color:var(--warn)}}
.tw{{overflow-x:auto;border:1px solid var(--line);border-radius:14px}}
table{{border-collapse:collapse;width:100%;min-width:560px;font-size:14px}} th,td{{text-align:left;vertical-align:top;padding:9px 10px;border-bottom:1px solid var(--line)}}
th{{background:var(--panel2);color:var(--mute);font-size:12px;text-transform:uppercase;letter-spacing:.08em}} td b{{color:var(--lime)}} tr:last-child td{{border-bottom:0}}
.tag{{display:inline-block;font-size:12px;font-weight:800;border-radius:6px;padding:1px 7px;background:var(--lime);color:#0B0F12}} .tag.old{{background:var(--panel2);color:var(--fg);border:1px solid var(--line)}}
ol.clips,ul.haves{{list-style:none;margin:0;padding:0;display:grid;gap:14px}}
.clip{{display:grid;grid-template-columns:120px 1fr;gap:14px;background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:12px}}
figure{{margin:0}} figure img,.ph{{width:100%;aspect-ratio:9/16;object-fit:cover;border-radius:10px;display:block;background:var(--panel2)}}
.ph{{display:grid;place-items:center;border:1px dashed var(--line);text-align:center;padding:8px;box-sizing:border-box}} .ph span{{color:var(--mute);font-size:12px;font-weight:700}}
.txt{{min-width:0;display:grid;gap:8px;align-content:start}}
.hd{{display:flex;flex-wrap:wrap;align-items:center;gap:8px}}
.pill{{font-size:12px;font-weight:700;background:var(--panel2);border:1px solid var(--line);border-radius:99px;padding:2px 9px;color:var(--mute)}} .pill.set{{color:var(--lime);border-color:color-mix(in srgb,var(--lime) 40%,transparent)}}
.say{{margin:0;font-size:17px;font-weight:600;line-height:1.35}} .say b{{color:var(--lime)}}
dl{{margin:0;display:grid;grid-template-columns:auto 1fr;gap:4px 10px;font-size:14px}} dt{{color:var(--mute);font-weight:600}} dd{{margin:0;min-width:0}}
.chk{{display:inline-flex;align-items:center;gap:6px;cursor:pointer}} .chk input{{width:20px;height:20px;accent-color:var(--lime)}} .chk span{{font-weight:900;color:var(--lime)}}
.haves{{grid-template-columns:repeat(auto-fill,minmax(min(100%,220px),1fr))}}
.have{{display:grid;grid-template-columns:70px 1fr;gap:10px;background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:10px}} .have p{{margin:2px 0 0;color:var(--mute);font-size:13px}}
.cap{{white-space:pre-wrap;font-size:14px;background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:16px;margin:0;font-family:var(--font)}}
.refs{{font-size:13px;color:var(--mute);padding-left:22px;margin:10px 0 0;display:grid;gap:4px}}
input:focus-visible{{outline:2px solid var(--lime);outline-offset:2px}}
@media (max-width:480px){{.clip{{grid-template-columns:92px 1fr}} .say{{font-size:16px}}}}
</style>
<main class="wrap">
<header><h1>{h1}</h1><p class="lead">{lead}</p></header>
{nt}
<section><h2>Normes</h2><div class="box"><ul>{nor}</ul></div></section>
<section><h2><span>1 ·</span> Guió</h2><div class="tw"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div></section>
<section><h2><span>2 ·</span> Plans a gravar</h2><ol class="clips">{"".join(shots)}</ol></section>
{hv}
{extra}
<section><h2><span>4 ·</span> Text de la publicació</h2><pre class="cap">{e(caption)}</pre><ol class="refs">{rf}</ol></section>
</main>
<script>
(function(){{var K='rodatge:'+document.title;var st={{}};try{{st=JSON.parse(localStorage.getItem(K)||'{{}}')}}catch(_){{}}
document.querySelectorAll('input[data-k]').forEach(function(i){{i.checked=!!st[i.dataset.k];i.addEventListener('change',function(){{st[i.dataset.k]=i.checked;try{{localStorage.setItem(K,JSON.stringify(st))}}catch(_){{}}}})}})}})();
</script>'''

NORMES_BASE = [
  "Mòbil vertical al trípode, càmera del darrere a 1×.",
  "Llum de cara (finestra o llum blanca), <b>sense bombetes grogues</b>; tot seguit, amb la mateixa llum.",
  "De cada pla, <b>3–4 s de vídeo</b> (en trec el millor fotograma) o 3 fotos.",
  "Deixa <b>espai buit a dalt</b> del cap: allà hi van els títols (mai et tapen).",
  "Envia cada vídeo o foto adjuntat al xat.",
]
