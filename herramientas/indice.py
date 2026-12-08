"""indice.py · Escribe docs/INDICE.md: qué hay en cada carpeta del repositorio y cuánto contenido tiene cada unidad.

Uso: python3 herramientas/indice.py   (se vuelve a correr cuando cambia el banco; el resultado sí va a Git)"""
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rutas  # noqa: E402

RAIZ = rutas.RAIZ
EJES = [("numeros", "Números"), ("algebra", "Álgebra y funciones"), ("geometria", "Geometría"), ("datos", "Probabilidad y estadística")]
NIVELES = ["7B", "8B", "1M", "2M", "3M", "4M"]
CARPETAS = [
    ("contenido/<eje>/<nivel>/<unidad>/", "Todo lo de una unidad: `teoria.json`, `ejercicios.json`, `items.json` (alternativas), `graficas.json` y la carpeta `figuras/` con cada figura en `.tex` (fuente) y `.svg` (web)."),
    ("curriculo/", "Catálogos por eje (unidades, OA, temáticas), listas cerradas, progresión y huellas de lo aprobado."),
    ("recetas/", "Recetas de guías: ejemplos de cada tipo y, en `plataforma/usuario/`, las que pidió el docente."),
    ("plantillas/", "Estilo LaTeX de las guías (`modopaes.sty`, `editorial.sty`) y logos."),
    ("herramientas/", "El motor: `armar_guia.py` (guías), `validar.py`, `rutas.py` (dónde vive cada cosa), `figuras_svg.py`, exportadores web (`web/`) y revisión (`aprobacion/`)."),
    ("herramientas/fabricas/", "Fábricas de contenido agrupadas por función (ver `herramientas/fabricas/LEEME.md`)."),
    ("web/", "Diseñador de guías (`prototipo/generador.html`) y juegos (`juegos/`)."),
    ("docs/", "Reglas de las guías, especificaciones, este índice y el plan de negocio (`negocio/`)."),
    ("material_original/", "Fichas y PDF que entregó el docente, referencias y material pendiente de pasar a datos."),
    ("salida/", "Lo generado (PDF, datos web). No va a Git: se regenera."),
]


def cargar(p, clave):
    if not os.path.exists(p):
        return []
    d = json.load(open(p, encoding="utf-8"))
    return d.get(clave, []) if isinstance(d, dict) else d


def main():
    cat = {}
    for f in glob.glob(os.path.join(RAIZ, "curriculo", "*.json")):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        if isinstance(d, dict):
            for c in d.get("contenidos", []):
                if isinstance(c, dict) and c.get("carpeta"):
                    cat[c["id"]] = c
    L = ["# Índice del repositorio", "", "Generado por `python3 herramientas/indice.py`. Cada unidad tiene todo en su carpeta: no hay que ir a otra",
         "carpeta para encontrar sus ejercicios, ítems, teoría o figuras.", "", "## Carpetas", "", "| Carpeta | Qué contiene |", "|---|---|"]
    L += [f"| `{c}` | {t} |" for c, t in CARPETAS]
    tot = [0, 0, 0, 0, 0]
    for eje, nombre in EJES:
        L += ["", f"## {nombre}", "", "| Nivel | Unidad | Carpeta | Temáticas | Ejercicios | Alternativas | Figuras | Pendientes de revisión |",
              "|---|---|---|---:|---:|---:|---:|---:|"]
        us = sorted((c for c in cat.values() if c["carpeta"].split("/")[1] == eje), key=lambda c: (NIVELES.index(c["nivel"]) if c["nivel"] in NIVELES else 9, c["id"]))
        for c in us:
            d = os.path.join(RAIZ, c["carpeta"])
            ej = cargar(os.path.join(d, "ejercicios.json"), "ejercicios")
            it = cargar(os.path.join(d, "items.json"), "items")
            fig = len(glob.glob(os.path.join(d, "figuras", "*.tex")))
            pend = sum(1 for x in ej + it if (x.get("revision") or {}).get("estado") == "pendiente")
            nt = len(c.get("subtemas", []))
            for i, v in enumerate((nt, len(ej), len(it), fig, pend)):
                tot[i] += v
            L.append(f"| {c['nivel']} | {c['titulo']} | `{c['carpeta']}/` | {nt} | {len(ej)} | {len(it)} | {fig} | {pend} |")
    L += ["", f"**Total:** {len(cat)} unidades, {tot[0]} temáticas, {tot[1]} ejercicios, {tot[2]} alternativas, {tot[3]} figuras; "
          f"{tot[4]} preguntas pendientes de revisión.", ""]
    open(os.path.join(RAIZ, "docs", "INDICE.md"), "w", encoding="utf-8").write("\n".join(L))
    print(f"docs/INDICE.md: {len(cat)} unidades, {tot[1]} ejercicios, {tot[2]} alternativas, {tot[3]} figuras")


if __name__ == "__main__":
    main()
