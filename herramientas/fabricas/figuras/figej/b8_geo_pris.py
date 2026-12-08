"""8B-GEO-PRIS · Prismas y cilindros: ejercicios con figura sobre volumen, unidades y problemas (π ≈ 3,14)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from comun import NOMBRES, enun, plantilla, ro, sol
from geo_comun import n, tz
from geo_dibujo import KX, KY, bloque, cilindro, cubo_macizo


def D(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


def cotas_bloque(x0, y0, l, p, h, tl, tp, th, k=1.0):
    return [f"\\node[below] at ({n(x0 + l / 2)},{n(y0)}) {{{tl}}};", f"\\node[left] at ({n(x0)},{n(y0 + h / 2)}) {{{th}}};",
            f"\\node[below right] at ({n(x0 + l + KX * p / 2)},{n(y0 + KY * p / 2)}) {{{tp}}};"]


# ================================================================== 03 · Volumen y unidades de volumen
@plantilla("Contar cubos de un prisma", "Calcula el volumen contando los cubos de $1\\text{ cm}^3$.", habilidad="Representar")
def v03_cubos(r, F, dif):
    l, p, h = r.randint(2, 4), r.randint(2, 3), r.randint(2, 3)
    a = 0.6
    s = []
    for z in range(h):
        for y in reversed(range(p)):
            for x in range(l):
                s.append(cubo_macizo(a * x + KX * a * y, a * z + KY * a * y, a))
    m = F(tz(s))
    return {"enunciado": enun("El prisma está formado por cubos de $1$ cm de arista, sin huecos.", m, ["¿Cuántos cubos hay en la capa de abajo?", "¿Cuál es el volumen del prisma?"]),
            "solucion": sol(f"${l}\\cdot{p}={ro(l * p)}$", f"${l * p}\\cdot{h}={ro(f'{l * p * h}\\text{{ cm}}^3')}$"), "dificultad": "B"}


@plantilla("Volumen en litros", "Calcula el volumen del recipiente y exprésalo en litros.", habilidad="Resolver problemas")
def v03_litros(r, F, dif):
    l, p, h = r.choice([20, 30, 40, 50]), r.choice([20, 25, 30]), r.choice([10, 20, 30, 40])
    k = 3.0 / max(l, h + p)
    s = [bloque(0, 0, k * l, k * p, k * h)] + cotas_bloque(0, 0, k * l, k * p, k * h, f"${l}$ cm", f"${p}$ cm", f"${h}$ cm")
    m = F(tz(s))
    V = l * p * h
    return {"enunciado": enun("Calcula la capacidad del recipiente.", m, ["¿Cuál es su volumen en cm³?", "¿Cuántos litros caben? ($1\\text{ L}=1000\\text{ cm}^3$)"]),
            "solucion": sol(f"${l}\\cdot{p}\\cdot{h}={ro(f'{V}\\text{{ cm}}^3')}$", f"${ro(D(V / 1000) + '\\text{ L}')}$"), "dificultad": "B" if dif == "B" else "M"}


# ================================================================== 08 · Problemas
@plantilla("Llenar una piscina", "Calcula el volumen de agua y el tiempo de llenado.", actividad="problema_rutinario", habilidad="Resolver problemas")
def v08_piscina(r, F, dif):
    l, p, h = r.choice([8, 10, 12]), r.choice([4, 5, 6]), r.choice([1, 2])
    q = r.choice([100, 200, 250, 500])
    k = 3.2 / l
    s = [bloque(0, 0, k * l, k * p, k * h * 1.6, relleno="azul!15")] + cotas_bloque(0, 0, k * l, k * p, k * h * 1.6, f"${l}$ m", f"${p}$ m", f"${h}$ m")
    m = F(tz(s))
    V = l * p * h
    return {"enunciado": enun(f"Una piscina se llena con una bomba que entrega ${q}$ litros por minuto.", m, ["¿Cuántos litros caben? ($1\\text{ m}^3=1000\\text{ L}$)", "¿Cuántas horas tarda en llenarse?"]),
            "solucion": sol(f"${V}\\text{{ m}}^3={ro(f'{V * 1000}\\text{{ L}}')}$", f"${V * 1000}:{q}={V * 1000 // q}$ min $\\approx{ro(D(V * 1000 / q / 60))}$ h"), "dificultad": "M"}


@plantilla("¿Cilindro o prisma?", "Compara los volúmenes de los dos envases.", actividad="problema_rutinario", habilidad="Argumentar")
def v08_envases(r, F, dif):
    d, h = r.choice([8, 10]), r.choice([12, 15])
    a = r.choice([7, 8, 9])
    k = 0.18
    s = [cilindro(0, 0, k * d / 2, k * h), f"\\draw[<->] ({n(-k * d / 2)},{n(-0.45)}) -- ({n(k * d / 2)},{n(-0.45)}) node[midway, below] {{${d}$ cm}};",
         f"\\node[left] at ({n(-k * d / 2)},{n(k * h / 2)}) {{${h}$ cm}};", bloque(2.2, 0, k * a, k * a, k * h)] + cotas_bloque(2.2, 0, k * a, k * a, k * h, f"${a}$ cm", f"${a}$ cm", "")
    m = F(tz(s))
    vc = 3.14 * (d / 2) ** 2 * h
    vp = a * a * h
    return {"enunciado": enun("Dos envases tienen la misma altura. ¿Cuál tiene mayor capacidad? Usa $\\pi\\approx3{,}14$.", m),
            "solucion": f"Cilindro: $3{{,}}14\\cdot{D(d / 2)}^2\\cdot{h}\\approx{D(vc)}\\text{{ cm}}^3$; prisma: ${a}^2\\cdot{h}={vp}\\text{{ cm}}^3$. Mayor: {ro('el cilindro' if vc > vp else 'el prisma')}.",
            "dificultad": "M"}


@plantilla("Carpa con forma de prisma triangular", "Calcula el volumen y la tela de la carpa.", actividad="problema_rutinario", habilidad="Resolver problemas")
def v08_carpa(r, F, dif):
    b, hh, L = r.choice([(2, 1.5, 3), (3, 2, 4), (4, 1.5, 5), (1.6, 0.6, 2)])
    lat = (hh ** 2 + (b / 2) ** 2) ** 0.5
    if abs(lat * 10 - round(lat * 10)) > 1e-9:
        return None
    k = 0.8
    A, B, C = (0, 0), (k * b, 0), (k * b / 2, k * hh)
    dx, dy = KX * k * L, KY * k * L
    s = [f"\\draw[fill=naranjo!25] (0,0) -- ({n(B[0])},0) -- ({n(C[0])},{n(C[1])}) -- cycle;",
         f"\\draw ({n(B[0])},0) -- ({n(B[0] + dx)},{n(dy)}) -- ({n(C[0] + dx)},{n(C[1] + dy)}) -- ({n(C[0])},{n(C[1])});",
         f"\\draw[oculta] (0,0) -- ({n(dx)},{n(dy)}) -- ({n(B[0] + dx)},{n(dy)}) ({n(dx)},{n(dy)}) -- ({n(C[0] + dx)},{n(C[1] + dy)});",
         f"\\draw[dashed, thin] ({n(C[0])},0) -- ({n(C[0])},{n(C[1])}) node[midway, right, font=\\small] {{${D(hh)}$ m}};",
         f"\\node[below] at ({n(B[0] / 2)},0) {{${D(b)}$ m}};", f"\\node[below right] at ({n(B[0] + dx / 2)},{n(dy / 2)}) {{${D(L)}$ m}};",
         f"\\node[above left] at ({n(C[0] / 2)},{n(C[1] / 2)}) {{${D(lat)}$ m}};"]
    m = F(tz(s))
    V = b * hh / 2 * L
    tela = 2 * lat * L + 2 * (b * hh / 2)
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"La carpa de {nom} tiene forma de prisma de base triangular (sin piso).", m, ["¿Qué volumen de aire contiene?", "¿Cuánta tela se necesita para los dos techos y las dos caras triangulares?"]),
            "solucion": sol(f"$\\dfrac{{{D(b)}\\cdot{D(hh)}}}{{2}}\\cdot{D(L)}={ro(D(V) + '\\text{ m}^3')}$", f"$2\\cdot{D(lat)}\\cdot{D(L)}+2\\cdot{D(b * hh / 2)}={ro(D(tela) + '\\text{ m}^2')}$"),
            "dificultad": "A"}


PLANTILLAS = {
    "03": [v03_cubos, v03_litros],
    "08": [v08_piscina, v08_envases, v08_carpa],
}
