"""Regla 30 · 7B-GEO-TRI (triángulos, 7° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from util import S


def s1_opuesto(r):
    v = r.choice(["A", "B", "C"]); lado = {"A": "a", "B": "b", "C": "c"}[v]
    seg = {"A": "\\overline{BC}", "B": "\\overline{AC}", "C": "\\overline{AB}"}[v]
    otros = [x for x in ["a", "b", "c"] if x != lado]
    return S(f"En el $\\triangle ABC$, ¿cómo se llama el lado opuesto al vértice ${v}$?", f"${lado}={seg}$",
             [(f"${otros[0]}$", "nombra otro lado"), (f"${otros[1]}$", "confunde la notación"), (f"$\\overline{{{v}{'B' if v != 'B' else 'C'}}}$", "elige un lado que toca el vértice")], "El lado opuesto se nombra con la minúscula del vértice.", "B")


def s1_isosceles(r):
    b, l = r.randint(4, 12), r.randint(7, 15)
    if 2 * l <= b:
        return None
    return S(f"Un triángulo isósceles tiene perímetro ${b + 2 * l}$ cm y su base mide ${b}$ cm. ¿Cuánto mide cada lado igual?", f"${l}$ cm",
             [(f"${b + 2 * l - b}$ cm", "no divide por 2"), (f"${(b + 2 * l) // 3}$ cm" if (b + 2 * l) % 3 == 0 else f"${l + 1}$ cm", "divide por 3"), (f"${b}$ cm", "da la base")], f"$({b + 2 * l}-{b})\\div2={l}$.", "B") if len({l, 2 * l, (b + 2 * l) // 3 if (b + 2 * l) % 3 == 0 else l + 1, b}) == 4 else None


def s1_desigualdad(r):
    a, b = r.randint(3, 9), r.randint(3, 9)
    c_ok = r.randint(abs(a - b) + 1, a + b - 1); c_no = a + b + r.randint(0, 3)
    return S(f"Dos lados de un triángulo miden ${a}$ cm y ${b}$ cm. ¿Cuál puede ser la medida del tercer lado?", f"${c_ok}$ cm",
             [(f"${c_no}$ cm", "no aplica la desigualdad triangular"), (f"${abs(a - b)}$ cm" if a != b else "$0$ cm", "toma la diferencia exacta"), (f"${a + b}$ cm" if a + b != c_no else f"${a + b + 5}$ cm", "suma los lados")], "Cada lado es menor que la suma y mayor que la diferencia de los otros.", "M") if len({c_ok, c_no, abs(a - b) if a != b else 0, a + b if a + b != c_no else a + b + 5}) == 4 else None


def s1_angulo(r):
    a, b = r.randint(30, 80), r.randint(30, 80)
    return S(f"En un triángulo, dos ángulos miden ${a}^\\circ$ y ${b}^\\circ$. ¿Cuánto mide el tercero?", f"${180 - a - b}^\\circ$",
             [(f"${a + b}^\\circ$", "suma los ángulos dados"), (f"${360 - a - b}^\\circ$", "usa 360°"), (f"${90 - abs(a - b)}^\\circ$", "resta de 90°")], "Los ángulos interiores suman $180^\\circ$.", "B") if len({180 - a - b, a + b, 360 - a - b, 90 - abs(a - b)}) == 4 else None


def s1_clasif(r):
    t = r.choice([("tres lados distintos", "escaleno"), ("dos lados iguales", "isósceles"), ("tres lados iguales", "equilátero")])
    otros = [x for x in ["escaleno", "isósceles", "equilátero", "rectángulo"] if x != t[1]]
    return S(f"Un triángulo con {t[0]} se llama:", t[1], [(o, e) for o, e in zip(otros, ["confunde los nombres", "cambia la clasificación", "clasifica por ángulos"])], "Clasificación según sus lados.", "B")


def s1_exterior(r):
    a, b = r.randint(30, 70), r.randint(30, 70)
    return S(f"En un triángulo, dos ángulos interiores miden ${a}^\\circ$ y ${b}^\\circ$. ¿Cuánto mide el ángulo exterior del tercer vértice?", f"${a + b}^\\circ$",
             [(f"${180 - a - b}^\\circ$", "da el ángulo interior"), (f"${360 - a - b}^\\circ$", "resta de 360°"), (f"${abs(a - b)}^\\circ$", "resta")], "El ángulo exterior es la suma de los dos interiores no adyacentes.", "M") if len({a + b, 180 - a - b, 360 - a - b, abs(a - b)}) == 4 else None


def s6_criterio(r):
    t = r.choice([("dos lados y el ángulo comprendido entre ellos", "LAL"), ("tres lados", "LLL"), ("un lado y los dos ángulos adyacentes a él", "ALA")])
    otros = [x for x in ["LAL", "LLL", "ALA", "AAA"] if x != t[1]]
    return S(f"Dos triángulos tienen iguales {t[0]}. ¿Qué criterio de congruencia se usa?", t[1],
             [(o, e) for o, e in zip(otros, ["confunde los criterios", "cambia el orden de las letras", "cree que AAA asegura congruencia" if "AAA" in otros else "confunde"])], "Se identifican los elementos iguales.", "M") if len(set(e for e in ["confunde los criterios", "cambia el orden de las letras", "cree que AAA asegura congruencia"])) == 3 else None


PLANTILLAS = {1: {"sm": [s1_opuesto, s1_isosceles, s1_desigualdad, s1_angulo, s1_clasif, s1_exterior]}, 6: {"sm": [s6_criterio]}}
