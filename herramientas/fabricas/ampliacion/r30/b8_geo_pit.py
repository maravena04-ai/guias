"""Regla 30 · 8B-GEO-PIT (teorema de Pitágoras, 8° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from util import E, S

TRIOS = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (6, 8, 10), (9, 12, 15), (20, 21, 29)]


def s1_cuadrados(r):
    a, b, c = r.choice(TRIOS)
    return S(f"Sobre los catetos de un triángulo rectángulo se dibujan cuadrados de áreas ${a * a}$ y ${b * b}$ cm$^2$. ¿Cuál es el área del cuadrado sobre la hipotenusa?", f"${c * c}$ cm$^2$",
             [(f"${a + b}$ cm$^2$", "suma los lados"), (f"${c}$ cm$^2$", "da el lado"), (f"${b * b - a * a}$ cm$^2$", "resta")], "El área sobre la hipotenusa es la suma de las otras dos.", "M")


def s1_cual(r):
    return S("En un triángulo rectángulo de catetos $a$ y $b$ e hipotenusa $c$, se cumple:", "$a^2+b^2=c^2$",
             [("$a+b=c$", "olvida los cuadrados"), ("$a^2+c^2=b^2$", "confunde la hipotenusa"), ("$a^2\\cdot b^2=c^2$", "multiplica")], "Teorema de Pitágoras.", "B") if r else None


def s1_hip(r):
    a, b, c = r.choice(TRIOS)
    return S(f"Los catetos de un triángulo rectángulo miden ${a}$ y ${b}$ cm. ¿Cuánto mide la hipotenusa?", f"${c}$ cm",
             [(f"${a + b}$ cm", "suma los catetos"), (f"${a * a + b * b}$ cm", "no saca la raíz"), (f"${b - a}$ cm", "resta")], f"$\\sqrt{{{a}^2+{b}^2}}$.", "B")


def s1_valida(r):
    a, b, c = r.choice(TRIOS)
    return S(f"¿Cómo se comprueba que un triángulo de lados ${a}$, ${b}$ y ${c}$ es rectángulo?", f"Verificando que ${a}^2+{b}^2={c}^2$",
             [(f"Verificando que ${a}+{b}>{c}$", "usa la desigualdad triangular"), ("Midiendo el perímetro", "no relaciona con el ángulo"), (f"Verificando que ${a}^2+{c}^2={b}^2$", "elige mal la hipotenusa")], "Recíproco del teorema de Pitágoras.", "M")


def s3_cateto(r):
    a, b, c = r.choice(TRIOS)
    return S(f"La hipotenusa de un triángulo rectángulo mide ${c}$ cm y un cateto ${b}$ cm. ¿Cuánto mide el otro cateto?", f"${a}$ cm",
             [(f"${c - b}$ cm", "resta los lados"), (f"${c * c + b * b}$ cm", "suma los cuadrados"), (f"${c * c - b * b}$ cm", "no saca la raíz")], f"$\\sqrt{{{c}^2-{b}^2}}$.", "M") if c - b != a else None


def e4_trio(r):
    m, n = r.choice([(2, 1), (3, 2), (4, 1), (4, 3)])
    a, b, c = m * m - n * n, 2 * m * n, m * m + n * n
    return E("Comprueba si los números forman un trío pitagórico.", f"${a}$, ${b}$ y ${c}$",
             f"${a}^2+{b}^2={a * a + b * b}={c}^2$: \\ro{{sí es un trío pitagórico}}.", "B")


def s4_rect(r):
    a, b, c = r.choice([(6, 7, 10), (5, 6, 8), (4, 5, 7), (7, 8, 9)])
    t = "obtusángulo" if a * a + b * b < c * c else "acutángulo"
    return S(f"Un triángulo tiene lados ${a}$, ${b}$ y ${c}$. ¿Qué tipo de triángulo es según sus ángulos?", f"{t.capitalize()}",
             [("Rectángulo", "no compara los cuadrados"), (f"{'Acutángulo' if t == 'obtusángulo' else 'Obtusángulo'}", "invierte la comparación"), ("No existe", "no revisa la desigualdad triangular")], f"${a}^2+{b}^2={a * a + b * b}$ y ${c}^2={c * c}$.", "A")


PLANTILLAS = {1: {"sm": [s1_cuadrados, s1_cual, s1_hip, s1_valida]}, 3: {"sm": [s3_cateto]}, 4: {"ej": [e4_trio], "sm": [s4_rect]}}
