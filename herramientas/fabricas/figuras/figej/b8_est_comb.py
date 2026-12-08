"""8B-EST-COMB · Conteo y probabilidad de eventos compuestos: ejercicios con árboles, tablas y ruletas."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as Q

from comun import NOMBRES, enun, plantilla, ro, sol
from datos_comun import arbol, fr, ruleta, tabla_tz

MENUS = [(["Pollo", "Carne", "Pescado"], ["Arroz", "Puré", "Ensalada"], ["Jugo", "Agua"]),
         (["Polera roja", "Polera azul"], ["Jeans", "Short", "Buzo"], ["Zapatillas", "Sandalias"]),
         (["Bus", "Metro"], ["Ruta A", "Ruta B", "Ruta C"], ["Mañana", "Tarde"])]


def dos_ruletas(a, b):
    import est
    t1, t2 = ruleta(a), ruleta(b)
    c1, c2 = t1.split("\n", 1)[1].rsplit("\n", 1)[0], t2.split("\n", 1)[1].rsplit("\n", 1)[0]
    return est.tikz([c1, "\\begin{scope}[shift={(3.4,0)}]", c2, "\\end{scope}"])


# ================================================================== 01 · Conteo con listas y tablas
@plantilla("Tabla de dos dados", "Usa la tabla de sumas de dos dados para contar los casos pedidos.", habilidad="Resolver problemas")
def c01_dados(r, F, dif):
    cab = ["$+$"] + [f"${j}$" for j in range(1, 7)]
    filas = [[f"${i}$"] + [f"${i + j}$" for j in range(1, 7)] for i in range(1, 7)]
    m = F(tabla_tz(cab, filas, 0.75))
    s = r.choice([5, 6, 7, 8, 9])
    c = sum(1 for i in range(1, 7) for j in range(1, 7) if i + j == s)
    may = r.choice([9, 10])
    cm = sum(1 for i in range(1, 7) for j in range(1, 7) if i + j >= may)
    return {"enunciado": enun("La tabla muestra la suma de dos dados.", m, ["¿Cuántos resultados posibles hay en total?", f"¿En cuántos la suma es ${s}$?",
            f"¿En cuántos la suma es ${may}$ o más?"]),
            "solucion": sol(f"${ro(36)}$", f"${ro(c)}$", f"${ro(cm)}$"), "dificultad": "B" if dif == "B" else "M"}


@plantilla("Lista de resultados de dos ruletas", "Haz una lista o tabla con todos los resultados de las dos ruletas y cuenta.", habilidad="Representar")
def c01_ruletas(r, F, dif):
    a = list(range(1, r.choice([3, 4]) + 1))
    b = list(range(1, r.choice([3, 4]) + 1))
    m = F(dos_ruletas(a, b))
    iguales = sum(1 for x in a for y in b if x == y)
    return {"enunciado": enun("Se giran las dos ruletas y se anota el par de números.", m, ["Escribe todos los resultados posibles.", "¿Cuántos son?",
            "¿En cuántos salen dos números iguales?"]),
            "solucion": sol(f"$\\{{{ro(', '.join(f'({x},{y})' for x in a for y in b))}\\}}$", f"${ro(len(a) * len(b))}$", f"${ro(iguales)}$"),
            "dificultad": "B"}


@plantilla("Completa la tabla de combinaciones", "Cuenta las combinaciones con la tabla y responde.", actividad="numero_que_falta", habilidad="Resolver problemas")
def c01_tabla(r, F, dif):
    a, b, _ = r.choice(MENUS)
    a, b = r.sample(a, len(a)), r.sample(b, len(b))
    cab = [""] + b
    filas = [[x] + ["" for _ in b] for x in a]
    m = F(tabla_tz(cab, filas, 2.0))
    return {"enunciado": enun("En la tabla, cada celda corresponde a una combinación de una opción de la fila con una de la columna.", m, ["¿Cuántas celdas tiene la tabla?",
            "¿Cuántas combinaciones distintas hay?"]),
            "solucion": sol(f"${len(a)}\\cdot{len(b)}={ro(len(a) * len(b))}$", f"${ro(len(a) * len(b))}$"), "dificultad": "B"}


# ================================================================== 03 · Principio multiplicativo
@plantilla("Árbol de combinaciones", "Usa el diagrama de árbol para contar las combinaciones.", habilidad="Representar")
def c03_arbol(r, F, dif):
    a, b, c = r.choice(MENUS)
    n2 = r.choice([2, 3])
    niv = [[(x, "") for x in a], [(x, "") for x in b[:n2]]]
    m = F(arbol(niv))
    return {"enunciado": enun("El árbol muestra las opciones para armar una combinación.", m, ["¿Cuántas combinaciones hay?", "¿Qué operación permite contarlas sin dibujar el árbol?",
            f"Si además se elige entre {' o '.join(c)}, ¿cuántas combinaciones habría?"]),
            "solucion": sol(f"${ro(len(a) * n2)}$", f"{ro('la multiplicación')}: ${len(a)}\\cdot{n2}$", f"${len(a)}\\cdot{n2}\\cdot{len(c)}={ro(len(a) * n2 * len(c))}$"),
            "dificultad": "B" if dif == "B" else "M"}


@plantilla("Claves con ruletas", "Usa el principio multiplicativo para contar las claves que se pueden formar.", habilidad="Resolver problemas")
def c03_claves(r, F, dif):
    a = ["A", "B", "C", "D"][:r.choice([2, 3, 4])]
    b = list(range(1, r.choice([4, 5, 6])))
    m = F(dos_ruletas(a, b))
    k = r.choice([2, 3])
    return {"enunciado": enun(f"Una clave se forma girando la ruleta de letras y luego {k} veces la de números.", m, ["¿Cuántas claves distintas hay?"]),
            "solucion": f"${len(a)}\\cdot{len(b)}^{{{k}}}={ro(len(a) * len(b) ** k)}$ claves.", "dificultad": "M" if k == 2 else "A"}


@plantilla("Detecta el error: sumar en vez de multiplicar", "Explica el error en el conteo y corrígelo.", actividad="detecta_el_error", habilidad="Argumentar")
def c03_error(r, F, dif):
    a, b, _ = r.choice(MENUS)
    niv = [[(x, "") for x in a], [(x, "") for x in b]]
    m = F(arbol(niv))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} dice que hay ${len(a) + len(b)}$ combinaciones, porque ${len(a)}+{len(b)}={len(a) + len(b)}$.", m),
            "solucion": f"Cada opción del primer nivel se combina con todas las del segundo: ${len(a)}\\cdot{len(b)}={ro(len(a) * len(b))}$ combinaciones "
                        f"(las ramas finales del árbol).", "dificultad": "M"}


# ================================================================== 04 · Principio aditivo
def opciones_tz(grupos):
    s = []
    for i, (titulo, items) in enumerate(grupos):
        x = 3.2 * i
        s.append(f"\\draw[thick, rounded corners] ({x},0) rectangle ({x + 2.8},{-0.45 * len(items) - 0.6});")
        s.append(f"\\node[font=\\bfseries\\small] at ({x + 1.4},-0.3) {{{titulo}}};")
        for j, it in enumerate(items):
            s.append(f"\\node[font=\\small] at ({x + 1.4},{-0.75 - 0.45 * j}) {{{it}}};")
    import est
    return est.tikz(s)


@plantilla("Elegir una actividad", "Usa el principio aditivo para contar las opciones.", habilidad="Resolver problemas")
def c04_taller(r, F, dif):
    dep = r.sample(["Fútbol", "Vóleibol", "Atletismo", "Ajedrez", "Natación"], r.choice([2, 3]))
    art = r.sample(["Teatro", "Coro", "Pintura", "Danza"], r.choice([2, 3]))
    m = F(opciones_tz([("Deportes", dep), ("Artes", art)]))
    return {"enunciado": enun("Cada estudiante debe elegir un solo taller, de deportes o de artes.", m, ["¿Cuántas opciones tiene?", "¿Se suma o se multiplica? ¿Por qué?"]),
            "solucion": sol(f"${len(dep)}+{len(art)}={ro(len(dep) + len(art))}$", f"{ro('se suma')}: elige uno de un grupo o del otro, no uno de cada grupo"),
            "dificultad": "B"}


@plantilla("¿Sumar o multiplicar?", "Decide en cada caso si se suma o se multiplica y calcula.", habilidad="Argumentar")
def c04_decide(r, F, dif):
    pos = r.sample(["Helado", "Torta", "Fruta", "Flan"], r.choice([2, 3]))
    beb = r.sample(["Jugo", "Té", "Café", "Agua"], r.choice([2, 3]))
    m = F(opciones_tz([("Postres", pos), ("Bebidas", beb)]))
    return {"enunciado": enun("Un menú ofrece estas opciones.", m, ["Si se pide un postre o una bebida (solo uno), ¿cuántas opciones hay?",
            "Si se pide un postre y una bebida, ¿cuántas combinaciones hay?"]),
            "solucion": sol(f"${len(pos)}+{len(beb)}={ro(len(pos) + len(beb))}$", f"${len(pos)}\\cdot{len(beb)}={ro(len(pos) * len(beb))}$"), "dificultad": "M"}


@plantilla("Caminos posibles", "Cuenta los caminos combinando el principio aditivo y el multiplicativo.", actividad="problema_no_rutinario", habilidad="Resolver problemas")
def c04_caminos(r, F, dif):
    ab, bc, ac = r.randint(2, 3), r.randint(2, 3), r.randint(1, 2)
    s = ["\\node[circle, draw, thick] (A) at (0,0) {A};", "\\node[circle, draw, thick] (B) at (2.6,1.2) {B};", "\\node[circle, draw, thick] (C) at (5.2,0) {C};"]
    for k in range(ab):
        s.append(f"\\draw (A) to[bend left={10 + 14 * k - 7 * (ab - 1)}] (B);")
    for k in range(bc):
        s.append(f"\\draw (B) to[bend left={10 + 14 * k - 7 * (bc - 1)}] (C);")
    for k in range(ac):
        s.append(f"\\draw (A) to[bend right={18 + 16 * k}] (C);")
    import est
    m = F(est.tikz(s))
    return {"enunciado": enun("Las líneas son los caminos entre los pueblos A, B y C.", m, ["¿Cuántos caminos hay de A a C pasando por B?",
            "¿Cuántos caminos hay en total de A a C (pasando o no por B)?"]),
            "solucion": sol(f"${ab}\\cdot{bc}={ro(ab * bc)}$", f"${ab * bc}+{ac}={ro(ab * bc + ac)}$"), "dificultad": "A"}


# ================================================================== 05 · Probabilidad de eventos compuestos
@plantilla("Probabilidad con dos monedas", "Usa el árbol para calcular la probabilidad pedida.", habilidad="Resolver problemas")
def c05_monedas(r, F, dif):
    k = r.choice([2, 3])
    m = F(arbol([[("C", ""), ("S", "")]] * k))
    ev, c = r.choice([("exactamente una cara", k), ("al menos una cara", 2 ** k - 1), ("todas iguales", 2)]) if k == 3 else r.choice([("exactamente una cara", 2), ("dos caras", 1), ("al menos un sello", 3)])
    return {"enunciado": enun(f"Se lanzan {k} monedas. El árbol muestra los resultados (C: cara, S: sello).", m, ["¿Cuántos resultados hay?", f"¿Cuál es la probabilidad de obtener {ev}?"]),
            "solucion": sol(f"${ro(2 ** k)}$", f"${ro(fr(Q(c, 2 ** k)))}$"), "dificultad": "M"}


@plantilla("Probabilidad con dos ruletas", "Calcula la probabilidad del evento compuesto con las dos ruletas.", habilidad="Resolver problemas")
def c05_ruletas(r, F, dif):
    a = list(range(1, r.choice([3, 4, 5])))
    b = list(range(1, r.choice([3, 4, 5])))
    m = F(dos_ruletas(a, b))
    s = r.choice([4, 5])
    c = sum(1 for x in a for y in b if x + y == s)
    if not c:
        return None
    return {"enunciado": enun(f"Se giran las dos ruletas y se suman los números. ¿Cuál es la probabilidad de que la suma sea ${s}$?", m),
            "solucion": f"Hay ${len(a)}\\cdot{len(b)}={len(a) * len(b)}$ resultados y ${c}$ suman ${s}$: $P={ro(fr(Q(c, len(a) * len(b))))}$.", "dificultad": "M"}


@plantilla("Probabilidad con la tabla de dos dados", "Usa la tabla de dos dados para calcular la probabilidad pedida.", habilidad="Resolver problemas")
def c05_dados(r, F, dif):
    cab = ["$\\cdot$"] + [f"${j}$" for j in range(1, 7)]
    filas = [[f"${i}$"] + ["" for _ in range(6)] for i in range(1, 7)]
    m = F(tabla_tz(cab, filas, 0.6))
    ev, ok = r.choice([("los dos números sean iguales", lambda i, j: i == j), ("la suma sea mayor que 9", lambda i, j: i + j > 9),
                       ("el producto sea par", lambda i, j: i * j % 2 == 0)])
    c = sum(1 for i in range(1, 7) for j in range(1, 7) if ok(i, j))
    return {"enunciado": enun(f"Usa la tabla de los resultados de dos dados (complétala si te sirve). ¿Cuál es la probabilidad de que {ev}?", m),
            "solucion": f"Casos favorables: ${c}$ de $36$. $P={ro(fr(Q(c, 36)))}$.", "dificultad": "M" if c != 18 else "A"}


# ================================================================== 06 · Problemas de conteo
@plantilla("Banderas de tres franjas", "Cuenta las banderas posibles y explica tu razonamiento.", actividad="problema_rutinario", habilidad="Resolver problemas")
def c06_bandera(r, F, dif):
    cols = r.choice([3, 4, 5])
    rep = r.choice([True, False])
    s = ["\\draw[thick] (0,0) rectangle (3,1.8);", "\\draw (1,0) -- (1,1.8) (2,0) -- (2,1.8);",
         "\\node at (0.5,0.9) {1}; \\node at (1.5,0.9) {2}; \\node at (2.5,0.9) {3};"]
    import est
    m = F(est.tikz(s))
    tot = cols ** 3 if rep else cols * (cols - 1) * (cols - 2)
    return {"enunciado": enun(f"Se pinta cada franja de la bandera con uno de ${cols}$ colores" + (", y se pueden repetir." if rep else ", sin repetir colores.") +
                              " ¿Cuántas banderas distintas se pueden hacer?", m),
            "solucion": (f"${cols}\\cdot{cols}\\cdot{cols}={ro(tot)}$" if rep else f"${cols}\\cdot{cols - 1}\\cdot{cols - 2}={ro(tot)}$") + " banderas.",
            "dificultad": "M" if rep else "A"}


@plantilla("Caminos en una cuadrícula", "Cuenta los caminos más cortos en la cuadrícula.", actividad="problema_no_rutinario", habilidad="Resolver problemas")
def c06_cuadricula(r, F, dif):
    a, b = r.choice([(2, 2), (2, 3), (3, 2), (3, 3)])
    s = [f"\\draw[step=0.8, gray] (0,0) grid ({0.8 * a},{0.8 * b});", "\\fill (0,0) circle (2.5pt) node[below left] {A};",
         f"\\fill ({0.8 * a},{0.8 * b}) circle (2.5pt) node[above right] {{B}};"]
    import est
    import math
    m = F(est.tikz(s))
    return {"enunciado": enun("Se va de A a B por las líneas, avanzando solo hacia la derecha o hacia arriba. ¿Cuántos caminos distintos hay?", m),
            "solucion": f"Cada camino tiene ${a}$ pasos a la derecha y ${b}$ hacia arriba; contándolos (por ejemplo, anotando en cada esquina cuántos caminos llegan) hay ${ro(math.comb(a + b, a))}$.",
            "dificultad": "A"}


@plantilla("Tenida con el árbol", "Usa el árbol para responder el problema.", actividad="problema_rutinario", habilidad="Resolver problemas")
def c06_tenida(r, F, dif):
    _, b, c = MENUS[1]
    cols = r.sample(["roja", "azul", "verde", "blanca"], r.choice([2, 3]))
    b = r.sample(b, r.choice([2, 3]))
    a = cols
    nom = r.choice(NOMBRES)
    niv = [[(x, "") for x in cols], [(x, "") for x in b]]
    m = F(arbol(niv))
    return {"enunciado": enun(f"El árbol muestra las tenidas que puede armar {nom} con una polera ({', '.join(cols)}) y una prenda de abajo.", m,
                              ["¿Cuántas tenidas puede armar?", "Si se compra otra polera, ¿cuántas tenidas tendrá?", f"¿Y si además elige entre {len(c)} pares de zapatos?"]),
            "solucion": sol(f"${ro(len(a) * len(b))}$", f"${len(a) + 1}\\cdot{len(b)}={ro((len(a) + 1) * len(b))}$", f"${len(a) + 1}\\cdot{len(b)}\\cdot{len(c)}={ro((len(a) + 1) * len(b) * len(c))}$"),
            "dificultad": "M"}


PLANTILLAS = {
    "01": [c01_dados, c01_ruletas, c01_tabla],
    "03": [c03_arbol, c03_claves, c03_error],
    "04": [c04_taller, c04_decide, c04_caminos],
    "05": [c05_monedas, c05_ruletas, c05_dados],
    "06": [c06_bandera, c06_cuadricula, c06_tenida],
}
