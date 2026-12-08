"""7B-GEO-CART · Plano cartesiano: ejercicios con figura sobre pares ordenados, cuadrantes y componentes de vectores."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from comun import enun, plano, plantilla, ro, sol

LETRAS = "ABCDEFGH"


def pts_distintos(r, k, lim=5, evitar_ejes=True):
    out = set()
    while len(out) < k:
        x, y = r.randint(-lim, lim), r.randint(-lim, lim)
        if evitar_ejes and (x == 0 or y == 0):
            continue
        out.add((x, y))
    return list(out)


def par(p):
    return f"({p[0]},{p[1]})"


# ================================================================== 01 · Pares ordenados
@plantilla("Escribir las coordenadas", "Escribe el par ordenado de cada punto del plano.", habilidad="Representar")
def c01_leer(r, F, dif):
    ps = pts_distintos(r, 4, evitar_ejes=False)
    p = plano((-6, 6), (-6, 6))
    for (x, y), l in zip(ps, LETRAS):
        p.punto(x, y, f"${l}$")
    m = F(p.figura())
    return {"enunciado": enun("Escribe las coordenadas de los puntos.", m),
            "solucion": ", ".join(f"${l}{ro(par(q))}$" for q, l in zip(ps, LETRAS)), "dificultad": "B"}


@plantilla("Completar el rectángulo", "Encuentra el vértice que falta para formar el rectángulo.", actividad="numero_que_falta", habilidad="Resolver problemas")
def c01_rectangulo(r, F, dif):
    x1, x2 = sorted(r.sample(range(-5, 6), 2))
    y1, y2 = sorted(r.sample(range(-5, 6), 2))
    if x2 - x1 < 2 or y2 - y1 < 2:
        return None
    V = [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]
    falta = r.randrange(4)
    p = plano((-6, 6), (-6, 6))
    for i, (v, l) in enumerate(zip(V, "ABCD")):
        if i != falta:
            p.punto(*v, f"${l}$")
    for i in range(4):
        if falta not in (i, (i + 1) % 4):
            p.segmento(V[i], V[(i + 1) % 4], "azul, thick")
    m = F(p.figura())
    l = "ABCD"[falta]
    return {"enunciado": enun(f"$ABCD$ es un rectángulo con lados paralelos a los ejes. ¿Cuáles son las coordenadas de ${l}$?", m),
            "solucion": f"${l}{ro(par(V[falta]))}$", "dificultad": "B" if dif == "B" else "M"}


# ================================================================== 02 · Cuadrantes y ejes
@plantilla("¿En qué cuadrante está?", "Indica el cuadrante o el eje en que está cada punto.", habilidad="Representar")
def c02_cuadrante(r, F, dif):
    ps = pts_distintos(r, 4)
    ps[r.randrange(4)] = r.choice([(0, r.choice([-4, -3, 3, 4])), (r.choice([-4, -3, 3, 4]), 0)])
    p = plano((-6, 6), (-6, 6))
    for (x, y), l in zip(ps, LETRAS):
        p.punto(x, y, f"${l}$")
    m = F(p.figura())

    def cuad(q):
        x, y = q
        if x == 0:
            return "eje $y$"
        if y == 0:
            return "eje $x$"
        return {(1, 1): "I", (-1, 1): "II", (-1, -1): "III", (1, -1): "IV"}[(1 if x > 0 else -1, 1 if y > 0 else -1)] + " cuadrante"
    return {"enunciado": enun("¿En qué cuadrante o eje está cada punto?", m), "solucion": ", ".join(f"${l}$: {ro(cuad(q))}" for q, l in zip(ps, LETRAS)), "dificultad": "B"}


@plantilla("Puntos simétricos respecto de los ejes", "Escribe las coordenadas de los puntos simétricos y ubícalos en el plano.", habilidad="Representar")
def c02_simetrico(r, F, dif):
    x, y = pts_distintos(r, 1, lim=4)[0]
    p = plano((-6, 6), (-6, 6))
    p.punto(x, y, "$P$")
    m = F(p.figura())
    return {"enunciado": enun("Observa el punto $P$.", m, ["Escribe el simétrico de $P$ respecto del eje $x$.", "Escribe el simétrico respecto del eje $y$.",
            "¿En qué cuadrante queda el simétrico respecto del origen?"]),
            "solucion": sol(f"${ro(par((x, -y)))}$", f"${ro(par((-x, y)))}$", ro({(1, 1): "III", (-1, 1): "IV", (-1, -1): "I", (1, -1): "II"}[(1 if x > 0 else -1, 1 if y > 0 else -1)])),
            "dificultad": "M"}


# ================================================================== 04 · Vectores en el plano: componentes
@plantilla("Componentes de vectores dibujados", "Escribe las componentes de cada vector contando cuadritos.", habilidad="Representar")
def c04_comp(r, F, dif):
    p = plano((-6, 6), (-6, 6))
    vs = []
    for l, est in zip(["\\vec u", "\\vec v", "\\vec w"], ["-{Latex[length=2mm]}, azul, line width=1.1pt", "-{Latex[length=2mm]}, rojo, line width=1.1pt, dashed",
                                                            "-{Latex[length=2mm]}, verde!60!black, line width=1.1pt, densely dotted"]):
        for _ in range(100):
            a, b = r.randint(-5, 3), r.randint(-5, 3)
            dx, dy = r.randint(-4, 4), r.randint(-4, 4)
            if (dx or dy) and -5 <= a + dx <= 5 and -5 <= b + dy <= 5:
                break
        p.segmento((a, b), (a + dx, b + dy), est)
        p.extra.append(f"\\node[fill=white, inner sep=1pt, font=\\small] at {p.P(a + dx / 2 + 0.35, b + dy / 2 + 0.35)} {{${l}$}};")
        vs.append((l, dx, dy))
    m = F(p.figura())
    return {"enunciado": enun("Escribe las componentes de los vectores $\\vec u$ (continuo), $\\vec v$ (segmentado) y $\\vec w$ (punteado).", m),
            "solucion": ", ".join(f"${l}={ro(f'({dx},{dy})')}$" for l, dx, dy in vs), "dificultad": "M"}


PLANTILLAS = {
    "01": [c01_leer, c01_rectangulo],
    "02": [c02_cuadrante, c02_simetrico],
    "04": [c04_comp],
}
