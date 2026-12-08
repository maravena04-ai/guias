"""Regla 30 · 7B-EST-PROB (probabilidad, 7° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as F

from util import S, num


def fr(q):
    q = F(q)
    return num(q.numerator) if q.denominator == 1 else f"\\dfrac{{{q.numerator}}}{{{q.denominator}}}"


# 01 espacio muestral
def s1_tamano(r):
    e = r.choice([("lanzar una moneda y un dado", 12), ("lanzar dos dados", 36), ("lanzar tres monedas", 8), ("lanzar una moneda y girar una ruleta de $4$ colores", 8)])
    return S(f"¿Cuántos resultados tiene el espacio muestral del experimento «{e[0]}»?", f"${e[1]}$",
             [(f"${e[1] // 2}$", "cuenta solo la mitad"), (f"${e[1] + 2}$", "suma en vez de multiplicar") if e[1] != 8 else ("$6$", "suma en vez de multiplicar"), (f"${2 * e[1]}$", "cuenta los resultados dos veces")],
             "Se multiplican las posibilidades de cada parte.", "M")


def s1_evento(r):
    n = r.choice([6, 8, 10, 12])
    pares = [k for k in range(1, n + 1) if k % 2 == 0]
    return S(f"Se gira una ruleta con los números del $1$ al ${n}$. ¿Cuál es el evento «sale un número par»?", "$\\{" + ", ".join(map(str, pares)) + "\\}$",
             [("$\\{" + ", ".join(str(k) for k in range(1, n + 1) if k % 2) + "\\}$", "confunde par con impar"), ("$\\{" + ", ".join(str(k) for k in range(1, n + 1)) + "\\}$", "da el espacio muestral"), (f"$\\{{2, 4\\}}$", "no completa el evento")],
             "Son todos los resultados pares.", "B")


# 05 árbol
def s5_arbol(r):
    a, b = r.choice([(2, 3), (3, 2), (2, 4), (3, 3)])
    return S(f"Un juego consiste en sacar una de ${a}$ fichas y luego una de ${b}$ cartas. En el diagrama de árbol, ¿cuántas ramas finales hay?", f"${a * b}$",
             [(f"${a + b}$", "suma las etapas"), (f"${a}$", "cuenta solo la primera etapa"), (f"${a * b + a}$", "cuenta también las ramas intermedias")], f"${a}\\cdot{b}={a * b}$.", "B", "Representar") if a * b != a + b else None


# 06 frecuencia relativa y probabilidad
def s6_esperado(r):
    n = r.choice([60, 120, 180, 240, 300, 600]); e = r.choice([("obtener un número mayor que $4$", F(2, 6)), ("obtener un número par", F(1, 2)), ("obtener un $1$ o un $2$", F(2, 6))])
    k = int(n * e[1])
    return S(f"Se lanza un dado ${n}$ veces. ¿Cuántas veces se espera {e[0]}?", f"${k}$",
             [(f"${n // 6}$", "usa la probabilidad de un solo número"), (f"${n}$", "cree que saldrá siempre"), (f"${k + n // 6}$", "cuenta un número de más")], f"${n}\\cdot{fr(e[1])}={k}$.", "M")


def s6_frecuencia(r):
    n = r.choice([20, 40, 50, 80, 100]); k = r.randint(1, n - 1)
    q = F(k, n)
    return S(f"Una ruleta se giró ${n}$ veces y salió rojo ${k}$ veces. ¿Cuál es la frecuencia relativa de rojo?", f"${fr(q)}$",
             [(f"${fr(F(n, k)) if k else 0}$", "divide al revés"), (f"${k}$", "da la frecuencia absoluta"), (f"${fr(F(n - k, n))}$", "da la de no rojo")], f"$\\dfrac{{{k}}}{{{n}}}={fr(q)}$.", "B") if q != F(1, 2) and k > 1 else None


def s6_ley(r):
    return S(f"Al lanzar una moneda equilibrada ${r.choice([10, 20, 1000, 5000])}$ veces, la frecuencia relativa de cara:", "se acerca a $\\dfrac{1}{2}$ cuando aumentan los lanzamientos",
             [("siempre es exactamente $\\dfrac{1}{2}$", "confunde frecuencia con probabilidad"), ("se aleja de $\\dfrac{1}{2}$", "invierte la idea"), ("es $1$", "cree que siempre sale cara")], "Con muchas repeticiones la frecuencia se estabiliza cerca de la probabilidad.", "M", "Argumentar")


def s6_teorica(r):
    a, b, c = r.randint(1, 5), r.randint(1, 5), r.randint(1, 5)
    q = F(a, a + b + c)
    return S(f"Una bolsa tiene ${a}$ fichas verdes, ${b}$ blancas y ${c}$ negras. ¿Cuál es la probabilidad teórica de sacar una verde?", f"${fr(q)}$",
             [(f"${fr(F(a, b + c))}$", "divide por las que no son verdes"), (f"${fr(F(1, 3))}$" if q != F(1, 3) else f"${fr(F(1, a + b + c + 1))}$", "cree que los tres colores son igual de probables"), (f"${fr(F(b + c, a + b + c))}$", "da la de no verde")],
             f"$\\dfrac{{{a}}}{{{a + b + c}}}$.", "B") if len({q, F(a, b + c), F(1, 3), F(b + c, a + b + c)}) == 4 else None


def s6_estimar(r):
    n = r.choice([50, 100, 200]); k = r.choice([10, 20, 30, 40]) * n // 100
    return S(f"En ${n}$ extracciones con reposición de una caja, salió una ficha roja ${k}$ veces. Si la caja tiene $20$ fichas, ¿cuántas rojas se estima que tiene?", f"${20 * k // n}$",
             [(f"${k}$", "no usa la proporción"), (f"${20 - 20 * k // n}$", "da las que no son rojas"), (f"${10}$" if 20 * k // n != 10 else "$5$", "supone que la mitad son rojas")], f"$\\dfrac{{{k}}}{{{n}}}\\cdot20$.", "A", "Modelar") if (20 * k) % n == 0 and len({20 * k // n, k, 20 - 20 * k // n}) == 3 else None


def s6_comparar(r):
    a = r.choice([45, 52, 48, 55]); n = 100
    return S(f"Una moneda se lanzó ${n}$ veces y salió cara ${a}$ veces. ¿Qué se puede concluir?", "Es un resultado razonable para una moneda equilibrada",
             [("La moneda está cargada", "espera exactamente la mitad"), (f"La probabilidad de cara es ${fr(F(a, 100))}$", "confunde frecuencia con probabilidad"), ("En los próximos lanzamientos saldrá más sello", "cree que el azar compensa")], "Pequeñas diferencias con 50 son normales.", "A", "Argumentar")


PLANTILLAS = {
    1: {"sm": [s1_tamano, s1_evento]},
    5: {"sm": [s5_arbol]},
    6: {"sm": [s6_esperado, s6_frecuencia, s6_ley, s6_teorica, s6_estimar, s6_comparar]},
}
