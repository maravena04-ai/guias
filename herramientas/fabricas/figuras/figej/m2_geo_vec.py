"""2M-GEO-VEC · Vectores: ejercicios con figura sobre igualdad, suma, resta, producto por escalar, unitarios y combinación lineal."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as Q

from comun import NOMBRES, enun, plano, plantilla, ro, sol

EST = ["-{Latex[length=2mm]}, azul, line width=1.1pt", "-{Latex[length=2mm]}, rojo, line width=1.1pt, dashed",
       "-{Latex[length=2mm]}, verde!60!black, line width=1.1pt, densely dotted", "-{Latex[length=2mm]}, black, line width=1.1pt, dash dot"]


def flecha(p, a, d, nombre, k=0, dl=(0.35, 0.35)):
    p.segmento(a, (a[0] + d[0], a[1] + d[1]), EST[k % len(EST)])
    p.extra.append(f"\\node[fill=white, inner sep=1pt, font=\\small] at {p.P(a[0] + d[0] / 2 + dl[0], a[1] + d[1] / 2 + dl[1])} {{${nombre}$}};")


def par(v):
    return "(" + ",".join(str(x) if not isinstance(x, Q) or x.denominator == 1 else f"\\tfrac{{{x.numerator}}}{{{x.denominator}}}" for x in v) + ")"


def modtxt(v):
    s2 = v[0] ** 2 + v[1] ** 2
    r = math.isqrt(s2)
    return str(r) if r * r == s2 else f"\\sqrt{{{s2}}}"


def vec(r, lim=4, no_cero=True):
    while True:
        v = (r.randint(-lim, lim), r.randint(-lim, lim))
        if v != (0, 0):
            return v


def P6():
    return plano((-6, 6), (-6, 6), ancho=6.0, alto_max=6.0)


# ================================================================== 01 · Magnitudes escalares y vectoriales
@plantilla("¿Vectores iguales u opuestos?", "Compara módulo, dirección y sentido de los vectores dibujados.", habilidad="Argumentar")
def v01_iguales(r, F, dif):
    u = vec(r, 3)
    p = P6()
    tipos = ["igual", "opuesto", "distinto"]
    r.shuffle(tipos)
    flecha(p, (-5, 2), u, "\\vec u", 0)
    ds = {"igual": u, "opuesto": (-u[0], -u[1]), "distinto": (u[1], -u[0]) if (u[1], -u[0]) != u else (u[0] + 1, u[1])}
    for i, (t, nm) in enumerate(zip(tipos, ["\\vec a", "\\vec b", "\\vec c"])):
        a = [(0, 2), (-5, -4), (1, -4)][i]
        flecha(p, a, ds[t], nm, i + 1)
    m = F(p.figura())
    desc = {"igual": "igual a $\\vec u$", "opuesto": "opuesto a $\\vec u$", "distinto": "ni igual ni opuesto"}
    return {"enunciado": enun("Compara $\\vec a$, $\\vec b$ y $\\vec c$ con $\\vec u$: ¿cuál es igual, cuál opuesto y cuál ninguno de los dos? Justifica.", m),
            "solucion": "; ".join(f"${nm}$: {ro(desc[t])}" for t, nm in zip(tipos, ["\\vec a", "\\vec b", "\\vec c"])) + ". Iguales: mismo módulo, dirección y sentido.",
            "dificultad": "B"}


@plantilla("Módulo de un desplazamiento", "Calcula el módulo del vector con el teorema de Pitágoras.", habilidad="Resolver problemas")
def v01_modulo(r, F, dif):
    u = r.choice([(3, 4), (4, 3), (-3, 4), (4, -3), (-4, -3), (2, 5), (5, 2), (1, 3)])
    p = P6()
    flecha(p, (-2, -2), u, "\\vec d", 0)
    m = F(p.figura())
    return {"enunciado": enun("Un robot se desplazó según el vector $\\vec d$ (cada cuadrito: $1$ m).", m, ["Escribe las componentes de $\\vec d$.", "¿Qué distancia recorrió en línea recta?",
            "¿La distancia es una magnitud escalar o vectorial? ¿Y el desplazamiento?"]),
            "solucion": sol(f"${ro(par(u))}$", f"$|\\vec d|=\\sqrt{{{u[0]}^2+{u[1]}^2}}={ro(modtxt(u))}$ m", f"distancia: {ro('escalar')}; desplazamiento: {ro('vectorial')}"),
            "dificultad": "M"}


# ================================================================== 03 · Adición
@plantilla("Suma con la regla del paralelogramo", "Dibuja $\\vec u+\\vec v$ y escribe sus componentes y su módulo.", habilidad="Representar")
def v03_suma(r, F, dif):
    u, v = vec(r, 3), vec(r, 3)
    s = (u[0] + v[0], u[1] + v[1])
    if s == (0, 0) or u[0] * v[1] == u[1] * v[0]:
        return None
    p = P6()
    flecha(p, (0, 0), u, "\\vec u", 0, (-0.4, 0.3))
    flecha(p, (0, 0), v, "\\vec v", 1, (0.4, -0.3))
    m = F(p.figura())
    return {"enunciado": enun("Observa los vectores.", m, ["Dibuja $\\vec u+\\vec v$ con la regla del paralelogramo.", "Escribe sus componentes.", "Calcula su módulo."]),
            "solucion": sol("el vector desde el origen hasta el cuarto vértice del paralelogramo", f"${ro(par(s))}$", f"${ro(modtxt(s))}$"), "dificultad": "M"}


# ================================================================== 04 · Sustracción
@plantilla("Resta de vectores en la cuadrícula", "Calcula y dibuja $\\vec u-\\vec v$.", habilidad="Representar")
def v04_resta(r, F, dif):
    u, v = vec(r, 3), vec(r, 3)
    d = (u[0] - v[0], u[1] - v[1])
    if d == (0, 0) or max(abs(d[0]), abs(d[1])) > 5:
        return None
    p = P6()
    flecha(p, (-4, 0), u, "\\vec u", 0)
    flecha(p, (2, 0), v, "\\vec v", 1)
    m = F(p.figura())
    return {"enunciado": enun("Observa los vectores.", m, ["Escribe las componentes de $\\vec u$ y $\\vec v$.", "Calcula $\\vec u-\\vec v$.", "Explica cómo se dibuja $\\vec u-\\vec v$ con los vectores en un mismo origen."]),
            "solucion": sol(f"$\\vec u={par(u)}$, $\\vec v={par(v)}$", f"${ro(par(d))}$", "va del extremo de $\\vec v$ al extremo de $\\vec u$"), "dificultad": "M"}


# ================================================================== 05 · Producto por un escalar y paralelismo
@plantilla("¿Cuál es múltiplo de u?", "Identifica los vectores paralelos a $\\vec u$ y el escalar correspondiente.", habilidad="Argumentar")
def v05_cual(r, F, dif):
    u = r.choice([(1, 2), (2, 1), (1, -1), (2, -1), (-1, 2)])
    k1, k2 = r.choice([2, 3]), r.choice([-1, -2])
    otro = (u[1], u[0]) if (u[1], u[0]) != u else (u[0] + 1, u[1])
    lista = [("\\vec a", (k1 * u[0], k1 * u[1]), k1), ("\\vec b", (k2 * u[0], k2 * u[1]), k2), ("\\vec c", otro, None)]
    r.shuffle(lista)
    p = P6()
    flecha(p, (-5, -5) if u[1] > 0 else (-5, 4), u, "\\vec u", 0)
    for i, (nm, w, _) in enumerate(lista):
        a = [(-2, -1), (3, 1), (-4, 3)][i]
        if not (-6 <= a[0] + w[0] <= 6 and -6 <= a[1] + w[1] <= 6):
            a = (0, 0)
        flecha(p, a, w, nm, i + 1)
    m = F(p.figura())
    return {"enunciado": enun("¿Cuáles de los vectores $\\vec a$, $\\vec b$ y $\\vec c$ son paralelos a $\\vec u$? Para esos, escribe el escalar $k$ tal que el vector es $k\\vec u$.", m),
            "solucion": "; ".join(f"${nm}={ro(f'{k}\\vec u')}$" if k else f"${nm}$: {ro('no es paralelo')}" for nm, _, k in lista), "dificultad": "M"}


@plantilla("Multiplicar por un escalar", "Calcula los vectores pedidos y describe qué le pasa al vector.", habilidad="Representar")
def v05_escalar(r, F, dif):
    u = r.choice([(2, 4), (4, 2), (-2, 4), (4, -2), (2, -2)])
    p = P6()
    flecha(p, (0, 0), u, "\\vec u", 0)
    m = F(p.figura())
    a = (2 * u[0], 2 * u[1]) if max(abs(x) for x in u) <= 3 else (Q(3, 2) * u[0], Q(3, 2) * u[1])
    h = (-Q(u[0], 2), -Q(u[1], 2))
    return {"enunciado": enun("Observa el vector $\\vec u$.", m, ["Calcula $-\\tfrac12\\vec u$.", "¿Qué cambia: el módulo, la dirección o el sentido?", "Calcula $3\\vec u$."]),
            "solucion": sol(f"${ro(par(h))}$", f"el módulo se reduce a la mitad y {ro('cambia el sentido')}; la dirección se mantiene", f"${ro(par((3 * u[0], 3 * u[1])))}$"),
            "dificultad": "M"}


# ================================================================== 06 · Vector unitario
TRI = [(3, 4), (4, 3), (-3, 4), (4, -3), (6, 8), (-8, 6), (5, 12), (12, -5)]


@plantilla("Vector unitario en la dirección dada", "Calcula el módulo y el vector unitario en la misma dirección y sentido.", habilidad="Resolver problemas")
def v06_unitario(r, F, dif):
    u = r.choice(TRI[:4])
    p = P6()
    flecha(p, (-2, -2) if u[1] > 0 else (-2, 2), u, "\\vec u", 0)
    m = F(p.figura())
    L = 5
    return {"enunciado": enun("Observa el vector $\\vec u$.", m, ["Calcula $|\\vec u|$.", "Calcula el vector unitario $\\hat u=\\dfrac{\\vec u}{|\\vec u|}$.", "Comprueba que $|\\hat u|=1$."]),
            "solucion": sol(f"${ro(L)}$", f"${ro(par((Q(u[0], L), Q(u[1], L))))}$", f"$\\left(\\tfrac{{{u[0]}}}{{5}}\\right)^2+\\left(\\tfrac{{{u[1]}}}{{5}}\\right)^2=\\tfrac{{25}}{{25}}=1$"),
            "dificultad": "M"}


@plantilla("Vector con módulo dado", "Usa el vector unitario para construir un vector del módulo pedido.", habilidad="Resolver problemas")
def v06_modulo(r, F, dif):
    u = r.choice(TRI[:4])
    k = r.choice([10, 15, 20])
    p = P6()
    flecha(p, (-2, -2) if u[1] > 0 else (-2, 2), u, "\\vec u", 0)
    m = F(p.figura())
    return {"enunciado": enun(f"Encuentra el vector de módulo ${k}$ que tiene la misma dirección y sentido que $\\vec u$.", m),
            "solucion": f"$|\\vec u|=5$, $\\hat u={par((Q(u[0], 5), Q(u[1], 5)))}$; ${k}\\hat u={ro(par((k * u[0] // 5, k * u[1] // 5)))}$", "dificultad": "A"}


@plantilla("Detecta el error: el vector unitario", "Explica el error al calcular el vector unitario y corrígelo.", actividad="detecta_el_error", habilidad="Argumentar")
def v06_error(r, F, dif):
    u = r.choice(TRI[:4])
    p = P6()
    flecha(p, (-2, -2) if u[1] > 0 else (-2, 2), u, "\\vec u", 0)
    m = F(p.figura())
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} dice que el vector unitario de $\\vec u$ es ${par((Q(u[0], abs(u[0]) + abs(u[1])), Q(u[1], abs(u[0]) + abs(u[1]))))}$, porque dividió por la suma ${abs(u[0])}+{abs(u[1])}$.", m),
            "solucion": f"Hay que dividir por el módulo $\\sqrt{{{u[0]}^2+{u[1]}^2}}=5$: $\\hat u={ro(par((Q(u[0], 5), Q(u[1], 5))))}$.", "dificultad": "M"}


# ================================================================== 07 · Combinación lineal
@plantilla("Escribir un vector como combinación lineal", "Encuentra los escalares $a$ y $b$ tales que $\\vec w=a\\vec u+b\\vec v$.", habilidad="Resolver problemas")
def v07_comb(r, F, dif):
    u, v = r.choice([((1, 0), (0, 1)), ((1, 1), (1, -1)), ((2, 1), (0, 1)), ((1, 2), (1, 0))])
    a, b = r.choice([1, 2, -1, 3]), r.choice([1, 2, -1, -2])
    w = (a * u[0] + b * v[0], a * u[1] + b * v[1])
    if max(abs(x) for x in w) > 5 or w == (0, 0):
        return None
    p = P6()
    flecha(p, (0, 0), u, "\\vec u", 0, (-0.3, 0.35))
    flecha(p, (0, 0), v, "\\vec v", 1, (0.35, -0.3))
    flecha(p, (-5, -5) if w[1] >= 0 and w[0] >= 0 else (1, 1), w, "\\vec w", 2)
    m = F(p.figura())
    return {"enunciado": enun("Escribe $\\vec w$ como combinación lineal de $\\vec u$ y $\\vec v$.", m),
            "solucion": f"$\\vec w={par(w)}=a{par(u)}+b{par(v)}\\Rightarrow a={ro(a)},\\ b={ro(b)}$", "dificultad": "A"}


# ================================================================== 08 · Problemas
@plantilla("Bote que cruza un río", "Suma las velocidades como vectores y calcula la velocidad resultante.", actividad="problema_rutinario", habilidad="Modelar")
def v08_bote(r, F, dif):
    vb, vc = r.choice([(4, 3), (3, 4), (12, 5), (8, 6)])
    p = plano((0, 14), (0, 14), ancho=4.4) if max(vb, vc) > 6 else P6()
    o = (0, 0) if max(vb, vc) > 6 else (-5, -5)
    sc = 1 if max(vb, vc) <= 6 else 2
    flecha(p, o, (0, vb), "\\vec v_{\\text{bote}}", 0, (-1.1 * sc, 0))
    flecha(p, o, (vc, 0), "\\vec v_{\\text{río}}", 1, (0, -0.7 * sc))
    m = F(p.figura())
    vr = math.isqrt(vb * vb + vc * vc)
    return {"enunciado": enun(f"Un bote avanza perpendicular a la orilla a ${vb}$ km/h y el río lo arrastra a ${vc}$ km/h.", m, ["Escribe la velocidad resultante como vector.", "¿Cuál es su rapidez real?"]),
            "solucion": sol(f"${ro(par((vc, vb)))}$", f"$\\sqrt{{{vc}^2+{vb}^2}}={ro(vr)}$ km/h"), "dificultad": "M"}


@plantilla("Desplazamiento total de una caminata", "Suma los desplazamientos para encontrar el desplazamiento total.", actividad="problema_rutinario", habilidad="Resolver problemas")
def v08_caminata(r, F, dif):
    ds = [vec(r, 3) for _ in range(3)]
    pos = [(-4, -3)]
    for d in ds:
        pos.append((pos[-1][0] + d[0], pos[-1][1] + d[1]))
    if any(not (-6 <= x <= 6 and -6 <= y <= 6) for x, y in pos):
        return None
    p = P6()
    for i, d in enumerate(ds):
        flecha(p, pos[i], d, f"\\vec d_{i + 1}", i)
    m = F(p.figura())
    t = (sum(d[0] for d in ds), sum(d[1] for d in ds))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} hizo tres tramos de caminata (cada cuadrito: $100$ m).", m, ["Escribe el desplazamiento total como vector.", "¿A qué distancia en línea recta quedó del punto de partida?"]),
            "solucion": sol(f"${ro(par(t))}$", f"${modtxt(t)}\\cdot100\\approx{ro(str(round(math.hypot(*t) * 100)))}$ m"), "dificultad": "M"}


PLANTILLAS = {
    "01": [v01_iguales, v01_modulo],
    "03": [v03_suma],
    "04": [v04_resta],
    "05": [v05_cual, v05_escalar],
    "06": [v06_unitario, v06_modulo, v06_error],
    "07": [v07_comb],
    "08": [v08_bote, v08_caminata],
}
