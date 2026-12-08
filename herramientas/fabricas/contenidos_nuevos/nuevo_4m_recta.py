"""nuevo_4m_recta.py · Subtema nuevo 4M-GEO-ANAL-06 «Ecuación de la recta» en geometría analítica de 4° medio.

Etapa 6 de la auditoría (07-12-2026): la casilla «Ecuación de la recta en el plano cartesiano» de 4° medio no tenía
contenido. Se agrega como subtema de 4M-GEO-ANAL (antes de Problemas), retomando 1M-ALG-RECTA con pendiente entre
dos puntos, formas principal y general, paralelismo, perpendicularidad, intersección y mediatriz.

Solo AGREGA: no cambia ningún ejercicio, ítem ni bloque existente de 4M-GEO-ANAL. Al volver a correrla reemplaza
únicamente lo que ella misma agregó (origen "contenido_nuevo", subtema -06).
Uso: python3 herramientas/fabricas/contenidos_nuevos/nuevo_4m_recta.py && python3 herramientas/figuras_svg.py
"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_H = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)).split(_os.sep + "herramientas")[0], "herramientas")
if _H not in _sys.path:
    _sys.path.append(_H)
import rutas  # noqa: E402  (dónde vive cada figura: carpeta figuras/ de su unidad)
import glob
import json
import os
import re
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alg_graficos as A  # noqa: E402
from nuevos_base import RAIZ, Contenido, escribir, marcar_progresion  # noqa: E402

COD = "4M-GEO-ANAL"
SUBID = f"{COD}-06"
DIR = os.path.join(RAIZ, "contenido/geometria/4M/anal")
C = Contenido(COD, "contenido/geometria/4M/anal", "geometria", semilla=46)
R = C.rnd
TITULO = "Ecuación de la recta"
SECCION = 13

for f in rutas.figuras(".tex", COD, f"{COD}-R*") + rutas.figuras(".svg", COD, f"{COD}-R*"):
    os.remove(f)
NF = [0]


def fig(P):
    NF[0] += 1
    k = f"{COD}-R{NF[0]:03d}"
    with open(rutas.figura(k, ".tex", crear=True), "w", encoding="utf-8") as fh:
        fh.write("\\begin{center}" + P.figura() + "\\end{center}\n")
    return k


def plano_recta(rectas, puntos=()):
    P = A.Plano((-6, 6), (-6, 6), ux=0.36, paso=(1, 1), marcas=(2, 2))
    for m, n, col in rectas:
        P.curva(lambda x, m=m, n=n: m * x + n, color=col)
    for x, y, r in puntos:
        P.punto(x, y, r)
    return P


def fr(q):
    q = F(q)
    if q.denominator == 1:
        return str(q.numerator)
    s = "-" if q < 0 else ""
    return f"{s}\\dfrac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def principal(m, n):
    m, n = F(m), F(n)
    if m == 0:
        return f"y={fr(n)}"
    sm = "" if m == 1 else "-" if m == -1 else fr(m)
    sn = "" if n == 0 else (f"+{fr(n)}" if n > 0 else f"-{fr(-n)}")
    return f"y={sm}x{sn}"


def general(m, n):
    """ax+by+c=0 con enteros, a>0 (o b>0 si a=0)."""
    m, n = F(m), F(n)
    d = m.denominator * n.denominator // __import__("math").gcd(m.denominator, n.denominator)
    a, b, c = -m * d, d, -n * d  # -m x + y - n = 0, por d
    a, b, c = int(a), int(b), int(c)
    if a < 0 or (a == 0 and b < 0):
        a, b, c = -a, -b, -c
    g = __import__("math").gcd(__import__("math").gcd(abs(a), abs(b)), abs(c)) or 1
    a, b, c = a // g, b // g, c // g

    def t(k, l, primero):
        if k == 0:
            return ""
        s = ("-" if k < 0 else ("" if primero else "+"))
        return s + ("" if abs(k) == 1 and l else str(abs(k))) + l
    out = t(a, "x", True) + t(b, "y", a == 0) + t(c, "", False)
    return out + "=0"


def pt(x, y):
    return f"({fr(x)},{fr(y)})"


# =================================================================== ejercicios
def ejercicios():
    vistos = set()
    k = 0
    while k < 6:  # pendiente entre dos puntos
        x1, y1, x2, y2 = (R.randint(-5, 5) for _ in range(4))
        if x1 == x2 or (x1, y1, x2, y2) in vistos:
            continue
        vistos.add((x1, y1, x2, y2))
        m = F(y2 - y1, x2 - x1)
        C.ej(6, "practica", "B" if k < 3 else "M", "Calcula la pendiente de la recta que pasa por los dos puntos.",
             f"$A{pt(x1, y1)}$ y $B{pt(x2, y2)}$", f"$m=\\dfrac{{{y2}-({y1})}}{{{x2}-({x1})}}=\\ro{{{fr(m)}}}$", "Resolver problemas", seccion=SECCION)
        k += 1
    k = 0
    while k < 6:  # ecuación por dos puntos
        x1, y1 = R.randint(-4, 4), R.randint(-4, 4)
        dx, dy = R.choice([1, 2, 3]), R.randint(-6, 6)
        x2, y2 = x1 + dx, y1 + dy
        m = F(dy, dx)
        n = y1 - m * x1
        if (x1, y1, x2, y2) in vistos:
            continue
        vistos.add((x1, y1, x2, y2))
        C.ej(6, "practica", "M" if k < 4 else "A", "Escribe la ecuación principal y la ecuación general de la recta que pasa por los dos puntos.",
             f"$A{pt(x1, y1)}$ y $B{pt(x2, y2)}$",
             f"$m={fr(m)}$; $\\ro{{{principal(m, n)}}}$; forma general $\\ro{{{general(m, n)}}}$.", "Resolver problemas", seccion=SECCION)
        k += 1
    for m, n in ((2, -3), (F(-1, 2), 4), (3, 6)):  # cortes con los ejes
        cx = -F(n) / F(m)
        C.ej(6, "practica", "B" if m == 2 else "M", "Encuentra los puntos donde la recta corta a los ejes coordenados.",
             f"${principal(m, n)}$", f"Eje $y$: $\\ro{{{pt(0, n)}}}$; eje $x$: $\\ro{{{pt(cx, 0)}}}$.", "Resolver problemas", seccion=SECCION)
    for m, x0, y0, tipo in ((3, 1, 2, "paralela"), (F(2, 3), -3, 1, "perpendicular"), (-2, 4, -1, "perpendicular"), (F(-1, 4), 0, 5, "paralela")):
        m2 = F(m) if tipo == "paralela" else -1 / F(m)
        n2 = y0 - m2 * x0
        C.ej(6, "practica", "M", f"Escribe la ecuación principal de la recta {tipo} a la dada que pasa por el punto indicado.",
             f"${principal(m, 0 if tipo == 'paralela' else 1)}$; punto ${pt(x0, y0)}$",
             f"Pendiente ${fr(m2)}$: $\\ro{{{principal(m2, n2)}}}$.", "Resolver problemas", seccion=SECCION)
    for (m1, n1), (m2, n2) in (((2, 1), (-1, 7)), ((1, -2), (-3, 6)), ((F(1, 2), 3), (-2, -2))):
        x = (F(n2) - n1) / (F(m1) - m2)
        y = m1 * x + n1
        C.ej(6, "practica", "M", "Encuentra el punto de intersección de las rectas.",
             f"${principal(m1, n1)}$ y ${principal(m2, n2)}$", f"Igualando: $x={fr(x)}$, $y={fr(y)}$. Punto $\\ro{{{pt(x, y)}}}$.",
             "Resolver problemas", seccion=SECCION)
    C.ej(6, "problema_no_rutinario", "A", "Encuentra la ecuación principal de la mediatriz del segmento y explica cada paso.",
         "$A(-2,1)$ y $B(4,5)$", "Punto medio $(1,3)$; $m_{AB}=\\dfrac{2}{3}$; la mediatriz es perpendicular: $m=-\\dfrac{3}{2}$. "
         "$\\ro{y=-\\dfrac{3}{2}x+\\dfrac{9}{2}}$.", "Resolver problemas", seccion=SECCION)
    C.ej(6, "detecta_el_error", "A", "Revisa el razonamiento y corrígelo.",
         "Rocío dice que las rectas $y=2x+1$ y $y=-2x+5$ son perpendiculares porque sus pendientes tienen signos opuestos.",
         "Es incorrecto: $2\\cdot(-2)=-4\\neq-1$. La perpendicular a $y=2x+1$ tiene pendiente $\\ro{-\\dfrac{1}{2}}$.", "Argumentar", seccion=SECCION)
    C.ej(6, "problema_no_rutinario", "A", "Decide si los tres puntos están en una misma recta y justifica con pendientes.",
         "$A(1,2)$, $B(3,6)$ y $C(6,12)$", "$m_{AB}=2$ y $m_{BC}=2$: \\ro{sí están alineados}, en la recta $y=2x$.", "Argumentar", seccion=SECCION)
    C.ej(6, "practica", "B", "Indica la pendiente y el coeficiente de posición de la recta.",
         "$y=-4x+7$", "Pendiente $\\ro{-4}$; coeficiente de posición $\\ro{7}$.", "Resolver problemas", seccion=SECCION)
    C.ej(6, "practica", "M", "Escribe la ecuación general en forma principal.", "$3x+2y-8=0$",
         "$2y=-3x+8$, así $\\ro{y=-\\dfrac{3}{2}x+4}$.", "Resolver problemas", seccion=SECCION)


ejercicios()


# =================================================================== ítems
def items():
    P = plano_recta([(F(1, 2), 1, "azul")], [(0, 1, None), (2, 2, None)])
    C.sm(6, "B", f"¿Cuál es la ecuación de la recta de la figura?\\\\[[fig:{fig(P)}]]", "$y=\\dfrac{1}{2}x+1$",
         [("$y=2x+1$", "invierte el cociente de la pendiente"), ("$y=\\dfrac{1}{2}x+2$", "lee como coeficiente de posición otra ordenada"),
          ("$y=-\\dfrac{1}{2}x+1$", "se equivoca en el signo de la pendiente")], "Representar",
         "Corta al eje $y$ en $1$ y sube $1$ por cada $2$ hacia la derecha: $m=\\dfrac{1}{2}$.")
    P = plano_recta([(-2, 3, "azul")], [(0, 3, None), (1, 1, None)])
    C.sm(6, "M", f"¿Cuál es la ecuación general de la recta de la figura?\\\\[[fig:{fig(P)}]]", "$2x+y-3=0$",
         [("$2x-y+3=0$", "se equivoca en el signo de la pendiente"), ("$x+2y-3=0$", "invierte la pendiente"),
          ("$2x+y+3=0$", "toma el coeficiente de posición con el signo cambiado")], "Representar",
         "$m=-2$ y $n=3$: $y=-2x+3$, es decir, $2x+y-3=0$.")
    P = plano_recta([(1, 2, "azul"), (1, -3, "rojo")])
    C.sm(6, "M", f"¿Qué relación tienen las rectas de la figura?\\\\[[fig:{fig(P)}]]", "Son paralelas: tienen la misma pendiente",
         [("Son perpendiculares", "no compara las pendientes"), ("Se cortan en $(0,0)$", "no lee los coeficientes de posición"),
          ("Son la misma recta", "no ve que cortan al eje $y$ en puntos distintos")], "Argumentar",
         "Ambas tienen pendiente $1$ y distinto coeficiente de posición: son paralelas.")
    P = plano_recta([(2, -1, "azul"), (-1, 5, "rojo")], [(2, 3, "$P$")])
    C.sm(6, "A", f"¿Cuáles son las coordenadas del punto $P$ donde se cortan $y=2x-1$ y $y=-x+5$?\\\\[[fig:{fig(P)}]]", "$(2,3)$",
         [("$(3,2)$", "intercambia las coordenadas"), ("$(2,5)$", "reemplaza en la recta equivocada sin verificar"), ("$(4,7)$", "suma las ecuaciones en vez de igualarlas")],
         "Resolver problemas", "$2x-1=-x+5\\Rightarrow x=2$, $y=3$.")
    C.sm(6, "B", "¿Cuál es la pendiente de la recta que pasa por $(1,3)$ y $(4,9)$?", "$2$",
         [("$\\dfrac{1}{2}$", "invierte el cociente"), ("$6$", "no divide por la diferencia de abscisas"), ("$-2$", "resta en distinto orden arriba y abajo")],
         "Resolver problemas", "$m=\\dfrac{9-3}{4-1}=2$.")
    C.sm(6, "M", "¿Cuál es la pendiente de una recta perpendicular a $y=\\dfrac{3}{4}x-2$?", "$-\\dfrac{4}{3}$",
         [("$\\dfrac{3}{4}$", "da la pendiente de una paralela"), ("$\\dfrac{4}{3}$", "invierte sin cambiar el signo"), ("$-\\dfrac{3}{4}$", "cambia el signo sin invertir")],
         "Resolver problemas", "Las pendientes de rectas perpendiculares cumplen $m_1\\cdot m_2=-1$.")
    C.sm(6, "M", "¿Qué ecuación tiene la recta que pasa por $(2,-1)$ y es paralela a $y=3x+4$?", "$y=3x-7$",
         [("$y=3x+4$", "copia la recta dada"), ("$y=-\\dfrac{1}{3}x-\\dfrac{1}{3}$", "usa la pendiente perpendicular"), ("$y=3x+5$", "despeja mal el coeficiente de posición")],
         "Resolver problemas", "$m=3$: $-1=3\\cdot2+n$, así $n=-7$.")
    C.sm(6, "A", "¿Cuál es la ecuación de la mediatriz del segmento de extremos $(0,0)$ y $(4,2)$?", "$y=-2x+5$",
         [("$y=\\dfrac{1}{2}x$", "da la recta que contiene al segmento"), ("$y=-2x+1$", "no pasa por el punto medio"), ("$y=2x-3$", "no usa la pendiente perpendicular")],
         "Resolver problemas", "Punto medio $(2,1)$, pendiente perpendicular $-2$: $1=-4+n$, $n=5$.")
    for e, v, j, d in (("La recta $2x+3y-6=0$ tiene pendiente $-\\dfrac{2}{3}$.", True, "$y=-\\dfrac{2}{3}x+2$.", "M"),
                       ("Las rectas $y=4x$ y $y=-4x$ son perpendiculares.", False, "$4\\cdot(-4)=-16\\neq-1$.", "M"),
                       ("La recta $y=5$ es paralela al eje $x$.", True, "Su pendiente es $0$.", "B")):
        C.vf(6, d, e, v, j, "Argumentar")
    C.tp(6, "M", "Relaciona cada ecuación general con su ecuación principal.",
         [("$2x-y+1=0$", "$y=2x+1$"), ("$x+y-4=0$", "$y=-x+4$"), ("$x-2y=0$", "$y=\\dfrac{1}{2}x$"), ("$3x+y+2=0$", "$y=-3x-2$")],
         ["$y=-2x+1$"], "Representar")


items()

# =================================================================== teoría
BLOQUE = {"subtema": SUBID, "titulo": TITULO,
          "explicacion": "Una recta queda determinada por dos puntos. Su \\textbf{pendiente} $m$ mide cuánto sube o baja por cada unidad que "
                         "se avanza en $x$. La ecuación \\textbf{principal} es $y=mx+n$, donde $n$ es el coeficiente de posición (corte con el eje $y$); "
                         "la ecuación \\textbf{general} es $ax+by+c=0$. Dos rectas son \\textbf{paralelas} si tienen igual pendiente y "
                         "\\textbf{perpendiculares} si el producto de sus pendientes es $-1$.",
          "definicion": "m=\\dfrac{y_2-y_1}{x_2-x_1}\\qquad y-y_1=m(x-x_1)",
          "recordemos": "", "recuadro": None,
          "importante": ["Paralelas: $m_1=m_2$. Perpendiculares: $m_1\\cdot m_2=-1$."],
          "observacion": ["La mediatriz de un segmento es la recta perpendicular que pasa por su punto medio."],
          "ejemplos": [{"enunciado": "Recta por $A(1,2)$ y $B(3,8)$.", "resolucion": "$m=\\dfrac{8-2}{3-1}=3$; $y-2=3(x-1)$: $\\ro{y=3x-1}$."},
                       {"enunciado": "Perpendicular a $y=2x+1$ por $(4,0)$.", "resolucion": "$m=-\\dfrac{1}{2}$: $\\ro{y=-\\dfrac{1}{2}x+2}$."}],
          "ilustracion": "", "ejercicios": {"instruccion": "Resuelve cada ejercicio.", "columnas": 1, "numeracion": "arabic",
                                             "lista": [{"enunciado": e["enunciado"], "solucion": e["solucion"]} for e in C.ejercicios[:8]]},
          "figuras": [], "_d_concepto": "La pendiente se calcula con dos puntos de la recta; con la pendiente y un punto se escribe la ecuación punto-pendiente.",
          "_d_lectura": ["$(x_1,y_1)$ y $(x_2,y_2)$ son dos puntos de la recta.", "$m$ es la pendiente."]}
AMPL = {"subtema": SUBID, "objetivo": "Escribir y relacionar ecuaciones de rectas en el plano cartesiano.",
        "explicacion": ["Para escribir la ecuación de una recta basta conocer un punto y la pendiente, o dos puntos.",
                        "La pendiente también permite decidir si dos rectas son paralelas o perpendiculares, y la intersección se obtiene igualando sus ecuaciones."],
        "definiciones": [{"titulo": "Ecuación punto-pendiente", "contenido": "y-y_1=m(x-x_1)",
                          "_concepto": "La ecuación de la recta de pendiente $m$ que pasa por un punto conocido.",
                          "_lectura": ["$(x_1,y_1)$ es el punto conocido.", "$m$ es la pendiente."]}],
        "pasos": ["Calcula la pendiente.", "Usa la ecuación punto-pendiente.", "Despeja $y$ para la forma principal o pasa todo a un lado para la general."],
        "ejemplos": [{"enunciado": "Recta por $(2,1)$ y $(4,7)$.", "pasos": ["$m=\\dfrac{7-1}{4-2}=3$.", "$y-1=3(x-2)$."], "resultado": "$\\ro{y=3x-5}$"}],
        "error_frecuente": "Restar las coordenadas en distinto orden en el numerador y el denominador de la pendiente.",
        "consejo": "Comprueba la ecuación reemplazando los dos puntos."}
GRAF = {"subtema": SUBID,
        "ejemplo": {"enunciado": "Construye la gráfica de $y=2x-3$.", "curvas": [{"f": "y=2x-3", "expr": "2*(\\x)-3", "xs": [0, 1, 2, 3], "trazo": "recta",
                                                                                   "sust": "2\\cdot{x}-3"}],
                    "comentario": "El coeficiente de posición $-3$ es el corte con el eje $y$; la pendiente $2$ indica que sube $2$ por cada $1$ a la derecha."},
        "practica": {"enunciado": "Construye la gráfica de $y=-\\dfrac{1}{2}x+2$.", "curvas": [{"f": "y=-\\tfrac{1}{2}x+2", "expr": "-0.5*(\\x)+2",
                                                                                              "xs": [-2, 0, 2, 4], "trazo": "recta"}]}}


def renumerar(viejos, nuevos, prefijo, ancho):
    usados = [int(m.group(1)) for r in viejos if (m := re.search(rf"-{prefijo}(\d+)$", r["id"]))]
    k = max(usados or [0])
    for r in nuevos:
        if re.search(rf"-{prefijo}\d+$", r["id"]):
            k += 1
            r["id"] = f"{COD}-{prefijo}{k:0{ancho}d}"


def leer(n):
    return json.load(open(os.path.join(DIR, n), encoding="utf-8"))


def es_mio(r):
    return r.get("subtema") == SUBID and r.get("origen") == "contenido_nuevo"


if __name__ == "__main__":
    ej, it = leer("ejercicios.json"), leer("items.json")
    ej["ejercicios"] = [e for e in ej["ejercicios"] if not es_mio(e)]
    it["items"] = [i for i in it["items"] if not es_mio(i)]
    renumerar(ej["ejercicios"], C.ejercicios, "E", 3)
    for p in ("SM", "VF", "TP"):
        renumerar(it["items"], C.items, p, 2)
    BLOQUE["ejercicios"]["lista"] = [{"enunciado": e["enunciado"], "solucion": e["solucion"]} for e in C.ejercicios[:8]]
    ej["ejercicios"] += C.ejercicios
    it["items"] += C.items
    secs = [s for s in ej["banco"]["secciones"] if s["n"] != SECCION]
    pos = next(k for k, s in enumerate(secs) if s["subtema"] == f"{COD}-05")
    secs.insert(pos, {"n": SECCION, "titulo": TITULO, "instruccion": "", "columnas": 1, "columnas_solucion": 1, "nota": "",
                      "subtema": SUBID, "actividad": "practica"})
    ej["banco"]["secciones"] = secs
    escribir(os.path.join(DIR, "ejercicios.json"), ej)
    escribir(os.path.join(DIR, "items.json"), it)
    # teoría, teoría ampliada y gráficas: el bloque -06 va antes de Problemas
    C.lecturas_de([BLOQUE], [AMPL])
    BLOQUE["definicion_concepto"] = C.lecturas[f"{SUBID}|D"]["concepto"]
    BLOQUE["definicion_lectura"] = C.lecturas[f"{SUBID}|D"]["lectura"]
    AMPL["definiciones"][0]["concepto"] = C.lecturas[f"{SUBID}|0"]["concepto"]
    AMPL["definiciones"][0]["lectura"] = C.lecturas[f"{SUBID}|0"]["lectura"]
    for nombre, bloque in (("teoria.json", BLOQUE), ("teoria_ampliada.json", AMPL), ("graficas.json", GRAF)):
        d = leer(nombre)
        bl = [b for b in d["bloques"] if b["subtema"] != SUBID]
        pos = next(k for k, b in enumerate(bl) if b["subtema"] == f"{COD}-05")
        bl.insert(pos, bloque)
        d["bloques"] = bl
        escribir(os.path.join(DIR, nombre), d)
    # catálogo
    ruta = os.path.join(RAIZ, "curriculo", "geometria.json")
    cat = json.load(open(ruta, encoding="utf-8"))
    c = next(x for x in cat["contenidos"] if x["id"] == COD)
    subs = [s for s in c["subtemas"] if s["id"] != SUBID]
    pos = next(k for k, s in enumerate(subs) if s["id"] == f"{COD}-05")
    subs.insert(pos, {"id": SUBID, "nombre": TITULO})
    c["subtemas"] = subs
    c["titulo"] = "Geometría analítica: distancia, punto medio, recta y circunferencia"
    c["oa_resumen"] = "Distancia, punto medio, ecuación de la recta y ecuación de la circunferencia."
    c["nota"] = ("La ecuación de la recta se introduce en 1M-ALG-RECTA y se retoma aquí (subtema -06, etapa 6 de la auditoría): "
                 "paralelas, perpendiculares, intersección y mediatriz. Falta material para la ecuación de la circunferencia.")
    escribir(ruta, cat)
    rl = os.path.join(RAIZ, "herramientas", "fabricas", "habilidades", "lecturas_formulas.json")
    L = json.load(open(rl, encoding="utf-8"))
    L.update(C.lecturas)
    escribir(rl, L)
    marcar_progresion("funcion_lineal_y_afin", "4M", cubierta_por=[COD])
    print(f"{SUBID}: {len(C.ejercicios)} ejercicios, {C.nsm} SM, {C.nvf} VF, {C.ntp} TP, {NF[0]} figuras")
