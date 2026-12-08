"""Regla 30 · 3M-ALG-LOG (función logarítmica, 3° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math

from util import S, num


def s2_dominio(r):
    b = r.choice([2, 3, 5, 10])
    return S(f"¿Cuál es el dominio de $f(x)=\\log_{{{b}}}x$?", "Los reales positivos",
             [("Todos los reales", "olvida que el argumento debe ser positivo"), ("Los reales mayores o iguales a cero", "incluye el cero"), (f"Los reales mayores que ${b}$", "confunde con la base")], "El logaritmo existe solo para argumentos positivos.", "M")


def s2_punto(r):
    b, k = r.choice([2, 3, 5]), r.choice([1, 2, 3])
    return S(f"¿Qué punto pertenece al gráfico de $f(x)=\\log_{{{b}}}x$?", f"$({b ** k},{k})$",
             [(f"$({k},{b ** k})$", "invierte las coordenadas"), (f"$({b * k},{k})$", "multiplica en vez de elevar"), (f"$(0,{1})$", "cree que corta el eje $Y$")], f"$\\log_{{{b}}}{b ** k}={k}$.", "M")


def s4_cambio(r):
    b, a = r.choice([(2, 8), (3, 9), (2, 32), (5, 25), (4, 64)])
    return S(f"Con el cambio de base, $\\log_{{{b}}}{a}$ es igual a:", f"$\\dfrac{{\\log {a}}}{{\\log {b}}}$",
             [(f"$\\dfrac{{\\log {b}}}{{\\log {a}}}$", "invierte la fracción"), (f"$\\log {a}-\\log {b}$", "resta en vez de dividir"), (f"$\\log\\dfrac{{{a}}}{{{b}}}$", "aplica mal la propiedad")], "$\\log_b a=\\dfrac{\\log a}{\\log b}$.", "M", "Representar")


def s4_decimal(r):
    k = r.choice([2, 3, 4, 5, -1, -2])
    v = 10 ** k
    t = num(v) if k > 0 else f"0{{,}}{'0' * (-k - 1)}1"
    return S(f"¿Cuál es el valor de $\\log {t}$?", f"${k}$",
             [(f"${-k}$", "cambia el signo"), (f"${num(v) if k > 0 else 10 * k}$", "da el argumento"), (f"${k + 1}$", "cuenta los ceros mal")], f"${t}=10^{{{k}}}$.", "B") if len({k, -k, k + 1}) == 3 else None


def s4_ln(r):
    k = r.choice([2, 3, 5, -1, -3])
    return S(f"¿Cuál es el valor de $\\ln\\left(e^{{{k}}}\\right)+\\ln 1$?", f"${k}$",
             [(f"${k + 1}$", "cree que $\\ln 1=1$"), (f"$e^{{{k}}}$", "no simplifica"), (f"${k}e$", "multiplica por $e$")], "$\\ln e^k=k$ y $\\ln1=0$.", "M")


def s4_aprox(r):
    b, a = r.choice([(2, 10), (3, 20), (2, 50), (5, 100)])
    v = math.log(a) / math.log(b)
    return S(f"Usando el cambio de base y una calculadora, $\\log_{{{b}}}{a}$ vale aproximadamente:", f"${num(round(v, 2))}$",
             [(f"${num(round(math.log10(b) / math.log10(a), 2))}$", "invierte la fracción"), (f"${num(round(a / b, 2))}$", "divide los números"), (f"${num(round(math.log10(a), 2))}$", "calcula solo $\\log {a}$")], f"$\\dfrac{{\\log {a}}}{{\\log {b}}}$.", "M")


def s4_ln_e(r):
    return S("¿Cuál es la base del logaritmo natural $\\ln$?", "El número $e\\approx2{,}718$",
             [("$10$", "lo confunde con el logaritmo decimal"), ("$2$", "lo confunde con el binario"), ("$1$", "no conoce la base")], "$\\ln x=\\log_e x$.", "B") if r else None


PLANTILLAS = {2: {"sm": [s2_dominio, s2_punto]}, 4: {"sm": [s4_cambio, s4_decimal, s4_ln, s4_aprox, s4_ln_e]}}
