"""Regla 30 · 1M-EST-DOS (dos variables, 1° medio). Las nubes de dos grupos usan círculos y cuadrados (blanco y negro)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figs import Figuras  # noqa: E402
from graf import nube  # noqa: E402
from util import E, S, num  # noqa: E402

FIG = Figuras("1M-EST-DOS")
PARES = [("Horas de estudio", "Nota", 10, 7, 2, 1), ("Temperatura (grados)", "Helados vendidos (decenas)", 30, 10, 5, 2),
         ("Edad (años)", "Estatura (dm)", 15, 18, 3, 3), ("Horas de pantalla", "Horas de sueño", 10, 10, 2, 2)]


def puntos(r, tend, xmax, ymax, n=10):
    pts = set()
    while len(pts) < n:
        x = r.randint(1, xmax)
        if tend > 0:
            y = round(x * ymax / xmax + r.uniform(-ymax * 0.12, ymax * 0.12))
        elif tend < 0:
            y = round(ymax - x * ymax / xmax + r.uniform(-ymax * 0.12, ymax * 0.12))
        else:
            y = r.randint(1, ymax)
        if 1 <= y <= ymax:
            pts.add((x, y))
    return sorted(pts)


# 03 nube de puntos
def s3_tendencia(r):
    t = r.choice([1, -1, 0]); xl, yl, xm, ym, xp, yp = r.choice(PARES)
    g = FIG(nube(puntos(r, t, xm, ym), xm, ym, xp, yp, xl, yl))
    c = {1: "Positiva: cuando una aumenta, la otra tiende a aumentar", -1: "Negativa: cuando una aumenta, la otra tiende a disminuir", 0: "No se observa una relación clara"}
    otros = [c[k] for k in (1, -1, 0) if k != t]
    return S(f"¿Qué relación muestra la nube de puntos entre «{xl}» y «{yl}»?\\\\{g}", c[t],
             [(otros[0], "lee mal la dirección de los puntos"), (otros[1], "no observa la forma de la nube"), ("Cada punto tiene el mismo valor en ambos ejes", "confunde la nube con una recta $y=x$")], "Se observa hacia dónde se inclina la nube.", "M", "Representar")


def s3_contar(r):
    xl, yl, xm, ym, xp, yp = r.choice(PARES); pts = puntos(r, r.choice([1, -1]), xm, ym)
    k = r.randint(2, xm - 2)
    n = sum(1 for x, y in pts if x > k)
    g = FIG(nube(pts, xm, ym, xp, yp, xl, yl))
    return S(f"Cada punto representa a una persona. ¿Cuántas personas tienen un valor mayor que ${k}$ en «{xl}»?\\\\{g}", f"${n}$",
             [(f"${len(pts) - n}$", "cuenta los menores o iguales"), (f"${sum(1 for x, y in pts if y > k)}$", "mira el eje vertical"), (f"${n + 1}$", "incluye el valor igual")], "Se cuentan los puntos a la derecha de ese valor.", "B", "Representar") if len({n, len(pts) - n, sum(1 for x, y in pts if y > k), n + 1}) == 4 else None


def s3_atipico(r):
    xl, yl, xm, ym, xp, yp = r.choice(PARES); pts = puntos(r, 1, xm, ym, 8)
    out = (r.randint(xm * 3 // 4, xm), r.randint(1, max(1, ym // 5)))
    if out in pts:
        return None
    g = FIG(nube(pts + [out], xm, ym, xp, yp, xl, yl))
    return S(f"En la nube de puntos, ¿cuál punto se aleja de la tendencia del resto?\\\\{g}", f"$({out[0]},{out[1]})$",
             [(f"$({pts[-1][0]},{pts[-1][1]})$", "elige el punto más a la derecha de la tendencia"), (f"$({pts[0][0]},{pts[0][1]})$", "elige el primero"), (f"$({out[1]},{out[0]})$", "invierte las coordenadas")], "Ese punto no sigue la tendencia creciente.", "M", "Representar") if out[0] != out[1] else None


def s3_cual_grafico(r):
    v = r.choice([("la estatura y el largo del pie de $30$ personas", "Una nube de puntos"), ("el número de horas de sueño y la nota de $25$ estudiantes", "Una nube de puntos")])
    return S(f"Para estudiar si hay relación entre {v[0]}, conviene usar:", v[1],
             [("Un gráfico circular", "es para partes de un total"), ("Un gráfico de líneas en el tiempo", "lo usa para cambios en el tiempo"), ("Un pictograma", "no muestra la relación entre dos variables")], "Cada persona aporta un par de valores.", "B", "Representar")


def s3_lectura(r):
    xl, yl, xm, ym, xp, yp = r.choice(PARES); pts = puntos(r, 1, xm, ym, 8)
    p = r.choice(pts)
    g = FIG(nube(pts, xm, ym, xp, yp, xl, yl))
    return S(f"En la nube de puntos hay una persona con valor ${p[0]}$ en «{xl}». ¿Qué valor tiene en «{yl}»?\\\\{g}", f"${p[1]}$",
             [(f"${p[0]}$", "repite el valor del eje horizontal"), (f"${p[1] + yp}$", "lee la línea siguiente de la cuadrícula"), (f"${max(1, p[1] - yp)}$", "lee la línea anterior")], "Se sube desde el eje horizontal hasta el punto.", "B", "Representar") if len({p[0], p[1], p[1] + yp, max(1, p[1] - yp)}) == 4 and sum(1 for x, y in pts if x == p[0]) == 1 else None


def s3_conclusion(r):
    return S("Una nube de puntos muestra que las personas que venden más helados también venden más protector solar. ¿Qué se puede concluir?", "Ambas variables están asociadas, pero eso no prueba que una cause la otra",
             [("Vender helados causa vender protector", "confunde asociación con causa"), ("No hay relación", "no lee la nube"), ("El protector solar hace que se vendan más helados", "invierte una causa imaginaria")], "Ambas pueden depender de una tercera variable (el calor).", "A", "Argumentar") if r else None


# 05 comparar poblaciones en una nube (círculos y cuadrados)
def dos_grupos(r):
    xl, yl, xm, ym, xp, yp = r.choice([("Horas de estudio", "Nota", 10, 7, 2, 1), ("Horas de deporte a la semana", "Horas de sueño", 10, 10, 2, 2)])
    g1 = puntos(r, 0, xm, ym, 7); g2 = puntos(r, 0, xm, ym, 7)
    alto = r.choice([1, 2])
    g1 = sorted({(x, min(ym, y + ym // 3)) if alto == 1 else (x, max(1, y - ym // 3)) for x, y in g1})
    g2 = [q for q in g2 if q not in g1]  # sin puntos encimados
    return xl, yl, xm, ym, xp, yp, g1, g2, alto


def e5_mayor(r):
    xl, yl, xm, ym, xp, yp, g1, g2, alto = dos_grupos(r)
    m1, m2 = F(sum(y for _, y in g1), len(g1)), F(sum(y for _, y in g2), len(g2))
    if m1 == m2:
        return None
    g = FIG(nube(g1, xm, ym, xp, yp, xl, yl, g2))
    mayor = "el curso A (círculos)" if m1 > m2 else "el curso B (cuadrados)"
    return E("Compara dónde se concentran los puntos de cada grupo y responde.", f"La nube muestra dos cursos: A con círculos y B con cuadrados. ¿Qué curso tiende a tener valores más altos en «{yl}»?\\\\{g}",
             f"Tiende a tener valores más altos \\ro{{{mayor}}}: sus puntos están más arriba (promedios ${num(round(float(m1), 1))}$ y ${num(round(float(m2), 1))}$).", "M", "Representar")


def e5_promedio(r):
    xl, yl, xm, ym, xp, yp, g1, g2, alto = dos_grupos(r)
    g = FIG(nube(g1, xm, ym, xp, yp, xl, yl, g2))
    m1 = F(sum(y for _, y in g1), len(g1))
    return E("Lee los valores en la nube y calcula lo pedido.", f"La nube muestra dos grupos: A con círculos y B con cuadrados. Calcula el promedio de «{yl}» del grupo A.\\\\{g}",
             f"Valores de A: ${', '.join(str(y) for _, y in g1)}$. Promedio $\\approx\\ro{{{num(round(float(m1), 2))}}}$.", "M", "Representar")


def e5_cuantos(r):
    xl, yl, xm, ym, xp, yp, g1, g2, alto = dos_grupos(r)
    k = r.randint(ym // 3, 2 * ym // 3)
    a = sum(1 for _, y in g1 if y > k); b = sum(1 for _, y in g2 if y > k)
    g = FIG(nube(g1, xm, ym, xp, yp, xl, yl, g2))
    return E("Cuenta en la nube los puntos de cada grupo que cumplen la condición.", f"La nube muestra dos grupos: A con círculos y B con cuadrados. ¿Cuántos de cada grupo tienen un valor mayor que ${k}$ en «{yl}»?\\\\{g}",
             f"Grupo A: \\ro{{${a}$}}; grupo B: \\ro{{${b}$}}.", "B", "Representar")


def e5_recta(r):
    xl, yl, xm, ym, xp, yp, g1, g2, alto = dos_grupos(r)
    g = FIG(nube(g1, xm, ym, xp, yp, xl, yl, g2))
    return E("Explica cómo podrías trazar una recta que separe los dos grupos y qué indica.", f"La nube muestra dos grupos: A con círculos y B con cuadrados.\\\\{g}",
             f"Una recta horizontal cerca de $y={ym // 2}$ deja la mayoría de los {'círculos' if alto == 1 else 'cuadrados'} arriba y {'los cuadrados' if alto == 1 else 'los círculos'} abajo: el grupo {'A' if alto == 1 else 'B'} tiende a tener valores mayores en «{yl}».", "A", "Argumentar")


def e5_tabla(r):
    a1, a2, b1, b2 = (r.randint(5, 20) for _ in range(4))
    return E("Calcula el porcentaje de cada grupo que cumple la condición y compara.", f"En el curso A, ${a1}$ estudiantes hacen deporte y ${a2}$ no. En el curso B, ${b1}$ hacen deporte y ${b2}$ no. ¿En qué curso es mayor el porcentaje que hace deporte?",
             f"A: ${num(round(100 * a1 / (a1 + a2), 1))}\\%$. B: ${num(round(100 * b1 / (b1 + b2), 1))}\\%$. Mayor en \\ro{{{'A' if a1 / (a1 + a2) > b1 / (b1 + b2) else 'B'}}}.", "M") if a1 / (a1 + a2) != b1 / (b1 + b2) else None


def e5_describe(r):
    xl, yl, xm, ym, xp, yp, g1, g2, alto = dos_grupos(r)
    g = FIG(nube(g1, xm, ym, xp, yp, xl, yl, g2))
    return E("Describe con tus palabras en qué se diferencian los dos grupos.", f"La nube muestra dos grupos: A con círculos y B con cuadrados.\\\\{g}",
             f"Ambos grupos se reparten a lo largo del eje horizontal, pero los puntos del grupo {'A' if alto == 1 else 'B'} están más arriba: tienden a tener valores mayores en «{yl}».", "M", "Argumentar")


def e5_rango(r):
    xl, yl, xm, ym, xp, yp, g1, g2, alto = dos_grupos(r)
    g = FIG(nube(g1, xm, ym, xp, yp, xl, yl, g2))
    ra = max(y for _, y in g1) - min(y for _, y in g1); rb = max(y for _, y in g2) - min(y for _, y in g2)
    return E("Calcula el rango de «" + yl + "» en cada grupo, leyendo la nube.", f"La nube muestra dos grupos: A con círculos y B con cuadrados.\\\\{g}",
             f"Rango A: ${ra}$; rango B: ${rb}$.", "M", "Representar")


def e5_mezcla(r):
    return E("Explica qué ventaja tiene usar símbolos distintos para dos grupos en una misma nube de puntos.", "Una nube muestra a hombres y mujeres con símbolos distintos (círculos y cuadrados).",
             "Permite comparar los dos grupos en un mismo gráfico y ver si tienen tendencias distintas, sin depender de colores.", "B", "Argumentar") if r else None


def s5_mayor(r):
    xl, yl, xm, ym, xp, yp, g1, g2, alto = dos_grupos(r)
    g = FIG(nube(g1, xm, ym, xp, yp, xl, yl, g2))
    c = "El grupo A (círculos)" if alto == 1 else "El grupo B (cuadrados)"
    o = "El grupo B (cuadrados)" if alto == 1 else "El grupo A (círculos)"
    return S(f"La nube compara dos grupos: A con círculos y B con cuadrados. ¿Qué grupo tiende a tener valores más altos en «{yl}»?\\\\{g}", c,
             [(o, "confunde los símbolos"), ("Ambos por igual", "no compara la altura de los puntos"), ("No se puede saber sin una tabla", "no lee el gráfico")], "Sus puntos están más arriba.", "M", "Representar")


def s5_separa(r):
    return S("En una nube con dos grupos, una recta que separa los puntos de cada grupo sirve para:", "mostrar que los grupos se comportan de forma diferente",
             [("calcular el promedio exacto de cada grupo", "cree que la recta da medidas exactas"), ("unir todos los puntos", "confunde con un gráfico de líneas"), ("eliminar los datos atípicos", "le asigna otra función")], "La recta resume la diferencia entre los grupos.", "M", "Argumentar") if r else None


def s5_porcentaje(r):
    a1, a2, b1, b2 = (r.randint(5, 20) for _ in range(4))
    pa, pb = a1 / (a1 + a2), b1 / (b1 + b2)
    if abs(pa - pb) < 0.05 or a1 > b1 and pa > pb or a1 < b1 and pa < pb:
        return None
    m = "B" if pb > pa else "A"
    return S(f"En el curso A, ${a1}$ de ${a1 + a2}$ estudiantes usan bicicleta; en el curso B, ${b1}$ de ${b1 + b2}$. ¿En qué curso es mayor la proporción que usa bicicleta?", f"En el curso {m}",
             [(f"En el curso {'A' if m == 'B' else 'B'}", "compara cantidades y no proporciones"), ("Son iguales", "no calcula"), ("No se puede comparar porque los cursos son de distinto tamaño", "no usa porcentajes")], f"A: ${num(round(100 * pa, 1))}\\%$; B: ${num(round(100 * pb, 1))}\\%$.", "A", "Argumentar")


def s5_simbolo(r):
    return S("Si una guía se imprime en blanco y negro, ¿cómo conviene distinguir dos grupos en una nube de puntos?", "Con símbolos distintos, por ejemplo círculos y cuadrados",
             [("Con dos colores", "no considera la impresión"), ("Con puntos del mismo tamaño y forma", "no distingue los grupos"), ("No se puede distinguir", "no conoce otras opciones")], "La forma se ve igual con o sin color.", "B", "Representar") if r else None


# 06 problemas con dos variables
def s6_recta(r):
    m, b = r.choice([2, 3, 4, 5]), r.randint(5, 30); x = r.randint(10, 30)
    return S(f"La recta de tendencia entre las horas de sol $x$ y los visitantes de una piscina $y$ (en decenas) es $y={m}x+{b}$. ¿Cuántas decenas de visitantes se estiman con ${x}$ horas de sol?", f"${m * x + b}$",
             [(f"${m * x}$", "olvida el término independiente"), (f"${m + x + b}$", "suma todo"), (f"${(x - b) // m if (x - b) % m == 0 else m * (x + b)}$", "despeja al revés")], f"${m}\\cdot{x}+{b}$.", "M", "Modelar") if len({m * x + b, m * x, m + x + b}) == 3 else None


def s6_doble(r):
    a, b, c, d = (r.randint(10, 40) for _ in range(4))
    t = a + b + c + d
    return S(f"En un curso, ${a}$ mujeres y ${b}$ hombres practican deporte, y ${c}$ mujeres y ${d}$ hombres no. Si se elige una persona al azar, ¿cuál es la probabilidad de que sea mujer y practique deporte?", f"$\\dfrac{{{a}}}{{{t}}}$",
             [(f"$\\dfrac{{{a}}}{{{a + c}}}$", "divide por el total de mujeres"), (f"$\\dfrac{{{a}}}{{{a + b}}}$", "divide por los que practican"), (f"$\\dfrac{{{a + c}}}{{{t}}}$", "calcula solo «mujer»")], "Celda sobre el total.", "M") if len({a + c, a + b, t}) == 3 else None


def s6_porcentaje(r):
    pm, pl = r.choice([60, 50, 40]), r.choice([30, 40, 50])
    return S(f"En un curso, el ${pm}\\%$ son mujeres y el ${pl}\\%$ de las mujeres usa lentes. ¿Qué porcentaje del curso son mujeres con lentes?", f"${num(pm * pl / 100)}\\%$",
             [(f"${pl}\\%$", "da el porcentaje solo de mujeres"), (f"${pm + pl}\\%$", "suma"), (f"${abs(pm - pl)}\\%$", "resta")], f"${num(pm / 100)}\\cdot{pl}\\%$.", "A") if len({pm * pl / 100, pl, pm + pl, abs(pm - pl)}) == 4 else None


def s6_causa(r):
    return S("Un estudio encuentra que los estudiantes que desayunan tienen mejores notas. ¿Qué afirmación es correcta?", "Hay una asociación, pero no prueba que desayunar cause mejores notas",
             [("Desayunar causa mejores notas", "confunde asociación con causa"), ("Las notas altas causan el desayuno", "invierte la relación"), ("No hay ninguna relación", "contradice el estudio")], "Puede haber otras variables involucradas.", "A", "Argumentar") if r else None


def s6_tabla_celdas(r):
    f, c = r.choice([(2, 3), (3, 3), (2, 4), (3, 4)])
    return S(f"Una tabla de doble entrada cruza una variable con ${f}$ categorías y otra con ${c}$. ¿Cuántas celdas interiores tiene?", f"${f * c}$",
             [(f"${f + c}$", "suma las categorías"), (f"${(f + 1) * (c + 1)}$", "cuenta también los totales"), (f"${f * c * 2}$", "duplica")], f"${f}\\cdot{c}$.", "B") if f * c != f + c else None


PLANTILLAS = {
    3: {"sm": [s3_tendencia, s3_contar, s3_atipico, s3_cual_grafico, s3_lectura, s3_conclusion]},
    5: {"ej": [e5_mayor, e5_promedio, e5_cuantos, e5_recta, e5_tabla, e5_describe, e5_rango, e5_mezcla], "sm": [s5_mayor, s5_separa, s5_porcentaje, s5_simbolo]},
    6: {"sm": [s6_recta, s6_doble, s6_porcentaje, s6_causa, s6_tabla_celdas]},
}
