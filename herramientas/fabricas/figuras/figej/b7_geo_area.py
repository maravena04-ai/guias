"""7B-GEO-AREA · Área y perímetro: ejercicios con figura sobre la relación área-perímetro y problemas."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from comun import NOMBRES, enun, plantilla, ro, sol
from geo_comun import celdas, cuadricula, n, rect_cotas, tz

FIGS = [  # figuras de cuadraditos con la misma área y distinto perímetro
    [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0)],
    [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)],
    [(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (3, 1)],
    [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)],
    [(0, 0), (1, 0), (2, 0), (1, 1), (1, 2), (1, 3)],
]


def perim(cs):
    S = set(cs)
    return sum(1 for c, f in cs for dc, df in ((1, 0), (-1, 0), (0, 1), (0, -1)) if (c + dc, f + df) not in S)


# ================================================================== 09 · Relación entre área y perímetro
@plantilla("Mismo perímetro, distinta área", "Calcula el perímetro y el área de cada rectángulo y compara.", habilidad="Argumentar")
def a09_perimetro(r, F, dif):
    P = r.choice([12, 14, 16, 18])
    pares = [(a, P // 2 - a) for a in range(1, P // 4 + 1)]
    (a1, b1), (a2, b2) = r.sample(pares, 2)
    s = [cuadricula(b1 + b2 + 3, max(a1, a2) + 1)] + rect_cotas(0, 0, 0.5 * b1, 0.5 * a1, f"{b1}", f"{a1}") + rect_cotas(0.5 * b1 + 1.5, 0, 0.5 * b2, 0.5 * a2, f"{b2}", f"{a2}", estilo="fig, pattern=north east lines")
    m = F(tz(s))
    return {"enunciado": enun("Cada cuadradito mide $1$ cm de lado.", m, ["Calcula el perímetro de cada rectángulo.", "Calcula sus áreas.",
            "¿Tener el mismo perímetro significa tener la misma área?"]),
            "solucion": sol(f"ambos ${ro(f'{P}\\text{{ cm}}')}$", f"${ro(f'{a1 * b1}\\text{{ cm}}^2')}$ y ${ro(f'{a2 * b2}\\text{{ cm}}^2')}$", ro("no")), "dificultad": "B"}


@plantilla("Misma área, distinto perímetro", "Compara el área y el perímetro de las figuras de cuadraditos.", habilidad="Argumentar")
def a09_area(r, F, dif):
    f1, f2 = r.sample(FIGS, 2)
    if perim(f1) == perim(f2):
        return None
    w1 = max(c for c, _ in f1) + 1
    s = [cuadricula(14, 5)] + celdas(f1) + celdas(f2, x0=0.5 * (w1 + 2), estilo="fig, pattern=north east lines")
    s += [f"\\node[font=\\bfseries] at (0.3,2.3) {{I}};", f"\\node[font=\\bfseries] at ({n(0.5 * (w1 + 2) + 0.3)},2.3) {{II}};"]
    m = F(tz(s))
    return {"enunciado": enun("Cada cuadradito tiene $1$ cm de lado.", m, ["¿Qué área tiene cada figura?", "¿Qué perímetro tiene cada una?", "¿Cuál necesita más borde?"]),
            "solucion": sol(f"ambas ${ro('6\\text{ cm}^2')}$", f"I: ${ro(f'{perim(f1)}\\text{{ cm}}')}$; II: ${ro(f'{perim(f2)}\\text{{ cm}}')}$", ro("I" if perim(f1) > perim(f2) else "II")),
            "dificultad": "B"}


@plantilla("Duplicar los lados", "Compara el perímetro y el área al duplicar los lados del rectángulo.", habilidad="Argumentar")
def a09_duplicar(r, F, dif):
    a, b = r.randint(2, 4), r.randint(1, 3)
    k = r.choice([2, 3])
    s = rect_cotas(0, 0, 0.5 * a, 0.5 * b, f"{a}\\text{{ cm}}", f"{b}\\text{{ cm}}") + rect_cotas(0.5 * a + 1.6, 0, 0.5 * k * a, 0.5 * k * b, f"{k * a}\\text{{ cm}}", f"{k * b}\\text{{ cm}}", estilo="fig, pattern=north east lines")
    m = F(tz(s))
    return {"enunciado": enun(f"El rectángulo grande tiene los lados ${k}$ veces más largos que el pequeño.", m, ["¿Cuántas veces mayor es su perímetro?", "¿Cuántas veces mayor es su área?"]),
            "solucion": sol(f"${2 * (a + b)}$ cm y ${2 * k * (a + b)}$ cm: ${ro(k)}$ veces", f"${a * b}$ cm² y ${k * k * a * b}$ cm²: ${ro(k * k)}$ veces"), "dificultad": "M"}


# ================================================================== 10 · Problemas
@plantilla("Terreno en forma de L", "Calcula el área y el perímetro del terreno descomponiéndolo en rectángulos.", actividad="problema_rutinario", habilidad="Resolver problemas")
def a10_terreno(r, F, dif):
    A, B = r.choice([8, 10, 12]), r.choice([6, 8, 10])
    a, b = r.randint(3, A - 3), r.randint(2, B - 2)
    k = 0.3
    pts = [(0, 0), (A, 0), (A, b), (a, b), (a, B), (0, B)]
    s = ["\\draw[fig] " + " -- ".join(f"({n(k * x)},{n(k * y)})" for x, y in pts) + " -- cycle;",
         f"\\node[below] at ({n(k * A / 2)},0) {{${A}$ m}};", f"\\node[right] at ({n(k * A)},{n(k * b / 2)}) {{${b}$ m}};",
         f"\\node[above] at ({n(k * a / 2)},{n(k * B)}) {{${a}$ m}};", f"\\node[left] at (0,{n(k * B / 2)}) {{${B}$ m}};"]
    m = F(tz(s))
    area = A * b + a * (B - b)
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} quiere sembrar pasto en el terreno y cercarlo.", m, ["¿Cuántos metros cuadrados de pasto necesita?", "¿Cuántos metros de cerca?"]),
            "solucion": sol(f"${A}\\cdot{b}+{a}\\cdot{B - b}={ro(f'{area}\\text{{ m}}^2')}$", f"$2\\cdot({A}+{B})={ro(f'{2 * (A + B)}\\text{{ m}}')}$"), "dificultad": "M"}


@plantilla("Camino alrededor del jardín", "Calcula el área del camino como diferencia de áreas.", actividad="problema_rutinario", habilidad="Resolver problemas")
def a10_camino(r, F, dif):
    a, b, c = r.choice([6, 8, 10]), r.choice([4, 5, 6]), r.choice([1, 2])
    k = 0.32
    s = [f"\\draw[fig, pattern=north east lines] (0,0) rectangle ({n(k * (a + 2 * c))},{n(k * (b + 2 * c))});",
         f"\\draw[fill=white] ({n(k * c)},{n(k * c)}) rectangle ({n(k * (a + c))},{n(k * (b + c))});",
         f"\\node at ({n(k * (a / 2 + c))},{n(k * (b / 2 + c))}) {{Jardín}};",
         f"\\node[above, font=\\small] at ({n(k * (a / 2 + c))},{n(k * (b + c))}) {{${a}$ m}};", f"\\node[right, font=\\small] at ({n(k * (a + c))},{n(k * (b / 2 + c))}) {{${b}$ m}};",
         f"\\draw[<->, thin] ({n(k * (a + c))},{n(k * 0.0)}) -- ({n(k * (a + 2 * c))},{n(k * 0.0)}) node[midway, below, font=\\small] {{${c}$ m}};"]
    m = F(tz(s))
    return {"enunciado": enun(f"Alrededor de un jardín de ${a}$ m por ${b}$ m hay un camino (rayado) de ${c}$ m de ancho. ¿Cuál es el área del camino?", m),
            "solucion": f"${a + 2 * c}\\cdot{b + 2 * c}-{a}\\cdot{b}={ro(f'{(a + 2 * c) * (b + 2 * c) - a * b}\\text{{ m}}^2')}$", "dificultad": "M"}


@plantilla("Baldosas para el piso", "Calcula cuántas baldosas se necesitan para cubrir el piso.", actividad="problema_rutinario", habilidad="Resolver problemas")
def a10_baldosas(r, F, dif):
    L = r.choice([30, 40, 50])
    a, b = r.choice([3, 4, 5, 6]), r.choice([2, 3, 4])
    na, nb = a * 100 // L, b * 100 // L
    if a * 100 % L or b * 100 % L or na > 20 or nb > 14:
        return None
    k = 4.5 / max(na, nb)
    s = [f"\\draw[fig] (0,0) rectangle ({n(k * na)},{n(k * nb)});", f"\\draw[gray!60, very thin] (0,0) grid[step={n(k)}] ({n(k * 2)},{n(k * nb)});",
         f"\\draw[gray!60, very thin] (0,0) grid[step={n(k)}] ({n(k * na)},{n(k)});",
         f"\\node[below] at ({n(k * na / 2)},0) {{${a}$ m}};", f"\\node[right] at ({n(k * na)},{n(k * nb / 2)}) {{${b}$ m}};"]
    m = F(tz(s))
    return {"enunciado": enun(f"Se cubrirá el piso con baldosas cuadradas de ${L}$ cm de lado (ya se dibujaron algunas filas).", m, ["¿Cuántas baldosas caben a lo largo y a lo ancho?", "¿Cuántas baldosas se necesitan?"]),
            "solucion": sol(f"${ro(na)}$ y ${ro(nb)}$", f"${na}\\cdot{nb}={ro(na * nb)}$"), "dificultad": "M"}


PLANTILLAS = {
    "09": [a09_perimetro, a09_area, a09_duplicar],
    "10": [a10_terreno, a10_camino, a10_baldosas],
}
