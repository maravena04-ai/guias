"""Fábricas de contenido: regenera todo el material del eje Números con los scripts originales.
Uso (desde esta carpeta):  python3 construir.py          -> .tex en salida/fabricas/ y contenido completo en salida/fabricas/crudo/
                           python3 construir.py --pdf    -> además compila con pdflatex (dos pasadas)

Desde la reorganización (plan de mejoras, nov 2026) las fábricas ya no son la fuente del material de los niveles
migrados (por ahora 7° básico): la fuente son los JSON de contenido/. Las fábricas sirven para crear contenido
nuevo y, mientras un nivel no se migre, para producir sus guías. Los .tex quedan en salida/, que no va a Git."""
import glob
import os
import shutil
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
SALIDA = os.path.join(RAIZ, "salida", "fabricas")
PLANTILLAS = os.path.join(RAIZ, "plantillas")
ORDEN = ["banco_7b", "banco_8b", "banco_1m", "n_enteros_fichas",
         "n7_racionales", "n8_racionales", "n1m_racionales",
         "linea_potencias", "linea_raices", "linea_porcentajes", "n3m_complejos",
         "fichas_potencias", "fichas_raices", "fichas_porcentajes", "fichas_complejos",
         "destacados",  # inserta los recuadros en las fichas ya generadas (después de todas las fichas)
         "items_7b_racionales", "items_enteros", "items_racionales", "items_potencias", "items_raices",
         "items_porcentajes", "items_complejos"]  # bancos de ítems (formatos derivados)


def compilar(tex):
    """Compila con pdflatex usando la única copia de modopaes.sty (plantillas/)."""
    d, n = os.path.split(tex)
    env = dict(os.environ, TEXINPUTS=PLANTILLAS + os.pathsep + os.environ.get("TEXINPUTS", ""))
    for _ in range(2):
        subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", n], cwd=d, env=env,
                       stdout=subprocess.DEVNULL, check=True)
    for ext in (".aux", ".log", ".out"):
        p = tex[:-4] + ext
        if os.path.exists(p):
            os.remove(p)


def main():
    if os.path.isdir(SALIDA):
        shutil.rmtree(SALIDA)
    os.makedirs(os.path.join(SALIDA, "meta"))
    for s in ORDEN:
        print("·", s)
        subprocess.run([sys.executable, s + ".py"], cwd=AQUI, check=True)
    texs = sorted(glob.glob(os.path.join(SALIDA, "*.tex")))
    if "--pdf" in sys.argv:
        for tex in texs:
            compilar(tex)
    print(len(texs), "archivos .tex en", SALIDA)


if __name__ == "__main__":
    main()
