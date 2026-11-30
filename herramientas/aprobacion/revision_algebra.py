"""Cuaderno de aprobación de la ampliación del banco de Álgebra.

Cada sección agregada por herramientas/fabricas/algebra_ampliacion.py sale de un solo generador: todos sus ejercicios
tienen la misma forma y cambian solo los números. Por eso se aprueba la SECCIÓN (el modelo), mirando un ejemplo de
cada dificultad con su solución. El cuaderno muestra, por contenido, cada sección nueva con: subtema, actividad,
instrucción, cuántos ejercicios tiene por dificultad, un ejemplo B, M y A, y una casilla para marcar.

Uso (desde la raíz):  python3 herramientas/aprobacion/revision_algebra.py [--semilla N]  -> salida/revision/revision_ampliacion_algebra.tex
Con --pdf lo compila."""
import json
import os
import random
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # HERRAMIENTAS_EN_PATH: módulos de herramientas/

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from latex import tx  # noqa: E402
from armar_guia import compilar  # noqa: E402

NIVELES = {"7B": "7° básico", "8B": "8° básico", "1M": "1° medio", "2M": "2° medio", "3M": "3° medio", "4M": "4° medio"}
ACT = {"practica": "práctica", "representacion": "representación", "calculo_mental": "cálculo mental",
       "numero_que_falta": "número que falta", "detecta_el_error": "detecta el error",
       "problema_rutinario": "problema rutinario", "problema_no_rutinario": "problema no rutinario", "desafio": "desafío"}
PRE = r"""\documentclass[10pt,letterpaper]{article}
\usepackage[margin=1.7cm]{geometry}
\usepackage{modopaes}
\setlength{\parindent}{0pt}
\newcommand{\campo}[1]{\textsf{\small\color{gray}#1:}\ }
\newcommand{\casilla}{\fbox{\rule{0pt}{6pt}\rule{6pt}{0pt}}}
\begin{document}
"""


def main():
    sem = int(sys.argv[sys.argv.index("--semilla") + 1]) if "--semilla" in sys.argv else 2026
    rnd = random.Random(sem)
    cat = json.load(open("curriculo/algebra.json", encoding="utf-8"))
    tot_n = tot_s = 0
    cuerpo = []
    for c in cat["contenidos"]:
        doc = json.load(open(os.path.join(c["carpeta"], "ejercicios.json"), encoding="utf-8"))
        nom = {s["id"]: s["nombre"] for s in c["subtemas"]}
        secs = [s for s in doc["banco"]["secciones"] if s.get("origen") == "ampliacion"]
        nuevos = [e for e in doc["ejercicios"] if e.get("origen") == "ampliacion"]
        tot_n += len(nuevos)
        tot_s += len(secs)
        cuerpo.append(rf"\section*{{{c['id']} · {tx(c['titulo'])} \hfill{{\normalsize\mdseries {NIVELES[c['nivel']]}}}}}")
        cuerpo.append(rf"{{\small Banco original: {len(doc['ejercicios']) - len(nuevos)} ejercicios. "
                      rf"Ampliación: {len(nuevos)} ejercicios en {len(secs)} secciones. Total: {len(doc['ejercicios'])}.}}\par\medskip")
        for s in secs:
            es = [e for e in nuevos if e["seccion"] == s["n"]]
            cnt = {d: sum(e["dificultad"] == d for e in es) for d in "BMA"}
            cuerpo.append(r"\needspace{10\baselineskip}\noindent\rule{\linewidth}{0.4pt}\par")
            cuerpo.append(rf"\textbf{{Sección {s['n']}. {tx(s['titulo'])}}}\hfill\casilla\ Apruebo\quad\casilla\ Corregir\par\smallskip")
            cuerpo.append(rf"\campo{{Subtema}}{tx(nom[s['subtema']])} · {ACT[s['actividad']]} · "
                          rf"{len(es)} ejercicios (B {cnt['B']}, M {cnt['M']}, A {cnt['A']})\par")
            cuerpo.append(rf"\campo{{Instrucción}}{tx(s['instruccion'])}\par\smallskip")
            for d in "BMA":
                pool = [e for e in es if e["dificultad"] == d]
                if not pool:
                    continue
                e = rnd.choice(pool)
                cuerpo.append(rf"\textbf{{{d}}}\ \texttt{{\small {e['id'][len(c['id']) + 1:]}}}\quad {tx(e['enunciado'])}\par")
                cuerpo.append(rf"\hspace*{{1.2em}}\campo{{Solución}}{tx(e['solucion'])}\par\smallskip")
    cab = [PRE, r"{\LARGE\bfseries Ampliación del banco de Álgebra · cuaderno de aprobación}\par\smallskip",
           rf"{{\small {tot_n} ejercicios nuevos en {tot_s} secciones (17 contenidos, 7° básico a 4° medio). "
           r"Cada sección sale de un solo modelo: sus ejercicios tienen la misma forma y solo cambian los números, "
           r"que se calculan (no se escriben a mano). Basta aprobar el modelo mirando un ejemplo de cada dificultad. "
           rf"Si una sección se marca «Corregir», se ajusta el modelo y se regeneran todos sus ejercicios. Semilla de la muestra: {sem}.}}\par\bigskip"]
    os.makedirs("salida/revision", exist_ok=True)
    ruta = "salida/revision/revision_ampliacion_algebra.tex"
    open(ruta, "w", encoding="utf-8").write("\n".join(cab + cuerpo + [r"\end{document}"]) + "\n")
    print(ruta, tot_n, "ejercicios,", tot_s, "secciones")
    if "--pdf" in sys.argv:
        compilar(ruta)


if __name__ == "__main__":
    main()
