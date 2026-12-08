"""Regla 30 · 1M-EST-AGRU (datos agrupados, 1° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from util import E, S, num


def e1_intervalos(r):
    a = r.choice([140, 145, 150, 20, 30, 40]); w = r.choice([5, 10]); k = r.choice([4, 5, 6])
    lim = [a + w * i for i in range(k + 1)]
    ints = ", ".join(f"$[{lim[i]},{lim[i + 1]})$" for i in range(k))
    marcas = ", ".join(num((lim[i] + lim[i + 1]) / 2) for i in range(k))
    return E("Escribe los intervalos de igual amplitud que se piden y la marca de clase de cada uno.", f"${k}$ intervalos de amplitud ${w}$, desde ${a}$.",
             f"{ints}. Marcas de clase: ${marcas}$.", "M")


def s5_pos(r):
    n = r.choice([40, 48, 60, 80, 120]); k, K, nom = r.choice([(1, 4, "Q_1"), (3, 4, "Q_3"), (30, 100, "P_{30}"), (90, 100, "P_{90}")])
    pos = k * n / K
    return S(f"Con ${n}$ datos agrupados, ¿cuál es la posición de ${nom}$ según $k\\cdot\\dfrac{{n}}{{K}}$?", f"${num(pos)}$",
             [(f"${num(k * (n + 1) / K)}$", "usa $n+1$"), (f"${k}$", "da el número del cuartil o percentil"), (f"${num(n - pos)}$", "cuenta desde el final")], f"${k}\\cdot\\dfrac{{{n}}}{{{K}}}={num(pos)}$.", "M") if len({pos, k * (n + 1) / K, k, n - pos}) == 4 else None


def s5_intervalo(r):
    f = [r.randint(3, 12) for _ in range(5)]; n = sum(f); acum = [sum(f[:i + 1]) for i in range(5)]
    pos = n / 2
    i = next(j for j, a in enumerate(acum) if a >= pos)
    ints = [f"[{10 * j},{10 * j + 10})" for j in range(5)]
    otros = [x for j, x in enumerate(ints) if j != i]
    return S(f"Las frecuencias acumuladas de ${n}$ datos en los intervalos ${', '.join(ints)}$ son ${', '.join(map(str, acum))}$. ¿En qué intervalo está la mediana?", f"${ints[i]}$",
             [(f"${otros[0]}$", "mira el primer intervalo"), (f"${ints[f.index(max(f))]}$" if f.index(max(f)) != i else f"${otros[1]}$", "elige el de mayor frecuencia"), (f"${otros[-1]}$", "elige el último")],
             f"Posición $\\dfrac{{{n}}}{{2}}={num(pos)}$.", "M")


PLANTILLAS = {1: {"ej": [e1_intervalos]}, 5: {"sm": [s5_pos, s5_intervalo]}}
