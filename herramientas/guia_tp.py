"""guia_tp.py · Guía teórico-práctica con el diseño de referencia del docente (plantillas/guiatp.sty).

Cada lección agrupa subtemas: encabezado de color, objetivo, teoría de cada subtema (explicación, recuadros, figura,
ejemplos guiados), ejercitación de desarrollo sin espacio (se trabaja en el cuaderno) y preguntas de cierre de
selección múltiple. Al final, el solucionario con habilidad, dificultad y respuesta.

Receta (recetas/*.json):
  {"tipo": "guia_tp", "contenido": "2M-ALG-INV", "titulo": "...", "semilla": 1,
   "lecciones": [{"titulo": "...", "subtitulo": "...", "objetivo": "...", "subtemas": ["2M-ALG-INV-01", ...],
                  "ejercicios": 16, "cierre": 5}]}
Uso:  python3 herramientas/armar_guia.py receta recetas/guia_tp_funcion_inversa.json --pdf"""
import random

import latex as L

COLORES = [("TealP", "TealD"), ("PlumP", "PlumD"), ("SageP", "SageD"), ("TerraP", "TerraD"), ("RoseP", "RoseD"), ("GoldP", "GoldD")]
DIF = {"B": "Básica", "M": "Media", "A": "Alta"}
MEZCLA = {"B": 0.35, "M": 0.45, "A": 0.20}
PRE = r"""\documentclass[10pt,letterpaper]{article}
\usepackage{guiatp}
\renewcommand{\tematp}{%s}
\begin{document}
"""



def _con(c):
    """Frase que define el concepto, antes de la fórmula (04-12-2026)."""
    return f"\\par {L.tx(c)}" if c else ""


def _lec(lec):
    """Lectura de la fórmula: una línea natural por símbolo, en letra pequeña bajo la fórmula (04-12-2026)."""
    t = L.lectura_tex(lec)
    return f"\\par\\smallskip{{\\small\\raggedright {t}\\par}}" if t else ""


def mlines(tex):
    """Una \\mathline por renglón (el entorno $...$ no admite \\\\)."""
    partes = [tex] if "\\begin" in tex else tex.split("\\\\")
    return "".join(f"\\mathline{{{p}}}" for p in partes)

def habilidad(r):
    """Habilidad del registro; si no la trae, se propone según la actividad (borrador, la decide el docente)."""
    if r.get("habilidad"):
        return r["habilidad"]
    e = (r.get("enunciado") or "").lower()
    if any(p in e for p in ("explica", "justifica", "por qué", "¿es ", "¿son ")):
        return "Argumentar"
    if r.get("tipo") == "seleccion_multiple":
        if any(p in e for p in ("pesos", "cobra", "taxi", "población", "capital", "auto ", "sustancia", "conversión", "precio")):
            return "Modelar"
        if any(p in e for p in ("gráfic", "punto", "tabla", "reflej", "función modela", "representa")):
            return "Representar"
    act = r.get("actividad", "")
    if act.startswith("problema"):
        return "Modelar"
    if act == "representacion":
        return "Representar"
    if act in ("detecta_el_error", "desafio"):
        return "Argumentar"
    return "Resolver problemas"


def elegir(pool, n, rng):
    """n ejercicios con la mezcla 35/45/20, sin repetir enunciados, en el orden del banco."""
    cuota = {d: round(n * p) for d, p in MEZCLA.items()}
    cuota["M"] += n - sum(cuota.values())
    el = []
    for d in "BMA":
        cand = [e for e in pool if e["dificultad"] == d]
        rng.shuffle(cand)
        el += cand[:cuota[d]]
    faltan = n - len(el)
    if faltan > 0:
        resto = [e for e in pool if e not in el]
        rng.shuffle(resto)
        el += resto[:faltan]
    return sorted(el, key=lambda e: e["id"])


def _teoria(b, k, oscuro):
    t = []
    if b.get("tipo") == "problemas":
        t.append(f"\\sectitle{{{oscuro}}}{{{k}. {b['titulo']}}}")
        t.append(L.tx(b["explicacion"]))
        if b.get("definicion"):
            t.append(f"\\begin{{keybox}}\\textbf{{Definición.}}" + _con(b.get("definicion_concepto")) + mlines(L.tx(b['definicion'])) + _lec(b.get("definicion_lectura")) + "\\end{keybox}")
        if b.get("recuadro"):
            t.append(f"\\begin{{keybox}}\\textbf{{{L.tx(b['recuadro']['titulo'])}}}" + _con(b['recuadro'].get('concepto')) + mlines(L.tx(b['recuadro']['contenido'])) + _lec(b['recuadro'].get('lectura')) + "\\end{keybox}")
        varios = len(b["ejemplos"]) > 1
        for n, ej in enumerate(b["ejemplos"], 1):
            t.append(f"\\begin{{guidedexample}}{{{oscuro}}}\n\\exampletitle{{{oscuro}}}{{{n if varios else ''}}}\n{L.tx(ej['enunciado'])}")
            if ej.get("pasos"):
                t += [f"\\step{{Paso {i}.}}{{{L.tx(p)}}}" for i, p in enumerate(ej["pasos"], 1)]
            elif ej.get("resolucion"):
                t.append(f"\\step{{Resolución.}}{{{L.tx(ej['resolucion'])}}}")
            t.append("\\end{guidedexample}")
        return t
    t.append(f"\\sectitle{{{oscuro}}}{{{k}. {b['titulo']}}}")
    t.append(L.tx(b["explicacion"]))
    if b.get("definicion"):
        t.append(f"\\begin{{keybox}}\\textbf{{Definición.}}" + _con(b.get("definicion_concepto")) + mlines(L.tx(b['definicion'])) + _lec(b.get("definicion_lectura")) + "\\end{keybox}")
    if b.get("recuadro"):
        t.append(f"\\begin{{keybox}}\\textbf{{{L.tx(b['recuadro']['titulo'])}}}" + _con(b['recuadro'].get('concepto')) + mlines(L.tx(b['recuadro']['contenido'])) + _lec(b['recuadro'].get('lectura')) + "\\end{keybox}")
    if b.get("ilustracion"):
        t.append(L.tx(b["ilustracion"]))
    for x in b.get("importante", []):
        t.append(f"\\begin{{errorbox}}\\textbf{{Atención.}} {L.tx(x)}\\end{{errorbox}}")
    for x in b.get("observacion", []):
        t.append(f"\\begin{{keybox}}\\textbf{{Observación.}} {L.tx(x)}\\end{{keybox}}")
    for i, e in enumerate(b["ejemplos"], 1):
        t.append(f"\\begin{{guidedexample}}{{{oscuro}}}\n\\exampletitle{{{oscuro}}}{{{i}}}\n{L.tx(e['enunciado'])}"
                 + (f"\n\\step{{Resolución.}}{{{L.tx(e['resolucion'])}}}" if e.get("resolucion") else "")
                 + "\n\\end{guidedexample}")
    return t


def guia(r, cat_contenido, teo, ej, it, docente=True):
    ver_hab = r.get("mostrar_habilidad", False)   # la habilidad es dato interno: no se muestra salvo que se pida
    rng = random.Random(r.get("semilla", 1))
    bloques = {b["subtema"]: b for b in teo["bloques"]}
    t = [PRE % r.get("tema", teo["ficha"]["titulo"])]
    sol = []
    for n, lec in enumerate(r["lecciones"], 1):
        claro, oscuro = COLORES[(n - 1) % len(COLORES)]
        subs = lec["subtemas"]
        t.append(f"\\lessonheader{{{n:02d}}}{{{lec['titulo']}}}{{{claro}}}{{{oscuro}}}{{{lec.get('subtitulo', '')}}}")
        t.append(f"\\objective{{{L.tx(lec.get('objetivo') or teo['ficha']['objetivo'])}}}")
        k = 0
        if n == 1 and teo["ficha"].get("definicion"):
            t.append(f"\\begin{{keybox}}\\textbf{{Definición fundamental.}} {L.tx(teo['ficha']['definicion'])}\\end{{keybox}}")
        for s in subs:
            if s in bloques:
                k += 1
                t += _teoria(bloques[s], k, oscuro)
        # ejercitación
        pool = [e for e in ej["ejercicios"] if e["subtema"] in subs]
        # cantidad elegida por el docente: par de 6 a 20 (regla 14 de docs/REGLAS_GUIAS.md), en dos columnas
        lista = elegir(pool, L.cantidad_ejercicios(lec.get("ejercicios", 16), f"lección {n}: ejercicios"), rng)
        if len(lista) % 2:
            lista = lista[:-1]
        k += 1
        t.append(f"\\sectitle{{{oscuro}}}{{{k}. Ejercitación de desarrollo}}\n\\worknote")
        t.append("\\begin{multicols}{2}")
        instr, num = None, 0
        for e in sorted(lista, key=lambda e: (e["seccion"], e["id"])):
            if e["instruccion"] != instr:
                if instr is not None:
                    t.append("\\end{enumerate}")
                instr = e["instruccion"]
                t.append(f"\\instr{{{L.tx(instr)}}}")
                t.append(f"\\begin{{enumerate}}[label=\\textbf{{\\arabic*.}},itemsep=2.4mm,start={num + 1}]")
            num += 1
            e["_n"] = num
            t.append(f"\\item {L.tx(e['enunciado'])}")
        t.append("\\end{enumerate}\n\\end{multicols}")
        # cierre
        sm = [i for i in it["items"] if i["tipo"] == "seleccion_multiple" and i["subtema"] in subs]
        rng.shuffle(sm)
        sm = sorted(sm[:lec.get("cierre", 5)], key=lambda i: "BMA".index(i["dificultad"]))
        if sm:
            k += 1
            t.append(f"\\Needspace{{12\\baselineskip}}\\sectitle{{{oscuro}}}{{{k}. Preguntas de cierre}}")
            for j, i in enumerate(sm, 1):
                alts = "\n".join(f"\\item {L.tx(a)}" for a in i["alternativas"])
                t.append(f"\\altqwide{{{j}}}{{{habilidad(i) if ver_hab else ''}}}{{{L.tx(i['enunciado'])}}}{{\n{alts}}}")
        t.append("\\newpage")
        sol.append((n, lec, oscuro, sorted(lista, key=lambda e: e["_n"]), sm))
    if docente:
        t.append("\\sectitle{SolD}{Solucionario}\n{\\small Soluciones de la ejercitación de desarrollo y de las preguntas de cierre de cada lección.}")
        for n, lec, oscuro, lista, sm in sol:
            t.append(f"\\sectitle{{{oscuro}}}{{Lección {n} - {lec['titulo']}}}")
            for e in lista:
                t.append(f"\\begin{{solutionbox}}\\textbf{{Pregunta {e['_n']}}}\\par\\vspace{{.6mm}}" + (f"\\skill{{{habilidad(e)}}}\\hspace{{.7mm}}" if ver_hab else "") +
                         f"\\diff{{{DIF[e['dificultad']]}}}\\par\\vspace{{1.1mm}}\\textbf{{Respuesta.}} {L.tx(e['solucion'])}\\end{{solutionbox}}")
            if sm:
                claves = " - ".join(i["clave"] for i in sm)
                t.append(f"\\begin{{solutionbox}}\\textbf{{Preguntas de cierre 1-{len(sm)}.}}\\par\\vspace{{1mm}}\\ans{{{claves}}}\\end{{solutionbox}}")
    t.append("\\end{document}")
    return "\n\n".join(t)
