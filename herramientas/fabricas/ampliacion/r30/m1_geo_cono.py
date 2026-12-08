"""Regla 30 · 1M-GEO-CONO (pirámide y cono, 1° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from util import S


def s1_piramide(r):
    n = r.randint(3, 10)
    return S(f"Una pirámide de base de ${n}$ lados, ¿cuántas caras, vértices y aristas tiene?", f"${n + 1}$ caras, ${n + 1}$ vértices y ${2 * n}$ aristas",
             [(f"${n + 2}$ caras, ${2 * n}$ vértices y ${3 * n}$ aristas", "la confunde con un prisma"), (f"${n}$ caras, ${n + 1}$ vértices y ${2 * n}$ aristas", "olvida la base"), (f"${n + 1}$ caras, ${n}$ vértices y ${n}$ aristas", "olvida el ápice")], "Cumple $C+V-A=2$.", "M")


PLANTILLAS = {1: {"sm": [s1_piramide]}}
