"""Regla 30 · 7B-ALG-PROP (razones y proporciones, 7° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from util import E, S, num, NOMBRES


def e3_diferencia(r):
    a, b = sorted(r.sample(range(2, 9), 2)); k = r.randint(2, 9)
    return E("Resuelve usando las propiedades de las proporciones.", f"Dos números están en la razón ${a}:{b}$ y su diferencia es ${(b - a) * k}$. ¿Cuáles son los números?",
             f"Cada parte vale $\\dfrac{{{(b - a) * k}}}{{{b - a}}}={k}$: los números son \\ro{{${a * k}$ y ${b * k}$}}.", "M")


def e3_reparto(r):
    a, b = r.sample(range(1, 6), 2); k = r.choice([1000, 2000, 5000]); n1, n2 = r.sample(NOMBRES, 2)
    return E("Resuelve usando las propiedades de las proporciones.", f"{n1} y {n2} se reparten $\\${num((a + b) * k)}$ en la razón ${a}:{b}$. ¿Cuánto recibe cada uno?",
             f"Cada parte: $\\${num(k)}$. {n1}: \\ro{{$\\${num(a * k)}$}}; {n2}: \\ro{{$\\${num(b * k)}$}}.", "M", "Modelar")


def e3_cuarto(r):
    a, b, k = r.randint(2, 9), r.randint(2, 9), r.randint(2, 6)
    return E("Encuentra el término desconocido de la proporción.", f"$\\dfrac{{{a}}}{{{b}}}=\\dfrac{{x}}{{{b * k}}}$",
             f"$x=\\dfrac{{{a}\\cdot{b * k}}}{{{b}}}=\\ro{{{a * k}}}$.", "B")


def s3_suma(r):
    a, b = r.sample(range(1, 8), 2); k = r.randint(2, 9)
    return S(f"La razón entre las edades de dos hermanos es ${a}:{b}$ y juntos suman ${(a + b) * k}$ años. ¿Qué edad tiene el {'mayor' if b > a else 'menor'}?", f"${b * k}$ años",
             [(f"${a * k}$ años", "da la edad del otro"), (f"${b}$ años", "no multiplica por la constante"), (f"${k}$ años", "da el valor de cada parte")], f"Cada parte vale ${k}$.", "M") if len({a * k, b * k, b, k}) == 4 else None


def s3_diferencia(r):
    a, b = sorted(r.sample(range(2, 9), 2)); k = r.randint(2, 9)
    return S(f"Dos números están en la razón ${a}:{b}$ y su diferencia es ${(b - a) * k}$. ¿Cuál es el mayor?", f"${b * k}$",
             [(f"${a * k}$", "da el menor"), (f"${(b - a) * k + b}$", "suma la diferencia"), (f"${b * (b - a) * k}$", "multiplica por la diferencia")], f"Cada parte vale ${k}$.", "M") if len({b * k, a * k, (b - a) * k + b, b * (b - a) * k}) == 4 else None


def e4_serie(r):
    a, b, c = r.sample(range(1, 7), 3); k = r.randint(2, 8)
    return E("Resuelve usando la constante de la serie de razones.", f"Tres amigos aportan dinero en la razón ${a}:{b}:{c}$ y en total juntan $\\${num((a + b + c) * k * 1000)}$. ¿Cuánto aportó cada uno?",
             f"Cada parte: $\\${num(k * 1000)}$. Aportes: \\ro{{$\\${num(a * k * 1000)}$, $\\${num(b * k * 1000)}$ y $\\${num(c * k * 1000)}$}}.", "M", "Modelar")


def e4_uno(r):
    a, b, c = r.sample(range(1, 8), 3); k = r.randint(2, 6)
    return E("Encuentra las otras cantidades de la serie de razones.", f"Las cantidades $x$, $y$ y $z$ están en la razón ${a}:{b}:{c}$ y $x={a * k}$.",
             f"La constante es ${k}$: \\ro{{$y={b * k}$ y $z={c * k}$}}.", "M")


def e4_angulos(r):
    a, b, c = r.choice([(1, 2, 3), (2, 3, 4), (1, 1, 2), (3, 4, 5), (2, 3, 7)])
    k = 180 / (a + b + c)
    return E("Resuelve usando la serie de razones.", f"Los ángulos de un triángulo están en la razón ${a}:{b}:{c}$. ¿Cuánto mide cada ángulo?",
             f"Suman $180^\\circ$: cada parte vale ${num(round(k, 2))}^\\circ$. Ángulos: \\ro{{${num(round(a * k, 2))}^\\circ$, ${num(round(b * k, 2))}^\\circ$ y ${num(round(c * k, 2))}^\\circ$}}.", "M") if k == int(k) else None


def e4_receta(r):
    a, b, c = r.choice([(3, 2, 1), (4, 2, 1), (5, 3, 2)]); k = r.choice([100, 150, 200])
    return E("Resuelve usando la serie de razones.", f"Una mezcla de harina, azúcar y mantequilla está en la razón ${a}:{b}:{c}$. Si se usan ${num(b * k)}$ g de azúcar, ¿cuánta harina y mantequilla se necesitan?",
             f"Cada parte: ${k}$ g. Harina \\ro{{${num(a * k)}$ g}}, mantequilla \\ro{{${num(c * k)}$ g}}.", "M", "Modelar")


def e4_perimetro(r):
    a, b, c = r.choice([(3, 4, 5), (5, 12, 13), (2, 3, 4), (4, 5, 6)]); k = r.randint(2, 5)
    return E("Resuelve usando la serie de razones.", f"Los lados de un triángulo están en la razón ${a}:{b}:{c}$ y su perímetro es ${(a + b + c) * k}$ cm. ¿Cuánto mide cada lado?",
             f"Cada parte: ${k}$ cm. Lados: \\ro{{${a * k}$, ${b * k}$ y ${c * k}$ cm}}.", "M")


PLANTILLAS = {3: {"ej": [e3_diferencia, e3_reparto, e3_cuarto], "sm": [s3_suma, s3_diferencia]},
              4: {"ej": [e4_serie, e4_uno, e4_angulos, e4_receta, e4_perimetro]}}
