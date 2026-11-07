"""ficha.py · Ensambla fichas teórico-prácticas en el formato @modopaesmate."""
from mp import E, fr, dec
from exportar import exportar_crudo

PRE = r"""\documentclass[10pt,a4paper]{article}
\usepackage[left=2.5cm,right=2.5cm,top=2.3cm,bottom=2cm,headheight=1.3cm]{geometry}
\usepackage{modopaes}
\setlist[enumerate,1]{label=\arabic*),itemsep=4pt}
\setlist[enumerate,2]{itemsep=8pt}
\renewcommand{\docente}{Marcelo Aravena Sagardía}
\renewcommand{\ciudad}{Temuco}
\renewcommand{\logo}{logo}
"""


def _sol(x):
    """Respuesta exacta de un ejercicio de ficha construido con el motor (None si es texto libre)."""
    if isinstance(x, E):
        return "$" + (dec(x.v) if "," in x.l else fr(x.v)) + "$"
    return None


def _ej(x):
    if isinstance(x, E):
        return "$" + x.l + "=$"
    return x


class Ficha:
    def __init__(self, curso, tema, oa_num, oa_texto, oa_nivel, indicadores, definicion, ejemplo="", numero=1, oa_guia=""):
        self.t = [PRE, r"\begin{document}", r"\estiloficha", r"\cabeceraficha",
                  f"\\tituloficha{{{numero}}}{{{tema}}}", f"\\datosestudiante{{{curso}}}",
                  f"\\oa{{{oa_num}}}{{{oa_texto}}}{{{oa_nivel}}}",
                  f"\\oaguia{{{oa_guia}}}" if oa_guia else "",
                  r"\textbf{Indicadores de evaluación:}", r"\begin{itemize}"]
        self.t += [f"  \\item {i}" for i in indicadores]
        self.t += [r"\end{itemize}", "", f"\\textbf{{Definición:}} {definicion}", ""]
        if ejemplo:
            self.t += [f"\\textbf{{Ejemplo:}} \\quad {ejemplo}", ""]
        self.t.append(r"\begin{enumerate}")
        self.datos = dict(curso=curso, tema=tema, oa_num=oa_num, oa_texto=oa_texto, oa_nivel=oa_nivel,
                          indicadores=list(indicadores), definicion=definicion, ejemplo=ejemplo, numero=numero,
                          oa_guia=oa_guia, bloques=[])

    def sub(self, titulo, explicacion, formula=None, recordemos=None, recuadro=None, ejemplos=(),
            instr="", ejercicios=(), cols=2, extra="", lista_ej="arabic"):
        self.datos["bloques"].append(dict(tipo="sub", titulo=titulo, explicacion=explicacion, formula=formula,
                                          recordemos=recordemos, recuadro=list(recuadro) if recuadro else None,
                                          ejemplos=list(ejemplos), instr=instr,
                                          ejercicios=[dict(enunciado=_ej(x), solucion=_sol(x)) for x in ejercicios],
                                          cols=cols, extra=extra, lista_ej=lista_ej))
        t = self.t
        t.append(f"\\item \\textbf{{{titulo}:}} {explicacion}")
        if extra:
            t.append(extra)
        if formula:
            t.append(f"\\definicion{{{formula}}}")
        if recuadro:
            t.append(f"\\recuadro{{{recuadro[0]}}}{{{recuadro[1]}}}")
        if recordemos:
            t.append(f"\\recordemos{{{recordemos}}}")
        if ejemplos:
            t.append(r"\textbf{Ejemplo:}")
            t.append(r"\begin{enumerate}[label=\Alph*)]")
            t += [f"  \\item {e}" for e in ejemplos]
            t.append(r"\end{enumerate}")
        if ejercicios:
            t.append(r"\textbf{Ejercicios:}" + (f" \\textit{{{instr}}}" if instr else ""))
            if cols > 1:
                t.append(f"\\begin{{multicols}}{{{cols}}}")
            lab = r"\arabic*." if lista_ej == "arabic" else r"\Alph*)"
            t.append(f"\\begin{{enumerate}}[label={lab}]")
            t += [f"  \\item {_ej(x)}" for x in ejercicios]
            t.append(r"\end{enumerate}")
            if cols > 1:
                t.append(r"\end{multicols}")
        t.append("")

    def problemas(self, enunciado, pasos, ejercicios, intro=None):
        intro_defecto = intro is None
        intro = intro or (r"Aplica los cuatro pasos: \textbf{1)} identificar qué se pregunta, \textbf{2)} identificar "
                          r"los datos útiles, \textbf{3)} pensar una estrategia y llevarla a cabo, \textbf{4)} comprobar la solución.")
        self.datos["bloques"].append(dict(tipo="problemas", titulo="Resolución de problemas", explicacion=intro,
                                          intro_por_defecto=intro_defecto, ejemplo=enunciado, pasos=list(pasos),
                                          ejercicios=[dict(enunciado=e, solucion=None) for e in ejercicios]))
        t = self.t
        t.append(f"\\item \\textbf{{Resolución de problemas:}} {intro}")
        t.append(f"\\textbf{{Ejemplo:}} {enunciado}")
        t.append(r"\begin{enumerate}[label=\textbf{Paso \arabic*:},leftmargin=*]")
        t += [f"  \\item {p}" for p in pasos]
        t.append(r"\end{enumerate}")
        t.append(r"\textbf{Ejercicios:}")
        t.append(r"\begin{enumerate}[label=\Alph*)]")
        t += [f"  \\item \\textbf{{{e}}}" for e in ejercicios]
        t.append(r"\end{enumerate}")

    def latex(self):
        return "\n".join(self.t + [r"\end{enumerate}", r"\end{document}"])

    def guardar(self, nombre):
        open(f"../../salida/fabricas/{nombre}.tex", "w").write(self.latex())
        exportar_crudo(nombre, "ficha", self.datos)
