"""graficos_complemento_geo.py · Plantillas de preguntas con figura para Geometría (auditoría de figuras).

Lo usa graficos_complemento.py para los contenidos de Geometría que quedaron bajo el 40 % de alternativas con
figura después de figuras_items_geo.py: plano cartesiano, isometrías, homotecia, vectores, geometría analítica,
triángulos, elementos secundarios, círculo y esfera.

Estándar de docs/GEOMETRIA.md: trazo negro (estilo geo), el plano con \\plano y unidad de 0,5 cm, vértices en
mayúscula cursiva por fuera, ángulo recto con \\recto, lados iguales con rayitas (l1). En el plano cartesiano la
figura es el dato (se lee en la cuadrícula); en las demás, las medidas van en el enunciado y la figura lleva solo
los nombres. Las respuestas se calculan con números exactos."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
import os
import sys
from fractions import Fraction as Q

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from graficos_complemento_datos import SM, tres, m  # noqa: E402
from geo import _f  # noqa: E402

N = lambda v: (str(int(v)) if Q(v).denominator == 1 else f"{_f(float(v))}".replace(".", "{,}"))  # noqa: E731


def par(p):
    return f"$({N(p[0])},{N(p[1])})$"


def plano(cuerpo, xr=(-5, 5), yr=(-5, 5), scale=0.5):
    s = [f"\\plano{{{xr[0]}}}{{{xr[1]}}}{{{yr[0]}}}{{{yr[1]}}}"] + cuerpo
    return "\\begin{tikzpicture}[geo, scale=" + _f(scale) + ", font=\\small]\n  " + "\n  ".join(s) + "\n\\end{tikzpicture}"


def pt(p, nombre, pos="above right"):
    return f"\\fill ({_f(p[0])},{_f(p[1])}) circle (3.5pt) node[{pos}, inner sep=2pt, fill=white, fill opacity=0.85, text opacity=1] {{${nombre}$}};"


def poli(ps, estilo="thick"):
    return f"\\draw[{estilo}] " + " -- ".join(f"({_f(x)},{_f(y)})" for x, y in ps) + " -- cycle;"


def flecha(a, b, nombre=None, estilo="azul"):
    lab = f" node[midway, above left, inner sep=1pt, fill=white, fill opacity=0.85, text opacity=1] {{${nombre}$}}" if nombre else ""
    return f"\\draw[-{{Latex[length=2.4mm]}}, very thick, {estilo}] ({_f(a[0])},{_f(a[1])}) -- ({_f(b[0])},{_f(b[1])}){lab};"


def rp(r, lim=4, evita0=True):
    while True:
        p = (r.randint(-lim, lim), r.randint(-lim, lim))
        if not evita0 or (p[0] != 0 and p[1] != 0):
            return p


def tri_red(r, lim=4):
    for _ in range(200):
        ps = [rp(r, lim, False) for _ in range(3)]
        (a, b), (c, d), (e, f) = ps
        area2 = abs((c - a) * (f - b) - (e - a) * (d - b))
        if area2 >= 6 and len(set(ps)) == 3:
            return ps
    return None


# ================================================================== 7B-GEO-CART · Plano cartesiano
def ca_coord(r, F):
    p = rp(r)
    fig = F(plano([pt(p, "P")]))
    d = tres(par(p), [(par((p[1], p[0])), "invierte el orden de las coordenadas"), (par((-p[0], p[1])), "lee mal el signo de la abscisa"),
                      (par((p[0], -p[1])), "lee mal el signo de la ordenada"), (par((-p[1], -p[0])), "invierte y cambia los signos")])
    return SM("01", f"¿Cuáles son las coordenadas del punto $P$?\\\\{fig}", par(p), d, "B")


def ca_cuadrante(r, F):
    signos = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
    r.shuffle(signos)
    ps = [(sx * r.randint(1, 4), sy * r.randint(1, 4)) for sx, sy in signos]
    nombres = ["A", "B", "C", "D"]
    q = r.randint(1, 4)
    quad = {(1, 1): 1, (-1, 1): 2, (-1, -1): 3, (1, -1): 4}
    k = next(i for i, s in enumerate(signos) if quad[s] == q)
    fig = F(plano([pt(p, n) for p, n in zip(ps, nombres)]))
    rom = ["primer", "segundo", "tercer", "cuarto"][q - 1]
    d = [(f"${nombres[i]}$", "confunde el orden de los cuadrantes") for i in range(4) if i != k]
    return SM("02", f"¿Cuál de los puntos está en el {rom} cuadrante?\\\\{fig}", f"${nombres[k]}$", d, "B")


def ca_simetria(r, F):
    p = rp(r)
    eje, img, otro = r.choice([("el eje $X$", (p[0], -p[1]), (-p[0], p[1])), ("el eje $Y$", (-p[0], p[1]), (p[0], -p[1])),
                               ("el origen", (-p[0], -p[1]), (p[1], p[0]))])
    fig = F(plano([pt(p, "P")]))
    d = tres(par(img), [(par(otro), "refleja respecto del otro eje"), (par((-p[0], -p[1])) if img != (-p[0], -p[1]) else par((p[0], -p[1])), "aplica otra simetría"),
                        (par(p), "deja el punto igual"), (par((p[1], p[0])), "intercambia las coordenadas")])
    return SM("03", f"¿Cuáles son las coordenadas del simétrico del punto $P$ respecto de {eje}?\\\\{fig}", par(img), d, "M")


def ca_vector(r, F):
    for _ in range(100):
        a, b = rp(r, 4, False), rp(r, 4, False)
        if a[0] != b[0] and a[1] != b[1]:
            break
    v = (b[0] - a[0], b[1] - a[1])
    fig = F(plano([flecha(a, b), pt(a, "A", "below left"), pt(b, "B")]))
    d = tres(par(v), [(par((-v[0], -v[1])), "resta el origen menos el extremo"), (par(b), "da las coordenadas del extremo"),
                      (par((v[1], v[0])), "invierte las componentes"), (par((a[0] + b[0], a[1] + b[1])), "suma las coordenadas de los puntos")])
    return SM("04", f"¿Cuáles son las componentes del vector $\\vec{{AB}}$?\\\\{fig}", par(v), d, "M")


def ca_area_rect(r, F):
    x0, y0 = r.randint(-4, 0), r.randint(-4, 0)
    w, h = r.randint(2, 5), r.randint(2, 4)
    if w == h:
        return None
    ps = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)]
    fig = F(plano([poli(ps, "thick, fill=azul!15")] + [pt(p, n, pos) for p, n, pos in zip(ps, "ABCD", ["below left", "below right", "above right", "above left"])]))
    que = r.choice(["área", "perímetro"])
    c = w * h if que == "área" else 2 * (w + h)
    d = tres(m(c), [(m(2 * (w + h)) if que == "área" else m(w * h), "calcula el perímetro en vez del área" if que == "área" else "calcula el área en vez del perímetro"),
                    (m(w + h), "suma solo dos lados"), (m((w + 1) * (h + 1)), "cuenta los puntos de la cuadrícula en vez de las unidades"),
                    (m(c + 2), "cuenta mal un lado")])
    return SM("05", f"¿Cuál es el {que} del rectángulo $ABCD$ (la unidad es un cuadrito)?\\\\{fig}", m(c), d, "M", "Resolver problemas")


def ca_cuarto_vertice(r, F):
    for _ in range(100):
        a, b, c = rp(r, 3, False), rp(r, 3, False), rp(r, 3, False)
        dd = (a[0] + c[0] - b[0], a[1] + c[1] - b[1])
        area2 = abs((b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1]))
        if area2 >= 4 and max(map(abs, dd)) <= 5 and len({a, b, c, dd}) == 4:
            break
    else:
        return None
    fig = F(plano([f"\\draw[thick] ({a[0]},{a[1]}) -- ({b[0]},{b[1]}) -- ({c[0]},{c[1]});", pt(a, "A"), pt(b, "B"), pt(c, "C")]))
    d = tres(par(dd), [(par((b[0] + c[0] - a[0], b[1] + c[1] - a[1])), "traslada desde el vértice equivocado"),
                       (par((a[0] + b[0] - c[0], a[1] + b[1] - c[1])), "traslada desde el vértice equivocado"),
                       (par((dd[1], dd[0])), "invierte las coordenadas"), (par((dd[0] + 1, dd[1])), "cuenta mal los cuadritos")])
    return SM("06", f"$A$, $B$ y $C$ son tres vértices consecutivos del paralelogramo $ABCD$. ¿Cuáles son las coordenadas de $D$?\\\\{fig}",
              par(dd), d, "A", "Resolver problemas")


# ================================================================== 8B-GEO-ISO · Isometrías
def iso_tri(r):
    for _ in range(200):
        t = tri_red(r, 3)
        if t:
            return t
    return None


def is_traslacion(r, F):
    t = iso_tri(r)
    v = (r.choice([-3, -2, 2, 3]), r.choice([-2, -1, 1, 2]))
    if not t or max(abs(x + v[0]) for x, _ in t) > 5 or max(abs(y + v[1]) for _, y in t) > 5:
        return None
    a = t[0]
    img = (a[0] + v[0], a[1] + v[1])
    fig = F(plano([poli(t, "thick, fill=azul!15"), pt(t[0], "A"), pt(t[1], "B"), pt(t[2], "C")]))
    vt = f"$\\vec{{v}}=({v[0]},{v[1]})$"
    d = tres(par(img), [(par((a[0] - v[0], a[1] - v[1])), "traslada en sentido contrario"), (par((a[0] + v[1], a[1] + v[0])), "intercambia las componentes del vector"),
                        (par(v), "da el vector en vez de la imagen"), (par((a[0] + v[0], a[1] - v[1])), "se equivoca en el signo de una componente")])
    return SM("02", f"Se traslada el triángulo $ABC$ según el vector {vt}. ¿Cuáles son las coordenadas de la imagen $A'$?\\\\{fig}",
              par(img), d, "M")


def is_reflexion(r, F):
    t = iso_tri(r)
    if not t:
        return None
    vert = r.random() < 0.5
    k = r.choice([-1, 1, 2]) if vert else r.choice([-1, 1, 2])
    a = t[0]
    img = (2 * k - a[0], a[1]) if vert else (a[0], 2 * k - a[1])
    if max(map(abs, img)) > 5:
        return None
    recta = (f"\\draw[naranjo, very thick] ({k},-5.3) -- ({k},5.3) node[above] {{$L$}};" if vert else
             f"\\draw[naranjo, very thick] (-5.3,{k}) -- (5.3,{k}) node[right] {{$L$}};")
    fig = F(plano([recta, poli(t, "thick, fill=azul!15"), pt(t[0], "A"), pt(t[1], "B"), pt(t[2], "C")]))
    otro = (-a[0], a[1]) if vert else (a[0], -a[1])
    d = tres(par(img), [(par(otro), "refleja respecto del eje coordenado en vez de la recta $L$"), (par((a[0], 2 * k - a[1])) if vert else par((2 * k - a[0], a[1])), "refleja en la otra dirección"),
                        (par((2 * k + a[0], a[1])) if vert else par((a[0], 2 * k + a[1])), "suma la distancia en vez de reflejar"), (par(a), "deja el punto en su lugar")])
    return SM("03", f"Se refleja el triángulo $ABC$ respecto de la recta $L$. ¿Cuáles son las coordenadas de $A'$?\\\\{fig}", par(img), d, "M")


def is_central(r, F):
    p, o = rp(r, 4), rp(r, 2, False)
    img = (2 * o[0] - p[0], 2 * o[1] - p[1])
    if max(map(abs, img)) > 5 or p == o:
        return None
    fig = F(plano([pt(p, "P"), pt(o, "O", "below right")]))
    d = tres(par(img), [(par((-p[0], -p[1])), "usa el origen como centro"), (par((p[0] - o[0], p[1] - o[1])), "resta las coordenadas"),
                        (par(((p[0] + o[0]) / 2, (p[1] + o[1]) / 2)) if (p[0] + o[0]) % 2 == 0 and (p[1] + o[1]) % 2 == 0 else par((o[0] - p[0], o[1] - p[1])),
                         "calcula el punto medio en vez de la imagen"), (par((2 * o[0] + p[0], 2 * o[1] + p[1])), "suma en vez de restar")])
    return SM("04", f"¿Cuáles son las coordenadas del simétrico de $P$ respecto del punto $O$?\\\\{fig}", par(img), d, "A")


def is_rotacion(r, F):
    p = rp(r, 4)
    ang, img, sent = r.choice([(90, (-p[1], p[0]), "antihorario"), (90, (p[1], -p[0]), "horario"), (180, (-p[0], -p[1]), "antihorario")])
    fig = F(plano([pt(p, "P"), "\\fill (0,0) circle (3pt) node[below left, inner sep=2pt] {$O$};"]))
    otra = (p[1], -p[0]) if img == (-p[1], p[0]) else (-p[1], p[0])
    d = tres(par(img), [(par(otra) if ang == 90 else par((-p[1], p[0])), "gira en el sentido contrario" if ang == 90 else "gira solo $90^\\circ$"),
                        (par((-p[0], p[1])), "refleja respecto del eje $Y$"), (par((p[1], p[0])), "solo intercambia las coordenadas"), (par((-p[0], -p[1])) if ang == 90 else par((p[0], -p[1])), "gira otro ángulo")])
    return SM("05", f"Se rota el punto $P$ en ${ang}^\\circ$ en sentido {sent} con centro en el origen $O$. ¿Cuáles son las coordenadas de $P'$?\\\\{fig}",
              par(img), d, "A")


def is_vector_tras(r, F):
    t = iso_tri(r)
    v = (r.choice([-4, -3, 3, 4]), r.choice([-3, -2, 2, 3]))
    if not t:
        return None
    t2 = [(x + v[0], y + v[1]) for x, y in t]
    if max(max(abs(x), abs(y)) for x, y in t2) > 5:
        return None
    fig = F(plano([poli(t, "thick, fill=azul!15"), poli(t2, "thick, fill=naranjo!25"), pt(t[0], "A"), pt(t2[0], "A'")]))
    d = tres(par(v), [(par((-v[0], -v[1])), "resta la imagen menos el original al revés"), (par((v[1], v[0])), "intercambia las componentes"),
                      (par(t2[0]), "da las coordenadas de $A'$"), (par((v[0], -v[1])), "se equivoca en el signo vertical")])
    return SM("02", f"El triángulo $F'$ es la imagen del triángulo $F$ por una traslación ($A\\to A'$). ¿Cuál es el vector de traslación?\\\\{fig}",
              par(v), d, "M")


def is_cual(r, F):
    t = iso_tri(r)
    if not t:
        return None
    tipo = r.choice(["tras", "refl", "rot"])
    if tipo == "tras":
        t2 = [(x + 3, y - 2) for x, y in t]
    elif tipo == "refl":
        t2 = [(-x, y) for x, y in t]
    else:
        t2 = [(-x, -y) for x, y in t]
    if max(max(abs(x), abs(y)) for x, y in t2) > 5 or set(t2) == set(t):
        return None
    fig = F(plano([poli(t, "thick, fill=azul!15"), poli(t2, "thick, fill=naranjo!25")] + [pt(p, n) for p, n in zip(t, "ABC")]
                  + [pt(p, n + "'") for p, n in zip(t2, "ABC")]))
    txt = {"tras": "Una traslación según el vector $(3,-2)$", "refl": "Una reflexión respecto del eje $Y$", "rot": "Una rotación de $180^\\circ$ con centro en el origen"}
    otros = [("Una reflexión respecto del eje $X$", "confunde los ejes de reflexión")] + [(txt[k], "confunde el tipo de isometría") for k in txt if k != tipo]
    return SM("01", f"¿Qué isometría transforma el triángulo $ABC$ en el triángulo $A'B'C'$?\\\\{fig}", txt[tipo], otros, "A", "Argumentar")


# ================================================================== 1M-GEO-HOM · Homotecia
def ho_imagen(r, F):
    k = r.choice([2, 2, 3, Q(1, 2), -1, -2])
    o = (0, 0) if r.random() < 0.6 else rp(r, 2, False)
    for _ in range(100):
        p = rp(r, 4)
        img = (o[0] + k * (p[0] - o[0]), o[1] + k * (p[1] - o[1]))
        if Q(img[0]).denominator == 1 and Q(img[1]).denominator == 1 and max(abs(img[0]), abs(img[1])) <= 6 and p != o:
            break
    else:
        return None
    fig = F(plano([pt(p, "P"), pt(o, "O", "below left")], xr=(-6, 6), yr=(-6, 6), scale=0.42))
    kt = N(k) if Q(k).denominator == 1 else f"\\frac{{{Q(k).numerator}}}{{{Q(k).denominator}}}"
    d = tres(par(img), [(par((k * p[0], k * p[1])) if o != (0, 0) else par((p[0] + k, p[1] + k)), "toma el origen como centro" if o != (0, 0) else "suma la razón en vez de multiplicar"),
                        (par((o[0] - k * (p[0] - o[0]), o[1] - k * (p[1] - o[1]))), "cambia el sentido de la razón"),
                        (par((p[0] + k, p[1] + k)) if o != (0, 0) else par((-p[0] * k, p[1] * k)), "suma la razón a las coordenadas" if o != (0, 0) else "cambia un solo signo"),
                        (par((o[0] + (p[0] - o[0]) / k, o[1] + (p[1] - o[1]) / k)) if all(Q(v).denominator == 1 for v in ((p[0] - o[0]) / Q(k), (p[1] - o[1]) / Q(k))) else par((img[1], img[0])),
                         "divide por la razón")])
    return SM("03", f"Se aplica una homotecia de centro $O$ y razón $k={kt}$ al punto $P$. ¿Cuáles son las coordenadas de $P'$?\\\\{fig}",
              par(img), d, "M" if k in (2, 3) else "A")


def ho_razon(r, F):
    k = r.choice([2, 3, -1, -2, Q(1, 2)])
    for _ in range(200):
        t = tri_red(r, 3)
        if not t:
            continue
        if k == Q(1, 2):
            t = [(2 * x, 2 * y) for x, y in t]
        t2 = [(k * x, k * y) for x, y in t]
        if all(Q(v).denominator == 1 for p in t2 for v in p) and max(max(abs(x), abs(y)) for p in (t + t2) for x, y in [p]) <= 6:
            break
    else:
        return None
    fig = F(plano([poli(t, "thick, fill=azul!15"), poli(t2, "thick, fill=naranjo!25"), pt(t[0], "A"), pt(t2[0], "A'"),
                   "\\fill (0,0) circle (3pt) node[below left, inner sep=2pt] {$O$};"], xr=(-6, 6), yr=(-6, 6), scale=0.42))
    kt = lambda q: m(N(q) if Q(q).denominator == 1 else f"\\frac{{{Q(q).numerator}}}{{{Q(q).denominator}}}")  # noqa: E731
    d = tres(kt(k), [(kt(-k), "no mira si la imagen queda al mismo lado del centro"), (kt(1 / Q(k)), "divide el original por la imagen"),
                     (kt(k * k) if k * k != k else kt(k + 1), "eleva la razón al cuadrado (razón de áreas)"), (kt(k + 1), "cuenta mal los cuadritos")])
    return SM("05", f"El triángulo $F'$ es la imagen del triángulo $F$ por una homotecia de centro en el origen $O$ ($A\\to A'$). ¿Cuál es la razón $k$?\\\\{fig}",
              kt(k), d, "A")


def ho_area(r, F):
    w, h = r.randint(1, 3), r.randint(1, 3)
    k = r.choice([2, 3])
    x0, y0 = r.randint(-3, 0), r.randint(-3, 0)
    ps = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)]
    fig = F(plano([poli(ps, "thick, fill=azul!15")] + [pt(p, n, pos) for p, n, pos in zip(ps, "ABCD", ["below left", "below right", "above right", "above left"])]))
    a = w * h * k * k
    d = tres(m(a), [(m(w * h * k), "multiplica el área por $k$ en vez de por $k^2$"), (m(w * h), "da el área original"), (m(2 * (w + h) * k), "calcula el perímetro de la imagen"),
                    (m(w * h + k), "suma la razón")])
    return SM("04", f"Se aplica una homotecia de razón $k={k}$ al rectángulo $ABCD$. ¿Cuál es el área de la imagen (la unidad es un cuadrito)?\\\\{fig}",
              m(a), d, "M", "Resolver problemas")


def ho_tipo(r, F):
    t = tri_red(r, 2)
    if not t:
        return None
    k = r.choice([2, Q(1, 2), -1])
    if k == Q(1, 2):
        t = [(2 * x, 2 * y) for x, y in t]
    t2 = [(k * x, k * y) for x, y in t]
    fig = F(plano([poli(t, "thick, fill=azul!15"), poli(t2, "thick, fill=naranjo!25"), "\\fill (0,0) circle (3pt) node[below left, inner sep=2pt] {$O$};"],
                  xr=(-5, 5), yr=(-5, 5)))
    txt = {2: "$k>1$: la imagen es más grande y está al mismo lado del centro", Q(1, 2): "$0<k<1$: la imagen es más pequeña y está al mismo lado del centro",
           -1: "$k<0$: la imagen queda al otro lado del centro"}
    d = [(v, "no relaciona el tamaño y la posición de la imagen con la razón") for kk, v in txt.items() if kk != k] + [("$k=1$: la figura no cambia", "cree que la figura no cambió")]
    return SM("02", f"El triángulo $F'$ es la imagen del triángulo $F$ por una homotecia de centro $O$. ¿Qué se puede afirmar de la razón $k$?\\\\{fig}",
              txt[k], d, "M", "Argumentar")


# ================================================================== 2M-GEO-VEC · Vectores
def rvec(r, lim=4):
    while True:
        v = (r.randint(-lim, lim), r.randint(-lim, lim))
        if v[0] and v[1]:
            return v


def suma(u, v, a=1, b=1):
    return (a * u[0] + b * v[0], a * u[1] + b * v[1])


def ve_suma(r, F):
    for _ in range(100):
        u, v = rvec(r, 3), rvec(r, 3)
        s = suma(u, v)
        if max(map(abs, s)) <= 5 and u != v:
            break
    op = r.choice(["+", "-"])
    res = suma(u, v) if op == "+" else suma(u, v, 1, -1)
    fig = F(plano([flecha((0, 0), u, "\\vec{u}"), flecha((0, 0), v, "\\vec{v}", "naranjo")]))
    d = tres(par(res), [(par(suma(u, v, 1, -1)) if op == "+" else par(suma(u, v)), "resta en vez de sumar" if op == "+" else "suma en vez de restar"),
                        (par(suma(u, v, -1, 1)), "resta en el orden contrario"), (par((u[0] * v[0], u[1] * v[1])), "multiplica las componentes"),
                        (par((res[1], res[0])), "invierte las componentes")])
    return SM("03" if op == "+" else "04", f"¿Cuáles son las componentes de $\\vec{{u}}{op}\\vec{{v}}$?\\\\{fig}", par(res), d, "M")


def ve_modulo(r, F):
    a, b, c = r.choice([(3, 4, 5), (4, 3, 5), (0, 4, 4), (3, 0, 3)])
    sx, sy = r.choice([1, -1]), r.choice([1, -1])
    o = (r.randint(-1, 1), r.randint(-1, 0))
    v = (sx * a, sy * b)
    e = (o[0] + v[0], o[1] + v[1])
    if max(map(abs, e)) > 5:
        return None
    fig = F(plano([flecha(o, e, "\\vec{w}")]))
    d = tres(m(c), [(m(abs(v[0]) + abs(v[1])), "suma las componentes en vez de usar Pitágoras"), (m(c * c), "no saca la raíz"),
                    (m(f"\\sqrt{{{abs(v[0] + v[1])}}}") if v[0] + v[1] else m(c + 1), "suma las componentes dentro de la raíz"), (m(c + 1), "cuenta mal los cuadritos")])
    return SM("02", f"¿Cuál es el módulo del vector $\\vec{{w}}$?\\\\{fig}", m(c), d, "M")


def ve_escalar(r, F):
    for _ in range(100):
        u, v = rvec(r, 2), rvec(r, 3)
        a, b = r.choice([(2, 1), (2, -1), (3, -1), (-1, 2)])
        res = suma(u, v, a, b)
        if max(map(abs, res)) <= 9:
            break
    fig = F(plano([flecha((0, 0), u, "\\vec{u}"), flecha((0, 0), v, "\\vec{v}", "naranjo")]))
    expr = f"{a if a not in (1, -1) else ('-' if a == -1 else '')}\\vec{{u}}{'+' if b > 0 else '-'}{abs(b) if abs(b) != 1 else ''}\\vec{{v}}"
    d = tres(par(res), [(par(suma(u, v, 1, b)), "no multiplica $\\vec{u}$ por el escalar"), (par(suma(u, v, a, -b)), "se equivoca en el signo del segundo término"),
                        (par(suma(u, v)), "suma los vectores sin los escalares"), (par((res[1], res[0])), "invierte las componentes")])
    return SM("05", f"¿Cuáles son las componentes del vector ${expr}$?\\\\{fig}", par(res), d, "A")


def ve_combinacion(r, F):
    for _ in range(200):
        u, v = rvec(r, 2), rvec(r, 2)
        if u[0] * v[1] - u[1] * v[0] == 0:
            continue
        a, b = r.choice([1, 2, -1]), r.choice([1, 2, -1])
        w = suma(u, v, a, b)
        if max(map(abs, w)) <= 5 and w[0] and w[1]:
            break
    else:
        return None
    fig = F(plano([flecha((0, 0), u, "\\vec{u}"), flecha((0, 0), v, "\\vec{v}", "naranjo"), flecha((0, 0), w, "\\vec{w}", "verde!60!black")]))
    c = f"$a={a}$ y $b={b}$"
    d = tres(c, [(f"$a={b}$ y $b={a}$", "intercambia los coeficientes"), (f"$a={-a}$ y $b={-b}$", "cambia los signos"), (f"$a={a}$ y $b={-b}$", "se equivoca en el signo de $b$"),
                 (f"$a={a + 1}$ y $b={b}$", "resuelve mal el sistema")])
    return SM("07", f"Se cumple que $\\vec{{w}}=a\\,\\vec{{u}}+b\\,\\vec{{v}}$. ¿Cuáles son los valores de $a$ y $b$?\\\\{fig}", c, d, "A", "Resolver problemas")


def ve_componentes(r, F):
    a, b = rp(r, 4, False), rp(r, 4, False)
    if a[0] == b[0] or a[1] == b[1]:
        return None
    v = (b[0] - a[0], b[1] - a[1])
    if max(map(abs, v)) > 6:
        return None
    fig = F(plano([flecha(a, b, "\\vec{a}")]))
    d = tres(par(v), [(par((-v[0], -v[1])), "resta el origen menos el extremo"), (par(b), "da las coordenadas del extremo"), (par(a), "da las coordenadas del origen"),
                      (par((v[1], v[0])), "invierte las componentes")])
    return SM("02", f"¿Cuáles son las componentes del vector $\\vec{{a}}$?\\\\{fig}", par(v), d, "B")


# ================================================================== 4M-GEO-ANAL · Geometría analítica
TRIPLES = [(3, 4, 5), (4, 3, 5), (6, 8, 10), (8, 6, 10), (5, 12, 13)]


def an_distancia(r, F):
    for _ in range(200):
        dx, dy, dd = r.choice(TRIPLES[:4])
        a = (r.randint(-5, 5 - dx), r.randint(-5, 5 - dy))
        sx = r.choice([1, -1])
        b = (a[0] + dx, a[1] + dy) if sx == 1 else (a[0] + dx, a[1])
        if sx == -1:
            a, b = (a[0], a[1] + dy), (a[0] + dx, a[1])
        if max(map(abs, a + b)) <= 5:
            break
    fig = F(plano([f"\\draw[thick] ({a[0]},{a[1]}) -- ({b[0]},{b[1]});", pt(a, "A", "left"), pt(b, "B", "right")], xr=(-6, 6), yr=(-6, 6), scale=0.42))
    d = tres(m(dd), [(m(dx + dy), "suma las diferencias de coordenadas"), (m(dd * dd), "no saca la raíz"), (m(f"\\sqrt{{{dx + dy}}}"), "suma las diferencias dentro de la raíz"),
                     (m(dd + 1), "cuenta mal los cuadritos")])
    return SM("01", f"¿Cuál es la distancia entre los puntos $A$ y $B$?\\\\{fig}", m(dd), d, "M")


def an_medio(r, F):
    for _ in range(200):
        a, b = rp(r, 5, False), rp(r, 5, False)
        if (a[0] + b[0]) % 2 == 0 and (a[1] + b[1]) % 2 == 0 and a != b and a[0] != b[0]:
            break
    mpt = ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)
    fig = F(plano([f"\\draw[thick] ({a[0]},{a[1]}) -- ({b[0]},{b[1]});", pt(a, "A", "left"), pt(b, "B", "right")], xr=(-6, 6), yr=(-6, 6), scale=0.42))
    d = tres(par(mpt), [(par((b[0] - a[0], b[1] - a[1])), "resta las coordenadas en vez de promediarlas"), (par((a[0] + b[0], a[1] + b[1])), "suma y no divide por 2"),
                        (par(((b[0] - a[0]) // 2, (b[1] - a[1]) // 2)) if (b[0] - a[0]) % 2 == 0 else par((mpt[1], mpt[0])), "divide la diferencia por 2"), (par((mpt[1], mpt[0])), "invierte las coordenadas")])
    return SM("02", f"¿Cuáles son las coordenadas del punto medio del segmento $AB$?\\\\{fig}", par(mpt), d, "B")


def an_area(r, F):
    t = tri_red(r, 5)
    if not t:
        return None
    (a, b), (c, dd), (e, f) = t
    area = Q(abs((c - a) * (f - b) - (e - a) * (dd - b)), 2)
    fig = F(plano([poli(t, "thick, fill=azul!15"), pt(t[0], "A"), pt(t[1], "B"), pt(t[2], "C")], xr=(-6, 6), yr=(-6, 6), scale=0.42))
    d = tres(m(N(area)), [(m(N(2 * area)), "no divide por 2"), (m(N(area + 2)), "cuenta mal los cuadritos"), (m(N(area / 2)) if (area / 2).denominator <= 2 else m(N(area + 1)), "divide dos veces por 2"),
                          (m(N(area + 1)), "se equivoca en un producto")])
    return SM("03", f"¿Cuál es el área del triángulo $ABC$ (la unidad es un cuadrito)?\\\\{fig}", m(N(area)), d, "A", "Resolver problemas")


def an_circunferencia(r, F):
    h, k = r.randint(-2, 2), r.randint(-2, 2)
    rad = r.choice([2, 3])
    fig = F(plano([f"\\draw[thick, azul] ({h},{k}) circle ({rad});", f"\\fill ({h},{k}) circle (3pt);"]))

    def ec(hh, kk, rr):
        xs = "x^2" if hh == 0 else f"(x{'-' if hh > 0 else '+'}{abs(hh)})^2"
        ys = "y^2" if kk == 0 else f"(y{'-' if kk > 0 else '+'}{abs(kk)})^2"
        return f"${xs}+{ys}={rr}$"
    c = ec(h, k, rad * rad)
    d = tres(c, [(ec(-h, -k, rad * rad), "cambia los signos del centro"), (ec(h, k, rad), "usa el radio y no su cuadrado"), (ec(k, h, rad * rad), "intercambia las coordenadas del centro"),
                 (ec(h, k, 2 * rad), "multiplica el radio por 2")])
    return SM("04", f"¿Cuál es la ecuación de la circunferencia dibujada?\\\\{fig}", c, d, "A")


def an_perimetro(r, F):
    dx, dy, dd = r.choice(TRIPLES[:2])
    a = (r.randint(-4, 0), r.randint(-4, 0))
    t = [a, (a[0] + dx, a[1]), (a[0], a[1] + dy)]
    fig = F(plano([poli(t, "thick, fill=azul!15"), pt(t[0], "A", "below left"), pt(t[1], "B", "below right"), pt(t[2], "C", "above left")]))
    p = dx + dy + dd
    d = tres(m(p), [(m(dx + dy), "omite la hipotenusa"), (m(Q(dx * dy, 2)), "calcula el área"), (m(dx + dy + dx + dy), "usa como hipotenusa la suma de los catetos"),
                    (m(p + 1), "cuenta mal un lado")])
    return SM("03", f"¿Cuál es el perímetro del triángulo $ABC$ (la unidad es un cuadrito)?\\\\{fig}", m(p), d, "M", "Resolver problemas")


# ================================================================== figuras sin plano (medidas en el enunciado)
def triangulo(A, B, C, nombres=("A", "B", "C"), extra=()):
    s = [f"\\coordinate (A) at ({_f(A[0])},{_f(A[1])});", f"\\coordinate (B) at ({_f(B[0])},{_f(B[1])});", f"\\coordinate (C) at ({_f(C[0])},{_f(C[1])});",
         "\\draw (A) -- (B) -- (C) -- cycle;",
         f"\\node[below left, inner sep=2pt] at (A) {{${nombres[0]}$}};", f"\\node[below right, inner sep=2pt] at (B) {{${nombres[1]}$}};",
         f"\\node[above, inner sep=2pt] at (C) {{${nombres[2]}$}};"] + list(extra)
    return "\\begin{tikzpicture}[geo, scale=0.8]\n  " + "\n  ".join(s) + "\n\\end{tikzpicture}"


def tri_angulos(a, b, base=4.2):
    """Vértices de un triángulo con ángulos a en A y b en B (grados) y base AB."""
    ra, rb = math.radians(a), math.radians(b)
    c = math.pi - ra - rb
    lac = base * math.sin(rb) / math.sin(c)
    return (0, 0), (base, 0), (lac * math.cos(ra), lac * math.sin(ra))


def tr_tercero(r, F):
    a, b = r.randint(35, 80), r.randint(35, 80)
    g = 180 - a - b
    if g < 25:
        return None
    A, B, C = tri_angulos(a, b)
    fig = F(triangulo(A, B, C, extra=["\\pic[angx] {angle=B--A--C};", "\\node at ($(A)+(0.55,0.22)$) {$\\alpha$};",
                                      "\\pic[angx] {angle=C--B--A};", "\\node at ($(B)+(-0.6,0.22)$) {$\\beta$};", "\\pic[angx] {angle=A--C--B};",
                                      "\\node at ($(C)+(0,-0.55)$) {$\\gamma$};"]))
    d = tres(m(f"{g}^\\circ"), [(m(f"{360 - a - b}^\\circ"), "usa $360^\\circ$ como suma de los ángulos interiores"), (m(f"{a + b}^\\circ"), "da la suma de los ángulos conocidos"),
                                (m(f"{90 - a + b if 90 - a + b > 0 else g + 10}^\\circ"), "resta mal"), (m(f"{g + 10}^\\circ"), "se equivoca al restar")])
    return SM("03", f"En el triángulo $ABC$, $\\alpha={a}^\\circ$ y $\\beta={b}^\\circ$. ¿Cuánto mide $\\gamma$?\\\\{fig}", m(f"{g}^\\circ"), d, "B", "Resolver problemas")


def tr_exterior(r, F):
    a, b = r.randint(35, 75), r.randint(35, 75)
    if 180 - a - b < 25:
        return None
    A, B, C = tri_angulos(a, b)
    D = (B[0] + 1.6, 0)
    fig = F(triangulo(A, B, C, extra=[f"\\coordinate (D) at ({_f(D[0])},0);", "\\draw (B) -- (D);", "\\pic[angx] {angle=B--A--C};",
                                      "\\node at ($(A)+(0.55,0.22)$) {$\\alpha$};", "\\pic[angx] {angle=A--C--B};", "\\node at ($(C)+(0,-0.55)$) {$\\gamma$};",
                                      "\\pic[angx] {angle=D--B--C};", "\\node at ($(B)+(0.6,0.3)$) {$\\delta$};"]))
    g = 180 - a - b
    ext = a + g
    d = tres(m(f"{ext}^\\circ"), [(m(f"{b}^\\circ"), "da el ángulo interior adyacente"), (m(f"{180 - ext}^\\circ"), "calcula el suplemento del exterior"),
                                  (m(f"{360 - ext}^\\circ"), "resta de $360^\\circ$"), (m(f"{abs(a - g)}^\\circ"), "resta los ángulos en vez de sumarlos")])
    return SM("03", f"En la figura, $\\alpha={a}^\\circ$ y $\\gamma={g}^\\circ$. ¿Cuánto mide el ángulo exterior $\\delta$?\\\\{fig}", m(f"{ext}^\\circ"), d, "M",
              "Resolver problemas")


def tr_isosceles(r, F):
    base_ang = r.choice([40, 45, 50, 55, 65, 70, 75])
    A, B, C = tri_angulos(base_ang, base_ang)
    pide = r.choice(["vertice", "basal"])
    fig = F(triangulo(A, B, C, extra=["\\draw[l1] (A) -- (C);", "\\draw[l1] (B) -- (C);", "\\pic[angx] {angle=B--A--C};", "\\node at ($(A)+(0.55,0.22)$) {$\\alpha$};",
                                      "\\pic[angx] {angle=A--C--B};", "\\node at ($(C)+(0,-0.55)$) {$\\gamma$};"]))
    v = 180 - 2 * base_ang
    if pide == "vertice":
        c, dato, preg = v, f"\\alpha={base_ang}^\\circ", "\\gamma"
        cands = [(180 - base_ang, "resta un solo ángulo basal"), (base_ang, "cree que los tres ángulos son iguales"), (2 * base_ang, "suma los ángulos basales"), (v + 10, "se equivoca al restar")]
    else:
        c, dato, preg = base_ang, f"\\gamma={v}^\\circ", "\\alpha"
        cands = [(180 - v, "no divide por 2"), (v, "cree que los tres ángulos son iguales"), (90 - v, "resta de $90^\\circ$" if 90 - v > 0 else ""), (base_ang + 5, "se equivoca al dividir")]
    d = tres(m(f"{c}^\\circ"), [(m(f"{x}^\\circ"), e) for x, e in cands if x > 0 and e])
    return SM("04", f"El triángulo $ABC$ es isósceles ($\\overline{{AC}}\\cong\\overline{{BC}}$) y ${dato}$. ¿Cuánto mide ${preg}$?\\\\{fig}", m(f"{c}^\\circ"), d,
              "M", "Resolver problemas")


def tr_clasificar(r, F):
    tipo = r.choice(["rect", "obt", "equi", "iso"])
    if tipo == "rect":
        A, B, C = (0, 0), (4, 0), (0, 3)
        extra = ["\\recto{B}{A}{C}"]
        c = "Rectángulo escaleno"
    elif tipo == "obt":
        A, B, C = tri_angulos(115, 30)
        extra = []
        c = "Obtusángulo escaleno"
    elif tipo == "equi":
        A, B, C = tri_angulos(60, 60, 3.6)
        extra = ["\\draw[l1] (A) -- (B);", "\\draw[l1] (B) -- (C);", "\\draw[l1] (C) -- (A);"]
        c = "Acutángulo equilátero"
    else:
        A, B, C = tri_angulos(70, 70, 3.0)
        extra = ["\\draw[l1] (A) -- (C);", "\\draw[l1] (B) -- (C);"]
        c = "Acutángulo isósceles"
    fig = F(triangulo(A, B, C, extra=extra) + ("\\noescala" if tipo == "obt" else ""))
    todas = ["Rectángulo escaleno", "Obtusángulo escaleno", "Acutángulo equilátero", "Acutángulo isósceles", "Rectángulo isósceles"]
    d = [(t, "lee mal las marcas de la figura") for t in todas if t != c][:3]
    return SM("02", f"Según las marcas de la figura, ¿cómo se clasifica el triángulo $ABC$ según sus ángulos y sus lados?\\\\{fig}", c, d, "B", "Representar")


def se_elemento(r, F):
    A, B, C = tri_angulos(r.randint(55, 70), r.randint(45, 60))
    tipo = r.choice(["altura", "transversal", "bisectriz", "simetral"])
    if tipo == "altura":
        D = (C[0], 0)
        extra = [f"\\coordinate (D) at ({_f(D[0])},0);", "\\draw (C) -- (D);", "\\recto{B}{D}{C}", "\\node[below] at (D) {$D$};"]
        c = "La altura desde $C$"
    elif tipo == "transversal":
        D = (B[0] / 2, 0)
        extra = [f"\\coordinate (D) at ({_f(D[0])},0);", "\\draw (C) -- (D);", "\\draw[l1] (A) -- (D);", "\\draw[l1] (D) -- (B);", "\\node[below] at (D) {$D$};"]
        c = "La transversal de gravedad desde $C$"
    elif tipo == "bisectriz":
        ca = math.dist(C, A)
        cb = math.dist(C, B)
        t = ca / (ca + cb)
        D = (A[0] + t * (B[0] - A[0]), 0)
        extra = [f"\\coordinate (D) at ({_f(D[0])},0);", "\\draw (C) -- (D);", "\\pic[angx=7mm] {angle=A--C--D};", "\\pic[angx=8mm] {angle=D--C--B};",
                 "\\node[below] at (D) {$D$};"]
        c = "La bisectriz del ángulo en $C$"
    else:
        M = (B[0] / 2, 0)
        extra = [f"\\coordinate (M) at ({_f(M[0])},0);", f"\\draw[aux] ({_f(M[0])},-0.6) -- ({_f(M[0])},{_f(C[1] + 0.3)});", f"\\draw[thin] ({_f(M[0] + 0.22)},0) -- ({_f(M[0] + 0.22)},0.22) -- ({_f(M[0])},0.22);", "\\draw[l1] (A) -- (M);", "\\draw[l1] (M) -- (B);"]
        c = "La simetral del lado $\\overline{AB}$"
    fig = F(triangulo(A, B, C, extra=extra))
    todas = ["La altura desde $C$", "La transversal de gravedad desde $C$", "La bisectriz del ángulo en $C$", "La simetral del lado $\\overline{AB}$"]
    d = [(t, "confunde los elementos secundarios: mira mal las marcas") for t in todas if t != c]
    return SM({"altura": "03", "transversal": "06", "bisectriz": "05", "simetral": "04"}[tipo],
              f"Según las marcas, ¿qué elemento secundario del triángulo $ABC$ está dibujado?\\\\{fig}", c, d, "B")


def pis(q):
    """q·π en LaTeX (q fracción)."""
    q = Q(q)
    if q == 1:
        return "\\pi"
    return (f"{q.numerator}\\pi" if q.denominator == 1 else f"\\frac{{{q.numerator}}}{{{q.denominator}}}\\pi")


def ci_sector(r, F):
    rad = r.choice([2, 3, 4, 6])
    ang = r.choice([45, 60, 90, 120, 135, 270])
    a = Q(ang, 360) * rad * rad
    fig = F("\\begin{tikzpicture}[geo, scale=0.6]\n  \\coordinate (O) at (0,0); \\coordinate (P) at (0:2); \\coordinate (Q) at (" + str(ang) + ":2);\n"
            "  \\fill[somb] (O) -- (P) arc[start angle=0, end angle=" + str(ang) + ", radius=2] -- cycle;\n  \\draw (O) circle (2);\n"
            "  \\draw (O) -- (P) (O) -- (Q);\n  \\pic[angx] {angle=P--O--Q};\n  \\node at ($(O)+(" + str(ang / 2) + ":0.95)$) {$\\alpha$};\n"
            "  \\fill (O) circle (1.5pt) node[below left, inner sep=2pt] {$O$};\n\\end{tikzpicture}")
    d = tres(m(pis(a)), [(m(pis(Q(ang, 360) * 2 * rad)), "calcula la longitud del arco"), (m(pis(rad * rad)), "da el área del círculo completo"),
                         (m(pis(Q(ang, 180) * rad * rad)), "divide el ángulo por $180^\\circ$"), (m(pis(Q(ang, 360) * rad)), "no eleva el radio al cuadrado")])
    return SM("05", f"El círculo de centro $O$ tiene radio ${rad}$ cm y $\\alpha={ang}^\\circ$. ¿Cuál es el área del sector sombreado, en cm$^2$?\\\\{fig}",
              m(pis(a)), d, "M", "Resolver problemas")


def ci_corona(r, F):
    R, rr = r.choice([(5, 3), (4, 2), (6, 4), (5, 4), (3, 1), (6, 3)])
    fig = F("\\begin{tikzpicture}[geo, scale=0.45]\n  \\fill[somb, even odd rule] (0,0) circle (" + str(R) + ") (0,0) circle (" + str(rr) + ");\n"
            "  \\draw (0,0) circle (" + str(R) + ") (0,0) circle (" + str(rr) + ");\n  \\fill (0,0) circle (2.5pt) node[below left, inner sep=2pt] {$O$};\n\\end{tikzpicture}")
    a = R * R - rr * rr
    d = tres(m(pis(a)), [(m(pis((R - rr) ** 2)), "eleva al cuadrado la diferencia de los radios"), (m(pis(R * R + rr * rr)), "suma las áreas de los círculos"),
                         (m(pis(2 * (R - rr))), "calcula la diferencia de los perímetros"), (m(pis(R * R)), "da el área del círculo mayor")])
    return SM("06", f"Las circunferencias tienen centro $O$ y radios ${R}$ cm y ${rr}$ cm. ¿Cuál es el área de la corona sombreada, en cm$^2$?\\\\{fig}",
              m(pis(a)), d, "M", "Resolver problemas")


def ci_cuadrado(r, F):
    lado = r.choice([4, 6, 8, 10])
    rr = Q(lado, 2)
    fig = F("\\begin{tikzpicture}[geo, scale=0.5]\n  \\fill[somb] (0,0) rectangle (4,4);\n  \\fill[white] (2,2) circle (2);\n  \\draw (0,0) rectangle (4,4);\n"
            "  \\draw (2,2) circle (2);\n  \\node[below left] at (0,0) {$A$}; \\node[below right] at (4,0) {$B$}; \\node[above right] at (4,4) {$C$}; "
            "\\node[above left] at (0,4) {$D$};\n\\end{tikzpicture}")
    c = f"{lado * lado}-{pis(rr * rr)}"
    d = tres(m(c), [(m(f"{lado * lado}-{pis(lado * lado)}"), "usa el lado como radio"), (m(pis(rr * rr)), "calcula el área del círculo"),
                    (m(f"{4 * lado}-{pis(lado)}"), "resta los perímetros"), (m(f"{lado * lado}-{pis(2 * rr)}"), "usa el perímetro del círculo")])
    return SM("07", f"El círculo está inscrito en el cuadrado $ABCD$ de lado ${lado}$ cm. ¿Cuál es el área de la región sombreada, en cm$^2$?\\\\{fig}",
              m(c), d, "A", "Resolver problemas")


def es_volumen(r, F):
    rad = r.choice([Q(r.randint(1, 15)), Q(3, 2), Q(5, 2)])
    pide = r.choice(["volumen", "área"])
    fig = F("\\begin{tikzpicture}[geo, scale=0.7]\n  \\draw (0,0) circle (1.5);\n  \\draw (-1.5,0) arc[start angle=180, end angle=360, x radius=1.5, y radius=0.45];\n"
            "  \\draw[oculta] (1.5,0) arc[start angle=0, end angle=180, x radius=1.5, y radius=0.45];\n  \\fill (0,0) circle (1.5pt) node[above left, inner sep=2pt] {$O$};\n"
            "  \\draw (0,0) -- node[above, inner sep=2pt] {$r$} (1.5,0);\n\\end{tikzpicture}")
    rt = N(rad) if Q(rad).denominator == 1 else "1{,}5"
    if pide == "volumen":
        c = Q(4, 3) * Q(rad) ** 3
        cands = [(4 * Q(rad) ** 2, "calcula el área de la superficie"), (Q(4, 3) * Q(rad) ** 2, "eleva el radio al cuadrado"), (4 * Q(rad) ** 3, "olvida el factor $\\frac{1}{3}$"),
                 (Q(rad) ** 3, "omite el factor $\\frac{4}{3}$")]
        un = "cm$^3$"
    else:
        c = 4 * Q(rad) ** 2
        cands = [(Q(4, 3) * Q(rad) ** 3, "calcula el volumen"), (Q(rad) ** 2, "calcula el área de un círculo máximo"), (2 * Q(rad) ** 2, "usa $2\\pi r^2$"),
                 (4 * Q(rad), "no eleva el radio al cuadrado")]
        un = "cm$^2$"
    d = tres(m(pis(c)), [(m(pis(x)), e) for x, e in cands])
    return SM("03" if pide == "volumen" else "02", f"La esfera de centro $O$ tiene radio $r={rt}$ cm. ¿Cuál es su {pide}, en {un}?\\\\{fig}", m(pis(c)), d, "M",
              "Resolver problemas")


def es_compuesto(r, F):
    rad, h = r.choice([(3, 5), (3, 4), (6, 10), (3, 10), (6, 2)])
    fig = F("\\begin{tikzpicture}[geo, scale=0.55]\n  \\draw (-1.5,0) -- (-1.5,3) (1.5,0) -- (1.5,3);\n"
            "  \\draw (-1.5,0) arc[start angle=180, end angle=360, x radius=1.5, y radius=0.4];\n  \\draw[oculta] (1.5,0) arc[start angle=0, end angle=180, x radius=1.5, y radius=0.4];\n"
            "  \\draw (-1.5,3) arc[start angle=180, end angle=0, radius=1.5];\n  \\draw (-1.5,3) arc[start angle=180, end angle=360, x radius=1.5, y radius=0.4];\n"
            "  \\draw[oculta] (1.5,3) arc[start angle=0, end angle=180, x radius=1.5, y radius=0.4];\n"
            "  \\node[right] at (1.6,1.5) {$h$}; \\draw (0,0) -- node[above, inner sep=1pt] {$r$} (1.5,0);\n\\end{tikzpicture}")
    v = Q(rad * rad * h) + Q(2, 3) * rad ** 3
    d = tres(m(pis(v)), [(m(pis(Q(rad * rad * h) + Q(4, 3) * rad ** 3)), "suma una esfera completa en vez de media"), (m(pis(rad * rad * h)), "calcula solo el cilindro"),
                         (m(pis(Q(rad * rad * h, 3) + Q(2, 3) * rad ** 3)), "calcula el volumen de un cono en vez del cilindro"), (m(pis(Q(2, 3) * rad ** 3)), "calcula solo la semiesfera")])
    return SM("05", f"El cuerpo está formado por un cilindro de radio $r={rad}$ cm y altura $h={h}$ cm, y una semiesfera del mismo radio. ¿Cuál es su volumen, "
                    f"en cm$^3$?\\\\{fig}", m(pis(v)), d, "A", "Resolver problemas")


PLANTILLAS = {
    "7B-GEO-CART": ([ca_coord, ca_cuadrante, ca_simetria, ca_vector, ca_area_rect, ca_cuarto_vertice], None),
    "8B-GEO-ISO": ([is_traslacion, is_reflexion, is_central, is_rotacion, is_vector_tras, is_cual], None),
    "1M-GEO-HOM": ([ho_imagen, ho_razon, ho_area, ho_tipo], None),
    "2M-GEO-VEC": ([ve_suma, ve_modulo, ve_escalar, ve_combinacion, ve_componentes], None),
    "4M-GEO-ANAL": ([an_distancia, an_medio, an_area, an_circunferencia, an_perimetro], None),
    "7B-GEO-TRI": ([tr_tercero, tr_exterior, tr_isosceles, tr_clasificar], None),
    "7B-GEO-SEC": ([se_elemento], None),
    "7B-GEO-CIRC": ([ci_sector, ci_corona, ci_cuadrado], None),
    "2M-GEO-ESF": ([es_volumen, es_compuesto], None),
}
META = 0.42
