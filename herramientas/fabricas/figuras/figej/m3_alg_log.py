"""3M-ALG-LOG · Función logarítmica: ejercicios con la curva logarítmica y su relación con la exponencial."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as Q

from comun import (A, NOMBRES, D, P, T, contexto, enun, plano, plantilla, ro, sol)


def flog(b, h=0, k=0):
    return lambda x: math.log(x - h, b) + k if x - h > 0 else None


def g_log(b, h=0, k=0, xr=(-2, 9), yr=(-4, 4), puntos=(), asintota=True, ancho=4.6):
    p = plano(xr, yr, ancho=ancho)
    p.curva(flog(b, h, k))
    if asintota and h != 0:
        p.asintota(x=float(h))
    for q in puntos:
        p.punto(*q)
    return p


def lg(b, h=0, k=0, lhs="f(x)"):
    arg = "x" if h == 0 else (f"x-{h}" if h > 0 else f"x+{-h}")
    s = f"\\log_{{{T(b)}}}({arg})" if h else f"\\log_{{{T(b)}}}x"
    if k:
        s += ("+" if k > 0 else "-") + str(abs(k))
    return f"{lhs}={s}"


def pts_log(b, h=0, k=0, xmax=9):
    out = []
    for e in range(-3, 6):
        x = Q(b) ** e + h
        if x.denominator == 1 and x <= xmax and x > h:
            out.append((int(x), e + k))
    return out


# ================================================================== 01 · Concepto de logaritmo y condiciones de existencia
@plantilla("Logaritmos leídos en la gráfica", "Usa los puntos de la curva $y=\\log_b x$ para calcular los logaritmos.", habilidad="Resolver problemas")
def l01_valores(r, F, dif):
    b = r.choice([2, 3])
    pts = pts_log(b)
    m = F(g_log(b, puntos=pts).figura())
    a, c = r.sample(pts, 2)
    return {"enunciado": enun(f"La curva es $y=\\log_{{{b}}}x$ y pasa por los puntos marcados.", m, [f"¿Cuánto vale $\\log_{{{b}}}{a[0]}$?",
            f"¿Cuánto vale $\\log_{{{b}}}{c[0]}$?", f"Escribe ${b}^{{{c[1]}}}={c[0]}$ como logaritmo."]),
            "solucion": sol(f"${ro(a[1])}$", f"${ro(c[1])}$", f"${ro(f'\\log_{{{b}}}{c[0]}={c[1]}')}$"), "dificultad": "B"}


@plantilla("¿Por qué no existe?", "Usa la gráfica para explicar por qué no existe el logaritmo pedido.", habilidad="Argumentar")
def l01_existe(r, F, dif):
    b = r.choice([2, 3, 10])
    v = r.choice([0, -1, -2, -4])
    m = F(g_log(b, xr=(-4, 9) if b != 10 else (-4, 10)).figura())
    return {"enunciado": enun(f"La curva es $y=\\log_{{{b}}}x$. ¿Existe $\\log_{{{b}}}({v})$? Explica con la gráfica y con la definición.".replace("(0)", "0"), m),
            "solucion": f"{ro('No existe')}: la curva solo está a la derecha del eje $Y$ ($x>0$); además no hay exponente $y$ con ${b}^y={v}$.", "dificultad": "M"}


@plantilla("Exponencial y logaritmo en el mismo plano", "Usa la simetría entre $y=b^x$ y $y=\\log_b x$ para responder.", habilidad="Representar")
def l01_simetria(r, F, dif):
    b = r.choice([2, 3])
    p = plano((-3, 9), (-3, 9), ancho=4.6)
    p.curva(lambda x: b ** x, punteada=True, nombre=f"$y={b}^x$")
    p.curva(flog(b), nombre=f"$y=\\log_{{{b}}}x$")
    p.curva(lambda x: x, grosor=0.4, color="gris", nombre="$y=x$")
    e = r.choice([1, 2] if b == 3 else [1, 2, 3])
    p.punto(e, b ** e, f"${P(e, b ** e)}$")
    m = F(p.figura())
    return {"enunciado": enun(f"El punto marcado está en $y={b}^x$.", m, [f"¿Qué punto le corresponde en $y=\\log_{{{b}}}x$?", f"¿Cuánto vale $\\log_{{{b}}}{b ** e}$?"]),
            "solucion": sol(f"${ro(P(b ** e, e))}$", f"${ro(e)}$"), "dificultad": "M"}


# ================================================================== 02 · Función logarítmica básica
@plantilla("Base del logaritmo desde la gráfica", "Encuentra la base de la función logarítmica con el punto marcado.", habilidad="Resolver problemas")
def l02_base(r, F, dif):
    b = r.choice([2, 3, 4, Q(1, 2)])
    pts = [q for q in pts_log(b) if q[1] in (1, -1)]
    if not pts:
        return None
    q = pts[0]
    m = F(g_log(b, puntos=[q] + [(1, 0)]).figura())
    return {"enunciado": enun("La curva es $f(x)=\\log_b x$ y pasa por los puntos marcados.", m, ["¿Por qué todas las funciones $\\log_b x$ pasan por $(1,0)$?",
            "¿Cuánto vale $b$?"]),
            "solucion": sol("porque $b^0=1$", f"$\\log_b {q[0]}={q[1]}\\Rightarrow b={ro(T(b))}$"), "dificultad": "M"}


@plantilla("Creciente o decreciente", "Decide si cada función logarítmica es creciente o decreciente y relaciónalo con su base.", habilidad="Argumentar")
def l02_monotonia(r, F, dif):
    b1, b2 = r.choice([2, 3]), r.choice([Q(1, 2), Q(1, 3)])
    if r.random() < 0.5:
        b1, b2 = b2, b1
    p = plano((-1, 9), (-4, 4), ancho=4.6)
    p.curva(flog(float(b1)), nombre="$f$")
    p.curva(flog(float(b2)), punteada=True, nombre="$g$")
    m = F(p.figura())
    return {"enunciado": enun("Las curvas son $f(x)=\\log_a x$ y $g(x)=\\log_b x$.", m, ["¿Cuál es creciente?", "¿Qué puedes decir de $a$ y de $b$?"]),
            "solucion": sol(f"${ro('f' if b1 > 1 else 'g')}$", f"{'$a>1$ y $0<b<1$' if b1 > 1 else '$0<a<1$ y $b>1$'}: $" + ro(f"a={T(b1)},\\ b={T(b2)}") + "$"),
            "dificultad": "M"}


@plantilla("Evaluar con la gráfica", "Lee en la gráfica las imágenes y preimágenes pedidas.")
def l02_lee(r, F, dif):
    b = r.choice([2, 3])
    pts = pts_log(b)
    m = F(g_log(b).figura())
    a, c = r.sample(pts, 2)
    return {"enunciado": enun(f"La curva es $f(x)=\\log_{{{b}}}x$.", m, [f"¿Cuánto vale $f({a[0]})$?", f"¿Para qué $x$ se cumple $f(x)={c[1]}$?"]),
            "solucion": sol(f"${ro(a[1])}$", f"$x={ro(c[0])}$"), "dificultad": "B"}


# ================================================================== 03 · Propiedades de los logaritmos
@plantilla("Propiedad del producto con la gráfica", "Comprueba la propiedad del producto con valores leídos en la gráfica.", habilidad="Resolver problemas")
def l03_producto(r, F, dif):
    pts = pts_log(2, xmax=16)
    m = F(g_log(2, xr=(-1, 17), yr=(-2, 5), puntos=[q for q in pts if q[0] <= 16]).figura())
    a, c = r.sample([2, 4, 8], 2)
    if a * c > 16:
        a, c = 2, r.choice([2, 4, 8])
    return {"enunciado": enun("La curva es $y=\\log_2 x$.", m, [f"Lee $\\log_2 {a}$ y $\\log_2 {c}$.", f"Calcula $\\log_2({a}\\cdot{c})$ con la propiedad del producto.",
            "Comprueba en la gráfica."]),
            "solucion": sol(f"${ro(int(math.log2(a)))}$ y ${ro(int(math.log2(c)))}$", f"${int(math.log2(a))}+{int(math.log2(c))}={ro(int(math.log2(a * c)))}$",
                            f"el punto ${P(a * c, int(math.log2(a * c)))}$ está en la curva"),
            "dificultad": "M"}


@plantilla("Propiedad del cociente con la gráfica", "Usa la gráfica y la propiedad del cociente para calcular.", habilidad="Resolver problemas")
def l03_cociente(r, F, dif):
    b = r.choice([2, 3])
    pts = pts_log(b)
    m = F(g_log(b, puntos=pts).figura())
    big, small = max(q[0] for q in pts), [q[0] for q in pts if q[0] > 1][0]
    return {"enunciado": enun(f"La curva es $y=\\log_{{{b}}}x$.", m, [f"Calcula $\\log_{{{b}}}\\dfrac{{{big}}}{{{small}}}$ restando valores leídos en la gráfica.",
            "Comprueba calculando el cociente primero."]),
            "solucion": sol(f"${int(round(math.log(big, b)))}-{int(round(math.log(small, b)))}={ro(int(round(math.log(big / small, b))))}$",
                            f"$\\dfrac{{{big}}}{{{small}}}={big // small}$ y $\\log_{{{b}}}{big // small}={int(round(math.log(big / small, b)))}$"),
            "dificultad": "M"}


@plantilla("Propiedad de la potencia con la gráfica", "Compara las dos curvas usando la propiedad de la potencia.", habilidad="Argumentar")
def l03_potencia(r, F, dif):
    n = r.choice([2, 3])
    p = plano((-1, 9), (-3, 9), ancho=4.6)
    p.curva(flog(2), nombre="$y=\\log_2 x$")
    p.curva(lambda x: math.log2(x ** n) if x > 0 else None, punteada=True, nombre=f"$y=\\log_2 x^{n}$")
    m = F(p.figura())
    return {"enunciado": enun("Observa las dos curvas.", m, [f"¿Cuánto valen ambas en $x=4$?", "¿Qué relación hay entre ellas? Explícala con una propiedad."]),
            "solucion": sol(f"$2$ y ${ro(2 * n)}$", f"$\\log_2 x^{n}={ro(f'{n}\\log_2 x')}$: la segunda vale el {['', '', 'doble', 'triple'][n]}"), "dificultad": "A"}


# ================================================================== 04 · Cambio de base, logaritmo decimal y natural
@plantilla("Logaritmo decimal en la gráfica", "Estima en la gráfica de $y=\\log x$ y compara con la calculadora.", habilidad="Representar")
def l04_decimal(r, F, dif):
    p = plano((0, 100), (-1, 3), ancho=5.0, alto_max=3.2)
    p.paso = (10, 0.5)
    p.marcas = (20, 1)
    p.curva(lambda x: math.log10(x) if x > 0 else None)
    for q in (1, 10, 100):
        p.punto(q, math.log10(q))
    m = F(p.figura())
    v = r.choice([20, 50, 80])
    return {"enunciado": enun("La curva es $y=\\log x$ (base $10$) y están marcados los puntos de $x=1$, $x=10$ y $x=100$.", m,
                              ["¿Cuánto vale $\\log 10$? ¿Y $\\log 100$?", f"Estima $\\log {v}$ con la gráfica."]),
            "solucion": sol(f"${ro('1')}$ y ${ro('2')}$", f"$\\log {v}\\approx{ro(D(round(math.log10(v), 2)))}$"), "dificultad": "M"}


@plantilla("Cambio de base con dos curvas", "Usa el cambio de base para relacionar las dos curvas.", habilidad="Argumentar")
def l04_cambio(r, F, dif):
    b, c = r.choice([(4, 2), (9, 3), (8, 2)])
    p = plano((-1, 17), (-2, 5), ancho=4.8)
    p.curva(flog(c), nombre=f"$y=\\log_{{{c}}}x$")
    p.curva(flog(b), punteada=True, nombre=f"$y=\\log_{{{b}}}x$")
    m = F(p.figura())
    k = round(math.log(b, c))
    x = c ** k * (c if c ** (k + 1) <= 16 else 1)
    return {"enunciado": enun("Observa las dos curvas.", m, [f"Escribe $\\log_{{{b}}}x$ usando logaritmos en base ${c}$.", f"Calcula $\\log_{{{b}}}{x}$ y compruébalo en la gráfica."]),
            "solucion": sol(f"$\\log_{{{b}}}x={ro(f'\\dfrac{{\\log_{{{c}}}x}}{{{k}}}')}$", f"$\\log_{{{b}}}{x}={ro(D(round(math.log(x, b), 3)))}$"), "dificultad": "A"}


@plantilla("Logaritmo natural", "Lee la gráfica de $y=\\ln x$ y responde.", habilidad="Representar")
def l04_natural(r, F, dif):
    p = plano((-1, 9), (-3, 3), ancho=4.6)
    p.curva(lambda x: math.log(x) if x > 0 else None)
    p.punto(1, 0, "$(1,0)$")
    p.punto(math.e, 1, "$(e,1)$")
    m = F(p.figura())
    v = r.choice([2, 5, 7])
    return {"enunciado": enun("La curva es $y=\\ln x$ (base $e$).", m, ["¿Por qué pasa por $(e,1)$?", f"Estima $\\ln {v}$ con la gráfica."]),
            "solucion": sol("porque $\\ln e=1$", f"$\\ln {v}\\approx{ro(D(round(math.log(v), 2)))}$"), "dificultad": "M"}


# ================================================================== 05 · Transformaciones
@plantilla("Traslación de la curva logarítmica", "Compara la curva con $y=\\log_2 x$ (segmentada) y escribe la función.", habilidad="Modelar")
def l05_traslada(r, F, dif):
    h, k = r.choice([0, 1, 2, -1]), r.choice([0, 1, 2, -1, -2])
    if h == 0 and k == 0:
        return None
    p = plano((-2, 9), (-4, 5), ancho=4.6)
    p.curva(flog(2, h, k), nombre="$f$")
    p.curva(flog(2), punteada=True, nombre="$y=\\log_2 x$")
    if h:
        p.asintota(x=float(h))
    m = F(p.figura())
    return {"enunciado": enun("La curva $f$ se obtiene trasladando $y=\\log_2 x$.", m, ["Describe la traslación.", "Escribe $f(x)$."]),
            "solucion": sol(ro(", ".join(t for t in ((f"{abs(h)} a la {'derecha' if h > 0 else 'izquierda'}" if h else ""),
                                                      (f"{abs(k)} hacia {'arriba' if k > 0 else 'abajo'}" if k else "")) if t)), f"${ro(lg(2, h, k))}$"),
            "dificultad": "M"}


@plantilla("Parámetro k con un punto", "Usa el punto marcado para encontrar $k$ en $f(x)=\\log_3 x+k$.", actividad="practica", habilidad="Resolver problemas")
def l05_k(r, F, dif):
    k = r.choice([1, 2, -1, -2])
    x0 = r.choice([1, 3, 9])
    y0 = int(round(math.log(x0, 3))) + k
    p = g_log(3, 0, k, yr=(-4, 5))
    p.punto(x0, y0, f"${P(x0, y0)}$")
    m = F(p.figura())
    return {"enunciado": enun("La curva es $f(x)=\\log_3 x+k$ y pasa por el punto marcado. ¿Cuánto vale $k$?", m),
            "solucion": f"${y0}=\\log_3 {x0}+k={int(round(math.log(x0, 3)))}+k$, así que $k={ro(k)}$.", "dificultad": "B" if dif == "B" else "M"}


@plantilla("Reflexión de la curva logarítmica", "Identifica la transformación que lleva $f$ a $g$.", habilidad="Argumentar")
def l05_refleja(r, F, dif):
    tipo = r.choice(["x", "y"])
    p = plano((-9, 9) if tipo == "y" else (-1, 9), (-4, 4), ancho=4.6)
    p.curva(flog(2), nombre="$f$")
    p.curva((lambda x: -math.log2(x) if x > 0 else None) if tipo == "x" else (lambda x: math.log2(-x) if x < 0 else None), punteada=True, nombre="$g$")
    m = F(p.figura())
    return {"enunciado": enun("La curva $f$ es $f(x)=\\log_2 x$.", m, ["¿Qué transformación lleva $f$ a $g$?", "Escribe $g(x)$."]),
            "solucion": sol(ro("reflexión respecto del eje X" if tipo == "x" else "reflexión respecto del eje Y"),
                            f"${ro('g(x)=-\\log_2 x' if tipo == 'x' else 'g(x)=\\log_2(-x)')}$"), "dificultad": "A"}


# ================================================================== 06 · Dominio, asíntota e intersecciones
@plantilla("Dominio y asíntota en la gráfica", "Lee en la gráfica el dominio, la asíntota y el corte con el eje $X$.")
def l06_lee(r, F, dif):
    b = r.choice([2, 3])
    h = r.choice([-2, -1, 1, 2, 3])
    p = g_log(b, h, xr=(min(-3, h - 1), 9))
    m = F(p.figura())
    return {"enunciado": enun(f"La curva es ${lg(b, h)}$ y la recta segmentada es su asíntota.", m, ["¿Cuál es el dominio?", "¿Cuál es la asíntota?",
            "¿En qué punto corta al eje $X$?"]),
            "solucion": sol(f"${ro(f'x>{h}')}$", f"${ro(f'x={h}')}$", f"${ro(P(h + 1, 0))}$"), "dificultad": "B" if dif == "B" else "M"}


@plantilla("Corte con el eje Y", "Decide si la curva corta al eje $Y$ y, si lo hace, calcula dónde.", habilidad="Resolver problemas")
def l06_ejey(r, F, dif):
    b = 2
    h = r.choice([-1, -2, -4, 1, 2])
    p = g_log(b, h, xr=(min(-5, h - 1), 9))
    m = F(p.figura())
    if h < 0:
        s = f"Sí: $f(0)=\\log_2 {-h}={ro(D(round(math.log2(-h), 3)))}$, el punto ${ro(P(0, round(math.log2(-h))) if (-h) in (1, 2, 4) else '(0,' + D(round(math.log2(-h), 3)) + ')')}$."
    else:
        s = f"{ro('No')}: $x=0$ no está en el dominio ($x>{h}$)."
    return {"enunciado": enun(f"La curva es ${lg(b, h)}$. ¿Corta al eje $Y$?", m), "solucion": s, "dificultad": "M"}


@plantilla("Detecta el error: dominio", "Explica el error sobre el dominio y corrígelo.", actividad="detecta_el_error", habilidad="Argumentar")
def l06_error(r, F, dif):
    h = r.choice([2, 3, -2])
    m = F(g_log(2, h, xr=(min(-3, h - 1), 9)).figura())
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} dice que el dominio de ${lg(2, h)}$ es $x>0$, como el de $\\log_2 x$.", m),
            "solucion": f"El argumento debe ser positivo: $x{'-' if h > 0 else '+'}{abs(h)}>0$, así que el dominio es ${ro(f'x>{h}')}$ (la asíntota se trasladó).",
            "dificultad": "M"}


# ================================================================== 07 · Ecuaciones logarítmicas
@plantilla("Ecuación logarítmica con la gráfica", "Resuelve la ecuación con la gráfica y compruébala con la definición.", habilidad="Resolver problemas")
def l07_lee(r, F, dif):
    b = r.choice([2, 3])
    pts = [q for q in pts_log(b) if q[1] > 0]
    x0, y0 = r.choice(pts)
    p = g_log(b)
    p.curva(lambda x: y0, punteada=True, grosor=0.6)
    m = F(p.figura())
    return {"enunciado": enun(f"La curva es $y=\\log_{{{b}}}x$ y la recta segmentada es $y={y0}$.", m, [f"Resuelve $\\log_{{{b}}}x={y0}$ con la gráfica.",
            "Comprueba con la definición de logaritmo."]),
            "solucion": sol(f"$x={ro(x0)}$", f"${b}^{{{y0}}}={x0}$"), "dificultad": "B"}


@plantilla("Ecuación con traslación", "Resuelve la ecuación y verifica que la solución esté en el dominio.", actividad="practica", habilidad="Resolver problemas")
def l07_tras(r, F, dif):
    h = r.choice([1, 2, -1])
    y0 = r.choice([1, 2])
    x0 = 2 ** y0 + h
    p = g_log(2, h, xr=(-2, 9))
    p.curva(lambda x: y0, punteada=True, grosor=0.6)
    m = F(p.figura())
    return {"enunciado": enun(f"Resuelve ${lg(2, h, lhs='').lstrip('=')}={y0}$. La gráfica muestra la curva y la recta $y={y0}$.", m),
            "solucion": f"$x{'-' if h > 0 else '+'}{abs(h)}=2^{{{y0}}}={2 ** y0}$, así que $x={ro(x0)}$ (cumple $x>{h}$, como se ve en la gráfica).",
            "dificultad": "M"}


@plantilla("Dos curvas logarítmicas que se cortan", "Encuentra en la gráfica el punto de corte y comprueba.", habilidad="Resolver problemas")
def l07_cruce(r, F, dif):
    k = r.choice([1, 2])
    p = plano((-1, 9), (-3, 5), ancho=4.6)
    p.curva(flog(2), nombre="$y=\\log_2 x$")
    p.curva(lambda x: math.log2(x) / 2 + k / 2 if x > 0 else None, punteada=True, nombre=f"$y=\\log_4 x+{D(k / 2)}$")
    x0 = 2 ** k
    m = F(p.figura())
    return {"enunciado": enun("Observa las dos curvas.", m, ["¿En qué punto se cortan?", "Comprueba reemplazando en ambas ecuaciones."]),
            "solucion": sol(f"${ro(P(x0, k))}$", f"$\\log_2 {x0}={k}$ y $\\log_4 {x0}+{D(k / 2)}={D(k / 2)}+{D(k / 2)}={k}$"), "dificultad": "A"}


# ================================================================== 08 · Escalas logarítmicas y modelación
@plantilla("Escala de pH", "Usa la gráfica del pH para responder.", actividad="problema_rutinario", habilidad="Modelar")
def l08_ph(r, F, dif):
    p = contexto((0, 8), (0, 8), "$n$ (concentración $10^{-n}$)", "pH", px=1, py=1, mx=1, my=2)
    p.curva(lambda n: n, dom=(0, 8))
    n1, n2 = r.sample([2, 3, 4, 5, 6, 7], 2)
    p.punto(n1, n1)
    m = F(p.figura())
    return {"enunciado": enun("El pH es $\\text{pH}=-\\log[H^+]$. El gráfico muestra el pH cuando $[H^+]=10^{-n}$.", m,
                              [f"¿Cuál es el pH si $[H^+]=10^{{-{n1}}}$?", f"¿Cuántas veces más ácida es una solución de pH ${min(n1, n2)}$ que una de pH ${max(n1, n2)}$?"]),
            "solucion": sol(f"${ro(n1)}$", f"${ro(10 ** abs(n1 - n2))}$ veces"), "dificultad": "M"}


@plantilla("Escala de Richter", "Lee la gráfica de la energía de un sismo y responde.", actividad="problema_rutinario", habilidad="Modelar")
def l08_richter(r, F, dif):
    p = contexto((0, 6), (0, 6), "$\\log_{10}$ de la amplitud", "magnitud", px=1, py=1)
    p.curva(lambda x: x, dom=(0, 6))
    a, b = sorted(r.sample([3, 4, 5, 6], 2))
    m = F(p.figura())
    return {"enunciado": enun("La magnitud de un sismo es el logaritmo decimal de su amplitud (en ciertas unidades).", m,
                              [f"¿Qué amplitud tiene un sismo de magnitud ${a}$?", f"¿Cuántas veces mayor es la amplitud de un sismo de magnitud ${b}$ que la de uno de magnitud ${a}$?"]),
            "solucion": sol(f"$10^{{{a}}}={ro(10 ** a)}$", f"$10^{{{b - a}}}={ro(10 ** (b - a))}$ veces"), "dificultad": "M"}


@plantilla("Tiempo con un modelo logarítmico", "Usa la gráfica del tiempo de duplicación para responder.", actividad="problema_no_rutinario", habilidad="Resolver problemas")
def l08_tiempo(r, F, dif):
    i = r.choice([0.05, 0.1])
    p = contexto((1, 5), (0, 16 if i == 0.1 else 32), "veces el capital", "años", px=1, py=2 if i == 0.1 else 4, mx=1, my=4 if i == 0.1 else 8)
    p.curva(lambda x: math.log(x) / math.log(1 + i) if x > 0 else None, dom=(1, 5))
    m = F(p.figura())
    k = r.choice([2, 3])
    return {"enunciado": enun(f"La curva muestra en cuántos años un capital al ${int(i * 100)}\\%$ anual compuesto se multiplica por $x$: $t=\\dfrac{{\\log x}}{{\\log {D(1 + i)}}}$.", m,
                              [f"Estima en la gráfica cuántos años tarda en multiplicarse por ${k}$.", "Calcula con la fórmula."]),
            "solucion": sol(f"aprox. ${ro(round(math.log(k) / math.log(1 + i)))}$ años", f"$t\\approx{ro(D(round(math.log(k) / math.log(1 + i), 1)))}$ años"),
            "dificultad": "A"}


PLANTILLAS = {
    "01": [l01_valores, l01_existe, l01_simetria],
    "02": [l02_base, l02_monotonia, l02_lee],
    "03": [l03_producto, l03_cociente, l03_potencia],
    "04": [l04_decimal, l04_cambio, l04_natural],
    "05": [l05_traslada, l05_k, l05_refleja],
    "06": [l06_lee, l06_ejey, l06_error],
    "07": [l07_lee, l07_tras, l07_cruce],
    "08": [l08_ph, l08_richter, l08_tiempo],
}
