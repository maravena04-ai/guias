"""Regla 30 · 8B-EST-COMB (conteo, 8° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math

from util import S, NOMBRES


def s1_tenidas(r):
    a, b, c = r.randint(2, 5), r.randint(2, 5), r.randint(2, 4)
    return S(f"{r.choice(NOMBRES)} tiene ${a}$ poleras, ${b}$ pantalones y ${c}$ pares de zapatillas. ¿Cuántas tenidas distintas puede formar con una prenda de cada tipo?", f"${a * b * c}$",
             [(f"${a + b + c}$", "suma en vez de multiplicar"), (f"${a * b}$", "olvida las zapatillas"), (f"${a * b + c}$", "multiplica solo dos")], f"${a}\\cdot{b}\\cdot{c}$.", "B") if len({a * b * c, a + b + c, a * b, a * b + c}) == 4 else None


def s1_menu(r):
    a, b, c = r.randint(2, 4), r.randint(2, 5), r.randint(2, 3)
    return S(f"Un menú tiene ${a}$ entradas, ${b}$ platos de fondo y ${c}$ postres. ¿Cuántos menús distintos de tres tiempos se pueden armar?", f"${a * b * c}$",
             [(f"${a + b + c}$", "suma"), (f"${a * b}$", "olvida el postre"), (f"${(a + b + c) * 3}$", "multiplica la suma por 3")], f"${a}\\cdot{b}\\cdot{c}$.", "B") if len({a * b * c, a + b + c, a * b, 3 * (a + b + c)}) == 4 else None


def s6_podio(r):
    n = r.randint(5, 9)
    return S(f"En una competencia de ${n}$ nadadores, ¿de cuántas formas pueden quedar el primer y el segundo lugar?", f"${n * (n - 1)}$",
             [(f"${n * n}$", "permite repetir"), (f"${n * (n - 1) // 2}$", "no considera el orden"), (f"${2 * n}$", "suma")], f"${n}\\cdot{n - 1}$.", "M")


def s6_ordenar(r):
    n = r.randint(4, 6)
    return S(f"¿De cuántas formas se pueden ubicar ${n}$ personas en una fila de ${n}$ sillas?", f"${math.factorial(n)}$",
             [(f"${n * n}$", "eleva al cuadrado"), (f"${n}$", "da la cantidad de personas"), (f"${n * (n - 1)}$", "solo ordena las dos primeras")], f"${n}!$.", "M")


def s6_claves(r):
    d, k = r.choice([(10, 3), (10, 4), (5, 3), (6, 2)])
    return S(f"¿Cuántas claves de ${k}$ dígitos se pueden formar con ${d}$ dígitos posibles, si se pueden repetir?", f"${d ** k}$",
             [(f"${math.perm(d, k)}$", "no permite repetir"), (f"${d * k}$", "multiplica dígitos por posiciones"), (f"${k ** d}$", "invierte base y exponente")], f"${d}^{k}$.", "M") if len({d ** k, math.perm(d, k), d * k, k ** d}) == 4 else None


def s6_comision(r):
    n = r.randint(5, 8)
    return S(f"De un grupo de ${n}$ estudiantes se elige un presidente y un secretario. ¿Cuántas directivas distintas se pueden formar?", f"${n * (n - 1)}$",
             [(f"${n * (n - 1) // 2}$", "no distingue los cargos"), (f"${n * n}$", "permite que una persona tenga los dos cargos"), (f"${n + n - 1}$", "suma")], f"${n}\\cdot{n - 1}$.", "M")


def s6_impares(r):
    dig = r.choice([[1, 2, 3, 4, 5], [1, 2, 3, 4, 5, 6, 7]])
    imp = len([d for d in dig if d % 2]); n = len(dig)
    total = imp * (n - 1) * (n - 2)
    return S(f"Con los dígitos ${', '.join(map(str, dig))}$, ¿cuántos números impares de tres cifras distintas se pueden formar?", f"${total}$",
             [(f"${n * (n - 1) * (n - 2)}$", "no exige que sea impar"), (f"${imp * n * n}$", "permite repetir cifras"), (f"${imp * (n - 1)}$", "olvida una posición")], f"Última cifra: ${imp}$ opciones; luego ${n - 1}$ y ${n - 2}$.", "A")


def s6_caminos(r):
    a, b = r.randint(2, 4), r.randint(2, 4)
    return S(f"De la casa al colegio hay ${a}$ caminos y del colegio a la plaza hay ${b}$. ¿Cuántas formas hay de ir de la casa a la plaza pasando por el colegio?", f"${a * b}$",
             [(f"${a + b}$", "suma"), (f"${a * b * 2}$", "cuenta ida y vuelta"), (f"${max(a, b)}$", "elige el mayor")], f"${a}\\cdot{b}$.", "B") if a * b != a + b and a * b * 2 != a + b else None


PLANTILLAS = {
    1: {"sm": [s1_tenidas, s1_menu]},
    6: {"sm": [s6_podio, s6_ordenar, s6_claves, s6_comision, s6_impares, s6_caminos]},
}
