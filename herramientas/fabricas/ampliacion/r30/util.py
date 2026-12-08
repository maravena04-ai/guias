"""util.py · Ayudas para las plantillas de ampliar_r30.py (números en notación chilena, fracciones y armado)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as F
import math

NOMBRES = ["Sofía", "Benjamín", "Valentina", "Matías", "Florencia", "Tomás", "Antonia", "Joaquín", "Isidora", "Vicente",
           "Catalina", "Lucas", "Emilia", "Agustín", "Fernanda", "Martín", "Javiera", "Diego"]


def num(x, dec=None):
    """Número en notación chilena para LaTeX: 3{.}000 · 2{,}5 · -4."""
    if isinstance(x, F):
        if x.denominator == 1:
            x = x.numerator
        else:
            x = float(x)
    if isinstance(x, float):
        if dec is not None:
            x = round(x, dec)
        if x.is_integer():
            x = int(x)
    if isinstance(x, int):
        s = f"{abs(x):,}".replace(",", "{.}")
        return ("-" if x < 0 else "") + s
    s = f"{x:.10f}".rstrip("0").rstrip(".")
    ent, _, d = s.partition(".")
    neg = ent.startswith("-")
    ent = f"{abs(int(ent)):,}".replace(",", "{.}")
    return ("-" if neg else "") + ent + ("{,}" + d if d else "")


def plata(x):
    return f"\\${num(x)}"


def fr(q, d=False):
    """Fracción en LaTeX (\\dfrac), entero si corresponde."""
    q = F(q)
    if q.denominator == 1:
        return num(q.numerator)
    s = "-" if q < 0 else ""
    c = "\\dfrac" if d or True else "\\frac"
    return f"{s}{c}{{{abs(q.numerator)}}}{{{q.denominator}}}"


def m(t):
    """Envuelve en $…$."""
    return f"${t}$"


def E(instruccion, enunciado, solucion, dificultad, habilidad="Resolver problemas", actividad="practica"):
    return {"instruccion": instruccion, "enunciado": enunciado, "solucion": solucion, "dificultad": dificultad,
            "habilidad": habilidad, "actividad": actividad}


def S(enunciado, correcta, distractores, resolucion, dificultad, habilidad="Resolver problemas"):
    """Pregunta de alternativas. Devuelve None si alguna alternativa se repite (se prueban otros números)."""
    alts = [correcta] + [d for d, _ in distractores]
    if len(set(alts)) < 4:
        return None
    if not resolucion:
        resolucion = f"La alternativa correcta es {correcta}."
    return {"enunciado": enunciado, "correcta": correcta, "distractores": distractores, "resolucion": resolucion,
            "dificultad": dificultad, "habilidad": habilidad}


def mcd(a, b):
    return math.gcd(a, b)


def mcm(a, b):
    return a * b // math.gcd(a, b)
