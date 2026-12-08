"""Regla 30 · 7B-GEO-AREA (área y perímetro, 7° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from util import E, S, num


def s1_diag(r):
    n = r.randint(5, 12)
    nombres = {5: "pentágono", 6: "hexágono", 7: "heptágono", 8: "octágono", 9: "eneágono", 10: "decágono", 11: "endecágono", 12: "dodecágono"}
    d = n * (n - 3) // 2
    return S(f"¿Cuántas diagonales tiene un {nombres[n]}?", f"${d}$",
             [(f"${n * (n - 3)}$", "no divide por 2"), (f"${n}$", "cuenta los lados"), (f"${n - 3}$", "cuenta las de un vértice")], f"$\\dfrac{{{n}({n}-3)}}{{2}}$.", "M") if len({d, n * (n - 3), n, n - 3}) == 4 else None


def s1_angulos(r):
    n = r.randint(4, 10)
    return S(f"¿Cuánto suman los ángulos interiores de un polígono de ${n}$ lados?", f"${180 * (n - 2)}^\\circ$",
             [(f"${180 * n}^\\circ$", "no resta 2"), (f"$360^\\circ$" if n != 4 else "$720^\\circ$", "usa la suma de un cuadrilátero"), (f"${90 * n}^\\circ$", "usa 90° por vértice")], "$180^\\circ(n-2)$.", "M") if len({180 * (n - 2), 180 * n, 360 if n != 4 else 720, 90 * n}) == 4 else None


def s1_cuad(r):
    t = r.choice([("Tiene sus cuatro ángulos rectos y sus lados opuestos iguales, pero no todos iguales", "Rectángulo"), ("Tiene sus cuatro lados iguales y sus cuatro ángulos rectos", "Cuadrado"), ("Tiene sus cuatro lados iguales, pero sus ángulos no son rectos", "Rombo"), ("Tiene solo un par de lados paralelos", "Trapecio")])
    otros = [x for x in ["Rectángulo", "Cuadrado", "Rombo", "Trapecio", "Trapezoide"] if x != t[1]][:3]
    return S(f"¿Qué cuadrilátero cumple: «{t[0]}»?", t[1], [(o, e) for o, e in zip(otros, ["confunde las propiedades", "no revisa los ángulos", "no revisa los lados"])], "Se comparan lados y ángulos.", "B")


def s1_regular(r):
    n = r.choice([5, 6, 8, 10, 12])
    return S(f"¿Cuánto mide cada ángulo interior de un polígono regular de ${n}$ lados?", f"${num(180 * (n - 2) / n)}^\\circ$",
             [(f"${num(360 / n)}^\\circ$", "calcula el ángulo exterior"), (f"${180 * (n - 2)}^\\circ$", "no divide por el número de lados"), (f"${num(180 / n)}^\\circ$", "divide 180°")], f"$\\dfrac{{180^\\circ({n}-2)}}{{{n}}}$.", "A")


def s1_triangulos(r):
    n = r.randint(5, 10)
    return S(f"Desde un vértice de un polígono de ${n}$ lados, ¿en cuántos triángulos se puede dividir trazando diagonales?", f"${n - 2}$",
             [(f"${n - 3}$", "cuenta las diagonales"), (f"${n}$", "cuenta los lados"), (f"${n - 1}$", "resta uno")], "Se forman $n-2$ triángulos.", "M")


def s2_perimetro(r):
    a, b = r.randint(5, 20), r.randint(3, 15)
    return S(f"¿Cuál es el perímetro de un rectángulo de ${a}$ cm de largo y ${b}$ cm de ancho?", f"${2 * (a + b)}$ cm",
             [(f"${a + b}$ cm", "suma solo dos lados"), (f"${a * b}$ cm", "calcula el área"), (f"${2 * a + b}$ cm", "olvida un lado")], f"$2({a}+{b})$.", "B") if len({2 * (a + b), a + b, a * b, 2 * a + b}) == 4 else None


def s2_lado(r):
    p = r.choice([24, 36, 40, 48, 60]); n = r.choice([3, 4, 6])
    nom = {3: "triángulo equilátero", 4: "cuadrado", 6: "hexágono regular"}[n]
    return S(f"Un {nom} tiene perímetro ${p}$ cm. ¿Cuánto mide cada lado?", f"${num(p / n)}$ cm",
             [(f"${p * n}$ cm", "multiplica"), (f"${num(p / 2)}$ cm", "divide por 2"), (f"${p - n}$ cm", "resta")], f"${p}\\div{n}$.", "B") if p % n == 0 and len({p / n, p * n, p / 2, p - n}) == 4 else None


def s2_cerco(r):
    a, b, pt = r.randint(10, 30), r.randint(8, 20), r.choice([2, 3, 4])
    return S(f"Un terreno rectangular de ${a}\\times{b}$ m se cerca dejando un portón de ${pt}$ m. ¿Cuántos metros de cerco se necesitan?", f"${2 * (a + b) - pt}$ m",
             [(f"${2 * (a + b)}$ m", "olvida el portón"), (f"${a + b - pt}$ m", "suma solo dos lados"), (f"${2 * (a + b) + pt}$ m", "suma el portón")], "Perímetro menos el portón.", "M", "Modelar")


def s2_compuesto(r):
    a, b = r.randint(4, 10), r.randint(2, 6)
    return S(f"Se juntan dos cuadrados de lado ${a}$ cm por un lado completo. ¿Cuál es el perímetro de la figura?", f"${6 * a}$ cm",
             [(f"${8 * a}$ cm", "suma los perímetros sin restar el lado común"), (f"${4 * a}$ cm", "da el perímetro de un cuadrado"), (f"${2 * a * a}$ cm", "calcula el área")], "Se pierden los dos lados que quedan juntos.", "M") if b else None


def s3_conv(r):
    k = r.choice([("m$^2$", "cm$^2$", 10000), ("km$^2$", "m$^2$", 1000000), ("dm$^2$", "cm$^2$", 100)])
    v = r.choice([2, 3, 5, 7, 1.5])
    return S(f"¿A cuántos {k[1]} equivalen ${num(v)}$ {k[0]}?", f"${num(v * k[2])}$ {k[1]}",
             [(f"${num(v * k[2] ** 0.5)}$ {k[1]}", "usa el factor de las medidas lineales"), (f"${num(v / k[2])}$ {k[1]}", "divide"), (f"${num(v * k[2] * 10)}$ {k[1]}", "agrega un cero de más")], "En superficie, cada unidad es 100 veces la siguiente.", "M")


def s3_rect(r):
    a, b = r.randint(3, 15), r.randint(2, 12)
    return S(f"¿Cuál es el área de un rectángulo de ${a}$ m por ${b}$ m?", f"${a * b}$ m$^2$",
             [(f"${2 * (a + b)}$ m$^2$", "calcula el perímetro"), (f"${a + b}$ m$^2$", "suma"), (f"${a * b}$ m", "olvida la unidad cuadrada")], f"${a}\\cdot{b}$.", "B") if len({a * b, 2 * (a + b), a + b}) == 3 else None


def s3_triangulo(r):
    b, h = r.randint(4, 16), r.randint(3, 12)
    return S(f"¿Cuál es el área de un triángulo de base ${b}$ cm y altura ${h}$ cm?", f"${num(b * h / 2)}$ cm$^2$",
             [(f"${b * h}$ cm$^2$", "no divide por 2"), (f"${b + h}$ cm$^2$", "suma"), (f"${num(b * h / 4)}$ cm$^2$", "divide por 4")], "$\\dfrac{b\\cdot h}{2}$.", "B") if len({b * h / 2, b * h, b + h, b * h / 4}) == 4 else None


def s3_trapecio(r):
    a, b, h = r.randint(4, 12), r.randint(2, 10), r.randint(3, 8)
    if a == b:
        return None
    return S(f"¿Cuál es el área de un trapecio de bases ${a}$ cm y ${b}$ cm, y altura ${h}$ cm?", f"${num((a + b) * h / 2)}$ cm$^2$",
             [(f"${(a + b) * h}$ cm$^2$", "no divide por 2"), (f"${a * b * h}$ cm$^2$", "multiplica todo"), (f"${num(max(a, b) * h)}$ cm$^2$", "usa solo la base mayor")], "$\\dfrac{(B+b)h}{2}$.", "M")


def s3_rombo(r):
    d1, d2 = r.randint(4, 14), r.randint(4, 14)
    return S(f"¿Cuál es el área de un rombo de diagonales ${d1}$ cm y ${d2}$ cm?", f"${num(d1 * d2 / 2)}$ cm$^2$",
             [(f"${d1 * d2}$ cm$^2$", "no divide por 2"), (f"${2 * (d1 + d2)}$ cm$^2$", "suma"), (f"${num(d1 * d2 / 4)}$ cm$^2$", "divide por 4")], "$\\dfrac{D\\cdot d}{2}$.", "M") if len({d1 * d2 / 2, d1 * d2, 2 * (d1 + d2), d1 * d2 / 4}) == 4 else None


def e8_camino(r):
    a, b, c = r.randint(8, 20), r.randint(5, 15), r.choice([1, 2])
    return E("Calcula el área pedida restando áreas.", f"Un jardín rectangular de ${a}\\times{b}$ m está rodeado por un camino de ${c}$ m de ancho. ¿Cuál es el área del camino?",
             f"$({a + 2 * c})({b + 2 * c})-{a}\\cdot{b}=\\ro{{{(a + 2 * c) * (b + 2 * c) - a * b}}}$ m$^2$.", "A", "Modelar")


def e9_cuadrado(r):
    k = r.choice([2, 3, 4])
    return E("Explica qué ocurre con el perímetro y con el área del cuadrado.", f"El lado de un cuadrado se multiplica por ${k}$.",
             f"El perímetro se multiplica por ${k}$ y el área por ${k * k}$.", "M", "Argumentar")


def s9_mayor(r):
    p = r.choice([16, 20, 24, 28])
    rects = [(p // 2 - k, k) for k in (1, 2, p // 4)]
    return S(f"¿Cuál de estos rectángulos de perímetro ${p}$ cm tiene mayor área?", f"${p // 4}\\times{p // 4}$ cm",
             [(f"${p // 2 - 1}\\times1$ cm", "cree que el más largo tiene más área"), (f"${p // 2 - 2}\\times2$ cm", "no compara las áreas"), ("Todos tienen la misma área", "cree que igual perímetro da igual área")], "Con perímetro fijo, el cuadrado tiene la mayor área.", "M", "Argumentar") if rects else None


def s9_triplica(r):
    k = r.choice([2, 3, 5])
    return S(f"Si el lado de un cuadrado se multiplica por ${k}$, ¿qué pasa con su área?", f"Se multiplica por ${k * k}$",
             [(f"Se multiplica por ${k}$", "aplica el factor una sola vez"), (f"Se multiplica por ${2 * k}$", "duplica el factor"), ("No cambia", "no relaciona lado y área")], "El área depende del cuadrado del lado.", "M")


def s9_igual_area(r):
    a = r.choice([12, 16, 24, 36])
    divs = [(d, a // d) for d in range(1, a + 1) if a % d == 0 and d <= a // d]
    d1, d2 = divs[0], divs[-1]
    return S(f"Dos rectángulos tienen área ${a}$ cm$^2$: uno de ${d1[1]}\\times{d1[0]}$ y otro de ${d2[1]}\\times{d2[0]}$. ¿Qué se puede afirmar de sus perímetros?", f"El de ${d1[1]}\\times{d1[0]}$ tiene mayor perímetro",
             [("Tienen el mismo perímetro", "cree que igual área da igual perímetro"), (f"El de ${d2[1]}\\times{d2[0]}$ tiene mayor perímetro", "no calcula"), ("No se puede saber", "cree que falta información")], f"Perímetros: ${2 * sum(d1)}$ y ${2 * sum(d2)}$ cm.", "M", "Argumentar") if d1 != d2 else None


PLANTILLAS = {1: {"sm": [s1_diag, s1_angulos, s1_cuad, s1_regular, s1_triangulos]}, 2: {"sm": [s2_perimetro, s2_lado, s2_cerco, s2_compuesto]},
              3: {"sm": [s3_conv, s3_rect, s3_triangulo, s3_trapecio, s3_rombo]}, 8: {"ej": [e8_camino]}, 9: {"ej": [e9_cuadrado], "sm": [s9_mayor, s9_triplica, s9_igual_area]}}
