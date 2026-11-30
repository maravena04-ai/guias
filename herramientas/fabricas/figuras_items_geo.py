"""figuras_items_geo.py · Figuras para los ítems de alternativas de Geometría (pedido del docente, 27-11-2026).

El banco de alternativas de Geometría se escribió casi entero sin figuras (las medidas van en el enunciado). Este
script dibuja una figura para cada ítem que la necesita, con el estándar de docs/GEOMETRIA.md: trazo negro, solo
nombres y expresiones del enunciado en la figura, proporciones fieles a las medidas (o \\noescala). No se dibuja
una figura cuando el ítem es de cálculo puro o cuando la figura daría la respuesta.

Cada figura se guarda como figuras/<código>.tex (por ejemplo figuras/7B-GEO-ANG-FSM12.tex) y el enunciado del
ítem termina con la marca \\\\[[fig:<código>]], con código = id con -SM cambiado por -FSM. Las figuras viven en los módulos figuras_items_geo_<nivel>.py.

Uso (desde la raíz):
    python3 herramientas/fabricas/figuras_items_geo.py              escribe las figuras y marca los ítems
    python3 herramientas/fabricas/figuras_items_geo.py --hoja       además arma salida/figuras_items_geo.pdf para revisar
    python3 herramientas/fabricas/figuras_items_geo.py 7B-GEO-ANG   solo ese contenido
Después: python3 herramientas/figuras_svg.py y python3 herramientas/huellas.py --liberar <ids> (lo imprime al final)."""
import glob
import importlib
import json
import os
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
RAIZ = os.path.dirname(os.path.dirname(AQUI))
MODULOS = ["figuras_items_geo_7b", "figuras_items_geo_8b", "figuras_items_geo_1m", "figuras_items_geo_2m",
           "figuras_items_geo_34m"]


def todas():
    figs = {}
    for m in MODULOS:
        try:
            mod = importlib.import_module(m)
        except ModuleNotFoundError as e:
            if e.name == m:
                continue
            raise
        figs.update(mod.FIGURAS)
    return figs


def codigo(item_id):
    """Código de la figura de un ítem: 7B-GEO-ANG-SM12 -> 7B-GEO-ANG-FSM12 (distinto del código del ítem)."""
    return item_id.replace("-SM", "-FSM")


def envolver(tikz):
    return tikz if tikz.lstrip().startswith("\\begin{center}") else "\\begin{center}" + tikz + "\\end{center}"


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    figs = {k: v for k, v in todas().items() if not args or any(k.startswith(a) for a in args)}
    marcados = []
    for f in sorted(glob.glob(os.path.join(RAIZ, "contenido", "geometria", "*", "*", "items.json"))):
        d = json.load(open(f, encoding="utf-8"))
        cambio = False
        for it in d["items"]:
            if it["id"] not in figs:
                continue
            with open(os.path.join(RAIZ, "figuras", codigo(it["id"]) + ".tex"), "w", encoding="utf-8") as fh:
                fh.write(envolver(figs[it["id"]]) + "\n")
            marca = f"[[fig:{codigo(it['id'])}]]"
            if marca not in it["enunciado"]:
                it["enunciado"] = it["enunciado"].rstrip() + "\\\\" + marca
                cambio = True
                marcados.append(it["id"])
        if cambio:
            with open(f, "w", encoding="utf-8") as fh:
                json.dump(d, fh, ensure_ascii=False, indent=1)
                fh.write("\n")
    faltan = {codigo(k) for k in figs} - {os.path.basename(p)[:-4] for p in glob.glob(os.path.join(RAIZ, "figuras", "*.tex"))}
    if faltan:
        print("ids sin ítem:", sorted(faltan))
    print(f"{len(figs)} figuras escritas; {len(marcados)} ítems marcados ahora")
    if marcados:
        print("Liberar huellas:\n  python3 herramientas/huellas.py --liberar " + " ".join(marcados))
    if "--hoja" in sys.argv:
        hoja(figs)


def hoja(figs):
    """PDF de revisión: cada figura con su id y el enunciado del ítem."""
    enun = {}
    for f in glob.glob(os.path.join(RAIZ, "contenido", "geometria", "*", "*", "items.json")):
        for it in json.load(open(f, encoding="utf-8"))["items"]:
            enun[it["id"]] = it["enunciado"].split("\\\\[[fig:")[0]
    cajas = []
    for k in sorted(figs):
        cajas.append("\\begin{minipage}[t]{0.48\\linewidth}\\textbf{\\small " + k + "}\\\\{\\footnotesize "
                     + enun.get(k, "") + "}\\par\\smallskip " + envolver(figs[k]) + "\\end{minipage}\\hfill")
    cuerpo = "\n".join(c + ("\n\n\\bigskip\n" if i % 2 else "") for i, c in enumerate(cajas))
    doc = ("\\documentclass[10pt,letterpaper]{article}\\usepackage[margin=1.5cm]{geometry}\\usepackage{modopaes}"
           "\\begin{document}\\raggedright\n" + cuerpo + "\n\\end{document}\n")
    out = os.path.join(RAIZ, "salida")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "figuras_items_geo.tex"), "w", encoding="utf-8") as fh:
        fh.write(doc)
    env = dict(os.environ, TEXINPUTS=os.path.join(RAIZ, "plantillas") + os.pathsep + os.environ.get("TEXINPUTS", ""))
    r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "figuras_items_geo.tex"], cwd=out,
                       env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print("hoja:", "salida/figuras_items_geo.pdf" if r.returncode == 0 else r.stdout.decode(errors="ignore")[-1500:])


if __name__ == "__main__":
    main()
