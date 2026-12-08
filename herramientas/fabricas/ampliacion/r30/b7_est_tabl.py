"""Regla 30 · 7B-EST-TABL (tablas y gráficos, 7° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figs import Figuras  # noqa: E402
from graf import linea  # noqa: E402
from util import S, num  # noqa: E402

FIG = Figuras("7B-EST-TABL")
MESES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago"]
TEMAS = [("las entradas vendidas en un cine", "entradas", 20), ("los kilos de papel reciclados en un liceo", "kg", 10),
         ("las visitas a la biblioteca municipal", "visitas", 20), ("los litros de leche producidos en una granja (en cientos)", "cientos de L", 5)]


# ------------------------------------------------------------------ 02 muestreo
def s2_porcentaje(r):
    n = r.choice([20, 25, 40, 50]); k = r.randint(2, n - 2)
    if (100 * k) % n:
        return None
    pc = 100 * k // n
    obj = r.choice(["tienen mascota", "practican un deporte", "usan bicicleta", "leen todos los días"])
    return S(f"En una muestra de ${n}$ estudiantes, ${k}$ {obj}. ¿Qué porcentaje de la muestra {obj}?", f"${pc}\\%$",
             [(f"${k}\\%$", "da la cantidad como porcentaje"), (f"${100 - pc}\\%$", "da el complemento"), (f"${num(round(n / k, 1))}\\%$", "divide al revés")], f"$\\dfrac{{{k}}}{{{n}}}\\cdot100={pc}\\%$.", "B") if len({pc, k, 100 - pc, round(n / k, 1)}) == 4 else None


def s2_representativa(r):
    t = r.choice(["el deporte favorito de los estudiantes de un liceo", "el tiempo que usan el celular los estudiantes de un colegio", "la comida favorita de los estudiantes de una escuela"])
    return S(f"Se quiere estudiar {t}. ¿Cuál muestra es más representativa?", "Estudiantes elegidos al azar de todos los cursos",
             [("Los estudiantes de un solo curso", "no considera la variedad de cursos"), ("Los amigos del encuestador", "elige por conveniencia"), ("Los primeros diez que llegan al colegio", "no elige al azar")],
             "Una muestra al azar de todos los cursos representa mejor a la población.", "M", "Argumentar")


def s2_estima(r):
    n = r.choice([20, 40, 50]); k = r.randint(2, n // 2); N = r.choice([300, 500, 600, 800, 1000])
    if (N * k) % n:
        return None
    e = N * k // n
    return S(f"En una encuesta a ${n}$ vecinos de una comuna de ${num(N)}$ hogares, ${k}$ reciclan en casa. ¿Cuántos hogares de la comuna se estima que reciclan?", f"${num(e)}$",
             [(f"${k}$", "no amplía a la población"), (f"${num(N - e)}$", "da los que no reciclan"), (f"${num(N // n)}$", "divide la población por la muestra")], f"$\\dfrac{{{k}}}{{{n}}}\\cdot{num(N)}={num(e)}$.", "M", "Modelar") if len({e, k, N - e, N // n}) == 4 else None


# ------------------------------------------------------------------ 08 gráfico de líneas
def datos_linea(r):
    tema, uni, paso = r.choice(TEMAS)
    n = r.randint(5, 6)
    vals = [paso * r.randint(1, 9) for _ in range(n)]
    if len(set(vals)) < n:
        return None
    return tema, uni, paso, MESES[:n], vals


def s8_minimo(r):
    d = datos_linea(r)
    if not d:
        return None
    tema, uni, paso, et, v = d
    k = v.index(min(v)); g = FIG(linea(et, v, paso, uni))
    otros = [m for m in et if m != et[k]]
    kmax = v.index(max(v))
    return S(f"El gráfico muestra {tema}. ¿En qué mes se registró el valor más bajo?\\\\{g}", et[k],
             [(et[kmax], "busca el más alto"), (otros[0] if otros[0] != et[kmax] else otros[1], "lee el primer mes"), (et[-1] if et[-1] not in (et[k], et[kmax]) else et[-2] if et[-2] not in (et[k], et[kmax]) else otros[2], "lee el último mes")],
             f"El punto más bajo está en {et[k]} (${v[k]}$).", "B", "Representar")


def s8_baja(r):
    d = datos_linea(r)
    if not d:
        return None
    tema, uni, paso, et, v = d
    dif = [v[i + 1] - v[i] for i in range(len(v) - 1)]
    k = dif.index(min(dif))
    if dif[k] >= 0 or dif.count(dif[k]) > 1:
        return None
    g = FIG(linea(et, v, paso, uni))
    kmax = dif.index(max(dif))
    pares = [f"{et[i]} y {et[i + 1]}" for i in range(len(v) - 1)]
    otros = [x for i, x in enumerate(pares) if i not in (k, kmax)]
    return S(f"El gráfico muestra {tema}. ¿Entre qué meses consecutivos hubo la mayor disminución?\\\\{g}", pares[k],
             [(pares[kmax], "busca el mayor aumento"), (otros[0], "mira solo el valor más bajo"), (f"{et[0]} y {et[-1]}", "compara meses no consecutivos")],
             f"La mayor caída es de ${-dif[k]}$, entre {pares[k]}.", "M", "Representar") if len(otros) >= 1 else None


def s8_diferencia(r):
    d = datos_linea(r)
    if not d:
        return None
    tema, uni, paso, et, v = d
    i, j = sorted(r.sample(range(len(v)), 2))
    g = FIG(linea(et, v, paso, uni))
    dd = abs(v[j] - v[i])
    return S(f"El gráfico muestra {tema}. ¿Cuál es la diferencia entre {et[i]} y {et[j]}?\\\\{g}", f"${dd}$",
             [(f"${v[i] + v[j]}$", "suma los valores"), (f"${max(v[i], v[j])}$", "da solo el mayor"), (f"${dd + paso}$", "lee mal una línea de la cuadrícula")], f"$|{v[j]}-{v[i]}|={dd}$.", "M", "Representar") if dd and len({dd, v[i] + v[j], max(v[i], v[j]), dd + paso}) == 4 else None


# ------------------------------------------------------------------ 09 elegir gráfico
def s9_elegir(r):
    casos = [("el porcentaje de estudiantes que prefiere cada fruta", "Gráfico circular", "las partes de un total"),
             ("cómo cambió el precio del pan durante un año", "Gráfico de líneas", "un cambio en el tiempo"),
             ("la cantidad de estudiantes de cada curso que va a la feria", "Gráfico de barras", "comparar categorías")]
    t, c, por = r.choice(casos)
    otros = [x for x in ["Gráfico circular", "Gráfico de líneas", "Gráfico de barras", "Tabla de frecuencias sin gráfico"] if x != c]
    return S(f"¿Qué gráfico es el más adecuado para mostrar {t}?", c, [(o, e) for o, e in zip(otros, ["no considera qué se quiere mostrar", "elige por costumbre", "no grafica"])],
             f"Se quiere mostrar {por}.", "M", "Representar")


def s9_engano(r):
    a, b = r.choice([(52, 55), (70, 74), (91, 96)])
    return S(f"Un gráfico de barras muestra ventas de ${a}$ y ${b}$ unidades, pero su eje vertical empieza en ${a - 2}$. ¿Qué problema tiene?", "Exagera la diferencia entre las barras",
             [("Ninguno, es correcto", "no mira el inicio del eje"), ("Las barras deberían ser circulares", "confunde tipos de gráfico"), ("Disminuye la diferencia", "invierte el efecto")],
             "Al no partir en 0, una barra parece varias veces mayor.", "M", "Argumentar")


PLANTILLAS = {
    2: {"sm": [s2_porcentaje, s2_representativa, s2_estima]},
    8: {"sm": [s8_minimo, s8_baja, s8_diferencia]},
    9: {"sm": [s9_elegir, s9_engano]},
}
