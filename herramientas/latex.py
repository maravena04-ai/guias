"""latex.py · Plantillas LaTeX de @modopaesmate: convierten los registros de contenido/ en .tex.

Reproducen exactamente el formato de las fábricas (doc.py, ficha.py, items.py y destacados.py), para que una guía
armada desde los JSON sea idéntica a la que producía el generador. Lo usan armar_guia.py y validar.py."""
import json
import os
import re

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LETRAS = "ABCD"

# Texto de nivel en las plantillas (tarea 2.5: en los datos solo se guarda el código).
NIVEL_TEXTO = {"7B": r"7.\textsuperscript{o} básico", "8B": r"8.\textsuperscript{o} básico", "1M": r"1.\textsuperscript{o} medio",
               "2M": r"2.\textsuperscript{o} medio", "3M": r"3.\textsuperscript{o} medio", "4M": r"4.\textsuperscript{o} medio"}
NIVEL_FICHA = {"7B": (r"$7^\circ$ Básico", r"$7^\circ$ básico"), "8B": (r"$8^\circ$ Básico", r"$8^\circ$ básico"),
               "1M": (r"$1^\circ$ Medio", r"$1^\circ$ medio"), "2M": (r"$2^\circ$ Medio", r"$2^\circ$ medio"),
               "3M": (r"$3^\circ$ Medio", r"$3^\circ$ medio"), "4M": (r"$4^\circ$ Medio", r"$4^\circ$ medio")}

MARCA_FIG = re.compile(r"\[\[fig:([A-Z0-9-]+)\]\]")
_cache_fig = {}


def figura(cod):
    if cod not in _cache_fig:
        _cache_fig[cod] = open(os.path.join(RAIZ, "figuras", cod + ".tex"), encoding="utf-8").read().rstrip("\n")
    return _cache_fig[cod]


_MARCA_INC = re.compile(r"(?:(?<=^)|(?<=[\s:;.,]))(?:([a-h])\)|\((i|ii|iii|iv|v|vi|vii|viii)\))(?=\s)")
_ROMANOS = ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii"]
_SEP = r"(?:\s|\\\\|\\qquad|\\quad|\\;|\\,|\\ |;)"


def _limpia(t):
    t = re.sub(r"^" + _SEP + "+", "", t)
    t = re.sub(_SEP + "+$", "", t)
    return re.sub(r"\s*\\\\\s*", " ", t).strip()


def _tabla_incisos(items):
    filas = []
    for k in range(0, len(items), 2):
        par = items[k:k + 2] + [("", "")] * (2 - len(items[k:k + 2]))
        filas.append(" & ".join(f"\\textbf{{{l}}}\\ {x}" if l else "" for l, x in par) + r"\\")
    return (r"{\renewcommand{\arraystretch}{1.35}\begin{tabularx}{\linewidth}{@{}>{\raggedright\arraybackslash}X"
            r">{\raggedright\arraybackslash}X@{}}" + "".join(filas) + r"\end{tabularx}}")


def incisos(t):
    """Enunciado con incisos en línea (a) ... b) ... o (i) ... (ii) ...): el texto común arriba y los incisos en una
    tabla de dos columnas. Si no hay al menos dos incisos seguidos desde a) o (i), o el enunciado trae figura o tabla,
    queda igual."""
    if not t or "tikzpicture" in t or "tabular" in t:
        return t
    ms = list(_MARCA_INC.finditer(t))
    let = [m for m in ms if m.group(1)]
    rom = [m for m in ms if m.group(2)]
    ok_let = len(let) >= 2 and [m.group(1) for m in let] == list("abcdefgh"[:len(let)])
    ok_rom = len(rom) >= 2 and [m.group(2) for m in rom] == _ROMANOS[:len(rom)]
    usar = sorted((let if ok_let else []) + (rom if ok_rom else []), key=lambda m: m.start())
    if not usar or not ok_let:
        return t
    tramos = [(m, t[m.end():(usar[i + 1].start() if i + 1 < len(usar) else len(t))]) for i, m in enumerate(usar)]
    base = _limpia(t[:usar[0].start()])
    bloques, actual, tipo = [], [], None
    for m, x in tramos:
        tp = "l" if m.group(1) else "r"
        if tp != tipo and actual:
            bloques.append(actual)
            actual = []
        tipo = tp
        actual.append((m.group(0), _limpia(x)))
    bloques.append(actual)
    if len(bloques) == 2 and bloques[0][0][0].endswith(")") and bloques[1][0][0].startswith("("):
        return base + r"\par\nopagebreak\smallskip" + _tabla_unir(bloques[0], bloques[1])
    return base + "".join(r"\par\nopagebreak\smallskip" + _tabla_incisos(b) for b in bloques)


def _tabla_unir(izq, der):
    """Ejercicio de unir: dos columnas enfrentadas, cada elemento con un punto para trazar la línea."""
    filas = []
    for k in range(max(len(izq), len(der))):
        a = f"\\textbf{{{izq[k][0]}}}\\ {izq[k][1]}" if k < len(izq) else ""
        b = f"\\textbf{{{der[k][0]}}}\\ {der[k][1]}" if k < len(der) else ""
        filas.append(f"{a} & {'$\\bullet$' if a else ''} & {'$\\bullet$' if b else ''} & {b}\\\\[6pt]")
    return (r"{\renewcommand{\arraystretch}{1.3}\begin{tabularx}{\linewidth}{@{}>{\raggedright\arraybackslash}X"
            r"c@{\hspace{2.6cm}}c>{\raggedright\arraybackslash}p{0.3\linewidth}@{}}" + "".join(filas) + r"\end{tabularx}}")


def tx(s):
    """Texto de un registro -> LaTeX: cambia cada marca [[fig:CÓDIGO]] por la fuente de la figura."""
    if s is None:
        return None
    return MARCA_FIG.sub(lambda m: figura(m.group(1)), s)


# =============================================================================== banco de ejercicios (doc.py)
PAPEL = {"carta": "letterpaper", "oficio": "paperwidth=21.6cm,paperheight=33cm"}  # oficio chileno: 21,6 x 33 cm


def _esc(t):
    return "".join("\\" + c if c in "&%#_$" else c for c in t)


def clase(hoja=None, pt=11):
    """\\documentclass, márgenes y modopaes. Sin hoja: carta con margen de 2 cm (documentos del repositorio).
    hoja (guía de la plataforma): {papel: carta|oficio, establecimiento, docente, logo (ruta)}; agrega \\datoshoja,
    que pone el logo y los datos del establecimiento en el encabezado."""
    if hoja is None:
        return f"\\documentclass[{pt}pt,letterpaper]{{article}}\n\\usepackage[margin=2cm]{{geometry}}\n\\usepackage{{modopaes}}\n"
    return (f"\\documentclass[{pt}pt]{{article}}\n"
            f"\\usepackage[{PAPEL[hoja.get('papel', 'carta')]},left=1.8cm,right=1.8cm,top=3cm,bottom=1.8cm,"
            "headheight=1.7cm,headsep=0.4cm]{geometry}\n\\usepackage{modopaes}\n"
            f"\\datoshoja{{{_esc(hoja.get('establecimiento', ''))}}}{{{_esc(hoja.get('docente', ''))}}}{{{hoja.get('logo', '')}}}\n")


def colores_tex(r):
    """Color de la guía elegido en la receta: "eje" (por defecto), "gris" o un color "#RRGGBB" institucional."""
    c = str(r.get("color") or "eje").strip()
    if c == "gris":
        return [r"\coloresgris"]
    if re.fullmatch(r"#?[0-9A-Fa-f]{6}", c):
        return [f"\\coloresinst{{{c.lstrip('#').upper()}}}"]
    return []


def preambulo_banco(hoja=None):
    return clase(hoja) + "\\setlist[enumerate]{label=\\textbf{\\arabic*.},itemsep=6pt}\n"


ESPACIO_CM = {"linea": 0.8, "corto": 2, "medio": 3.8, "largo": 8}


def espacio_tex(esp):
    """Espacio de respuesta bajo un ejercicio en la versión del estudiante (herramientas/web/estimar.py)."""
    if esp == "recta":
        return (r"\par\smallskip{\centering\begin{tikzpicture}\draw[{Stealth}-{Stealth}] (-7.3,0)--(7.3,0);"
                r"\foreach \x in {-7,...,7} \draw (\x*0.95,0.12)--(\x*0.95,-0.12);\end{tikzpicture}\par}")
    if esp == "grafico":
        return (r"\par\smallskip{\centering\begin{tikzpicture}[scale=0.45]\draw[gray!35,very thin] (-6,-5) grid (6,5);"
                r"\draw[-{Stealth}] (-6.3,0)--(6.4,0) node[right]{\small $x$};\draw[-{Stealth}] (0,-5.3)--(0,5.4) "
                r"node[above]{\small $y$};\end{tikzpicture}\par}")
    return f"\\par\\vspace{{{ESPACIO_CM.get(esp, 2)}cm}}"


def _visible(s):
    s = re.sub(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}", r"\1/\2", s or "")
    s = re.sub(r"\\[a-zA-Z]+\*?", "", s)
    s = re.sub(r"[{}$\\^_&]", "", s)
    return re.sub(r"\s+", " ", s).strip()


_DIRECTO = re.compile(r"^\s*(?:Representa|Escribe|Indica|Completa|Ordena|Clasifica|Identifica|Nombra|Marca|Une|Señala|"
                      r"Relaciona|Expresa|Redondea|Aproxima|Compara|Determina si|Decide si|¿)", re.I)
_EXPLICA = re.compile(r"justific|explic|demuestr|argument|por qu[ée]|describ|fundament|interpreta|significa", re.I)
_CALCULA = re.compile(r"calcul|resuelv|resolv|determin|encuentr|hall|simplific|reduc|factoriz|efect[úu]a|desarroll|"
                      r"despej|plantea|construy|demuestr|verific|compru", re.I)
_DIBUJA = re.compile(r"recta num[ée]rica|gr[áa]fic|dibuj|constru|traza|plano cartesiano|ubica", re.I)
ALTO_EST = {"linea": 1.5, "corto": 2.5, "medio": 3.5, "largo": 4.5}


_UNIR = re.compile(r"^\s*(?:Une|Relaciona|Asocia)\b", re.I)


def alto_respuesta(e):
    """Alto (cm) del espacio para responder, según lo que el estudiante debe escribir: el largo de la respuesta del
    solucionario y el tipo de pregunta. Preguntas directas (representa, escribe, ordena, ¿cuál...?) con respuesta corta
    llevan una o dos líneas; las que piden explicar llevan al menos 2,5 cm; los cálculos y problemas, lo que estima
    herramientas/web/estimar.py, sin bajar de lo que ocupa la respuesta. Devuelve "recta" o "grafico" si corresponde."""
    if e.get("_esp") in ("recta", "grafico"):
        return e["_esp"]
    if _UNIR.search(e.get("enunciado", "")) and "(i)" in e.get("enunciado", ""):
        return 0  # se responde uniendo con líneas: no lleva cuadrícula
    n = len(_visible(e.get("solucion")))
    sol = 1.0 if n <= 30 else 1.5 if n <= 70 else 2.5 if n <= 140 else 3.5 if n <= 250 else 4.5
    est = ALTO_EST.get(e.get("_esp"), 2.5)  # nunca más que la estimación de herramientas/web/estimar.py
    enun = e.get("enunciado", "")
    if re.search(r"(?:representa|ubica|marca)[^.?]*recta num[ée]rica", enun, re.I) and "[[fig:" not in enun:
        return "recta"
    if _DIBUJA.search(enun):  # hay que dibujar: se respeta la estimación
        return est
    if _EXPLICA.search(enun):
        return max(2.5, min(sol, est))
    if _DIRECTO.search(enun) and len(_visible(enun)) < 220:
        return min(sol, est)
    if "?" in enun and not _CALCULA.search(enun):  # pregunta de respuesta breve
        return max(1.5, min(sol, est))
    return est


def espacio_respuesta(e):
    a = alto_respuesta(e)
    if not a:
        return r"\par\medskip"
    return espacio_tex(a) if isinstance(a, str) else f"\\par\\vspace{{{a}cm}}"


def _lista(items, start, cols, sol=False):
    out = []
    if cols > 1:
        out.append(f"\\begin{{multicols}}{{{cols}}}")
    opt = f"start={start}" + (",itemsep=1pt" if sol else "")
    out.append(f"\\begin{{enumerate}}[{opt}]")
    for e in items:
        out.append("\\item " + (tx(e["solucion"]) if sol else f"\\dif{{{e['dificultad']}}} \\bloque{{{tx(e['enunciado'])}}}"
                                 + e.get("_espacio_tex", "")))
    out.append("\\end{enumerate}")
    if cols > 1:
        out.append("\\end{multicols}")
    return "\n".join(out)


def banco(nivel, cab, secciones, linea_extra=None, titulo_libre=False, hoja=None):
    """cab: titulo, tema_corto, subtitulo, oa. secciones: [{titulo, instruccion, columnas, columnas_solucion, nota, ejercicios}].
    hoja: papel y datos del establecimiento (guías de la plataforma; ver clase)."""
    total = sum(len(s["ejercicios"]) for s in secciones)
    t = [preambulo_banco(hoja),
         f"\\estilobanco{{{NIVEL_TEXTO[nivel]}}}{{{cab['tema_corto']}}}",
         "\\begin{document}",
         f"\\{'tituloguia' if titulo_libre else 'titulobanco'}{{{cab['titulo']}}}{{{cab['subtitulo']}}}"
         f"{{{NIVEL_TEXTO[nivel]} \\textbullet\\ {cab['oa']} \\textbullet\\ "
         + (linea_extra or f"{total} ejercicios con solucionario") + "}"]
    n = 1
    for i, s in enumerate(secciones, 1):
        t.append(f"\\seccion{{{i}. {s['titulo']}}}{{{s['instruccion']}}}")
        if s.get("nota"):
            t.append(tx(s["nota"]) + "\\par\\smallskip")
        t.append(_lista(s["ejercicios"], n, s["columnas"]))
        s["_start"] = n
        n += len(s["ejercicios"])
    t.append("\\newpage\\section*{Solucionario}")
    for i, s in enumerate(secciones, 1):
        t.append(f"\\subsection*{{{i}. {s['titulo']}}}")
        t.append(_lista(s["ejercicios"], s["_start"], s["columnas_solucion"], sol=True))
    t.append("\\end{document}")
    return "\n\n".join(t)


def banco_completo(ej):
    """ejercicios.json completo -> el banco tal como lo producía la fábrica."""
    secs = []
    for s in ej["banco"]["secciones"]:
        secs.append(dict(s, ejercicios=[e for e in ej["ejercicios"] if e["seccion"] == s["n"]]))
    return banco(ej["contenido"][:2], ej["banco"], secs)


# =============================================================================== ficha (ficha.py + destacados.py)
PRE_FICHA = r"""\documentclass[10pt,a4paper]{article}
\usepackage[left=2.5cm,right=2.5cm,top=2.3cm,bottom=2cm,headheight=1.3cm]{geometry}
\usepackage{modopaes}
\setlist[enumerate,1]{label=\arabic*),itemsep=4pt}
\setlist[enumerate,2]{itemsep=8pt}
\renewcommand{\docente}{%s}
\renewcommand{\ciudad}{%s}
\renewcommand{\logo}{logo}
"""
INTRO_PROBLEMAS = (r"Aplica los cuatro pasos: \textbf{1)} identificar qué se pregunta, \textbf{2)} identificar "
                   r"los datos útiles, \textbf{3)} pensar una estrategia y llevarla a cabo, \textbf{4)} comprobar la solución.")


def _recuadros(b):
    return [f"\\importante{{{tx(x)}}}" for x in b.get("importante", [])] + \
           [f"\\observacion{{{tx(x)}}}" for x in b.get("observacion", [])]


_REL = re.compile(r"=|\\iff|\\Leftrightarrow|\\Longleftrightarrow|\\Rightarrow|\\Longrightarrow|<|>|\\le|\\ge|\\neq|\\ne\\b|"
                  r"\\to|\\rightarrow|\\in\\b|\\approx|\\sim|\\cong|\\parallel|\\perp|\\subset|:")


def _plano(t):
    return re.sub(r"\\(?:,|;|quad|qquad|left|right|dfrac|tfrac|frac|text|mathrm|\s)|[\s$\\{}]", "", t or "")


def definicion_redundante(b):
    """La fórmula del recuadro no aporta: repite algo que la explicación ya dijo y no expresa ninguna relación
    (por ejemplo «(0,c)» después de «la parábola corta al eje Y en (0,c)»). Así no se muestra como propiedad."""
    d = b.get("definicion") or ""
    return bool(d) and not _REL.search(d) and _plano(d) in _plano(b.get("explicacion", ""))


def bloque_ampliado(b, a):
    """Un subtema con teoría ampliada (estilo ficha de trabajo): explicación en párrafos, definiciones, criterios,
    recordemos, pasos a seguir y ejemplos resueltos paso a paso. b: bloque de teoria.json; a: de teoria_ampliada.json."""
    t = [f"\\item \\textbf{{{b['titulo']}:}} " + "\\par ".join(tx(p) for p in (a.get("explicacion") or [b["explicacion"]]))]
    if a.get("lista"):
        t.append(r"\begin{itemize}[leftmargin=1.5em,itemsep=1pt]" + "".join(f"\\item {tx(x)}" for x in a["lista"]) + r"\end{itemize}")
    t += [r"\begin{center}" + tx(f) + r"\end{center}" for f in a.get("figuras", [])]
    if b.get("ilustracion"):
        t.append(tx(b["ilustracion"]))
    defs = [(d["titulo"], d["contenido"]) for d in a.get("definiciones", [])]
    if b.get("definicion") and not defs and not definicion_redundante(b):
        defs.insert(0, ("En resumen:", b["definicion"]))
    if b.get("recuadro"):
        defs.insert(0, (b["recuadro"]["titulo"], b["recuadro"]["contenido"]))
    t += [f"\\recuadro{{{tx(ti)}}}{{{tx(c)}}}" for ti, c in defs]
    t += [f"\\recordemostexto{{{tx(x)}}}" for x in a.get("recordemos", [])]
    t += _recuadros(b) + [f"\\importante{{{tx(x)}}}" for x in a.get("importante", [])]
    if a.get("pasos"):
        t.append(f"\\textbf{{{a.get('pasos_titulo', 'Pasos a seguir')}:}}")
        t.append(r"\begin{enumerate}[label=\arabic*),itemsep=1pt]" + "".join(f"\\item {tx(x)}" for x in a["pasos"]) + r"\end{enumerate}")
    if not a.get("ejemplos"):
        a = dict(a, ejemplos=[dict(enunciado=e["enunciado"], pasos=[], resultado=e.get("resolucion", ""))
                              for e in b.get("ejemplos", [])])
    if a.get("ejemplos"):
        t.append(r"\textbf{Ejemplo:}")
        t.append(r"\begin{enumerate}[label=\Alph*),itemsep=6pt]")
        for e in a["ejemplos"]:
            pasos = "".join(f"\\item {tx(x)}" for x in e.get("pasos", []))
            t.append(f"  \\item \\bloque{{\\textbf{{{tx(e['enunciado'])}}}"
                     + (f"\\begin{{itemize}}[label=\\textcolor{{azul}}{{\\scriptsize$\\blacktriangleright$}},leftmargin=1.3em,"
                        f"itemsep=0pt,topsep=2pt]{pasos}\\end{{itemize}}" if pasos else "\\par")
                     + f"\\textbf{{Respuesta:}} {tx(e['resultado'])}}}")
        t.append(r"\end{enumerate}")
    return t


def bloque_ficha(b, ejercicios=None, con_ejercicios=True):
    """Un subtema de la ficha. ejercicios: lista alternativa de enunciados (guía con teoría)."""
    t = []
    if b.get("tipo") == "problemas":
        t.append(f"\\item \\textbf{{Resolución de problemas:}} {tx(b['explicacion'])}")
        if b.get("definicion"):
            t.append(f"\\definicion{{{tx(b['definicion'])}}}")
        if b.get("recuadro"):
            t.append(f"\\recuadro{{{tx(b['recuadro']['titulo'])}}}{{{tx(b['recuadro']['contenido'])}}}")
        t += _recuadros(b)
        varios = len(b["ejemplos"]) > 1
        for i, ej in enumerate(b["ejemplos"], 1):
            t.append(f"\\textbf{{Ejemplo{f' {i}' if varios else ''}:}} {tx(ej['enunciado'])}")
            if ej.get("pasos"):
                t.append(r"\begin{enumerate}[label=\textbf{Paso \arabic*:},leftmargin=*]")
                t += [f"  \\item {tx(p)}" for p in ej["pasos"]]
                t.append(r"\end{enumerate}")
            elif ej.get("resolucion"):
                t.append(f"\\textbf{{Resolución:}} {tx(ej['resolucion'])}")
        lista = b["ejercicios"]["lista"] if ejercicios is None else ejercicios
        if con_ejercicios and lista:
            t.append(r"\textbf{Ejercicios:}")
            t.append(r"\begin{enumerate}[label=\Alph*)]")
            t += [f"  \\item \\textbf{{{tx(e['enunciado'])}}}" for e in lista]
            t.append(r"\end{enumerate}")
        return t
    t.append(f"\\item \\textbf{{{b['titulo']}:}} {tx(b['explicacion'])}")
    if b.get("ilustracion"):
        t.append(tx(b["ilustracion"]))
    if b.get("definicion"):
        t.append(f"\\definicion{{{tx(b['definicion'])}}}")
    if b.get("recuadro"):
        t.append(f"\\recuadro{{{tx(b['recuadro']['titulo'])}}}{{{tx(b['recuadro']['contenido'])}}}")
    if b.get("recordemos"):
        t.append(f"\\recordemos{{{tx(b['recordemos'])}}}")
    t += _recuadros(b)
    if b["ejemplos"]:
        t.append(r"\textbf{Ejemplo:}")
        t.append(r"\begin{enumerate}[label=\Alph*)]")
        t += [f"  \\item {tx(e['enunciado'])}" + (f" {tx(e['resolucion'])}" if e.get("resolucion") else "") for e in b["ejemplos"]]
        t.append(r"\end{enumerate}")
    ej = b["ejercicios"]
    lista = ej["lista"] if ejercicios is None else ejercicios
    if con_ejercicios and lista:
        instr = ej["instruccion"]
        t.append(r"\textbf{Ejercicios:}" + (f" \\textit{{{tx(instr)}}}" if instr else ""))
        cols = ej["columnas"]
        if cols > 1:
            t.append(f"\\begin{{multicols}}{{{cols}}}")
        lab = r"\arabic*." if ej["numeracion"] == "arabic" else r"\Alph*)"
        t.append(f"\\begin{{enumerate}}[label={lab}]")
        t += [f"  \\item {tx(e['enunciado'])}" for e in lista]
        t.append(r"\end{enumerate}")
        if cols > 1:
            t.append(r"\end{multicols}")
    t.append("")
    return t


def ficha(teo, docente="Marcelo Aravena Sagardía", ciudad="Temuco", bloques=None):
    """teoria.json -> ficha teórico-práctica. bloques: subconjunto de bloques (por defecto, todos)."""
    nivel = teo["contenido"][:2]
    f = teo["ficha"]
    curso, oa_nivel = NIVEL_FICHA[nivel]
    oa_nivel = f["oa"].get("nivel_texto", oa_nivel)
    t = [PRE_FICHA % (docente, ciudad), r"\begin{document}", r"\estiloficha", r"\cabeceraficha",
         f"\\tituloficha{{{f['numero']}}}{{{tx(f['titulo'])}}}", f"\\datosestudiante{{{curso}}}",
         f"\\oa{{{f['oa']['numero']}}}{{{f['oa']['texto']}}}{{{oa_nivel}}}",
         f"\\oaguia{{{f['objetivo']}}}" if f["objetivo"] else "",
         r"\textbf{Indicadores de evaluación:}", r"\begin{itemize}"]
    t += [f"  \\item {i}" for i in f["indicadores"]]
    t += [r"\end{itemize}", "", f"\\textbf{{Definición:}} {tx(f['definicion'])}", ""]
    if f["ejemplo"]:
        t += [f"\\textbf{{Ejemplo:}} \\quad {tx(f['ejemplo'])}", ""]
    t.append(r"\begin{enumerate}")
    for b in (teo["bloques"] if bloques is None else bloques):
        t += bloque_ficha(b)
    return "\n".join(t + [r"\end{enumerate}", r"\end{document}"])


# =============================================================================== banco de ítems (items.py)
ITEMS_EXTRA = r"""\usepackage{longtable}
\newif\ifdocente
\docente%s
%% Etiqueta de contenido y dificultad: visible solo en la versión docente.
\newcommand{\etiq}[2]{\ifdocente\hfill{\scriptsize\textcolor{gray}{[#1 \textbullet\ #2]}}\fi}
\newcommand{\vf}{\makebox[1.2cm]{\hrulefill}\ }
\newcommand{\parte}[2]{\needspace{6\baselineskip}\section*{#1}\textit{#2}\par\smallskip}
\setlist[enumerate]{label=\textbf{\arabic*.},itemsep=10pt}
"""


def _alternativas(alts):
    """Alternativas cortas en una fila (4 columnas) o en 2x2; largas, una bajo otra."""
    vis = [len(re.sub(r"\\[a-zA-Z]+|[{}$^_\\]", "", a)) for a in alts]
    if len(alts) == 4 and not any("tikz" in a or "tabular" in a for a in alts) and max(vis) <= 34:
        cols = 4 if max(vis) <= 12 else 2
        cel = [f"{'ABCD'[i]})~{tx(a)}" for i, a in enumerate(alts)]
        filas = [" & ".join(cel[i:i + cols]) + r" \\" for i in range(0, 4, cols)]
        return ("\\nopagebreak\\par\\smallskip{\\renewcommand{\\arraystretch}{1.5}\\noindent\\begin{tabularx}{\\linewidth}{@{\\hspace{1.2em}}"
                + "*{%d}{>{\\raggedright\\arraybackslash}X}@{}}" % cols + "\n".join(filas) + "\\end{tabularx}}")
    return ("\\nopagebreak\\begin{enumerate}[label=\\Alph*),leftmargin=2.2em,itemsep=3pt,topsep=4pt]\n"
            + "\n".join(f"\\item {tx(a)}" for a in alts) + "\n\\end{enumerate}")


def items(nivel, cab, lista, nombres, docente=True, titulo=None, subtitulo=None, partes=("SM", "VF", "TP"), hoja=None):
    """lista: registros de items.json. nombres: código de subtema -> nombre (para la etiqueta docente).
    hoja: papel y datos del establecimiento (guías de la plataforma; ver clase)."""
    sm = [i for i in lista if i["tipo"] == "seleccion_multiple"]
    vf = [i for i in lista if i["tipo"] == "verdadero_falso"]
    tp = [i for i in lista if i["tipo"] == "terminos_pareados"]
    n_tp = sum(len(i["columna_a"]) for i in tp)
    niv = NIVEL_TEXTO[nivel]
    titulo = titulo or f"Banco de ítems: {cab['titulo']}"
    if subtitulo is None:
        subtitulo = (f"{{\\large Selección múltiple, verdadero o falso y términos pareados}}\\\\[2pt]"
                     f"{{\\small {niv} \\textbullet\\ {cab['oa']} \\textbullet\\ {len(sm)} de selección múltiple, "
                     f"{len(vf)} de verdadero o falso y {len(tp)} de términos pareados ({n_tp} pares)}}")
    t = [clase(hoja) + ITEMS_EXTRA % ("true" if docente else "false"),
         f"\\estilobanco{{{niv}}}{{{cab['tema_corto']}}}",
         "\\begin{document}",
         *([f"\\tituloguia{{{titulo}}}{{{subtitulo}}}{{}}"] if hoja else
           [f"\\begin{{center}}{{\\LARGE\\bfseries {titulo}}}\\\\[4pt]{subtitulo}\\end{{center}}", r"\lineaestudiante"])]
    rom = iter(["I", "II", "III"])
    if "SM" in partes and sm:
        t.append(f"\\parte{{{next(rom)}. Selección múltiple}}{{Marca la alternativa correcta. Solo una es correcta.}}")
        t.append(r"\begin{enumerate}")
        for it in sm:
            c, d = nombres[it["subtema"]], it["dificultad"]
            comp = it.get("complemento")
            t.append(f"\\item \\dif{{{d}}} \\bloque{{\\textbf{{{tx(it['enunciado'])}}} \\etiq{{{c}}}{{{d}}}"
                     + (f"\\par\\smallskip{{\\centering {tx(comp)}\\par}}" if comp else "")
                     + _alternativas(it["alternativas"]) + "}")
        t.append(r"\end{enumerate}")
    if "VF" in partes and vf:
        t.append(f"\\parte{{{next(rom)}. Verdadero o falso}}{{Escribe V si la afirmación es verdadera o F si es falsa. Justifica las falsas.}}")
        t.append(r"\begin{enumerate}[itemsep=7pt]")
        for it in vf:
            c, d = nombres[it["subtema"]], it["dificultad"]
            t.append(f"\\item \\dif{{{d}}} \\vf {tx(it['enunciado'])} \\etiq{{{c}}}{{{d}}}")
        t.append(r"\end{enumerate}")
    if "TP" in partes and tp:
        t.append(f"\\parte{{{next(rom)}. Términos pareados}}{{Escribe en cada línea la letra de la columna B que corresponde. En la columna B puede sobrar alguna opción.}}")
        t.append(r"\begin{enumerate}[itemsep=14pt]")
        for it in tp:
            a, b = it["columna_a"], it["columna_b"]
            cuerpo = []
            for i in range(max(len(a), len(b))):
                ca = f"{i + 1}. \\makebox[1cm]{{\\hrulefill}}\\ {tx(a[i])}" if i < len(a) else ""
                cb = f"{chr(97 + i)}) {tx(b[i])}" if i < len(b) else ""
                cuerpo.append(f"\\rule[-2.4ex]{{0pt}}{{6.4ex}}{ca} & {cb} \\\\")
            c, d = nombres[it["subtema"]], it["dificultad"]
            t.append(f"\\item \\dif{{{d}}} \\begin{{minipage}}[t]{{0.96\\linewidth}}\\textbf{{{tx(it['enunciado'])}}} \\etiq{{{c}}}{{{d}}}\\par\\smallskip\n"
                     "\\begin{tabular}{@{}p{0.47\\linewidth}|p{0.45\\linewidth}@{}}\n"
                     "\\textbf{Columna A} & \\textbf{Columna B} \\\\ \\hline\n" + "\n".join(cuerpo) + "\n\\end{tabular}\\end{minipage}")
        t.append(r"\end{enumerate}")
    if docente:
        t.append(solucionario_items(sm, vf, tp, nombres))
    t.append(r"\end{document}")
    return "\n\n".join(t)


def solucionario_items(sm, vf, tp, nombres):
    t = [r"\newpage\section*{Solucionario}"]
    rom = iter(["I", "II", "III"])
    if sm:
        r = next(rom)
        t.append(f"\\subsection*{{{r}. Selección múltiple: claves}}")
        filas, fila = [], []
        for i, it in enumerate(sm, 1):
            fila.append(f"{i}. {it['clave']}")
            if len(fila) == 8:
                filas.append(fila); fila = []
        if fila:
            filas.append(fila + [""] * (8 - len(fila)))
        t.append("\\begin{center}\\begin{tabular}{|c|c|c|c|c|c|c|c|}\\hline\n" + "\n".join(" & ".join(f) + r" \\ \hline" for f in filas)
                 + "\n\\end{tabular}\\end{center}")
        t.append(f"\\subsection*{{{r}. Análisis de distractores}}{{\\small")
        t.append(r"\begin{enumerate}[itemsep=3pt]")
        for it in sm:
            errs = "; ".join(f"{L}) {tx(it['errores'][L])}" for L in LETRAS if L in it["errores"])
            t.append(f"\\item \\textbf{{Clave {it['clave']}.}} {errs}.")
        t.append(r"\end{enumerate}}")
    if vf:
        t.append(f"\\subsection*{{{next(rom)}. Verdadero o falso}}{{\\small")
        t.append(r"\begin{enumerate}[itemsep=3pt]")
        for it in vf:
            t.append(f"\\item \\textbf{{{'V' if it['valor'] else 'F'}.}} {tx(it['justificacion'])}")
        t.append(r"\end{enumerate}}")
    if tp:
        t.append(f"\\subsection*{{{next(rom)}. Términos pareados}}")
        t.append(r"\begin{enumerate}[itemsep=3pt]")
        for it in tp:
            t.append("\\item " + ", \\ ".join(f"{k}--{c}" for k, c in it["pares"].items()))
        t.append(r"\end{enumerate}")
    t.append(r"\subsection*{Tabla de especificaciones}")
    t.append(tabla_especificaciones(sm + vf + tp, nombres))
    return "\n\n".join(t)


def tabla_especificaciones(todos, nombres, desarrollo=()):
    cont = []
    for it in list(todos) + list(desarrollo):
        if it["subtema"] not in cont:
            cont.append(it["subtema"])
    col_dev = bool(desarrollo)

    def fila(nombre, grupo, dev):
        cnt = [sum(i["tipo"] == k for i in grupo) for k in ("seleccion_multiple", "verdadero_falso", "terminos_pareados")]
        celdas = [nombre] + [str(x) for x in cnt] + ([str(len(dev))] if col_dev else [])
        celdas += [str(sum(i["dificultad"] == d for i in list(grupo) + list(dev))) for d in "BMA"]
        return " & ".join(celdas) + r" \\"

    filas = [fila(nombres[c], [i for i in todos if i["subtema"] == c], [e for e in desarrollo if e["subtema"] == c]) for c in cont]
    filas.append(r"\hline " + fila(r"\textbf{Total}", todos, desarrollo))
    cab = r"\textbf{Contenido} & \textbf{SM} & \textbf{VF} & \textbf{TP} & " + (r"\textbf{Des.} & " if col_dev else "") + \
          r"\textbf{B} & \textbf{M} & \textbf{A} \\ \hline"
    cols = "|p{6.2cm}|c|c|c|" + ("c|" if col_dev else "") + "c|c|c|"
    return "{\\small\\begin{longtable}{" + cols + "}\\hline\n" + cab + "\n" + "\n".join(filas) + "\n\\hline\\end{longtable}}"


def items_completo(it, nombres, docente=True):
    return items(it["contenido"][:2], it["banco_items"], it["items"], nombres, docente=docente)


def cargar(ruta):
    return json.load(open(ruta, encoding="utf-8"))


EJES_CATALOGO = ("numeros", "algebra", "geometria", "datos")


def catalogo_completo(raiz):
    """Une los catálogos por eje (curriculo/numeros.json, curriculo/algebra.json, ...) en uno solo."""
    cats = [cargar(os.path.join(raiz, "curriculo", e + ".json")) for e in EJES_CATALOGO
            if os.path.exists(os.path.join(raiz, "curriculo", e + ".json"))]
    return {"ejes": [c["eje"] for c in cats], "contenidos": [x for c in cats for x in c["contenidos"]]}
