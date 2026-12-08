"""Regla 30 · 2M-ALG-FCUAD (función cuadrática, 2° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from alg import cuad, q
from util import E, S


def s1_concavidad(r):
    a, b, c = r.choice([-3, -2, -1, 1, 2, 3]), r.randint(-6, 6), r.randint(-6, 6)
    t = "hacia arriba" if a > 0 else "hacia abajo"
    o = "hacia abajo" if a > 0 else "hacia arriba"
    return S(f"¿Hacia dónde abren las ramas de la parábola $f(x)={cuad(a, b, c)}$?", f"Ramas {t}",
             [(f"Ramas {o}", "mira el signo de $b$ o $c$"), ("Hacia la derecha", "confunde con otra curva"), ("Depende del valor de $c$", "no usa el coeficiente $a$")], f"$a={a}$.", "B")


def s1_maximo(r):
    a = r.choice([-3, -2, -1]); b, c = r.randint(-6, 6), r.randint(-6, 6)
    return S(f"¿Qué tiene el vértice de $f(x)={cuad(a, b, c)}$?", "Un valor máximo",
             [("Un valor mínimo", "no considera el signo de $a$"), ("No tiene vértice", "confunde"), ("Un máximo solo si $c>0$", "usa el coeficiente equivocado")], "Si $a<0$ la parábola abre hacia abajo.", "M")


def s1_cual(r):
    return S("¿Cuál de estas funciones es cuadrática?", f"$f(x)={cuad(r.choice([2, -1, 3]), r.randint(-4, 4), r.randint(-4, 4))}$",
             [("$f(x)=3x+2$", "confunde con una afín"), ("$f(x)=x^3-1$", "confunde con una cúbica"), ("$f(x)=\\dfrac{1}{x^2}$", "ve un cuadrado en el denominador")], "Su mayor exponente es 2.", "B")


def s2_eje_y(r):
    a, b, c = r.choice([1, 2, -1]), r.randint(-6, 6), r.randint(-9, 9)
    return S(f"¿En qué punto corta al eje $Y$ la parábola $f(x)={cuad(a, b, c)}$?", f"$(0,{c})$",
             [(f"$({c},0)$", "invierte las coordenadas"), (f"$(0,{a})$", "usa el coeficiente $a$"), (f"$(0,{b})$" if b != c else f"$(0,{-c})$", "usa el coeficiente $b$")], "Se evalúa en $x=0$.", "B") if c not in (a,) and c != 0 else None


def s2_c(r):
    k = r.randint(-8, 8)
    return S(f"Una parábola $f(x)=x^2+bx+c$ corta al eje $Y$ en $(0,{k})$. ¿Cuánto vale $c$?", f"${k}$",
             [(f"${-k}$", "cambia el signo"), ("$0$", "cree que pasa por el origen"), (f"${k * k}$", "eleva")], "$f(0)=c$.", "B") if k and k * k != k else None


def s6_eje(r):
    a, h = r.choice([1, 2, -1]), r.randint(-5, 5)
    b, c = -2 * a * h, r.randint(-6, 6)
    return S(f"¿Cuál es el eje de simetría de $f(x)={cuad(a, b, c)}$?", f"$x={h}$",
             [(f"$x={-h}$", "olvida el signo de $-b$"), (f"$y={h}$", "lo escribe como recta horizontal"), (f"$x={q(-b)}$" if a != 1 else f"$x={2 * h}$", "no divide por $2a$")], "$x=-\\dfrac{b}{2a}$.", "M") if h and b else None


def e9_compara(r):
    a = r.choice([3, 4, 0.5, 0.25, -2])
    t = "más cerrada (contraída)" if abs(a) > 1 else "más abierta (dilatada)"
    return E("Compara la parábola con $y=x^2$: indica si es más abierta o más cerrada y hacia dónde abre.", f"$f(x)={q(a) if a != 0.5 and a != 0.25 else ('\\dfrac{1}{2}' if a == 0.5 else '\\dfrac{1}{4}')}x^2$",
             f"Es {t} y abre hacia {'arriba' if a > 0 else 'abajo'}.", "M", "Representar")


def s9_cerrada(r):
    a, b = r.sample([0.5, 2, 3, 4, 0.25], 2)
    f = lambda x: "\\dfrac{1}{2}" if x == 0.5 else ("\\dfrac{1}{4}" if x == 0.25 else str(x))
    m = a if a > b else b
    return S(f"¿Cuál parábola es más cerrada: $y={f(a)}x^2$ o $y={f(b)}x^2$?", f"$y={f(m)}x^2$",
             [(f"$y={f(min(a, b))}x^2$", "cree que un coeficiente menor la cierra"), ("Son iguales", "no compara $|a|$"), ("Depende del valor de $x$", "no conoce el efecto de $a$")], "Mayor $|a|$, más cerrada.", "M")


def s9_punto(r):
    a, x = r.choice([2, 3, -2, 0.5]), r.randint(1, 4)
    y = a * x * x
    return S(f"La parábola $y=ax^2$ pasa por $({x},{q(y)})$. ¿Cuánto vale $a$?", f"${q(a)}$",
             [(f"${q(y / x)}$", "divide por $x$ y no por $x^2$"), (f"${q(y)}$", "da el valor de $y$"), (f"${q(-a)}$", "cambia el signo")], f"$a=\\dfrac{{{q(y)}}}{{{x}^2}}$.", "M") if len({a, y / x, y, -a}) == 4 else None


def s9_dilata(r):
    a = r.choice([2, 3, 4])
    return S(f"Respecto de $y=x^2$, la gráfica de $y=\\dfrac{{1}}{{{a}}}x^2$:", "es más abierta",
             [("es más cerrada", "invierte el efecto"), ("se desplaza hacia arriba", "lo confunde con sumar"), ("abre hacia abajo", "lo confunde con un signo negativo")], f"$0<\\dfrac{{1}}{{{a}}}<1$.", "M")


def s9_refleja(r):
    a = r.choice([1, 2, 3])
    return S(f"¿Qué relación hay entre las gráficas de $y={a if a > 1 else ''}x^2$ y $y=-{a if a > 1 else ''}x^2$?", "Son simétricas respecto del eje $X$",
             [("Son simétricas respecto del eje $Y$", "confunde el eje"), ("Son la misma parábola", "ignora el signo"), ("Una es más cerrada que la otra", "confunde con dilatación")], "El signo invierte la parábola.", "M")


def s9_valor(r):
    a, x = r.choice([2, 3, 4]), r.randint(2, 4)
    return S(f"Si $f(x)=x^2$ y $g(x)={a}x^2$, ¿cuántas veces mayor es $g({x})$ que $f({x})$?", f"${a}$ veces",
             [(f"${a * a}$ veces", "eleva el coeficiente"), (f"${a * x}$ veces", "multiplica por $x$"), (f"${x * x}$ veces", "usa $x^2$")], f"$g(x)={a}\\cdot f(x)$.", "M") if len({a, a * a, a * x, x * x}) == 4 else None


def s9_orden(r):
    return S("¿Cuál de estas parábolas es la más abierta?", "$y=\\dfrac{1}{3}x^2$",
             [("$y=3x^2$", "cree que mayor coeficiente es más abierta"), ("$y=x^2$", "no compara"), ("$y=-3x^2$", "mira solo el signo")], "Menor $|a|$, más abierta.", "M") if r else None


def s10_canonica(r):
    h, k = r.randint(-5, 5), r.randint(-6, 6)
    if not h:
        return None
    return S(f"¿Cuál es la forma canónica de $f(x)={cuad(1, -2 * h, h * h + k)}$?", f"$f(x)=(x{'-' if h > 0 else '+'}{abs(h)})^2{'+' if k >= 0 else '-'}{abs(k)}$",
             [(f"$f(x)=(x{'+' if h > 0 else '-'}{abs(h)})^2{'+' if k >= 0 else '-'}{abs(k)}$", "cambia el signo de $h$"), (f"$f(x)=(x{'-' if h > 0 else '+'}{abs(h)})^2{'+' if h * h + k >= 0 else '-'}{abs(h * h + k)}$", "no resta $h^2$"), (f"$f(x)=(x{'-' if h > 0 else '+'}{abs(2 * h)})^2{'+' if k >= 0 else '-'}{abs(k)}$", "no divide por 2")], f"Vértice $({h},{k})$.", "A") if k != h * h + k else None


PLANTILLAS = {1: {"sm": [s1_concavidad, s1_maximo, s1_cual]}, 2: {"sm": [s2_eje_y, s2_c]}, 6: {"sm": [s6_eje]},
              9: {"ej": [e9_compara], "sm": [s9_cerrada, s9_punto, s9_dilata, s9_refleja, s9_valor, s9_orden]}, 10: {"sm": [s10_canonica]}}
