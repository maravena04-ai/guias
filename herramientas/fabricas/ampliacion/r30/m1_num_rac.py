"""Regla 30 · 1M-NUM-RAC (números racionales y decimales, 1° medio). Las plantillas están en m1_num_pot.py."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from m1_num_pot import e4_clasifica, e4_periodo, s4_div, s4_finito, s4_periodo, s4_tipo, s6_frac, s6_suma

from fractions import Fraction as F  # noqa: E402

from util import E  # noqa: E402


def e4_fraccion(r):
    d = r.choice(["0{,}\\overline{4}", "0{,}\\overline{27}", "0{,}1\\overline{6}", "1{,}\\overline{3}"])
    q = {"0{,}\\overline{4}": "\\dfrac{4}{9}", "0{,}\\overline{27}": "\\dfrac{3}{11}", "0{,}1\\overline{6}": "\\dfrac{1}{6}", "1{,}\\overline{3}": "\\dfrac{4}{3}"}[d]
    return E("Escribe el decimal periódico o semiperiódico como fracción irreductible.", f"${d}$", f"$\\ro{{{q}}}$", "M")


def e4_periodo_cifras(r):
    q = r.choice([F(1, 7), F(3, 11), F(5, 13), F(2, 3)])
    per = {F(1, 7): "142857", F(3, 11): "27", F(5, 13): "384615", F(2, 3): "6"}[q]
    return E("Divide e indica el período y cuántas cifras tiene.", f"$\\dfrac{{{q.numerator}}}{{{q.denominator}}}$", f"Período $\\ro{{{per}}}$, de ${len(per)}$ cifra(s).", "M")


PLANTILLAS = {
    4: {"ej": [e4_periodo, e4_clasifica, e4_fraccion, e4_periodo_cifras], "sm": [s4_tipo, s4_div, s4_periodo, s4_finito]},
    6: {"sm": [s6_suma, s6_frac]},
}
