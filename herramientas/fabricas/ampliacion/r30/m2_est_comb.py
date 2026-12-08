"""Regla 30 · 2M-EST-COMB (factorial y combinatoria, 2° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math

from util import E, S, num


def e1_simplifica(r):
    n = r.randint(5, 10); k = r.randint(2, 3)
    return E("Simplifica el cociente de factoriales sin calcular cada factorial completo.", f"$\\dfrac{{{n}!}}{{{n - k}!}}$",
             f"$\\dfrac{{{n}!}}{{{n - k}!}}={'\\cdot'.join(str(n - j) for j in range(k))}=\\ro{{{num(math.perm(n, k))}}}$.", "M")


def e1_ecuacion(r):
    n = r.randint(4, 9)
    return E("Encuentra el valor de $n$ que cumple la igualdad.", f"$\\dfrac{{n!}}{{(n-1)!}}={n}$", f"$\\dfrac{{n!}}{{(n-1)!}}=n$, así \\ro{{$n={n}$}}.", "M")


def e1_ordenar(r):
    n = r.randint(4, 7); obj = r.choice(["libros en una repisa", "personas en una fila", "fotos en un álbum"])
    return E("Calcula usando el factorial.", f"¿De cuántas formas se pueden ordenar ${n}$ {obj}?", f"${n}!=\\ro{{{num(math.factorial(n))}}}$.", "B")


def s1_valor(r):
    n = r.randint(4, 7)
    return S(f"¿Cuál es el valor de ${n}!$?", f"${num(math.factorial(n))}$",
             [(f"${num(n * (n - 1))}$", "multiplica solo dos factores"), (f"${num(sum(range(1, n + 1)))}$", "suma en vez de multiplicar"), (f"${num(n ** n)}$", "eleva $n$ a $n$")], f"${n}!={'\\cdot'.join(str(j) for j in range(n, 0, -1))}$.", "B")


def s1_cociente(r):
    n = r.randint(6, 12); k = r.choice([2, 3])
    return S(f"Al simplificar $\\dfrac{{{n}!}}{{{n - k}!}}$ se obtiene:", f"${num(math.perm(n, k))}$",
             [(f"${num(math.factorial(k))}$", "divide los números"), (f"${num(n // (n - k)) if n % (n - k) == 0 else n - k}$", "resta o divide sin factorial"), (f"${num(math.perm(n, k + 1))}$", "toma un factor de más")], "Se cancelan los factores comunes.", "M") if len({math.perm(n, k), math.factorial(k), n // (n - k) if n % (n - k) == 0 else n - k, math.perm(n, k + 1)}) == 4 else None


def s1_cero(r):
    return S("¿Cuál es el valor de $0!$?", "$1$",
             [("$0$", "cree que el factorial de 0 es 0"), ("No está definido", "no conoce la convención"), ("$-1$", "resta")], "Por convención $0!=1$.", "B") if r else None


def s1_suma(r):
    a, b = r.sample(range(2, 6), 2)
    return S(f"¿Cuál es el valor de ${a}!+{b}!$?", f"${math.factorial(a) + math.factorial(b)}$",
             [(f"${math.factorial(a + b)}$", "suma dentro del factorial"), (f"${math.factorial(a) * math.factorial(b)}$", "multiplica"), (f"${a + b}$", "olvida el factorial")], "Se calcula cada factorial y luego se suma.", "M")


def s1_producto(r):
    n = r.randint(4, 8)
    return S(f"¿A qué es igual $(n+1)\\cdot n!$ cuando $n={n}$?", f"${n + 1}!$",
             [(f"${n}!$", "olvida el factor"), (f"${n + 2}!$", "agrega dos factores"), (f"${2 * n}!$", "multiplica los números")], f"$(n+1)\\cdot n!=(n+1)!$.", "M", "Argumentar")


def s1_formas(r):
    n = r.randint(4, 6)
    return S(f"¿De cuántas formas se pueden sentar ${n}$ amigos en ${n}$ butacas de un cine?", f"${num(math.factorial(n))}$",
             [(f"${n * n}$", "eleva al cuadrado"), (f"${n}$", "da el número de amigos"), (f"${num(math.factorial(n - 1))}$", "usa $(n-1)!$")], f"${n}!$.", "B")


def s1_mayor(r):
    a = r.randint(5, 8)
    return S(f"¿Cuántas veces mayor es ${a}!$ que ${a - 1}!$?", f"${a}$ veces",
             [(f"$1$ vez", "cree que son casi iguales"), (f"${a - 1}$ veces", "toma el factor equivocado"), (f"${a}!$ veces", "no simplifica")], f"$\\dfrac{{{a}!}}{{{a - 1}!}}={a}$.", "M")


def s1_ecuacion(r):
    n = r.randint(4, 9)
    return S(f"Si $\\dfrac{{n!}}{{(n-2)!}}={n * (n - 1)}$, ¿cuánto vale $n$?", f"${n}$",
             [(f"${n - 1}$", "toma el factor menor"), (f"${n * (n - 1) // 2}$", "divide por 2"), (f"${n + 1}$", "se pasa en uno")], f"$n(n-1)={n * (n - 1)}$.", "A")


PLANTILLAS = {1: {"ej": [e1_simplifica, e1_ecuacion, e1_ordenar], "sm": [s1_valor, s1_cociente, s1_cero, s1_suma, s1_producto, s1_formas, s1_mayor, s1_ecuacion]}}
