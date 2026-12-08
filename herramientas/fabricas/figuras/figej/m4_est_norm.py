"""4M-EST-NORM · Distribución normal: ejercicios con curvas sombreadas, densidades y gráficos de la binomial."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as Q

import est as E
from comun import NOMBRES, enun, plantilla, ro, sol
from datos_comun import N, barras, normal, tikz

ZT = [(Q(5, 10), "0{,}6915"), (Q(8, 10), "0{,}7881"), (Q(1), "0{,}8413"), (Q(12, 10), "0{,}8849"), (Q(15, 10), "0{,}9332"),
      (Q(2), "0{,}9772"), (Q(196, 100), "0{,}9750"), (Q(25, 10), "0{,}9938")]
VAR = [("Estatura (cm)", 165, 5), ("Puntaje", 500, 100), ("Masa (g)", 250, 10), ("Tiempo (min)", 40, 4), ("Nota", 50, 10)]


def dec(t):
    return float(t.replace("{,}", "."))


def fmt4(v):
    return f"{v:.4f}".replace(".", "{,}")


def caso(r):
    tx, mu, s = r.choice(VAR)
    z, p = r.choice([t for t in ZT if t[0] <= 2])
    return tx, mu, s, z, p


# ================================================================== 01 · Variable aleatoria continua y densidad
def densidad(pts, xr, yr, a=None, b=None, ticks_x=(), ticks_y=(), tx="x"):
    W, H = 5.6, 2.6
    kx, ky = W / (xr[1] - xr[0]), H / yr[1]
    X = lambda v: (v - xr[0]) * kx  # noqa: E731
    Y = lambda v: v * ky  # noqa: E731
    s = []
    if a is not None:
        def f(x):
            for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                if x1 <= x <= x2:
                    return y1 + (y2 - y1) * (x - x1) / (x2 - x1) if x2 != x1 else y2
            return 0
        xs_ = [a] + [x for x, _ in pts if a < x < b] + [b]
        poly = [(a, 0)] + [(x, f(x)) for x in xs_] + [(b, 0)]
        s.append("\\fill[naranjo!45] " + " -- ".join(f"({X(x):.2f},{Y(y):.2f})" for x, y in poly) + " -- cycle;")
    s.append("\\draw[azul, line width=1.1pt] " + " -- ".join(f"({X(x):.2f},{Y(y):.2f})" for x, y in pts) + ";")
    for t in ticks_x:
        s.append(f"\\draw ({X(t):.2f},0.07) -- ({X(t):.2f},-0.07) node[below, font=\\small] {{${N(t)}$}};")
    for t in ticks_y:
        s.append(f"\\draw[gray!40, dashed] (0,{Y(t):.2f}) -- ({W:.2f},{Y(t):.2f}); \\node[left, font=\\small] at (0,{Y(t):.2f}) {{${N(t)}$}};")
    s.append(f"\\draw[-latex] (0,0) -- ({W + 0.3:.2f},0) node[below left, yshift=-12pt, font=\\small] {{{tx}}};")
    s.append(f"\\draw[-latex] (0,0) -- (0,{H + 0.3:.2f}) node[above, font=\\small] {{densidad}};")
    return tikz(s)


@plantilla("Densidad uniforme", "Calcula probabilidades como áreas bajo la función de densidad.", habilidad="Representar")
def n01_uniforme(r, F, dif):
    L = r.choice([5, 10, 20])
    a = r.randint(1, L // 2)
    b = r.randint(a + 1, L)
    m = F(densidad([(0, 0), (0, Q(1, L)), (L, Q(1, L)), (L, 0)], (0, L), (0, Q(3, 2 * L)), a, b, ticks_x=sorted({0, a, b, L}), ticks_y=[Q(1, L)], tx="Espera (min)"))
    return {"enunciado": enun(f"El tiempo de espera de un bus se distribuye de forma uniforme entre $0$ y ${L}$ minutos, como muestra la densidad.", m,
            ["¿Por qué la altura es $\\tfrac{1}{" + str(L) + "}$?", f"Calcula la probabilidad de esperar entre ${a}$ y ${b}$ minutos (área sombreada)."]),
            "solucion": sol(f"el área total debe ser ${ro(1)}$: ${L}\\cdot\\tfrac{{1}}{{{L}}}=1$", f"${b - a}\\cdot\\tfrac{{1}}{{{L}}}={ro(N(Q(b - a, L)))}$"), "dificultad": "B" if dif == "B" else "M"}


@plantilla("Densidad triangular", "Usa áreas de triángulos y trapecios bajo la densidad.", habilidad="Resolver problemas")
def n01_triangular(r, F, dif):
    L = r.choice([2, 4])
    h = Q(2, L)
    c = Q(L, 2)
    m = F(densidad([(0, 0), (c, h), (L, 0)], (0, L), (0, h * Q(5, 4)), 0, c / 2, ticks_x=[0, c / 2, c, L], ticks_y=[h], tx="$x$"))
    return {"enunciado": enun("La función de densidad tiene forma de triángulo.", m, ["Comprueba que el área total es $1$.", f"Calcula la probabilidad sombreada $P(X\\le{N(c / 2)})$."]),
            "solucion": sol(f"$\\dfrac{{{L}\\cdot{N(h)}}}{{2}}={ro(1)}$", f"$\\dfrac{{{N(c / 2)}\\cdot{N(h / 2)}}}{{2}}={ro(N(c * h / 8))}$"), "dificultad": "M"}


@plantilla("Altura que falta en la densidad", "Encuentra la altura para que la función sea una densidad.", actividad="numero_que_falta", habilidad="Resolver problemas")
def n01_altura(r, F, dif):
    L = r.choice([4, 5, 8, 10])
    m = F(densidad([(0, 0), (0, 1), (L, 1), (L, 0)], (0, L), (0, Q(3, 2)), ticks_x=[0, L], ticks_y=[1], tx="$x$").replace("{$1$}", "{$k$}"))
    return {"enunciado": enun(f"La densidad es constante entre $0$ y ${L}$. ¿Qué valor debe tener la altura $k$? ¿Cuánto vale $P(X={L // 2})$?", m),
            "solucion": f"El área debe ser $1$: $k={ro(f'\\dfrac{{1}}{{{L}}}')}$. En una variable continua $P(X={L // 2})={ro(0)}$.", "dificultad": "M"}


# ================================================================== 04 · Normal estándar y tabla Z
@plantilla("Área en la normal estándar", "Usa el valor de la tabla y la simetría para calcular el área sombreada.", habilidad="Resolver problemas")
def n04_area(r, F, dif):
    z, p = r.choice([t for t in ZT if t[0] <= Q(15, 10)])
    tipo = r.choice(["mayor", "entre"])
    if tipo == "mayor":
        m = F(normal(0, 1, float(z), None, zs=True, marcas=[-3, -2, -1, 0, 1, 2, 3]))
        return {"enunciado": enun(f"Sabiendo que $P(Z\\le{N(z)})={p}$, calcula el área sombreada.", m),
                "solucion": f"$P(Z>{N(z)})=1-{p}={ro(fmt4(1 - dec(p)))}$", "dificultad": "M"}
    m = F(normal(0, 1, -float(z), float(z), zs=True))
    return {"enunciado": enun(f"Sabiendo que $P(Z\\le{N(z)})={p}$, calcula el área sombreada.", m),
            "solucion": f"$P(-{N(z)}<Z<{N(z)})=2\\cdot{p}-1={ro(fmt4(2 * dec(p) - 1))}$", "dificultad": "M"}


# ================================================================== 05 · Estandarización
@plantilla("Estandarizar y calcular", "Estandariza el valor y usa la tabla para calcular la probabilidad sombreada.", habilidad="Resolver problemas")
def n05_prob(r, F, dif):
    tx, mu, s, z, p = caso(r)
    x = mu + z * s
    m = F(normal(mu, s, None, float(x)))
    return {"enunciado": enun(f"La variable «{tx}» es normal con $\\mu={mu}$ y $\\sigma={s}$. Usa $P(Z\\le{N(z)})={p}$.", m, [f"Estandariza $x={N(x)}$.", "Calcula el área sombreada."]),
            "solucion": sol(f"$z=\\dfrac{{{N(x)}-{mu}}}{{{s}}}={ro(N(z))}$", f"${ro(p)}$"), "dificultad": "M"}


@plantilla("Comparar con puntajes z", "Estandariza cada resultado y decide cuál es mejor en su grupo.", habilidad="Argumentar")
def n05_comparar(r, F, dif):
    (m1, s1), (m2, s2) = (r.choice([60, 70]), r.choice([5, 10])), (r.choice([500, 600]), r.choice([50, 100]))
    z1, z2 = r.choice([1, Q(3, 2), 2]), r.choice([Q(1, 2), 1, Q(3, 2), 2])
    if z1 == z2:
        return None
    x1, x2 = m1 + z1 * s1, m2 + z2 * s2
    g1, g2 = normal(m1, s1, None, float(x1), marcas=[-2, 0, 2]), normal(m2, s2, None, float(x2), marcas=[-2, 0, 2])
    b1, b2 = g1.split("\n", 1)[1].rsplit("\n", 1)[0], g2.split("\n", 1)[1].rsplit("\n", 1)[0]
    m = F(E.tikz([b1, "\\node[font=\\small] at (3,2.9) {Prueba A};", "\\begin{scope}[shift={(0,-4.3)}]", b2, "\\node[font=\\small] at (3,2.9) {Prueba B};", "\\end{scope}"], scale=0.8))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} sacó ${N(x1)}$ en la prueba A ($\\mu={m1}$, $\\sigma={s1}$) y ${N(x2)}$ en la prueba B ($\\mu={m2}$, $\\sigma={s2}$). ¿En qué prueba le fue mejor respecto de su grupo?", m),
            "solucion": f"$z_A={N(z1)}$ y $z_B={N(z2)}$: le fue mejor en la {ro('prueba A' if z1 > z2 else 'prueba B')}.", "dificultad": "M"}


@plantilla("Valor a partir de z", "Despeja el valor de la variable a partir del puntaje z.", habilidad="Resolver problemas")
def n05_inversa(r, F, dif):
    tx, mu, s, z, p = caso(r)
    m = F(normal(mu, s, float(mu + z * s), None))
    return {"enunciado": enun(f"La variable «{tx}» es normal con $\\mu={mu}$ y $\\sigma={s}$. El área sombreada es ${fmt4(1 - dec(p))}$ y corresponde a $z={N(z)}$. ¿Desde qué valor comienza?", m),
            "solucion": f"$x=\\mu+z\\sigma={mu}+{N(z)}\\cdot{s}={ro(N(mu + z * s))}$", "dificultad": "M"}


# ================================================================== 06 · Aproximación de la binomial a la normal
def binom_barras(n, p):
    """Barras de la binomial entre mu-3,5sigma y mu+3,5sigma, con rótulos espaciados para que quepan."""
    sd = math.sqrt(n * p * (1 - p))
    lo, hi = max(0, int(n * p - 3.5 * sd)), min(n, int(n * p + 3.5 * sd) + 1)
    ks = list(range(lo, hi + 1))
    ps = [math.comb(n, k) * p ** k * (1 - p) ** (n - k) * 100 for k in ks]
    W, H = 6.4, 2.6
    top = max(ps)
    paso = next(v for v in (1, 2, 4, 5, 10, 20) if top / v <= 6)
    tope = paso * math.ceil(top / paso)
    w = W / len(ks)
    cada = max(1, math.ceil(len(ks) / 12))
    s = []
    v = 0
    while v <= tope + 1e-9:
        y = H * v / tope
        s.append(f"\\draw[gray!30, very thin] (0,{y:.2f}) -- ({W:.2f},{y:.2f}); \\node[left, font=\\small] at (0,{y:.2f}) {{${v}$}};")
        v += paso
    for i, (k, q) in enumerate(zip(ks, ps)):
        x = w * i
        s.append(f"\\fill[azul!45, draw=azul!80!black] ({x + 0.1 * w:.2f},0) rectangle ({x + 0.9 * w:.2f},{H * q / tope:.2f});")
        if k % cada == 0:
            s.append(f"\\node[below, font=\\small] at ({x + 0.5 * w:.2f},0) {{${k}$}};")
    s.append(f"\\draw[-latex] (0,0) -- ({W + 0.3:.2f},0) node[below left, yshift=-12pt, font=\\small] {{Éxitos}};")
    s.append(f"\\draw[-latex] (0,0) -- (0,{H + 0.3:.2f}) node[above, font=\\small] {{Probabilidad (\\%)}};")
    return tikz(s)


@plantilla("Parámetros de la normal que aproxima", "Calcula la media y la desviación estándar de la normal que aproxima a la binomial.", habilidad="Resolver problemas")
def n06_param(r, F, dif):
    n, p = r.choice([(16, Q(1, 2)), (36, Q(1, 2)), (25, Q(1, 5)), (100, Q(1, 2)), (48, Q(1, 4))])
    m = F(binom_barras(n, float(p)))
    mu, var = n * p, n * p * (1 - p)
    return {"enunciado": enun(f"El gráfico muestra la distribución binomial con $n={n}$ y $p={N(p)}$.", m, ["¿Se cumple $np\\ge5$ y $nq\\ge5$?", "Calcula $\\mu$ y $\\sigma$ de la normal que la aproxima."]),
            "solucion": sol(f"{ro('sí')}: $np={N(mu)}$, $nq={N(n - mu)}$", f"$\\mu={ro(N(mu))}$, $\\sigma=\\sqrt{{{N(var)}}}\\approx{ro(N(math.sqrt(var)))}$"), "dificultad": "M"}


@plantilla("¿Se puede aproximar?", "Decide si la binomial del gráfico se puede aproximar por una normal.", habilidad="Argumentar")
def n06_condicion(r, F, dif):
    n, p = r.choice([(10, Q(1, 10)), (12, Q(1, 6)), (40, Q(1, 2)), (50, Q(1, 5)), (20, Q(1, 20))])
    m = F(binom_barras(n, float(p)))
    ok = n * p >= 5 and n * (1 - p) >= 5
    return {"enunciado": enun(f"Binomial con $n={n}$ y $p={N(p)}$. ¿Es adecuado aproximarla por una normal? Relaciona tu respuesta con la forma del gráfico.", m),
            "solucion": f"$np={N(n * p)}$ y $nq={N(n * (1 - p))}$: " + (f"{ro('sí')}, y el gráfico es casi simétrico." if ok else f"{ro('no')}: $np<5$ y el gráfico es asimétrico."),
            "dificultad": "M"}


@plantilla("Probabilidad aproximada con la normal", "Aproxima la probabilidad binomial con la normal y la tabla.", habilidad="Resolver problemas")
def n06_prob(r, F, dif):
    n, p = r.choice([(100, Q(1, 2)), (36, Q(1, 2)), (64, Q(1, 2))])
    mu, s = n * p, math.sqrt(n * p * (1 - p))
    z, pz = r.choice([(Q(1), "0{,}8413"), (Q(2), "0{,}9772")])
    k = int(mu + z * Q(int(s)))
    m = F(binom_barras(n, float(p)))
    return {"enunciado": enun(f"Se lanza una moneda ${n}$ veces. Aproxima con la normal la probabilidad de obtener a lo más ${k}$ caras (usa $P(Z\\le{N(z)})={pz}$).", m),
            "solucion": f"$\\mu={N(mu)}$, $\\sigma={N(s)}$, $z=\\dfrac{{{k}-{N(mu)}}}{{{N(s)}}}={N(z)}$: $P\\approx{ro(pz)}$.", "dificultad": "A"}


# ================================================================== 07 · Intervalos de confianza para la media
def ic_tz(xb, e, lo, hi, tx):
    W = 6.0
    X = lambda v: (v - lo) * W / (hi - lo)  # noqa: E731
    s = [f"\\draw[-latex] (0,0) -- ({W + 0.3:.2f},0) node[below left, yshift=-12pt, font=\\small] {{{tx}}};",
         f"\\draw[azul, line width=2pt] ({X(xb - e):.2f},0.35) -- ({X(xb + e):.2f},0.35);",
         f"\\draw[azul, thick] ({X(xb - e):.2f},0.2) -- ({X(xb - e):.2f},0.5) ({X(xb + e):.2f},0.2) -- ({X(xb + e):.2f},0.5);",
         f"\\fill ({X(xb):.2f},0.35) circle (2.2pt) node[above=3pt, font=\\small] {{$\\bar x$}};"]
    bruto = (hi - lo) / 6
    paso = next(p for p in (0.5, 1, 2, 2.5, 4, 5, 10, 20, 25, 50, 100) if p >= bruto)
    v = math.ceil(lo / paso) * paso
    while v <= hi + 1e-9:
        s.append(f"\\draw ({X(v):.2f},0.07) -- ({X(v):.2f},-0.07) node[below, font=\\small] {{${N(v)}$}};")
        v += paso
    return tikz(s)


@plantilla("Calcular un intervalo de confianza", "Calcula el intervalo de confianza del 95 % y ubícalo en la recta.".replace("%", "\\%"), habilidad="Resolver problemas")
def n07_calc(r, F, dif):
    tx, mu, s = r.choice(VAR)
    n = r.choice([16, 25, 36, 64, 100])
    xb = mu + r.choice([-1, 0, 1]) * s // 5
    e = Q(196, 100) * s / int(math.sqrt(n))
    m = F(ic_tz(xb, float(e), mu - s, mu + s, tx))
    return {"enunciado": enun(f"Una muestra de ${n}$ datos de «{tx}» tiene media $\\bar x={N(xb)}$; se sabe que $\\sigma={s}$. La figura representa el intervalo. Calcúlalo con $z=1{{,}}96$.", m),
            "solucion": f"$E=1{{,}}96\\cdot\\dfrac{{{s}}}{{\\sqrt{{{n}}}}}\\approx{N(e)}$; intervalo ${ro(f'[{N(xb - e)};\\,{N(xb + e)}]')}$", "dificultad": "M"}


@plantilla("Leer un intervalo de confianza", "Lee el intervalo en la figura y obtén la media muestral y el margen de error.", habilidad="Representar")
def n07_leer(r, F, dif):
    xb = r.choice([40, 50, 60])
    e = r.choice([2, 3, 4])
    m = F(ic_tz(xb, e, xb - 12, xb + 12, "Tiempo (min)"))
    return {"enunciado": enun(f"La figura muestra un intervalo de confianza del 95\\,\\% para el tiempo medio: $[{xb - e};\\,{xb + e}]$.", m,
            ["¿Cuál es la media muestral?", "¿Cuál es el margen de error?", f"¿Es razonable pensar que la media poblacional es ${xb + e + 3}$?"]),
            "solucion": sol(f"${ro(xb)}$", f"${ro(e)}$", f"{ro('no')}: queda fuera del intervalo"), "dificultad": "B" if dif == "B" else "M"}


@plantilla("Detecta el error: olvidar dividir por la raíz de n", "Explica el error en el intervalo y corrígelo.", actividad="detecta_el_error", habilidad="Argumentar")
def n07_error(r, F, dif):
    tx, mu, s = r.choice(VAR)
    n = r.choice([16, 25, 100])
    xb = mu
    malo = Q(196, 100) * s
    bien = malo / int(math.sqrt(n))
    m = F(ic_tz(xb, float(malo), mu - 3 * s, mu + 3 * s, tx))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"Con $n={n}$, $\\bar x={xb}$ y $\\sigma={s}$, {nom} calculó el intervalo de la figura: ${xb}\\pm1{{,}}96\\cdot{s}$.", m),
            "solucion": f"El margen usa $\\dfrac{{\\sigma}}{{\\sqrt n}}$: $E=1{{,}}96\\cdot\\dfrac{{{s}}}{{{int(math.sqrt(n))}}}\\approx{N(bien)}$; intervalo ${ro(f'[{N(xb - bien)};\\,{N(xb + bien)}]')}$.",
            "dificultad": "M"}


# ================================================================== 08 · Problemas de aplicación
@plantilla("Cuántos superan un valor", "Calcula la probabilidad con la curva y estima cuántas personas cumplen la condición.", actividad="problema_rutinario", habilidad="Resolver problemas")
def n08_cuantos(r, F, dif):
    tx, mu, s, z, p = caso(r)
    tot = r.choice([200, 500, 1000])
    x = mu + z * s
    m = F(normal(mu, s, float(x), None))
    q = 1 - dec(p)
    return {"enunciado": enun(f"La variable «{tx}» es normal con $\\mu={mu}$ y $\\sigma={s}$. De ${tot}$ personas, ¿cuántas se espera que superen ${N(x)}$? Usa $P(Z\\le{N(z)})={p}$.", m),
            "solucion": f"$P(X>{N(x)})=1-{p}={fmt4(q)}$; ${tot}\\cdot{fmt4(q)}\\approx{ro(round(tot * q))}$ personas.", "dificultad": "M"}


@plantilla("Regla 68-95-99,7 en un problema", "Usa la regla empírica y la curva para responder.", actividad="problema_rutinario", habilidad="Resolver problemas")
def n08_regla(r, F, dif):
    tx, mu, s = r.choice(VAR)
    k = r.choice([1, 2])
    m = F(normal(mu, s, mu - k * s, mu + k * s))
    pct = {1: 68, 2: 95}[k]
    tot = r.choice([300, 600, 1000])
    return {"enunciado": enun(f"La variable «{tx}» es normal con $\\mu={mu}$ y $\\sigma={s}$. De ${tot}$ casos, ¿cuántos se espera en la zona sombreada? ¿Y por sobre ${mu + k * s}$?", m),
            "solucion": sol(f"${pct}\\%$ de ${tot}$: ${ro(round(tot * pct / 100))}$", f"$\\tfrac{{{100 - pct}}}{{2}}\\%$: ${ro(round(tot * (100 - pct) / 200))}$"), "dificultad": "M"}


@plantilla("Control de calidad", "Decide con la curva normal si el proceso cumple la norma.", actividad="problema_no_rutinario", habilidad="Modelar")
def n08_calidad(r, F, dif):
    mu, s = r.choice([(500, 4), (250, 2), (1000, 5)])
    z, p = r.choice([(Q(1), "0{,}8413"), (Q(15, 10), "0{,}9332"), (Q(2), "0{,}9772")])
    lim = mu - z * s
    tol = r.choice([2, 5])
    m = F(normal(mu, s, None, float(lim)))
    q = 1 - dec(p)
    return {"enunciado": enun(f"Una máquina llena envases con contenido normal de $\\mu={mu}$ ml y $\\sigma={s}$ ml. La norma exige que menos del ${tol}\\,\\%$ tenga menos de ${N(lim)}$ ml. Usa $P(Z\\le{N(z)})={p}$. ¿Cumple?", m),
            "solucion": f"$z=-{N(z)}$; $P(X<{N(lim)})={fmt4(q)}\\approx{N(100 * q, 2)}\\%$: " + (ro("cumple") if 100 * q < tol else ro("no cumple")) + ".", "dificultad": "A"}


PLANTILLAS = {
    "01": [n01_uniforme, n01_triangular, n01_altura],
    "04": [n04_area],
    "05": [n05_prob, n05_comparar, n05_inversa],
    "06": [n06_param, n06_condicion, n06_prob],
    "07": [n07_calc, n07_leer, n07_error],
    "08": [n08_cuantos, n08_regla, n08_calidad],
}
