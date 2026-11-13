"""Muestra aleatoria completa de un nivel para revisión docente: de cada contenido toma ejercicios del banco
(uno por dificultad), un ejercicio de la ficha y un ítem de cada tipo, con todos sus campos.
Uso: python3 herramientas/muestra.py NIVEL [--semilla N]   -> salida/muestras/muestra_<NIVEL>.tex"""
import json
import os
import random
import sys

sys.path.insert(0, "herramientas")
from latex import tx  # noqa: E402

NOMBRE = {"7B": "7° básico", "8B": "8° básico", "1M": "1° medio", "2M": "2° medio", "3M": "3° medio", "4M": "4° medio"}
PRE = r"""\documentclass[10pt,letterpaper]{article}
\usepackage[margin=1.8cm]{geometry}
\usepackage{modopaes}
\setlength{\parindent}{0pt}
\newcommand{\campo}[1]{\textsf{\small\color{gray}#1:}\ }
\newcommand{\vacio}{\textcolor{red}{\textsf{\small (vacío)}}}
\begin{document}
"""


def v(s):
    return tx(s) if s and str(s).strip() else r"\vacio"


def tarjeta(cod, meta, campos):
    out = [r"\needspace{6\baselineskip}\noindent\rule{\linewidth}{0.4pt}\par",
           rf"\textbf{{\texttt{{{cod}}}}}\quad{{\small {meta}}}\par\smallskip"]
    for k, x in campos:
        out.append(rf"\campo{{{k}}}{x}\par\smallskip")
    return "\n".join(out)


def main():
    nivel = sys.argv[1]
    sem = int(sys.argv[sys.argv.index("--semilla") + 1]) if "--semilla" in sys.argv else 2026
    rnd = random.Random(f"{sem}-{nivel}")
    from latex import catalogo_completo
    cat = catalogo_completo(".")
    ACT = {"practica": "práctica", "representacion": "representación", "calculo_mental": "cálculo mental",
           "numero_que_falta": "número que falta", "detecta_el_error": "detecta el error",
           "problema_rutinario": "problema rutinario", "problema_no_rutinario": "problema no rutinario", "desafio": "desafío"}
    doc = [PRE, rf"{{\LARGE\bfseries Muestra aleatoria · {NOMBRE[nivel]}}}\par\smallskip",
           rf"{{\small Semilla {sem}. Por contenido: 3 ejercicios del banco (B, M, A), 1 ejercicio de la ficha, "
           r"1 ítem de selección múltiple y 1 de verdadero o falso; 1 de términos pareados por nivel. "
           r"En rojo, los campos vacíos.}\par\bigskip"]
    tps = []
    for c in cat["contenidos"]:
        if c["id"][:2] != nivel:
            continue
        d = c["carpeta"]
        nom = {s["id"]: s["nombre"] for s in c["subtemas"]}
        ej = json.load(open(f"{d}/ejercicios.json"))["ejercicios"]
        teo = json.load(open(f"{d}/teoria.json"))["bloques"]
        it = json.load(open(f"{d}/items.json"))["items"]
        doc.append(rf"\section*{{{c['id']} · {c['titulo']}}}")
        doc.append(r"\subsection*{Banco de ejercicios}")
        for dif in "BMA":
            pool = [e for e in ej if e["dificultad"] == dif]
            if not pool:
                doc.append(rf"\textit{{Sin ejercicios de dificultad {dif}.}}\par")
                continue
            e = rnd.choice(pool)
            meta = (f"{nom[e['subtema']]} · {ACT[e['actividad']]} · dificultad {e['dificultad']} · "
                    f"{e['revision']['estado'] if e['revision']['estado'] != 'pendiente' else r'\textcolor{red}{pendiente}'}")
            doc.append(tarjeta(e["id"], meta, [("Instrucción aprobada", v(e["instruccion"])),
                                               ("Instrucción original", v(e.get("instruccion_original"))),
                                               ("Enunciado", v(e["enunciado"])), ("Solución", v(e["solucion"]))]))
        doc.append(r"\subsection*{Ejercicio de la ficha}")
        pool = [(b, x) for b in teo for x in b["ejercicios"]["lista"]]
        b, x = rnd.choice(pool)
        doc.append(tarjeta(b["subtema"], nom[b["subtema"]], [("Instrucción", v(b["ejercicios"]["instruccion"])),
                                                             ("Enunciado", v(x["enunciado"])), ("Solución", v(x.get("solucion")))]))
        doc.append(r"\subsection*{Ítems}")
        for tipo in ("seleccion_multiple", "verdadero_falso"):
            i = rnd.choice([i for i in it if i["tipo"] == tipo])
            meta = f"{nom[i['subtema']]} · dificultad {i['dificultad']}"
            if tipo == "seleccion_multiple":
                alts = r"\\ ".join(f"{'ABCD'[k]}) {tx(a)}" for k, a in enumerate(i["alternativas"]))
                err = r"\\ ".join(f"{k}: {tx(t)}" for k, t in i["errores"].items()) or r"\vacio"
                campos = [("Enunciado", tx(i["enunciado"]) + (r"\par " + tx(i["complemento"]) if i.get("complemento") else "")),
                          ("Alternativas", r"\par " + alts), ("Clave", i["clave"]), ("Error de cada distractor", r"\par " + err)]
            else:
                campos = [("Afirmación", tx(i["enunciado"])), ("Valor", "Verdadero" if i["valor"] else "Falso"),
                          ("Justificación", v(i["justificacion"]))]
            doc.append(tarjeta(i["id"], meta, campos))
        tps += [(i, nom) for i in it if i["tipo"] == "terminos_pareados"]
    i, nom = rnd.choice(tps)
    a = r"\\ ".join(f"{k}. {tx(t)}" for k, t in enumerate(i["columna_a"], 1))
    b = r"\\ ".join(f"{'abcdefghij'[k]}) {tx(t)}" for k, t in enumerate(i["columna_b"]))
    doc.append(r"\section*{Términos pareados}")
    doc.append(tarjeta(i["id"], f"{nom[i['subtema']]} · dificultad {i['dificultad']}",
                       [("Instrucción", tx(i["enunciado"])), ("Columna A", r"\par " + a), ("Columna B", r"\par " + b),
                        ("Pares", ", ".join(f"{k}–{x}" for k, x in i["pares"].items()))]))
    doc.append(r"\end{document}")
    os.makedirs("salida/muestras", exist_ok=True)
    open(f"salida/muestras/muestra_{nivel}.tex", "w").write("\n".join(doc) + "\n")
    print(f"salida/muestras/muestra_{nivel}.tex")


if __name__ == "__main__":
    main()
