"""2M-GEO-TRIG · Razones trigonométricas: ejercicios con figura sobre ángulos notables e identidades básicas."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as Q

from comun import NOMBRES, enun, plantilla, ro, sol
from geo_comun import angulo, coord, n, pt, tz, vertices


def fr(a, b):
    q = Q(a, b)
    return str(q.numerator) if q.denominator == 1 else f"\\dfrac{{{q.numerator}}}{{{q.denominator}}}"


def rect_tri(a, b, lados, ang="\\alpha", W=3.8):
    """Triángulo rectángulo en C: CA=b horizontal, CB=a vertical; ángulo en A."""
    k = W / max(a, b)
    P = {"C": (0, 0), "A": (k * b, 0), "B": (0, k * a)}
    s = [coord(**P), "\\draw (A) -- (B) -- (C) -- cycle;", "\\recto{A}{C}{B};", vertices(P), angulo("C", "A", "B", P, ang, radio="8mm")]
    ta, tb, tc = lados
    if ta:
        s.append(f"\\node[left] at (0,{n(k * a / 2)}) {{${ta}$}};")
    if tb:
        s.append(f"\\node[below] at ({n(k * b / 2)},0) {{${tb}$}};")
    if tc:
        s.append(f"\\node[above right] at ({n(k * b / 2)},{n(k * a / 2)}) {{${tc}$}};")
    return tz(s)


# ================================================================== 03 · Ángulos notables
@plantilla("Razones de 30° y 60° con el triángulo equilátero", "Usa la altura del triángulo equilátero para obtener las razones de $30^\\circ$ y $60^\\circ$.", habilidad="Argumentar")
def t03_equilatero(r, F, dif):
    L = r.choice([2, 4, 6, 8])
    P = {"A": (0, 0), "B": (3.2, 0), "C": (1.6, 1.6 * math.sqrt(3))}
    Hh = (1.6, 0)
    s = [coord(**P, H=Hh), "\\draw (A) -- (B) -- (C) -- cycle;", "\\draw[dashed] (C) -- (H);", "\\recto{B}{H}{C};", vertices(P), "\\node[below] at (H) {$H$};",
         angulo("H", "A", "C", P | {"H": Hh}, "60^\\circ", radio="7mm"), angulo("A", "C", "H", P | {"H": Hh}, "30^\\circ", radio="9mm"),
         f"\\node[left] at ($(A)!0.5!(C)$) {{${L}$}};"]
    m = F(tz(s))
    return {"enunciado": enun(f"El triángulo $ABC$ es equilátero de lado ${L}$ y $CH$ es su altura.", m, ["¿Cuánto miden $AH$ y $CH$?", "Calcula $\\operatorname{sen}30^\\circ$, $\\cos30^\\circ$ y $\\tan60^\\circ$."]),
            "solucion": sol(f"$AH={ro(L // 2)}$, $CH={ro(f'{L // 2}\\sqrt3' if L != 2 else '\\sqrt3')}$", f"${ro('\\tfrac12')}$, ${ro('\\tfrac{\\sqrt3}{2}')}$, ${ro('\\sqrt3')}$"),
            "dificultad": "M"}


@plantilla("Rampa con ángulo notable", "Usa la razón trigonométrica del ángulo notable para calcular la medida pedida.", actividad="problema_rutinario", habilidad="Resolver problemas")
def t03_rampa(r, F, dif):
    ang = r.choice([30, 45, 60])
    c = r.choice([4, 6, 8, 10])
    a = math.radians(ang)
    P = {"A": (0, 0), "C": (3.6 * math.cos(a), 0), "B": (3.6 * math.cos(a), 3.6 * math.sin(a))}
    s = [coord(**P), "\\draw[fill=gray!15] (A) -- (C) -- (B) -- cycle;", "\\recto{A}{C}{B};", angulo("C", "A", "B", P, f"{ang}^\\circ", radio="8mm"),
         f"\\node[above left] at ($(A)!0.5!(B)$) {{${c}$ m}};", "\\node[right] at ($(C)!0.5!(B)$) {$h$};"]
    m = F(tz(s))
    hh = {30: f"{c // 2}", 45: f"{c // 2}\\sqrt2", 60: f"{c // 2}\\sqrt3"}[ang]
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} sube por una rampa de ${c}$ m de largo con una inclinación de ${ang}^\\circ$. ¿A qué altura $h$ llega? Da el valor exacto.", m),
            "solucion": f"$h={c}\\operatorname{{sen}}{ang}^\\circ={c}\\cdot{ {30: '\\tfrac12', 45: '\\tfrac{\\sqrt2}{2}', 60: '\\tfrac{\\sqrt3}{2}'}[ang]}={ro(hh)}$ m", "dificultad": "M"}


# ================================================================== 06 · Identidades básicas
TRI = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (6, 8, 10)]


@plantilla("Comprobar sen² + cos² = 1", "Calcula las razones del ángulo y comprueba la identidad fundamental.", habilidad="Argumentar")
def t06_pitag(r, F, dif):
    a, b, c = r.choice(TRI)
    m = F(rect_tri(a, b, (str(a), str(b), str(c))))
    return {"enunciado": enun("Observa el triángulo rectángulo.", m, ["Calcula $\\operatorname{sen}\\alpha$ y $\\cos\\alpha$.", "Comprueba que $\\operatorname{sen}^2\\alpha+\\cos^2\\alpha=1$."]),
            "solucion": sol(f"$\\operatorname{{sen}}\\alpha={ro(fr(a, c))}$, $\\cos\\alpha={ro(fr(b, c))}$", f"$\\dfrac{{{a * a}}}{{{c * c}}}+\\dfrac{{{b * b}}}{{{c * c}}}=\\dfrac{{{c * c}}}{{{c * c}}}={ro(1)}$"),
            "dificultad": "M"}


@plantilla("Tangente como cociente", "Comprueba que $\\tan\\alpha=\\dfrac{\\operatorname{sen}\\alpha}{\\cos\\alpha}$ con el triángulo.", habilidad="Argumentar")
def t06_tan(r, F, dif):
    a, b, c = r.choice(TRI)
    m = F(rect_tri(a, b, (str(a), str(b), str(c))))
    return {"enunciado": enun("Con el triángulo, calcula $\\tan\\alpha$ de dos maneras: con los catetos y como $\\dfrac{\\operatorname{sen}\\alpha}{\\cos\\alpha}$.", m),
            "solucion": f"$\\tan\\alpha=\\dfrac{{{a}}}{{{b}}}$ y $\\dfrac{{\\operatorname{{sen}}\\alpha}}{{\\cos\\alpha}}=\\dfrac{{{a}/{c}}}{{{b}/{c}}}=\\dfrac{{{a}}}{{{b}}}$: {ro('coinciden')}.", "dificultad": "M"}


@plantilla("Ángulos complementarios", "Usa los dos ángulos agudos del triángulo para relacionar seno y coseno.", habilidad="Argumentar")
def t06_comp(r, F, dif):
    a, b, c = r.choice(TRI)
    k = 3.8 / max(a, b)
    P = {"C": (0, 0), "A": (k * b, 0), "B": (0, k * a)}
    s = [coord(**P), "\\draw (A) -- (B) -- (C) -- cycle;", "\\recto{A}{C}{B};", vertices(P), angulo("C", "A", "B", P, "\\alpha", radio="8mm"),
         angulo("A", "B", "C", P, "\\beta", radio="7mm"), f"\\node[left] at (0,{n(k * a / 2)}) {{${a}$}};", f"\\node[below] at ({n(k * b / 2)},0) {{${b}$}};",
         f"\\node[above right] at ({n(k * b / 2)},{n(k * a / 2)}) {{${c}$}};"]
    m = F(tz(s))
    return {"enunciado": enun("Observa el triángulo.", m, ["¿Cuánto suman $\\alpha$ y $\\beta$?", "Calcula $\\operatorname{sen}\\alpha$ y $\\cos\\beta$. ¿Qué observas?", "Completa: $\\operatorname{sen}\\alpha=\\cos(\\ldots)$."]),
            "solucion": sol(f"${ro('90^\\circ')}$", f"ambos valen ${ro(fr(a, c))}$", f"$\\cos({ro('90^\\circ-\\alpha')})$"), "dificultad": "M"}


PLANTILLAS = {
    "03": [t03_equilatero, t03_rampa],
    "06": [t06_pitag, t06_tan, t06_comp],
}
