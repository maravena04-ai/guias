"""exportar_revision.py · Página de revisión del docente (mejora 1, 08-12-2026).

Arma web/revision/: una página donde el docente ve cada pregunta pendiente tal como sale en la guía (fórmulas y
figuras), ordenada por prioridad (herramientas/revision.py), y marca «Aprobar» o «Rechazar» con una observación.
Las decisiones quedan guardadas en su navegador y se descargan como CSV; ese archivo se aplica al banco con
python3 herramientas/revision.py --aplicar archivo.csv.

El texto LaTeX se dibuja con las mismas funciones de la vista previa del generador (se copian de
web/prototipo/generador_plantilla.html al exportar), así la pregunta se ve igual que en la guía.

Uso (desde la raíz):  python3 herramientas/web/exportar_revision.py [1M 2M …]   (por defecto 1M y 2M)
Nada de web/revision/ va a Git: se regenera.
"""
import base64
import csv
import gzip
import json
import os
import re
import sys

RAIZ = os.path.abspath(__file__).split(os.sep + "herramientas" + os.sep)[0]
sys.path[:0] = [os.path.join(RAIZ, "herramientas"), os.path.join(RAIZ, "herramientas", "web")]
import revision as REV  # noqa: E402
import rutas  # noqa: E402

DEST = os.path.join(RAIZ, "web", "revision")
PLANTILLA = os.path.join(RAIZ, "web", "prototipo", "generador_plantilla.html")


def funciones_texto():
    s = open(PLANTILLA, encoding="utf-8").read()
    i, j = s.index("const PV_MACROS"), s.index("// --- elección de preguntas")
    esc = re.search(r"function pvEsc\(s\)\{[^\n]*", s).group(0)
    css = re.search(r'<style id="pvCss">(.*?)</style>', s, re.S)
    return esc + "\n" + s[i:j], (css.group(1) if css else "")


PAGINA = r"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Revisión del banco · ModoPAESMate</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.47/dist/katex.min.css">
<style>
:root{--pc:#1F5132;--tinta:#1d2430;--suave:#5b6573;--borde:#d9dee6;--fondo:#f5f7fa}
*{box-sizing:border-box}body{margin:0;font:16px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--tinta);background:var(--fondo)}
header{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid var(--borde);padding:10px 14px}
h1{font-size:1.15rem;margin:0 0 6px}.fila{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
select,button,textarea{font:inherit}select{padding:6px 8px;border:1px solid var(--borde);border-radius:6px;background:#fff;max-width:100%}
.cont{font-size:.9rem;color:var(--suave)}main{max-width:860px;margin:0 auto;padding:12px}
.q{background:#fff;border:1px solid var(--borde);border-radius:10px;padding:12px 14px;margin:10px 0}
.q.aprobado{border-left:6px solid #2e7d32}.q.rechazado{border-left:6px solid #c62828}
.meta{font-size:.8rem;color:var(--suave);display:flex;flex-wrap:wrap;gap:6px 12px;margin-bottom:6px}
.p1{color:#b3261e;font-weight:700}.ins{font-style:italic;color:var(--suave);margin:4px 0}
.alts{margin:6px 0 0;padding-left:0;list-style:none}.alts li{margin:2px 0}.alts b{display:inline-block;width:1.4em}
.resp{margin-top:8px;padding:8px 10px;background:#f7faf7;border:1px dashed #b9cbb9;border-radius:8px;font-size:.95rem}
.acc{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px;align-items:center}
.acc button{padding:9px 14px;border-radius:8px;border:1px solid var(--borde);background:#fff;cursor:pointer;min-height:44px}
.acc .si[aria-pressed=true]{background:#2e7d32;color:#fff;border-color:#2e7d32}.acc .no[aria-pressed=true]{background:#c62828;color:#fff;border-color:#c62828}
.acc textarea{flex:1 1 220px;min-height:44px;border:1px solid var(--borde);border-radius:8px;padding:8px}
.prin{background:var(--pc);color:#fff;border:0;border-radius:8px;padding:9px 14px;min-height:44px;cursor:pointer}
.aviso{font-size:.9rem;color:var(--suave)}.pfig{max-width:100%;height:auto}
@media (max-width:700px){header{position:static}}
__CSS__
</style></head><body>
<header><h1>Revisión del banco de preguntas</h1>
<div class="fila"><select id="cont" aria-label="Contenido"></select>
<select id="pri" aria-label="Prioridad"><option value="">Todas las prioridades</option><option value="1">Prioridad 1 (revisar primero)</option><option value="2">Prioridad 2</option><option value="3">Prioridad 3</option></select>
<select id="ver" aria-label="Mostrar"><option value="">Sin decidir y decididas</option><option value="pend">Solo sin decidir</option></select>
<button id="todas" style="padding:9px 14px;border-radius:8px;border:1px solid #2e7d32;background:#fff;color:#2e7d32;min-height:44px;cursor:pointer">✓ Aprobar todas las de esta lista</button>
<button class="prin" id="bajar">Descargar decisiones</button>
<button id="todo" style="padding:9px 14px;border-radius:8px;border:0;background:#2e7d32;color:#fff;min-height:44px;cursor:pointer">✓✓ Aprobar todo y descargar</button></div>
<p class="cont" id="cuenta"></p></header>
<main id="lista"><p class="aviso">Cargando…</p></main>
<script>
__FUNCIONES__
const PV={katex:null};const KATEX="https://cdn.jsdelivr.net/npm/katex@0.16.47/dist/";
function cargaKatex(){return new Promise((ok,mal)=>{const s=document.createElement("script");s.src=KATEX+"katex.min.js";s.onload=()=>ok(window.katex);s.onerror=()=>mal(new Error("katex"));document.head.appendChild(s)})}
let DEC={};try{DEC=JSON.parse(localStorage.getItem("mpm_revision")||"{}")}catch(e){}
const guarda=()=>{try{localStorage.setItem("mpm_revision",JSON.stringify(DEC))}catch(e){}};
const INDICE=__INDICE__;const DATOS={};
async function datos(cod){if(DATOS[cod])return DATOS[cod];const r=await fetch("datos/"+cod+".json");const j=await r.json(),bin=atob(j.gz),b=new Uint8Array(bin.length);
  for(let i=0;i<bin.length;i++)b[i]=bin.charCodeAt(i);const t=await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream("gzip"))).text();return DATOS[cod]=JSON.parse(t)}
const $=id=>document.getElementById(id);
$("cont").innerHTML=INDICE.map(c=>`<option value="${c.c}">${pvEsc(c.t)} · ${c.n} pendientes (${c.p1} de prioridad 1)</option>`).join("");
function cuenta(){const n=Object.values(DEC).filter(v=>v.d).length;$("cuenta").textContent=`${n} decisiones guardadas en este navegador. Descárgalas y envíalas para aplicarlas al banco.`}
async function pinta(){const cod=$("cont").value,pri=$("pri").value,ver=$("ver").value,l=$("lista");l.innerHTML='<p class="aviso">Cargando…</p>';
  const d=await datos(cod);const svg=d.svg||{};let qs=d.q.filter(x=>!pri||String(x.pr)===pri).filter(x=>ver!=="pend"||!(DEC[x.id]&&DEC[x.id].d));
  l.innerHTML=qs.length?"":'<p class="aviso">No hay preguntas con ese filtro.</p>';
  for(const x of qs){const v=DEC[x.id]||{};const div=document.createElement("article");div.className="q "+(v.d||"");div.dataset.id=x.id;
    div.innerHTML=`<div class="meta"><span class="${x.pr===1?"p1":""}">Prioridad ${x.pr} · ${pvEsc(x.mot)}</span><span>${x.id}</span><span>${pvEsc(x.tem)}</span><span>Dificultad ${x.dif||"–"}</span></div>
      ${x.ins?`<div class="ins">${pvTexto(x.ins,svg)}</div>`:""}<div>${pvTexto(x.en,svg)}</div>
      ${x.alt?`<ol class="alts">${x.alt.map((a,k)=>`<li><b>${"ABCDE"[k]})</b> ${pvTexto(a,svg)}</li>`).join("")}</ol>`:""}
      <div class="resp"><b>Respuesta:</b> ${x.clave?`<b>${x.clave}</b> `:""}${pvTexto(x.sol||"",svg)}</div>
      <div class="acc"><button class="si" aria-pressed="${v.d==="aprobado"}">✓ Aprobar</button><button class="no" aria-pressed="${v.d==="rechazado"}">✗ Rechazar</button>
      <textarea placeholder="Observación (qué corregir)">${pvEsc(v.o||"")}</textarea></div>`;
    l.appendChild(div)}}
$("lista").addEventListener("click",ev=>{const b=ev.target.closest("button");if(!b)return;const q=b.closest(".q"),id=q.dataset.id,v=DEC[id]=DEC[id]||{};
  const d=b.classList.contains("si")?"aprobado":"rechazado";v.d=v.d===d?"":d;q.className="q "+(v.d||"");
  q.querySelector(".si").setAttribute("aria-pressed",v.d==="aprobado");q.querySelector(".no").setAttribute("aria-pressed",v.d==="rechazado");guarda();cuenta()});
$("lista").addEventListener("input",ev=>{if(ev.target.tagName!=="TEXTAREA")return;const id=ev.target.closest(".q").dataset.id;(DEC[id]=DEC[id]||{}).o=ev.target.value;guarda()});
["cont","pri","ver"].forEach(k=>$(k).onchange=pinta);
// «Aprobar todas» (pedido del docente, 08-12-2026): aprueba las preguntas que se ven con el filtro actual y que aún no
// tienen decisión; las que marcó «Rechazar» se mantienen rechazadas.
$("todas").onclick=()=>{const qs=[...document.querySelectorAll("#lista .q")].filter(q=>!(DEC[q.dataset.id]&&DEC[q.dataset.id].d));
  if(!qs.length){$("cuenta").textContent="No quedan preguntas sin decidir en esta lista.";return}
  if(!confirm(`¿Aprobar las ${qs.length} preguntas sin decidir de esta lista? Las rechazadas no cambian.`))return;
  qs.forEach(q=>{const id=q.dataset.id;(DEC[id]=DEC[id]||{}).d="aprobado";q.className="q aprobado";q.querySelector(".si").setAttribute("aria-pressed","true");q.querySelector(".no").setAttribute("aria-pressed","false")});
  guarda();cuenta()};
// «Aprobar todo» (pedido del docente, 08-12-2026): en un clic aprueba todas las preguntas sin decidir de todos los
// contenidos (las rechazadas no cambian) y descarga el archivo de decisiones.
$("todo").onclick=async()=>{const total=INDICE.reduce((a,c)=>a+c.n,0);
  if(!confirm(`¿Aprobar todas las preguntas sin decidir de todos los contenidos (hasta ${total})? Las que marcaste «Rechazar» no cambian. Después se descarga el archivo de decisiones.`))return;
  $("cuenta").textContent="Aprobando…";let n=0;
  for(const c of INDICE){const d=await datos(c.c);for(const x of d.q){const v=DEC[x.id]=DEC[x.id]||{};if(!v.d){v.d="aprobado";n++}}}
  guarda();await pinta();cuenta();$("cuenta").textContent=`${n} preguntas aprobadas. `+$("cuenta").textContent;$("bajar").click()};
$("bajar").onclick=async()=>{const filas=[["id","decision","observacion"]].concat(Object.entries(DEC).filter(([k,v])=>v.d||v.o).map(([k,v])=>[k,v.d||"",v.o||""]));
  const csv=filas.map(f=>f.map(c=>'"'+String(c).replace(/"/g,'""')+'"').join(",")).join("\n");const nombre="decisiones_revision.csv";
  try{const dl=window.claude&&await window.claude.use("downloads");if(dl){await dl.save({filename:nombre,data:csv});$("cuenta").textContent="Decisiones descargadas.";return}}catch(e){}
  const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([csv],{type:"text/csv"}));a.download=nombre;a.click()};
cargaKatex().then(()=>{cuenta();pinta()}).catch(()=>{$("lista").innerHTML='<p class="aviso">No se pudo cargar el dibujo de fórmulas.</p>'});
</script></body></html>
"""


def main():
    niveles = [a for a in sys.argv[1:] if not a.startswith("-")] or ["1M", "2M"]
    ruta = REV.exportar(niveles)
    filas = list(csv.DictReader(open(ruta, encoding="utf-8")))
    por_id = {f["id"]: f for f in filas}
    # registros completos (con su LaTeX original) agrupados por contenido
    import glob
    porc = {}
    for f in REV._archivos():
        d = json.load(open(f, encoding="utf-8"))
        for r in d.get("ejercicios", []) + d.get("items", []):
            if r["id"] in por_id:
                fi = por_id[r["id"]]
                porc.setdefault(fi["contenido"], []).append({
                    "id": r["id"], "pr": int(fi["prioridad"]), "mot": fi["motivo"], "tem": fi["tematica"],
                    "dif": r.get("dificultad", ""), "ins": r.get("instruccion", ""), "en": r.get("enunciado", ""),
                    "alt": r.get("alternativas") or None, "clave": r.get("clave") if r.get("alternativas") else None,
                    "sol": r.get("justificacion") if r.get("alternativas") else r.get("solucion", "")})
    os.makedirs(os.path.join(DEST, "datos"), exist_ok=True)
    import armar_guia as A
    titulos = {}
    indice = []
    for cod in sorted(porc):
        qs = sorted(porc[cod], key=lambda x: (x["pr"], x["id"]))
        svg = {}
        for k in sorted(set(re.findall(r"\[\[fig:([^\]]+)\]\]", json.dumps(qs, ensure_ascii=False)))):
            p = rutas.figura(k, ".svg", crear=False)
            if os.path.exists(p):
                svg[k] = re.sub(r">\s+<", "><", re.sub(r"<\?xml[^>]*>\s*", "", open(p, encoding="utf-8").read())).strip()
        b = gzip.compress(json.dumps({"q": qs, "svg": svg}, ensure_ascii=False, separators=(",", ":")).encode(), 9, mtime=0)
        open(os.path.join(DEST, "datos", cod + ".json"), "w", encoding="utf-8").write(json.dumps({"gz": base64.b64encode(b).decode()}))
        try:
            titulos[cod] = A.contenido(cod)[0]["titulo"]
        except Exception:
            titulos[cod] = cod
        indice.append({"c": cod, "t": f"{cod[:2]} · {titulos[cod]}", "n": len(qs), "p1": sum(1 for x in qs if x["pr"] == 1)})
    indice.sort(key=lambda c: (-c["p1"], c["c"]))
    fun, css = funciones_texto()
    html = PAGINA.replace("__FUNCIONES__", fun).replace("__CSS__", css).replace("__INDICE__", json.dumps(indice, ensure_ascii=False))
    open(os.path.join(DEST, "index.html"), "w", encoding="utf-8").write(html)
    print(f"web/revision/: {len(indice)} contenidos, {sum(c['n'] for c in indice)} preguntas")


if __name__ == "__main__":
    main()
