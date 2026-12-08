"""Regla 30 · 8B-ALG-AFIN (función afín, 8° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from alg import lin
from util import S, num


def s3_tabla(r):
    m = r.choice([-3, -2, -1, 1, 2, 3]); n = r.randint(-5, 5)
    xs = [0, 1, 2, 3]
    ys = [m * x + n for x in xs]
    t = "$\\begin{array}{|c|c|c|c|c|}\\hline x & 0 & 1 & 2 & 3\\\\\\hline y & " + " & ".join(map(str, ys)) + "\\\\\\hline\\end{array}$"
    c = "Creciente" if m > 0 else "Decreciente"
    o = "Decreciente" if m > 0 else "Creciente"
    return S(f"La tabla muestra valores de una función afín. ¿Cómo es la función?\\\\ {t}", c,
             [(o, "lee la tabla al revés"), ("Constante", "no compara los valores de $y$"), ("No es una función", "confunde")], f"Cada vez que $x$ aumenta en 1, $y$ cambia en ${m}$.", "M", "Representar")


def s3_pendiente(r):
    m = r.choice([-4, -3, -2, 2, 3, 4]); n = r.randint(-6, 6)
    return S(f"Si $f(x)={lin(m, n)}$, ¿qué ocurre con $f(x)$ cuando $x$ aumenta en $1$?", f"{'Aumenta' if m > 0 else 'Disminuye'} en ${abs(m)}$",
             [(f"{'Disminuye' if m > 0 else 'Aumenta'} en ${abs(m)}$", "confunde el signo de la pendiente"), (f"Aumenta en ${abs(n)}$" if n else "Aumenta en $1$", "usa el coeficiente de posición"), ("No cambia", "la confunde con una constante")], "La pendiente indica el cambio por unidad.", "M")


def s5_lineal(r):
    k = r.choice([2, 3, 4, 5, -2]); x = r.randint(2, 9)
    return S(f"Una función lineal cumple $f({x})={k * x}$. ¿Cuál es su expresión?", f"$f(x)={lin(k, 0)}$",
             [(f"$f(x)={lin(1, k * x - x)}$", "suma en vez de multiplicar"), (f"$f(x)={lin(k * x, 0)}$", "usa el valor como pendiente"), (f"$f(x)={lin(x, 0)}$", "usa el valor de $x$")], f"$k=\\dfrac{{{k * x}}}{{{x}}}={k}$.", "M") if len({k, k * x, x}) == 3 and k * x - x != 0 else None


def s5_proporcional(r):
    k = r.choice([1.5, 2, 2.5, 3, 4]); a = r.randint(2, 6); b = r.randint(7, 12)
    return S(f"En una función lineal, $f({a})={num(k * a)}$. ¿Cuánto vale $f({b})$?", f"${num(k * b)}$",
             [(f"${num(k * a + b - a)}$", "suma la diferencia"), (f"${num(k * a * b)}$", "multiplica sin dividir"), (f"${num(round(b / k, 2))}$", "divide por la constante")], "Es proporcional: $f(x)=kx$.", "M") if len({k * b, k * a + b - a, k * a * b, round(b / k, 2)}) == 4 else None


def s5_origen(r):
    m = r.choice([2, 3, -2]); n = r.choice([1, 2, -3])
    return S("¿Qué característica tiene siempre el gráfico de una función lineal $f(x)=mx$?", "Pasa por el origen",
             [(f"Pasa por $(0,{n})$", "la confunde con una afín"), ("Es horizontal", "la confunde con una constante"), ("Es decreciente", "generaliza un caso")], "$f(0)=0$.", "B") if m else None


def s5_tabla(r):
    k = r.choice([2, 3, 5]); xs = sorted(r.sample(range(1, 9), 3))
    t = "$\\begin{array}{|c|c|c|c|}\\hline x & " + " & ".join(map(str, xs)) + "\\\\\\hline y & " + " & ".join(str(k * x) for x in xs) + "\\\\\\hline\\end{array}$"
    return S(f"¿Qué función lineal corresponde a la tabla?\\\\ {t}", f"$y={k}x$",
             [(f"$y=x+{k}$", "suma la constante"), (f"$y={k * xs[0]}x$", "usa el primer valor de $y$ como pendiente"), (f"$y=\\dfrac{{x}}{{{k}}}$", "divide")], f"$\\dfrac{{y}}{{x}}={k}$.", "M") if k * xs[0] != k else None


def s6_valor(r):
    c = r.randint(-9, 9); x = r.randint(-9, 9)
    return S(f"Si $f(x)={c}$, ¿cuánto vale $f({x})$?", f"${c}$",
             [(f"${x}$", "da el valor de $x$"), (f"${c * x}$", "multiplica"), (f"${c + x}$", "suma")], "Una función constante siempre da el mismo valor.", "B") if len({c, x, c * x, c + x}) == 4 else None


def s6_grafico(r):
    c = r.choice([-4, -2, 3, 5])
    return S(f"¿Cómo es la gráfica de $f(x)={c}$?", f"Una recta horizontal que pasa por $(0,{c})$",
             [(f"Una recta vertical que pasa por $({c},0)$", "confunde horizontal con vertical"), ("Una recta que pasa por el origen", "la confunde con una lineal"), (f"Una recta con pendiente ${c}$", "toma el valor como pendiente")], "Todos los puntos tienen la misma altura.", "B", "Representar")


def s6_pendiente(r):
    return S(f"¿Cuál es la pendiente de la función $f(x)={r.randint(-9, 9) or 4}$?", "$0$",
             [("$1$", "cree que toda recta tiene pendiente 1"), ("No tiene pendiente", "la confunde con una vertical"), ("El mismo número de la función", "toma el valor como pendiente")], "Es horizontal: no sube ni baja.", "M")


PLANTILLAS = {3: {"sm": [s3_tabla, s3_pendiente]}, 5: {"sm": [s5_lineal, s5_proporcional, s5_origen, s5_tabla]}, 6: {"sm": [s6_valor, s6_grafico, s6_pendiente]}}
