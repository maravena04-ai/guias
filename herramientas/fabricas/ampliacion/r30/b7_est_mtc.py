"""Regla 30 · 7B-EST-MTC (medidas de tendencia central, 7° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as F

from util import S, num, NOMBRES


def s7_falta(r):
    notas = [round(r.uniform(4, 6.5), 1) for _ in range(3)]
    meta = round(r.uniform(5, 6), 1)
    x = round(4 * meta - sum(notas), 1)
    if not 1 <= x <= 7:
        return None
    nom = r.choice(NOMBRES)
    return S(f"{nom} tiene las notas ${'$; $'.join(num(n) for n in notas)}$. ¿Qué nota necesita en la cuarta para que su promedio sea ${num(meta)}$?", f"${num(x)}$",
             [(f"${num(meta)}$", "cree que basta con sacar el promedio"), (f"${num(round(3 * meta - sum(notas), 1))}$", "usa 3 notas en vez de 4"), (f"${num(round(x + 0.5, 1))}$", "se equivoca al despejar")],
             f"$4\\cdot{num(meta)}-({'+'.join(num(n) for n in notas)})={num(x)}$.", "A") if len({x, meta, round(3 * meta - sum(notas), 1), round(x + 0.5, 1)}) == 4 else None


def s7_ponderado(r):
    n1, n2 = r.choice([(10, 30), (20, 20), (15, 25), (30, 10)]); p1, p2 = r.sample([4.5, 5.0, 5.5, 6.0, 6.5], 2)
    m = (n1 * p1 + n2 * p2) / (n1 + n2)
    return S(f"Un grupo de ${n1}$ estudiantes tiene promedio ${num(p1)}$ y otro de ${n2}$ tiene promedio ${num(p2)}$. ¿Cuál es el promedio de todos?", f"${num(round(m, 2))}$",
             [(f"${num(round((p1 + p2) / 2, 2))}$", "promedia los promedios sin ponderar"), (f"${num(max(p1, p2))}$", "da el mayor"), (f"${num(round(p1 + p2, 1))}$", "suma los promedios")],
             f"$\\dfrac{{{n1}\\cdot{num(p1)}+{n2}\\cdot{num(p2)}}}{{{n1 + n2}}}$.", "A") if n1 != n2 and round(m, 2) != round((p1 + p2) / 2, 2) else None


def s7_mediana_mejor(r):
    base = sorted(r.sample(range(300, 700, 10), 5)); out = r.choice([3000, 4000, 5000])
    return S(f"Los sueldos (en miles de pesos) de seis personas son ${'$, $'.join(str(x) for x in base)}$ y ${num(out)}$. ¿Qué medida representa mejor el sueldo típico?", "La mediana",
             [("La media", "no ve el efecto del dato extremo"), ("El rango", "confunde con una medida de dispersión"), ("El dato mayor", "elige el extremo")], "Un dato muy grande afecta a la media pero no a la mediana.", "M", "Argumentar")


def s7_compara(r):
    a = sorted(r.sample(range(3, 8), 3)); b = sorted(r.sample(range(3, 8), 3))
    ma, mb = F(sum(a), 3), F(sum(b), 3)
    if ma == mb:
        return None
    g = "A" if ma > mb else "B"
    o = "B" if g == "A" else "A"
    return S(f"En un juego, el equipo A obtuvo ${'$, $'.join(map(str, a))}$ puntos y el equipo B ${'$, $'.join(map(str, b))}$ puntos en tres rondas. ¿Qué equipo tuvo mayor promedio?", f"El equipo {g}",
             [(f"El equipo {o}", "compara solo un dato"), ("Tienen el mismo promedio", "no calcula"), ("No se puede saber", "cree que faltan datos")], f"Promedios: A ${num(round(float(ma), 2))}$ y B ${num(round(float(mb), 2))}$.", "B")


def s7_moda(r):
    t = r.choice([("talla de zapatillas", [36, 37, 38, 39, 40]), ("número de hermanos", [0, 1, 2, 3, 4])])
    m = r.choice(t[1]); otros = [x for x in t[1] if x != m]
    datos = [m] * 4 + r.sample(otros, 3) + r.sample(otros, 2)
    r.shuffle(datos)
    from collections import Counter
    c = Counter(datos)
    if c.most_common(2)[1][1] >= 4:
        return None
    med = sorted(datos)[len(datos) // 2]
    dist = [x for x in t[1] if x not in (m, med)]
    return S(f"Los datos de {t[0]} de un grupo son: ${'$, $'.join(map(str, datos))}$. ¿Cuál es la moda?", f"${m}$",
             [(f"${dist[0]}$", "elige un dato cualquiera"), (f"${num(round(sum(datos) / len(datos), 1))}$", "calcula la media"), (f"${max(datos)}$", "da el mayor")], f"${m}$ es el que más se repite.", "B") if round(sum(datos) / len(datos), 1) not in (m, dist[0], max(datos)) and m != max(datos) else None


PLANTILLAS = {7: {"sm": [s7_falta, s7_ponderado, s7_mediana_mejor, s7_compara, s7_moda]}}
