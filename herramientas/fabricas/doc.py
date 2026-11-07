"""doc.py · Ensambla bancos de ejercicios en el formato @modopaesmate."""
from mp import E, fr, dec, a
from exportar import exportar_crudo

PREAMBULO_BANCO = r"""\documentclass[11pt,letterpaper]{article}
\usepackage[margin=2cm]{geometry}
\usepackage{modopaes}
\setlist[enumerate]{label=\textbf{\arabic*.},itemsep=6pt}
"""


def calc(e, resp=None, forma="fr"):
    """Ejercicio de cálculo: enunciado con \\mbox y respuesta exacta."""
    e = a(e)
    if resp is None:
        resp = "$" + (fr(e.v) if forma == "fr" else dec(e.v)) + "$"
    return (r"\mbox{$" + e.l + "$}", resp)


class Banco:
    def __init__(self, nivel, tema_corto, tema, subtitulo, oa):
        self.nivel, self.tema_corto, self.tema = nivel, tema_corto, tema
        self.subtitulo, self.oa = subtitulo, oa
        self.secciones = []

    def seccion(self, titulo, instr, items, cols=1, cols_sol=1, nota="", dif="B"):
        items = [it if len(it) == 3 else (it[0], it[1], dif) for it in items]
        self.secciones.append(dict(titulo=titulo, instr=instr, items=items,
                                   cols=cols, cols_sol=cols_sol, nota=nota))

    def meta(self):
        """Metadatos para la plataforma: dificultad de cada ejercicio."""
        out, n = [], 1
        for s in self.secciones:
            for it in s["items"]:
                out.append({"n": n, "seccion": s["titulo"], "dificultad": it[2]})
                n += 1
        return out

    def guardar(self, nombre):
        import json
        open(f"../../salida/fabricas/{nombre}.tex", "w").write(self.latex())
        json.dump({"tema": self.tema, "nivel": self.nivel, "ejercicios": self.meta()},
                  open(f"../../salida/fabricas/meta/{nombre}.json", "w"), ensure_ascii=False, indent=1)
        exportar_crudo(nombre, "banco", dict(nivel=self.nivel, tema_corto=self.tema_corto, tema=self.tema,
                                             subtitulo=self.subtitulo, oa=self.oa,
                                             secciones=[dict(titulo=x["titulo"], instr=x["instr"], cols=x["cols"],
                                                             cols_sol=x["cols_sol"], nota=x["nota"],
                                                             items=[list(it) for it in x["items"]]) for x in self.secciones]))
        print(nombre, self.total(), "ejercicios")

    def total(self):
        return sum(len(s["items"]) for s in self.secciones)

    @staticmethod
    def _lista(items, start, cols, sol=False):
        out = []
        if cols > 1:
            out.append(f"\\begin{{multicols}}{{{cols}}}")
        opt = f"start={start}" + (",itemsep=1pt" if sol else "")
        out.append(f"\\begin{{enumerate}}[{opt}]")
        for it in items:
            out.append("\\item " + (it[1] if sol else f"\\dif{{{it[2]}}} " + it[0]))
        out.append("\\end{enumerate}")
        if cols > 1:
            out.append("\\end{multicols}")
        return "\n".join(out)

    def latex(self):
        t = [PREAMBULO_BANCO,
             f"\\estilobanco{{{self.nivel}}}{{{self.tema_corto}}}",
             "\\begin{document}",
             f"\\titulobanco{{{self.tema}}}{{{self.subtitulo}}}"
             f"{{{self.nivel} \\textbullet\\ {self.oa} \\textbullet\\ {self.total()} ejercicios con solucionario}}"]
        n = 1
        for i, s in enumerate(self.secciones, 1):
            t.append(f"\\seccion{{{i}. {s['titulo']}}}{{{s['instr']}}}")
            if s["nota"]:
                t.append(s["nota"] + "\\par\\smallskip")
            t.append(self._lista(s["items"], n, s["cols"]))
            s["start"] = n
            n += len(s["items"])
        t.append("\\newpage\\section*{Solucionario}")
        for i, s in enumerate(self.secciones, 1):
            t.append(f"\\subsection*{{{i}. {s['titulo']}}}")
            t.append(self._lista(s["items"], s["start"], s["cols_sol"], sol=True))
        t.append("\\end{document}")
        return "\n\n".join(t)
