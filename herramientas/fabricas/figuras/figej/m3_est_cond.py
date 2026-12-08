"""3M-EST-COND · Probabilidad condicional: ejercicios con tablas de doble entrada, diagramas de Venn y árboles."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as Q

from comun import NOMBRES, enun, plantilla, ro, sol
from datos_comun import N, arbol, fr, venn
from m1_est_dos import doble, tabla_doble
from m1_est_prob import dos_ruletas, pf, rp


def lab(q):
    return pf(q)


# ================================================================== 01 · Probabilidad condicional en tablas
@plantilla("Condicional desde la tabla", "Calcula la probabilidad condicional usando la fila o columna que corresponde.", habilidad="Resolver problemas")
def c01_tabla(r, F, dif):
    tf, fl, tc, cl, M = doble(r)
    m = F(tabla_doble(fl, cl, M))
    i, j = r.randrange(2), r.randrange(len(cl))
    return {"enunciado": enun("Se elige al azar una persona de la tabla.", m, [f"Si es de {fl[i]}, ¿cuál es la probabilidad de que prefiera {cl[j]}?",
            f"Si prefiere {cl[j]}, ¿cuál es la probabilidad de que sea de {fl[i]}?"]),
            "solucion": sol(f"${rp(Q(M[i][j], sum(M[i])))}$", f"${rp(Q(M[i][j], M[0][j] + M[1][j]))}$"), "dificultad": "M"}


@plantilla("¿Qué total se usa?", "Explica qué total se usa como denominador en cada probabilidad.", habilidad="Argumentar")
def c01_total(r, F, dif):
    tf, fl, tc, cl, M = doble(r)
    m = F(tabla_doble(fl, cl, M))
    i, j = r.randrange(2), r.randrange(len(cl))
    tot = sum(map(sum, M))
    return {"enunciado": enun("Observa la tabla.", m, [f"$P(\\text{{{fl[i]}}}\\cap\\text{{{cl[j]}}})$", f"$P(\\text{{{cl[j]}}}\\mid\\text{{{fl[i]}}})$",
            "¿Por qué los denominadores son distintos?"]),
            "solucion": sol(f"$\\dfrac{{{M[i][j]}}}{{{tot}}}$, ${rp(Q(M[i][j], tot))}$", f"${rp(Q(M[i][j], sum(M[i])))}$",
                            f"en la condicional el universo se reduce a {ro(fl[i])}"), "dificultad": "M"}


@plantilla("Detecta el error: dividir por el total", "Explica el error en el cálculo y corrígelo.", actividad="detecta_el_error", habilidad="Argumentar")
def c01_error(r, F, dif):
    tf, fl, tc, cl, M = doble(r)
    m = F(tabla_doble(fl, cl, M))
    i, j = r.randrange(2), r.randrange(len(cl))
    tot = sum(map(sum, M))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} calculó la probabilidad de que una persona de {fl[i]} prefiera {cl[j]} como $\\dfrac{{{M[i][j]}}}{{{tot}}}$.", m),
            "solucion": f"Ya se sabe que es de {fl[i]}: se divide por el total de esa fila. $P={rp(Q(M[i][j], sum(M[i])))}$.", "dificultad": "M"}


# ================================================================== 02 · Fórmula de la probabilidad condicional
@plantilla("Fórmula con el diagrama de Venn", "Aplica $P(A\\mid B)=\\dfrac{P(A\\cap B)}{P(B)}$ con los datos del diagrama.", habilidad="Resolver problemas")
def c02_venn(r, F, dif):
    na, nb, nab, nf = r.randint(3, 10), r.randint(3, 10), r.randint(2, 7), r.randint(1, 8)
    n = na + nb + nab + nf
    m = F(venn(na, nb, nab, nf, "A", "B"))
    return {"enunciado": enun(f"El diagrama muestra las cantidades de ${n}$ casos.", m, ["Calcula $P(A\\cap B)$ y $P(B)$.", "Calcula $P(A\\mid B)$ con la fórmula.", "Calcula $P(B\\mid A)$."]),
            "solucion": sol(f"${fr(Q(nab, n))}$ y ${fr(Q(nb + nab, n))}$", f"${rp(Q(nab, nb + nab))}$", f"${rp(Q(nab, na + nab))}$"), "dificultad": "M"}


@plantilla("Venn con porcentajes", "Usa los porcentajes del diagrama y la fórmula de la condicional.", habilidad="Resolver problemas")
def c02_pct(r, F, dif):
    for _ in range(100):
        a, b, ab = r.choice(range(10, 40, 5)), r.choice(range(10, 40, 5)), r.choice(range(5, 30, 5))
        if a + b + ab < 100:
            break
    m = F(venn(f"{a}\\%", f"{b}\\%", f"{ab}\\%", f"{100 - a - b - ab}\\%", "Fútbol", "Tenis"))
    return {"enunciado": enun("El diagrama muestra el porcentaje de socios de un club que practica cada deporte.", m, ["Si un socio practica tenis, ¿cuál es la probabilidad de que practique fútbol?",
            "Si practica fútbol, ¿cuál es la probabilidad de que no practique tenis?"]),
            "solucion": sol(f"$\\dfrac{{{ab}}}{{{b + ab}}}={rp(Q(ab, b + ab))}$", f"$\\dfrac{{{a}}}{{{a + ab}}}={rp(Q(a, a + ab))}$"), "dificultad": "M"}


@plantilla("Condicional en una ruleta", "Calcula la probabilidad condicional reduciendo los casos posibles.", habilidad="Resolver problemas")
def c02_ruleta(r, F, dif):
    import est as E
    from datos_comun import ruleta
    k = r.choice([8, 10])
    m = F(ruleta(list(range(1, k + 1))))
    lim = r.choice([3, 4, 5])
    B = [x for x in range(1, k + 1) if x > lim]
    A = [x for x in B if x % 2 == 0]
    return {"enunciado": enun(f"Se gira la ruleta y se sabe que salió un número mayor que ${lim}$. ¿Cuál es la probabilidad de que sea par?", m),
            "solucion": f"Los casos posibles se reducen a ${len(B)}$ y ${len(A)}$ son pares: $P={rp(Q(len(A), len(B)))}$.", "dificultad": "B" if dif == "B" else "M"}


# ================================================================== 04 · Eventos independientes
@plantilla("¿Son independientes? (tabla)", "Compara $P(A\\mid B)$ con $P(A)$ para decidir si los eventos son independientes.", habilidad="Argumentar")
def c04_tabla(r, F, dif):
    tf, fl, tc, cl, M = doble(r)
    if r.random() < 0.5:
        base = [r.randint(2, 6) for _ in cl]
        M = [[2 * x for x in base], [3 * x for x in base]]
    m = F(tabla_doble(fl, cl, M))
    j = r.randrange(len(cl))
    tot = sum(map(sum, M))
    col = M[0][j] + M[1][j]
    pa, pab = Q(col, tot), Q(M[0][j], sum(M[0]))
    return {"enunciado": enun(f"¿Son independientes «preferir {cl[j]}» y «ser de {fl[0]}»? Justifica con probabilidades.", m),
            "solucion": f"$P(\\text{{{cl[j]}}})={fr(pa)}$ y $P(\\text{{{cl[j]}}}\\mid\\text{{{fl[0]}}})={fr(pab)}$: " + (ro("son independientes") if pa == pab else ro("no son independientes")) + ".",
            "dificultad": "A"}


@plantilla("¿Son independientes? (Venn)", "Verifica si $P(A\\cap B)=P(A)\\cdot P(B)$ con el diagrama.", habilidad="Argumentar")
def c04_venn(r, F, dif):
    nab, na, nb, nf = r.choice([(2, 2, 4, 4), (3, 3, 6, 6), (1, 2, 3, 6), (2, 4, 2, 4), (2, 3, 4, 3), (3, 2, 5, 2), (4, 4, 2, 5)])
    n = na + nb + nab + nf
    m = F(venn(na, nb, nab, nf, "A", "B"))
    pa, pb, pab = Q(na + nab, n), Q(nb + nab, n), Q(nab, n)
    return {"enunciado": enun("Con el diagrama, decide si los eventos $A$ y $B$ son independientes.", m),
            "solucion": f"$P(A)\\cdot P(B)={fr(pa)}\\cdot{fr(pb)}={fr(pa * pb)}$ y $P(A\\cap B)={fr(pab)}$: " + (ro("son independientes") if pa * pb == pab else ro("no lo son")) + ".",
            "dificultad": "A"}


@plantilla("Independencia con dos ruletas", "Explica por qué los eventos son independientes y calcula.", habilidad="Resolver problemas")
def c04_ruletas(r, F, dif):
    a = list(range(1, r.choice([4, 5, 6]) + 1))
    b = ["A", "B", "C", "D"][:r.choice([3, 4])]
    m = F(dos_ruletas(a, b))
    return {"enunciado": enun("Se giran las dos ruletas.", m, ["¿Influye el resultado de una en la otra?", "Calcula $P(\\text{par}\\mid\\text{sale B})$ y compárala con $P(\\text{par})$."]),
            "solucion": sol(f"{ro('no')}: son independientes", f"ambas valen ${rp(Q(len(a) // 2, len(a)))}$"), "dificultad": "M"}


# ================================================================== 05 · Probabilidad total
@plantilla("Probabilidad total con dos máquinas", "Usa el árbol para calcular la probabilidad total.", habilidad="Resolver problemas")
def c05_maquinas(r, F, dif):
    pa = r.choice([Q(3, 5), Q(7, 10), Q(1, 2)])
    da, db = r.choice([Q(1, 20), Q(1, 10)]), r.choice([Q(1, 25), Q(3, 20)])
    m = F(arbol([[("A", lab(pa)), ("B", lab(1 - pa))], [[("D", lab(da)), ("ND", lab(1 - da))], [("D", lab(db)), ("ND", lab(1 - db))]]]))
    p = pa * da + (1 - pa) * db
    return {"enunciado": enun("Una fábrica produce piezas con las máquinas A y B. El árbol muestra qué fracción hace cada una y la probabilidad de que una pieza salga defectuosa (D). ¿Cuál es la probabilidad de que una pieza al azar sea defectuosa?", m),
            "solucion": f"${fr(pa)}\\cdot{fr(da)}+{fr(1 - pa)}\\cdot{fr(db)}={rp(p)}$", "dificultad": "M"}


# ================================================================== 06 · Teorema de Bayes
@plantilla("Bayes con el árbol", "Usa el árbol y el teorema de Bayes para invertir la condición.", habilidad="Resolver problemas")
def c06_arbol(r, F, dif):
    pa = r.choice([Q(2, 5), Q(3, 5), Q(1, 2), Q(3, 10)])
    da, db = r.choice([Q(1, 10), Q(1, 5)]), r.choice([Q(1, 20), Q(1, 4)])
    m = F(arbol([[("A", lab(pa)), ("B", lab(1 - pa))], [[("D", lab(da)), ("ND", lab(1 - da))], [("D", lab(db)), ("ND", lab(1 - db))]]]))
    p = pa * da + (1 - pa) * db
    return {"enunciado": enun("El árbol muestra de qué proveedor (A o B) viene un producto y la probabilidad de que llegue dañado (D). Si un producto llegó dañado, ¿cuál es la probabilidad de que venga de A?", m),
            "solucion": f"$P(A\\mid D)=\\dfrac{{{fr(pa)}\\cdot{fr(da)}}}{{{fr(p)}}}={rp(pa * da / p)}$", "dificultad": "A"}


@plantilla("Test médico", "Usa el árbol para calcular la probabilidad de estar enfermo si el test es positivo.", habilidad="Resolver problemas")
def c06_test(r, F, dif):
    pe = r.choice([Q(1, 10), Q(1, 20), Q(1, 5)])
    sens, fp = r.choice([Q(9, 10), Q(19, 20)]), r.choice([Q(1, 10), Q(1, 20)])
    m = F(arbol([[("E", lab(pe)), ("S", lab(1 - pe))], [[("$+$", lab(sens)), ("$-$", lab(1 - sens))], [("$+$", lab(fp)), ("$-$", lab(1 - fp))]]]))
    p = pe * sens + (1 - pe) * fp
    post = pe * sens / p
    return {"enunciado": enun("El árbol muestra la proporción de personas enfermas (E) y sanas (S) y el resultado de un test. Una persona obtiene resultado positivo.", m,
            ["¿Cuál es la probabilidad de que el test dé positivo?", "¿Cuál es la probabilidad de que esté enferma si dio positivo?"]),
            "solucion": sol(f"${rp(p)}$", f"${rp(post)}\\approx{ro(N(100 * post, 1) + '\\%')}$"), "dificultad": "A"}


@plantilla("Detecta el error: invertir la condición", "Explica el error y calcula la probabilidad correcta.", actividad="detecta_el_error", habilidad="Argumentar")
def c06_error(r, F, dif):
    pe = r.choice([Q(1, 10), Q(1, 20)])
    sens, fp = Q(9, 10), r.choice([Q(1, 10), Q(1, 5)])
    m = F(arbol([[("E", lab(pe)), ("S", lab(1 - pe))], [[("$+$", lab(sens)), ("$-$", lab(1 - sens))], [("$+$", lab(fp)), ("$-$", lab(1 - fp))]]]))
    nom = r.choice(NOMBRES)
    post = pe * sens / (pe * sens + (1 - pe) * fp)
    return {"enunciado": enun(f"{nom} dice: «si el test dio positivo, la probabilidad de estar enfermo es $\\tfrac{{9}}{{10}}$, porque eso dice el árbol».", m),
            "solucion": f"$\\tfrac{{9}}{{10}}$ es $P(+\\mid E)$, no $P(E\\mid +)$. Con Bayes: $P(E\\mid +)={rp(post)}$.", "dificultad": "A"}


# ================================================================== 07 · Decisiones en situaciones de incerteza
@plantilla("¿Qué ruta conviene?", "Compara las probabilidades de los árboles y decide.", actividad="problema_rutinario", habilidad="Argumentar")
def c07_ruta(r, F, dif):
    pt = r.choice([Q(1, 4), Q(1, 2)])
    a1, a2 = r.choice([Q(1, 10), Q(1, 5)]), r.choice([Q(1, 2), Q(2, 5)])
    b = r.choice([Q(1, 4), Q(3, 10), Q(1, 5)])
    m = F(arbol([[("Taco", lab(pt)), ("Sin taco", lab(1 - pt))], [[("Tarde", lab(a2)), ("A tiempo", lab(1 - a2))], [("Tarde", lab(a1)), ("A tiempo", lab(1 - a1))]]]))
    pA = pt * a2 + (1 - pt) * a1
    return {"enunciado": enun(f"Por la autopista, el árbol muestra la probabilidad de taco y de llegar tarde. Por el camino interior la probabilidad de llegar tarde es ${fr(b)}$. ¿Qué camino conviene?", m),
            "solucion": f"Autopista: $P(\\text{{tarde}})={fr(pA)}$; interior: ${fr(b)}$. Conviene {ro('la autopista' if pA < b else ('el camino interior' if b < pA else 'cualquiera'))}.",
            "dificultad": "A"}


@plantilla("Decidir con la tabla", "Usa probabilidades condicionales de la tabla para tomar la decisión.", actividad="problema_rutinario", habilidad="Argumentar")
def c07_tabla(r, F, dif):
    for _ in range(200):
        a1, a2 = r.randint(20, 45), r.randint(3, 15)
        b1, b2 = r.randint(20, 45), r.randint(3, 15)
        if Q(a2, a1 + a2) != Q(b2, b1 + b2):
            break
    from datos_comun import tabla_tz
    m = F(tabla_tz(["", "Sin falla", "Con falla", "Total"], [["Marca A", f"${a1}$", f"${a2}$", f"${a1 + a2}$"], ["Marca B", f"${b1}$", f"${b2}$", f"${b1 + b2}$"]], 1.8))
    pa, pb = Q(a2, a1 + a2), Q(b2, b1 + b2)
    return {"enunciado": enun("Un taller registró las fallas de dos marcas de bicicletas. ¿Qué marca conviene comprar? Justifica con probabilidades.", m),
            "solucion": f"$P(\\text{{falla}}\\mid A)\\approx{N(pa, 3)}$ y $P(\\text{{falla}}\\mid B)\\approx{N(pb, 3)}$: conviene la {ro('marca A' if pa < pb else 'marca B')}.",
            "dificultad": "M"}


@plantilla("Repetir el test", "Calcula la probabilidad después de dos resultados y decide.", actividad="problema_no_rutinario", habilidad="Modelar")
def c07_dos(r, F, dif):
    pe = r.choice([Q(1, 10), Q(1, 5)])
    s, fp = Q(9, 10), Q(1, 10)
    m = F(arbol([[("E", lab(pe)), ("S", lab(1 - pe))], [[("$+$", lab(s)), ("$-$", lab(1 - s))], [("$+$", lab(fp)), ("$-$", lab(1 - fp))]]]))
    p1 = pe * s / (pe * s + (1 - pe) * fp)
    p2 = p1 * s / (p1 * s + (1 - p1) * fp)
    return {"enunciado": enun("Con el árbol del test, una persona da positivo. ¿Cuál es la probabilidad de que esté enferma? Si repite el test (independiente) y vuelve a dar positivo, ¿cómo cambia?", m),
            "solucion": f"Tras uno: ${rp(p1)}$; tras dos (usando ${fr(p1)}$ como nueva probabilidad inicial): ${rp(p2)}$. La certeza {ro('aumenta mucho')}.", "dificultad": "A"}


PLANTILLAS = {
    "01": [c01_tabla, c01_total, c01_error],
    "02": [c02_venn, c02_pct, c02_ruleta],
    "04": [c04_tabla, c04_venn, c04_ruletas],
    "05": [c05_maquinas],
    "06": [c06_arbol, c06_test, c06_error],
    "07": [c07_ruta, c07_tabla, c07_dos],
}
