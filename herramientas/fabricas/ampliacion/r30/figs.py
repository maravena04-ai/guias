"""figs.py · Registro de figuras de las plantillas de ampliar_r30.py: figuras/<contenido>-Znnn.tex.

Cada módulo crea su registro con Figuras(cod); al crearlo se borran las figuras -Z anteriores de ese contenido, porque
ampliar_r30.py rehace todo lo de origen regla30 en cada corrida."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_H = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)).split(_os.sep + "herramientas")[0], "herramientas")
if _H not in _sys.path:
    _sys.path.append(_H)
import rutas  # noqa: E402  (dónde vive cada figura: carpeta figuras/ de su unidad)
import glob
import os

RAIZ = os.path.abspath(__file__).split(os.sep + "herramientas" + os.sep)[0]


class Figuras:
    def __init__(self, cod):
        self.cod, self.n = cod, 0
        self.escribe = os.environ.get("R30_ESCRIBIR") == "1"  # solo ampliar_r30.py escribe figuras (no la revisión)
        for f in (rutas.figuras(".tex", cod, f"{cod}-Z*") + rutas.figuras(".svg", cod, f"{cod}-Z*") if self.escribe else []):
            os.remove(f)

    def __call__(self, tikz):
        """Guarda la figura y devuelve la marca [[fig:...]] para el enunciado."""
        self.n += 1
        k = f"{self.cod}-Z{self.n:03d}"
        if self.escribe:
            with open(rutas.figura(k, ".tex", crear=True), "w", encoding="utf-8") as fh:
                fh.write("\\begin{center}" + tikz + "\\end{center}\n")
        return f"[[fig:{k}]]"
