"""4M-GEO-ANAL · Geometría analítica: ejercicios con figura sobre distancia, punto medio, problemas y ecuación de la recta."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as Q

from comun import NOMBRES, enun, plano, plantilla, ro, sol


def raiz(s2):
    r = math.isqrt(s2)
    if r * r == s2:
        return str(r)
    k = max(i for i in range(1, r + 1) if s2 % (i * i) == 0)
    return (f"{k}" if k > 1 else "") + f"\\sqrt{{{s2 // (k * k)}}}"


def par(p):
    return "(" + ",".join(str(x) if not isinstance(x, Q) or x.denominator == 1 else f"\\tfrac{{{x.numerator}}}{{{x.denominator}}}" for x in p) + ")"


def pts(r, k, lim=5):
    out = set()
    while len(out) < k:
        out.add((r.randint(-lim, lim), r.randint(-lim, lim)))
    return list(out)


def P6():
    return plano((-6, 6), (-6, 6), ancho=5.4, alto_max=5.4)


def recta_txt(m, b):
    ms = "" if m == 1 else ("-" if m == -1 else (str(m) if Q(m).denominator == 1 else f"\\tfrac{{{Q(m).numerator}}}{{{Q(m).denominator}}}"))
    bs = "" if b == 0 else (f"+{b}" if b > 0 else f"{b}")
    if m == 0:
        return f"y={b}"
    return f"y={ms}x{bs}".replace("+-", "-")


# ================================================================== 01 · Distancia
@plantilla("Distancia entre dos puntos del plano", "Calcula la distancia entre los puntos con la fórmula.", habilidad="Resolver problemas")
def g01_dist(r, F, dif):
    A, B = pts(r, 2)
    d2 = (A[0] - B[0]) ** 2 + (A[1] - B[1]) ** 2
    p = P6()
    p.punto(*A, "$A$").punto(*B, "$B$")
    p.segmento(A, B, "azul, thick")
    p.segmento(A, (B[0], A[1]), "gris, dashed, thin").segmento((B[0], A[1]), B, "gris, dashed, thin")
    m = F(p.figura())
    return {"enunciado": enun("Calcula la longitud del segmento $AB$.", m),
            "solucion": f"$A{par(A)}$, $B{par(B)}$: $d=\\sqrt{{({B[0]}-({A[0]}))^2+({B[1]}-({A[1]}))^2}}={ro(raiz(d2))}$", "dificultad": "M"}


# ================================================================== 02 · Punto medio
@plantilla("Extremo a partir del punto medio", "Usa la fórmula del punto medio para encontrar el extremo que falta.", actividad="numero_que_falta", habilidad="Resolver problemas")
def g02_extremo(r, F, dif):
    A, M = pts(r, 2, 3)
    B = (2 * M[0] - A[0], 2 * M[1] - A[1])
    p = P6()
    p.punto(*A, "$A$").punto(*M, "$M$")
    p.segmento(A, M, "azul, thick")
    m = F(p.figura())
    return {"enunciado": enun("$M$ es el punto medio del segmento $AB$. ¿Cuáles son las coordenadas de $B$?", m),
            "solucion": f"$\\dfrac{{{A[0]}+x}}{{2}}={M[0]}$ y $\\dfrac{{{A[1]}+y}}{{2}}={M[1]}$: $B={ro(par(B))}$", "dificultad": "M"}


# ================================================================== 05 · Problemas
@plantilla("Perímetro y tipo de triángulo", "Calcula los lados del triángulo con la distancia y clasifícalo.", actividad="problema_rutinario", habilidad="Resolver problemas")
def g05_triangulo(r, F, dif):
    A = (r.randint(-5, -2), r.randint(-4, -1))
    tipo = r.choice(["isósceles", "rectángulo"])
    if tipo == "rectángulo":
        u = r.choice([(3, 1), (2, 2), (4, 2), (3, 3)])
        B = (A[0] + u[0], A[1] + u[1])
        C = (A[0] - u[1], A[1] + u[0])
    else:
        B = (A[0] + 2 * r.randint(2, 3), A[1])
        C = ((A[0] + B[0]) // 2, A[1] + r.randint(3, 6))
    if any(not (-6 <= x <= 6 and -6 <= y <= 6) for x, y in (A, B, C)):
        return None
    p = P6()
    for P_, l in ((A, "A"), (B, "B"), (C, "C")):
        p.punto(*P_, f"${l}$")
    p.segmento(A, B, "azul, thick").segmento(B, C, "azul, thick").segmento(C, A, "azul, thick")
    m = F(p.figura())
    d = lambda X, Y: (X[0] - Y[0]) ** 2 + (X[1] - Y[1]) ** 2  # noqa: E731
    ab, bc, ca = d(A, B), d(B, C), d(C, A)
    iso = len({ab, bc, ca}) < 3
    lo = sorted([ab, bc, ca])
    rect = lo[0] + lo[1] == lo[2]
    return {"enunciado": enun("Observa el triángulo $ABC$.", m, ["Calcula la longitud de sus lados.", "¿Es isósceles? ¿Es rectángulo? Justifica."]),
            "solucion": sol(f"$AB={ro(raiz(ab))}$, $BC={ro(raiz(bc))}$, $CA={ro(raiz(ca))}$",
                            f"{ro('es isósceles' if iso else 'no es isósceles')} (tiene dos lados iguales); " if iso else f"{ro('no es isósceles')}; ")
                            + (f"{ro('es rectángulo')} (cuadrados de los lados: ${lo[0]}+{lo[1]}={lo[2]}$)" if rect else f"{ro('no es rectángulo')} (cuadrados de los lados: ${lo[0]}+{lo[1]}\\ne{lo[2]}$)"),
            "dificultad": "M"}


@plantilla("Circunferencia por los extremos de un diámetro", "Encuentra el centro y el radio de la circunferencia y escribe su ecuación.", actividad="problema_rutinario", habilidad="Resolver problemas")
def g05_circ(r, F, dif):
    C = (r.randint(-2, 2), r.randint(-2, 2))
    u = r.choice([(3, 4), (4, 3), (0, 3), (3, 0), (-3, 4), (0, 4)])
    A, B = (C[0] - u[0], C[1] - u[1]), (C[0] + u[0], C[1] + u[1])
    if any(not (-6 <= x <= 6 and -6 <= y <= 6) for x, y in (A, B)):
        return None
    R2 = u[0] ** 2 + u[1] ** 2
    p = P6()
    p.punto(*A, "$A$").punto(*B, "$B$")
    p.segmento(A, B, "azul, thick")
    p.extra.append(f"\\draw[gris, dashed] {p.P(*C)} circle ({math.sqrt(R2) * p.ux:.3f});")
    m = F(p.figura())
    xs = "x^2" if C[0] == 0 else f"(x{'-' if C[0] > 0 else '+'}{abs(C[0])})^2"
    ys = "y^2" if C[1] == 0 else f"(y{'-' if C[1] > 0 else '+'}{abs(C[1])})^2"
    return {"enunciado": enun("$AB$ es un diámetro de la circunferencia segmentada.", m, ["¿Cuál es el centro?", "¿Cuál es el radio?", "Escribe la ecuación de la circunferencia."]),
            "solucion": sol(f"${ro(par(C))}$ (punto medio de $AB$)", f"${ro(raiz(R2))}$", f"${ro(f'{xs}+{ys}={R2}')}$"), "dificultad": "A"}


@plantilla("Cuarto vértice del paralelogramo", "Usa que las diagonales del paralelogramo se cortan en su punto medio.", actividad="problema_no_rutinario", habilidad="Resolver problemas")
def g05_paralelogramo(r, F, dif):
    A = (r.randint(-5, -2), r.randint(-5, -2))
    u, v = (r.randint(3, 5), r.randint(0, 2)), (r.randint(0, 2), r.randint(3, 5))
    B, D = (A[0] + u[0], A[1] + u[1]), (A[0] + v[0], A[1] + v[1])
    C = (B[0] + v[0], B[1] + v[1])
    if any(not (-6 <= x <= 6 and -6 <= y <= 6) for x, y in (B, C, D)):
        return None
    p = P6()
    for P_, l in ((A, "A"), (B, "B"), (D, "D")):
        p.punto(*P_, f"${l}$")
    p.segmento(A, B, "azul, thick").segmento(A, D, "azul, thick")
    m = F(p.figura())
    M = (Q(B[0] + D[0], 2), Q(B[1] + D[1], 2))
    return {"enunciado": enun("$ABCD$ es un paralelogramo. ¿Cuáles son las coordenadas de $C$?", m),
            "solucion": f"Punto medio de $BD$: $M={par(M)}$, que también es punto medio de $AC$; así $C={ro(par(C))}$.", "dificultad": "A"}


# ================================================================== 06 · Ecuación de la recta
@plantilla("Ecuación de la recta por dos puntos", "Calcula la pendiente y escribe la ecuación de la recta.", habilidad="Resolver problemas")
def g06_dos(r, F, dif):
    for _ in range(100):
        A, B = pts(r, 2, 4)
        if A[0] != B[0]:
            mm = Q(B[1] - A[1], B[0] - A[0])
            b = A[1] - mm * A[0]
            if b.denominator == 1 and abs(b) <= 5:
                break
    else:
        return None
    p = P6()
    p.curva(lambda x: float(mm) * x + float(b))
    p.punto(*A, "$A$").punto(*B, "$B$")
    m = F(p.figura())
    return {"enunciado": enun("La recta pasa por los puntos $A$ y $B$.", m, ["Calcula su pendiente.", "Escribe su ecuación."]),
            "solucion": sol(f"$m=\\dfrac{{{B[1]}-({A[1]})}}{{{B[0]}-({A[0]})}}={ro(par((mm,))[1:-1])}$", f"${ro(recta_txt(mm, int(b)))}$"), "dificultad": "M"}


@plantilla("Recta paralela por un punto", "Escribe la ecuación de la recta paralela que pasa por el punto dado.", habilidad="Resolver problemas")
def g06_paralela(r, F, dif):
    mm = r.choice([1, 2, -1, Q(1, 2), -2])
    b = r.randint(-2, 2)
    P_ = (r.randint(-3, 3), r.randint(-3, 3))
    b2 = P_[1] - mm * P_[0]
    if Q(b2).denominator != 1 or b2 == b or abs(b2) > 6:
        return None
    p = P6()
    p.curva(lambda x: float(mm) * x + b, nombre="$L$")
    p.punto(*P_, "$P$")
    m = F(p.figura())
    return {"enunciado": enun("Escribe la ecuación de la recta paralela a $L$ que pasa por $P$.", m),
            "solucion": f"Pendiente de $L$: ${par((Q(mm),))[1:-1]}$. Por $P{par(P_)}$: ${ro(recta_txt(mm, int(b2)))}$", "dificultad": "M"}


@plantilla("Recta perpendicular por un punto", "Usa que el producto de las pendientes es $-1$ para escribir la recta perpendicular.", habilidad="Resolver problemas")
def g06_perpendicular(r, F, dif):
    mm = r.choice([1, 2, -1, -2, Q(1, 2), Q(-1, 2)])
    b = r.randint(-2, 2)
    mp = -1 / Q(mm)
    P_ = (r.randint(-3, 3), r.randint(-3, 3))
    b2 = P_[1] - mp * P_[0]
    if Q(b2).denominator != 1 or abs(b2) > 6:
        return None
    p = P6()
    p.curva(lambda x: float(mm) * x + b, nombre="$L$")
    p.punto(*P_, "$P$")
    m = F(p.figura())
    return {"enunciado": enun("Escribe la ecuación de la recta perpendicular a $L$ que pasa por $P$.", m),
            "solucion": f"Pendiente de $L$: ${par((Q(mm),))[1:-1]}$; perpendicular: ${par((mp,))[1:-1]}$. Por $P{par(P_)}$: ${ro(recta_txt(mp, int(b2)))}$", "dificultad": "A"}


# ================================================================== 04 · Ecuación de la circunferencia
@plantilla("¿Dentro, sobre o fuera de la circunferencia?", "Compara la distancia de cada punto al centro con el radio.", habilidad="Argumentar")
def g04_posicion(r, F, dif):
    C = (r.randint(-1, 1), r.randint(-1, 1))
    R = r.choice([3, 4, 5])
    sobre = {3: [(3, 0), (0, 3)], 4: [(4, 0), (0, -4)], 5: [(3, 4), (-4, 3), (5, 0)]}[R]
    ps = {"P": (C[0] + sobre[0][0], C[1] + sobre[0][1]), "Q": (C[0] + 1, C[1] + 1), "S": (C[0] + R, C[1] + 2)}
    if any(not (-6 <= x <= 6 and -6 <= y <= 6) for x, y in ps.values()):
        return None
    p = P6()
    p.extra.append(f"\\draw[azul, thick] {p.P(*C)} circle ({R * p.ux:.3f});")
    p.punto(*C, "$C$")
    for k, v in ps.items():
        p.punto(*v, f"${k}$")
    m = F(p.figura())
    xs = "x^2" if C[0] == 0 else f"(x{'-' if C[0] > 0 else '+'}{abs(C[0])})^2"
    ys = "y^2" if C[1] == 0 else f"(y{'-' if C[1] > 0 else '+'}{abs(C[1])})^2"
    d2 = {k: (v[0] - C[0]) ** 2 + (v[1] - C[1]) ** 2 for k, v in ps.items()}
    pos = lambda q: "sobre" if q == R * R else ("dentro" if q < R * R else "fuera")  # noqa: E731
    return {"enunciado": enun(f"La circunferencia es ${xs}+{ys}={R * R}$. Sin mirar la figura, decide si $P$, $Q$ y $S$ están dentro, sobre o fuera de ella; luego compruébalo en el dibujo.", m),
            "solucion": "; ".join(f"${k}$: $d^2={q}$, {ro(pos(q))}" for k, q in d2.items()) + f" (compara con $r^2={R * R}$).", "dificultad": "M"}


PLANTILLAS = {
    "01": [g01_dist],
    "04": [g04_posicion],
    "02": [g02_extremo],
    "05": [g05_triangulo, g05_circ, g05_paralelogramo],
    "06": [g06_dos, g06_paralela, g06_perpendicular],
}
