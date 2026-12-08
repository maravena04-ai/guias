"""comun.py · Herramientas compartidas por las plantillas de figuras_ejercicios.py.

Reutiliza las gráficas de alg_graficos.py y la escritura de expresiones de algebra_graficos.py, con las mismas
reglas: ningún texto tapa la curva, los puntos que se leen caen en la cuadrícula y, como las guías se imprimen en
blanco y negro (regla 31), dos curvas en un mismo plano se distinguen por el trazo (continuo y segmentado) y por su
nombre en la leyenda, nunca solo por el color."""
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

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import alg_graficos as A  # noqa: E402,F401
from algebra_graficos import (P, PEND, T, afin, canon, conj, dat_recta, expr, g_recta, intervalo,  # noqa: E402,F401
                              plano_auto, poli2, red, ventana)

HAB = ("Resolver problemas", "Representar", "Modelar", "Argumentar")
NOMBRES = ["Ana", "Benjamín", "Camila", "Diego", "Emilia", "Felipe", "Javiera", "Tomás", "Sofía", "Matías",
           "Valentina", "Vicente", "Isidora", "Lucas", "Martina", "Gaspar"]


def plantilla(titulo, instruccion, actividad="representacion", habilidad="Representar"):
    """Marca una función como plantilla de ejercicio con figura: título de su sección, instrucción (empieza con un
    verbo, regla 25), actividad (lista cerrada) y habilidad principal."""
    assert actividad in ("practica", "representacion", "calculo_mental", "numero_que_falta", "detecta_el_error",
                         "problema_rutinario", "problema_no_rutinario", "desafio"), actividad
    assert habilidad in HAB, habilidad

    def deco(fn):
        fn.titulo, fn.instruccion, fn.actividad, fn.habilidad = titulo, instruccion, actividad, habilidad
        return fn
    return deco


def D(v):
    """Número con coma decimal para LaTeX (int, Fraction o float con pocas cifras)."""
    if isinstance(v, Q) and v.denominator != 1:
        return T(v)
    v = float(v)
    if abs(v - round(v)) < 1e-9:
        return str(int(round(v)))
    return f"{v:.2f}".rstrip("0").rstrip(".").replace(".", "{,}")


def S(v):
    """Número entre paréntesis si es negativo (para reemplazar en una expresión)."""
    t = T(v) if isinstance(v, (int, Q)) else D(v)
    return f"({t})" if (v < 0) else t


def enun(texto, marca, preguntas=()):
    """Enunciado: texto y preguntas a), b), ... y la figura al final. Así la guía pone la figura al lado del texto
    (editorial._enunciado) y los incisos en su tabla (latex.incisos)."""
    t = texto
    if preguntas:
        t += " " + " ".join(f"{'abcdefgh'[i]}) {q}" for i, q in enumerate(preguntas))
    return f"{t}\\\\{marca}"


def sol(*partes):
    """Solución por partes a), b), ..."""
    if len(partes) == 1:
        return partes[0]
    return " ".join(f"{'abcdefgh'[i]}) {p}" for i, p in enumerate(partes))


def ro(t):
    return f"\\ro{{{t}}}"


def plano(xr, yr, ancho=4.6, alto_max=5.0, **kw):
    """Plano con cuadrícula de paso 1 (o 2 si el rango es grande) y unidades iguales si cabe."""
    w = xr[1] - xr[0]
    h = yr[1] - yr[0]
    px = 1 if w <= 14 else 2
    py = 1 if h <= 14 else (2 if h <= 28 else 5)
    ux = ancho / w
    uy = ux if px == py and h * ux <= alto_max else min(alto_max, max(3.2, h * ux)) / h
    mx = px * (2 if w / px > 8 else 1)
    my = py * (2 if h / py > 8 else 1)
    return A.Plano(xr, yr, ux=ux, uy=uy, paso=(px, py), marcas=(mx, my), **kw)


def rango(vals, margen=1, minimo=6):
    """Rango entero que contiene los valores (y el 0) con margen."""
    a = math.floor(min(list(vals) + [0])) - margen
    b = math.ceil(max(list(vals) + [0])) + margen
    while b - a < minimo:
        a, b = a - 1, b + 1
    return a, b


def contexto(xr, yr, tx, ty, ancho=5.0, alto=3.8, px=1, py=1, mx=None, my=None):
    """Plano del primer cuadrante con nombres de ejes (gráficos en contexto)."""
    return A.Plano(xr, yr, ux=ancho / (xr[1] - xr[0]), uy=alto / (yr[1] - yr[0]), paso=(px, py),
                   marcas=(mx or px, my or py), titulos=(tx, ty))


def entero(q):
    return Q(q).denominator == 1


def elegir_dif(dif, opciones):
    """opciones: {dificultad: valor}; devuelve el de la dificultad sugerida o el primero disponible."""
    return opciones.get(dif) if dif in opciones else next(iter(opciones.values()))


def sagital(A_, B_, pares, nombres=("A", "B")):
    """Diagrama de flechas (sagital) de una relación de A en B, en TikZ. A_, B_: listas de elementos (texto LaTeX
    sin $); pares: [(a, b)]. Las flechas no llevan color propio (se leen en blanco y negro)."""
    h = max(len(A_), len(B_)) * 0.62 + 0.5
    out = ["\\begin{tikzpicture}[font=\\small]",
           f"\\draw[thick] (0,0) ellipse (0.75 and {h / 2:.2f});", f"\\draw[thick] (3.4,0) ellipse (0.75 and {h / 2:.2f});",
           f"\\node[above] at (0,{h / 2 + 0.02:.2f}) {{${nombres[0]}$}};", f"\\node[above] at (3.4,{h / 2 + 0.02:.2f}) {{${nombres[1]}$}};"]

    def ys(n):
        return [((n - 1) / 2 - i) * 0.62 for i in range(n)]
    pa = {a: y for a, y in zip(A_, ys(len(A_)))}
    pb = {b: y for b, y in zip(B_, ys(len(B_)))}
    for a, y in pa.items():
        out.append(f"\\node at (0,{y:.2f}) {{${a}$}};")
    for b, y in pb.items():
        out.append(f"\\node at (3.4,{y:.2f}) {{${b}$}};")
    for a, b in pares:
        out.append(f"\\draw[-{{Latex[length=1.6mm]}}, thin] (0.32,{pa[a]:.2f}) -- (3.05,{pb[b]:.2f});")
    out.append("\\end{tikzpicture}")
    return "\n".join(out)
