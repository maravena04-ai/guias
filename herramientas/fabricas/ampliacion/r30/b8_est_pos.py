"""Regla 30 · 8B-EST-POS (medidas de posición, 8° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from util import E, S, num


def tabla(vals, frecs, titulo):
    filas = "\\\\".join(f"{v} & {f}" for v, f in zip(vals, frecs))
    return f"$\\begin{{array}}{{|c|c|}}\\hline \\text{{{titulo}}} & f\\\\\\hline {filas}\\\\\\hline\\end{{array}}$"


def posicion(acum, pos):
    for i, a in enumerate(acum):
        if pos <= a:
            return i


# 03 posición en tablas
def s3_mediana(r):
    vals = [0, 1, 2, 3, 4]; f = [r.randint(2, 9) for _ in vals]; n = sum(f)
    if n % 2 == 0:
        return None
    acum = [sum(f[:i + 1]) for i in range(5)]
    med = vals[posicion(acum, (n + 1) // 2)]
    moda = vals[f.index(max(f))]
    otros = [v for v in vals if v not in (med, moda)]
    return S(f"La tabla muestra el número de mascotas de ${n}$ familias. ¿Cuál es la mediana?\\\\ {tabla(vals, f, 'Mascotas')}", f"${med}$",
             [(f"${moda}$" if moda != med else f"${otros[1]}$", "da la moda"), (f"${otros[0]}$", "busca la posición en la columna de valores"), ("$2$" if med != 2 and moda != 2 and otros[0] != 2 else f"${otros[-1]}$", "elige el valor central de la tabla")],
             f"Posición $\\dfrac{{{n}+1}}{{2}}={(n + 1) // 2}$; en la frecuencia acumulada cae en ${med}$.", "M")


def s3_cuartil(r):
    vals = [1, 2, 3, 4, 5]; f = [r.randint(2, 8) for _ in vals]; n = sum(f)
    pos = (n + 1) / 4
    if pos != int(pos):
        return None
    acum = [sum(f[:i + 1]) for i in range(5)]
    q1 = vals[posicion(acum, int(pos))]
    otros = [v for v in vals if v != q1]
    return S(f"La tabla muestra las horas de estudio semanal de ${n}$ estudiantes. ¿Cuál es el primer cuartil?\\\\ {tabla(vals, f, 'Horas')}", f"${q1}$",
             [(f"${otros[0]}$", "lee la posición como valor"), (f"${otros[1]}$", "usa la frecuencia en vez de la acumulada"), (f"${otros[-1]}$", "calcula el tercer cuartil")],
             f"Posición $\\dfrac{{{n}+1}}{{4}}={int(pos)}$.", "A")


def s3_pos_percentil(r):
    n = r.choice([19, 39, 49, 79, 99]); k = r.choice([10, 20, 25, 40, 60, 75, 80, 90])
    pos = k * (n + 1) / 100
    if pos != int(pos):
        return None
    return S(f"En ${n}$ datos ordenados, ¿en qué posición está el percentil ${k}$? (usa $\\dfrac{{k(n+1)}}{{100}}$)", f"${int(pos)}$",
             [(f"${num(k * n / 100)}$", "usa $n$ en vez de $n+1$"), (f"${k}$", "da el percentil como posición"), (f"${n + 1 - int(pos)}$", "cuenta desde el final")], f"$\\dfrac{{{k}\\cdot{n + 1}}}{{100}}={int(pos)}$.", "M") if len({int(pos), k * n / 100, k, n + 1 - int(pos)}) == 4 else None


def s3_interpreta(r):
    k = r.choice([25, 70, 80, 90]); x = r.choice([52, 60, 650, 720])
    return S(f"El percentil ${k}$ de los puntajes de una prueba es ${x}$. ¿Qué significa?", f"El ${k}\\%$ de los puntajes es menor o igual que ${x}$",
             [(f"El ${k}\\%$ de los puntajes es mayor que ${x}$", "invierte el sentido"), (f"${k}$ estudiantes obtuvieron ${x}$", "confunde porcentaje con cantidad"), (f"El puntaje promedio es ${x}$", "lo confunde con la media")], "Es el valor que deja bajo él ese porcentaje.", "M", "Argumentar")


# 05 comparar poblaciones
def resumen(r):
    q1 = r.randint(30, 50); me = q1 + r.randint(4, 12); q3 = me + r.randint(4, 12)
    return q1, me, q3


def e5_compara(r):
    a, b = resumen(r), resumen(r)
    if a[1] == b[1] or a[2] - a[0] == b[2] - b[0]:
        return None
    ma = "A" if a[1] > b[1] else "B"; dis = "A" if a[2] - a[0] < b[2] - b[0] else "B"
    t = r.choice(["los puntajes de dos cursos en un ensayo", "los tiempos (en segundos) de dos equipos en una carrera de relevos", "las estaturas (en cm, sobre 100) de dos grupos"])
    return E("Compara los dos grupos usando la mediana y el rango intercuartílico, y escribe una conclusión.",
             f"Se registraron {t}. Grupo A: $Q_1={a[0]}$, $Me={a[1]}$, $Q_3={a[2]}$. Grupo B: $Q_1={b[0]}$, $Me={b[1]}$, $Q_3={b[2]}$.",
             f"Mayor mediana: grupo {ma}. RIC: A ${a[2] - a[0]}$, B ${b[2] - b[0]}$; el grupo \\ro{{{dis}}} es más homogéneo (menor RIC).", "M", "Argumentar")


def e5_ric(r):
    a = resumen(r)
    return E("Calcula el rango intercuartílico e interpreta qué indica.", f"Un grupo tiene $Q_1={a[0]}$ y $Q_3={a[2]}$.",
             f"$RIC={a[2]}-{a[0]}=\\ro{{{a[2] - a[0]}}}$: el $50\\%$ central de los datos está en un intervalo de ese ancho.", "B")


def e5_mismo(r):
    me = r.randint(40, 60); d1, d2 = r.sample([4, 6, 8, 12, 15], 2)
    return E("Explica en qué se parecen y en qué se diferencian los dos grupos.", f"Ambos grupos tienen mediana ${me}$, pero el grupo A tiene $RIC={d1}$ y el grupo B tiene $RIC={d2}$.",
             f"Tienen el mismo valor central, pero el grupo {'A' if d1 < d2 else 'B'} es más homogéneo (sus datos centrales están más juntos).", "M", "Argumentar")


def e5_decidir(r):
    a, b = resumen(r), resumen(r)
    if a[1] == b[1]:
        return None
    return E("Decide y justifica con las medidas de posición.", f"Se quiere elegir el curso con mejor rendimiento. Curso A: $Me={a[1]}$, $Q_3={a[2]}$. Curso B: $Me={b[1]}$, $Q_3={b[2]}$.",
             f"Conviene comparar las medianas: el curso \\ro{{{'A' if a[1] > b[1] else 'B'}}} tiene mayor mediana, es decir, la mitad de sus estudiantes supera un puntaje más alto.", "M", "Argumentar")


def e5_cuartil_sobre(r):
    a = resumen(r); n = r.choice([40, 80, 120])
    return E("Responde usando el significado de los cuartiles.", f"En un grupo de ${n}$ estudiantes, $Q_3={a[2]}$. ¿Cuántos estudiantes obtuvieron más de ${a[2]}$ aproximadamente?",
             f"Sobre el tercer cuartil queda el $25\\%$: unos \\ro{{${n // 4}$}} estudiantes.", "M")


def e5_datos(r):
    a = sorted(r.sample(range(10, 40), 7)); b = sorted(r.sample(range(10, 40), 7))
    if a[3] == b[3]:
        return None
    return E("Calcula la mediana de cada grupo y compáralas.", f"Grupo A: ${'$, $'.join(map(str, a))}$. Grupo B: ${'$, $'.join(map(str, b))}$.",
             f"Mediana A ${a[3]}$, mediana B ${b[3]}$: el grupo \\ro{{{'A' if a[3] > b[3] else 'B'}}} tiene mayor mediana.", "B")


def e5_rango(r):
    a = sorted(r.sample(range(1, 30), 7)); b = sorted(r.sample(range(1, 30), 7))
    if a[-1] - a[0] == b[-1] - b[0]:
        return None
    return E("Calcula el rango de cada grupo e indica cuál tiene datos más dispersos.", f"Grupo A: ${'$, $'.join(map(str, a))}$. Grupo B: ${'$, $'.join(map(str, b))}$.",
             f"Rango A ${a[-1] - a[0]}$, rango B ${b[-1] - b[0]}$: más disperso el grupo \\ro{{{'A' if a[-1] - a[0] > b[-1] - b[0] else 'B'}}}.", "B")


def s5_homogeneo(r):
    a, b = resumen(r), resumen(r)
    if a[2] - a[0] == b[2] - b[0]:
        return None
    h = "A" if a[2] - a[0] < b[2] - b[0] else "B"
    return S(f"Grupo A: $Q_1={a[0]}$, $Q_3={a[2]}$. Grupo B: $Q_1={b[0]}$, $Q_3={b[2]}$. ¿Qué grupo tiene los datos centrales más concentrados?", f"El grupo {h}",
             [(f"El grupo {'B' if h == 'A' else 'A'}", "compara solo $Q_3$"), ("Son iguales", "no calcula el rango intercuartílico"), ("No se puede saber sin la media", "cree que se necesita la media")], f"RIC: A ${a[2] - a[0]}$ y B ${b[2] - b[0]}$.", "M")


def s5_superan(r):
    n = r.choice([40, 60, 100, 200])
    return S(f"En un curso de ${n}$ estudiantes, la mediana de una prueba es $5{{,}}2$. ¿Cuántos estudiantes obtuvieron $5{{,}}2$ o más, aproximadamente?", f"${n // 2}$",
             [(f"${n // 4}$", "lo confunde con un cuartil"), (f"${num(5.2 * n / 10)}$", "usa la nota como porcentaje"), (f"${n}$", "cree que todos")], "La mediana deja la mitad de los datos a cada lado.", "B")


# 06 gráficos engañosos
def s6_eje(r):
    a = r.choice([80, 90, 120]); b = a + r.choice([5, 10]); base = a - 5
    v = (b - base) / (a - base)
    return S(f"Ventas de ${a}$ y ${b}$ unidades se grafican con barras y el eje vertical comienza en ${base}$. ¿Cuántas veces más alta se ve la barra mayor?", f"${num(round(v, 1))}$ veces",
             [(f"${num(round(b / a, 2))}$ veces", "calcula la proporción real"), (f"${b - a}$ veces", "usa la diferencia"), ("$2$ veces" if round(v, 1) != 2 else "$4$ veces", "estima a ojo")], f"Alturas visibles: ${a - base}$ y ${b - base}$.", "A") if round(v, 1) != round(b / a, 2) else None


def s6_area(r):
    k = r.choice([2, 3])
    return S(f"En un pictograma, un dibujo se agranda ${k}$ veces en alto y ${k}$ veces en ancho para mostrar una cantidad ${k}$ veces mayor. ¿Cuántas veces más grande se ve?", f"${k * k}$ veces",
             [(f"${k}$ veces", "mira solo una dimensión"), (f"${2 * k}$ veces", "suma las dimensiones"), (f"${k ** 3}$ veces", "lo trata como volumen")], "El área crece al cuadrado del factor.", "A", "Argumentar") if k * k != 2 * k else None


def s6_circular(r):
    a, b, c = r.randint(20, 50), r.randint(20, 40), r.randint(20, 40)
    if a + b + c == 100:
        return None
    return S(f"Un gráfico circular muestra tres sectores de ${a}\\%$, ${b}\\%$ y ${c}\\%$. ¿Qué problema tiene?", f"Los porcentajes suman ${a + b + c}\\%$ y no $100\\%$",
             [("Ninguno", "no suma los porcentajes"), ("Tiene pocos sectores", "cree que importa la cantidad de sectores"), ("Debería ser de barras", "confunde el problema")], "Las partes de un total deben sumar 100 %.", "M", "Argumentar")


def s6_escala(r):
    return S("Dos gráficos de líneas muestran los mismos datos, pero uno usa una escala vertical mucho más estirada. ¿Qué efecto produce?", "Los cambios parecen más grandes de lo que son",
             [("Los datos cambian", "cree que la escala modifica los datos"), ("Los cambios parecen más pequeños", "invierte el efecto"), ("No produce ningún efecto", "no considera la escala")], "Estirar la escala exagera la pendiente.", "M", "Argumentar") if r else None


def s6_eje_quebrado(r):
    a = r.choice([1000, 2000, 5000])
    return S(f"Un gráfico de barras de precios entre $\\${num(a)}$ y $\\${num(a + 200)}$ no indica dónde empieza el eje vertical. ¿Qué debería revisar el lector?", "Desde qué valor parte el eje vertical",
             [("El color de las barras", "se fija en lo decorativo"), ("El título del gráfico solamente", "no revisa la escala"), ("El ancho de las barras", "confunde la medida")], "Si el eje no parte en 0, las diferencias se exageran.", "B", "Argumentar")


def s6_muestra(r):
    n = r.choice([5, 8, 10])
    return S(f"Un afiche dice: «El $80\\%$ prefiere nuestro jugo», pero se encuestó solo a ${n}$ personas. ¿Qué problema tiene la conclusión?", "La muestra es muy pequeña para generalizar",
             [("El porcentaje está mal calculado", "no revisa el tamaño"), ("Debería decir $8$ personas", "confunde porcentaje con cantidad"), ("Ninguno", "acepta la afirmación")], "Con tan pocos datos la conclusión no es confiable.", "M", "Argumentar")


def s6_corte(r):
    a = r.choice([2018, 2019, 2020])
    return S(f"Un gráfico muestra la venta de una empresa solo desde {a + 3} hasta {a + 4}, cuando subió, y omite los años anteriores en que bajó. ¿Qué error comete?", "Elige un período que no muestra la tendencia completa",
             [("Usa una escala incorrecta", "confunde el tipo de error"), ("No tiene título", "se fija en un detalle menor"), ("Ninguno", "no ve la selección del período")], "Recortar el período puede engañar.", "M", "Argumentar")


def s6_3d(r):
    return S("Un gráfico circular en 3D inclinado hace que el sector de adelante se vea más grande. ¿Qué conviene hacer?", "Usar un gráfico circular plano o de barras",
             [("Agregar más colores", "no corrige la perspectiva"), ("Inclinarlo más", "aumenta la distorsión"), ("Quitar los porcentajes", "pierde información")], "La perspectiva distorsiona las áreas.", "M", "Argumentar") if r else None


PLANTILLAS = {
    3: {"sm": [s3_mediana, s3_cuartil, s3_pos_percentil, s3_interpreta]},
    5: {"ej": [e5_compara, e5_ric, e5_mismo, e5_decidir, e5_cuartil_sobre, e5_datos, e5_rango], "sm": [s5_homogeneo, s5_superan]},
    6: {"sm": [s6_eje, s6_area, s6_circular, s6_escala, s6_eje_quebrado, s6_muestra, s6_corte, s6_3d]},
}
