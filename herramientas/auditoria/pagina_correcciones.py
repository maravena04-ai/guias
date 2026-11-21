"""Página de aprobación de correcciones de la auditoría (una por lote), con «Aprobar todo».
Uso:  python3 herramientas/auditoria/pagina_correcciones.py salida/auditoria/lote1.json "Lote 1: 7° Enteros, 7° Divisibilidad y 8° Enteros" "resumen en HTML"
Escribe salida/auditoria/<lote>.html. Las decisiones quedan en la colección «decisiones» (una por propuesta)."""
import json
import os
import sys

ruta, titulo, resumen = sys.argv[1], sys.argv[2], sys.argv[3]
P = json.load(open(ruta))
css = open("herramientas/validacion/plantilla_instrucciones.html").read()
css = css[css.index("<style>"):css.index("</style>") + 8]
html = '''<title>Auditoría · correcciones</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@500&family=IBM+Plex+Sans:wght@400;500;600&family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700&display=swap">
''' + css + '''
<style>.big{font-size:1rem;padding:10px 18px}.cmp{display:grid;grid-template-columns:1fr 1fr;gap:8px}.cmp>div{background:var(--code);border-radius:8px;padding:8px 10px;overflow-x:auto;min-width:0}
.cmp .n{background:var(--ok-soft)}.res{background:var(--accent-soft);border-radius:10px;padding:12px 14px;font-size:.92rem}
@media (max-width:560px){.cmp{grid-template-columns:1fr}}</style>
<script>
window.MathJax = { tex: { inlineMath: [["$", "$"]], processEscapes: true, macros: { square: "\\\\Box", ro: ["{\\\\color{#b4471f}{#1}}", 1] } }, svg: { fontCache: "global" }, startup: { typeset: false } };
</script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/mathjax/3.2.2/es5/tex-svg.min.js"></script>
<header class="top"><div class="wrap">
<h1>''' + titulo + '''</h1>
<p class="lead">Cada tarjeta es una corrección propuesta. Apruébala, recházala o deja un comentario. Si todo te parece bien, usa «Aprobar todo».</p>
<div class="progress"><div class="bar" id="bar"></div><span id="cuenta"></span></div>
<div class="filters"><button class="b ok big" id="todo">Aprobar todo</button><span class="chips" id="chips"></span><span class="nota" id="msg"></span></div>
<p class="banner" id="banner" hidden></p>
</div></header>
<main class="wrap" id="lista"><div class="res">''' + resumen + '''</div></main>
<script>
(() => {
const P = ''' + json.dumps(P, ensure_ascii=False) + ''';
const ETQ = {dificultad: "Dificultad", claridad: "Claridad", formato: "Formato", matematica: "Error matemático", curricular: "Currículo", correccion: "Error matemático", solucion: "Solución faltante"};
const dec = {}; let db = null, listo = false, filtro = "todas";
const $ = s => document.querySelector(s);
const esc = s => String(s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const txt = s => s == null || s === "" ? "<em>(vacío)</em>" : esc(Array.isArray(s) ? s.join("  ·  ") : s).replace(/\\\\\\\\(\\[[0-9a-z]+\\])?/g, "<br>").replace(/\\[\\[fig:[^\\]]+\\]\\]/g, "[figura]");
const tipos = [...new Set(P.map(p => p.tipo))];
$("#chips").innerHTML = ["todas", ...tipos].map(t => `<button class="chip" data-t="${t}" aria-pressed="${t === filtro}">${t === "todas" ? "Todas" : ETQ[t] || t}</button>`).join("");
$("#chips").onclick = ev => { const b = ev.target.closest(".chip"); if (!b) return; filtro = b.dataset.t; document.querySelectorAll(".chip").forEach(c => c.setAttribute("aria-pressed", c.dataset.t === filtro)); pintar(); };
function pintar() {
  const L = $("#lista"); L.querySelectorAll("article").forEach(a => a.remove());
  let ok = 0, no = 0, ed = 0;
  P.forEach(p => { const e = (dec[p.id] || {}).estado; if (e === "aprobada") ok++; else if (e === "rechazada") no++; else if (e === "editada") ed++; });
  P.filter(p => filtro === "todas" || p.tipo === filtro).forEach(p => {
    const d = dec[p.id] || {}; const est = d.estado || "pendiente";
    const a = document.createElement("article"); a.dataset.estado = est === "rechazada" ? "rehacer" : est;
    a.innerHTML = `<div class="cab"><h2>${esc(ETQ[p.tipo] || p.tipo)}${p.campo !== p.tipo ? " · " + esc(p.campo) : ""}</h2><span class="estado ${est === "rechazada" ? "rehacer" : est}">${est === "editada" ? "con comentario" : est}</span></div>
      <span class="cod">${p.ejercicio}</span>
      ${p.enunciado ? `<div><span class="lbl">Ejercicio</span>${txt(p.enunciado)}${p.solucion ? `<div class="nota">Solución: ${txt(p.solucion)}</div>` : ""}</div>` : ""}
      <div class="cmp"><div><span class="lbl">Actual</span>${txt(p.actual)}</div><div class="n"><span class="lbl">Propuesta</span>${txt(p.propuesta)}</div></div>
      <div class="nota">${txt(p.motivo)}</div>
      <textarea rows="1" placeholder="Comentario (opcional)">${esc(d.comentario || "")}</textarea>
      <div class="acciones"><button class="b ok">Aprobar</button><button class="b redo">Rechazar</button><button class="b undo" data-c>Guardar comentario</button>${est !== "pendiente" ? '<button class="b undo" data-u>Deshacer</button>' : ""}</div>`;
    const ta = a.querySelector("textarea");
    a.querySelector(".ok").onclick = () => guardar(p, "aprobada", ta.value);
    a.querySelector(".redo").onclick = () => guardar(p, "rechazada", ta.value);
    a.querySelector("[data-c]").onclick = () => { if (ta.value.trim()) guardar(p, "editada", ta.value); else ta.focus(); };
    const u = a.querySelector("[data-u]"); if (u) u.onclick = () => borrar(p);
    L.appendChild(a);
  });
  const n = P.length;
  $("#cuenta").textContent = `${ok} aprobadas · ${no} rechazadas · ${ed} con comentario · ${n - ok - no - ed} pendientes`;
  $("#bar").innerHTML = `<span style="width:${ok/n*100}%;background:var(--ok)"></span><span style="width:${ed/n*100}%;background:var(--edit)"></span><span style="width:${no/n*100}%;background:var(--redo)"></span>`;
  $("#todo").disabled = !db || ok + no + ed === n;
  if (window.MathJax && MathJax.typesetPromise) MathJax.typesetPromise([L]).catch(() => {});
}
async function guardar(p, estado, comentario) {
  if (!db) return;
  try { await db.collection("decisiones").doc(p.id).set({ propuesta: p.id, ejercicio: p.ejercicio, estado, comentario: comentario || "", fecha: new Date().toISOString() }); }
  catch (e) { $("#msg").textContent = "No se pudo guardar: " + (e.code || e.message); }
}
async function borrar(p) { try { await db.collection("decisiones").doc(p.id).delete(); } catch (e) { $("#msg").textContent = "No se pudo deshacer."; } }
$("#todo").onclick = async () => {
  $("#todo").disabled = true; $("#msg").textContent = "Guardando…";
  for (const p of P) if (!dec[p.id]) await guardar(p, "aprobada", "");
  $("#msg").textContent = "Listo: se aprobaron todas las pendientes (las que ya decidiste se mantienen).";
};
pintar();
const t = setTimeout(() => { if (!listo) { $("#banner").hidden = false; $("#banner").textContent = "No pude cargar las decisiones guardadas. Recarga la página."; } }, 10000);
(async () => {
  db = window.claude && claude.use ? await claude.use("db") : null;
  if (!db) { clearTimeout(t); $("#banner").hidden = false; $("#banner").textContent = "Esta vista no puede guardar. Abre la página en claude.ai con tu cuenta para aprobar."; pintar(); return; }
  db.collection("decisiones").onSnapshot(s => { clearTimeout(t); listo = true; $("#banner").hidden = true;
    Object.keys(dec).forEach(k => delete dec[k]); s.docs.forEach(d => dec[d.id] = d.data()); pintar(); },
    e => { clearTimeout(t); $("#banner").hidden = false; $("#banner").textContent = "No pude leer las decisiones (" + (e.code || "error") + ")."; pintar(); });
})();
})();
</script>'''
out = os.path.splitext(ruta)[0] + ".html"
open(out, "w").write(html)
print(out)
