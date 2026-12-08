"""Regla 30 · 7B-GEO-ANG (ángulos, 7° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figs import Figuras  # noqa: E402
from util import S  # noqa: E402

FIG = Figuras("7B-GEO-ANG")


def angulo_fig(g):
    a = math.radians(g)
    x, y = round(2.2 * math.cos(a), 3), round(2.2 * math.sin(a), 3)
    return FIG(f"\\begin{{tikzpicture}}[geo, scale=0.9]\n  \\draw[thick] (2.4,0) -- (0,0) -- ({x},{y});\n  \\draw (0.6,0) arc (0:{g}:0.6);\n  \\fill (0,0) circle (1.5pt) node[below left] {{$O$}};\n  \\node[below] at (2.2,0) {{$A$}};\n  \\node[above] at ({x},{y}) {{$B$}};\n\\end{{tikzpicture}}")


# 01 rectas, rayos y segmentos
def s1_segmentos(r):
    n = r.randint(3, 6)
    return S(f"Sobre una recta se marcan ${n}$ puntos distintos. ¿Cuántos segmentos distintos determinan?", f"${n * (n - 1) // 2}$",
             [(f"${n - 1}$", "cuenta solo los segmentos entre puntos vecinos"), (f"${n * (n - 1)}$", "cuenta cada segmento dos veces"), (f"${n}$", "cuenta los puntos")], f"Cada par de puntos forma un segmento: $\\dfrac{{{n}\\cdot{n - 1}}}{{2}}$.", "A") if len({n * (n - 1) // 2, n - 1, n * (n - 1), n}) == 4 else None


def s1_largo(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    return S(f"Los puntos $A$, $B$ y $C$ están en ese orden sobre una recta, con $\\overline{{AB}}={a}$ cm y $\\overline{{BC}}={b}$ cm. ¿Cuánto mide $\\overline{{AC}}$?", f"${a + b}$ cm",
             [(f"${abs(a - b)}$ cm", "resta los segmentos"), (f"${a * b}$ cm", "multiplica"), (f"${max(a, b)}$ cm", "toma el mayor")], "Los segmentos son consecutivos: se suman.", "B") if len({a + b, abs(a - b), a * b, max(a, b)}) == 4 else None


def s1_notacion(r):
    p, q = r.sample("ABCDEPQRMN", 2)
    return S(f"¿Qué representa la notación $\\overleftrightarrow{{{p}{q}}}$?", f"La recta que pasa por ${p}$ y ${q}$",
             [(f"El segmento de extremos ${p}$ y ${q}$", "lo confunde con $\\overline{" + p + q + "}$"), (f"El rayo de origen ${p}$", "lo confunde con un rayo"), (f"La distancia entre ${p}$ y ${q}$", "lo confunde con una medida")], "Las flechas en ambos lados indican una recta.", "B")


def s1_paralelas(r):
    return S("Dos rectas en un mismo plano que no se cortan nunca son:", "paralelas",
             [("perpendiculares", "confunde con rectas que forman ángulo recto"), ("secantes", "confunde con rectas que se cortan"), ("coincidentes", "confunde con la misma recta")], "No tienen puntos en común.", "B") if r else None


def s1_rayos(r):
    n = r.randint(2, 5)
    return S(f"Sobre una recta se marcan ${n}$ puntos. ¿Cuántos rayos con origen en esos puntos se pueden trazar sobre la recta?", f"${2 * n}$",
             [(f"${n}$", "traza un rayo por punto"), (f"${n - 1}$", "cuenta los espacios entre puntos"), (f"${n * n}$", "eleva")], "Desde cada punto salen dos rayos opuestos.", "A") if len({2 * n, n, n - 1, n * n}) == 4 else None


# 02 el ángulo y su medida
def s2_fig(r):
    g = r.choice([30, 45, 60, 120, 135, 150])
    f = angulo_fig(g)
    t = "agudo" if g < 90 else "obtuso"
    return S(f"¿Qué tipo de ángulo es $\\angle AOB$?\\\\{f}", f"Ángulo {t}",
             [(f"Ángulo {'obtuso' if t == 'agudo' else 'agudo'}", "estima mal la abertura"), ("Ángulo recto", "lo compara con una esquina"), ("Ángulo extendido", "lo confunde con una línea recta")], f"Mide ${g}^\\circ$.", "B", "Representar")


def s2_vertice(r):
    a, b, c = r.sample("ABCDEFPQRST", 3)
    return S(f"En el ángulo $\\angle {a}{b}{c}$, ¿cuál es el vértice?", f"${b}$",
             [(f"${a}$", "toma la primera letra"), (f"${c}$", "toma la última letra"), (f"$\\overrightarrow{{{b}{a}}}$", "da un lado")], "El vértice es la letra del medio.", "B")


def s2_reloj(r):
    h = r.choice([1, 2, 3, 4, 5, 6])
    return S(f"¿Qué ángulo forman las agujas de un reloj a las {h}:00?", f"${30 * h}^\\circ$",
             [(f"${h * 15}^\\circ$", "usa 15° por hora"), (f"${360 - 30 * h}^\\circ$", "mide el ángulo exterior"), (f"${h * 60}^\\circ$", "usa 60° por hora")], "Cada hora son $30^\\circ$.", "M") if len({30 * h, 15 * h, 360 - 30 * h, 60 * h}) == 4 else None


def s2_vuelta(r):
    k = r.choice([("media vuelta", 180), ("un cuarto de vuelta", 90), ("tres cuartos de vuelta", 270), ("un tercio de vuelta", 120)])
    return S(f"¿Cuántos grados mide un ángulo de {k[0]}?", f"${k[1]}^\\circ$",
             [(f"${360 - k[1]}^\\circ$" if 360 - k[1] != k[1] else "$360^\\circ$", "calcula lo que falta para la vuelta"), (f"${k[1] // 2}^\\circ$", "divide de más"), ("$100^\\circ$", "usa un sistema decimal")], "Una vuelta completa mide $360^\\circ$.", "B")


def s2_lados(r):
    a, b, c = r.sample("PQRSTUV", 3)
    return S(f"¿Cuáles son los lados del ángulo $\\angle {a}{b}{c}$?", f"$\\overrightarrow{{{b}{a}}}$ y $\\overrightarrow{{{b}{c}}}$",
             [(f"$\\overrightarrow{{{a}{b}}}$ y $\\overrightarrow{{{c}{b}}}$", "pone el origen al revés"), (f"$\\overline{{{a}{c}}}$", "une los extremos"), (f"$\\overrightarrow{{{a}{c}}}$ y $\\overrightarrow{{{c}{a}}}$", "no pasa por el vértice")], "Los lados son rayos con origen en el vértice.", "M")


# 03 sexagesimal
def s3_suma(r):
    g1, m1, g2, m2 = r.randint(10, 60), r.randint(20, 59), r.randint(10, 60), r.randint(20, 59)
    t = m1 + m2; g, m = g1 + g2 + t // 60, t % 60
    return S(f"¿Cuál es el resultado de ${g1}^\\circ {m1}'+{g2}^\\circ {m2}'$?", f"${g}^\\circ {m}'$",
             [(f"${g1 + g2}^\\circ {t}'$", "no convierte los minutos"), (f"${g1 + g2 + t // 100}^\\circ {t % 100}'$", "usa 100 minutos por grado"), (f"${g + 1}^\\circ {m}'$", "suma un grado de más")], "60 minutos forman un grado.", "M") if t >= 60 and t % 100 != m else None


def s3_resta(r):
    g1, m1, g2, m2 = r.randint(60, 89), r.randint(0, 30), r.randint(10, 50), r.randint(31, 59)
    tot = (g1 * 60 + m1) - (g2 * 60 + m2)
    return S(f"¿Cuál es el resultado de ${g1}^\\circ {m1}'-{g2}^\\circ {m2}'$?", f"${tot // 60}^\\circ {tot % 60}'$",
             [(f"${g1 - g2}^\\circ {abs(m1 - m2)}'$", "resta los minutos al revés"), (f"${tot // 60}^\\circ {(m1 + 100 - m2) % 100}'$", "pide 100 minutos"), (f"${g1 - g2}^\\circ {tot % 60}'$", "no descuenta el grado prestado")], "Se pide un grado prestado (60 minutos).", "M") if len({tot % 60, abs(m1 - m2), (m1 + 100 - m2) % 100}) == 3 else None


def s3_decimal(r):
    g, m = r.randint(10, 80), r.choice([6, 12, 15, 18, 24, 30, 36, 42, 45, 48, 54])
    return S(f"¿Cuánto es ${g}^\\circ {m}'$ en grados con decimales?", f"${g}{{,}}{str(m / 60)[2:]}^\\circ$",
             [(f"${g}{{,}}{m}^\\circ$", "escribe los minutos como decimales"), (f"${g}{{,}}{str(round(m / 100, 2))[2:]}^\\circ$", "divide por 100"), (f"${g + 1}{{,}}{str(m / 60)[2:]}^\\circ$", "suma un grado")], f"${m}'=\\dfrac{{{m}}}{{60}}^\\circ$.", "M") if str(m / 60)[2:] != str(m) and len(str(m / 60)) <= 5 else None


def s3_complemento(r):
    g, m = r.randint(20, 70), r.randint(1, 59)
    t = 90 * 60 - (g * 60 + m)
    return S(f"¿Cuál es el complemento de un ángulo de ${g}^\\circ {m}'$?", f"${t // 60}^\\circ {t % 60}'$",
             [(f"${90 - g}^\\circ {m}'$", "no resta los minutos"), (f"${(180 * 60 - g * 60 - m) // 60}^\\circ {(180 * 60 - g * 60 - m) % 60}'$", "calcula el suplemento"), (f"${90 - g}^\\circ {100 - m}'$", "usa 100 minutos por grado")], "Se resta de $90^\\circ=89^\\circ 60'$.", "M") if m != 60 - m else None


# 04 clasificación
def s4_tipo(r):
    g = r.choice([15, 37, 89, 91, 120, 179, 180, 200, 270])
    t = "agudo" if g < 90 else ("obtuso" if g < 180 else ("extendido" if g == 180 else "cóncavo"))
    otros = [x for x in ["agudo", "obtuso", "extendido", "cóncavo", "recto"] if x != t][:3]
    return S(f"Un ángulo de ${g}^\\circ$ es:", t, [(o, e) for o, e in zip(otros, ["confunde los rangos", "no compara con 90° y 180°", "elige otra categoría"])], "Agudo $<90^\\circ$; obtuso entre $90^\\circ$ y $180^\\circ$; extendido $=180^\\circ$; cóncavo entre $180^\\circ$ y $360^\\circ$.", "B")


def s4_suplemento(r):
    g = r.randint(20, 160)
    return S(f"¿Cuánto mide el suplemento de un ángulo de ${g}^\\circ$?", f"${180 - g}^\\circ$",
             [(f"${90 - g}^\\circ$" if g < 90 else f"${360 - g}^\\circ$", "calcula el complemento o el conjugado"), (f"${g}^\\circ$", "repite el ángulo"), (f"${360 - g}^\\circ$" if g < 90 else f"${g - 90}^\\circ$", "resta de otro número")], "Suplementarios suman $180^\\circ$.", "B") if g not in (90,) else None


def s4_complemento(r):
    g = r.randint(5, 85)
    return S(f"Si un ángulo mide ${g}^\\circ$, ¿cuánto mide su complemento?", f"${90 - g}^\\circ$",
             [(f"${180 - g}^\\circ$", "calcula el suplemento"), (f"${g}^\\circ$", "repite el ángulo"), (f"${360 - g}^\\circ$", "resta de una vuelta")], "Complementarios suman $90^\\circ$.", "B") if g != 45 else None


def s4_ecuacion(r):
    k = r.choice([2, 3, 4, 5])
    x = 180 / (k + 1)
    return S(f"Un ángulo es ${k}$ veces su suplemento. ¿Cuánto mide el ángulo?", f"${int(x * k)}^\\circ$",
             [(f"${int(x)}^\\circ$", "da el suplemento"), (f"${int(90 / (k + 1) * k)}^\\circ$", "usa el complemento"), (f"${180 // k}^\\circ$", "divide 180 por " + str(k))], f"$x+{k}x=180^\\circ$.", "A") if x == int(x) and (90 / (k + 1) * k) == int(90 / (k + 1) * k) and len({x * k, x, 90 / (k + 1) * k, 180 // k}) == 4 else None


def s4_conjugado(r):
    g = r.randint(30, 170)
    return S(f"¿Cuánto mide el ángulo que falta para completar una vuelta a partir de ${g}^\\circ$ (su conjugado)?", f"${360 - g}^\\circ$",
             [(f"${180 - g}^\\circ$", "calcula el suplemento"), (f"${90 - g}^\\circ$" if g < 90 else f"${g + 180}^\\circ$", "usa otro valor"), (f"${2 * g}^\\circ$", "duplica")], "Conjugados suman $360^\\circ$.", "M") if len({360 - g, 180 - g, 90 - g if g < 90 else g + 180, 2 * g}) == 4 else None


PLANTILLAS = {1: {"sm": [s1_segmentos, s1_largo, s1_notacion, s1_paralelas, s1_rayos]}, 2: {"sm": [s2_fig, s2_vertice, s2_reloj, s2_vuelta, s2_lados]},
              3: {"sm": [s3_suma, s3_resta, s3_decimal, s3_complemento]}, 4: {"sm": [s4_tipo, s4_suplemento, s4_complemento, s4_ecuacion, s4_conjugado]}}
