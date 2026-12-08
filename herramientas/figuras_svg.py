"""figuras_svg.py · Convierte cada figura de figuras/<código>.tex en figuras/<código>.svg (tarea 2.7).

La fuente LaTeX/TikZ sigue siendo la referencia (armar_guia.py la inserta tal cual en el PDF); el SVG es lo que
muestran la web y la app. Solo recompila las figuras cuyo .svg falta o es más antiguo que su .tex.
Uso (desde la raíz):  python3 herramientas/figuras_svg.py [--todas] [prefijo ...]
  con prefijos (por ejemplo 2M-ALG-INV-P), solo las figuras cuyo código empieza así.
Requiere pdflatex y pdf2svg (o, si no está, pdftocairo de poppler)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_H = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)).split(_os.sep + "herramientas")[0], "herramientas")
if _H not in _sys.path:
    _sys.path.append(_H)
import rutas  # noqa: E402  (dónde vive cada figura: carpeta figuras/ de su unidad)
import glob
import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOC = r"""\documentclass[varwidth=15cm,border=3pt]{standalone}
\usepackage{modopaes}
\begin{document}
%s
\end{document}
"""


def convertir(tex, tmp):
    cod = os.path.basename(tex)[:-4]
    fuente = open(tex, encoding="utf-8").read().strip()
    # Las figuras en línea con texto usan $...$; en una figura suelta basta con el dibujo.
    open(os.path.join(tmp, cod + ".tex"), "w", encoding="utf-8").write(DOC % fuente)
    env = dict(os.environ, TEXINPUTS=os.path.join(RAIZ, "plantillas") + os.pathsep + os.environ.get("TEXINPUTS", ""))
    r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", cod + ".tex"], cwd=tmp, env=env,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if r.returncode:
        print("ERROR", cod, r.stdout.decode(errors="ignore")[-600:])
        return False
    pdf = os.path.join(tmp, cod + ".pdf")
    if shutil.which("pdf2svg"):
        subprocess.run(["pdf2svg", pdf, tex[:-4] + ".svg"], check=True)
    else:
        subprocess.run(["pdftocairo", "-svg", pdf, tex[:-4] + ".svg"], check=True)
    return True


def main():
    if not shutil.which("pdflatex"):
        sys.exit("falta pdflatex")
    if not (shutil.which("pdf2svg") or shutil.which("pdftocairo")):
        sys.exit("falta pdf2svg (o pdftocairo)")
    todas = "--todas" in sys.argv
    prefijos = [a for a in sys.argv[1:] if not a.startswith("--")]
    pend = [t for t in rutas.figuras(".tex")
            if (not prefijos or os.path.basename(t).startswith(tuple(prefijos)))
            and (todas or not os.path.exists(t[:-4] + ".svg") or os.path.getmtime(t[:-4] + ".svg") < os.path.getmtime(t))]
    def una(t):
        with tempfile.TemporaryDirectory() as tmp:
            return convertir(t, tmp)
    with ThreadPoolExecutor(max_workers=os.cpu_count() or 2) as ex:
        ok = sum(ex.map(una, pend))
    print(f"{ok} de {len(pend)} figuras convertidas a SVG")


if __name__ == "__main__":
    main()
