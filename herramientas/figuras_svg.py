"""figuras_svg.py · Convierte cada figura de figuras/<código>.tex en figuras/<código>.svg (tarea 2.7).

La fuente LaTeX/TikZ sigue siendo la referencia (armar_guia.py la inserta tal cual en el PDF); el SVG es lo que
muestran la web y la app. Solo recompila las figuras cuyo .svg falta o es más antiguo que su .tex.
Uso (desde la raíz):  python3 herramientas/figuras_svg.py [--todas]
Requiere pdflatex y pdf2svg."""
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
    subprocess.run(["pdf2svg", os.path.join(tmp, cod + ".pdf"), tex[:-4] + ".svg"], check=True)
    return True


def main():
    for prog in ("pdflatex", "pdf2svg"):
        if not shutil.which(prog):
            sys.exit(f"falta {prog}")
    todas = "--todas" in sys.argv
    pend = [t for t in sorted(glob.glob(os.path.join(RAIZ, "figuras", "*.tex")))
            if todas or not os.path.exists(t[:-4] + ".svg") or os.path.getmtime(t[:-4] + ".svg") < os.path.getmtime(t)]
    def una(t):
        with tempfile.TemporaryDirectory() as tmp:
            return convertir(t, tmp)
    with ThreadPoolExecutor(max_workers=os.cpu_count() or 2) as ex:
        ok = sum(ex.map(una, pend))
    print(f"{ok} de {len(pend)} figuras convertidas a SVG")


if __name__ == "__main__":
    main()
