"""Regla 30 · 1M-EST-PROB (probabilidades, 1° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as F

from util import E, S, num, NOMBRES


def fr(q):
    q = F(q)
    return num(q.numerator) if q.denominator == 1 else f"\\dfrac{{{q.numerator}}}{{{q.denominator}}}"


def pc(q):
    return f"{num(round(float(q) * 100, 1))}\\%"


# 03 independientes
def e3_examen(r):
    k, n = r.choice([(2, 4), (3, 4), (2, 5), (3, 3)])
    return E("Calcula usando la regla multiplicativa para eventos independientes.", f"Un examen tiene ${k}$ preguntas de ${n}$ alternativas. Si se responde todo al azar, ¿cuál es la probabilidad de acertar todas?",
             f"$\\left(\\dfrac{{1}}{{{n}}}\\right)^{{{k}}}=\\ro{{{fr(F(1, n ** k))}}}$.", "M")


def e3_semaforo(r):
    p1, p2 = r.choice([(F(1, 2), F(1, 3)), (F(2, 5), F(1, 2)), (F(3, 4), F(2, 3))])
    return E("Calcula usando la regla multiplicativa para eventos independientes.", f"Para llegar al colegio se pasan dos semáforos independientes. La probabilidad de encontrar el primero en verde es ${fr(p1)}$ y el segundo, ${fr(p2)}$. ¿Cuál es la probabilidad de encontrar ambos en verde?",
             f"${fr(p1)}\\cdot{fr(p2)}=\\ro{{{fr(p1 * p2)}}}$.", "B")


def e3_ninguno(r):
    p = r.choice([F(1, 4), F(1, 5), F(1, 10), F(3, 10)]); n = r.choice([2, 3])
    return E("Calcula la probabilidad pedida usando el complemento y la regla multiplicativa.", f"Una máquina produce una pieza defectuosa con probabilidad ${fr(p)}$, de forma independiente. Si se revisan ${n}$ piezas, ¿cuál es la probabilidad de que ninguna sea defectuosa?",
             f"$\\left({fr(1 - p)}\\right)^{{{n}}}=\\ro{{{fr((1 - p) ** n)}}}$.", "M")


def e3_almenos(r):
    p = r.choice([F(1, 2), F(1, 3), F(1, 6)]); n = r.choice([2, 3])
    return E("Calcula usando el complemento: «al menos una vez» es lo contrario de «ninguna vez».", f"Se repite ${n}$ veces un experimento independiente con probabilidad de éxito ${fr(p)}$. ¿Cuál es la probabilidad de al menos un éxito?",
             f"$1-\\left({fr(1 - p)}\\right)^{{{n}}}=\\ro{{{fr(1 - (1 - p) ** n)}}}$.", "A")


def e3_verifica(r):
    a, b = r.choice([(F(1, 2), F(1, 3)), (F(2, 5), F(1, 4))]); ab = a * b if r.random() < 0.5 else a * b + F(1, 20)
    ind = ab == a * b
    return E("Decide si los eventos son independientes comprobando si $P(A\\cap B)=P(A)\\cdot P(B)$.", f"$P(A)={fr(a)}$, $P(B)={fr(b)}$ y $P(A\\cap B)={fr(ab)}$.",
             f"$P(A)\\cdot P(B)={fr(a * b)}$, que {'es igual' if ind else 'no es igual'} a ${fr(ab)}$: \\ro{{{'son' if ind else 'no son'} independientes}}.", "A", "Argumentar")


def s3_dos_dados(r):
    a, b = r.randint(1, 6), r.choice(["par", "mayor que $4$", "menor que $3$"])
    nb = {"par": 3, "mayor que $4$": 2, "menor que $3$": 2}[b]
    q = F(1, 6) * F(nb, 6)
    return S(f"Se lanzan dos dados. ¿Cuál es la probabilidad de obtener un ${a}$ en el primero y un número {b} en el segundo?", f"${fr(q)}$",
             [(f"${fr(F(1, 6) + F(nb, 6))}$", "suma las probabilidades"), (f"${fr(F(nb, 6))}$", "considera solo el segundo dado"), (f"${fr(F(1 + nb, 36))}$", "suma los casos")], f"$\\dfrac{{1}}{{6}}\\cdot{fr(F(nb, 6))}$.", "M")


def s3_almenos(r):
    p = r.choice([F(1, 2), F(1, 3)]); n = 2
    return S(f"Un evento tiene probabilidad ${fr(p)}$ en cada intento, de forma independiente. ¿Cuál es la probabilidad de que ocurra al menos una vez en $2$ intentos?", f"${fr(1 - (1 - p) ** 2)}$",
             [(f"${fr(2 * p)}$", "suma las probabilidades"), (f"${fr(p * p)}$", "calcula que ocurra las dos veces"), (f"${fr((1 - p) ** 2)}$", "calcula que no ocurra nunca")], f"$1-\\left({fr(1 - p)}\\right)^2$.", "A") if 2 * p != 1 - (1 - p) ** 2 else None


def s3_independiente(r):
    return S("¿En cuál de estas situaciones los eventos son independientes?", "Lanzar una moneda y luego un dado",
             [("Sacar dos fichas de una bolsa sin reposición", "no ve que la primera extracción cambia la bolsa"), ("Que llueva y que haya nubes", "no ve la relación entre los eventos"), ("Sacar dos cartas de un mazo sin devolver la primera", "olvida que no hay reposición")], "El resultado de la moneda no influye en el dado.", "M", "Argumentar") if r else None


def s3_moneda(r):
    n = r.choice([3, 4, 5])
    return S(f"Se lanza una moneda ${n}$ veces. ¿Cuál es la probabilidad de obtener cara las ${n}$ veces?", f"${fr(F(1, 2 ** n))}$",
             [(f"${fr(F(1, 2 * n))}$", "multiplica 2 por el número de lanzamientos"), (f"${fr(F(n, 2 ** n))}$", "cuenta las posiciones"), ("$\\dfrac{1}{2}$", "cree que no cambia")], f"$\\left(\\dfrac12\\right)^{{{n}}}$.", "B")


# 04 dependientes
def e4_distinto(r):
    a, b = r.randint(3, 7), r.randint(3, 7)
    t = a + b; q = F(a, t) * F(b, t - 1) * 2
    return E("Calcula la probabilidad considerando que la segunda extracción depende de la primera.", f"Una bolsa tiene ${a}$ fichas negras y ${b}$ blancas. Se sacan dos sin reposición. ¿Cuál es la probabilidad de que sean de distinto color?",
             f"$\\dfrac{{{a}}}{{{t}}}\\cdot\\dfrac{{{b}}}{{{t - 1}}}+\\dfrac{{{b}}}{{{t}}}\\cdot\\dfrac{{{a}}}{{{t - 1}}}=\\ro{{{fr(q)}}}$.", "A")


def e4_cartas(r):
    k = r.choice([("ases", 4), ("cartas de corazones", 13)])
    q = F(k[1], 52) * F(k[1] - 1, 51)
    return E("Calcula la probabilidad de las dos extracciones sin reposición.", f"Se sacan dos cartas de un mazo inglés de $52$ cartas, sin devolver la primera. ¿Cuál es la probabilidad de que ambas sean {k[0]}?",
             f"$\\dfrac{{{k[1]}}}{{52}}\\cdot\\dfrac{{{k[1] - 1}}}{{51}}=\\ro{{{fr(q)}}}$.", "M")


def e4_tres(r):
    a, b = r.randint(3, 6), r.randint(3, 6); t = a + b
    q = F(a, t) * F(a - 1, t - 1) * F(a - 2, t - 2)
    return E("Calcula la probabilidad de las tres extracciones sin reposición.", f"Un curso tiene ${a}$ mujeres y ${b}$ hombres. Se eligen al azar tres estudiantes, uno tras otro. ¿Cuál es la probabilidad de que las tres sean mujeres?",
             f"$\\dfrac{{{a}}}{{{t}}}\\cdot\\dfrac{{{a - 1}}}{{{t - 1}}}\\cdot\\dfrac{{{a - 2}}}{{{t - 2}}}=\\ro{{{fr(q)}}}$.", "A")


def e4_compara(r):
    a, b = r.randint(2, 5), r.randint(3, 6); t = a + b
    con, sin = F(a, t) ** 2, F(a, t) * F(a - 1, t - 1)
    return E("Calcula la probabilidad con reposición y sin reposición, y explica por qué son distintas.", f"Una caja tiene ${a}$ bolitas premiadas y ${b}$ sin premio. Se sacan dos. ¿Probabilidad de que ambas tengan premio?",
             f"Con reposición: ${fr(con)}$. Sin reposición: ${fr(sin)}$. Sin reposición es menor porque, después de sacar una premiada, quedan menos premiadas.", "A", "Argumentar")


def e4_segunda(r):
    a, b = r.randint(3, 7), r.randint(3, 7); t = a + b
    return E("Calcula la probabilidad de la segunda extracción sabiendo lo que ocurrió en la primera.", f"Una bolsa tiene ${a}$ fichas negras y ${b}$ blancas. Se saca una negra y no se devuelve. ¿Cuál es la probabilidad de que la segunda sea negra?",
             f"Quedan ${a - 1}$ negras de ${t - 1}$: \\ro{{${fr(F(a - 1, t - 1))}$}}.", "B")


def e4_lapices(r):
    a, b = r.randint(2, 5), r.randint(2, 5); t = a + b; nom = r.choice(NOMBRES)
    q = F(b, t) * F(b - 1, t - 1)
    return E("Calcula la probabilidad considerando que no hay reposición.", f"{nom} tiene ${a}$ lápices rojos y ${b}$ lápices negros en su estuche. Saca dos sin mirar. ¿Cuál es la probabilidad de que ambos sean negros?",
             f"$\\dfrac{{{b}}}{{{t}}}\\cdot\\dfrac{{{b - 1}}}{{{t - 1}}}=\\ro{{{fr(q)}}}$.", "M")


# 05 combinación de reglas
def e5_al_menos_uno(r):
    a, b = r.randint(2, 5), r.randint(2, 5); t = a + b
    q = 1 - F(b, t) * F(b - 1, t - 1)
    return E("Calcula usando el árbol y el complemento.", f"Una caja tiene ${a}$ fichas con premio y ${b}$ sin premio. Se sacan dos sin reposición. ¿Cuál es la probabilidad de obtener al menos una con premio?",
             f"$1-\\dfrac{{{b}}}{{{t}}}\\cdot\\dfrac{{{b - 1}}}{{{t - 1}}}=\\ro{{{fr(q)}}}$.", "A")


def e5_mismo(r):
    a, b = r.randint(2, 6), r.randint(2, 6); t = a + b
    q = F(a, t) ** 2 + F(b, t) ** 2
    return E("Multiplica a lo largo de cada rama del árbol y suma las ramas que cumplen el evento.", f"Una urna tiene ${a}$ bolitas negras y ${b}$ blancas. Se sacan dos con reposición. ¿Cuál es la probabilidad de que sean del mismo color?",
             f"$\\left(\\dfrac{{{a}}}{{{t}}}\\right)^2+\\left(\\dfrac{{{b}}}{{{t}}}\\right)^2=\\ro{{{fr(q)}}}$.", "M")


def e5_tiros(r):
    p = r.choice([F(1, 2), F(2, 3), F(3, 5), F(3, 4)]); nom = r.choice(NOMBRES)
    q = 2 * p * (1 - p)
    return E("Dibuja el árbol de dos etapas y calcula la probabilidad pedida.", f"{nom} encesta un tiro libre con probabilidad ${fr(p)}$. Lanza dos tiros independientes. ¿Cuál es la probabilidad de encestar exactamente uno?",
             f"$2\\cdot{fr(p)}\\cdot{fr(1 - p)}=\\ro{{{fr(q)}}}$.", "M")


def e5_dos_monedas_dado(r):
    k = r.choice([2, 3, 4])
    q = F(1, 4) * F(7 - k, 6)
    return E("Calcula con un diagrama de árbol de tres etapas.", f"Se lanzan dos monedas y un dado. ¿Cuál es la probabilidad de obtener dos caras y un número mayor o igual que ${k}$?",
             f"$\\dfrac{{1}}{{4}}\\cdot\\dfrac{{{7 - k}}}{{6}}=\\ro{{{fr(F(1, 4) * F(7 - k, 6))}}}$.", "M") if q else None


def e5_dos_maquinas(r):
    p1, p2 = r.choice([(F(9, 10), F(4, 5)), (F(3, 4), F(9, 10)), (F(4, 5), F(7, 10))])
    q = 1 - (1 - p1) * (1 - p2)
    return E("Calcula usando el árbol: el sistema funciona si al menos una de las dos máquinas funciona.", f"Dos máquinas independientes funcionan con probabilidades ${fr(p1)}$ y ${fr(p2)}$. ¿Cuál es la probabilidad de que el sistema funcione?",
             f"$1-{fr(1 - p1)}\\cdot{fr(1 - p2)}=\\ro{{{fr(q)}}}$.", "A", "Modelar")


def e5_semifinal(r):
    p = r.choice([F(1, 2), F(2, 3), F(3, 5)])
    return E("Calcula con un árbol de dos etapas independientes.", f"Un equipo gana cada partido con probabilidad ${fr(p)}$. Para ser campeón debe ganar la semifinal y la final. ¿Cuál es la probabilidad de ser campeón?",
             f"${fr(p)}\\cdot{fr(p)}=\\ro{{{fr(p * p)}}}$.", "B")


def s5_distinto(r):
    a, b = r.randint(2, 5), r.randint(2, 5); t = a + b
    q = 2 * F(a, t) * F(b, t - 1)
    return S(f"Con ${a}$ fichas negras y ${b}$ blancas se sacan dos sin reposición. ¿Cuál es la probabilidad de que sean de distinto color?", f"${fr(q)}$",
             [(f"${fr(F(a, t) * F(b, t - 1))}$", "considera solo un orden"), (f"${fr(2 * F(a, t) * F(b, t))}$", "usa reposición"), (f"${fr(F(a, t) + F(b, t - 1))}$", "suma en vez de multiplicar")], "Se suman las dos ramas: negra-blanca y blanca-negra.", "A") if len({q, F(a, t) * F(b, t - 1), 2 * F(a, t) * F(b, t), F(a, t) + F(b, t - 1)}) == 4 else None


def s5_exacto(r):
    p = r.choice([F(1, 3), F(2, 5), F(1, 4)])
    return S(f"Un evento tiene probabilidad ${fr(p)}$ en cada uno de dos intentos independientes. ¿Cuál es la probabilidad de que ocurra exactamente una vez?", f"${fr(2 * p * (1 - p))}$",
             [(f"${fr(p * (1 - p))}$", "considera un solo orden"), (f"${fr(p)}$", "no usa el árbol"), (f"${fr(p * p)}$", "calcula que ocurra dos veces")], "Hay dos ramas: éxito-fracaso y fracaso-éxito.", "A")


def s5_mismo(r):
    a, b = r.randint(2, 5), r.randint(2, 5); t = a + b
    q = F(a, t) ** 2 + F(b, t) ** 2
    return S(f"Una urna tiene ${a}$ bolitas negras y ${b}$ blancas. Se sacan dos con reposición. ¿Cuál es la probabilidad de que sean del mismo color?", f"${fr(q)}$",
             [(f"${fr(F(a, t) ** 2)}$", "considera solo las negras"), (f"${fr(1 - q)}$", "calcula distinto color"), (f"${fr(F(a, t) + F(b, t))}$", "suma sin multiplicar")], "Negra-negra más blanca-blanca.", "M") if q != F(1, 2) and len({q, F(a, t) ** 2, 1 - q, 1}) == 4 else None


def s5_sistema(r):
    p1, p2 = r.choice([(F(9, 10), F(4, 5)), (F(3, 4), F(9, 10))])
    return S(f"Dos alarmas independientes funcionan con probabilidades ${fr(p1)}$ y ${fr(p2)}$. ¿Cuál es la probabilidad de que suene al menos una?", f"${fr(1 - (1 - p1) * (1 - p2))}$",
             [(f"${fr(p1 * p2)}$", "calcula que suenen ambas"), (f"${fr(min(p1 + p2, F(1)))}$" if p1 + p2 < 1 else f"${fr((1 - p1) * (1 - p2))}$", "calcula que no suene ninguna"), (f"${fr(max(p1, p2))}$", "elige la mayor")], "Uno menos la probabilidad de que fallen ambas.", "A")


def s5_examen(r):
    n = r.choice([3, 4, 5])
    return S(f"Un examen tiene $2$ preguntas de ${n}$ alternativas. Respondiendo al azar, ¿cuál es la probabilidad de acertar exactamente una?", f"${fr(2 * F(1, n) * F(n - 1, n))}$",
             [(f"${fr(F(1, n) * F(n - 1, n))}$", "considera un solo orden"), (f"${fr(F(1, n * n))}$", "calcula acertar ambas"), (f"${fr(F(2, n))}$", "suma las probabilidades")], "Dos ramas con un acierto.", "A") if len({2 * F(1, n) * F(n - 1, n), F(1, n) * F(n - 1, n), F(1, n * n), F(2, n)}) == 4 else None


# 06 Galton y paseos
def s6_galton(r):
    n = r.choice([3, 4, 5]); k = r.randint(0, n)
    q = F(math.comb(n, k), 2 ** n)
    return S(f"En una tabla de Galton de ${n}$ filas, la bolita va a la izquierda o a la derecha con igual probabilidad. ¿Cuál es la probabilidad de que vaya exactamente ${k}$ veces a la derecha?", f"${fr(q)}$",
             [(f"${fr(F(1, n + 1))}$", "cree que todos los casilleros son igual de probables"), (f"${fr(F(1, 2 ** n))}$", "cuenta un solo camino"), (f"${fr(F(k, n))}$", "divide la cantidad de derechas por las filas")], f"Hay $\\binom{{{n}}}{{{k}}}={math.comb(n, k)}$ caminos de ${2 ** n}$.", "A") if len({q, F(1, n + 1), F(1, 2 ** n), F(k, n)}) == 4 else None


def s6_caminos(r):
    n = r.choice([3, 4, 5, 6])
    return S(f"En una tabla de Galton de ${n}$ filas, ¿cuántos caminos distintos puede seguir una bolita?", f"${2 ** n}$",
             [(f"${2 * n}$", "multiplica por 2"), (f"${n + 1}$", "cuenta los casilleros"), (f"${n * n}$", "eleva al cuadrado")], f"Dos opciones en cada fila: $2^{{{n}}}$.", "M") if len({2 ** n, 2 * n, n + 1, n * n}) == 4 else None


def s6_paseo(r):
    n = r.choice([2, 4]); fin = 0
    q = F(math.comb(n, n // 2), 2 ** n)
    return S(f"En un paseo aleatorio de ${n}$ pasos (cada paso, $+1$ o $-1$ con igual probabilidad) que parte en $0$, ¿cuál es la probabilidad de terminar en ${fin}$?", f"${fr(q)}$",
             [(f"${fr(F(1, n + 1))}$", "cree que todas las posiciones son igual de probables"), (f"${fr(F(1, 2 ** n))}$", "cuenta un solo camino"), ("$0$", "cree que no se puede volver al inicio")], f"Hay ${math.comb(n, n // 2)}$ caminos de ${2 ** n}$ que terminan en 0.", "A")


def s6_mas_probable(r):
    n = r.choice([4, 6])
    return S(f"En una tabla de Galton de ${n}$ filas, ¿en qué casillero es más probable que caiga la bolita?", "En el casillero central",
             [("En los casilleros de los extremos", "invierte la distribución"), ("Todos son igual de probables", "no cuenta los caminos"), ("En el primero de la izquierda", "piensa en el primer camino")], "Al centro llegan más caminos.", "M", "Argumentar")


def s6_extremo(r):
    n = r.choice([3, 4, 5, 6])
    return S(f"En una tabla de Galton de ${n}$ filas, ¿cuál es la probabilidad de que la bolita caiga en el casillero del extremo derecho?", f"${fr(F(1, 2 ** n))}$",
             [(f"${fr(F(1, n + 1))}$", "cree que los casilleros son igual de probables"), (f"${fr(F(1, 2 * n))}$", "multiplica en vez de elevar"), ("$\\dfrac{1}{2}$", "considera un solo clavo")], "Un solo camino: siempre a la derecha.", "M") if F(1, n + 1) != F(1, 2 * n) else None


# 07 problemas
def e7_rifa(r):
    n, k = r.choice([(100, 5), (200, 10), (50, 2)])
    return E("Resuelve el problema de probabilidad.", f"En una rifa hay ${n}$ números y se compran ${k}$. Si hay un solo premio, ¿cuál es la probabilidad de ganar? ¿Y de no ganar?",
             f"Ganar: ${fr(F(k, n))}$; no ganar: \\ro{{${fr(F(n - k, n))}$}}.", "B")


def s7_rifa(r):
    n, k = r.choice([(100, 4), (200, 10), (50, 5)])
    return S(f"En una rifa de ${n}$ números hay dos premios. Si se compra ${k}$ números, ¿cuál es la probabilidad de ganar el primer premio?", f"${fr(F(k, n))}$",
             [(f"${fr(F(2 * k, n))}$", "considera los dos premios"), (f"${fr(F(1, n))}$", "considera un solo número"), (f"${fr(F(n - k, n))}$", "calcula no ganar")], "Casos favorables sobre casos posibles.", "B")


PLANTILLAS = {
    3: {"ej": [e3_examen, e3_semaforo, e3_ninguno, e3_almenos, e3_verifica], "sm": [s3_dos_dados, s3_almenos, s3_independiente, s3_moneda]},
    4: {"ej": [e4_distinto, e4_cartas, e4_tres, e4_compara, e4_segunda, e4_lapices]},
    5: {"ej": [e5_al_menos_uno, e5_mismo, e5_tiros, e5_dos_monedas_dado, e5_dos_maquinas, e5_semifinal], "sm": [s5_distinto, s5_exacto, s5_mismo, s5_sistema, s5_examen]},
    6: {"sm": [s6_galton, s6_caminos, s6_paseo, s6_mas_probable, s6_extremo]},
    7: {"ej": [e7_rifa], "sm": [s7_rifa]},
}
