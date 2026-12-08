"""Regla 30 · 3M-ALG-FEXP (función exponencial, 3° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from util import E, num


def e5_dos_puntos(r):
    a, b = r.choice([2, 3, 5, 10, 50]), r.choice([2, 3, 0.5])
    x1, x2 = 1, 3
    return E("Reconstruye el modelo $f(x)=a\\cdot b^x$ a partir de los dos puntos.", f"$f({x1})={num(a * b ** x1)}$ y $f({x2})={num(a * b ** x2)}$.",
             f"$\\dfrac{{f(3)}}{{f(1)}}=b^2={num(b * b)}\\Rightarrow b={num(b)}$; $a=\\dfrac{{{num(a * b)}}}{{{num(b)}}}={num(a)}$: \\ro{{$f(x)={num(a)}\\cdot{num(b)}^x$}}.", "A")


def e5_tabla(r):
    a, b = r.choice([3, 4, 100]), r.choice([2, 3, 1.5])
    return E("Reconstruye el modelo exponencial a partir de la tabla.", f"$x$: $0$, $1$, $2$. $f(x)$: ${num(a)}$, ${num(a * b)}$, ${num(a * b * b)}$.",
             f"$a=f(0)={num(a)}$ y $b={num(b)}$: \\ro{{$f(x)={num(a)}\\cdot{num(b)}^x$}}.", "M", "Representar")


def e5_situacion(r):
    a, k = r.choice([1000, 5000]), r.choice([2, 3])
    return E("Escribe el modelo exponencial de la situación y úsalo para predecir.", f"Un cultivo tiene ${num(a)}$ bacterias y se multiplica por ${k}$ cada hora. ¿Cuántas habrá en $5$ horas?",
             f"$f(t)={num(a)}\\cdot{k}^t$; $f(5)=\\ro{{{num(a * k ** 5)}}}$.", "M", "Modelar")


PLANTILLAS = {5: {"ej": [e5_dos_puntos, e5_tabla, e5_situacion]}}
