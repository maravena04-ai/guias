"""7B-GEO-CIRC · Círculo y circunferencia: ejercicios con figura sobre longitud, área y problemas (π ≈ 3,14)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from comun import NOMBRES, enun, plantilla, ro, sol
from geo_comun import n, tz


def D(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


# ================================================================== 03 · Longitud de la circunferencia
@plantilla("Vuelta de una rueda", "Calcula la longitud de la circunferencia con $\\pi\\approx3{,}14$.", habilidad="Resolver problemas")
def c03_rueda(r, F, dif):
    d = r.choice([40, 50, 60, 70])
    v = r.choice([10, 20, 50, 100])
    s = [f"\\draw[thick] (0,0) circle (1);", "\\draw[thick] (0,0) circle (0.15);", "\\draw[<->] (-1,0) -- (1,0) node[midway, above] {$" + str(d) + "$ cm};",
         "\\draw[gray, dashed] (-1.8,-1) -- (2.8,-1);"]
    m = F(tz(s))
    L = 3.14 * d
    return {"enunciado": enun(f"La rueda tiene ${d}$ cm de diámetro.", m, ["¿Cuánto avanza en una vuelta?", f"¿Cuántos metros avanza en ${v}$ vueltas?"]),
            "solucion": sol(f"$3{{,}}14\\cdot{d}={ro(D(L) + '\\text{ cm}')}$", f"${D(L)}\\cdot{v}={D(L * v)}$ cm $={ro(D(L * v / 100) + '\\text{ m}')}$"), "dificultad": "M"}


# ================================================================== 04 · Área del círculo
@plantilla("Área sombreada en un cuadrado", "Calcula el área sombreada restando áreas, con $\\pi\\approx3{,}14$.", habilidad="Resolver problemas")
def c04_cuadrado(r, F, dif):
    a = r.choice([4, 6, 8, 10])
    s = ["\\fill[naranjo!45] (-1.2,-1.2) rectangle (1.2,1.2);", "\\draw[pattern=north east lines] (-1.2,-1.2) rectangle (1.2,1.2);",
         "\\draw[fill=white] (0,0) circle (1.2);", "\\draw (-1.2,-1.2) rectangle (1.2,1.2);", f"\\node[below] at (0,-1.2) {{${a}$ cm}};"]
    m = F(tz(s))
    rr = a / 2
    return {"enunciado": enun("El círculo toca los cuatro lados del cuadrado. Calcula el área de la zona rayada.", m),
            "solucion": f"${a}^2-3{{,}}14\\cdot{D(rr)}^2={a * a}-{D(3.14 * rr * rr)}={ro(D(a * a - 3.14 * rr * rr) + '\\text{ cm}^2')}$", "dificultad": "M"}


# ================================================================== 08 · Problemas
@plantilla("Pista de atletismo", "Calcula el perímetro de la figura formada por un rectángulo y dos semicírculos.", actividad="problema_rutinario", habilidad="Resolver problemas")
def c08_pista(r, F, dif):
    L, d = r.choice([80, 100, 120]), r.choice([40, 50, 60, 70])
    k = 3.6 / (L + d)
    rr = k * d / 2
    s = [f"\\draw[fig] ({n(-k * L / 2)},{n(-rr)}) -- ({n(k * L / 2)},{n(-rr)}) arc[start angle=-90, end angle=90, radius={n(rr)}] -- ({n(-k * L / 2)},{n(rr)}) arc[start angle=90, end angle=270, radius={n(rr)}] -- cycle;",
         f"\\draw[gray, dashed] ({n(-k * L / 2)},{n(-rr)}) -- ({n(-k * L / 2)},{n(rr)}) ({n(k * L / 2)},{n(-rr)}) -- ({n(k * L / 2)},{n(rr)});",
         f"\\node[below] at (0,{n(-rr)}) {{${L}$ m}};", f"\\draw[<->] ({n(k * L / 2)},{n(-rr)}) -- ({n(k * L / 2)},{n(rr)}) node[midway, left] {{${d}$ m}};"]
    m = F(tz(s))
    per = 2 * L + 3.14 * d
    return {"enunciado": enun("La pista está formada por dos tramos rectos y dos semicircunferencias.", m, ["¿Cuánto mide una vuelta a la pista?", "¿Cuántas vueltas completas se dan en $2$ km?"]),
            "solucion": sol(f"$2\\cdot{L}+3{{,}}14\\cdot{d}={ro(D(per) + '\\text{ m}')}$", f"$2000:{D(per)}\\approx{D(2000 / per)}$: ${ro(int(2000 // per))}$ vueltas"), "dificultad": "M"}


@plantilla("Pizzas: ¿cuál conviene?", "Compara las áreas de las pizzas y su precio por centímetro cuadrado.", actividad="problema_rutinario", habilidad="Argumentar")
def c08_pizza(r, F, dif):
    d1, d2 = r.choice([(20, 30), (24, 36), (30, 40)])
    p1 = r.choice([4000, 5000, 6000])
    p2 = r.choice([8000, 9000, 10000, 12000])
    s = [f"\\draw[fill=naranjo!30] (0,0) circle ({n(d1 / 30)}); \\node at (0,0) {{${d1}$ cm}};", f"\\draw[fill=naranjo!30] ({n(d1 / 30 + d2 / 30 + 0.5)},0) circle ({n(d2 / 30)});",
         f"\\node at ({n(d1 / 30 + d2 / 30 + 0.5)},0) {{${d2}$ cm}};",
         f"\\node[below] at (0,{n(-d1 / 30)}) {{\\${p1}}};", f"\\node[below] at ({n(d1 / 30 + d2 / 30 + 0.5)},{n(-d2 / 30)}) {{\\${p2}}};"]
    m = F(tz(s))
    a1, a2 = 3.14 * (d1 / 2) ** 2, 3.14 * (d2 / 2) ** 2
    return {"enunciado": enun("Las pizzas están dibujadas con su diámetro y su precio. ¿Cuál conviene más? Calcula el precio por cm².", m),
            "solucion": f"Áreas: ${D(a1)}$ y ${D(a2)}$ cm². Precio por cm²: ${D(p1 / a1)}$ y ${D(p2 / a2)}$ pesos. Conviene la {ro('pequeña' if p1 / a1 < p2 / a2 else 'grande')}.",
            "dificultad": "A"}


@plantilla("Cerca de un jardín circular", "Calcula el radio, la cerca y el área del jardín.", actividad="problema_rutinario", habilidad="Resolver problemas")
def c08_jardin(r, F, dif):
    rr = r.choice([2, 3, 4, 5, 6])
    precio = r.choice([1500, 2000, 2500])
    s = ["\\draw[fill=verde!20] (0,0) circle (1.2);", "\\fill (0,0) circle (1.3pt);", f"\\draw (0,0) -- (1.2,0) node[midway, above] {{${rr}$ m}};"]
    m = F(tz(s))
    L = 2 * 3.14 * rr
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} cercará su jardín circular. La cerca cuesta \\${precio} el metro.", m, ["¿Cuántos metros de cerca necesita?", "¿Cuánto gastará?", "¿Cuál es el área del jardín?"]),
            "solucion": sol(f"$2\\cdot3{{,}}14\\cdot{rr}={ro(D(L))}$ m", f"${ro('\\$' + str(round(L * precio)))}$", f"$3{{,}}14\\cdot{rr}^2={ro(D(3.14 * rr * rr) + '\\text{ m}^2')}$"),
            "dificultad": "M"}


PLANTILLAS = {
    "03": [c03_rueda],
    "04": [c04_cuadrado],
    "08": [c08_pista, c08_pizza, c08_jardin],
}
