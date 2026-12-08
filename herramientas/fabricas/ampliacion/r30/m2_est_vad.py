"""Regla 30 · 2M-EST-VAD (variable aleatoria discreta, 2° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as F

from util import E, S, num


def fr(q):
    q = F(q)
    return num(q.numerator) if q.denominator == 1 else f"{'-' if q < 0 else ''}\\dfrac{{{abs(q.numerator)}}}{{{q.denominator}}}"


# 01 recorrido
def e1_dados_suma(r):
    k = r.choice([2, 3])
    return E("Escribe el recorrido de la variable aleatoria.", f"Se lanzan ${k}$ dados y $X$ es la suma de los puntos.", f"$X\\in\\{{{k},{k + 1},\\ldots,{6 * k}\\}}$: \\ro{{${5 * k + 1}$ valores}}.", "M")


def e1_diferencia(r):
    return E("Escribe el recorrido de la variable aleatoria.", "Se lanzan dos dados y $X$ es la diferencia (mayor menos menor) de los puntos.",
             "$X\\in\\ro{\\{0,1,2,3,4,5\\}}$.", "M") if r.random() < 2 else None


def e1_extracciones(r):
    a, b = r.randint(2, 4), r.randint(2, 4); n = r.choice([2, 3])
    rec = list(range(max(0, n - b), min(a, n) + 1))
    return E("Escribe el recorrido de la variable aleatoria.", f"Una caja tiene ${a}$ fichas negras y ${b}$ blancas. Se sacan ${n}$ sin reposición y $X$ es el número de fichas negras.",
             f"$X\\in\\ro{{\\{{{','.join(map(str, rec))}\\}}}}$.", "M")


def e1_ganancia(r):
    c, p = r.choice([500, 1000]), r.choice([2000, 3000, 5000])
    return E("Escribe el recorrido de la variable aleatoria «ganancia».", f"En un juego se paga $\\${num(c)}$ por participar y se gana un premio de $\\${num(p)}$ o nada.",
             f"$X\\in\\ro{{\\{{-{num(c)},\\ {num(p - c)}\\}}}}$ (pesos).", "M", "Modelar")


def s1_tamano(r):
    n = r.randint(2, 6)
    return S(f"Se lanzan ${n}$ monedas y $X$ es el número de caras. ¿Cuántos valores tiene el recorrido de $X$?", f"${n + 1}$",
             [(f"${n}$", "olvida el 0"), (f"${2 ** n}$", "cuenta los resultados del experimento"), (f"${2 * n}$", "duplica")], f"$X\\in\\{{0,\\ldots,{n}\\}}$.", "M") if len({n + 1, n, 2 ** n, 2 * n}) == 4 else None


def s1_suma(r):
    return S("Se lanzan dos dados y $X$ es la suma de los puntos. ¿Cuál es el recorrido de $X$?", "$\\{2,3,\\ldots,12\\}$",
             [("$\\{1,2,\\ldots,12\\}$", "incluye el 1"), ("$\\{1,2,\\ldots,6\\}$", "considera un solo dado"), ("$\\{2,4,\\ldots,12\\}$", "considera solo dobles")], "La suma mínima es 2 y la máxima 12.", "B") if r else None


# 05 varianza
def tabla(xs, ps):
    return "$\\begin{array}{|c|" + "c|" * len(xs) + "}\\hline x & " + " & ".join(map(str, xs)) + "\\\\\\hline P(X=x) & " + " & ".join(fr(p) for p in ps) + "\\\\\\hline\\end{array}$"


def dist(r):
    xs = [0, 1, 2, 3][:r.choice([3, 4])]
    while True:
        w = [r.randint(1, 5) for _ in xs]; t = sum(w)
        if t in (4, 5, 8, 10, 20, 6, 12):
            return xs, [F(k, t) for k in w]


def s5_esperanza(r):
    xs, ps = dist(r)
    e = sum(x * p for x, p in zip(xs, ps))
    return S(f"¿Cuál es el valor esperado de la variable de la tabla?\\\\ {tabla(xs, ps)}", f"${fr(e)}$",
             [(f"${fr(F(sum(xs), len(xs)))}$", "promedia los valores sin ponderar"), (f"${fr(sum(x * x * p for x, p in zip(xs, ps)))}$", "calcula $E(X^2)$"), (f"${fr(max(ps))}$", "da la mayor probabilidad")], "$E(X)=\\sum x\\cdot P(X=x)$.", "M") if len({e, F(sum(xs), len(xs)), sum(x * x * p for x, p in zip(xs, ps)), max(ps)}) == 4 else None


def s5_varianza(r):
    xs, ps = dist(r)
    e = sum(x * p for x, p in zip(xs, ps)); e2 = sum(x * x * p for x, p in zip(xs, ps)); v = e2 - e * e
    return S(f"Para la variable de la tabla, $E(X)={fr(e)}$. ¿Cuál es su varianza?\\\\ {tabla(xs, ps)}", f"${fr(v)}$",
             [(f"${fr(e2)}$", "olvida restar $E(X)^2$"), (f"${fr(e2 - e)}$", "resta $E(X)$ sin elevar"), (f"${fr(e * e)}$", "da $E(X)^2$")], f"$V(X)=E(X^2)-E(X)^2={fr(e2)}-{fr(e * e)}$.", "A") if len({v, e2, e2 - e, e * e}) == 4 else None


def s5_desv(r):
    v = r.choice([F(1, 4), F(4, 9), F(9, 4), F(16, 25), 4, 9])
    s = F(int(math.isqrt(F(v).numerator)), int(math.isqrt(F(v).denominator)))
    return S(f"Si $V(X)={fr(v)}$, ¿cuál es la desviación estándar de $X$?", f"${fr(s)}$",
             [(f"${fr(v)}$", "no saca la raíz"), (f"${fr(F(v) / 2)}$", "divide por 2"), (f"${fr(F(v) ** 2)}$", "eleva al cuadrado")], "$\\sigma=\\sqrt{V(X)}$.", "B") if len({s, F(v), F(v) / 2, F(v) ** 2}) == 4 else None


def s5_cero(r):
    k = r.randint(2, 9)
    return S(f"Una variable aleatoria toma siempre el valor ${k}$. ¿Cuál es su varianza?", "$0$",
             [(f"${k}$", "confunde varianza con valor esperado"), (f"${k * k}$", "eleva al cuadrado"), ("$1$", "cree que la varianza mínima es 1")], "Si no hay variación, la varianza es 0.", "M", "Argumentar")


# 06 decisiones
def s6_justo(r):
    p = r.choice([F(1, 4), F(1, 5), F(1, 10)]); c = r.choice([500, 1000])
    premio = c / p
    return S(f"En un juego se paga $\\${num(c)}$ por participar y se gana con probabilidad ${fr(p)}$. ¿Qué premio hace que el juego sea justo (ganancia esperada $0$)?", f"$\\${num(premio)}$",
             [(f"$\\${num(premio - c)}$", "resta lo que se paga"), (f"$\\${num(c * 2)}$", "duplica lo que se paga"), (f"$\\${num(c * p)}$", "multiplica por la probabilidad")], f"$P\\cdot\\text{{premio}}={num(c)}$.", "A", "Modelar")


def s6_conviene(r):
    c, p, P = r.choice([(1000, F(1, 4), 3000), (500, F(1, 5), 3000), (2000, F(1, 2), 3000), (1000, F(1, 3), 4000)])
    g = p * P - c
    t = "Conviene: la ganancia esperada es positiva" if g > 0 else "No conviene: la ganancia esperada es negativa"
    o = "No conviene: la ganancia esperada es negativa" if g > 0 else "Conviene: la ganancia esperada es positiva"
    return S(f"Un juego cuesta $\\${num(c)}$ y da un premio de $\\${num(P)}$ con probabilidad ${fr(p)}$. ¿Conviene jugar muchas veces?", t,
             [(o, "calcula mal el valor esperado"), ("Da lo mismo", "no calcula"), ("Conviene siempre, porque el premio es mayor que el costo", "no considera la probabilidad")], f"$E={fr(p)}\\cdot{num(P)}-{num(c)}={num(g)}$.", "A", "Argumentar") if g != 0 else None


def s6_falacia(r):
    n = r.randint(4, 8)
    return S(f"Una ruleta de dos colores iguales salió negro ${n}$ veces seguidas. ¿Cuál es la probabilidad de que la próxima salga blanco?", "$\\dfrac{1}{2}$",
             [("Mayor que $\\dfrac{1}{2}$", "cree que el azar compensa"), ("Menor que $\\dfrac{1}{2}$", "cree en rachas"), ("$1$", "cree que es seguro")], "Cada giro es independiente.", "M", "Argumentar")


PLANTILLAS = {
    1: {"ej": [e1_dados_suma, e1_diferencia, e1_extracciones, e1_ganancia], "sm": [s1_tamano, s1_suma]},
    5: {"sm": [s5_esperanza, s5_varianza, s5_desv, s5_cero]},
    6: {"sm": [s6_justo, s6_conviene, s6_falacia]},
}
