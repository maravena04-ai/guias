"""publicar_biblioteca.py · Reconstruye la carpeta vigente/ de la Biblioteca del proyecto y la entrega única.

vigente/
  algebra/, numeros/, geometria/, datos/<nivel>/  ficha, banco e ítems (docente y estudiante) de cada contenido
  guias_tp/                               guías TP (docente y estudiante)
  app/                                    exportación para la aplicación (algebra, numeros, geometria y datos .json, errores.json, figuras/)
  latex/                                  fuentes .tex de fichas, bancos e ítems, con modopaes.sty
  ENTREGA.md                              qué hay, fecha y estado de aprobación
y entregas/modopaesmate_entrega_<fecha>.zip con todo vigente/.

vigente/ se reconstruye completa cada vez (no conviven dos versiones). Antes hay que compilar los PDF
(armar_guia.py) y exportar la app (web/exportar_app.py).

Uso (desde la raíz):  python3 herramientas/publicar_biblioteca.py [--destino /mnt/project-files]"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_H = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)).split(_os.sep + "herramientas")[0], "herramientas")
if _H not in _sys.path:
    _sys.path.append(_H)
import rutas  # noqa: E402  (dónde vive cada figura: carpeta figuras/ de su unidad)
import datetime
import glob
import json
import os
import shutil
import sys
import zipfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAL = os.path.join(RAIZ, "salida")
NIV = {"7B": "7° básico", "8B": "8° básico", "1M": "1° medio", "2M": "2° medio", "3M": "3° medio", "4M": "4° medio"}


def estado(eje):
    cat = json.load(open(os.path.join(RAIZ, "curriculo", f"{eje}.json"), encoding="utf-8"))
    filas, tot = [], {"ej": 0, "ej_ok": 0, "it": 0, "it_ok": 0}
    for c in cat["contenidos"]:
        ej = json.load(open(os.path.join(RAIZ, c["carpeta"], "ejercicios.json"), encoding="utf-8"))["ejercicios"]
        it = json.load(open(os.path.join(RAIZ, c["carpeta"], "items.json"), encoding="utf-8"))["items"]
        a, b = sum(bool(e.get("verificado")) for e in ej), sum(bool(i.get("verificado")) for i in it)
        filas.append(f"| {NIV[c['nivel']]} | {c['titulo']} | {len(ej)} ({a} aprobados) | {len(it)} ({b} aprobados) |")
        tot["ej"] += len(ej); tot["ej_ok"] += a; tot["it"] += len(it); tot["it_ok"] += b
    return cat["contenidos"], filas, tot


def main():
    dest_raiz = sys.argv[sys.argv.index("--destino") + 1] if "--destino" in sys.argv else "/mnt/project-files"
    hoy = datetime.date.today().isoformat()
    tmp = os.path.join(SAL, "biblioteca_vigente")
    shutil.rmtree(tmp, ignore_errors=True)
    n = 0
    md = [f"# Entrega modopaesmate · {hoy}", "",
          "Material vigente de los ejes Álgebra, Números, Geometría y Datos y Azar, de 7° básico a 4° medio. Esta carpeta se reconstruye completa "
          "con `herramientas/publicar_biblioteca.py`: lo que no está aquí no es la versión vigente.", ""]
    for eje, nombre in (("algebra", "Álgebra"), ("numeros", "Números"), ("geometria", "Geometría"), ("datos", "Datos y Azar")):
        conts, filas, tot = estado(eje)
        for c in conts:
            d = os.path.join(tmp, eje, c["nivel"])
            os.makedirs(d, exist_ok=True)
            for pref in ("ficha", "banco", "items"):
                for suf in ("", "_estudiante"):
                    f = os.path.join(SAL, f"{pref}_{c['id']}{suf}.pdf")
                    if os.path.exists(f):
                        shutil.copy2(f, d)
                        n += 1
                    t = f[:-4] + ".tex"
                    if os.path.exists(t):
                        os.makedirs(os.path.join(tmp, "latex", eje), exist_ok=True)
                        shutil.copy2(t, os.path.join(tmp, "latex", eje))
        md += [f"## {nombre}", "",
               f"{len(conts)} contenidos · {tot['ej']} ejercicios ({tot['ej_ok']} aprobados) · {tot['it']} ítems "
               f"({tot['it_ok']} aprobados).", "",
               "| Nivel | Contenido | Ejercicios | Ítems |", "|---|---|---|---|"] + filas + [""]
    os.makedirs(os.path.join(tmp, "guias_tp"), exist_ok=True)
    for f in glob.glob(os.path.join(SAL, "guias", "*.pdf")):
        shutil.copy2(f, os.path.join(tmp, "guias_tp"))
        n += 1
    os.makedirs(os.path.join(tmp, "app"), exist_ok=True)
    for k in ("algebra.json", "numeros.json", "geometria.json", "datos.json", "errores.json", "resumen.json"):
        f = os.path.join(SAL, "app", k)
        if os.path.exists(f):
            shutil.copy2(f, os.path.join(tmp, "app"))
    shutil.copy2(os.path.join(RAIZ, "docs", "FORMATO_APP.md"), os.path.join(tmp, "app"))
    os.makedirs(os.path.join(tmp, "app", "figuras"), exist_ok=True)
    for f in rutas.figuras(".svg"):  # <figure data-fig="ID"> de la app -> app/figuras/ID.svg
        shutil.copy2(f, os.path.join(tmp, "app", "figuras"))
    shutil.copy2(os.path.join(RAIZ, "plantillas", "modopaes.sty"), os.path.join(tmp, "latex"))
    md += ["## Carpetas", "",
           "- `algebra/<nivel>/`, `numeros/<nivel>/`, `geometria/<nivel>/` y `datos/<nivel>/`: por cada contenido, `ficha_`, `banco_`, `items_` (docente, con "
           "claves) e `items_..._estudiante`.",
           "- `guias_tp/`: guías de trabajo práctico, versión docente y estudiante.",
           "- `app/`: exportación para la página web, con su formato descrito en `app/FORMATO_APP.md`; las figuras de "
           "`<figure data-fig=\"ID\">` están en `app/figuras/ID.svg`.",
           "- `latex/`: fuentes `.tex`; compilan con `pdflatex` junto a `modopaes.sty`.", ""]
    open(os.path.join(tmp, "ENTREGA.md"), "w", encoding="utf-8").write("\n".join(md))
    # publicar: vigente/ se reemplaza completa
    vig = os.path.join(dest_raiz, "vigente")
    shutil.rmtree(vig, ignore_errors=True)
    shutil.copytree(tmp, vig)
    os.makedirs(os.path.join(dest_raiz, "entregas"), exist_ok=True)
    zz = os.path.join(dest_raiz, "entregas", f"modopaesmate_entrega_{hoy}.zip")
    with zipfile.ZipFile(zz, "w", zipfile.ZIP_DEFLATED) as z:
        for r, _, fs in os.walk(tmp):
            for f in fs:
                p = os.path.join(r, f)
                z.write(p, os.path.join("modopaesmate", os.path.relpath(p, tmp)))
    print(f"vigente/: {n} PDF · entrega: {zz} ({os.path.getsize(zz) // 1024} KB)")


if __name__ == "__main__":
    main()
