"""Regla 30 · 2M-ALG-INV (función inversa, 2° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from alg import lin, q
from util import S


def s1_maquina(r):
    a, b = r.randint(2, 6), r.randint(1, 9)
    return S(f"Una máquina multiplica por ${a}$ y luego resta ${b}$. ¿Qué hace su máquina inversa?", f"Suma ${b}$ y luego divide por ${a}$",
             [(f"Divide por ${a}$ y luego suma ${b}$", "deshace en el mismo orden"), (f"Suma ${b}$ y luego multiplica por ${a}$", "no invierte la multiplicación"), (f"Resta ${b}$ y luego divide por ${a}$", "no invierte la resta")], "Se deshacen los pasos en orden inverso.", "M")


def s1_entrada(r):
    a, b = r.randint(2, 5), r.randint(1, 9); x = r.randint(1, 9)
    y = a * x + b
    return S(f"Una máquina multiplica por ${a}$ y luego suma ${b}$. Si salió ${y}$, ¿qué número entró?", f"${x}$",
             [(f"${a * y + b}$", "aplica la máquina de nuevo"), (f"${q((y + b) / a) if (y + b) % a == 0 else y - b}$", "suma en vez de restar"), (f"${(y - b) * a}$", "multiplica en vez de dividir")], f"$({y}-{b})\\div{a}={x}$.", "M") if len({x, a * y + b, (y - b) * a}) == 3 else None


def s1_cuadrado(r):
    return S("Una máquina eleva al cuadrado los números. Si salió $25$, ¿qué número pudo entrar?", "$5$ o $-5$",
             [("Solo $5$", "olvida el negativo"), ("$12{,}5$", "divide por 2"), ("$625$", "eleva de nuevo")], "Dos números distintos dan el mismo cuadrado: la máquina no tiene inversa en todos los reales.", "A", "Argumentar") if r else None


def s2_par(r):
    a, b = r.randint(-9, 9), r.randint(-9, 9)
    if a == b:
        return None
    return S(f"Si $f({a})={b}$, ¿qué par pertenece a $f^{{-1}}$?", f"$({b},{a})$",
             [(f"$({a},{b})$", "no invierte el par"), (f"$({-a},{-b})$", "cambia los signos"), (f"$({-b},{-a})$", "invierte y cambia signos")], "La inversa intercambia las coordenadas.", "B")


def s2_tabla(r):
    xs = [1, 2, 3, 4]; m, n = r.randint(2, 4), r.randint(-3, 3)
    ys = [m * x + n for x in xs]; k = r.choice(xs)
    t = "$\\begin{array}{|c|c|c|c|c|}\\hline x & 1 & 2 & 3 & 4\\\\\\hline f(x) & " + " & ".join(map(str, ys)) + "\\\\\\hline\\end{array}$"
    yk = m * k + n
    return S(f"Con la tabla, ¿cuánto vale $f^{{-1}}({yk})$?\\\\ {t}", f"${k}$",
             [(f"${m * yk + n}$", "aplica $f$ en vez de $f^{-1}$"), (f"${yk}$", "repite el valor"), (f"${k + 1 if k < 4 else k - 1}$", "lee la columna vecina")], f"$f({k})={yk}$.", "M") if len({k, m * yk + n, yk, k + 1 if k < 4 else k - 1}) == 4 else None


def s2_compuesta(r):
    a = r.randint(-9, 9)
    return S(f"¿Cuánto vale $f^{{-1}}(f({a}))$?", f"${a}$",
             [("$0$", "cree que se anulan"), (f"${-a}$", "cambia el signo"), ("No se puede saber sin la fórmula", "no conoce la propiedad")], "La inversa deshace a la función.", "M") if a else None


def s5_inversa(r):
    m, n = r.choice([2, 3, 4, 5]), r.randint(-9, 9)
    if not n:
        return None
    return S(f"¿Cuál es la inversa de $f(x)={lin(m, n)}$?", f"$f^{{-1}}(x)=\\dfrac{{{lin(1, -n)}}}{{{m}}}$",
             [(f"$f^{{-1}}(x)=\\dfrac{{{lin(1, n)}}}{{{m}}}$", "no cambia el signo"), (f"$f^{{-1}}(x)={lin(m, -n)}$", "solo cambia el signo de $n$"), (f"$f^{{-1}}(x)=\\dfrac{{1}}{{{lin(m, n)}}}$", "confunde inversa con recíproco")], "Se despeja $x$ e intercambian variables.", "M")


PLANTILLAS = {1: {"sm": [s1_maquina, s1_entrada, s1_cuadrado]}, 2: {"sm": [s2_par, s2_tabla, s2_compuesta]}, 5: {"sm": [s5_inversa]}}
