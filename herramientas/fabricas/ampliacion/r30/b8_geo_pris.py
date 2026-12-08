"""Regla 30 · 8B-GEO-PRIS (prismas y cilindros, 8° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from util import S, num


def s1_euler(r):
    n = r.randint(3, 9)
    return S(f"Un prisma de base de ${n}$ lados, ¿cuántas caras, vértices y aristas tiene?", f"${n + 2}$ caras, ${2 * n}$ vértices y ${3 * n}$ aristas",
             [(f"${n}$ caras, ${2 * n}$ vértices y ${3 * n}$ aristas", "olvida las bases"), (f"${n + 2}$ caras, ${n}$ vértices y ${2 * n}$ aristas", "cuenta una sola base"), (f"${n + 1}$ caras, ${n + 1}$ vértices y ${2 * n}$ aristas", "lo confunde con una pirámide")], "Cumple $C+V-A=2$.", "M")


def s3_conv(r):
    v = r.choice([2, 3, 4.5, 0.5, 1.2])
    return S(f"¿A cuántos litros equivalen ${num(v)}$ m$^3$?", f"${num(v * 1000)}$ L",
             [(f"${num(v * 100)}$ L", "usa 100 en vez de 1.000"), (f"${num(v * 1000000)}$ L", "convierte a cm$^3$"), (f"${num(v)}$ L", "no convierte")], "$1$ m$^3=1{.}000$ L.", "M")


def s5_volumen(r):
    a, b, h = r.randint(2, 10), r.randint(2, 10), r.randint(2, 12)
    return S(f"¿Cuál es el volumen de un prisma rectangular de ${a}\\times{b}\\times{h}$ cm?", f"${a * b * h}$ cm$^3$",
             [(f"${a + b + h}$ cm$^3$", "suma"), (f"${2 * (a * b + a * h + b * h)}$ cm$^3$", "calcula el área total"), (f"${a * b}$ cm$^3$", "calcula solo la base")], "Área basal por altura.", "B") if len({a * b * h, a + b + h, 2 * (a * b + a * h + b * h), a * b}) == 4 else None


def s5_altura(r):
    A, h = r.choice([12, 15, 20, 24, 30]), r.randint(2, 10)
    return S(f"Un prisma tiene volumen ${A * h}$ cm$^3$ y área basal ${A}$ cm$^2$. ¿Cuál es su altura?", f"${h}$ cm",
             [(f"${A * h * A}$ cm", "multiplica"), (f"${A * h - A}$ cm", "resta"), (f"${num(A / h) if A % h == 0 else A}$ cm", "divide al revés")], "$h=\\dfrac{V}{A_b}$.", "M") if len({h, A * h * A, A * h - A, A / h if A % h == 0 else A}) == 4 else None


def s7_compuesto(r):
    a, k = r.randint(2, 5), r.randint(2, 5)
    return S(f"Un cuerpo está formado por ${k}$ cubos de ${a}$ cm de arista. ¿Cuál es su volumen?", f"${k * a ** 3}$ cm$^3$",
             [(f"${k * a * a}$ cm$^3$", "usa el área de una cara"), (f"${a ** 3}$ cm$^3$", "cuenta un solo cubo"), (f"${(k * a) ** 3}$ cm$^3$", "eleva la arista total")], "Se suman los volúmenes.", "M") if len({k * a ** 3, k * a * a, a ** 3, (k * a) ** 3}) == 4 else None


PLANTILLAS = {1: {"sm": [s1_euler]}, 3: {"sm": [s3_conv]}, 5: {"sm": [s5_volumen, s5_altura]}, 7: {"sm": [s7_compuesto]}}
