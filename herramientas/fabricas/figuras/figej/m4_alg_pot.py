"""4M-ALG-POT · Funciones potencia: ejercicios que se responden mirando la curva y = a·xⁿ."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as Q

from comun import (A, NOMBRES, D, P, S, T, contexto, enun, plano, plantilla, ro, sol)


def fpot(a, n, h=0, k=0):
    def f(x):
        b = x - h
        if n < 0 and abs(b) < 1e-9:
            return None
        return float(a) * b ** n + k
    return f


def pt(a, n, h=0, k=0, lhs="f(x)"):
    base = "x" if h == 0 else (f"(x-{h})" if h > 0 else f"(x+{-h})")
    s = ("" if a == 1 else ("-" if a == -1 else T(a))) + (base if n == 1 else f"{base}^{{{n}}}")
    if k:
        s += ("+" if k > 0 else "-") + str(abs(k))
    return f"{lhs}={s}"


def g_pot(a, n, h=0, k=0, xr=(-3, 3), yr=(-8, 8), puntos=(), ancho=4.4):
    p = plano(xr, yr, ancho=ancho)
    p.curva(fpot(a, n, h, k))
    if n < 0:
        p.asintota(x=float(h))
        if k:
            p.asintota(y=float(k))
    for q in puntos:
        p.punto(*q)
    return p


def pts_pot(a, n, h=0, k=0, xr=(-3, 3), ymax=8):
    out = []
    for x in range(xr[0], xr[1] + 1):
        if n < 0 and x == h:
            continue
        y = Q(a) * Q(x - h) ** n + k
        if y.denominator == 1 and abs(y) <= ymax:
            out.append((x, int(y)))
    return out


# ================================================================== 01 · Función potencia y evaluación
@plantilla("Evaluar una función potencia", "Calcula los valores pedidos y ubícalos en la gráfica.", actividad="practica", habilidad="Resolver problemas")
def p01_evalua(r, F, dif):
    n = r.choice([2, 3])
    a = r.choice([1, -1, 2] if dif != "B" else [1])
    pts = pts_pot(a, n)
    m = F(g_pot(a, n).figura())
    xs = r.sample([q[0] for q in pts], min(3, len(pts)))
    return {"enunciado": enun(f"La gráfica es la de ${pt(a, n)}$.", m, [f"Calcula $f({x})$." for x in xs]),
            "solucion": sol(*[f"$f({x})={ro(T(Q(a) * Q(x) ** n))}$" for x in xs]), "dificultad": "B" if a == 1 else "M"}


@plantilla("Exponente desde la gráfica", "Usa los puntos marcados para encontrar el exponente $n$ en $f(x)=x^n$.", habilidad="Resolver problemas")
def p01_exponente(r, F, dif):
    n = r.choice([2, 3, 4, -1, -2])
    pts = [q for q in pts_pot(1, n) if q[0] in (-2, -1, 1, 2) and abs(q[1]) <= 8]
    m = F(g_pot(1, n, puntos=pts).figura())
    if any(t[0] == 2 for t in pts):
        q = next(t for t in pts if t[0] == 2)
        return {"enunciado": enun("La curva es $f(x)=x^n$ y pasa por los puntos marcados. ¿Cuánto vale $n$?", m),
                "solucion": f"Con el punto ${P(*q)}$: ${q[0]}^n={T(q[1])}$, así que $n={ro(n)}$.", "dificultad": "M" if n > 0 else "A"}
    # Los puntos de abscisa ±1 no bastan para hallar n (1^n=1 para todo n): se da f(2).
    v = T(Q(2) ** n)
    return {"enunciado": enun(f"La curva es $f(x)=x^n$, pasa por los puntos marcados y cumple $f(2)={v}$. ¿Cuánto vale $n$?", m),
            "solucion": f"Con $f(2)={v}$: $2^n={v}$, así que $n={ro(n)}$.", "dificultad": "M" if n > 0 else "A"}


@plantilla("Imagen y preimagen en la curva", "Lee en la gráfica la imagen y las preimágenes pedidas.")
def p01_lee(r, F, dif):
    n = r.choice([2, 3])
    pts = pts_pot(1, n)
    m = F(g_pot(1, n).figura())
    q = r.choice([t for t in pts if t[0] != 0])
    pre = sorted(t[0] for t in pts if t[1] == q[1])
    return {"enunciado": enun(f"La curva es $f(x)=x^{n}$.", m, [f"¿Cuánto vale $f({q[0]})$?", f"¿Qué valores de $x$ tienen imagen ${q[1]}$?"]),
            "solucion": sol(f"${ro(q[1])}$", f"$x={ro(', '.join(map(str, pre)))}$"), "dificultad": "B"}


# ================================================================== 02 · Exponente natural par
@plantilla("Características de x² y x⁴", "Compara las curvas de exponente par.", habilidad="Argumentar")
def p02_compara(r, F, dif):
    p = plano((-2, 2), (-1, 6), ancho=4.0)
    p.curva(lambda x: x ** 2, nombre="$y=x^2$")
    p.curva(lambda x: x ** 4, punteada=True, nombre="$y=x^4$")
    m = F(p.figura())
    x0 = r.choice([Q(1, 2), Q(3, 2)])
    return {"enunciado": enun("Observa las dos curvas de exponente par.", m, ["¿Qué puntos tienen en común?", f"Para $x={T(x0)}$, ¿cuál es mayor, $x^2$ o $x^4$?",
            "¿Qué simetría tienen?"]),
            "solucion": sol(f"${ro('(-1,1)')}$, ${ro('(0,0)')}$ y ${ro('(1,1)')}$", f"${ro('x^2' if x0 < 1 else 'x^4')}$ (${T(x0 ** 2)}$ y ${T(x0 ** 4)}$)",
                            f"simetría respecto del {ro('eje Y')} (función par)"), "dificultad": "M"}


@plantilla("Recorrido de una potencia par", "Escribe el dominio y el recorrido de la función a partir de la gráfica.")
def p02_rec(r, F, dif):
    n = r.choice([2, 4])
    a = r.choice([1, -1, 2, Q(1, 2), -2])
    m = F(g_pot(a, n).figura())
    rec = "\\left[0,+\\infty\\right[" if a > 0 else "\\left]-\\infty,0\\right]"
    return {"enunciado": enun(f"La curva es ${pt(a, n)}$.", m, ["¿Cuál es su dominio?", "¿Cuál es su recorrido?"]),
            "solucion": sol(f"${ro('\\mathbb{R}')}$", f"${ro(rec)}$"), "dificultad": "B" if a in (1, -1) else "M"}


@plantilla("Simetría de la función par", "Usa la simetría de la curva para encontrar el punto que falta.", actividad="numero_que_falta", habilidad="Resolver problemas")
def p02_simetria(r, F, dif):
    n = r.choice([2, 4])
    a = r.choice([1, Q(1, 2), 2] if n == 2 else [Q(1, 2), 1])
    pts = [q for q in pts_pot(a, n) if q[0] > 0]
    if not pts:
        return None
    q = r.choice(pts)
    m = F(g_pot(a, n, puntos=[q] + [(q[0], q[1])], yr=(-1, 9)).figura())
    return {"enunciado": enun(f"La curva es ${pt(a, n)}$ y pasa por ${P(*q)}$. ¿Qué otro punto de la curva tiene la misma ordenada? Explica.", m),
            "solucion": f"${ro(P(-q[0], q[1]))}$: como $n$ es par, $f(-x)=f(x)$ y la curva es simétrica respecto del eje $Y$.", "dificultad": "M"}


# ================================================================== 03 · Exponente natural impar
@plantilla("Características de x³", "Describe la curva de exponente impar.")
def p03_carac(r, F, dif):
    n = r.choice([3, 5])
    a = r.choice([1, -1])
    m = F(g_pot(a, n, xr=(-2, 2)).figura())
    return {"enunciado": enun(f"La curva es ${pt(a, n)}$.", m, ["¿Es creciente o decreciente?", "¿Cuál es su recorrido?", "¿Qué simetría tiene?"]),
            "solucion": sol(ro("creciente" if a > 0 else "decreciente"), f"${ro('\\mathbb{R}')}$", f"simetría respecto del {ro('origen')} (función impar)"),
            "dificultad": "B"}


@plantilla("Par o impar", "Clasifica cada curva como de exponente par o impar y justifica.", habilidad="Argumentar")
def p03_clasifica(r, F, dif):
    ns = r.sample([2, 3, 4, 5], 4)
    pl = []
    for n in ns:
        q = A.Plano((-2, 2), (-4, 4), ancho=2.9, marcas=(1, 2))
        q.curva((lambda e: lambda x: x ** e)(n))
        pl.append(q)
    m = F(A.paneles(pl))
    return {"enunciado": enun("Las gráficas I a IV son de la forma $y=x^n$ con $n$ natural.", m),
            "solucion": " ".join(f"{t}: {ro('par' if n % 2 == 0 else 'impar')}." for t, n in zip(["I", "II", "III", "IV"], ns))
                        + " Las pares son simétricas respecto del eje $Y$; las impares, respecto del origen.", "dificultad": "M"}


@plantilla("Detecta el error: signo de la imagen", "Explica el error con ayuda de la gráfica.", actividad="detecta_el_error", habilidad="Argumentar")
def p03_error(r, F, dif):
    x0 = r.choice([-2, -1])
    m = F(g_pot(1, 3, xr=(-2, 2), puntos=[(x0, x0 ** 3)]).figura())
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} dice que $f(x)=x^3$ nunca toma valores negativos, igual que $x^2$, así que $f({x0})={-x0 ** 3 if x0 ** 3 < 0 else x0 ** 3}$.", m),
            "solucion": f"Con exponente impar se conserva el signo: $f({x0})={S(x0)}^3={ro(x0 ** 3)}$, como muestra el punto marcado.", "dificultad": "M"}


# ================================================================== 04 · Exponente entero negativo
@plantilla("Asíntotas de y = 1/x", "Lee en la gráfica las asíntotas y el dominio de la función.")
def p04_asint(r, F, dif):
    n = r.choice([-1, -2])
    a = r.choice([1, 2, -1, 4])
    m = F(g_pot(a, n, xr=(-4, 4), yr=(-5, 5)).figura())
    rec = "\\mathbb{R}-\\{0\\}" if n == -1 else ("\\left]0,+\\infty\\right[" if a > 0 else "\\left]-\\infty,0\\right[")
    return {"enunciado": enun(f"La curva es ${pt(a, n)}$.", m, ["¿Cuáles son sus asíntotas?", "¿Cuál es su dominio?", "¿Cuál es su recorrido?"]),
            "solucion": sol(f"${ro('x=0')}$ e ${ro('y=0')}$", f"${ro('\\mathbb{R}-\\{0\\}')}$", f"${ro(rec)}$"), "dificultad": "M"}


@plantilla("Coeficiente de una hipérbola", "Usa el punto marcado para encontrar $a$ en $f(x)=\\dfrac{a}{x}$.", actividad="practica", habilidad="Resolver problemas")
def p04_a(r, F, dif):
    a = r.choice([2, 3, 4, 6, -2, -4])
    x0 = r.choice([d for d in (1, 2, 3, -1, -2) if a % d == 0 and abs(a // d) <= 4])
    y0 = a // x0
    p = g_pot(a, -1, xr=(-5, 5), yr=(-5, 5))
    p.punto(x0, y0, f"${P(x0, y0)}$")
    m = F(p.figura())
    return {"enunciado": enun("La curva es $f(x)=\\dfrac{a}{x}$ y pasa por el punto marcado.", m, ["¿Cuánto vale $a$?", "Calcula $f(8)$."]),
            "solucion": sol(f"$a={x0}\\cdot{S(y0)}={ro(a)}$", f"$f(8)={ro(T(Q(a, 8)))}$"), "dificultad": "M"}


@plantilla("Proporcionalidad inversa", "Lee la gráfica de proporcionalidad inversa y responde.", actividad="problema_rutinario", habilidad="Modelar")
def p04_ctx(r, F, dif):
    k = r.choice([12, 24, 36])
    p = contexto((0, 13), (0, k + 2 if k <= 24 else 38), "trabajadores", "días", px=1, py=2 if k <= 24 else 4, mx=2, my=4 if k <= 24 else 8)
    p.curva(lambda x: k / x if x > 0 else None, dom=(1, 12))
    for x in (1, 2, 3, 4, 6, 12):
        if k % x == 0 and k / x <= p.y1:
            p.punto(x, k / x)
    m = F(p.figura())
    q = r.choice([d for d in (8, 9, 12) if k % d == 0] or [12])
    return {"enunciado": enun("Un trabajo se termina en menos días si hay más trabajadores. La gráfica muestra los días según la cantidad de trabajadores.", m,
                              ["¿Cuántos días tarda $1$ trabajador?", "Escribe la función $D(t)$.", f"¿Cuántos días tardan ${q}$ trabajadores?"]),
            "solucion": sol(f"${ro(k)}$ días", f"${ro(f'D(t)=\\dfrac{{{k}}}{{t}}')}$", f"${ro(T(Q(k, q)))}$ días"), "dificultad": "M"}


# ================================================================== 05 · Efecto del coeficiente a
@plantilla("Efecto de a en la curva", "Compara la curva con $y=x^n$ (segmentada) y explica el efecto de $a$.", habilidad="Argumentar")
def p05_compara(r, F, dif):
    n = r.choice([2, 3])
    a = r.choice([2, 3, Q(1, 2), -1, -2])
    p = plano((-3, 3), (-8, 8), ancho=4.4)
    p.curva(fpot(a, n), nombre="$f$")
    p.curva(fpot(1, n), punteada=True, nombre=f"$y=x^{n}$")
    m = F(p.figura())
    ef = []
    if abs(a) > 1:
        ef.append("se estira verticalmente")
    elif abs(a) < 1:
        ef.append("se contrae verticalmente")
    if a < 0:
        ef.append("se refleja respecto del eje X")
    return {"enunciado": enun(f"La curva $f$ es $f(x)=a\\cdot x^{n}$.", m, ["¿Qué le ocurre a $y=x^n$ para obtener $f$?", "Usa el punto de $x=1$ para encontrar $a$."]),
            "solucion": sol(ro(" y ".join(ef)), f"$f(1)=a$, así que $a={ro(T(a))}$"), "dificultad": "M"}


@plantilla("Ordena según el coeficiente", "Relaciona cada curva con su coeficiente.", habilidad="Argumentar")
def p05_ordena(r, F, dif):
    vals = r.sample([Q(1, 2), Q(1), Q(2), Q(3)], 3)
    p = plano((-3, 3), (-1, 9), ancho=4.4)
    est = [{}, {"punteada": True}, {"grosor": 0.6}]
    for (v, nm, e) in zip(vals, ["$f$", "$g$", "$h$"], est):
        p.curva((lambda a: lambda x: float(a) * x * x)(v), nombre=nm, **e)
    m = F(p.figura())
    srt = sorted(vals)
    return {"enunciado": enun(f"Las curvas $f$, $g$ y $h$ son de la forma $y=ax^2$ con $a$ igual a ${T(srt[0])}$, ${T(srt[1])}$ y ${T(srt[2])}$. ¿Qué valor corresponde a cada una?", m),
            "solucion": "; ".join(f"{nm}: $a={ro(T(v))}$" for v, nm in zip(vals, ["$f$", "$g$", "$h$"])) + " (mayor $a$, curva más cerrada).", "dificultad": "M"}


@plantilla("Signo de a", "Decide el signo de $a$ en cada curva y explica.", habilidad="Argumentar")
def p05_signo(r, F, dif):
    n = r.choice([3, -1])
    s1, s2 = r.choice([(1, -1), (-1, 1)])
    p = plano((-3, 3), (-6, 6), ancho=4.4)
    p.curva(fpot(2 * s1, n), nombre="$f$")
    p.curva(fpot(s2, n), punteada=True, nombre="$g$")
    m = F(p.figura())
    return {"enunciado": enun(f"Las curvas son de la forma $y=ax^{{{n}}}$.", m, ["¿Qué signo tiene $a$ en cada una?", "¿En qué cuadrantes está cada curva?"]),
            "solucion": sol(f"$f$: {ro('positivo' if s1 > 0 else 'negativo')}; $g$: {ro('positivo' if s2 > 0 else 'negativo')}",
                            f"$a>0$: {ro('I y III')}; $a<0$: {ro('II y IV')}"), "dificultad": "M"}


# ================================================================== 06 · Características de la función potencia
@plantilla("Ficha de una función potencia", "Completa la ficha de la función: dominio, recorrido, simetría y monotonía.")
def p06_ficha(r, F, dif):
    n = r.choice([2, 3, 4])
    a = r.choice([1, -1])
    m = F(g_pot(a, n, xr=(-2, 2)).figura())
    if n % 2 == 0:
        rec = "\\left[0,+\\infty\\right[" if a > 0 else "\\left]-\\infty,0\\right]"
        mono = ("decrece en $x<0$ y crece en $x>0$" if a > 0 else "crece en $x<0$ y decrece en $x>0$")
        sim = "eje Y"
    else:
        rec, mono, sim = "\\mathbb{R}", ("creciente" if a > 0 else "decreciente"), "origen"
    return {"enunciado": enun(f"La curva es ${pt(a, n)}$.", m, ["Dominio.", "Recorrido.", "Simetría.", "Crecimiento."]),
            "solucion": sol(f"${ro('\\mathbb{R}')}$", f"${ro(rec)}$", ro(sim), ro(mono)), "dificultad": "M"}


@plantilla("Crecimiento por intervalos", "Indica en qué intervalos crece y decrece la función.", habilidad="Representar")
def p06_intervalos(r, F, dif):
    n = r.choice([2, 4, -2])
    a = r.choice([1, -1])
    m = F(g_pot(a, n, xr=(-3, 3), yr=(-6, 6)).figura())
    crece_izq = (a < 0) if n > 0 else (a > 0)
    izq, der = "\\left]-\\infty,0\\right[", "\\left]0,+\\infty\\right["
    return {"enunciado": enun(f"La curva es ${pt(a, n)}$. ¿En qué intervalo crece y en cuál decrece?", m),
            "solucion": f"Crece en ${ro(izq if crece_izq else der)}$ y decrece en ${ro(der if crece_izq else izq)}$.", "dificultad": "M" if n > 0 else "A"}


@plantilla("¿Qué curva es?", "Elige la expresión que corresponde a la curva y justifica.", habilidad="Argumentar")
def p06_cual(r, F, dif):
    n = r.choice([2, 3, -1, -2])
    m = F(g_pot(1, n, xr=(-3, 3), yr=(-6, 6)).figura())
    ops = [f"y=x^{{{k}}}" for k in r.sample([k for k in (2, 3, -1, -2) if k != n], 2)] + [f"y=x^{{{n}}}"]
    r.shuffle(ops)
    return {"enunciado": enun(f"¿Cuál de las expresiones ${ops[0]}$, ${ops[1]}$ o ${ops[2]}$ corresponde a la curva?", m),
            "solucion": f"${ro(f'y=x^{{{n}}}')}$: " + {2: "es par y no tiene asíntotas", 3: "es impar y su recorrido es $\\mathbb{R}$",
                                                         -1: "tiene asíntotas en los ejes y está en los cuadrantes I y III",
                                                         -2: "tiene asíntotas en los ejes y es siempre positiva"}[n] + ".",
            "dificultad": "M"}


# ================================================================== 07 · Traslaciones
@plantilla("Traslación de una potencia", "Compara la curva con $y=x^n$ (segmentada) y escribe la función trasladada.", habilidad="Modelar")
def p07_escribe(r, F, dif):
    n = r.choice([2, 3])
    h, k = r.choice([-2, -1, 0, 1, 2]), r.choice([-3, -2, 0, 1, 2])
    if h == 0 and k == 0:
        return None
    p = plano((-4, 4), (-8, 8), ancho=4.4)
    p.curva(fpot(1, n, h, k), nombre="$f$")
    p.curva(fpot(1, n), punteada=True, nombre=f"$y=x^{n}$")
    p.punto(h, k)
    m = F(p.figura())
    return {"enunciado": enun("La curva $f$ es $y=x^n$ trasladada. El punto marcado corresponde al $(0,0)$ de $y=x^n$.", m, ["Describe la traslación.", "Escribe $f(x)$."]),
            "solucion": sol(ro(", ".join(t for t in ((f"{abs(h)} a la {'derecha' if h > 0 else 'izquierda'}" if h else ""),
                                                      (f"{abs(k)} hacia {'arriba' if k > 0 else 'abajo'}" if k else "")) if t)), f"${ro(pt(1, n, h, k))}$"),
            "dificultad": "M"}


@plantilla("Asíntotas trasladadas", "Lee las asíntotas de la curva y escribe la función.", habilidad="Resolver problemas")
def p07_asint(r, F, dif):
    h, k = r.choice([-2, -1, 1, 2]), r.choice([-2, -1, 1, 2])
    m = F(g_pot(1, -1, h, k, xr=(-5, 5), yr=(-5, 5)).figura())
    return {"enunciado": enun("La curva es $f(x)=\\dfrac{1}{x-h}+k$ y las rectas segmentadas son sus asíntotas.", m, ["¿Cuáles son las asíntotas?", "¿Cuánto valen $h$ y $k$?",
            "¿Cuál es el dominio?"]),
            "solucion": sol(f"${ro(f'x={h}')}$ e ${ro(f'y={k}')}$", f"$h={ro(h)}$, $k={ro(k)}$", f"${ro(f'\\mathbb{{R}}-\\{{{h}\\}}')}$"), "dificultad": "M"}


@plantilla("Detecta el error: traslación horizontal", "Explica el error en la traslación y corrígelo.", actividad="detecta_el_error", habilidad="Argumentar")
def p07_error(r, F, dif):
    h = r.choice([1, 2, -1, -2])
    p = plano((-4, 4), (-2, 8), ancho=4.4)
    p.curva(fpot(1, 2, h), nombre="$f$")
    p.curva(fpot(1, 2), punteada=True, nombre="$y=x^2$")
    m = F(p.figura())
    nom = r.choice(NOMBRES)
    mal = pt(1, 2, -h)
    return {"enunciado": enun(f"{nom} dice que $f$ es ${mal}$ porque la curva se movió hacia la {'derecha' if h > 0 else 'izquierda'}.", m),
            "solucion": f"Al trasladar ${abs(h)}$ hacia la {'derecha' if h > 0 else 'izquierda'} se resta ${h}$ a $x$: ${ro(pt(1, 2, h))}$.".replace("resta $-", "suma $"),
            "dificultad": "M"}


# ================================================================== 08 · Modelación con funciones potencia
@plantilla("Área de un cuadrado", "Usa la gráfica del área para responder.", actividad="problema_rutinario", habilidad="Modelar")
def p08_area(r, F, dif):
    p = contexto((0, 6), (0, 40), "lado (cm)", "área (cm²)", px=1, py=5, mx=1, my=10)
    p.curva(lambda x: x * x, dom=(0, 6))
    l = r.choice([2, 3, 4, 5])
    p.punto(l, l * l)
    m = F(p.figura())
    return {"enunciado": enun("La gráfica muestra el área de un cuadrado según su lado.", m, ["Escribe la función $A(l)$.", f"¿Qué área tiene un cuadrado de lado ${l}$ cm?",
            "Si el lado se duplica, ¿qué pasa con el área?"]),
            "solucion": sol(f"${ro('A(l)=l^2')}$", f"${ro(l * l)}$ cm²", ro("se multiplica por 4")), "dificultad": "B"}


@plantilla("Volumen de un cubo", "Lee la gráfica del volumen y responde.", actividad="problema_rutinario", habilidad="Modelar")
def p08_volumen(r, F, dif):
    p = contexto((0, 5), (0, 130), "arista (cm)", "volumen (cm³)", px=1, py=10, mx=1, my=20)
    p.curva(lambda x: x ** 3, dom=(0, 5))
    a = r.choice([2, 3, 4])
    p.punto(a, a ** 3)
    m = F(p.figura())
    return {"enunciado": enun("La gráfica muestra el volumen de un cubo según su arista.", m, ["Escribe $V(a)$.", f"¿Qué volumen tiene un cubo de arista ${a}$ cm?",
            "Si la arista se triplica, ¿por cuánto se multiplica el volumen?"]),
            "solucion": sol(f"${ro('V(a)=a^3')}$", f"${ro(a ** 3)}$ cm³", f"por ${ro('27')}$"), "dificultad": "M"}


@plantilla("Intensidad de la luz", "Usa la gráfica de proporcionalidad inversa al cuadrado para responder.", actividad="problema_no_rutinario", habilidad="Modelar")
def p08_luz(r, F, dif):
    k = r.choice([36, 64, 100])
    p = contexto((0, 10), (0, k + 4), "distancia (m)", "intensidad", px=1, py=k // 10 if k != 36 else 4, mx=1, my=(k // 10) * 2 if k != 36 else 8)
    p.curva(lambda d: k / d ** 2 if d > 0 else None, dom=(1, 10))
    p.punto(1, k)
    p.punto(2, k / 4)
    m = F(p.figura())
    return {"enunciado": enun("La intensidad de la luz de una ampolleta es inversamente proporcional al cuadrado de la distancia: $I(d)=\\dfrac{k}{d^2}$.", m,
                              ["¿Cuánto vale $k$?", "Si la distancia se duplica, ¿qué pasa con la intensidad?", "Calcula $I(4)$."]),
            "solucion": sol(f"$k=I(1)={ro(k)}$", f"{ro('se divide por 4')}", f"$I(4)={ro(T(Q(k, 16)))}$"), "dificultad": "A"}


PLANTILLAS = {
    "01": [p01_evalua, p01_exponente, p01_lee],
    "02": [p02_compara, p02_rec, p02_simetria],
    "03": [p03_carac, p03_clasifica, p03_error],
    "04": [p04_asint, p04_a, p04_ctx],
    "05": [p05_compara, p05_ordena, p05_signo],
    "06": [p06_ficha, p06_intervalos, p06_cual],
    "07": [p07_escribe, p07_asint, p07_error],
    "08": [p08_area, p08_volumen, p08_luz],
}
