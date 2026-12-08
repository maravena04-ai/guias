"""7B-GEO-SEC · Construcciones y elementos secundarios: ejercicios con figura sobre construcciones, casos especiales y problemas."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math

from comun import NOMBRES, enun, plantilla, ro, sol
from geo_comun import angulo, coord, n, pt, rot, tz, vertices


def tri(r):
    for _ in range(100):
        A = (0.0, 0.0)
        B = (r.uniform(3.4, 4.2), 0.0)
        C = (r.uniform(0.8, 2.8), r.uniform(1.8, 2.8))
        return {"A": A, "B": B, "C": C}


def circuncentro(A, B, C):
    ax, ay = A
    bx, by = B
    cx, cy = C
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax ** 2 + ay ** 2) * (by - cy) + (bx ** 2 + by ** 2) * (cy - ay) + (cx ** 2 + cy ** 2) * (ay - by)) / d
    uy = ((ax ** 2 + ay ** 2) * (cx - bx) + (bx ** 2 + by ** 2) * (ax - cx) + (cx ** 2 + cy ** 2) * (bx - ax)) / d
    return (ux, uy)


def mid(P, Q):
    return ((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2)


# ================================================================== 02 · Construcciones con regla y compás
@plantilla("¿Qué se construyó?", "Identifica qué construcción muestran los arcos del compás.", habilidad="Representar")
def s02_mediatriz(r, F, dif):
    L = r.uniform(3.0, 4.0)
    R = L * 0.68
    h = math.sqrt(R * R - (L / 2) ** 2)
    s = [f"\\draw (0,0) -- ({n(L)},0);", "\\fill (0,0) circle (1.3pt) node[below left] {$A$};", f"\\fill ({n(L)},0) circle (1.3pt) node[below right] {{$B$}};"]
    for cx, sgn in ((0, 1), (L, -1)):
        for yy in (h, -h):
            a = math.degrees(math.atan2(yy, L / 2 * sgn))
            s.append(f"\\draw[gray] ({n(cx)},0) ++({n(a - 12)}:{n(R)}) arc[start angle={n(a - 12)}, end angle={n(a + 12)}, radius={n(R)}];")
    s.append(f"\\draw[dashed] ({n(L / 2)},{n(-h - 0.4)}) -- ({n(L / 2)},{n(h + 0.4)});")
    s.append(f"\\fill ({n(L / 2)},0) circle (1.3pt) node[below right] {{$M$}};")
    m = F(tz(s))
    return {"enunciado": enun("Con el compás se trazaron arcos desde $A$ y desde $B$ con la misma abertura, y se unieron sus cortes.", m,
            ["¿Qué recta se construyó?", "¿Qué propiedad tiene el punto $M$?", "¿Qué ángulo forma la recta con $AB$?"]),
            "solucion": sol(ro("la mediatriz de $AB$"), f"es el {ro('punto medio')} de $AB$", f"${ro('90^\\circ')}$"), "dificultad": "B"}


@plantilla("Construcción de la bisectriz", "Explica los pasos de la construcción y qué propiedad tiene la recta.", habilidad="Argumentar")
def s02_bisectriz(r, F, dif):
    a = r.choice([50, 60, 70, 80, 100])
    P = {"O": (0, 0), "A": (3, 0), "B": (3 * math.cos(math.radians(a)), 3 * math.sin(math.radians(a)))}
    s = [coord(**P), "\\draw (A) -- (O) -- (B);", vertices(P),
         f"\\draw[gray] (1.2,0) arc[start angle=0, end angle={a}, radius=1.2];"]
    Bm = (1.2 * math.cos(math.radians(a)), 1.2 * math.sin(math.radians(a)))
    X = (1.2 + Bm[0], Bm[1])
    s.append(f"\\fill (1.2,0) circle (1.2pt) {pt(Bm)} circle (1.2pt);")
    for c in [(1.2, 0), Bm]:
        ang = math.degrees(math.atan2(X[1] - c[1], X[0] - c[0]))
        s.append(f"\\draw[gray] {pt(c)} ++({n(ang - 12)}:1.2) arc[start angle={n(ang - 12)}, end angle={n(ang + 12)}, radius=1.2];")
    s.append(f"\\draw[dashed] (O) -- {pt((X[0] * 1.5, X[1] * 1.5))};")
    m = F(tz(s))
    return {"enunciado": enun(f"La figura muestra la construcción de la bisectriz del ángulo $AOB$, que mide ${a}^\\circ$.", m, ["Describe los pasos de la construcción.",
            "¿Cuánto mide cada ángulo que forma la recta segmentada con los lados?"]),
            "solucion": sol("arco desde $O$ que corta ambos lados; desde esos cortes, dos arcos de igual abertura que se cruzan; se une $O$ con el cruce",
                            "$" + ro(f"{a // 2 if a % 2 == 0 else str(a / 2).replace('.', '{,}')}^\\circ") + "$"), "dificultad": "M"}


@plantilla("Triángulo con tres lados dados", "Explica cómo construir el triángulo con regla y compás y si es posible.", habilidad="Argumentar")
def s02_lados(r, F, dif):
    a, b, c = r.choice([(5, 4, 3), (6, 5, 4), (6, 4, 4), (7, 5, 4), (5, 5, 5)])
    k = 0.6
    x = (b * b + c * c - a * a) / (2 * c)
    y = math.sqrt(b * b - x * x)
    s = [f"\\draw (0,0) -- ({n(k * c)},0);", "\\node[below left] at (0,0) {$A$};", f"\\node[below right] at ({n(k * c)},0) {{$B$}};",
         f"\\node[below] at ({n(k * c / 2)},0) {{${c}$ cm}};"]
    for (cx, R) in ((0, b), (c, a)):
        ang = math.degrees(math.atan2(y, x - cx))
        s.append(f"\\draw[gray] ({n(k * cx)},0) ++({n(ang - 25)}:{n(k * R)}) arc[start angle={n(ang - 25)}, end angle={n(ang + 25)}, radius={n(k * R)}];")
    s.append(f"\\fill ({n(k * x)},{n(k * y)}) circle (1.3pt) node[above] {{$C$}};")
    m = F(tz(s))
    return {"enunciado": enun(f"Se quiere construir el triángulo con $AB={c}$ cm, $AC={b}$ cm y $BC={a}$ cm. La figura muestra los arcos.", m,
            ["¿Qué abertura tiene el compás en cada arco y desde dónde se trazó?", "¿Por qué el triángulo se puede construir?"]),
            "solucion": sol(f"desde $A$ con {ro(f'{b}\\text{{ cm}}')}; desde $B$ con {ro(f'{a}\\text{{ cm}}')}", f"cumple la desigualdad triangular: ${b}+{c}>{a}$, etc."), "dificultad": "M"}


# ================================================================== 08 · Casos especiales y recta de Euler
@plantilla("Elementos en el triángulo isósceles", "Usa la propiedad del triángulo isósceles: altura, transversal, bisectriz y mediatriz coinciden.", habilidad="Argumentar")
def s08_isosceles(r, F, dif):
    L, ang = r.choice([4, 6, 8, 10]), r.choice([40, 50, 70, 80])
    base_ang = (180 - ang) / 2
    P = {"A": (0, 0), "B": (3.2, 0), "C": (1.6, 1.6 * math.tan(math.radians(base_ang)) if base_ang < 75 else 3.4)}
    D = (1.6, 0)
    s = [coord(**P, D=D), "\\draw (A) -- (B) -- (C) -- cycle;", "\\draw[dashed] (C) -- (D);", vertices(P), rot("D", D, (1.6, 1), 0.3),
         "\\draw[l1] (A) -- (C); \\draw[l1] (B) -- (C);", angulo("A", "C", "B", P, f"{ang}^\\circ", radio="7mm")]
    m = F(tz(s))
    return {"enunciado": enun(f"El triángulo $ABC$ es isósceles con $AC=BC$ y $AB={L}$ cm. $CD$ es la altura.", m, ["¿Cuánto mide $AD$?", "¿Cuánto mide el ángulo $ACD$?",
            "¿Qué otros elementos secundarios coinciden con $CD$?"]),
            "solucion": sol(f"${ro(L // 2)}$ cm", "$" + ro(f"{ang // 2}^\\circ") + "$", f"{ro('transversal de gravedad, bisectriz y simetral')}"), "dificultad": "M"}


@plantilla("Triángulo rectángulo: dónde quedan los puntos notables", "Ubica el circuncentro y el ortocentro del triángulo rectángulo.", habilidad="Argumentar")
def s08_rectangulo(r, F, dif):
    a, b = r.choice([(3, 4), (6, 8), (5, 12)])
    c = int(math.hypot(a, b))
    k = 3.4 / max(a, b)
    P = {"C": (0, 0), "A": (k * b, 0), "B": (0, k * a)}
    s = [coord(**P), "\\draw (A) -- (B) -- (C) -- cycle;", "\\recto{A}{C}{B};", vertices(P), f"\\node[below] at ({n(k * b / 2)},0) {{${b}$}};",
         f"\\node[left] at (0,{n(k * a / 2)}) {{${a}$}};", f"\\node[above right] at {pt(mid(P['A'], P['B']))} {{${c}$}};"]
    m = F(tz(s))
    return {"enunciado": enun("En el triángulo rectángulo $ABC$:", m, ["¿Dónde está el ortocentro?", "¿Dónde está el circuncentro?", "¿Cuál es el radio de la circunferencia circunscrita?"]),
            "solucion": sol(f"en el vértice {ro('C')} (ángulo recto)", f"en el {ro('punto medio de la hipotenusa')} $AB$", f"${ro(str(c / 2).replace('.', '{,}').replace('{,}0', ''))}$"),
            "dificultad": "A"}


# ================================================================== 09 · Problemas
@plantilla("Antena que equidista de tres pueblos", "Usa el punto notable adecuado para resolver el problema.", actividad="problema_rutinario", habilidad="Modelar")
def s09_antena(r, F, dif):
    P = tri(r)
    O = circuncentro(P["A"], P["B"], P["C"])
    s = [coord(**P), "\\draw[dashed] (A) -- (B) -- (C) -- cycle;", *[f"\\fill ({k}) circle (2pt);" for k in "ABC"], vertices(P)]
    m = F(tz(s))
    return {"enunciado": enun("Los puntos son tres pueblos. Se quiere instalar una antena a la misma distancia de los tres.", m, ["¿Qué punto notable del triángulo hay que buscar?",
            "¿Cómo se encuentra con regla y compás?"]),
            "solucion": sol(ro("el circuncentro"), "trazando dos mediatrices (simetrales) de los lados; donde se cortan está la antena"), "dificultad": "M"}


@plantilla("Fuente que equidista de tres calles", "Elige el punto notable que resuelve el problema y justifica.", actividad="problema_rutinario", habilidad="Modelar")
def s09_fuente(r, F, dif):
    P = tri(r)
    s = [coord(**P), "\\draw[line width=2.2pt, gray!50] (A) -- (B) -- (C) -- cycle;", "\\draw (A) -- (B) -- (C) -- cycle;", vertices(P),
         "\\node[font=\\small, fill=white, inner sep=1pt] at ($(A)!0.5!(B)$) {calle 1};", "\\node[font=\\small, fill=white, inner sep=1pt, rotate=0] at ($(B)!0.5!(C)$) {calle 2};",
         "\\node[font=\\small, fill=white, inner sep=1pt] at ($(C)!0.5!(A)$) {calle 3};"]
    m = F(tz(s))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"Una plaza triangular está rodeada por tres calles. {nom} quiere poner una fuente a la misma distancia de las tres calles.", m,
            ["¿Qué punto notable debe usar?", "¿Qué circunferencia queda con centro en ese punto?"]),
            "solucion": sol(f"{ro('el incentro')} (corte de las bisectrices)", f"la {ro('circunferencia inscrita')}, que toca las tres calles"), "dificultad": "M"}


PLANTILLAS = {
    "02": [s02_mediatriz, s02_bisectriz, s02_lados],
    "08": [s08_isosceles, s08_rectangulo],
    "09": [s09_antena, s09_fuente],
}
