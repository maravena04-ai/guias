"""Regla 30 · 3M-EST-COND (probabilidad condicional, 3° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as F

from util import E, S, num


def d(x, k=3):
    return num(round(float(x), k))


def fr(q):
    q = F(q)
    return num(q.numerator) if q.denominator == 1 else f"\\dfrac{{{q.numerator}}}{{{q.denominator}}}"


# 02 fórmula
def tabla2(r):
    a, b, c, e = (r.randint(5, 30) for _ in range(4))
    return a, b, c, e


def e2_tabla(r):
    a, b, c, e = tabla2(r); t = a + b + c + e
    return E("Calcula la probabilidad condicional usando la tabla de doble entrada.",
             f"En un liceo: ${a}$ mujeres y ${b}$ hombres usan bicicleta; ${c}$ mujeres y ${e}$ hombres no la usan. Si se elige a alguien que usa bicicleta, ¿cuál es la probabilidad de que sea mujer?",
             f"$P(M\\mid B)=\\dfrac{{{a}}}{{{a + b}}}=\\ro{{{fr(F(a, a + b))}}}$.", "M")


def e2_inversa(r):
    a, b, c, e = tabla2(r)
    return E("Calcula las dos probabilidades condicionales y explica por qué son distintas.",
             f"En un curso: ${a}$ estudiantes practican fútbol y tienen mascota, ${b}$ practican fútbol y no tienen mascota, ${c}$ no practican y tienen mascota, ${e}$ no practican ni tienen mascota. Calcula $P(\\text{{mascota}}\\mid\\text{{fútbol}})$ y $P(\\text{{fútbol}}\\mid\\text{{mascota}})$.",
             f"${fr(F(a, a + b))}$ y ${fr(F(a, a + c))}$. Son distintas porque se divide por grupos de referencia diferentes.", "A", "Argumentar")


def e2_formula(r):
    pb = r.choice([0.4, 0.5, 0.6, 0.8]); pab = round(pb * r.choice([0.25, 0.5, 0.75]), 2)
    return E("Calcula usando $P(A\\mid B)=\\dfrac{P(A\\cap B)}{P(B)}$.", f"En una ciudad, el ${num(round(100 * pb))}\\%$ de los hogares tiene auto y el ${num(round(100 * pab))}\\%$ tiene auto y bicicleta. ¿Qué porcentaje de los hogares con auto tiene bicicleta?",
             f"$\\dfrac{{{d(pab, 2)}}}{{{d(pb, 2)}}}=\\ro{{{num(round(100 * pab / pb))}\\%}}$.", "M")


def e2_interseccion(r):
    pa, pba = r.choice([0.3, 0.4, 0.6]), r.choice([0.2, 0.5, 0.7])
    return E("Calcula $P(A\\cap B)$ despejando de la fórmula de probabilidad condicional.", f"$P(A)={d(pa, 2)}$ y $P(B\\mid A)={d(pba, 2)}$.",
             f"$P(A\\cap B)=P(A)\\cdot P(B\\mid A)={d(pa, 2)}\\cdot{d(pba, 2)}=\\ro{{{d(pa * pba, 2)}}}$.", "M")


def e2_dado(r):
    return E("Calcula la probabilidad condicional contando casos.", f"Se lanza un dado y se sabe que salió un número {r.choice(['par', 'mayor que $3$'])}. ¿Cuál es la probabilidad de que sea $6$?",
             "Hay $3$ casos posibles y uno es $6$: \\ro{$\\dfrac{1}{3}$}.", "B")


def e2_dos_dados(r):
    s = r.choice([7, 8, 9])
    casos = [(i, j) for i in range(1, 7) for j in range(1, 7) if i + j == s]
    fav = [c for c in casos if 6 in c]
    return E("Calcula la probabilidad condicional contando los casos del espacio restringido.", f"Se lanzan dos dados y la suma es ${s}$. ¿Cuál es la probabilidad de que alguno sea $6$?",
             f"Casos con suma ${s}$: ${len(casos)}$; con un $6$: ${len(fav)}$. \\ro{{${fr(F(len(fav), len(casos)))}$}}.", "A")


def s2_formula(r):
    pb = r.choice([0.4, 0.5, 0.8, 0.25]); pab = round(pb * r.choice([0.2, 0.4, 0.6]), 2)
    return S(f"Si $P(B)={d(pb, 2)}$ y $P(A\\cap B)={d(pab, 2)}$, ¿cuánto vale $P(A\\mid B)$?", f"${d(pab / pb, 2)}$",
             [(f"${d(pab * pb, 3)}$", "multiplica"), (f"${d(pb / pab, 2)}$", "divide al revés"), (f"${d(pb - pab, 2)}$", "resta")], f"$\\dfrac{{{d(pab, 2)}}}{{{d(pb, 2)}}}$.", "M") if len({round(pab / pb, 2), round(pab * pb, 3), round(pb / pab, 2), round(pb - pab, 2)}) == 4 else None


def s2_tabla(r):
    a, b, c, e = tabla2(r)
    return S(f"De ${a + c}$ personas que viajan en metro, ${a}$ llegan a tiempo; de ${b + e}$ que viajan en bus, ${b}$ llegan a tiempo. Si una persona viajó en bus, ¿cuál es la probabilidad de que llegara a tiempo?", f"${fr(F(b, b + e))}$",
             [(f"${fr(F(b, a + b + c + e))}$", "divide por el total"), (f"${fr(F(b, a + b))}$", "divide por los que llegan a tiempo"), (f"${fr(F(a, a + c))}$", "usa los datos del metro")], "Se restringe a los que viajaron en bus.", "M") if len({F(b, b + e), F(b, a + b + c + e), F(b, a + b), F(a, a + c)}) == 4 else None


def s2_dado(r):
    return S("Se lanza un dado y se sabe que salió un número impar. ¿Cuál es la probabilidad de que sea mayor que $2$?", "$\\dfrac{2}{3}$",
             [("$\\dfrac{2}{6}$", "no restringe el espacio"), ("$\\dfrac{1}{2}$", "estima sin contar"), ("$\\dfrac{4}{6}$", "cuenta todos los mayores que 2")], "Impares: 1, 3, 5; mayores que 2: 3 y 5.", "M") if r else None


def s2_sabiendo(r):
    s = r.choice([4, 5, 10])
    casos = [(i, j) for i in range(1, 7) for j in range(1, 7) if i + j == s]
    fav = [c for c in casos if c[0] == c[1]]
    q = F(len(fav), len(casos))
    return S(f"Se lanzan dos dados y la suma es ${s}$. ¿Cuál es la probabilidad de que ambos muestren el mismo número?", f"${fr(q)}$",
             [(f"${fr(F(len(fav), 36))}$", "no restringe el espacio"), (f"${fr(F(1, 6))}$", "usa la probabilidad sin condición"), (f"${fr(F(len(casos), 36))}$", "calcula la probabilidad de la suma")], f"Casos con suma ${s}$: ${len(casos)}$; dobles: ${len(fav)}$.", "A") if len({q, F(len(fav), 36), F(1, 6), F(len(casos), 36)}) == 4 else None


def s2_lectura(r):
    return S("¿Qué significa $P(A\\mid B)$?", "La probabilidad de $A$ sabiendo que ocurrió $B$",
             [("La probabilidad de $B$ sabiendo que ocurrió $A$", "invierte la condición"), ("La probabilidad de que ocurran $A$ y $B$", "la confunde con la intersección"), ("La probabilidad de $A$ dividida por $B$", "lee la barra como división")], "La barra se lee «dado que».", "B") if r else None


# 03 árboles
def e3_arbol(r):
    b, n = r.randint(3, 7), r.randint(3, 7); t = b + n
    return E("Resuelve con un diagrama de árbol: en cada rama escribe la probabilidad condicional y multiplica.", f"Una caja tiene ${b}$ fichas blancas y ${n}$ negras. Se sacan dos sin reposición. ¿Cuál es la probabilidad de que la primera sea negra y la segunda blanca?",
             f"$\\dfrac{{{n}}}{{{t}}}\\cdot\\dfrac{{{b}}}{{{t - 1}}}=\\ro{{{fr(F(n * b, t * (t - 1)))}}}$.", "M")


def e3_segunda(r):
    b, n = r.randint(3, 7), r.randint(3, 7); t = b + n
    q = F(b, t) * F(b - 1, t - 1) + F(n, t) * F(b, t - 1)
    return E("Calcula con un diagrama de árbol sumando las ramas que cumplen el evento.", f"Una caja tiene ${b}$ fichas blancas y ${n}$ negras. Se sacan dos sin reposición. ¿Cuál es la probabilidad de que la segunda sea blanca?",
             f"$\\dfrac{{{b}}}{{{t}}}\\cdot\\dfrac{{{b - 1}}}{{{t - 1}}}+\\dfrac{{{n}}}{{{t}}}\\cdot\\dfrac{{{b}}}{{{t - 1}}}=\\ro{{{fr(q)}}}$ (igual que la primera).", "A", "Argumentar")


def e3_lluvia(r):
    pl, pt_l, pt_n = r.choice([0.3, 0.4]), r.choice([0.6, 0.7]), r.choice([0.1, 0.2])
    q = pl * pt_l + (1 - pl) * pt_n
    return E("Construye el árbol y calcula la probabilidad pedida.", f"La probabilidad de lluvia es ${d(pl, 2)}$. Si llueve, la probabilidad de que haya taco es ${d(pt_l, 2)}$; si no llueve, es ${d(pt_n, 2)}$. ¿Cuál es la probabilidad de que haya taco?",
             f"${d(pl, 2)}\\cdot{d(pt_l, 2)}+{d(1 - pl, 2)}\\cdot{d(pt_n, 2)}=\\ro{{{d(q, 2)}}}$.", "M", "Modelar")


def e3_examen(r):
    p1, p21, p20 = r.choice([0.7, 0.8]), r.choice([0.8, 0.9]), r.choice([0.4, 0.5])
    return E("Construye el árbol y calcula la probabilidad de aprobar los dos controles.", f"La probabilidad de aprobar el primer control es ${d(p1, 2)}$. Si se aprueba el primero, la de aprobar el segundo es ${d(p21, 2)}$; si no, es ${d(p20, 2)}$.",
             f"$P=\\,{d(p1, 2)}\\cdot{d(p21, 2)}=\\ro{{{d(p1 * p21, 2)}}}$.", "M")


def e3_tres(r):
    b, n = r.randint(4, 7), r.randint(3, 6); t = b + n
    q = F(b, t) * F(b - 1, t - 1) * F(b - 2, t - 2)
    return E("Resuelve con un diagrama de árbol de tres etapas.", f"Un curso tiene ${b}$ estudiantes de primer año y ${n}$ de segundo. Se eligen tres al azar, uno tras otro. ¿Cuál es la probabilidad de que los tres sean de primer año?",
             f"$\\dfrac{{{b}}}{{{t}}}\\cdot\\dfrac{{{b - 1}}}{{{t - 1}}}\\cdot\\dfrac{{{b - 2}}}{{{t - 2}}}=\\ro{{{fr(q)}}}$.", "A")


def e3_distinto(r):
    b, n = r.randint(3, 6), r.randint(3, 6); t = b + n
    q = 2 * F(b * n, t * (t - 1))
    return E("Resuelve con un diagrama de árbol sumando las ramas.", f"De una bolsa con ${b}$ caramelos de menta y ${n}$ de frutilla se sacan dos sin reposición. ¿Cuál es la probabilidad de sacar uno de cada sabor?",
             f"$2\\cdot\\dfrac{{{b}}}{{{t}}}\\cdot\\dfrac{{{n}}}{{{t - 1}}}=\\ro{{{fr(q)}}}$.", "A")


def e3_regla(r):
    pa, pba = r.choice([0.25, 0.4, 0.6]), r.choice([0.3, 0.5, 0.8])
    return E("Usa la regla multiplicativa $P(A\\cap B)=P(A)\\cdot P(B\\mid A)$.", f"El ${num(round(100 * pa))}\\%$ de los socios de un club juega tenis y, de ellos, el ${num(round(100 * pba))}\\%$ también nada. ¿Qué porcentaje del club juega tenis y nada?",
             f"${d(pa, 2)}\\cdot{d(pba, 2)}={d(pa * pba, 3)}$: \\ro{{${num(round(100 * pa * pba, 1))}\\%$}}.", "M")


def e3_cartas(r):
    q = F(13, 52) * F(12, 51)
    return E("Resuelve con un diagrama de árbol.", f"Se sacan dos cartas de un mazo de $52$ sin reposición. ¿Cuál es la probabilidad de que ambas sean de {r.choice(['corazones', 'tréboles', 'picas', 'diamantes'])}?",
             f"$\\dfrac{{13}}{{52}}\\cdot\\dfrac{{12}}{{51}}=\\ro{{{fr(q)}}}$.", "M")


# 04 independientes
def e4_verifica(r):
    a, b, c, e = r.choice([(12, 18, 8, 12), (10, 30, 5, 15), (20, 20, 10, 10), (12, 8, 18, 12)])
    t = a + b + c + e
    ind = F(a, t) == F(a + b, t) * F(a + c, t)
    return E("Decide con la tabla si los eventos son independientes, comparando $P(A\\mid B)$ con $P(A)$.", f"Usan lentes y son mujeres: ${a}$; usan lentes y son hombres: ${b}$; no usan lentes y son mujeres: ${c}$; no usan lentes y son hombres: ${e}$. $A$: usa lentes; $B$: es mujer.",
             f"$P(A)={fr(F(a + b, t))}$ y $P(A\\mid B)={fr(F(a, a + c))}$: \\ro{{{'son' if ind else 'no son'} independientes}}.", "A", "Argumentar")


# 05 probabilidad total
def e5_tres_maquinas(r):
    p = r.choice([(0.5, 0.3, 0.2), (0.4, 0.35, 0.25)]); f = r.choice([(0.02, 0.03, 0.05), (0.01, 0.04, 0.06)])
    q = sum(a * b for a, b in zip(p, f))
    return E("Calcula la probabilidad total sumando los caminos del árbol.", f"Tres máquinas fabrican el ${'\\%$, el $'.join(str(round(100 * x)) for x in p)}\\%$ de las piezas, con ${'\\%$, $'.join(str(round(100 * x)) for x in f)}\\%$ de defectuosas, respectivamente. ¿Qué probabilidad hay de que una pieza sea defectuosa?",
             f"${'+'.join(f'{d(a, 2)}\\cdot{d(b, 2)}' for a, b in zip(p, f))}=\\ro{{{d(q, 4)}}}$.", "A")


def e5_test(r):
    pe, sens, fp = r.choice([0.01, 0.02, 0.05]), r.choice([0.9, 0.95]), r.choice([0.05, 0.1])
    q = pe * sens + (1 - pe) * fp
    return E("Calcula la probabilidad total de que el test salga positivo.", f"El ${num(round(100 * pe))}\\%$ de la población tiene una condición. Un test da positivo en el ${num(round(100 * sens))}\\%$ de quienes la tienen y en el ${num(round(100 * fp))}\\%$ de quienes no la tienen.",
             f"${d(pe, 2)}\\cdot{d(sens, 2)}+{d(1 - pe, 2)}\\cdot{d(fp, 2)}=\\ro{{{d(q, 4)}}}$.", "A", "Modelar")


def e5_urnas(r):
    a1, n1, a2, n2 = r.randint(1, 5), r.randint(1, 5), r.randint(1, 5), r.randint(1, 5)
    q = F(1, 2) * F(a1, a1 + n1) + F(1, 2) * F(a2, a2 + n2)
    return E("Calcula la probabilidad total con un árbol de dos etapas.", f"Se lanza una moneda: si sale cara se saca una bolita de la urna 1 (${a1}$ blancas y ${n1}$ negras); si sale sello, de la urna 2 (${a2}$ blancas y ${n2}$ negras). ¿Cuál es la probabilidad de sacar una blanca?",
             f"$\\dfrac12\\cdot{fr(F(a1, a1 + n1))}+\\dfrac12\\cdot{fr(F(a2, a2 + n2))}=\\ro{{{fr(q)}}}$.", "A")


def e5_cursos(r):
    p, a = r.choice([(0.6, (0.8, 0.5)), (0.45, (0.9, 0.6))]), None
    pa, (ta, tb) = p
    q = pa * ta + (1 - pa) * tb
    return E("Calcula la probabilidad total.", f"El ${num(round(100 * pa))}\\%$ de los estudiantes de un liceo es de la jornada de mañana y el resto de la tarde. Aprueba el ${num(round(100 * ta))}\\%$ en la mañana y el ${num(round(100 * tb))}\\%$ en la tarde. ¿Qué porcentaje del liceo aprueba?",
             f"${d(pa, 2)}\\cdot{d(ta, 2)}+{d(1 - pa, 2)}\\cdot{d(tb, 2)}={d(q, 3)}$: \\ro{{${num(round(100 * q, 1))}\\%$}}.", "M")


def e5_dos_tiendas(r):
    pa, fa, fb = r.choice([0.7, 0.6]), r.choice([0.03, 0.05]), r.choice([0.08, 0.1])
    q = pa * fa + (1 - pa) * fb
    return E("Calcula la probabilidad total.", f"Una cadena vende el ${num(round(100 * pa))}\\%$ en su tienda física y el resto en línea. El ${num(round(100 * fa))}\\%$ de las ventas físicas y el ${num(round(100 * fb))}\\%$ de las ventas en línea se devuelven. ¿Qué proporción del total se devuelve?",
             f"${d(pa, 2)}\\cdot{d(fa, 2)}+{d(1 - pa, 2)}\\cdot{d(fb, 2)}=\\ro{{{d(q, 3)}}}$.", "M")


# 06 Bayes
def e6_bayes(r):
    pa, fa, fb = r.choice([0.6, 0.7]), r.choice([0.02, 0.03]), r.choice([0.05, 0.06])
    tot = pa * fa + (1 - pa) * fb
    return E("Calcula con el teorema de Bayes: camino favorable dividido por la probabilidad total.", f"La máquina A hace el ${num(round(100 * pa))}\\%$ de las piezas con ${num(round(100 * fa))}\\%$ de fallas, y la B el resto con ${num(round(100 * fb))}\\%$ de fallas. Si una pieza falla, ¿cuál es la probabilidad de que venga de A?",
             f"$\\dfrac{{{d(pa, 2)}\\cdot{d(fa, 2)}}}{{{d(tot, 4)}}}\\approx\\ro{{{d(pa * fa / tot, 3)}}}$.", "A")


def e6_test(r):
    pe, sens, fp = r.choice([0.01, 0.02]), r.choice([0.9, 0.95]), r.choice([0.05, 0.1])
    tot = pe * sens + (1 - pe) * fp
    return E("Calcula con el teorema de Bayes e interpreta el resultado.", f"El ${num(round(100 * pe))}\\%$ de la población tiene una enfermedad. El test da positivo en el ${num(round(100 * sens))}\\%$ de los enfermos y en el ${num(round(100 * fp))}\\%$ de los sanos. Si alguien da positivo, ¿cuál es la probabilidad de que esté enfermo?",
             f"$\\dfrac{{{d(pe, 2)}\\cdot{d(sens, 2)}}}{{{d(tot, 4)}}}\\approx\\ro{{{d(pe * sens / tot, 3)}}}$: aunque el test sea bueno, la mayoría de los positivos son sanos porque la enfermedad es poco común.", "A", "Argumentar")


def e6_urnas(r):
    a1, n1, a2, n2 = r.randint(1, 5), r.randint(1, 5), r.randint(1, 5), r.randint(1, 5)
    p1, p2 = F(1, 2) * F(a1, a1 + n1), F(1, 2) * F(a2, a2 + n2)
    return E("Calcula con el teorema de Bayes.", f"Se elige al azar una de dos urnas: la 1 tiene ${a1}$ blancas y ${n1}$ negras; la 2, ${a2}$ blancas y ${n2}$ negras. Se saca una blanca. ¿Cuál es la probabilidad de que venga de la urna 1?",
             f"$\\dfrac{{{fr(p1)}}}{{{fr(p1)}+{fr(p2)}}}=\\ro{{{fr(p1 / (p1 + p2))}}}$.", "A")


def e6_datos(r):
    pd, pad = r.choice([(0.056, 0.024), (0.045, 0.018), (0.08, 0.03)])
    return E("Calcula con el teorema de Bayes usando los datos dados.", f"La probabilidad total de que un correo sea spam es ${d(pd, 3)}$, y la probabilidad de que sea spam y contenga la palabra «gratis» es ${d(pad, 3)}$. Si un correo es spam, ¿cuál es la probabilidad de que contenga «gratis»?",
             f"$\\dfrac{{{d(pad, 3)}}}{{{d(pd, 3)}}}\\approx\\ro{{{d(pad / pd, 3)}}}$.", "M")


def e6_lentes(r):
    pm, lm, lh = r.choice([0.55, 0.6]), r.choice([0.3, 0.4]), r.choice([0.2, 0.25])
    tot = pm * lm + (1 - pm) * lh
    return E("Calcula con el teorema de Bayes.", f"El ${num(round(100 * pm))}\\%$ de un curso son mujeres. Usa lentes el ${num(round(100 * lm))}\\%$ de las mujeres y el ${num(round(100 * lh))}\\%$ de los hombres. Si se elige a alguien con lentes, ¿cuál es la probabilidad de que sea mujer?",
             f"$\\dfrac{{{d(pm, 2)}\\cdot{d(lm, 2)}}}{{{d(tot, 3)}}}\\approx\\ro{{{d(pm * lm / tot, 3)}}}$.", "A")


def e6_tres(r):
    p = (0.5, 0.3, 0.2); f = r.choice([(0.01, 0.02, 0.04), (0.02, 0.03, 0.05)])
    tot = sum(a * b for a, b in zip(p, f))
    return E("Calcula con el teorema de Bayes.", f"Tres turnos producen el $50\\%$, $30\\%$ y $20\\%$ de las piezas, con ${num(round(100 * f[0]))}\\%$, ${num(round(100 * f[1]))}\\%$ y ${num(round(100 * f[2]))}\\%$ de fallas. Si una pieza falla, ¿cuál es la probabilidad de que sea del tercer turno?",
             f"$\\dfrac{{0{{,}}2\\cdot{d(f[2], 2)}}}{{{d(tot, 4)}}}\\approx\\ro{{{d(0.2 * f[2] / tot, 3)}}}$.", "A")


def e6_compara(r):
    return E("Explica la diferencia entre las dos probabilidades condicionales.", f"En un control ({r.choice(['de alcohol', 'de velocidad', 'sanitario'])}), ¿es lo mismo «probabilidad de dar positivo si se cometió la falta» que «probabilidad de haber cometido la falta si se dio positivo»?",
             "No: la primera es $P(+\\mid F)$ y la segunda $P(F\\mid +)$. Para pasar de una a otra se usa el teorema de Bayes, que considera cuán frecuente es la falta.", "A", "Argumentar")


def s6_bayes(r):
    pa, fa, fb = r.choice([0.5, 0.6]), r.choice([0.02, 0.04]), r.choice([0.05, 0.06])
    tot = pa * fa + (1 - pa) * fb; q = pa * fa / tot
    return S(f"La máquina A hace el ${num(round(100 * pa))}\\%$ de las piezas con ${num(round(100 * fa))}\\%$ de fallas y la B el resto con ${num(round(100 * fb))}\\%$. Si una pieza falla, la probabilidad de que sea de A es aproximadamente:", f"${d(q, 2)}$",
             [(f"${d(pa, 2)}$", "ignora la información de la falla"), (f"${d(pa * fa, 3)}$", "no divide por la probabilidad total"), (f"${d(1 - q, 2)}$", "calcula la de B")], f"$\\dfrac{{{d(pa * fa, 3)}}}{{{d(tot, 3)}}}$.", "A") if len({round(q, 2), pa, round(pa * fa, 3), round(1 - q, 2)}) == 4 else None


# 07 decisiones
def e7_seguro(r):
    p, costo, prima = r.choice([0.01, 0.02, 0.05]), r.choice([1000000, 2000000]), r.choice([15000, 30000, 60000])
    e = p * costo
    return E("Calcula la pérdida esperada sin seguro y decide si conviene contratarlo.", f"La probabilidad de que roben una bicicleta en un año es ${d(p, 2)}$ y reponerla cuesta $\\${num(costo)}$. Un seguro anual cuesta $\\${num(prima)}$.",
             f"Pérdida esperada: ${d(p, 2)}\\cdot{num(costo)}=\\${num(round(e))}$. El seguro {'cuesta menos que' if prima < e else 'cuesta más que'} la pérdida esperada; además protege de una pérdida grande.", "A", "Argumentar")


def e7_lectura(r):
    a, b = r.choice([(70, 45), (61, 41), (80, 55)])
    return E("Escribe las probabilidades condicionales que entrega el enunciado y explica qué se puede concluir.", f"El ${a}\\%$ de quienes hacen ejercicio duerme bien y el ${b}\\%$ de quienes no hacen ejercicio duerme bien.",
             f"$P(D\\mid E)={d(a / 100, 2)}$ y $P(D\\mid \\overline E)={d(b / 100, 2)}$. Dormir bien es más frecuente entre quienes hacen ejercicio, pero eso no prueba que el ejercicio lo cause.", "M", "Argumentar")


def e7_confusion(r):
    a = r.choice([80, 70, 90])
    return E("Indica qué probabilidad condicional expresa la frase y explica por qué no es lo mismo que la inversa.", f"«El ${a}\\%$ de los accidentados no usaba cinturón».",
             f"Es $P(\\text{{sin cinturón}}\\mid\\text{{accidentado}})={d(a / 100, 2)}$. No dice $P(\\text{{accidentado}}\\mid\\text{{sin cinturón}})$, que es otra probabilidad.", "A", "Argumentar")


def e7_examen(r):
    p, g, c = r.choice([0.25, 0.2]), 1, r.choice([0.25, 0.5])
    e = p * g - (1 - p) * c
    return E("Calcula el puntaje esperado de responder al azar y decide si conviene.", f"En una prueba, cada respuesta correcta suma $1$ punto y cada incorrecta descuenta ${d(c, 2)}$. Si se responde al azar con probabilidad ${d(p, 2)}$ de acertar, ¿conviene responder?",
             f"$E={d(p, 2)}\\cdot1-{d(1 - p, 2)}\\cdot{d(c, 2)}={d(e, 4)}$: {'conviene' if e > 0 else 'no conviene' if e < 0 else 'da lo mismo'} responder al azar.", "A", "Argumentar")


def e7_tratamiento(r):
    a, b = r.choice([(0.8, 0.6), (0.7, 0.5)])
    return E("Compara las probabilidades condicionales y decide.", f"Con el tratamiento A se recupera el ${num(round(100 * a))}\\%$ de los pacientes y con el B el ${num(round(100 * b))}\\%$. ¿Qué tratamiento recomendarías según estos datos?",
             f"$P(R\\mid A)={d(a, 2)}>P(R\\mid B)={d(b, 2)}$: según los datos conviene \\ro{{A}}, si los grupos son comparables.", "M", "Argumentar")


def e7_lluvia(r):
    p = r.choice([0.3, 0.7, 0.1])
    return E("Responde y justifica.", f"El pronóstico dice ${num(round(100 * p))}\\%$ de probabilidad de lluvia. Si no llueve, ¿se equivocó el pronóstico?",
             f"No necesariamente: un ${num(round(100 * p))}\\%$ significa que en días parecidos llueve en ${num(round(100 * p))}$ de cada $100$; que no llueva un día es posible.", "M", "Argumentar")


def e7_juego(r):
    p, premio, costo = r.choice([(F(1, 6), 5000, 1000), (F(1, 4), 3000, 1000), (F(1, 3), 2000, 800)])
    e = p * premio - costo
    return E("Calcula la ganancia esperada y decide si conviene jugar.", f"Un juego cuesta $\\${num(costo)}$ y paga $\\${num(premio)}$ con probabilidad ${fr(p)}$.",
             f"$E={fr(p)}\\cdot{num(premio)}-{num(costo)}={num(round(float(e)))}$: {'conviene' if e > 0 else 'no conviene' if e < 0 else 'es justo'} a largo plazo.", "M", "Argumentar")


def e7_falsos(r):
    return E("Explica por qué una prueba con $99\\%$ de acierto puede dar muchos falsos positivos.", f"Una enfermedad afecta a $1$ de cada ${r.choice([1000, 10000])}$ personas.",
             "Como casi todos están sanos, el $1\\%$ de error sobre muchísimas personas sanas produce más positivos falsos que verdaderos.", "A", "Argumentar")


def e7_dos_preguntas(r):
    return E("Indica cuál de las dos probabilidades es mayor y por qué.", f"En Chile, ¿es mayor $P(\\text{{vive en Santiago}}\\mid\\text{{es chileno}})$ o $P(\\text{{es chileno}}\\mid\\text{{vive en Santiago}})$? ({r.choice(['piensa en proporciones', 'usa estimaciones'])})",
             "Es mayor $P(\\text{chileno}\\mid\\text{Santiago})$, porque casi todos los que viven en Santiago son chilenos, mientras que solo una parte de los chilenos vive en Santiago.", "A", "Argumentar")


def s7_frase(r):
    a = r.choice([70, 80, 90])
    t = r.choice(["los fumadores tiene tos", "los que estudian aprueba", "los conductores accidentados iba a exceso de velocidad"])
    c, o = t.split(" ", 1)[0], None
    return S(f"La frase «el ${a}\\%$ de {t}» corresponde a:", "Una probabilidad condicional", [("Una probabilidad de intersección", "no ve el grupo de referencia"), ("Una probabilidad total", "la confunde con la suma de caminos"), ("Un evento imposible", "no interpreta")], "Se refiere solo a un grupo.", "M") if c else None


def s7_inversa(r):
    return S("Saber que $P(A\\mid B)$ es alta, ¿permite afirmar que $P(B\\mid A)$ también es alta?", "No, son probabilidades distintas",
             [("Sí, siempre son iguales", "confunde las condicionales"), ("Sí, si $A$ y $B$ son eventos", "cree que basta que existan"), ("Solo si $P(A)=0$", "usa una condición sin sentido")], "Se relacionan con el teorema de Bayes.", "A", "Argumentar") if r else None


def s7_esperado(r):
    p, premio, costo = r.choice([(F(1, 5), 4000, 1000), (F(1, 4), 2000, 600), (F(1, 10), 5000, 800)])
    e = p * premio - costo
    return S(f"Un juego cuesta $\\${num(costo)}$ y paga $\\${num(premio)}$ con probabilidad ${fr(p)}$. ¿Cuál es la ganancia esperada?", f"$\\${num(round(float(e)))}$",
             [(f"$\\${num(round(float(p * premio)))}$", "olvida restar el costo"), (f"$\\${num(premio - costo)}$", "no considera la probabilidad"), (f"$\\${num(round(float(-e)))}$", "invierte el signo")], f"${fr(p)}\\cdot{num(premio)}-{num(costo)}$.", "A") if e else None


def s7_decide(r):
    a, b = r.choice([(0.85, 0.7), (0.6, 0.4)])
    return S(f"Con la ruta A se llega a tiempo con probabilidad ${d(a, 2)}$ si llueve; con la B, ${d(b, 2)}$ si llueve. Hoy llueve. ¿Qué ruta conviene?", "La ruta A",
             [("La ruta B", "elige la menor probabilidad"), ("Da lo mismo", "no compara"), ("Ninguna", "cree que con lluvia no se puede decidir")], "Mayor probabilidad condicional de llegar a tiempo.", "B")


def s7_seguro(r):
    p, costo, prima = r.choice([(0.02, 1000000, 15000), (0.05, 500000, 30000), (0.01, 3000000, 20000)])
    e = p * costo
    return S(f"La probabilidad de un siniestro es ${d(p, 2)}$ y su costo es $\\${num(costo)}$. ¿Cuál es la pérdida esperada?", f"$\\${num(round(e))}$",
             [(f"$\\${num(costo)}$", "no multiplica por la probabilidad"), (f"$\\${num(prima)}$", "da el precio de un seguro"), (f"$\\${num(round(costo * (1 - p)))}$", "usa la probabilidad contraria")], f"${d(p, 2)}\\cdot{num(costo)}$.", "M")


def s7_pronostico(r):
    p = r.choice([20, 30, 40])
    return S(f"Un pronóstico da ${p}\\%$ de probabilidad de lluvia y no llueve. ¿Qué se puede afirmar?", "El pronóstico no necesariamente falló",
             [("El pronóstico se equivocó", "cree que una probabilidad es una certeza"), (f"Llovió el ${p}\\%$ del día", "malinterpreta el porcentaje"), ("Mañana lloverá seguro", "cree que el azar compensa")], "Un resultado poco probable no contradice una probabilidad.", "M", "Argumentar")


def s7_test(r):
    return S("Un test es muy preciso, pero la enfermedad es muy rara. Si alguien da positivo, la probabilidad de estar enfermo:", "puede ser bastante baja",
             [("es casi $1$", "confunde $P(+\\mid E)$ con $P(E\\mid +)$"), ("es exactamente la precisión del test", "invierte la condicional"), ("es $0$", "exagera en sentido contrario")], "Hay muchos sanos que dan falso positivo.", "A", "Argumentar") if r else None


def s7_examen(r):
    c = r.choice([0.25, 0.5])
    e = 0.25 - 0.75 * c
    return S(f"En una prueba de $4$ alternativas, cada error descuenta ${d(c, 2)}$ y cada acierto suma $1$. ¿Cuál es el puntaje esperado al responder al azar?", f"${d(e, 4)}$",
             [("$0{,}25$", "olvida el descuento"), (f"$-{d(c, 2)}$", "considera solo el error"), (f"${d(0.75 - 0.25 * c, 4)}$", "invierte las probabilidades")], f"$0{{,}}25\\cdot1-0{{,}}75\\cdot{d(c, 2)}$.", "A")


def s7_comparar(r):
    return S("En un estudio, el $60\\%$ de quienes toman desayuno aprueba y el $40\\%$ de quienes no desayunan aprueba. ¿Qué afirmación es correcta?", "Aprobar es más frecuente entre quienes desayunan",
             [("Desayunar causa aprobar", "confunde asociación con causa"), ("El $60\\%$ de los aprobados desayuna", "invierte la condicional"), ("El $100\\%$ aprueba", "suma porcentajes de grupos distintos")], "Compara dos probabilidades condicionales.", "A", "Argumentar") if r else None


PLANTILLAS = {
    2: {"ej": [e2_tabla, e2_inversa, e2_formula, e2_interseccion, e2_dado, e2_dos_dados], "sm": [s2_formula, s2_tabla, s2_dado, s2_sabiendo, s2_lectura]},
    3: {"ej": [e3_arbol, e3_segunda, e3_lluvia, e3_examen, e3_tres, e3_distinto, e3_regla, e3_cartas]},
    4: {"ej": [e4_verifica]},
    5: {"ej": [e5_tres_maquinas, e5_test, e5_urnas, e5_cursos, e5_dos_tiendas]},
    6: {"ej": [e6_bayes, e6_test, e6_urnas, e6_datos, e6_lentes, e6_tres, e6_compara], "sm": [s6_bayes]},
    7: {"ej": [e7_seguro, e7_lectura, e7_confusion, e7_examen, e7_tratamiento, e7_lluvia, e7_juego, e7_falsos, e7_dos_preguntas],
        "sm": [s7_frase, s7_inversa, s7_esperado, s7_decide, s7_seguro, s7_pronostico, s7_test, s7_examen, s7_comparar]},
}
