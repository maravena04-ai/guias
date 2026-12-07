"""figs.py · Registro de figuras de las plantillas de ampliar_r30.py: figuras/<contenido>-Znnn.tex.

Cada módulo crea su registro con Figuras(cod); al crearlo se borran las figuras -Z anteriores de ese contenido, porque
ampliar_r30.py rehace todo lo de origen regla30 en cada corrida."""
import glob
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))


class Figuras:
    def __init__(self, cod):
        self.cod, self.n = cod, 0
        for f in glob.glob(os.path.join(RAIZ, "figuras", f"{cod}-Z*")):
            os.remove(f)

    def __call__(self, tikz):
        """Guarda la figura y devuelve la marca [[fig:...]] para el enunciado."""
        self.n += 1
        k = f"{self.cod}-Z{self.n:03d}"
        with open(os.path.join(RAIZ, "figuras", k + ".tex"), "w", encoding="utf-8") as fh:
            fh.write("\\begin{center}" + tikz + "\\end{center}\n")
        return f"[[fig:{k}]]"
