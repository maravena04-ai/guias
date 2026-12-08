"""polis.py · Polinomios pequeños en x e y, sin dependencias, para las fábricas de contenido nuevo.

Un polinomio es un dict {(exp_x, exp_y): coeficiente}. P("3x^2y") no existe: se arma con mono(c, ex, ey).
tex(p) escribe en el orden habitual (grado descendente en x, luego en y), sin «1» delante de una letra.
"""


import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
def mono(c, ex=0, ey=0):
    return {(ex, ey): c} if c else {}


def suma(*ps):
    r = {}
    for p in ps:
        for k, v in p.items():
            r[k] = r.get(k, 0) + v
    return {k: v for k, v in r.items() if v}


def mul(*ps):
    r = {(0, 0): 1}
    for p in ps:
        n = {}
        for (a, b), c in r.items():
            for (e, f), d in p.items():
                n[(a + e, b + f)] = n.get((a + e, b + f), 0) + c * d
        r = {k: v for k, v in n.items() if v}
    return r


def esc(k, p):
    return {e: k * c for e, c in p.items() if k * c}


def lin(a, b, letra_y=False):
    """a·x + b (o a·y + b)."""
    return suma(mono(a, 0 if letra_y else 1, 1 if letra_y else 0), mono(b))


def letras(ex, ey):
    s = ""
    for l, e in (("x", ex), ("y", ey)):
        if e == 1:
            s += l
        elif e > 1:
            s += f"{l}^{{{e}}}" if e > 9 else f"{l}^{e}"
    return s


def tex(p):
    if not p:
        return "0"
    out = ""
    for (ex, ey) in sorted(p, key=lambda k: (-k[0] - k[1], -k[0])):
        c = p[(ex, ey)]
        l = letras(ex, ey)
        ab = abs(c)
        cuerpo = (str(ab) if (ab != 1 or not l) else "") + l
        if not out:
            out = ("-" if c < 0 else "") + cuerpo
        else:
            out += ("-" if c < 0 else "+") + cuerpo
    return out


def par(p):
    """Entre paréntesis si tiene más de un término o es negativo."""
    t = tex(p)
    return f"({t})" if len(p) > 1 or t.startswith("-") else t
