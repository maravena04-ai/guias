"""8B-ALG-FUN · Relaciones y funciones: ejercicios con diagrama de flechas o gráfico.

En la temática 01 no se escribe «producto» ni «multiplica»: el producto cartesiano se enseña en la 02 y la guía
movería el ejercicio a esa temática (secuencia.py)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math

from comun import (A, NOMBRES, P, conj, enun, plano, plantilla, ro, sagital, sol)


def rel(r, funcion=None, nA=4, nB=4):
    """Relación de A en B como pares. funcion=True: cada elemento de A con una sola flecha."""
    for _ in range(300):
        A_ = sorted(r.sample(range(-2, 8), nA))
        B_ = sorted(r.sample(range(-2, 10), nB))
        if funcion:
            pares = [(a, r.choice(B_)) for a in A_]
        else:
            pares = [(a, r.choice(B_)) for a in A_]
            if funcion is False:
                a = r.choice(A_)
                otro = r.choice([b for b in B_ if (a, b) not in pares])
                pares.append((a, otro))
            elif r.random() < 0.3:
                pares = pares[:-1]
        pares = sorted(set(pares))
        rec = sorted({b for _, b in pares})
        if len(rec) >= 2 and len(rec) < len(B_):
            return A_, B_, pares
    raise RuntimeError


def es_funcion(A_, pares):
    return all(sum(1 for a, _ in pares if a == x) == 1 for x in A_)


# ================================================================== 01 · Relación: dominio, codominio y recorrido
@plantilla("Dominio, codominio y recorrido en un diagrama", "Lee en el diagrama de flechas el dominio, el codominio y el recorrido.")
def f01_sagital(r, F, dif):
    A_, B_, pares = rel(r, funcion=True)
    m = F(sagital(A_, B_, pares))
    return {"enunciado": enun("El diagrama muestra una relación de $A$ en $B$.", m, ["Escribe el dominio.", "Escribe el codominio.", "Escribe el recorrido."]),
            "solucion": sol(f"${ro(conj(A_))}$", f"${ro(conj(B_))}$", f"${ro(conj(sorted({b for _, b in pares})))}$"), "dificultad": "B"}


@plantilla("Relación en el plano cartesiano", "Escribe los pares de la relación y su dominio y recorrido.")
def f01_puntos(r, F, dif):
    A_, B_, pares = rel(r, funcion=None, nA=r.choice([4, 5]))
    pares = [(a, b) for a, b in pares if -1 <= b <= 6]
    if len(pares) < 3:
        return None
    p = plano((-3, 8), (-2, 7), ancho=4.6)
    for x, y in pares:
        p.punto(x, y)
    m = F(p.figura())
    pp = ", ".join(P(a, b) for a, b in pares)
    return {"enunciado": enun("Los puntos del gráfico forman una relación.", m, ["Escribe sus pares ordenados.", "¿Cuál es su dominio?", "¿Cuál es su recorrido?"]),
            "solucion": sol(f"$\\{{{ro(pp)}\\}}$", f"${ro(conj(sorted({a for a, _ in pares})))}$", f"${ro(conj(sorted({b for _, b in pares})))}$"),
            "dificultad": "M"}


@plantilla("Detecta el error: recorrido", "Explica el error al escribir el recorrido y corrígelo.", actividad="detecta_el_error", habilidad="Argumentar")
def f01_error(r, F, dif):
    A_, B_, pares = rel(r, funcion=True)
    m = F(sagital(A_, B_, pares))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} dice que el recorrido de esta relación es ${conj(B_)}$.", m),
            "solucion": f"Escribió el codominio. El recorrido son solo los elementos de $B$ a los que llega alguna flecha: "
                        f"${ro(conj(sorted({b for _, b in pares})))}$.", "dificultad": "M"}


# ================================================================== 02 · Producto cartesiano
@plantilla("Producto cartesiano en el plano", "Escribe el producto cartesiano $A\\times B$ que muestran los puntos.")
def f02_puntos(r, F, dif):
    A_ = sorted(r.sample(range(-2, 5), r.choice([2, 3])))
    B_ = sorted(r.sample(range(-2, 5), r.choice([2, 3])))
    p = plano((-3, 5), (-3, 5), ancho=4.0)
    for a in A_:
        for b in B_:
            p.punto(a, b)
    m = F(p.figura())
    pp = ", ".join(P(a, b) for a in A_ for b in B_)
    return {"enunciado": enun("Los puntos son todos los pares de $A\\times B$.", m, ["Escribe los conjuntos $A$ y $B$.", "Escribe $A\\times B$ por extensión.",
            "¿Cuántos elementos tiene?"]),
            "solucion": sol(f"$A={ro(conj(A_))}$, $B={ro(conj(B_))}$", f"$\\{{{ro(pp)}\\}}$", f"${ro(len(A_) * len(B_))}$"), "dificultad": "B" if len(A_) * len(B_) <= 6 else "M"}


@plantilla("¿Qué punto falta?", "Encuentra los pares de $A\\times B$ que faltan en el gráfico.", actividad="numero_que_falta", habilidad="Resolver problemas")
def f02_falta(r, F, dif):
    A_ = sorted(r.sample(range(-2, 5), 3))
    B_ = sorted(r.sample(range(-2, 5), 2))
    todos = [(a, b) for a in A_ for b in B_]
    faltan = r.sample(todos, r.choice([1, 2]))
    p = plano((-3, 5), (-3, 5), ancho=4.0)
    for a, b in todos:
        if (a, b) not in faltan:
            p.punto(a, b)
    m = F(p.figura())
    return {"enunciado": enun(f"Con $A={conj(A_)}$ y $B={conj(B_)}$, el gráfico debía mostrar $A\\times B$, pero faltan puntos. ¿Cuáles?", m),
            "solucion": "Faltan " + " y ".join(f"${ro(P(*f))}$" for f in sorted(faltan)) + ".", "dificultad": "M"}


@plantilla("Relación dentro de un producto cartesiano", "Marca qué pares de $A\\times B$ cumplen la condición.", habilidad="Representar")
def f02_condicion(r, F, dif):
    A_ = sorted(r.sample(range(0, 6), 3))
    B_ = sorted(r.sample(range(0, 6), 3))
    cond, ok = r.choice([("y>x", lambda a, b: b > a), ("y<x", lambda a, b: b < a), ("x+y=5", lambda a, b: a + b == 5),
                         ("y=x", lambda a, b: a == b)])
    sel = [(a, b) for a in A_ for b in B_ if ok(a, b)]
    if not sel:
        return None
    p = plano((-1, 6), (-1, 6), ancho=4.0)
    for a in A_:
        for b in B_:
            p.punto(a, b)
    m = F(p.figura())
    return {"enunciado": enun(f"El gráfico muestra $A\\times B$. ¿Qué pares cumplen ${cond}$? ¿Cuántos son?", m),
            "solucion": f"$\\{{{ro(', '.join(P(*s) for s in sel))}\\}}$: {ro(len(sel))} pares.", "dificultad": "A"}


# ================================================================== 03 · Imagen y preimagen
@plantilla("Imagen y preimagen en un diagrama", "Lee en el diagrama de flechas la imagen y las preimágenes pedidas.")
def f03_sagital(r, F, dif):
    A_, B_, pares = rel(r, funcion=True)
    a = r.choice(A_)
    b = max({y for _, y in pares}, key=lambda y: (sum(1 for _, t in pares if t == y), y))
    pre = sorted(x for x, y in pares if y == b)
    m = F(sagital(A_, B_, pares))
    return {"enunciado": enun("El diagrama representa la función $f$ de $A$ en $B$.", m, [f"¿Cuál es $f({a})$?", f"¿Cuáles son las preimágenes de ${b}$?"]),
            "solucion": sol(f"$f({a})={ro(dict(pares)[a])}$", f"${ro(', '.join(map(str, pre)))}$"), "dificultad": "B"}


@plantilla("Imagen y preimagen en un gráfico de tramos", "Lee en el gráfico la imagen y la preimagen pedidas.")
def f03_poli(r, F, dif):
    import algebra_graficos as AG
    xs, ys = AG.dat_poli(r)
    i, j = r.sample(range(5), 2)
    pre = [xs[k] for k in range(5) if ys[k] == ys[j]]
    if len(pre) != 1:
        return None
    m = F(AG.g_poli(xs, ys).figura())
    return {"enunciado": enun("Observa la gráfica de la función $f$.", m, [f"¿Cuánto vale $f({xs[i]})$?", f"¿Para qué $x$ se cumple $f(x)={ys[j]}$?"]),
            "solucion": sol(f"${ro(ys[i])}$", f"$x={ro(xs[j])}$"), "dificultad": "B" if dif == "B" else "M"}


@plantilla("Preimágenes con una recta horizontal", "Usa una recta horizontal para encontrar todas las preimágenes del valor pedido.", habilidad="Resolver problemas")
def f03_horizontal(r, F, dif):
    a = r.choice([1, -1])
    h, k = r.randint(-1, 2), r.randint(-3, 1) if a > 0 else r.randint(1, 4)
    d = r.choice([1, 2])
    y0 = k + a * d * d
    p = plano((-4, 5), (-4, 5))
    p.curva(lambda x: a * (x - h) ** 2 + k)
    m = F(p.figura())
    return {"enunciado": enun(f"Observa la gráfica de $f$. ¿Cuáles son las preimágenes de ${y0}$? ¿Cuál es la imagen de ${h}$?", m),
            "solucion": f"Preimágenes de ${y0}$: $x={ro(h - d)}$ y $x={ro(h + d)}$. $f({h})={ro(k)}$.", "dificultad": "M" if dif != "A" else "A"}


# ================================================================== 04 · Relación y función
@plantilla("¿Es función? Diagramas de flechas", "Decide cuál de los dos diagramas representa una función y explica por qué.", habilidad="Argumentar")
def f04_sagital(r, F, dif):
    A1, B1, p1 = rel(r, funcion=True)
    A2, B2, p2 = rel(r, funcion=False)
    sn = r.random() < 0.5
    (Aa, Ba, pa), (Ab, Bb, pb) = ((A1, B1, p1), (A2, B2, p2)) if sn else ((A2, B2, p2), (A1, B1, p1))
    def esc(tz, dx):
        return tz.replace("\\begin{tikzpicture}[font=\\small]", f"\\begin{{scope}}[xshift={dx}cm]").replace("\\end{tikzpicture}", "\\end{scope}")
    tz = ("\\begin{tikzpicture}[font=\\small]\n" + esc(sagital(Aa, Ba, pa, ("A", "B")), 0) + "\n"
          + esc(sagital(Ab, Bb, pb, ("C", "D")), 5.4) + "\n\\end{tikzpicture}")
    m = F(tz)
    cual = "la de $A$ en $B$" if sn else "la de $C$ en $D$"
    dup = [a for a in (A2) if sum(1 for x, _ in p2 if x == a) > 1][0]
    return {"enunciado": enun("Observa las relaciones de $A$ en $B$ y de $C$ en $D$. ¿Cuál es función?", m),
            "solucion": f"Es función {ro(cual)}: cada elemento de partida tiene una sola flecha. En la otra, ${dup}$ tiene dos imágenes.",
            "dificultad": "B"}


@plantilla("Prueba de la recta vertical", "Usa la prueba de la recta vertical para decidir qué gráficos representan funciones.", habilidad="Argumentar")
def f04_vertical(r, F, dif):
    mini = lambda: A.Plano((-4, 4), (-4, 4), ancho=2.9, marcas=(2, 2))  # noqa: E731
    si = [lambda q: q.curva(lambda x: abs(x) - 2), lambda q: q.curva(lambda x: 0.5 * x * x - 2), lambda q: q.curva(lambda x: 0.15 * x ** 3),
          lambda q: q.curva(lambda x: 2 - x)]
    no = [lambda q: (q.curva(lambda x: math.sqrt(max(0, 6.25 - x * x)) if abs(x) <= 2.5 else None),
                     q.curva(lambda x: -math.sqrt(max(0, 6.25 - x * x)) if abs(x) <= 2.5 else None)),
          lambda q: (q.curva(lambda x: math.sqrt(x + 3) if x >= -3 else None), q.curva(lambda x: -math.sqrt(x + 3) if x >= -3 else None)),
          lambda q: q.segmento((1, -4), (1, 4), "azul, line width=1.1pt")]
    nn = r.choice([1, 2])
    tipos = [True] * (4 - nn) + [False] * nn
    r.shuffle(tipos)
    sis, nos = r.sample(si, 4 - nn), r.sample(no, nn)
    planos = []
    for t in tipos:
        q = mini()
        (sis.pop() if t else nos.pop())(q)
        planos.append(q)
    m = F(A.paneles(planos))
    resp = ", ".join(n for n, t in zip(["I", "II", "III", "IV"], tipos) if t)
    return {"enunciado": enun("¿Cuáles de los gráficos I a IV representan una función de $x$?", m),
            "solucion": f"{ro(resp)}. En los demás, alguna recta vertical corta al gráfico en más de un punto.", "dificultad": "M"}


@plantilla("Completa para que sea función", "Indica qué flecha sobra o falta para que la relación sea función.", habilidad="Argumentar")
def f04_arregla(r, F, dif):
    A_, B_, pares = rel(r, funcion=False)
    dup = [a for a in A_ if sum(1 for x, _ in pares if x == a) > 1]
    sin = [a for a in A_ if all(x != a for x, _ in pares)]
    m = F(sagital(A_, B_, pares))
    s = f"${dup[0]}$ tiene dos flechas: hay que {ro('quitar una de ellas')}"
    if sin:
        s += f", y ${sin[0]}$ no tiene flecha: {ro('hay que agregarle una')}"
    return {"enunciado": enun("Esta relación de $A$ en $B$ no es función. ¿Qué cambio harías para que lo sea? Explica.", m),
            "solucion": s + ".", "dificultad": "M" if not sin else "A"}


# ================================================================== 05 · Notación y evaluación de funciones
@plantilla("Evalúa con la gráfica", "Usa la gráfica para calcular las expresiones con notación de función.", habilidad="Resolver problemas")
def f05_expresion(r, F, dif):
    import algebra_graficos as AG
    xs, ys = AG.dat_poli(r)
    f = dict(zip(xs, ys))
    a, b = r.sample(xs, 2)
    m = F(AG.g_poli(xs, ys).figura())
    return {"enunciado": enun("Observa la gráfica de $f$.", m, [f"Calcula $f({a})+f({b})$.", f"Calcula $f({a})-f({b})$.", f"Calcula $2f({b})$."]),
            "solucion": sol(f"${f[a]}+{'(' + str(f[b]) + ')' if f[b] < 0 else f[b]}={ro(f[a] + f[b])}$",
                            f"${f[a]}-{'(' + str(f[b]) + ')' if f[b] < 0 else f[b]}={ro(f[a] - f[b])}$", f"$2\\cdot{'(' + str(f[b]) + ')' if f[b] < 0 else f[b]}={ro(2 * f[b])}$"),
            "dificultad": "M"}


@plantilla("Fórmula y gráfica", "Comprueba con la fórmula los valores que se leen en la gráfica.", actividad="practica", habilidad="Resolver problemas")
def f05_formula(r, F, dif):
    m_, n = r.choice([1, 2, -1, -2]), r.randint(-3, 3)
    p = plano((-5, 5), (-5, 5))
    p.curva(lambda x: m_ * x + n)
    m = F(p.figura())
    xs = [x for x in range(-4, 5) if abs(m_ * x + n) <= 4]
    a = r.choice(xs)
    fx = f"f(x)={'' if m_ == 1 else ('-' if m_ == -1 else m_)}x{'+' + str(n) if n > 0 else (str(n) if n < 0 else '')}"
    return {"enunciado": enun(f"La gráfica corresponde a ${fx}$.", m, [f"Lee en la gráfica $f({a})$.", f"Calcula $f({a})$ con la fórmula.", "¿Coinciden?"]),
            "solucion": sol(f"${ro(m_ * a + n)}$", f"$f({a})={ro(m_ * a + n)}$", ro("Sí")), "dificultad": "B"}


@plantilla("¿Qué afirmación es correcta?", "Decide si cada afirmación sobre la función es verdadera o falsa, usando la gráfica.", habilidad="Argumentar")
def f05_vf(r, F, dif):
    import algebra_graficos as AG
    xs, ys = AG.dat_poli(r)
    f = dict(zip(xs, ys))
    a, b, c = r.sample(xs, 3)
    af = [(f"$f({a})={f[a]}$", True), (f"$f({b})={f[b] + r.choice([1, -1])}$", False),
          (f"$f({a})>f({c})$", f[a] > f[c])]
    r.shuffle(af)
    m = F(AG.g_poli(xs, ys).figura())
    return {"enunciado": enun("Observa la gráfica de $f$ y decide si es verdadera o falsa cada afirmación.", m, [t for t, _ in af]),
            "solucion": sol(*[ro("V" if v else "F") for _, v in af]), "dificultad": "M"}


# ================================================================== 06 · Tablas y gráficos de funciones
@plantilla("De la gráfica a la tabla", "Lee en la gráfica los valores de $f(x)$ y escríbelos como pares ordenados.")
def f06_tabla(r, F, dif):
    import algebra_graficos as AG
    xs, ys = AG.dat_poli(r)
    m = F(AG.g_poli(xs, ys).figura())
    return {"enunciado": enun(f"Escribe los pares $(x,f(x))$ para $x={', '.join(map(str, xs))}$.", m),
            "solucion": ", ".join(f"${ro(P(x, y))}$" for x, y in zip(xs, ys)) + ".", "dificultad": "B"}


@plantilla("Lee un gráfico en contexto", "Lee la gráfica y responde las preguntas del contexto.", actividad="problema_rutinario", habilidad="Modelar")
def f06_ctx(r, F, dif):
    temps = [r.randint(4, 8)]
    for _ in range(6):
        temps.append(max(0, min(24, temps[-1] + r.choice([-2, 0, 2, 3, 4]))))
    if len(set(temps)) < 4 or max(temps) == temps[0]:
        return None
    horas = [6, 8, 10, 12, 14, 16, 18]
    p = A.Plano((6, 18), (0, 26), ux=5.0 / 12, uy=3.6 / 26, paso=(2, 2), marcas=(2, 4), titulos=("hora", "temperatura (°C)"))
    p.curva(lambda x: next((temps[i] + (temps[i + 1] - temps[i]) * (x - horas[i]) / 2 for i in range(6) if horas[i] <= x <= horas[i + 1]), None),
            dom=(6, 18))
    for h, t in zip(horas, temps):
        p.punto(h, t)
    m = F(p.figura())
    mx = max(temps)
    hm = [h for h, t in zip(horas, temps) if t == mx]
    return {"enunciado": enun("La gráfica muestra la temperatura de un día entre las 6 y las 18 horas.", m, ["¿Qué temperatura había a las 10 horas?",
            "¿Cuál fue la temperatura máxima y a qué hora?", "¿Cuántos grados subió entre las 6 y las 18 horas?"]),
            "solucion": sol(f"${ro(temps[2])}$ °C", f"${ro(mx)}$ °C a las ${ro(hm[0])}$ h", f"${ro(temps[-1] - temps[0])}$ °C"), "dificultad": "M"}


@plantilla("¿Qué tabla corresponde al gráfico?", "Decide qué tabla corresponde al gráfico y explica la diferencia con la otra.", habilidad="Argumentar")
def f06_cual(r, F, dif):
    import algebra_graficos as AG
    xs, ys = AG.dat_poli(r)
    m = F(AG.g_poli(xs, ys).figura())
    k = r.randrange(5)
    ys2 = list(ys)
    ys2[k] += r.choice([1, -1])
    t1 = ", ".join(P(x, y) for x, y in zip(xs, ys))
    t2 = ", ".join(P(x, y) for x, y in zip(xs, ys2))
    buena = r.choice(["A", "B"])
    ta, tb = (t1, t2) if buena == "A" else (t2, t1)
    return {"enunciado": enun(f"Tabla A: ${ta}$. Tabla B: ${tb}$. ¿Cuál corresponde al gráfico?", m),
            "solucion": f"{ro('La tabla ' + buena)}. La otra dice $f({xs[k]})={ys2[k]}$, pero en el gráfico $f({xs[k]})={ys[k]}$.", "dificultad": "M"}


PLANTILLAS = {
    "01": [f01_sagital, f01_puntos, f01_error],
    "02": [f02_puntos, f02_falta, f02_condicion],
    "03": [f03_sagital, f03_poli, f03_horizontal],
    "04": [f04_sagital, f04_vertical, f04_arregla],
    "05": [f05_expresion, f05_formula, f05_vf],
    "06": [f06_tabla, f06_ctx, f06_cual],
}
