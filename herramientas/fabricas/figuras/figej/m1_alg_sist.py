"""1M-ALG-SIST · Sistemas de ecuaciones lineales: ejercicios con las dos rectas del sistema en el plano."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as Q

from comun import (NOMBRES, P, S, T, contexto, enun, expr, plano, plantilla, ro, sol)


def ec(a, b, c):
    """ax+by=c con enteros."""
    return f"{expr((a, 'x'), (b, 'y'))}={T(c)}"


def dat_sist(r, dif="M", lim=4):
    """Dos ecuaciones a1x+b1y=c1, a2x+b2y=c2 con solución entera (x0, y0) dentro de la cuadrícula."""
    for _ in range(500):
        x0, y0 = r.randint(-lim + 1, lim - 1), r.randint(-lim + 1, lim - 1)
        cs = [-3, -2, -1, 1, 2, 3] if dif != "B" else [-1, 1, 2]
        a1, b1, a2, b2 = (r.choice(cs) for _ in range(4))
        if a1 * b2 - a2 * b1 == 0 or b1 == 0 or b2 == 0:
            continue
        return (a1, b1, a1 * x0 + b1 * y0), (a2, b2, a2 * x0 + b2 * y0), (x0, y0)
    raise RuntimeError


def recta_de(e):
    a, b, c = e
    return lambda x: (c - a * x) / b


def g_sist(e1, e2, sol_pt=None, lim=5, nombres=True):
    p = plano((-lim, lim), (-lim, lim))
    p.curva(recta_de(e1), nombre=f"${ec(*e1)}$" if nombres else "$L_1$")
    p.curva(recta_de(e2), punteada=True, nombre=f"${ec(*e2)}$" if nombres else "$L_2$")
    if sol_pt:
        p.punto(*sol_pt)
    return p


# ================================================================== 01 · Sistemas y su solución
@plantilla("Solución gráfica de un sistema", "Lee en la gráfica la solución del sistema y compruébala en ambas ecuaciones.", habilidad="Resolver problemas")
def s01_leer(r, F, dif):
    e1, e2, (x, y) = dat_sist(r, dif)
    m = F(g_sist(e1, e2).figura())
    return {"enunciado": enun(f"Las rectas representan las ecuaciones del sistema ${ec(*e1)}$, ${ec(*e2)}$.", m, ["¿Cuál es la solución del sistema?",
            "Comprueba que cumple ambas ecuaciones."]),
            "solucion": sol(f"${ro(P(x, y))}$", f"${T(e1[0])}\\cdot{S(x)}+{S(e1[1])}\\cdot{S(y)}={T(e1[2])}$ y ${T(e2[0])}\\cdot{S(x)}+{S(e2[1])}\\cdot{S(y)}={T(e2[2])}$."),
            "dificultad": "B"}


@plantilla("¿Es solución el punto marcado?", "Decide si el punto marcado es solución del sistema y justifica.", habilidad="Argumentar")
def s01_punto(r, F, dif):
    e1, e2, (x, y) = dat_sist(r, dif)
    es = r.random() < 0.4
    q = (x, y) if es else (x + r.choice([1, -1]), y)
    if not es and e1[0] * q[0] + e1[1] * q[1] != e1[2]:
        q = (x + r.choice([1, -1]), y + r.choice([1, -1]))
    p = g_sist(e1, e2)
    p.punto(*q, f"$Q{P(*q)}$")
    m = F(p.figura())
    c1 = e1[0] * q[0] + e1[1] * q[1] == e1[2]
    c2 = e2[0] * q[0] + e2[1] * q[1] == e2[2]
    return {"enunciado": enun("¿Es el punto $Q$ solución del sistema formado por las dos rectas?", m),
            "solucion": f"{ro('Sí' if c1 and c2 else 'No')}: " + ("está en las dos rectas." if c1 and c2 else
                        f"{'está en una sola recta' if c1 or c2 else 'no está en ninguna de las dos rectas'}; la solución es ${P(x, y)}$."),
            "dificultad": "M"}


@plantilla("Escribe el sistema de la gráfica", "Escribe las ecuaciones de las dos rectas y la solución del sistema.", habilidad="Modelar")
def s01_escribe(r, F, dif):
    for _ in range(100):
        m1, n1 = r.choice([1, 2, -1, -2]), r.randint(-3, 3)
        m2, n2 = r.choice([1, 2, -1, -2, 0]), r.randint(-3, 3)
        if m1 != m2 and (n2 - n1) % (m1 - m2) == 0:
            x = (n2 - n1) // (m1 - m2)
            y = m1 * x + n1
            if abs(x) <= 4 and abs(y) <= 4:
                break
    else:
        return None
    p = plano((-5, 5), (-5, 5))
    p.curva(lambda t: m1 * t + n1, nombre="$L_1$")
    p.curva(lambda t: m2 * t + n2, punteada=True, nombre="$L_2$")
    m = F(p.figura())

    def yx(mm, nn):
        return "y=" + expr((Q(mm), "x"), (Q(nn), ""))
    return {"enunciado": enun("Observa las rectas $L_1$ y $L_2$.", m, ["Escribe la ecuación de cada recta.", "¿Cuál es la solución del sistema que forman?"]),
            "solucion": sol(f"$L_1$: ${ro(yx(m1, n1))}$; $L_2$: ${ro(yx(m2, n2))}$", f"${ro(P(x, y))}$"), "dificultad": "A"}


# ================================================================== 02 · Clasificación de sistemas
def tipo_sist(r, tipo):
    m = Q(r.choice([1, 2, -1, Q(1, 2), -2]))
    n1 = Q(r.randint(-3, 3))
    if tipo == "unica":
        m2 = m + r.choice([1, -1, 2])
        return (m, n1), (m2, Q(r.randint(-3, 3)))
    if tipo == "ninguna":
        return (m, n1), (m, n1 + r.choice([2, 3, -2]))
    return (m, n1), (m, n1)


@plantilla("Clasifica el sistema por su gráfica", "Clasifica el sistema según la posición de sus rectas.", habilidad="Argumentar")
def s02_clasifica(r, F, dif):
    tipo = r.choice(["unica", "ninguna", "infinitas"])
    (m1, n1), (m2, n2) = tipo_sist(r, tipo)
    p = plano((-5, 5), (-5, 5))
    p.curva(lambda x: float(m1) * x + float(n1), nombre="$L_1$", grosor=1.6 if tipo == "infinitas" else 1.1)
    p.curva(lambda x: float(m2) * x + float(n2), punteada=True, nombre="$L_2$")
    m = F(p.figura())
    t = {"unica": ("compatible determinado", "una solución: las rectas se cortan en un punto"),
         "ninguna": ("incompatible", "ninguna solución: las rectas son paralelas"),
         "infinitas": ("compatible indeterminado", "infinitas soluciones: las rectas coinciden")}[tipo]
    return {"enunciado": enun("Las rectas $L_1$ y $L_2$ forman un sistema" + (" (están superpuestas)" if tipo == "infinitas" else "") + ". ¿Cuántas soluciones tiene? ¿Cómo se clasifica?", m),
            "solucion": f"Tiene {ro(t[1])}. Es {ro(t[0])}.", "dificultad": "B"}


@plantilla("Cuatro sistemas", "Clasifica cada sistema I a IV según la posición de sus rectas.", habilidad="Representar")
def s02_paneles(r, F, dif):
    import comun as C
    tipos = ["unica", "ninguna", "infinitas", r.choice(["unica", "ninguna"])]
    r.shuffle(tipos)
    pl = []
    def visible(m_, n_):  # largo de la recta dentro del panel [-4, 4] x [-4, 4]
        xs = [x / 10 for x in range(-40, 41)]
        return sum(0.1 for x in xs if -4 <= float(m_) * x + float(n_) <= 4) * (1 + float(m_) ** 2) ** 0.5
    for t in tipos:
        # cada recta se ve en buena parte del panel (revisión del 08-12-2026); el primer intento usa r como antes
        rr = r
        for _ in range(60):
            (m1, n1), (m2, n2) = tipo_sist(rr, t)
            if min(visible(m1, n1), visible(m2, n2)) >= 4:
                break
            if rr is r:
                import random as _random
                rr = _random.Random(f"s02-{t}-{m1}-{n1}-{m2}-{n2}")
        q = C.A.Plano((-4, 4), (-4, 4), ancho=2.9, marcas=(2, 2))
        q.curva((lambda a, b: lambda x: float(a) * x + float(b))(m1, n1), grosor=1.6 if t == "infinitas" else 1.1)
        q.curva((lambda a, b: lambda x: float(a) * x + float(b))(m2, n2), punteada=True)
        pl.append(q)
    m = F(C.A.paneles(pl))
    nom = {"unica": "una solución", "ninguna": "sin solución", "infinitas": "infinitas soluciones"}
    return {"enunciado": enun("Cada gráfico muestra las dos rectas de un sistema (en uno de ellos las rectas coinciden).", m),
            "solucion": " ".join(f"{n}: {ro(nom[t])}." for n, t in zip(["I", "II", "III", "IV"], tipos)), "dificultad": "M"}


@plantilla("Detecta el error: rectas paralelas", "Explica el error en la conclusión sobre el sistema.", actividad="detecta_el_error", habilidad="Argumentar")
def s02_error(r, F, dif):
    (m1, n1), (m2, n2) = tipo_sist(r, "ninguna")
    p = plano((-5, 5), (-5, 5))
    p.curva(lambda x: float(m1) * x + float(n1), nombre="$L_1$")
    p.curva(lambda x: float(m2) * x + float(n2), punteada=True, nombre="$L_2$")
    m = F(p.figura())
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} dice que este sistema tiene infinitas soluciones porque las dos rectas tienen la misma pendiente.", m),
            "solucion": f"Igual pendiente no basta: las rectas son paralelas y distintas (cortan al eje $Y$ en ${T(n1)}$ y ${T(n2)}$), así que el sistema "
                        f"{ro('no tiene solución')}.", "dificultad": "M"}


# ================================================================== 03 · Sistemas con parámetro
@plantilla("Parámetro para rectas paralelas", "Encuentra el valor del parámetro que hace paralelas a las rectas.", habilidad="Resolver problemas")
def s03_paralela(r, F, dif):
    m = r.choice([1, 2, -1, -2, 3])
    n1, n2 = r.randint(-3, 3), r.randint(-3, 3)
    if n1 == n2:
        return None
    p = plano((-5, 5), (-5, 5))
    p.curva(lambda x: m * x + n1, nombre=f"$y={expr((Q(m), 'x'), (Q(n1), ''))}$")
    p.curva(lambda x: m * x + n2, punteada=True, nombre=f"$y=kx{'+' if n2 >= 0 else '-'}{abs(n2)}$")
    mm = F(p.figura())
    return {"enunciado": enun("Las dos rectas del gráfico no se cortan.", mm, ["¿Cuánto vale $k$?", "¿Cuántas soluciones tiene el sistema?"]),
            "solucion": sol(f"$k={ro(m)}$ (misma pendiente)", ro("ninguna")), "dificultad": "M"}


@plantilla("Parámetro con un punto de corte", "Usa el punto de corte marcado para encontrar el parámetro.", habilidad="Resolver problemas")
def s03_corte(r, F, dif):
    e1, e2, (x, y) = dat_sist(r, dif)
    a2, b2, c2 = e2
    if x == 0:
        return None
    p = plano((-5, 5), (-5, 5))
    p.curva(recta_de(e1), nombre=f"${ec(*e1)}$")
    p.curva(recta_de(e2), punteada=True, nombre=f"$kx{'+' if b2 > 0 else '-'}{'' if abs(b2) == 1 else abs(b2)}y={c2}$")
    p.punto(x, y, f"${P(x, y)}$")
    m = F(p.figura())
    return {"enunciado": enun("Las rectas se cortan en el punto marcado. ¿Cuánto vale $k$?", m),
            "solucion": f"$k\\cdot{S(x)}+{S(b2)}\\cdot{S(y)}={c2}$, así que $k={ro(a2)}$.", "dificultad": "A" if dif == "A" else "M"}


@plantilla("¿Para qué valor coinciden?", "Encuentra los valores que hacen que las rectas coincidan.", habilidad="Argumentar")
def s03_coinciden(r, F, dif):
    a, b = r.choice([1, 2, -1]), r.choice([1, 2, -1, 3])
    c = r.randint(-4, 4)
    k = r.choice([2, 3])
    p = plano((-5, 5), (-5, 5))
    p.curva(lambda x: (c - a * x) / b, nombre=f"${ec(a, b, c)}$", grosor=1.6)
    m = F(p.figura())
    return {"enunciado": enun(f"La recta dibujada es ${ec(a, b, c)}$. La otra ecuación del sistema es ${k * a}x+{k * b}y=m$.".replace("+-", "-"), m,
                              ["¿Para qué valor de $m$ el sistema tiene infinitas soluciones?", "¿Qué pasa con cualquier otro valor de $m$?"]),
            "solucion": sol(f"$m={ro(k * c)}$ (la segunda ecuación es la primera multiplicada por ${k}$)", f"las rectas son {ro('paralelas')}: sin solución"),
            "dificultad": "A"}


# ================================================================== 04 a 06 · Métodos algebraicos comprobados con la gráfica
def metodo(nombre, sub, cuerpo):
    @plantilla(f"Método de {nombre} y gráfica", f"Resuelve el sistema por {nombre} y comprueba la solución en la gráfica.",
               actividad="practica", habilidad="Resolver problemas")
    def fn(r, F, dif):
        e1, e2, (x, y) = dat_sist(r, dif)
        m = F(g_sist(e1, e2).figura())
        return {"enunciado": enun(f"Resuelve por {nombre}: ${ec(*e1)}$, ${ec(*e2)}$. El gráfico muestra las dos rectas.", m),
                "solucion": f"{cuerpo} Solución: ${ro(P(x, y))}$, el punto donde se cortan las rectas.", "dificultad": "M" if dif != "A" else "A"}
    fn.__name__ = f"s{sub}_metodo"
    return fn


def lectura(nombre, sub):
    @plantilla(f"Estima y luego calcula ({nombre})", f"Estima la solución en la gráfica y confírmala por {nombre}.", habilidad="Resolver problemas")
    def fn(r, F, dif):
        for _ in range(200):
            a1, b1, a2, b2 = r.choice([1, 2, 3]), r.choice([1, 2, -1]), r.choice([1, -1, 2]), r.choice([2, 3, -2])
            if a1 * b2 - a2 * b1 == 0:
                continue
            x, y = Q(r.randint(-5, 5), 2), Q(r.randint(-5, 5), 2)
            if x.denominator == 2 or y.denominator == 2:
                break
        e1, e2 = (a1, b1, a1 * x + b1 * y), (a2, b2, a2 * x + b2 * y)
        if e1[2].denominator != 1 or e2[2].denominator != 1:
            return None
        m = F(g_sist(e1, e2).figura())
        return {"enunciado": enun(f"El sistema ${ec(*e1)}$, ${ec(*e2)}$ tiene una solución que no cae en la cuadrícula.", m,
                                  ["Estima en la gráfica entre qué enteros están $x$ e $y$.", f"Resuelve por {nombre}."]),
                "solucion": sol(f"$x$ entre ${math.floor(x)}$ y ${math.floor(x) + 1}$; $y$ entre ${math.floor(y)}$ y ${math.floor(y) + 1}$ (aprox.)",
                                f"${ro(P(x, y))}$"),
                "dificultad": "A"}
    fn.__name__ = f"s{sub}_estima"
    return fn


def detecta(nombre, sub):
    @plantilla(f"Detecta el error ({nombre})", "Usa la gráfica para mostrar que la solución propuesta es incorrecta.", actividad="detecta_el_error", habilidad="Argumentar")
    def fn(r, F, dif):
        e1, e2, (x, y) = dat_sist(r, dif)
        mal = (y, x) if x != y else (x, -y if y else 1)
        if mal == (x, y):
            return None
        m = F(g_sist(e1, e2).figura())
        nom = r.choice(NOMBRES)
        return {"enunciado": enun(f"{nom} resolvió por {nombre} el sistema ${ec(*e1)}$, ${ec(*e2)}$ y obtuvo ${P(*mal)}$.", m),
                "solucion": f"La gráfica muestra que las rectas se cortan en ${ro(P(x, y))}$; ${P(*mal)}$ no cumple ambas ecuaciones "
                            f"(probablemente intercambió $x$ e $y$).", "dificultad": "M"}
    fn.__name__ = f"s{sub}_error"
    return fn


S04 = [metodo("sustitución", "04", "Se despeja una incógnita en una ecuación y se reemplaza en la otra."), lectura("sustitución", "04"), detecta("sustitución", "04")]
S05 = [metodo("igualación", "05", "Se despeja la misma incógnita en ambas ecuaciones y se igualan."), lectura("igualación", "05"), detecta("igualación", "05")]
S06 = [metodo("reducción", "06", "Se amplifican las ecuaciones para eliminar una incógnita al sumarlas."), lectura("reducción", "06"), detecta("reducción", "06")]


# ================================================================== 07 · Resolución de problemas
@plantilla("Dos planes que se igualan", "Usa la gráfica del sistema para responder el problema.", actividad="problema_rutinario", habilidad="Modelar")
def s07_planes(r, F, dif):
    for _ in range(100):
        b1, a1 = r.choice([0, 2000, 3000]), r.choice([1000, 1500, 2000])
        b2, a2 = r.choice([5000, 6000, 8000]), r.choice([500, 1000])
        if a1 > a2 and (b2 - b1) % (a1 - a2) == 0 and 2 <= (b2 - b1) // (a1 - a2) <= 8:
            break
    else:
        return None
    x = (b2 - b1) // (a1 - a2)
    y = b1 + a1 * x
    ymax = max(b1 + a1 * 10, b2 + a2 * 10)
    p = contexto((0, 10), (0, 2000 * (-(-ymax // 2000))), "horas", "costo (\\$)", px=1, py=2000, my=4000)
    p.curva(lambda t: b1 + a1 * t, dom=(0, 10), nombre="empresa A")
    p.curva(lambda t: b2 + a2 * t, dom=(0, 10), punteada=True, nombre="empresa B")
    m = F(p.figura())
    return {"enunciado": enun("Dos empresas arriendan herramientas: la gráfica muestra el costo según las horas.", m, ["Escribe el sistema de ecuaciones.",
            "¿Para cuántas horas cuestan lo mismo y cuánto?", "¿Qué empresa conviene para 10 horas?"]),
            "solucion": sol(f"${ro(f'y={b1}+{a1}x')}$, ${ro(f'y={b2}+{a2}x')}$".replace("y=0+", "y="), f"${ro(x)}$ horas, ${ro(y)}$ pesos",
                            ro("la empresa B")),
            "dificultad": "M"}


@plantilla("Entradas de niños y adultos", "Resuelve el problema con un sistema y verifica en la gráfica.", actividad="problema_rutinario", habilidad="Modelar")
def s07_entradas(r, F, dif):
    ad, ni = r.randint(2, 6), r.randint(2, 6)
    pa, pn = r.choice([3000, 4000, 5000]), r.choice([1000, 2000])
    tot, din = ad + ni, ad * pa + ni * pn
    p = contexto((0, tot + 1), (0, tot + 1), "adultos ($x$)", "niños ($y$)", px=1, py=1, mx=2, my=2)
    p.curva(lambda x: tot - x, dom=(0, tot), nombre=f"$x+y={tot}$")
    p.curva(lambda x: (din - pa * x) / pn, dom=(0, tot + 1), punteada=True, nombre=f"${pa}x+{pn}y={din}$")
    m = F(p.figura())
    return {"enunciado": enun(f"Un grupo de ${tot}$ personas pagó ${din}$ pesos en entradas: los adultos pagan ${pa}$ y los niños ${pn}$.", m,
                              ["¿Cuántos adultos y cuántos niños hay?", "Comprueba con las dos ecuaciones."]),
            "solucion": sol(f"${ro(ad)}$ adultos y ${ro(ni)}$ niños", f"${ad}+{ni}={tot}$ y ${pa}\\cdot{ad}+{pn}\\cdot{ni}={din}$"), "dificultad": "M"}


@plantilla("Encuentro de dos móviles", "Usa la gráfica para encontrar dónde y cuándo se encuentran.", actividad="problema_no_rutinario", habilidad="Resolver problemas")
def s07_encuentro(r, F, dif):
    d = r.choice([120, 150, 180])
    v1 = r.choice([40, 50, 60])
    v2 = r.choice([20, 30, 40])
    if d % (v1 + v2):
        return None
    t = d // (v1 + v2)
    p = contexto((0, d // v2 if d // v2 <= 8 else 6), (0, d), "tiempo (h)", "distancia a A (km)", px=1, py=30, my=60)
    p.curva(lambda x: v1 * x, dom=(0, d / v1), nombre="auto desde A")
    p.curva(lambda x: d - v2 * x, dom=(0, d / v2), punteada=True, nombre="auto desde B")
    m = F(p.figura())
    return {"enunciado": enun(f"Dos autos salen al mismo tiempo desde las ciudades A y B, separadas por ${d}$ km, uno hacia el otro.", m,
                              ["¿Después de cuántas horas se encuentran?", "¿A qué distancia de A?"]),
            "solucion": sol(f"${ro(t)}$ h", f"${ro(v1 * t)}$ km"), "dificultad": "A"}


PLANTILLAS = {
    "01": [s01_leer, s01_punto, s01_escribe],
    "02": [s02_clasifica, s02_paneles, s02_error],
    "03": [s03_paralela, s03_corte, s03_coinciden],
    "04": S04,
    "05": S05,
    "06": S06,
    "07": [s07_planes, s07_entradas, s07_encuentro],
}
