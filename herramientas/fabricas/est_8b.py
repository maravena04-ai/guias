"""Datos y Azar 8.º básico: medidas de posición y diagrama de cajón (8B-EST-POS) y principio multiplicativo (8B-EST-COMB).

Fuentes: fichas del docente «Medidas de posición» (posición i(N+1)/k con interpolación) y «Técnicas de conteo»
(principios de la multiplicación y de la adición). Los gráficos engañosos y la comparación de gráficos (OA 16) se
redactaron aparte. Los generadores CALCULAN la respuesta; los gráficos usan los mismos datos del enunciado.
Uso (desde la raíz):  python3 herramientas/fabricas/est_8b.py  y luego  python3 herramientas/figuras_svg.py"""
import math
import os
import sys
from fractions import Fraction as Q

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_ampliacion import S  # noqa: E402
from amp_geo_util import reg  # noqa: E402
from est import (FR, N, PC, R, arbol, barras, cajon, datos_txt, figm, medida_pos, nuevo, percentil, serie,  # noqa: E402
                 tabla, tabla_frec)
from est_7b import frecs_total, sec  # noqa: E402

CTX_POS = [("los puntajes de una prueba", 20, 60), ("las estaturas (cm) de un grupo", 140, 175), ("los minutos de espera en un consultorio", 5, 45),
           ("las masas (kg) de un grupo de estudiantes", 38, 70), ("los puntajes de un juego en línea", 100, 300), ("las edades de los socios de un club", 12, 60)]


def cinco(xs):
    return (min(xs), percentil(xs, 25), percentil(xs, 50), percentil(xs, 75), max(xs))


# ====================================================================================== 8B-EST-POS
def gens_pos(F):
    fig = lambda t: figm(F, t)  # noqa: E731

    def datos(r, n, ctx=None):
        nom, lo, hi = ctx or r.choice(CTX_POS)
        return nom, [r.randint(lo, hi) for _ in range(n)]

    def cuartil(d, r):
        n = {"B": r.choice([7, 11, 15]), "M": r.choice([8, 10, 12, 14]), "A": r.choice([9, 10, 13, 16])}[d]
        nom, xs = datos(r, n)
        if d == "B":
            i = r.choice([1, 2, 3])
            v, ex = medida_pos(xs, i, 4, f"Q_{i}")
            return f"Calcula $Q_{i}$ de {nom}: {datos_txt(xs)}.", f"Ordenados: {datos_txt(sorted(xs))}. " + ex
        if d == "M":
            v1, e1 = medida_pos(xs, 1, 4, "Q_1")
            v3, e3 = medida_pos(xs, 3, 4, "Q_3")
            return f"Calcula el primer y el tercer cuartil de {nom}: {datos_txt(xs)}.", f"Ordenados: {datos_txt(sorted(xs))}. " + e1 + ". " + e3
        v1, _ = medida_pos(xs, 1, 4, "Q_1")
        v3, _ = medida_pos(xs, 3, 4, "Q_3")
        return (f"Con {nom}: {datos_txt(xs)}, calcula $Q_1$ y $Q_3$ e indica entre qué valores está el $50\\%$ central de los datos.",
                f"$Q_1={N(v1, 2)}$ y $Q_3={N(v3, 2)}$: el $50\\%$ central está entre ${R(N(v1, 2))}$ y ${R(N(v3, 2))}$")

    def percentil_g(d, r):
        n = {"B": r.choice([9, 19, 24]), "M": r.choice([12, 15, 20]), "A": r.choice([15, 20, 25])}[d]
        nom, xs = datos(r, n)
        if d == "B":
            k, i, sim = r.choice([(10, r.randint(1, 9), "D"), (5, r.randint(1, 4), "K")])
            v, ex = medida_pos(xs, i, k, f"{sim}_{i}")
            nombre = "decil" if k == 10 else "quintil"
            return f"Calcula el {nombre} ${sim}_{i}$ de {nom}: {datos_txt(xs)}.", f"Ordenados: {datos_txt(sorted(xs))}. " + ex
        if d == "M":
            p = r.choice([10, 20, 30, 40, 60, 70, 80, 90])
            v, ex = medida_pos(xs, p, 100, f"P_{{{p}}}")
            return f"Calcula el percentil $P_{{{p}}}$ de {nom}: {datos_txt(xs)}.", f"Ordenados: {datos_txt(sorted(xs))}. " + ex
        p = r.choice([20, 25, 40, 60, 75, 80])
        v, ex = medida_pos(xs, p, 100, f"P_{{{p}}}")
        return (f"Con {nom}: {datos_txt(xs)}, calcula $P_{{{p}}}$ e interpreta el resultado.",
                ex + f". El ${p}\\%$ de los datos es menor o igual que ${N(v, 2)}$ y el ${100 - p}\\%$ es mayor.")

    def interpretar(d, r):
        p = r.choice([10, 20, 25, 30, 40, 60, 75, 80, 90])
        N_ = r.choice([200, 300, 400, 500, 800, 1200])
        ctx = r.choice([("puntaje", "la PAES", "puntos", r.randint(55, 85) * 10), ("estatura", "un colegio", "cm", r.randint(150, 175)),
                        ("ingreso familiar", "una comuna", "mil pesos", r.randint(40, 150) * 10)])
        if d == "B":
            return (f"En {ctx[1]}, el percentil ${p}$ del {ctx[0]} es ${N(ctx[3])}$ {ctx[2]}. ¿Qué porcentaje tiene un {ctx[0]} mayor que ese valor?",
                    f"${R(str(100 - p) + '\\%')}$")
        if d == "M":
            return (f"En {ctx[1]} hay ${N(N_)}$ personas y el percentil ${p}$ del {ctx[0]} es ${N(ctx[3])}$ {ctx[2]}. ¿Cuántas personas tienen un {ctx[0]} de a lo más ese valor?",
                    f"${p}\\%$ de ${N(N_)}$: ${R(N(p * N_ // 100))}$")
        q = r.choice([x for x in (10, 25, 50, 75, 90) if x < p] or [5])
        return (f"Un estudiante dice: «estoy en el percentil ${p}$, así que obtuve ${p}\\%$ de respuestas correctas». ¿Tiene razón? ¿Qué significa estar en el percentil ${p}$?",
                f"{R('No')}: significa que su resultado es mayor o igual que el de aproximadamente el ${p}\\%$ de los participantes, no el porcentaje de logro.")

    def en_tabla(d, r):
        xs = list(range(r.randint(0, 2), r.randint(0, 2) + 5))
        n = r.choice([19, 23, 27, 31, 35, 39]) if d != "A" else r.choice([20, 24, 30, 40])
        fs = frecs_total(r, len(xs), n)
        t = tabla_frec(xs, fs, "x_i", ("F",))
        datos_ = [x for x, f in zip(xs, fs) for _ in range(f)]
        if d == "B":
            v, _ = medida_pos(datos_, 2, 4, "Q_2")
            p = Q(n + 1, 2)
            return (f"La tabla muestra el número de hijos de ${n}$ familias. Calcula la mediana usando la frecuencia acumulada.\\\\{t}",
                    f"Posición $\\dfrac{{{n}+1}}{{2}}={N(p)}$: según $F_i$, $Me={R(N(v))}$")
        i = r.choice([1, 3])
        v, ex = medida_pos(datos_, i, 4, f"Q_{i}")
        if d == "M":
            return (f"La tabla muestra el número de hijos de ${n}$ familias. Calcula $Q_{i}$ usando la frecuencia acumulada.\\\\{t}", ex)
        p = r.choice([10, 20, 30, 70, 80, 90])
        v, ex = medida_pos(datos_, p, 100, f"P_{{{p}}}")
        return (f"La tabla muestra el número de hijos de ${n}$ familias. Calcula $P_{{{p}}}$ usando la frecuencia acumulada.\\\\{t}", ex)

    def leer_cajon(d, r):
        nom, lo, hi = r.choice(CTX_POS)
        paso = max(1, (hi - lo) // 5)
        paso = {1: 1, 2: 2, 3: 5, 4: 5, 5: 5, 6: 5, 7: 5, 8: 10}.get(paso, 10 if paso < 30 else 50)
        vals = sorted(r.sample(range(lo // paso, hi // paso + 1), 5))
        c = [v * paso for v in vals]
        g = cajon([c], lo // paso * paso - paso, (hi // paso + 1) * paso, paso, titulo=nom.split(" de ")[0].capitalize().replace("Los ", "").replace("Las ", "").capitalize())
        if d == "B":
            return (f"El diagrama de cajón resume {nom}. Lee el mínimo, el primer cuartil, la mediana, el tercer cuartil y el máximo.\\\\{fig(g)}",
                    f"Mín. ${R(c[0])}$, $Q_1={R(c[1])}$, $Me={R(c[2])}$, $Q_3={R(c[3])}$, máx. ${R(c[4])}$")
        if d == "M":
            return (f"El diagrama de cajón resume {nom}. Calcula el rango y el rango intercuartílico.\\\\{fig(g)}",
                    f"Rango ${c[4]}-{c[0]}={R(c[4] - c[0])}$; $RIC={c[3]}-{c[1]}={R(c[3] - c[1])}$")
        n = r.choice([40, 60, 80, 120, 200])
        return (f"El diagrama de cajón resume {nom} de ${n}$ personas. ¿Aproximadamente cuántas tienen un valor entre ${c[1]}$ y ${c[4]}$?\\\\{fig(g)}",
                f"Desde $Q_1$ hasta el máximo hay un $75\\%$: ${R(N(Q(3 * n, 4)))}$ personas")

    def construir_cajon(d, r):
        n = {"B": 7, "M": r.choice([9, 11]), "A": r.choice([10, 12])}[d]
        nom, lo, hi = r.choice(CTX_POS[:3])
        xs = [r.randint(lo, hi) for _ in range(n)]
        c = cinco(xs)
        paso = 5 if hi - lo <= 40 else 10
        g = cajon([c], (min(xs) // paso) * paso, (max(xs) // paso + 1) * paso, paso)
        return (f"Construye el diagrama de cajón de {nom}: {datos_txt(xs)}.",
                f"Mín. ${N(c[0])}$, $Q_1={N(c[1], 2)}$, $Me={N(c[2], 2)}$, $Q_3={N(c[3], 2)}$, máx. ${N(c[4])}$:\\\\{fig(g)}")

    def comparar(d, r):
        lo, hi, paso = 20, 80, 10
        while True:
            a = sorted(r.sample(range(lo // 5, hi // 5 + 1), 5))
            b = sorted(r.sample(range(lo // 5, hi // 5 + 1), 5))
            A, B = [5 * x for x in a], [5 * x for x in b]
            if A[2] != B[2] and (A[3] - A[1]) != (B[3] - B[1]):
                break
        g = cajon([A, B], lo - 5, hi + 5, paso, nombres=["7° A", "7° B"], titulo="Puntaje")
        if d == "B":
            return (f"Los diagramas comparan los puntajes de dos cursos en una prueba. ¿Qué curso tiene mayor mediana?\\\\{fig(g)}",
                    f"{R('7° A' if A[2] > B[2] else '7° B')} (${max(A[2], B[2])}$ contra ${min(A[2], B[2])}$)")
        if d == "M":
            ra, rb = A[3] - A[1], B[3] - B[1]
            return (f"Los diagramas comparan los puntajes de dos cursos. ¿Qué curso tiene puntajes más dispersos en su $50\\%$ central? Usa el rango intercuartílico.\\\\{fig(g)}",
                    f"$RIC_A={ra}$ y $RIC_B={rb}$: más disperso {R('7° A' if ra > rb else '7° B')}")
        return (f"Los diagramas comparan los puntajes de dos cursos. ¿En qué curso al menos la mitad de los estudiantes obtuvo ${max(A[2], B[2])}$ puntos o más? Justifica.\\\\{fig(g)}",
                f"En {R('7° A' if A[2] >= B[2] else '7° B')}: su mediana es ${max(A[2], B[2])}$.")

    def enganoso(d, r):
        if d == "B":
            a, b = r.randint(80, 95), r.randint(96, 110)
            base = r.choice([70, 75, 78])
            g = barras(["Tienda A", "Tienda B"], [a - base, b - base], "Ventas", vmax=b - base)
            return (f"Un gráfico muestra las ventas de dos tiendas, ${a}$ y ${b}$ unidades, con el eje vertical empezando en ${base}$. ¿Cuántas veces mayor parece la barra de B que la de A? ¿Cuántas veces mayor es en realidad?",
                    f"Parece $\\dfrac{{{b - base}}}{{{a - base}}}\\approx{R(N(Q(b - base, a - base), 2))}$ veces; en realidad $\\dfrac{{{b}}}{{{a}}}\\approx{R(N(Q(b, a), 2))}$ veces")
        if d == "M":
            k = r.choice([2, 3])
            return (f"En un pictograma, un saco de trigo representa la producción de un año. Para mostrar que la producción se multiplicó por ${k}$, se dibuja el saco con el ${'doble' if k == 2 else 'triple'}$ de alto y de ancho. ¿Por qué el dibujo engaña?",
                    f"El área se multiplica por ${k}^2={R(k * k)}$: el saco parece ${k * k}$ veces mayor, no ${k}$.")
        casos = [("Un gráfico circular muestra porcentajes que suman $112\\%$.", "las categorías se superponen o hay un error: un circular debe sumar $100\\%$"),
                 ("Un gráfico de líneas tiene los años $2010$, $2015$, $2016$ y $2017$ a la misma distancia.", "el eje horizontal no respeta la escala: el cambio de $2010$ a $2015$ parece de un año"),
                 ("Un gráfico de barras en 3D en perspectiva hace que la barra más cercana se vea más grande.", "la perspectiva altera el tamaño aparente de las barras"),
                 ("Un gráfico compara la delincuencia de dos comunas con cantidades totales, sin considerar que una tiene el triple de habitantes.", "debe compararse con tasas (por cada ${1.000}$ habitantes)")]
        c, e = r.choice(casos)
        return f"{c} ¿Qué problema tiene el gráfico?", R(e[0].upper() + e[1:]) + "."

    def elegir(d, r):
        casos = [("comparar las ventas de cinco productos", "de barras", "compara cantidades de categorías"),
                 ("mostrar qué parte del presupuesto se destina a cada ítem", "circular", "muestra partes de un todo"),
                 ("mostrar la evolución del precio del dólar durante un año", "de líneas", "muestra una tendencia en el tiempo"),
                 ("comparar la distribución de puntajes de tres cursos", "de cajón", "permite comparar mediana y dispersión de varios grupos"),
                 ("mostrar la distribución de estaturas de un colegio", "histograma", "la variable es continua"),
                 ("comparar el 50% central de los sueldos de dos empresas", "de cajón", "muestra los cuartiles")]
        c, g, why = r.choice(casos)
        if d == "B":
            return f"¿Qué gráfico usarías para {c}?", f"Gráfico {R(g)}: {why}."
        return (f"¿Qué ventaja y qué desventaja tiene usar un gráfico circular en vez de uno de barras para {c}?",
                f"Ventaja: " + R("muestra la parte de un total") + "; desventaja: " + R("es difícil comparar sectores parecidos") + ".")

    return dict(cuartil=cuartil, percentil=percentil_g, interpretar=interpretar, en_tabla=en_tabla, leer_cajon=leer_cajon,
                construir_cajon=construir_cajon, comparar=comparar, enganoso=enganoso, elegir=elegir)


def pos():
    COD = "8B-EST-POS"
    s = lambda k: f"{COD}-{k:02d}"  # noqa: E731
    K, F = nuevo(COD, "Medidas de posición y diagrama de cajón", "Medidas de posición (OA 15 y 16)",
                 "Cuartiles, quintiles, deciles y percentiles; diagrama de cajón; comparación de poblaciones y gráficos engañosos", "OA 15 y OA 16")
    G = gens_pos(F)
    v = set()
    sec(K, "Cuartiles", s(1), "practica", "Ordena los datos, calcula la posición $i\\cdot\\dfrac{n+1}{4}$ y ubica el valor (interpolando si la posición no es entera).",
        serie(G["cuartil"], "BBBBBMMMMMMAAA", 51, v))
    sec(K, "Percentiles, deciles y quintiles", s(2), "practica", "Usa la posición $i\\cdot\\dfrac{n+1}{k}$, con $k=5$, $10$ o $100$.",
        serie(G["percentil"], "BBBBMMMMMAA", 52, v) + serie(G["interpretar"], "BBMMA", 53, v))
    sec(K, "Posición en tablas de frecuencia", s(3), "practica", "Calcula la posición y búscala en la columna de frecuencia acumulada $F_i$.",
        serie(G["en_tabla"], "BBBBMMMMMAAA", 54, v))
    sec(K, "Diagrama de cajón", s(4), "representacion", "Lee o calcula los cinco valores: mínimo, $Q_1$, mediana, $Q_3$ y máximo.",
        serie(G["leer_cajon"], "BBBBMMMMAA", 55, v) + serie(G["construir_cajon"], "BMMA", 56, v), hab="Representar")
    sec(K, "Comparar poblaciones", s(5), "problema_rutinario", "Compara las medianas y los rangos intercuartílicos de los grupos.",
        serie(G["comparar"], "BBBBMMMMMAAA", 57, v), hab="Argumentar")
    L = serie(G["enganoso"], "BBBMMMAAA", 58, v) + serie(G["elegir"], "BBBMM", 59, v)
    L += [("A", "Una empresa muestra en un gráfico de líneas que sus ventas «se dispararon», pero el eje vertical va de $980$ a ${1.000}$. ¿Qué le dirías a un inversionista?",
           "Que el aumento real es " + R("muy pequeño") + " (menos de un $2\\%$); la escala lo exagera.")]
    sec(K, "Gráficos: elección y manipulaciones", s(6), "detecta_el_error", "Revisa la escala, el inicio de los ejes y las áreas antes de concluir.", L, hab="Argumentar")

    xs = [12, 15, 18, 20, 21, 25, 28, 30, 33]
    K.bloque(s(1), "Cuartiles",
             "Las \\textbf{medidas de posición} indican qué lugar ocupa un valor respecto del resto. Los \\textbf{cuartiles} dividen los datos ordenados en cuatro partes con igual cantidad de datos: $Q_1$ deja bajo él el $25\\%$, $Q_2$ (la mediana) el $50\\%$ y $Q_3$ el $75\\%$. Se ubican con la posición $i\\cdot\\frac{n+1}{4}$; si no es entera, se interpola entre los dos datos vecinos.",
             definicion="\\text{posición de }Q_i=i\\cdot\\dfrac{n+1}{4}",
             ejemplos=[(f"Datos {datos_txt(xs)} ($n=9$).", "Posición de $Q_1$: $\\dfrac{10}{4}=2{,}5$: entre $15$ y $18$: $Q_1=\\ro{16{,}5}$."),
                       ("Mismos datos: $Q_3$.", "Posición $7{,}5$: entre $28$ y $30$: $Q_3=\\ro{29}$.")],
             importante=["Antes de calcular cualquier medida de posición hay que \\textbf{ordenar} los datos."], n_ej=6, cols=1)
    K.bloque(s(2), "Percentiles, deciles y quintiles",
             "Los \\textbf{percentiles} dividen los datos en $100$ partes, los \\textbf{deciles} en $10$ y los \\textbf{quintiles} en $5$. El percentil $P_k$ deja bajo él el $k\\%$ de los datos. Se usan en la PAES, en las curvas de crecimiento y para los quintiles de ingreso.",
             definicion="\\text{posición}=i\\cdot\\dfrac{n+1}{k}\\qquad k=100\\ (P_i),\\ 10\\ (D_i),\\ 5\\ (\\text{quintil } i)",
             ejemplos=[("$P_{90}=720$ puntos en una prueba.", "El \\ro{$90\\%$} obtuvo $720$ o menos."),
                       ("$n=19$, $D_3$.", "Posición $3\\cdot\\dfrac{20}{10}=\\ro{6}$: el sexto dato.")],
             observacion=["$Q_1=P_{25}$, $Q_2=P_{50}=D_5$ y $Q_3=P_{75}$."], n_ej=6, cols=1)
    K.bloque(s(3), "Posición en tablas de frecuencia",
             "Si los datos están en una tabla, se calcula la posición y se busca en la columna de frecuencia absoluta acumulada $F_i$ el primer valor que la alcanza.",
             definicion="\\text{primer }F_i\\ \\ge\\ \\text{posición}",
             ejemplos=[("$n=23$, $F$: $3, 9, 17, 21, 23$ para $0$ a $4$ hijos; $Q_1$.", "Posición $6$: está en $F=9$: $Q_1=\\ro{1}$."),
                       ("Misma tabla: mediana.", "Posición $12$: en $F=17$: $Me=\\ro{2}$.")], n_ej=6, cols=1)
    K.bloque(s(4), "Diagrama de cajón",
             "El \\textbf{diagrama de cajón} (o de caja y bigotes) resume los datos con cinco valores: mínimo, $Q_1$, mediana, $Q_3$ y máximo. La caja contiene el $50\\%$ central y su largo es el \\textbf{rango intercuartílico}.",
             definicion="RIC=Q_3-Q_1",
             ejemplos=[("Cinco valores: $10$, $16{,}5$, $21$, $29$, $33$.", "$RIC=\\ro{12{,}5}$; rango $\\ro{23}$."),
                       ("¿Qué porcentaje está entre $Q_1$ y el máximo?", "El \\ro{$75\\%$}.")],
             ilustracion=F.fila([cajon([(10, 16.5, 21, 29, 33)], 10, 35, 5, titulo="Puntaje")]), n_ej=6, cols=1)
    K.bloque(s(5), "Comparar poblaciones",
             "Al poner los diagramas de cajón de dos grupos sobre un mismo eje se comparan sus medianas (cuál tiene valores más altos) y sus rangos intercuartílicos (cuál es más disperso).",
             definicion="\\text{mayor mediana: valores más altos}\\qquad\\text{mayor }RIC\\text{: más dispersión}",
             ejemplos=[("Medianas $55$ y $45$.", "El primer grupo tiene \\ro{puntajes más altos}."),
                       ("$RIC$ de $10$ y de $25$.", "El segundo es \\ro{más disperso}.")],
             ilustracion=F.fila([cajon([(25, 45, 55, 60, 75), (20, 30, 45, 55, 70)], 15, 80, 10, nombres=["A", "B"])]), n_ej=6, cols=1)
    K.bloque(s(6), "Gráficos: elección y manipulaciones",
             "Un mismo conjunto de datos puede mostrarse con distintos gráficos; cada uno tiene fortalezas y debilidades. Un gráfico puede \\textbf{engañar} si el eje no parte en $0$, si la escala no es uniforme, si se usan dibujos que crecen en área o volumen, o si se comparan totales en vez de proporciones.",
             recuadro={"titulo": "Recordemos", "contenido": "\\text{Revisa: inicio del eje, escala, áreas y totales}"},
             ejemplos=[("Ventas $90$ y $100$ con eje desde $80$.", "La barra B parece el \\ro{doble}; es solo $\\approx1{,}11$ veces."),
                       ("Dibujo con el doble de alto y de ancho.", "Su área es \\ro{$4$ veces} mayor.")],
             importante=["Antes de sacar conclusiones de un gráfico, lee la escala de los ejes."], n_ej=6, cols=1)

    K.sm(s(1), "B", "El segundo cuartil $Q_2$ es igual a:", "la mediana", [("la media", "confunde mediana con media"), ("la moda", "confunde con la moda"), ("el rango", "confunde con dispersión")], hab="Representar")
    K.sm(s(1), "M", "En los datos $12$, $15$, $18$, $20$, $21$, $25$, $28$, $30$ y $33$, el primer cuartil es:", "$16{,}5$",
         [("$15$", "redondea la posición hacia abajo"), ("$18$", "redondea la posición hacia arriba"), ("$2{,}5$", "da la posición y no el valor")])
    K.vf(s(1), "B", "El tercer cuartil deja bajo él el $75\\%$ de los datos.", True, "$Q_3=P_{75}$.")
    K.sm(s(2), "B", "Si un estudiante está en el percentil $80$ de una prueba, entonces:", "obtuvo un puntaje mayor o igual que el $80\\%$ de los participantes",
         [("respondió bien el $80\\%$ de las preguntas", "confunde percentil con porcentaje de logro"), ("está entre el $20\\%$ con menor puntaje", "invierte el sentido"), ("obtuvo $80$ puntos", "confunde percentil con puntaje")], hab="Argumentar")
    K.sm(s(2), "M", "En un conjunto de $19$ datos ordenados, el decil $D_3$ ocupa la posición:", "$6$",
         [("$3$", "usa el número del decil"), ("$5{,}7$", "usa $n$ en vez de $n+1$"), ("$30$", "usa el porcentaje")])
    K.vf(s(2), "M", "El quintil $1$ es igual al percentil $20$.", True, "Los quintiles dividen en partes de $20\\%$.")
    K.sm(s(3), "M", "Con $n=23$ y frecuencias acumuladas $3$, $9$, $17$, $21$ y $23$ para $0$, $1$, $2$, $3$ y $4$ hijos, la mediana es:", "$2$",
         [("$12$", "da la posición"), ("$17$", "da la frecuencia acumulada"), ("$1$", "elige el intervalo anterior")])
    K.sm(s(4), "B", "En un diagrama de cajón, la caja representa:", "el $50\\%$ central de los datos",
         [("todos los datos", "confunde caja con bigotes"), ("el $25\\%$ de los datos", "toma solo una mitad de la caja"), ("los datos atípicos", "confunde con los puntos aislados")], hab="Representar")
    K.sm(s(4), "M", "Un diagrama de cajón tiene mínimo $10$, $Q_1=16$, mediana $21$, $Q_3=29$ y máximo $33$. El rango intercuartílico es:", "$13$",
         [("$23$", "calcula el rango"), ("$8$", "resta $Q_3$ y la mediana"), ("$5$", "resta la mediana y $Q_1$")])
    K.vf(s(4), "A", "En un diagrama de cajón, entre $Q_1$ y la mediana siempre hay la misma distancia que entre la mediana y $Q_3$.", False, "Tienen la misma cantidad de datos, no la misma longitud.")
    K.sm(s(5), "M", "Dos cursos tienen medianas $55$ y $45$ y rangos intercuartílicos $10$ y $25$. ¿Qué se puede afirmar?", "El primero tiene puntajes más altos y más concentrados",
         [("El segundo tiene puntajes más altos", "compara al revés"), ("Ambos tienen la misma dispersión", "no compara los $RIC$"), ("El primero es más disperso", "confunde mayor mediana con mayor dispersión")], hab="Argumentar")
    K.vf(s(5), "M", "Si un curso tiene mayor mediana que otro, todos sus estudiantes tienen más puntaje.", False, "La mediana compara el centro, no a cada estudiante.")
    K.sm(s(6), "A", "Ventas de $90$ y $100$ unidades se grafican con el eje vertical desde $80$. ¿Cuántas veces mayor parece la barra mayor?", "$2$ veces",
         [("$1{,}11$ veces", "da la razón real"), ("$10$ veces", "usa la diferencia"), ("$1{,}25$ veces", "divide $100$ por $80$")], hab="Argumentar")
    K.sm(s(6), "M", "Si en un pictograma un dibujo se agranda al doble de alto y de ancho, su área aumenta:", "$4$ veces",
         [("$2$ veces", "solo considera el alto"), ("$8$ veces", "piensa en volumen"), ("$6$ veces", "suma los factores")])
    K.vf(s(6), "B", "Un gráfico circular cuyos porcentajes suman $110\\%$ está mal construido.", True, "Los sectores deben sumar $100\\%$.")
    K.tp(s(2), "B", "Relaciona cada medida con su equivalente.", [("$Q_1$", "$P_{25}$"), ("$Q_2$", "$P_{50}$"), ("$Q_3$", "$P_{75}$"), ("$D_1$", "$P_{10}$")], ["$P_{100}$"])
    K.tp(s(4), "M", "Relaciona cada parte del diagrama de cajón con lo que indica.",
         [("extremo izquierdo", "mínimo"), ("línea dentro de la caja", "mediana"), ("largo de la caja", "rango intercuartílico"), ("extremo derecho", "máximo")], ["media"])
    ficha = {"numero": 1, "titulo": "Medidas de posición y diagrama de cajón",
             "oa": {"numero": "15 y 16", "texto": "Mostrar que comprenden las medidas de posición, percentiles y cuartiles: identificando la población que está sobre o bajo el percentil; representándolas con diagramas, incluyendo el diagrama de cajón, de manera manual y/o con software educativo; utilizándolas para comparar poblaciones. Evaluar la forma en que los datos están presentados: comparando la información de los mismos datos representada en distintos tipos de gráficos para determinar fortalezas y debilidades de cada uno; justificando la elección del gráfico para una determinada situación y su correspondiente conjunto de datos; detectando manipulaciones de gráficos para representar datos."},
             "objetivo": "Calcular e interpretar cuartiles y percentiles, representarlos en diagramas de cajón para comparar poblaciones y evaluar críticamente la forma en que se presentan los datos.",
             "indicadores": ["Calculan cuartiles con la posición $i\\cdot\\frac{n+1}{4}$.", "Calculan percentiles, deciles y quintiles e interpretan su significado.",
                             "Calculan medidas de posición desde tablas de frecuencia.", "Construyen y leen diagramas de cajón.",
                             "Comparan poblaciones con medianas y rangos intercuartílicos.", "Detectan manipulaciones en gráficos y justifican la elección de un gráfico."],
             "definicion": "Las medidas de posición dividen los datos ordenados en partes con igual cantidad de datos.",
             "ejemplo": "Si $Q_3=29$, el $75\\%$ de los datos es menor o igual que $29$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()


def amp_pos():
    F = reg("8B-EST-POS")
    G = gens_pos(F)
    return [
        S("01", "Calcular cuartiles", "practica", "Ubica la posición y, si no es entera, interpola.", G["cuartil"]),
        S("02", "Calcular percentiles", "practica", "Ubica la posición $i\\cdot\\frac{n+1}{k}$.", G["percentil"]),
        S("02", "Interpretar percentiles", "problema_rutinario", "El percentil $k$ deja bajo él el $k\\%$ de los datos.", G["interpretar"]),
        S("03", "Medidas de posición en tablas", "practica", "Busca la posición en la frecuencia acumulada.", G["en_tabla"]),
        S("04", "Leer diagramas de cajón", "representacion", "Identifica los cinco valores en el diagrama.", G["leer_cajon"]),
        S("04", "Construir diagramas de cajón", "representacion", "Calcula los cinco valores y dibújalos sobre una recta.", G["construir_cajon"]),
        S("05", "Comparar con diagramas de cajón", "problema_rutinario", "Compara medianas y rangos intercuartílicos.", G["comparar"]),
        S("06", "Detectar gráficos engañosos", "detecta_el_error", "Revisa ejes, escalas y áreas.", G["enganoso"]),
        S("06", "Elegir el gráfico", "problema_rutinario", "Justifica la elección del gráfico según los datos.", G["elegir"], difs="BM"),
    ]


# ====================================================================================== 8B-EST-COMB
ROPA = [("poleras", "pantalones"), ("blusas", "faldas"), ("chaquetas", "bufandas"), ("polerones", "jeans")]
MENU = [("entradas", "platos de fondo", "postres"), ("bebidas", "sándwiches", "postres"), ("sabores de helado", "tipos de cono", "salsas")]


def gens_comb(F):
    fig = lambda t: figm(F, t)  # noqa: E731

    def listas(d, r):
        if d == "B":
            a, b = r.randint(2, 4), r.randint(2, 4)
            x, y = r.choice(ROPA)
            return (f"Sofía tiene ${a}$ {x} y ${b}$ {y}. ¿Cuántas tenidas distintas puede formar con una prenda de cada tipo? Haz una tabla.",
                    f"Tabla de ${a}\\times{b}$: ${R(a * b)}$ tenidas")
        if d == "M":
            dig = sorted(r.sample(range(1, 10), 3))
            todos = [f"{a}{b}" for a in dig for b in dig if a != b]
            return (f"Con las cifras {', '.join(f'${x}$' for x in dig)}, sin repetir, escribe todos los números de dos cifras que se pueden formar.",
                    f"{', '.join('$' + t + '$' for t in todos)}: ${R(len(todos))}$ números")
        dig = sorted(r.sample(range(0, 10), 3))
        if 0 not in dig:
            dig[0] = 0
        todos = [f"{a}{b}" for a in dig for b in dig if a != b and a != 0]
        return (f"Con las cifras {', '.join(f'${x}$' for x in dig)}, sin repetir, ¿cuántos números de dos cifras se pueden formar? Ojo: un número no empieza con $0$.",
                f"{', '.join('$' + t + '$' for t in todos)}: ${R(len(todos))}$")

    def arbol_g(d, r):
        if d == "B":
            a, b = r.randint(2, 3), r.randint(2, 3)
            x, y = r.choice(ROPA)
            A = [x[0].upper() + str(i + 1) for i in range(a)]
            B = [y[0].upper() + str(j + 1) for j in range(b)]
            g = arbol([[(f"${t}$", "") for t in A], [(f"${t}$", "") for t in B]], finales=[f"${p}{q}$" for p in A for q in B])
            return (f"Con ${a}$ {x} y ${b}$ {y}, el diagrama de árbol muestra todas las tenidas. ¿Cuántas son?\\\\{fig(g)}",
                    f"${a}\\cdot{b}={R(a * b)}$ tenidas")
        if d == "M":
            m = r.choice(MENU)
            a, b, c = r.randint(2, 3), r.randint(2, 3), 2
            return (f"Un menú ofrece ${a}$ {m[0]}, ${b}$ {m[1]} y ${c}$ {m[2]}. Dibuja el diagrama de árbol y cuenta los menús distintos con uno de cada tipo.",
                    f"El árbol tiene tres niveles: ${a}\\cdot{b}\\cdot{c}={R(a * b * c)}$ menús")
        n = r.choice([3, 4])
        g = arbol([[("$C$", ""), ("$S$", "")]] * n if n == 3 else [[("$C$", ""), ("$S$", "")]] * 3)
        k = 3
        ev, c = r.choice([("exactamente dos caras", 3), ("al menos una cara", 7), ("tres sellos", 1), ("más caras que sellos", 4)])
        return (f"Se lanza una moneda tres veces. Con el diagrama de árbol, ¿cuántos resultados hay en total y cuántos tienen {ev}?\\\\{fig(g)}",
                f"Total $2^3={R(8)}$; con {ev}: ${R(c)}$")

    def multiplicativo(d, r):
        if d == "B":
            c = r.choice([("Una clave de bicicleta tiene {n} ruedas con los dígitos del $0$ al $9$. ¿Cuántas claves distintas hay?", lambda n: 10 ** n, lambda n: f"10^{n}", r.choice([3, 4])),
                          ("Se lanzan {n} dados. ¿Cuántos resultados posibles hay?", lambda n: 6 ** n, lambda n: f"6^{n}", r.choice([2, 3])),
                          ("Se lanzan {n} monedas. ¿Cuántos resultados posibles hay?", lambda n: 2 ** n, lambda n: f"2^{n}", r.choice([3, 4, 5]))])
            t, f, e, n = c
            return t.replace("{n}", f"${n}$"), f"${e(n)}={R(N(f(n)))}$"
        if d == "M":
            c = r.choice(["patente", "contraseña", "código"])
            if c == "patente":
                return ("Una patente antigua tenía dos letras (de $26$) seguidas de cuatro dígitos. ¿Cuántas patentes distintas se podían formar?",
                        f"$26\\cdot26\\cdot10^4={R(N(26 * 26 * 10 ** 4))}$")
            if c == "contraseña":
                k = r.choice([3, 4])
                return (f"Una contraseña tiene ${k}$ letras minúsculas (de $27$, con la ñ) y luego un dígito. ¿Cuántas contraseñas hay?",
                        f"$27^{k}\\cdot10={R(N(27 ** k * 10))}$")
            n = r.choice([5, 6, 7])
            k = r.choice([2, 3])
            p = math.perm(n, k)
            return (f"En un curso de ${n * 5}$ estudiantes se elige presidente, secretario{' y tesorero' if k == 3 else ''}. ¿De cuántas maneras se puede elegir?",
                    "$" + "\\cdot".join(str(n * 5 - i) for i in range(k)) + f"={R(N(math.perm(n * 5, k)))}$")
        n = r.choice([3, 4])
        dig = r.choice([4, 5, 6])
        return (f"¿Cuántos números de ${n}$ cifras distintas se pueden formar con las cifras del $1$ al ${dig + 2}$? ¿Cuántos de ellos son pares?",
                f"Total: $" + "\\cdot".join(str(dig + 2 - i) for i in range(n)) + f"={R(N(math.perm(dig + 2, n)))}$. Pares: ${(dig + 2) // 2}$ opciones para la última y " +
                "$" + "\\cdot".join(str(dig + 1 - i) for i in range(n - 1)) + f"$ para las otras: ${R(N((dig + 2) // 2 * math.perm(dig + 1, n - 1)))}$")

    def aditivo(d, r):
        if d == "B":
            a, b = r.randint(3, 9), r.randint(3, 9)
            return (f"Para ir de Temuco a Santiago se puede viajar en ${a}$ buses distintos o en ${b}$ vuelos. ¿Cuántas opciones hay en total?",
                    f"Se usa uno u otro: ${a}+{b}={R(a + b)}$")
        if d == "M":
            a, b, c = r.randint(2, 6), r.randint(2, 6), r.randint(2, 5)
            return (f"Una librería tiene ${a}$ novelas, ${b}$ cómics y ${c}$ libros de poesía. Se regala uno. ¿De cuántas formas? ¿Y si se regalan una novela y un cómic?",
                    f"Uno: ${a}+{b}+{c}={R(a + b + c)}$; novela y cómic: ${a}\\cdot{b}={R(a * b)}$")
        a, b, c = r.randint(2, 4), r.randint(2, 5), r.randint(2, 4)
        return (f"De la casa al colegio hay ${a}$ caminos directos, o se puede pasar por la plaza: ${b}$ caminos de la casa a la plaza y ${c}$ de la plaza al colegio. ¿Cuántos caminos hay en total?",
                f"${a}+{b}\\cdot{c}={R(a + b * c)}$")

    def prob_comp(d, r):
        if d == "B":
            k = r.choice([1, 2, 3])
            ev = {1: ("cara y un $6$", 1), 2: ("cara y un número par", 3), 3: ("sello y un número mayor que $4$", 2)}[k]
            return (f"Se lanzan una moneda y un dado. ¿Cuál es la probabilidad de obtener {ev[0]}?",
                    f"Casos posibles $2\\cdot6=12$; favorables ${ev[1]}$: $P={R(FR(Q(ev[1], 12)))}$")
        if d == "M":
            n = r.choice([3, 4])
            return (f"Una clave de ${n}$ dígitos (del $0$ al $9$) se elige al azar. ¿Cuál es la probabilidad de que todos sus dígitos sean pares?",
                    f"$\\dfrac{{5^{n}}}{{10^{n}}}={R(FR(Q(5 ** n, 10 ** n)))}$")
        a, b = r.randint(2, 4), r.randint(2, 4)
        return (f"Javiera elige al azar una de ${a}$ poleras (una es roja) y uno de ${b}$ pantalones (uno es negro). ¿Cuál es la probabilidad de que elija la polera roja con el pantalón negro?",
                f"$\\dfrac{{1}}{{{a}\\cdot{b}}}={R(FR(Q(1, a * b)))}$")

    def problemas(d, r):
        if d == "B":
            n = r.choice([3, 4, 5])
            return (f"¿De cuántas formas se pueden ordenar ${n}$ libros distintos en una repisa?", "$" + "\\cdot".join(str(n - i) for i in range(n)) + f"={R(math.factorial(n))}$")
        if d == "M":
            n = r.choice([4, 5, 6])
            return (f"En una carrera participan ${n}$ atletas. ¿De cuántas formas pueden quedar el primer, segundo y tercer lugar?",
                    f"${n}\\cdot{n - 1}\\cdot{n - 2}={R(n * (n - 1) * (n - 2))}$")
        k = r.choice([3, 4])
        return (f"¿Cuántos números de ${k}$ cifras (la primera no puede ser $0$) tienen todas sus cifras distintas?",
                "$9\\cdot" + "\\cdot".join(str(9 - i) for i in range(k - 1)) + f"={R(N(9 * math.perm(9, k - 1)))}$")

    def codigos(d, r):
        L_, D_ = r.choice([(2, 3), (3, 2), (1, 4), (2, 4), (3, 3)])
        letras = r.choice([("vocales", 5), ("consonantes de la palabra MUNDIAL", 4), ("letras de la A a la H", 8), ("letras mayúsculas", 26)])
        if d == "B":
            return (f"Un código tiene ${L_}$ {letras[0]} (pueden repetirse) seguidas de ${D_}$ dígitos. ¿Cuántos códigos distintos hay?",
                    f"${letras[1]}^{L_}\\cdot10^{D_}={R(N(letras[1] ** L_ * 10 ** D_))}$")
        if d == "M":
            if letras[1] < L_:
                return None
            return (f"Un código tiene ${L_}$ {letras[0]} distintas seguidas de ${D_}$ dígitos distintos. ¿Cuántos códigos hay?",
                    "$" + "\\cdot".join(str(letras[1] - i) for i in range(L_)) + "\\cdot" + "\\cdot".join(str(10 - i) for i in range(D_)) +
                    f"={R(N(math.perm(letras[1], L_) * math.perm(10, D_)))}$")
        k = r.choice([8, 9])
        return (f"Los números de celular en Chile tienen $9$ dígitos y empiezan con $9$. ¿Cuántos números distintos hay? ¿Y si además el segundo dígito no puede ser $0$?",
                f"$10^8={R(N(10 ** 8))}$; con la restricción: $9\\cdot10^7={R(N(9 * 10 ** 7))}$")

    def filas(d, r):
        n = r.randint(3, 6) if d == "B" else r.randint(4, 7)
        nombres = ["Ana", "Benja", "Carla", "Diego", "Emilia", "Felipe", "Gabriela"][:n]
        if d == "B":
            return (f"¿De cuántas formas se pueden sentar ${n}$ amigos en una fila de ${n}$ asientos?", "$" + "\\cdot".join(str(n - i) for i in range(n)) + f"={R(math.factorial(n))}$")
        if d == "M":
            return (f"{', '.join(nombres[:-1])} y {nombres[-1]} se ordenan en una fila. ¿De cuántas formas, si {nombres[0]} debe quedar primera?",
                    f"Quedan ${n - 1}$ personas: ${n - 1}!={R(math.factorial(n - 1))}$")
        return (f"{', '.join(nombres[:-1])} y {nombres[-1]} se ordenan en una fila. ¿De cuántas formas, si {nombres[0]} y {nombres[1]} deben quedar juntos?",
                f"Se consideran un bloque: ${n - 1}!\\cdot2={R(math.factorial(n - 1) * 2)}$")

    def dos_dados(d, r):
        c = {"B": [("la suma sea $10$", lambda a, b: a + b == 10), ("ambos sean $6$", lambda a, b: a == b == 6), ("la suma sea $4$", lambda a, b: a + b == 4)],
             "M": [("la suma sea mayor que $9$", lambda a, b: a + b > 9), ("salgan números iguales", lambda a, b: a == b), ("el producto sea $12$", lambda a, b: a * b == 12)],
             "A": [("la suma sea un número primo", lambda a, b: a + b in (2, 3, 5, 7, 11)), ("el producto sea impar", lambda a, b: a * b % 2 == 1),
                   ("al menos uno sea mayor que $4$", lambda a, b: a > 4 or b > 4), ("la diferencia sea al menos $3$", lambda a, b: abs(a - b) >= 3)]}[d]
        ev, f = r.choice(c)
        k = sum(f(a, b) for a in range(1, 7) for b in range(1, 7))
        return f"Se lanzan dos dados. Usa el principio multiplicativo para contar los casos y calcula la probabilidad de que {ev}.", f"$6\\cdot6=36$ casos; favorables ${k}$: $P={R(FR(Q(k, 36)))}$"

    return dict(listas=listas, arbol=arbol_g, multiplicativo=multiplicativo, aditivo=aditivo, prob_comp=prob_comp, problemas=problemas,
                codigos=codigos, filas=filas, dos_dados=dos_dados)


def comb():
    COD = "8B-EST-COMB"
    s = lambda k: f"{COD}-{k:02d}"  # noqa: E731
    K, F = nuevo(COD, "Principio multiplicativo", "Principio multiplicativo (OA 17)",
                 "Conteo con listas, tablas y árboles; principios multiplicativo y aditivo; probabilidad de eventos compuestos", "OA 17")
    G = gens_comb(F)
    v = set()
    L = serie(G["listas"], "BBBBBMMMMMAAA", 61, v)
    sec(K, "Conteo con listas y tablas", s(1), "representacion", "Escribe todas las posibilidades de forma ordenada, sin repetir ni olvidar ninguna.", L, hab="Representar")
    L = serie(G["arbol"], "BBBBBMMMMMAAA", 62, v)
    sec(K, "Diagramas de árbol", s(2), "representacion", "Dibuja una rama por cada opción en cada etapa y cuenta los extremos.", L, hab="Representar")
    L = serie(G["multiplicativo"], "BBBBBMMMMMMAAA", 63, v)
    L += [("M", "¿Por qué el principio multiplicativo multiplica y no suma las opciones?", "Porque " + R("cada opción de la primera etapa se combina con todas las de la segunda") + ".")]
    L += serie(G["codigos"], "BBMMA", 67, v)
    sec(K, "Principio multiplicativo", s(3), "practica", "Multiplica la cantidad de opciones de cada etapa.", L)
    L = serie(G["aditivo"], "BBBBBMMMMMAAA", 64, v)
    sec(K, "Principio aditivo", s(4), "practica", "Si se elige una opción «u» otra, se suman; si se eligen ambas, se multiplican.", L)
    L = serie(G["prob_comp"], "BBBBBMMMMMAAA", 65, v)
    L += serie(G["dos_dados"], "BBMMA", 68, v)
    sec(K, "Probabilidad de eventos compuestos", s(5), "practica", "Cuenta los casos posibles con el principio multiplicativo y aplica la regla de Laplace.", L)
    L = serie(G["problemas"], "BBBBMMMMAAA", 66, v) + serie(G["filas"], "BBMMA", 69, v)
    L += [("A", "Un restaurante dice que ofrece «más de $100$ menús distintos» con $4$ entradas, $5$ fondos y $4$ postres. ¿Es cierto?", "$4\\cdot5\\cdot4=80$: " + R("no es cierto") + "."),
          ("A", "¿Cuántas banderas de tres franjas verticales se pueden hacer con $5$ colores si dos franjas vecinas no pueden ser del mismo color?", "$5\\cdot4\\cdot4=" + R(80) + "$")]
    sec(K, "Problemas de conteo", s(6), "problema_rutinario", "Identifica las etapas y cuántas opciones tiene cada una.", L, hab="Modelar")

    K.bloque(s(1), "Conteo con listas y tablas",
             "Para contar las formas en que puede ocurrir algo, se pueden escribir todas las posibilidades de manera \\textbf{ordenada}. Una tabla de doble entrada sirve cuando hay dos etapas: filas para una y columnas para la otra.",
             definicion="\\text{tabla de }m\\times n\\Rightarrow m\\cdot n\\text{ casillas}",
             ejemplos=[("$3$ poleras y $2$ pantalones.", "Tabla de $3\\times2$: \\ro{$6$ tenidas}."),
                       ("Cifras $1$, $2$, $3$ sin repetir, dos cifras.", "$12,13,21,23,31,32$: \\ro{$6$}.")], n_ej=6, cols=1)
    K.bloque(s(2), "Diagramas de árbol",
             "Un \\textbf{diagrama de árbol} representa un experimento por etapas: de cada opción salen ramas con las opciones de la etapa siguiente. Cada camino de la raíz a un extremo es un resultado.",
             definicion="\\text{resultados}=\\text{cantidad de extremos del árbol}",
             ejemplos=[("Tres lanzamientos de una moneda.", "$2\\cdot2\\cdot2=\\ro{8}$ resultados."),
                       ("$2$ entradas, $3$ fondos.", "\\ro{$6$} caminos.")],
             ilustracion=F.fila([arbol([[("$P_1$", ""), ("$P_2$", "")], [("$J_1$", ""), ("$J_2$", ""), ("$J_3$", "")]],
                                       finales=["$P_1J_1$", "$P_1J_2$", "$P_1J_3$", "$P_2J_1$", "$P_2J_2$", "$P_2J_3$"])]), n_ej=6, cols=1)
    K.bloque(s(3), "Principio multiplicativo",
             "Si una tarea se hace en etapas, con $n_1$ opciones en la primera, $n_2$ en la segunda, etc., y las opciones de una etapa no dependen de las otras en cantidad, el total de formas es el producto.",
             definicion="\\text{total}=n_1\\cdot n_2\\cdot\\ldots\\cdot n_k",
             ejemplos=[("Clave de $4$ dígitos.", "$10^4=\\ro{10{.}000}$."),
                       ("Presidente y secretario entre $30$.", "$30\\cdot29=\\ro{870}$.")],
             importante=["Si no se pueden repetir elementos, cada etapa tiene una opción menos que la anterior."], n_ej=6, cols=1)
    K.bloque(s(4), "Principio aditivo",
             "Si una tarea se puede hacer de una forma \\textbf{o} de otra, y no se pueden hacer ambas a la vez, el total de formas es la suma.",
             definicion="\\text{«o»}\\Rightarrow+\\qquad\\text{«y»}\\Rightarrow\\cdot",
             ejemplos=[("$5$ buses o $3$ vuelos.", "$5+3=\\ro{8}$ opciones."),
                       ("$2$ caminos directos o $3\\cdot2$ pasando por la plaza.", "$2+6=\\ro{8}$.")], n_ej=6, cols=1)
    K.bloque(s(5), "Probabilidad de eventos compuestos",
             "Con el principio multiplicativo se cuentan los casos posibles de un experimento compuesto (moneda y dado, varios dígitos) y luego se aplica la regla de Laplace.",
             definicion="P(A)=\\dfrac{\\text{casos favorables}}{n_1\\cdot n_2\\cdot\\ldots}",
             ejemplos=[("Moneda y dado: cara y par.", "$\\dfrac{3}{12}=\\ro{\\dfrac14}$."),
                       ("Clave de $3$ dígitos, todos pares.", "$\\dfrac{125}{1000}=\\ro{\\dfrac18}$.")], n_ej=6, cols=1)
    K.bloque(s(6), "Problemas de conteo",
             "Para resolver un problema de conteo: identifica las etapas, decide si las opciones se suman (una u otra) o se multiplican (una y otra), y revisa si se pueden repetir elementos o si hay restricciones (como que un número no empiece con $0$).",
             definicion="\\text{etapas}\\to\\text{opciones por etapa}\\to\\text{producto}",
             ejemplos=[("Podio con $6$ atletas.", "$6\\cdot5\\cdot4=\\ro{120}$."),
                       ("Números de $3$ cifras distintas.", "$9\\cdot9\\cdot8=\\ro{648}$.")],
             observacion=["Conviene empezar por la etapa con más restricciones (la primera cifra, la última si debe ser par)."], n_ej=6, cols=1)

    K.sm(s(1), "B", "Con $3$ poleras y $4$ pantalones, ¿cuántas tenidas distintas se forman?", "$12$", [("$7$", "suma en vez de multiplicar"), ("$3$", "cuenta solo las poleras"), ("$34$", "junta los números")], hab="Resolver problemas")
    K.sm(s(2), "B", "Al lanzar una moneda tres veces, el diagrama de árbol tiene:", "$8$ resultados", [("$6$ resultados", "multiplica $2\\cdot3$"), ("$3$ resultados", "cuenta los lanzamientos"), ("$4$ resultados", "cuenta dos lanzamientos")], hab="Representar")
    K.vf(s(2), "M", "Un diagrama de árbol de tres etapas con $2$, $3$ y $2$ opciones tiene $7$ extremos.", False, "Tiene $2\\cdot3\\cdot2=12$ extremos.")
    K.sm(s(3), "M", "¿Cuántas claves de $4$ dígitos (del $0$ al $9$) existen?", "$10.000$", [("$40$", "multiplica $10\\cdot4$"), ("$5.040$", "no permite repetir"), ("$9.999$", "cuenta desde $1$")])
    K.sm(s(3), "M", "En un curso de $30$ estudiantes se elige presidente y secretario. ¿De cuántas formas?", "$870$", [("$900$", "permite repetir la persona"), ("$59$", "suma"), ("$435$", "no considera el orden")])
    K.vf(s(3), "B", "Si se lanzan dos dados, hay $36$ resultados posibles.", True, "$6\\cdot6=36$.")
    K.sm(s(4), "M", "Se puede viajar en $5$ buses o en $3$ vuelos. ¿Cuántas opciones hay?", "$8$", [("$15$", "multiplica en vez de sumar"), ("$2$", "resta"), ("$53$", "junta los números")])
    K.vf(s(4), "M", "Si se elige una novela y un cómic entre $4$ novelas y $3$ cómics, hay $7$ formas.", False, "Se eligen ambos: $4\\cdot3=12$.")
    K.sm(s(5), "M", "Se lanzan una moneda y un dado. La probabilidad de obtener cara y un número par es:", "$\\dfrac14$",
         [("$\\dfrac12$", "considera solo el dado"), ("$\\dfrac38$", "suma los casos"), ("$\\dfrac{3}{8}$ de los resultados", "cuenta $8$ resultados")])
    K.sm(s(5), "A", "Una clave de $3$ dígitos se elige al azar. La probabilidad de que todos sean pares es:", "$\\dfrac18$",
         [("$\\dfrac12$", "considera un solo dígito"), ("$\\dfrac32$", "suma probabilidades"), ("$\\dfrac{3}{10}$", "multiplica $3$ por $\\frac{1}{10}$")])
    K.sm(s(6), "M", "¿De cuántas formas pueden quedar los tres primeros lugares en una carrera de $6$ atletas?", "$120$", [("$18$", "multiplica $6\\cdot3$"), ("$216$", "permite repetir"), ("$20$", "no considera el orden")], hab="Modelar")
    K.sm(s(6), "A", "¿Cuántos números de $3$ cifras tienen todas sus cifras distintas?", "$648$", [("$720$", "permite el $0$ al inicio"), ("$900$", "permite repetir"), ("$504$", "excluye el $0$ de todas las cifras")], hab="Modelar")
    K.vf(s(6), "A", "Hay más formas de ordenar $5$ libros en una repisa que de elegir una clave de $2$ dígitos.", True, "$5!=120$ y $10^2=100$.")
    K.vf(s(1), "B", "Con las cifras $1$, $2$ y $3$ sin repetir se forman $6$ números de dos cifras.", True, "$12,13,21,23,31,32$.")
    K.tp(s(3), "B", "Relaciona cada situación con su cantidad de resultados.", [("dos dados", "$36$"), ("tres monedas", "$8$"), ("clave de $3$ dígitos", "$1{.}000$"), ("moneda y dado", "$12$")], ["$9$"])
    K.tp(s(4), "M", "Relaciona cada situación con la operación que la resuelve.",
         [("bus o avión", "suma"), ("polera y pantalón", "multiplicación"), ("$3$ lanzamientos de moneda", "potencia de $2$")], ["resta"])
    ficha = {"numero": 2, "titulo": "Principio multiplicativo",
             "oa": {"numero": "17", "texto": "Explicar el principio combinatorio multiplicativo: a partir de situaciones concretas; representándolo con tablas y árboles regulares, de manera manual y/o con software educativo; utilizándolo para calcular la probabilidad de un evento compuesto."},
             "objetivo": "Contar posibilidades con listas, tablas, árboles y los principios multiplicativo y aditivo, y usarlas para calcular probabilidades de eventos compuestos.",
             "indicadores": ["Cuentan posibilidades con listas y tablas.", "Representan experimentos por etapas con diagramas de árbol.",
                             "Aplican el principio multiplicativo.", "Distinguen el principio aditivo del multiplicativo.",
                             "Calculan probabilidades de eventos compuestos.", "Resuelven problemas de conteo con restricciones."],
             "definicion": "Si una tarea tiene etapas con $n_1, n_2, \\ldots, n_k$ opciones, hay $n_1\\cdot n_2\\cdot\\ldots\\cdot n_k$ formas de hacerla.",
             "ejemplo": "Con $3$ poleras, $2$ pantalones y $2$ pares de zapatillas hay $3\\cdot2\\cdot2=12$ tenidas.", "figuras": []}
    K.escribir(ficha)
    F.escribir()


def amp_comb():
    F = reg("8B-EST-COMB")
    G = gens_comb(F)
    return [
        S("01", "Contar con listas y tablas", "representacion", "Escribe todas las posibilidades en orden.", G["listas"]),
        S("02", "Contar con árboles", "representacion", "Cuenta los extremos del árbol.", G["arbol"]),
        S("03", "Aplicar el principio multiplicativo", "practica", "Multiplica las opciones de cada etapa.", G["multiplicativo"]),
        S("04", "Sumar o multiplicar", "practica", "Decide si las opciones se suman («o») o se multiplican («y»).", G["aditivo"]),
        S("05", "Probabilidades con conteo", "practica", "Cuenta los casos posibles con el principio multiplicativo.", G["prob_comp"]),
        S("06", "Ordenar y elegir", "problema_rutinario", "Identifica las etapas y si se pueden repetir elementos.", G["problemas"]),
        S("03", "Códigos y claves", "practica", "Multiplica las opciones de cada posición del código.", G["codigos"]),
        S("06", "Filas con condiciones", "problema_rutinario", "Atiende primero a la condición y luego ordena el resto.", G["filas"]),
        S("05", "Probabilidad con dos dados", "practica", "Hay $6\\cdot6=36$ casos igualmente probables.", G["dos_dados"]),
    ]


SPECS = {"8B-EST-POS": amp_pos, "8B-EST-COMB": amp_comb}

if __name__ == "__main__":
    pos()
    comb()
