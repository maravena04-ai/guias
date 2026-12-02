"""alternativas.py · Guía de alternativas de la plataforma (plantillas/alternativas.sty).

Formato entregado por el docente (noviembre de 2026):
  · recuadro de encabezado (eje y nivel, título, contenidos, objetivo y Bases Curriculares; Nombre, Curso y Fecha),
  · indicaciones y un resumen breve del tema (una idea por temática, desde teoria.json),
  · cada pregunta en un recuadro con su número arriba y su habilidad abajo; si trae gráfico, las alternativas van a
    la izquierda y el gráfico a la derecha,
  · versión docente: solucionario con tabla de claves y, por pregunta, etiquetas de habilidad, dificultad y respuesta
    y el análisis de cada alternativa (campo "errores" del ítem).

Colores (receta "color"): la paleta nunca va fija.
  · sin color o "eje": la paleta azul y morado del diseño original,
  · "#RRGGBB": color institucional; el resto de la paleta se deriva de él,
  · ["#principal", "#secundario", "#acento"] o {"principal": ..., "secundario": ..., "acento": ...}: varios colores
    institucionales (los que falten se derivan del principal),
  · "gris": escala de grises para fotocopia.

Otros campos opcionales de la receta: "indicaciones" (texto), "resumen" (texto, lista de textos o false para omitirlo),
"minutos_por_pregunta" (por defecto 2; 0 lo omite).
Lo usa armar_guia.tex_receta cuando la receta es tipo alternativas, tiene hoja y su estilo no es "clasico"."""
import re

import latex as L
import editorial as E

NIVEL = {"7B": "7.° BÁSICO", "8B": "8.° BÁSICO", "1M": "1.° MEDIO", "2M": "2.° MEDIO", "3M": "3.° MEDIO",
         "4M": "4.° MEDIO"}
DIFICULTAD = {"B": "Baja", "M": "Media", "A": "Alta"}
_HEX = re.compile(r"#?([0-9A-Fa-f]{6})")
_FIG = re.compile(r"(?:\\\\\s*)?\\begin\{center\}\s*(\\begin\{tikzpicture\}.*\\end\{tikzpicture\}(?:\\noescala)?)"
                  r"\s*\\end\{center\}", re.S)


# =============================================================================== colores
def _hex(c):
    m = _HEX.fullmatch(str(c or "").strip())
    return m.group(1).upper() if m else None


def paleta(r):
    """Líneas LaTeX que definen la paleta de la guía (ver plantillas/alternativas.sty) y los colores de las figuras."""
    c = r.get("color")
    if c == "gris":
        return [r"\coloresgris",
                r"\definecolor{alPrincipal}{HTML}{1F2937}\definecolor{alSecundario}{HTML}{4B5563}"
                r"\definecolor{alAcento}{HTML}{374151}\definecolor{alAcentoC}{HTML}{E5E7EB}"]
    if isinstance(c, dict):
        cols = [_hex(c.get(k)) for k in ("principal", "secundario", "acento")]
    elif isinstance(c, (list, tuple)):
        cols = [_hex(x) for x in list(c)[:3]]
    else:
        cols = [_hex(c)]
    cols += [None] * (3 - len(cols))
    p, s, a = cols
    if not p:  # "eje" o sin color: paleta original del diseño (azul y morado)
        return []
    t = [f"\\coloresinst{{{p}}}", f"\\definecolor{{alPrincipal}}{{HTML}}{{{p}}}"]
    t.append(f"\\definecolor{{alSecundario}}{{HTML}}{{{s}}}" if s else r"\colorlet{alSecundario}{alPrincipal!78!white}")
    t.append(f"\\definecolor{{alAcento}}{{HTML}}{{{a}}}" if a else r"\colorlet{alAcento}{alPrincipal!80!black}")
    t.append(r"\colorlet{alAcentoC}{alAcento!13!white}")
    return t


# =============================================================================== resumen del tema
def _oraciones(s):
    """Divide un texto en oraciones sin cortar dentro de una fórmula ($...$)."""
    out, cur, dentro = [], "", False
    for i, ch in enumerate(s):
        cur += ch
        if ch == "$" and (i == 0 or s[i - 1] != "\\"):
            dentro = not dentro
        if ch in ".!?" and not dentro and (i + 1 == len(s) or s[i + 1] == " "):
            out.append(cur.strip())
            cur = ""
    if cur.strip():
        out.append(cur.strip())
    return out


def _breve(texto, largo):
    """Primeras oraciones de la explicación hasta unos `largo` caracteres (al menos una)."""
    ors = _oraciones(texto or "")
    t = ""
    for o in ors:
        if t and len(t) + len(o) > largo:
            break
        t = (t + " " + o).strip()
    return t


def resumen(r, subs, teo, nom):
    """[(temática, idea)] para el recuadro Resumen. Una idea breve por temática de las preguntas elegidas."""
    if r.get("resumen") is False:
        return []
    if r.get("resumen"):
        x = r["resumen"]
        return [("", L.tx(t)) for t in ([x] if isinstance(x, str) else x)]
    largo = 260 if len(subs) <= 4 else 150
    res = []
    for s in subs:
        b = teo.get(s) or {}
        idea = _breve(b.get("explicacion", ""), largo)
        if idea:
            res.append((_titulo(b.get("titulo") or nom.get(s, "")), L.tx(idea)))
    return res


def _titulo(t):
    return re.sub(r"\s*:\s*$", "", t.strip())


# =============================================================================== preguntas
def _figura(it):
    """(texto sin la figura, figura o None). La figura puede venir en el enunciado o en el complemento."""
    enun, comp = L.tx(it["enunciado"]), L.tx(it.get("complemento") or "")
    for campo in ("enun", "comp"):
        txt = enun if campo == "enun" else comp
        m = _FIG.search(txt)
        if m:
            fuera = (txt[:m.start()] + " " + txt[m.end():]).strip()
            if campo == "enun":
                return _junta(fuera, comp), m.group(1)
            return _junta(enun, fuera), m.group(1)
    return _junta(enun, comp), None


def _junta(enun, comp):
    return enun + (f"\\par\\smallskip{{\\centering {comp}\\par}}" if comp.strip() else "")


def pregunta(n, it):
    texto, fig = _figura(it)
    alts = "".join(f"{{{L.tx(a)}}}" for a in it["alternativas"])
    hab = it.get("habilidad", "")
    if fig:
        cuerpo = f"{texto}\\par\n\\altgraf\n{alts}\n{{{fig}}}"
    else:
        cuerpo = f"{texto}\n\\alternativas\n{alts}"
    return f"\\begin{{pregunta}}{{{n}}}{{{hab}}}\n{cuerpo}\n\\end{{pregunta}}"


def solucion(n, it):
    clave = it["clave"]
    filas = []
    for k, letra in enumerate(L.LETRAS[:len(it["alternativas"])]):
        if letra == clave:
            filas.append(f"\\item[\\textbf{{{letra})}}] \\textbf{{Correcta.}}")
        elif it.get("errores", {}).get(letra):
            e = L.tx(it["errores"][letra]).strip().rstrip(".")
            filas.append(f"\\item[\\textbf{{{letra})}}] {e[:1].upper() + e[1:]}.")
    analisis = ("\\textbf{Análisis de alternativas.}\\par\\nopagebreak"
                "\\begin{itemize}[leftmargin=7mm,itemsep=.6mm,topsep=1mm]\n" + "\n".join(filas) + "\n\\end{itemize}")
    return (f"\\begin{{solucion}}{{{n}}}{{{it.get('habilidad', '')}}}{{{DIFICULTAD.get(it['dificultad'], it['dificultad'])}}}"
            f"{{{clave}}}\n{analisis}\n\\end{{solucion}}")


def tabla_claves(sm):
    """Tabla de claves: cinco pares número-clave por fila."""
    celdas = [(str(i), it["clave"]) for i, it in enumerate(sm, 1)]
    filas = []
    for k in range(0, len(celdas), 5):
        f = celdas[k:k + 5]
        f += [("", "")] * (5 - len(f))
        filas.append(" & ".join(f"\\textbf{{{a}}} & {b}" for a, b in f) + r"\\ \hline")
    return ("\\begin{tabular}{|" + "c|" * 10 + "}\\hline\n" + "\n".join(filas) + "\n\\end{tabular}")


# =============================================================================== documento
def _esc(t):
    return "".join("\\" + c if c in "&%#_$" else c for c in str(t))


def guia(r, cats, teo, sel, nom, docente, nivel, cab):
    hoja = r.get("hoja") or {}
    sm = sel["sm"]
    est = _esc(hoja.get("establecimiento", ""))
    papel = L.PAPEL[hoja.get("papel", "carta")]
    subs = list(dict.fromkeys(it["subtema"] for it in sm))
    ejes = list(dict.fromkeys(E.EJE.get(c["id"].split("-")[1], "") for c in cats if "-" in c.get("id", "")))
    niveles = list(dict.fromkeys(NIVEL[c["nivel"]] for c in cats))
    antetitulo = " · ".join(x for x in (" / ".join(e.upper() for e in ejes if e), " / ".join(niveles)) if x)
    subtitulo = cab["subtitulo"] or (", ".join(c["titulo"] for c in cats) if len(cats) <= 2 else "")
    objetivo = "\\textbf{Objetivo:} " + L.tx(E.objetivo_breve(r, cats))
    bases = "\\textbf{Bases Curriculares:} " + E.bases_breve(r, cats)
    pie = (est + " · " if est else "") + "Guía de alternativas"

    con_fig = any(_figura(it)[1] for it in sm)
    mpp = r.get("minutos_por_pregunta", 2)
    indic = r.get("indicaciones") or (
        "Lee atentamente cada pregunta, resuélvela en la hoja y selecciona una sola alternativa."
        + (" En las preguntas con gráfico, identifica primero los datos que entrega (puntos marcados, escalas y "
           "valores) y úsalos para responder." if con_fig else "")
        + " En los problemas en contexto, verifica que tu respuesta tenga sentido en la situación."
        + (f" Tiempo sugerido: {mpp} minutos por pregunta ({mpp * len(sm)} minutos en total)." if mpp else ""))

    t = [f"\\documentclass[10pt]{{article}}",
         f"\\usepackage[{papel},left=1.55cm,right=1.55cm,top=2.9cm,bottom=1.8cm,headheight=1.6cm,headsep=.4cm,"
         "footskip=.8cm]{geometry}",
         r"\usepackage{modopaes}", r"\usepackage{alternativas}",
         r"\usepackage[none]{hyphenat}",
         r"\setlist[enumerate]{leftmargin=6mm}",
         *paleta(r),
         f"\\hojaalt{{{est}}}{{{_esc(hoja.get('docente', ''))}}}{{{hoja.get('logo', '')}}}{{{pie}}}",
         r"\begin{document}",
         f"\\encabezadoalt{{{antetitulo}}}{{{cab['titulo']}}}{{{subtitulo}}}{{{objetivo}}}{{{bases}}}{{1}}",
         f"\\indicaciones{{{indic}}}"]
    res = resumen(r, subs, teo, nom)
    if res:
        cols = 2 if len(res) > 3 else 1
        t.append(f"\\begin{{resumenalt}}{{{cols}}}")
        t += [f"\\punto{{{a}}}{{{b}}}" if a else f"{b}\\par\\vspace{{1.2mm}}" for a, b in res]
        t.append(r"\end{resumenalt}")
    t += [pregunta(n, it) for n, it in enumerate(sm, 1)]
    if docente:
        t += [r"\newpage", r"\renewcommand{\pieizq}{" + (est + " · " if est else "") + "Solucionario}",
              f"\\encabezadoalt{{{antetitulo}}}{{Solucionario}}{{{cab['titulo']}}}"
              "{Claves y análisis de cada alternativa: por qué la correcta lo es y qué error lleva a cada distractor.}{}{0}",
              f"\\claves{{{tabla_claves(sm)}}}"]
        t += [solucion(n, it) for n, it in enumerate(sm, 1)]
    t.append(r"\end{document}")
    return "\n\n".join(t) + "\n"
