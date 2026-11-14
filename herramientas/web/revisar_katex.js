// Revisa con KaTeX las fórmulas que exporta exportar_app.py (salida/app/formulas.json).
// Uso: node herramientas/web/revisar_katex.js salida/app/formulas.json [carpeta node_modules con katex]
// Sale con código 1 si alguna fórmula no se puede dibujar.
const fs = require("fs");
const path = require("path");
const katex = require(path.resolve(process.argv[3] || "node_modules", "katex"));
const MACROS = JSON.parse(fs.readFileSync(path.join(__dirname, "macros_katex.json"), "utf8"));
const datos = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const errores = {};
for (const { id, f, d } of datos) {
  try { katex.renderToString(f, { throwOnError: true, displayMode: d, macros: { ...MACROS }, strict: "ignore" }); }
  catch (e) {
    const m = (e.message || "").replace(/^KaTeX parse error: /, "").replace(/ at position.*$/s, "").slice(0, 90);
    (errores[m] = errores[m] || []).push([id, f.slice(0, 120)]);
  }
}
const n = Object.values(errores).reduce((a, v) => a + v.length, 0);
console.log(JSON.stringify({ formulas: datos.length, con_error: n,
  errores: Object.fromEntries(Object.entries(errores).sort((a, b) => b[1].length - a[1].length).map(([k, v]) => [k, { n: v.length, ejemplos: v.slice(0, 4) }])) }, null, 1));
process.exit(n ? 1 : 0);
