"""Motor de bancos de ítems (formatos derivados): selección múltiple, verdadero o falso y términos pareados.
Cada ítem lleva contenido (subtema de la ficha) y dificultad B/M/A. Genera dos .tex por banco:
  items_<nivel>_<tema>.tex             versión docente: etiquetas visibles + solucionario con análisis de distractores
  items_<nivel>_<tema>_estudiante.tex  versión estudiante: sin etiquetas ni solucionario
y ../../salida/fabricas/meta/items_<nivel>_<tema>.json con id, tipo, contenido, dificultad y clave de cada ítem."""
import json
import random
from exportar import exportar_crudo

LETRAS = "ABCD"

PREAMBULO = r"""\documentclass[11pt,letterpaper]{article}
\usepackage[margin=2cm]{geometry}
\usepackage{modopaes}
\usepackage{longtable}
\newif\ifdocente
\docente%s
%% Etiqueta de contenido y dificultad: visible solo en la versión docente.
\newcommand{\etiq}[2]{\ifdocente\hfill{\scriptsize\textcolor{gray}{[#1 \textbullet\ #2]}}\fi}
\newcommand{\vf}{\makebox[1.2cm]{\hrulefill}\ }
\newcommand{\parte}[2]{\needspace{6\baselineskip}\section*{#1}\textit{#2}\par\smallskip}
\setlist[enumerate]{label=\textbf{\arabic*.},itemsep=10pt}
"""


class BancoItems:
    def __init__(self, nivel, nivel_corto, tema_corto, tema, oa, prefijo, semilla=1):
        self.nivel, self.nivel_corto, self.tema_corto, self.tema, self.oa = nivel, nivel_corto, tema_corto, tema, oa
        self.prefijo = prefijo
        self.sm_items, self.vf_items, self.tp_items = [], [], []
        self.rng = random.Random(semilla)
        self._pos = []

    # ------------------------------------------------------------ ingreso de ítems
    def _posicion(self):
        """Posición de la clave: bloques barajados de A-B-C-D, para que las claves queden equilibradas."""
        if not self._pos:
            self._pos = list(range(4))
            self.rng.shuffle(self._pos)
        return self._pos.pop()

    def sm(self, contenido, dif, enunciado, correcta, distractores, extra=""):
        """distractores: 3 pares (texto, error típico que lo produce)."""
        assert dif in "BMA" and len(distractores) == 3, enunciado
        textos = [correcta] + [d[0] for d in distractores]
        assert len(set(textos)) == 4, ("alternativas repetidas", enunciado, textos)
        k = self._posicion()
        alts = [d for d in distractores]
        alts.insert(k, (correcta, None))
        self.sm_items.append(dict(contenido=contenido, dif=dif, enunciado=enunciado, extra=extra, alts=alts, clave=LETRAS[k]))

    def s(self, contenido, dif, enunciado, correcta, *dist, extra=""):
        """Atajo de sm: distractores en lista plana (texto1, error1, texto2, error2, texto3, error3)."""
        assert len(dist) == 6, enunciado
        self.sm(contenido, dif, enunciado, correcta, list(zip(dist[0::2], dist[1::2])), extra=extra)

    def vf(self, contenido, dif, afirmacion, valor, justificacion):
        assert dif in "BMA" and isinstance(valor, bool)
        self.vf_items.append(dict(contenido=contenido, dif=dif, afirmacion=afirmacion, valor=valor, justificacion=justificacion))

    def pareados(self, contenido, dif, instr, pares, sobrantes=()):
        """pares: (columna A, columna B). La columna B se baraja y puede llevar alternativas sobrantes."""
        assert dif in "BMA"
        b = [p[1] for p in pares] + list(sobrantes)
        assert len(set(b)) == len(b), ("columna B repetida", instr)
        orden = b[:]
        self.rng.shuffle(orden)
        clave = [chr(97 + orden.index(p[1])) for p in pares]
        self.tp_items.append(dict(contenido=contenido, dif=dif, instr=instr, a=[p[0] for p in pares], b=orden, clave=clave))

    # ------------------------------------------------------------ LaTeX
    @staticmethod
    def _alternativas(alts):
        """Alternativas en vertical, una por línea (formato PAES)."""
        return ("\\nopagebreak\\begin{enumerate}[label=\\Alph*),leftmargin=2.2em,itemsep=3pt,topsep=4pt]\n"
                + "\n".join(f"\\item {a[0]}" for a in alts) + "\n\\end{enumerate}")

    def latex(self, docente=True):
        n_tp = sum(len(t["a"]) for t in self.tp_items)
        t = [PREAMBULO % ("true" if docente else "false"),
             f"\\estilobanco{{{self.nivel}}}{{{self.tema_corto}}}",
             "\\begin{document}",
             f"\\begin{{center}}{{\\LARGE\\bfseries Banco de ítems: {self.tema}}}\\\\[4pt]"
             f"{{\\large Selección múltiple, verdadero o falso y términos pareados}}\\\\[2pt]"
             f"{{\\small {self.nivel} \\textbullet\\ {self.oa} \\textbullet\\ {len(self.sm_items)} de selección múltiple, "
             f"{len(self.vf_items)} de verdadero o falso y {len(self.tp_items)} de términos pareados ({n_tp} pares)}}\\end{{center}}",
             r"\vspace{4pt}\noindent Nombre: \rule{8cm}{0.4pt}\hfill Curso: \rule{2cm}{0.4pt}\hfill Fecha: \rule{2.5cm}{0.4pt}\vspace{6pt}"]
        t.append(r"\parte{I. Selección múltiple}{Marca la alternativa correcta. Solo una es correcta.}")
        t.append(r"\begin{enumerate}")
        for it in self.sm_items:
            t.append(f"\\needspace{{{12 if it['extra'] else 9}\\baselineskip}}\\item \\dif{{{it['dif']}}} \\textbf{{{it['enunciado']}}} \\etiq{{{it['contenido']}}}{{{it['dif']}}}"
                     + (f"\\par\\smallskip{{\\centering {it['extra']}\\par}}" if it["extra"] else "")
                     + self._alternativas(it["alts"]))
        t.append(r"\end{enumerate}")
        t.append(r"\parte{II. Verdadero o falso}{Escribe V si la afirmación es verdadera o F si es falsa. Justifica las falsas.}")
        t.append(r"\begin{enumerate}[itemsep=7pt]")
        for it in self.vf_items:
            t.append(f"\\item \\dif{{{it['dif']}}} \\vf {it['afirmacion']} \\etiq{{{it['contenido']}}}{{{it['dif']}}}")
        t.append(r"\end{enumerate}")
        t.append(r"\parte{III. Términos pareados}{Escribe en cada línea la letra de la columna B que corresponde. En la columna B puede sobrar alguna opción.}")
        t.append(r"\begin{enumerate}[itemsep=14pt]")
        for it in self.tp_items:
            filas = max(len(it["a"]), len(it["b"]))
            cuerpo = []
            for i in range(filas):
                a = f"{i + 1}. \\makebox[1cm]{{\\hrulefill}}\\ {it['a'][i]}" if i < len(it["a"]) else ""
                b = f"{chr(97 + i)}) {it['b'][i]}" if i < len(it["b"]) else ""
                cuerpo.append(f"\\rule[-2.4ex]{{0pt}}{{6.4ex}}{a} & {b} \\\\")
            t.append(f"\\item \\dif{{{it['dif']}}} \\begin{{minipage}}[t]{{0.96\\linewidth}}\\textbf{{{it['instr']}}} \\etiq{{{it['contenido']}}}{{{it['dif']}}}\\par\\smallskip\n"
                     "\\begin{tabular}{@{}p{0.47\\linewidth}|p{0.45\\linewidth}@{}}\n"
                     "\\textbf{Columna A} & \\textbf{Columna B} \\\\ \\hline\n" + "\n".join(cuerpo) + "\n\\end{tabular}\\end{minipage}")
        t.append(r"\end{enumerate}")
        if docente:
            t.append(self._solucionario())
        t.append(r"\end{document}")
        return "\n\n".join(t)

    def _solucionario(self):
        t = [r"\newpage\section*{Solucionario}", r"\subsection*{I. Selección múltiple: claves}"]
        filas, fila = [], []
        for i, it in enumerate(self.sm_items, 1):
            fila.append(f"{i}. {it['clave']}")
            if len(fila) == 8:
                filas.append(fila); fila = []
        if fila:
            filas.append(fila + [""] * (8 - len(fila)))
        t.append("\\begin{center}\\begin{tabular}{|c|c|c|c|c|c|c|c|}\\hline\n" + "\n".join(" & ".join(f) + r" \\ \hline" for f in filas)
                 + "\n\\end{tabular}\\end{center}")
        t.append(r"\subsection*{I. Análisis de distractores}{\small")
        t.append(r"\begin{enumerate}[itemsep=3pt]")
        for it in self.sm_items:
            errs = "; ".join(f"{LETRAS[i]}) {a[1]}" for i, a in enumerate(it["alts"]) if a[1])
            t.append(f"\\item \\textbf{{Clave {it['clave']}.}} {errs}.")
        t.append(r"\end{enumerate}}")
        t.append(r"\subsection*{II. Verdadero o falso}{\small")
        t.append(r"\begin{enumerate}[itemsep=3pt]")
        for it in self.vf_items:
            t.append(f"\\item \\textbf{{{'V' if it['valor'] else 'F'}.}} {it['justificacion']}")
        t.append(r"\end{enumerate}}")
        t.append(r"\subsection*{III. Términos pareados}")
        t.append(r"\begin{enumerate}[itemsep=3pt]")
        for it in self.tp_items:
            t.append("\\item " + ", \\ ".join(f"{i + 1}--{c}" for i, c in enumerate(it["clave"])))
        t.append(r"\end{enumerate}")
        # tabla de especificaciones
        cont = []
        for it in self.sm_items + self.vf_items + self.tp_items:
            if it["contenido"] not in cont:
                cont.append(it["contenido"])
        t.append(r"\subsection*{Tabla de especificaciones}")
        filas = []
        for c in cont:
            sm = [i for i in self.sm_items if i["contenido"] == c]
            vf = [i for i in self.vf_items if i["contenido"] == c]
            tp = [i for i in self.tp_items if i["contenido"] == c]
            todos = sm + vf + tp
            filas.append(f"{c} & {len(sm)} & {len(vf)} & {len(tp)} & " + " & ".join(str(sum(i['dif'] == d for i in todos)) for d in "BMA") + r" \\")
        todos = self.sm_items + self.vf_items + self.tp_items
        filas.append(r"\hline \textbf{Total} & " + f"{len(self.sm_items)} & {len(self.vf_items)} & {len(self.tp_items)} & "
                     + " & ".join(str(sum(i['dif'] == d for i in todos)) for d in "BMA") + r" \\")
        t.append("{\\small\\begin{longtable}{|p{6.2cm}|c|c|c|c|c|c|}\\hline\n\\textbf{Contenido} & \\textbf{SM} & \\textbf{VF} & \\textbf{TP} & \\textbf{B} & \\textbf{M} & \\textbf{A} \\\\ \\hline\n"
                 + "\n".join(filas) + "\n\\hline\\end{longtable}}")
        return "\n\n".join(t)

    def meta(self):
        out = []
        for i, it in enumerate(self.sm_items, 1):
            out.append(dict(id=f"{self.prefijo}-SM{i:02d}", tipo="seleccion_multiple", contenido=it["contenido"], dificultad=it["dif"], clave=it["clave"],
                            errores={LETRAS[k]: a[1] for k, a in enumerate(it["alts"]) if a[1]}))
        for i, it in enumerate(self.vf_items, 1):
            out.append(dict(id=f"{self.prefijo}-VF{i:02d}", tipo="verdadero_falso", contenido=it["contenido"], dificultad=it["dif"],
                            clave="V" if it["valor"] else "F"))
        for i, it in enumerate(self.tp_items, 1):
            out.append(dict(id=f"{self.prefijo}-TP{i:02d}", tipo="terminos_pareados", contenido=it["contenido"], dificultad=it["dif"],
                            clave={str(k + 1): c for k, c in enumerate(it["clave"])}))
        return out

    def _ordenar(self):
        """Agrupa los ítems por contenido, en el orden en que aparece cada contenido (orden estable)."""
        orden = []
        for i in self.sm_items + self.vf_items + self.tp_items:
            if i["contenido"] not in orden:
                orden.append(i["contenido"])
        for lst in (self.sm_items, self.vf_items, self.tp_items):
            lst.sort(key=lambda i: orden.index(i["contenido"]))

    def guardar(self, nombre):
        self._ordenar()
        open(f"../../salida/fabricas/{nombre}.tex", "w").write(self.latex(True))
        open(f"../../salida/fabricas/{nombre}_estudiante.tex", "w").write(self.latex(False))
        json.dump({"tema": self.tema, "nivel": self.nivel_corto, "formato": "items", "items": self.meta()},
                  open(f"../../salida/fabricas/meta/{nombre}.json", "w"), ensure_ascii=False, indent=1)
        exportar_crudo(nombre, "items", dict(nivel=self.nivel, nivel_corto=self.nivel_corto, tema_corto=self.tema_corto,
                                             tema=self.tema, oa=self.oa, prefijo=self.prefijo,
                                             sm=self.sm_items, vf=self.vf_items, tp=self.tp_items))
        todos = self.sm_items + self.vf_items + self.tp_items
        mezcla = {d: sum(i["dif"] == d for i in todos) for d in "BMA"}
        claves = {L: sum(i["clave"] == L for i in self.sm_items) for L in LETRAS}
        print(nombre, f"SM {len(self.sm_items)} VF {len(self.vf_items)} TP {len(self.tp_items)}", mezcla, "claves", claves)
