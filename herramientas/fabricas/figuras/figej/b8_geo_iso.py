"""8B-GEO-ISO · Isometrías: ejercicios con figura sobre traslaciones, composición de isometrías y problemas."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math

from comun import NOMBRES, enun, plantilla, ro, sol
from geo_comun import n, pt, tz
from geo_dibujo import cuadricula

FORMAS = [[(0, 0), (2, 0), (0, 3)], [(0, 0), (3, 0), (3, 1), (1, 2)], [(0, 0), (2, 0), (2, 1), (1, 1), (1, 2), (0, 2)], [(0, 0), (3, 0), (1, 2)]]


def poli(ps, estilo="fig", nombres=None):
    s = [f"\\draw[{estilo}] " + " -- ".join(pt(p) for p in ps) + " -- cycle;"]
    if nombres:
        cx = sum(p[0] for p in ps) / len(ps)
        cy = sum(p[1] for p in ps) / len(ps)
        for p, l in zip(ps, nombres):
            dx, dy = p[0] - cx, p[1] - cy
            L = math.hypot(dx, dy) or 1
            s.append(f"\\node[font=\\scriptsize] at ({n(p[0] + 0.45 * dx / L)},{n(p[1] + 0.45 * dy / L)}) {{${l}$}};")
    return s


def forma(r, x0, y0):
    return [(x0 + x, y0 + y) for x, y in r.choice(FORMAS)]


def par(p):
    return f"({p[0]},{p[1]})"


# ================================================================== 02 · Vectores y traslación
@plantilla("Trasladar según el vector", "Traslada la figura según el vector y escribe las coordenadas de la imagen.", habilidad="Representar")
def i02_trasl(r, F, dif):
    ps = forma(r, r.randint(-4, -2), r.randint(-3, 0))
    v = (r.randint(2, 5), r.choice([-3, -2, 2, 3]))
    if any(not (-5 <= x + v[0] <= 5 and -5 <= y + v[1] <= 5) for x, y in ps):
        return None
    noms = "ABCDEF"[:len(ps)]
    s = [cuadricula([], 5, numeros=True)] + poli(ps, nombres=noms) + [f"\\draw[vec] (-4,4) -- ({-4 + v[0]},{4 + v[1]}) node[midway, above, font=\\small] {{$\\vec v$}};"]
    m = F(tz(s, 0.42))
    return {"enunciado": enun("Traslada el polígono según el vector $\\vec v$.", m, ["¿Cuáles son las componentes de $\\vec v$?", "Escribe las coordenadas de los vértices de la imagen."]),
            "solucion": sol(f"${ro(par(v))}$", ", ".join(f"${l}'{ro(par((x + v[0], y + v[1])))}$" for (x, y), l in zip(ps, noms))), "dificultad": "M"}


# ================================================================== 06 · Composición de isometrías
@plantilla("Dos reflexiones con ejes paralelos", "Refleja dos veces y describe la isometría que equivale a la composición.", habilidad="Argumentar")
def i06_paralelos(r, F, dif):
    a = r.choice([-2, -1, 0])
    b = a + r.choice([2, 3])
    ps = forma(r, a - 3, r.randint(-2, 1))
    if min(x for x, _ in ps) < -5:
        return None
    s = [cuadricula([], 5, numeros=True)] + poli(ps, nombres="ABCDEF"[:len(ps)]) + [f"\\draw[aux, thick] ({a},-5.3) -- ({a},5.3) node[above, font=\\small] {{$L_1$}};",
                                                                                  f"\\draw[aux, thick] ({b},-5.3) -- ({b},5.3) node[above, font=\\small] {{$L_2$}};"]
    m = F(tz(s, 0.42))
    x0, y0 = ps[0]
    x1 = 2 * a - x0
    x2 = 2 * b - x1
    return {"enunciado": enun(f"Se refleja la figura respecto de $L_1$ ($x={a}$) y luego la imagen respecto de $L_2$ ($x={b}$).", m,
            ["¿Dónde queda $A$ después de las dos reflexiones?", "¿Qué única isometría produce el mismo resultado?"]),
            "solucion": sol(f"$A{par((x0, y0))}\\to{par((x1, y0))}\\to{ro(par((x2, y0)))}$", f"una {ro(f'traslación de vector ({2 * (b - a)},0)')}, el doble de la distancia entre los ejes"),
            "dificultad": "A"}


@plantilla("Rotación y luego reflexión", "Aplica las dos isometrías en orden y escribe las coordenadas finales.", habilidad="Resolver problemas")
def i06_rot_ref(r, F, dif):
    ps = forma(r, r.randint(1, 2), r.randint(1, 2))
    if any(x > 5 or y > 5 for x, y in ps):
        return None
    eje = r.choice(["x", "y"])
    s = [cuadricula([], 5, numeros=True)] + poli(ps, nombres="ABCDEF"[:len(ps)]) + ["\\fill (0,0) circle (3pt) node[below left, font=\\small] {$O$};"]
    m = F(tz(s, 0.42))
    rot = [(-y, x) for x, y in ps]
    fin = [(x, -y) if eje == "x" else (-x, y) for x, y in rot]
    return {"enunciado": enun(f"Se rota la figura en $90^\\circ$ (antihorario) con centro $O$ y luego se refleja respecto del eje ${eje}$.", m,
            ["Escribe las coordenadas después de la rotación.", "Escribe las coordenadas finales."]),
            "solucion": sol(", ".join(f"${ro(par(p))}$" for p in rot), ", ".join(f"${ro(par(p))}$" for p in fin)), "dificultad": "A"}


@plantilla("¿Qué composición se aplicó?", "Identifica las isometrías que transforman la figura I en la figura II.", habilidad="Argumentar")
def i06_identificar(r, F, dif):
    ps = forma(r, -4, 1)
    v = (r.choice([4, 5, 6]), 0)
    fin = [(x + v[0], -y) for x, y in ps]
    if any(not (-5 <= x <= 5 and -5 <= y <= 5) for x, y in fin):
        return None
    s = [cuadricula([], 5, numeros=True)] + poli(ps) + poli(fin, "img") + [f"\\node[font=\\bfseries] at {pt((ps[0][0] - 0.6, ps[0][1] + 0.4))} {{I}};",
                                                                          f"\\node[font=\\bfseries] at {pt((fin[0][0] - 0.6, fin[0][1] - 0.4))} {{II}};"]
    m = F(tz(s, 0.42))
    return {"enunciado": enun("La figura II (segmentada) se obtuvo de la figura I con dos isometrías. ¿Cuáles? Da el vector y el eje.", m),
            "solucion": f"Una {ro(f'traslación de vector ({v[0]},0)')} y una {ro('reflexión respecto del eje $x$')} (en cualquier orden).", "dificultad": "A"}


# ================================================================== 08 · Problemas
@plantilla("El camino más corto tocando el río", "Usa una reflexión para encontrar el camino más corto.", actividad="problema_no_rutinario", habilidad="Modelar")
def i08_rio(r, F, dif):
    a, b = r.randint(1, 3), r.randint(1, 3)
    d = r.choice([4, 6, 8])
    s = [cuadricula([], 5, ejes=False), "\\fill[azul!25] (-5,-5) rectangle (5,-4);", "\\node[font=\\small] at (3.5,-4.5) {río};",
         f"\\fill ({-d // 2},{-4 + a}) circle (4pt) node[above, font=\\small] {{$A$}};", f"\\fill ({d - d // 2},{-4 + b}) circle (4pt) node[above, font=\\small] {{$B$}};"]
    m = F(tz(s, 0.42))
    L = math.hypot(d, a + b)
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} va de su casa $A$ al río a buscar agua y luego a $B$. Cada cuadrito mide $100$ m.", m, ["Refleja $B$ respecto de la orilla. ¿Dónde queda?",
            "¿En qué punto de la orilla conviene llegar?", "¿Cuánto mide el camino más corto?"]),
            "solucion": sol(f"a {b} cuadritos {ro('bajo la orilla')}", f"donde el segmento $AB'$ corta la orilla", f"$\\sqrt{{{d}^2+{a + b}^2}}\\cdot100\\approx{ro(str(round(L * 100)))}$ m"),
            "dificultad": "A"}


def estrella(k, R=1.4, r_=0.6):
    pts = [((R if i % 2 == 0 else r_) * math.cos(math.radians(90 + 180 * i / k)), (R if i % 2 == 0 else r_) * math.sin(math.radians(90 + 180 * i / k))) for i in range(2 * k)]
    return ["\\draw[fig] " + " -- ".join(pt(p) for p in pts) + " -- cycle;", "\\fill (0,0) circle (1.2pt);"]


@plantilla("Simetrías de un logo", "Cuenta los ejes de simetría y el orden de rotación del logo.", actividad="problema_rutinario", habilidad="Representar")
def i08_logo(r, F, dif):
    k = r.choice([3, 4, 5, 6, 8])
    m = F(tz(estrella(k)))
    return {"enunciado": enun("Una empresa diseñó este logo.", m, ["¿Cuántos ejes de simetría tiene?", "¿Con qué ángulos mínimos de rotación coincide consigo mismo?"]),
            "solucion": sol(f"${ro(k)}$", f"${ro(f'{360 // k}^\\circ')}$" if 360 % k == 0 else f"${ro(f'{360 / k:.0f}^\\circ')}$"), "dificultad": "M"}


@plantilla("Isometrías en un mosaico", "Describe la isometría que lleva una baldosa a otra del mosaico.", actividad="problema_rutinario", habilidad="Argumentar")
def i08_mosaico(r, F, dif):
    base = [(0, 0), (2, 0), (2, 1), (1, 1), (1, 2), (0, 2)]
    s = [cuadricula([], 5, ejes=False)]
    dx, c, dy = r.choice([3, 4, 5]), r.choice([2, 3, 4]), r.choice([0, 1, 2])
    base = r.choice([base, [(0, 0), (3, 0), (3, 1), (1, 1), (1, 2), (0, 2)], [(0, 0), (2, 0), (2, 2), (1, 2), (1, 1), (0, 1)]])
    tiles = {"I": [(x - 5, y - 4) for x, y in base], "II": [(x - 5 + dx, y - 4) for x, y in base], "III": [(-x + c, y - 1 + dy) for x, y in base]}
    for k, ps in tiles.items():
        s += poli(ps, "fig" if k == "I" else "img")
        cx = sum(p[0] for p in ps) / len(ps)
        cy = sum(p[1] for p in ps) / len(ps)
        s.append(f"\\node[font=\\bfseries\\small] at ({n(cx)},{n(cy)}) {{{k}}};")
    m = F(tz(s, 0.42))
    return {"enunciado": enun("En el mosaico, la baldosa I se transformó en II y en III.", m, ["¿Qué isometría lleva I a II?", "¿Qué tipo de isometría lleva II a III? ¿Por qué no es una traslación?"]),
            "solucion": sol(f"una {ro(f'traslación de vector ({dx},0)')}", f"una {ro('reflexión')} (respecto de un eje vertical) seguida de una traslación: III está «dada vuelta»"), "dificultad": "M"}


PLANTILLAS = {
    "02": [i02_trasl],
    "06": [i06_paralelos, i06_rot_ref, i06_identificar],
    "08": [i08_rio, i08_logo, i08_mosaico],
}
