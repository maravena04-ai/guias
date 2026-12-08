"""Regla 30 · 3M-EST-DISP (medidas de dispersión, 3° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as F

from util import E, S, num


def s2_desv_media(r):
    while True:
        d = sorted(r.sample(range(1, 30), 4)); m = F(sum(d), 4)
        if m.denominator == 1:
            break
    dm = F(sum(abs(x - m) for x in d), 4)
    return S(f"Los datos ${'$; $'.join(map(str, d))}$ tienen media ${num(int(m))}$. ¿Cuál es su desviación media?", f"${num(float(dm))}$",
             [(f"${num(float(F(sum(x - m for x in d), 4)))}$", "no usa valor absoluto"), (f"${num(float(sum(abs(x - m) for x in d)))}$", "no divide por la cantidad de datos"), (f"${num(d[-1] - d[0])}$", "calcula el rango")], "Promedio de las distancias a la media.", "M") if len({dm, 0, sum(abs(x - m) for x in d), d[-1] - d[0]}) == 4 else None


def s2_mayor(r):
    m = r.randint(10, 20); a = [m - 1, m, m + 1]; b = [m - 6, m, m + 6]
    return S(f"Los conjuntos A: ${', '.join(map(str, a))}$ y B: ${', '.join(map(str, b))}$ tienen la misma media. ¿Cuál tiene mayor desviación media?", "B",
             [("A", "mira solo los valores centrales"), ("Tienen la misma", "cree que igual media implica igual dispersión"), ("No se puede saber", "no calcula")], "Los datos de B están más lejos de la media.", "B", "Argumentar")


def e6_cv(r):
    m, s = r.choice([(40, 6), (80, 12), (150, 15), (25, 4)])
    return E("Calcula el coeficiente de variación e indica si los datos son homogéneos (CV menor que $30\\%$, aproximadamente).", f"Media ${m}$ y desviación estándar ${s}$.",
             f"$CV=\\dfrac{{{s}}}{{{m}}}\\cdot100=\\ro{{{num(round(100 * s / m, 1))}\\%}}$: {'homogéneos' if 100 * s / m < 30 else 'heterogéneos'}.", "M")


def e6_compara(r):
    m1, s1 = r.choice([(160, 8), (170, 10)]); m2, s2 = r.choice([(60, 6), (50, 8)])
    c1, c2 = 100 * s1 / m1, 100 * s2 / m2
    return E("Compara la variabilidad relativa de las dos variables usando el coeficiente de variación.", f"Estatura: media ${m1}$ cm, $\\sigma={s1}$ cm. Masa: media ${m2}$ kg, $\\sigma={s2}$ kg.",
             f"CV estatura ${num(round(c1, 1))}\\%$; CV masa ${num(round(c2, 1))}\\%$: es más variable \\ro{{{'la masa' if c2 > c1 else 'la estatura'}}}.", "A", "Argumentar")



def e6_despeja(r):
    m, cv = r.choice([(50, 10), (80, 15), (120, 5), (40, 25)])
    return E("Calcula la desviación estándar a partir del coeficiente de variación.", f"Un conjunto tiene media ${m}$ y coeficiente de variación ${cv}\\%$.",
             f"$\\sigma={num(cv / 100)}\\cdot{m}=\\ro{{{num(cv * m / 100)}}}$.", "M")


def e6_media(r):
    s, cv = r.choice([(4, 10), (6, 20), (9, 15), (5, 25)])
    return E("Calcula la media a partir del coeficiente de variación.", f"Un conjunto tiene desviación estándar ${s}$ y coeficiente de variación ${cv}\\%$.",
             f"$\\bar x=\\dfrac{{{s}}}{{{num(cv / 100)}}}=\\ro{{{num(round(s * 100 / cv, 2))}}}$.", "M")


def e6_tres(r):
    datos = [("A", r.choice([20, 40]), r.choice([2, 4])), ("B", r.choice([50, 100]), r.choice([10, 15])), ("C", r.choice([200, 300]), r.choice([20, 30]))]
    cvs = [(n, 100 * s / m) for n, m, s in datos]
    mas = min(cvs, key=lambda x: x[1])[0]
    return E("Calcula el coeficiente de variación de cada grupo e indica cuál es el más homogéneo.", "; ".join(f"Grupo {n}: media ${m}$, $\\sigma={s}$" for n, m, s in datos) + ".",
             "; ".join(f"{n}: ${num(round(c, 1))}\\%$" for n, c in cvs) + f". Más homogéneo: \\ro{{{mas}}}.", "A") if len({round(c, 1) for _, c in cvs}) == 3 else None


def e6_unidades(r):
    m, s = r.choice([(170, 7), (65, 9)])
    return E("Calcula el coeficiente de variación con los datos en dos unidades distintas y explica qué observas.", f"Media ${m}$ cm y $\\sigma={s}$ cm (o media ${num(m / 100)}$ m y $\\sigma={num(s / 100)}$ m).",
             f"En ambos casos $CV={num(round(100 * s / m, 1))}\\%$: el coeficiente de variación no depende de la unidad.", "M", "Argumentar")


def s6_cv(r):
    m, s = r.choice([(60, 9), (250, 25), (80, 20), (30, 3)])
    return S(f"Un conjunto tiene media ${m}$ y desviación estándar ${s}$. ¿Cuál es su coeficiente de variación?", f"${num(round(100 * s / m, 1))}\\%$",
             [(f"${num(round(100 * m / s, 1))}\\%$", "divide al revés"), (f"${s}\\%$", "da la desviación como porcentaje"), (f"${num(round(s / m, 2))}\\%$", "no multiplica por 100")], f"$\\dfrac{{{s}}}{{{m}}}\\cdot100$.", "M")


def e7_maquinas(r):
    m = r.randint(48, 60); a, b = r.sample([1, 2, 3, 5, 8], 2)
    return E("Decide cuál opción conviene y justifica usando la media y la desviación estándar.", f"Dos máquinas llenan botellas de ${m}$ cL en promedio; la máquina A tiene $\\sigma={a}$ cL y la B, $\\sigma={b}$ cL. ¿Cuál es más confiable?",
             f"Tienen la misma media; es más confiable la \\ro{{{'A' if a < b else 'B'}}} porque varía menos.", "M", "Argumentar")


def e7_jugador(r):
    m1, s1, m2, s2 = 15, r.choice([2, 3]), 16, r.choice([7, 8])
    return E("Decide y justifica usando la media y la desviación estándar.", f"Un entrenador debe elegir a un jugador para un partido decisivo. A anota en promedio ${m1}$ puntos con $\\sigma={s1}$; B anota ${m2}$ con $\\sigma={s2}$.",
             f"B tiene un promedio algo mayor, pero A es mucho más regular. Si se busca seguridad conviene \\ro{{A}}; B es más arriesgado.", "A", "Argumentar")


def e7_rango_normal(r):
    m, s = r.choice([(500, 20), (75, 5), (1000, 15)])
    return E("Usa la regla de que la mayoría de los datos está entre $\\bar x-2\\sigma$ y $\\bar x+2\\sigma$ para decidir.", f"Los paquetes de una fábrica tienen media ${m}$ g y $\\sigma={s}$ g. ¿Es raro un paquete de ${m - 3 * s}$ g?",
             f"El intervalo usual es $[{m - 2 * s},{m + 2 * s}]$; ${m - 3 * s}$ g queda fuera: \\ro{{es un valor poco común}}.", "A", "Argumentar")


def e7_inversion(r):
    a, sa, b, sb = 5, r.choice([1, 2]), r.choice([7, 8]), r.choice([6, 9])
    return E("Compara las dos inversiones considerando rentabilidad media y riesgo (desviación estándar).", f"Inversión A: rentabilidad media ${a}\\%$, $\\sigma={sa}\\%$. Inversión B: media ${b}\\%$, $\\sigma={sb}\\%$.",
             "B promete más rentabilidad, pero tiene mucho más riesgo; A es más segura. La decisión depende de cuánto riesgo se quiere asumir.", "A", "Argumentar")


def e7_tiempos(r):
    a = sorted(r.sample(range(20, 30), 5)); b = [a[2] - 6, a[2] - 2, a[2], a[2] + 2, a[2] + 6]
    return E("Calcula la media y el rango de cada ruta y decide cuál conviene para llegar siempre a tiempo.", f"Tiempos (min) por la ruta A: ${'$, $'.join(map(str, a))}$. Ruta B: ${'$, $'.join(map(str, b))}$.",
             f"Medias: A ${num(sum(a) / 5)}$, B ${num(sum(b) / 5)}$. Rangos: A ${a[-1] - a[0]}$, B ${b[-1] - b[0]}$. Conviene \\ro{{la ruta A}}: su tiempo varía menos.", "M", "Argumentar")


def e7_nota(r):
    m, s = r.choice([(5.0, 0.5), (4.8, 0.8)]); x = round(m + 2 * s, 1)
    return E("Calcula a cuántas desviaciones estándar de la media está el dato e interpreta.", f"En una prueba la media fue ${num(m)}$ y $\\sigma={num(s)}$. Un estudiante obtuvo ${num(x)}$.",
             f"$\\dfrac{{{num(x)}-{num(m)}}}{{{num(s)}}}=\\ro{{2}}$ desviaciones sobre la media: es un resultado muy alto.", "M")


def s7_regular(r):
    a, b = r.sample([2, 4, 6, 9], 2)
    return S(f"Dos atletas corren $100$ m con el mismo tiempo promedio; A con $\\sigma={a}$ décimas y B con $\\sigma={b}$ décimas. ¿Cuál es más regular?", f"{'A' if a < b else 'B'}",
             [(f"{'B' if a < b else 'A'}", "cree que más desviación es más regular"), ("Ambos por igual", "mira solo la media"), ("No se puede saber", "no usa la desviación")], "Menor desviación, más regular.", "B")


PLANTILLAS = {
    2: {"sm": [s2_desv_media, s2_mayor]},
    6: {"ej": [e6_cv, e6_compara, e6_despeja, e6_media, e6_tres, e6_unidades], "sm": [s6_cv]},
    7: {"ej": [e7_maquinas, e7_jugador, e7_rango_normal, e7_inversion, e7_tiempos, e7_nota], "sm": [s7_regular]},
}
