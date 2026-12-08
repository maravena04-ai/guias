"""Regla 30 · 8B-ALG-FUN (relaciones y funciones, 8° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from util import S


def s2_tamano(r):
    a, b = r.randint(2, 5), r.randint(2, 5)
    A = ", ".join(str(k) for k in range(1, a + 1)); B = ", ".join("pqrstu"[:b])
    return S(f"Si $A=\\{{{A}\\}}$ y $B=\\{{{B}\\}}$, ¿cuántos pares ordenados tiene $A\\times B$?", f"${a * b}$",
             [(f"${a + b}$", "suma"), (f"${a ** b}$", "eleva"), (f"${max(a, b)}$", "toma el mayor")], f"${a}\\cdot{b}$.", "B") if len({a * b, a + b, a ** b, max(a, b)}) == 4 else None


def s2_par(r):
    a, b = r.sample(range(1, 9), 2); x, y = r.sample("mnpq", 2)
    return S(f"¿Cuál de estos pares pertenece a $\\{{{a},{b}\\}}\\times\\{{{x},{y}\\}}$?", f"$({b},{x})$",
             [(f"$({x},{b})$", "invierte el orden"), (f"$({a},{b})$", "toma ambos del primer conjunto"), (f"$({x},{y})$", "toma ambos del segundo conjunto")], "El primero viene de $A$ y el segundo de $B$.", "B")


def s2_orden(r):
    return S("¿Es lo mismo $A\\times B$ que $B\\times A$?", "No, en general cambia el orden de los pares",
             [("Sí, siempre", "cree que el orden no importa"), ("Solo si $A$ tiene más elementos", "inventa una condición"), ("Nunca tienen la misma cantidad de pares", "confunde cantidad con pares")], "$(a,b)\\ne(b,a)$ si $a\\ne b$.", "M", "Argumentar") if r else None


def s2_cuadrado(r):
    n = r.randint(2, 5)
    return S(f"Si $A$ tiene ${n}$ elementos, ¿cuántos pares tiene $A\\times A$?", f"${n * n}$",
             [(f"${2 * n}$", "suma"), (f"${n}$", "no forma pares"), (f"${n * (n - 1)}$", "excluye los pares repetidos")], f"${n}\\cdot{n}$.", "B") if n * n != 2 * n else None


PLANTILLAS = {2: {"sm": [s2_tamano, s2_par, s2_orden, s2_cuadrado]}}
