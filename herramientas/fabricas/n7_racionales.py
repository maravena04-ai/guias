"""7.º básico · Fracciones y decimales positivos (línea racionales) · ficha + banco, estándar v2."""
from fractions import Fraction as Q
from mp import F, M, D, P, C, fr, dec, mixto, num, modelo_area
from doc import Banco, calc
from ficha import Ficha

NIVEL = r"7.\textsuperscript{o} básico"
OA_TXT = (r"Explicar la multiplicación y la división de fracciones positivas:\begin{itemize}"
          r"\item utilizando representaciones concretas, pictóricas y simbólicas;"
          r"\item relacionándolas con la multiplicación y la división de números decimales.\end{itemize}")


def cmp_(x, y):
    return "<" if x < y else (">" if x > y else "=")


def D2(t):
    return D(t)


# ============================================================== BANCO
b = Banco(NIVEL, "Fracciones y decimales positivos", "Fracciones y decimales",
          "Representación, equivalencia, orden, operatoria y problemas con fracciones y decimales positivos", "OA 2 y OA 3")

# 1 ------------------------------------------------------------------
it = []
for n, k in [(8, 3), (6, 5), (5, 2), (12, 7)]:
    it.append((rf"¿Qué fracción del círculo está pintada? \ \fcirc{{{n}}}{{{k}}}", rf"$\dfrac{{{k}}}{{{n}}}$"))
for n, k in [(10, 7), (4, 1), (9, 4), (7, 6)]:
    it.append((rf"¿Qué fracción de la barra está pintada? \ \fbarra{{{n}}}{{{k}}}", rf"$\dfrac{{{k}}}{{{n}}}$"))
it += [
    (r"Representa $\dfrac{3}{8}$ en un círculo y en una barra.", r"Círculo en $8$ partes iguales con $3$ pintadas; barra en $8$ partes con $3$ pintadas."),
    (r"En un curso de $30$ estudiantes, $12$ son mujeres. ¿Qué fracción del curso son mujeres? Simplifica.", r"$\dfrac{12}{30}=\dfrac{2}{5}$"),
    (r"¿Qué fracción de una hora son $20$ minutos?", r"$\dfrac{20}{60}=\dfrac{1}{3}$"),
    (r"¿Qué fracción de un año son $3$ meses?", r"$\dfrac{3}{12}=\dfrac{1}{4}$"),
    (r"¿Qué fracción de un día son $8$ horas?", r"$\dfrac{8}{24}=\dfrac{1}{3}$"),
    (r"¿Qué fracción de $\$\,1{.}000$ son $\$\,250$?", r"$\dfrac{250}{1{.}000}=\dfrac{1}{4}$"),
]
b.seccion("Concepto de fracción y representaciones", "Parte de un todo, de una colección y de una medida.", it, cols=1, cols_sol=2)

# 2 ------------------------------------------------------------------
it = []
for n, d, k in [(1, 4, 3), (2, 5, 4), (3, 7, 5), (5, 9, 2), (4, 3, 6), (7, 10, 10), (1, 12, 7), (9, 8, 3)]:
    it.append((rf"Amplifica $\dfrac{{{n}}}{{{d}}}$ por ${k}$.", rf"$\dfrac{{{n*k}}}{{{d*k}}}$", "B"))
for n, d in [(15, 25), (24, 32), (36, 48), (45, 60), (56, 70), (63, 81), (88, 121), (120, 150), (84, 126), (210, 315)]:
    it.append((rf"Simplifica al máximo $\dfrac{{{n}}}{{{d}}}$.", f"${fr(Q(n, d))}$", "B" if n < 70 else "M"))
for (a, b_, c, d), r in [((2, 3, None, 18), 12), ((5, 6, None, 42), 35), ((3, 4, 27, None), 36), ((7, 8, 56, None), 64),
                         ((4, 9, None, 81), 36), ((11, 12, 99, None), 108)]:
    if c is None:
        it.append((rf"Completa: $\dfrac{{{a}}}{{{b_}}}=\dfrac{{\square}}{{{d}}}$", f"${r}$", "M"))
    else:
        it.append((rf"Completa: $\dfrac{{{a}}}{{{b_}}}=\dfrac{{{c}}}{{\square}}$", f"${r}$", "M"))
b.seccion("Fracciones equivalentes", "Amplifica, simplifica hasta la fracción irreductible o completa.", it, cols=2, cols_sol=4)

# 3 ------------------------------------------------------------------
it = []
pares = [(Q(3, 7), Q(5, 7), "B"), (Q(9, 11), Q(4, 11), "B"), (Q(5, 8), Q(5, 6), "B"), (Q(2, 3), Q(3, 4), "M"),
         (Q(5, 6), Q(7, 9), "M"), (Q(4, 10), Q(6, 15), "M"), (Q(7, 12), Q(5, 8), "M"), (Q(11, 9), Q(13, 11), "M"),
         (Q(13, 20), Q(16, 25), "M"), (Q(17, 18), Q(18, 19), "A")]
for x, y, d in pares:
    it.append((rf"Completa con $<$, $>$ o $=$: \; ${fr(x)}\;\square\;{fr(y)}$", f"${fr(x)}{cmp_(x, y)}{fr(y)}$", d))
for cj, orden in [([Q(1, 2), Q(2, 5), Q(3, 4), Q(7, 10)], "menor a mayor"), ([Q(5, 6), Q(3, 4), Q(7, 8), Q(2, 3)], "mayor a menor"),
                  ([Q(4, 3), Q(5, 4), Q(7, 6), Q(11, 9)], "menor a mayor"), ([Q(3, 5), Q(5, 8), Q(7, 12), Q(2, 3)], "mayor a menor")]:
    srt = sorted(cj, reverse=(orden == "mayor a menor"))
    s = ">" if orden == "mayor a menor" else "<"
    it.append((f"Ordena de {orden}: \\; $" + ",\\ ".join(fr(x) for x in cj) + "$", "$" + s.join(fr(x) for x in srt) + "$", "M"))
it += [(r"Escribe una fracción entre $\dfrac{3}{5}$ y $\dfrac{4}{5}$.", r"Por ejemplo $\dfrac{7}{10}$ ($\dfrac{6}{10}<\dfrac{7}{10}<\dfrac{8}{10}$).", "M"),
       (r"Escribe tres fracciones entre $\dfrac{1}{4}$ y $\dfrac{1}{2}$.", r"Por ejemplo $\dfrac{5}{16}$, $\dfrac{6}{16}$, $\dfrac{7}{16}$.", "A"),
       (r"¿Qué fracción está más cerca de $1$: $\dfrac{7}{8}$ o $\dfrac{9}{10}$? Justifica.", r"$\dfrac{9}{10}$: le falta $\dfrac{1}{10}$ y a $\dfrac{7}{8}$ le falta $\dfrac{1}{8}$, que es mayor.", "A"),
       (r"Si el numerador aumenta y el denominador se mantiene, ¿la fracción aumenta o disminuye? ¿Y si aumenta el denominador?", r"Aumenta; si aumenta el denominador (numerador fijo), disminuye.", "A")]
b.seccion("Comparación y orden", "Usa igual denominador, m.c.m. o multiplicación cruzada.", it, cols=1, cols_sol=2)

# 4 ------------------------------------------------------------------
it = [calc(F(n, d), "$" + mixto(Q(n, d)) + "$") for n, d in [(7, 2), (11, 4), (17, 5), (23, 6), (29, 8), (40, 7), (53, 9), (101, 12)]]
it += [calc(M(e, n, d)) for e, n, d in [(1, 3, 4), (2, 2, 5), (3, 1, 6), (4, 5, 8), (5, 7, 9), (6, 3, 10), (8, 1, 12), (10, 2, 3)]]
b.seccion("Fracciones impropias y números mixtos", "En los ocho primeros escribe el número mixto; en los ocho últimos, la fracción impropia.",
          it, cols=4, cols_sol=4)

# 5 ------------------------------------------------------------------
it = [
    (r"Ubica en una misma recta numérica: $\dfrac{1}{3}$, $\dfrac{2}{3}$, $\dfrac{4}{3}$ y $\dfrac{5}{3}$.", r"Cada unidad en $3$ partes: marcas $1$, $2$, $4$ y $5$ desde $0$.", "B"),
    (r"Ubica en una misma recta numérica: $\dfrac{1}{2}$, $\dfrac{3}{4}$, $1\dfrac{1}{4}$ y $\dfrac{7}{4}$.", r"Cada unidad en $4$ partes: $\dfrac{2}{4}$, $\dfrac{3}{4}$, $\dfrac{5}{4}$ y $\dfrac{7}{4}$.", "M"),
    (r"Escribe la fracción de cada punto.\\[2pt]\rectafrac{0}{2}{5}{0.4/A,1.2/B,1.8/C}{4}", r"$A=\dfrac{2}{5}$, $B=\dfrac{6}{5}$, $C=\dfrac{9}{5}$", "B"),
    (r"Escribe la fracción de cada punto.\\[2pt]\rectafrac{0}{3}{6}{0.8333/P,1.5/Q,2.3333/R}{2.8}", r"$P=\dfrac{5}{6}$, $Q=\dfrac{3}{2}$, $R=\dfrac{7}{3}$", "M"),
    (r"¿Qué fracción está justo en la mitad entre $\dfrac{1}{4}$ y $\dfrac{3}{4}$?", r"$\dfrac{1}{2}$", "B"),
    (r"¿Qué fracción está justo en la mitad entre $\dfrac{2}{3}$ y $1$?", r"$\dfrac{5}{6}$", "M"),
    (r"¿Cuántos cuartos hay entre $0$ y $3$? ¿Y cuántos sextos entre $1$ y $2$?", r"$12$ cuartos; $6$ sextos.", "B"),
    (r"Un segmento de $0$ a $1$ se dividió en partes iguales y el punto $\dfrac{3}{8}$ quedó en la tercera marca. ¿En cuántas partes se dividió? ¿Dónde está $\dfrac{3}{4}$?", r"En $8$ partes; $\dfrac{3}{4}=\dfrac{6}{8}$ está en la sexta marca.", "A"),
]
b.seccion("Fracciones en la recta numérica", "", it, cols=1, cols_sol=1)

# 6 ------------------------------------------------------------------
ex = [(F(2, 9) + F(5, 9), "B"), (F(11, 12) - F(5, 12), "B"), (F(3, 10) + F(4, 10) + F(1, 10), "B"), (F(13, 8) - F(5, 8), "B"),
      (F(1, 2) + F(1, 5), "B"), (F(3, 4) - F(2, 3), "M"), (F(5, 6) + F(3, 8), "M"), (F(7, 9) - F(1, 6), "M"), (F(2, 3) + F(3, 4) + F(5, 6), "M"),
      (F(11, 12) - F(3, 8), "M"), (F(9, 10) - F(4, 15), "M"), (F(1, 6) + F(5, 9) - F(1, 2), "M"), (3 - F(7, 4), "M"), (F(5, 2) - 1 - F(3, 4), "M"),
      (M(1, 1, 2) + M(2, 1, 3), "M"), (M(3, 3, 4) - M(1, 5, 6), "M"), (M(4, 1, 5) + M(2, 7, 10), "M"), (5 - M(2, 3, 8), "M"),
      (F(7, 8) - P(F(1, 4) + F(1, 3)), "A"), (P(F(5, 6) - F(1, 4)) + P(F(2, 3) - F(1, 2)), "A"), (M(2, 1, 4) - P(M(1, 1, 3) - F(1, 2)), "A"),
      (F(1, 2) + F(1, 4) + F(1, 8) + F(1, 16), "A")]
b.seccion("Adición y sustracción de fracciones", "Calcula y expresa el resultado como fracción irreductible.",
          [calc(e) + (d,) for e, d in ex], cols=3, cols_sol=5)

# 7 ------------------------------------------------------------------
ex = [(F(2, 3) * F(5, 7), "B"), (F(3, 4) * F(1, 2), "B"), (F(4, 5) * F(3, 8), "B"), (F(6, 7) * F(7, 9), "B"), (F(5, 12) * F(8, 15), "M"),
      (F(9, 14) * F(7, 18), "M"), (F(15, 16) * F(4, 25), "M"), (F(2, 3) * F(3, 5) * F(5, 8), "M"), (F(3, 8) * 16, "B"), (12 * F(5, 6), "B"),
      (M(1, 1, 3) * F(3, 8), "M"), (M(2, 1, 2) * M(1, 1, 5), "M"), (M(3, 1, 3) * M(2, 1, 4), "M"), (F(7, 10) * F(5, 14) * F(4, 3), "A"),
      (P(F(1, 2) + F(1, 3)) * F(6, 5), "A"), (M(1, 1, 2) * M(1, 1, 3) * M(1, 1, 4), "A")]
it = [calc(e) + (d,) for e, d in ex]
it += [(r"Calcula $\dfrac{3}{4}$ de $\$\,36{.}000$.", r"$\$\,27{.}000$", "B"), (r"Calcula $\dfrac{2}{5}$ de $45$ kg.", r"$18$ kg", "B"),
       (r"Calcula $\dfrac{5}{6}$ de $\dfrac{3}{10}$ de $240$.", r"$60$", "M"), (r"¿Cuánto es la mitad de un tercio de un cuarto de $96$?", r"$4$", "M")]
b.seccion("Multiplicación de fracciones", "Simplifica antes de multiplicar cuando sea posible.", it, cols=3, cols_sol=5)

# 8 ------------------------------------------------------------------
ex = [(F(2, 3) / F(4, 5), "B"), (F(5, 6) / F(1, 3), "B"), (F(3, 8) / F(9, 4), "B"), (F(7, 10) / F(14, 15), "M"), (F(4, 9) / F(2, 3), "B"),
      (F(12, 25) / F(18, 35), "M"), (F(6, 7) / 3, "B"), (8 / F(2, 5), "B"), (5 / F(10, 3), "M"), (F(9, 4) / 6, "M"),
      (M(1, 1, 2) / F(3, 4), "M"), (M(3, 1, 3) / M(1, 2, 3), "M"), (M(2, 1, 4) / M(4, 1, 2), "M"), (F(5, 8) / F(5, 6) / F(3, 4), "A"),
      (P(F(3, 4) + F(1, 6)) / F(11, 12), "A"), (F(1, 2) / P(F(2, 3) - F(1, 2)), "A")]
it = [calc(e) + (d,) for e, d in ex]
it += [(r"\mbox{$\dfrac{3}{5}\cdot\square=\dfrac{9}{20}$}", r"$\dfrac{3}{4}$", "A"), (r"\mbox{$\square:\dfrac{2}{3}=\dfrac{9}{4}$}", r"$\dfrac{3}{2}$", "A")]
b.seccion("División de fracciones", "Multiplica por el inverso del divisor. En los dos últimos, encuentra el número que falta.", it, cols=3, cols_sol=5)

# 9 ------------------------------------------------------------------
it = [(rf"Escribe como decimal: $\dfrac{{{n}}}{{{d}}}$", f"${dec(Q(n, d))}$", "B") for n, d in
      [(1, 4), (3, 5), (7, 8), (9, 20), (17, 25), (3, 50), (21, 40), (5, 16)]]
it += [(f"Escribe como fracción irreductible: ${t.replace(',', '{,}')}$", f"${fr(D(t).v)}$", "B") for t in
       ["0,8", "0,35", "0,125", "1,6", "2,45", "0,04", "3,75", "0,625"]]
for x, y in [(Q(3, 4), "0,7"), (Q(2, 5), "0,45"), (Q(5, 8), "0,6"), (Q(7, 20), "0,35"), (Q(9, 4), "2,3"), (Q(1, 8), "0,13")]:
    v = D(y).v
    it.append((rf"Completa con $<$, $>$ o $=$: \; ${fr(x)}\;\square\;{y.replace(',', '{,}')}$", f"${fr(x)}{cmp_(x, v)}{y.replace(',', '{,}')}$", "M"))
b.seccion("Fracciones y decimales finitos", "", it, cols=2, cols_sol=4)

# 10 -----------------------------------------------------------------
ex = [(D("3,45") + D("2,8"), "B"), (D("12,06") + D("0,95"), "B"), (D("7,2") - D("4,65"), "B"), (D("10") - D("3,07"), "B"),
      (D("5,5") - D("2,25") + D("1,1"), "M"), (D("0,6") * D("0,4"), "B"), (D("2,5") * D("1,2"), "M"), (D("0,05") * 120, "M"),
      (D("3,14") * D("2,5"), "M"), (D("1,5") * D("1,5") * D("0,2"), "A"), (D("7,5") / D("0,5"), "M"), (D("4,8") / D("0,06"), "M"),
      (D("0,36") / D("1,2"), "M"), (D("9") / D("0,25"), "M"), (D("2,4") / D("0,8") - D("1,25"), "A"), (P(D("1,2") + D("0,8")) * D("0,35"), "A")]
b.seccion("Operaciones con decimales", "Calcula. Ubica bien la coma.", [calc(e, forma="dec") + (d,) for e, d in ex], cols=4, cols_sol=5)

# 11 -----------------------------------------------------------------
ex = [(F(1, 2) + F(1, 3) * F(3, 4), "M"), (F(5, 6) - F(1, 2) / F(3, 2), "M"), (P(F(2, 3) + F(1, 6)) * F(4, 5), "M"), (F(3, 4) / P(F(1, 2) + F(1, 4)), "M"),
      (2 - F(3, 5) * P(1 + F(2, 3)), "A"), (F(7, 8) - F(1, 4) * C(F(1, 2) + F(3, 2)), "A"), (P(F(5, 2) - F(4, 3)) / P(F(1, 4) + F(1, 6)), "A"),
      (F(2, 5) * F(10, 3) + F(9, 4) / F(3, 2), "A"), (M(1, 1, 2) * F(2, 3) - F(1, 6), "A"), (D("0,5") * F(4, 5) + F(3, 10), "A"),
      (C(F(3, 4) - F(1, 2)) * C(F(2, 3) + F(4, 3)), "A"), (F(1, 2) / F(1, 4) - F(1, 3) / F(1, 6), "A")]
b.seccion("Operaciones combinadas", "Respeta la prioridad: paréntesis, multiplicaciones y divisiones, adiciones y sustracciones.",
          [calc(e) + (d,) for e, d in ex], cols=2, cols_sol=4)

# 12 -----------------------------------------------------------------
it = [
    (r"Renata tiene $\$\,30{.}000$. Gasta $\dfrac{2}{5}$ el jueves y $\dfrac{3}{4}$ de lo que le queda el sábado. ¿Cuánto gastó cada día y cuánto le queda?", r"Jueves $\$\,12{.}000$; sábado $\$\,13{.}500$; le quedan $\$\,4{.}500$."),
    (r"Una botella tiene $1\dfrac{3}{4}$ L de jugo. Se llenan $5$ vasos de $\dfrac{1}{4}$ L. ¿Cuánto jugo queda?", r"$\dfrac{7}{4}-\dfrac{5}{4}=\dfrac{1}{2}$ L"),
    (r"Una piscina tiene $1{.}200$ L cuando está a $\dfrac{1}{4}$ de su capacidad. ¿Cuál es su capacidad?", r"$4{.}800$ L"),
    (r"Una carrera es de $90$ km y he recorrido $\dfrac{7}{12}$. ¿Cuántos km me faltan?", r"$37{,}5$ km"),
    (r"De $36$ estudiantes, $\dfrac{4}{9}$ practican fútbol y $\dfrac{1}{3}$ básquetbol (nadie ambos). ¿Cuántos no practican ninguno?", r"$36-16-12=8$"),
    (r"Una receta usa $\dfrac{2}{3}$ de taza de harina por cada $4$ panqueques. ¿Cuánta harina para $18$ panqueques?", r"$\dfrac{2}{3}\cdot\dfrac{18}{4}=3$ tazas"),
    (r"¿Cuántas bolsas de $\dfrac{3}{4}$ kg se llenan con $12$ kg de arroz?", r"$16$ bolsas"),
    (r"Una cinta de $5\dfrac{1}{4}$ m se corta en trozos de $\dfrac{7}{8}$ m. ¿Cuántos trozos salen?", r"$\dfrac{21}{4}:\dfrac{7}{8}=6$ trozos"),
    (r"Un kilo de paltas cuesta $\$\,4{.}800$. ¿Cuánto se paga por $1{,}25$ kg? ¿Y por $0{,}75$ kg?", r"$\$\,6{.}000$ y $\$\,3{.}600$"),
    (r"En Puerto Montt llovió $12{,}5$ mm el lunes, $8{,}75$ mm el martes y $15{,}3$ mm el miércoles. ¿Cuánto llovió en total?", r"$36{,}55$ mm"),
    (r"Una cinta de $4{,}2$ m se corta en trozos de $0{,}35$ m. ¿Cuántos trozos se obtienen?", r"$12$"),
    (r"Diego camina $\dfrac{5}{6}$ km al colegio y Martina $0{,}8$ km. ¿Quién camina más y cuánto más?", r"Diego, $\dfrac{1}{30}$ km más."),
    (r"Un estanque de $240$ L está a $\dfrac{2}{3}$. Se ocupa $\dfrac{1}{4}$ del agua que tiene. ¿Cuántos litros quedan?", r"$160-40=120$ L"),
    (r"Un terreno rectangular mide $12\dfrac{1}{2}$ m por $8\dfrac{2}{5}$ m. ¿Cuál es su área?", r"$\dfrac{25}{2}\cdot\dfrac{42}{5}=105$ m$^2$"),
]
b.seccion("Problemas rutinarios", "Plantea la operación, resuelve y responde con una oración.", [x + ("M",) for x in it], cols=1, cols_sol=1)

# 13 -----------------------------------------------------------------
it = [
    (r"Un estanque contiene $\dfrac{1}{6}$ de su capacidad. Si se agregan $64$ L llega a la mitad. ¿Cuál es su capacidad?", r"$\dfrac{1}{3}$ equivale a $64$ L: $192$ L."),
    (r"Una joven ahorra $\$\,12{.}000$ de su mesada y gasta el resto, que es $\dfrac{2}{3}$ del total. ¿Cuánto recibe?", r"$\dfrac{1}{3}=\$\,12{.}000$: recibe $\$\,36{.}000$."),
    (r"Se extrae $\dfrac{1}{4}$ del agua de un tanque lleno y luego $\dfrac{1}{3}$ de lo que queda. ¿Qué fracción queda?", r"$\dfrac{3}{4}\cdot\dfrac{2}{3}=\dfrac{1}{2}$"),
    (r"Carlos tiene $\dfrac{3}{5}$ de una pizza y regala $\dfrac{2}{3}$ de lo que tiene. ¿Qué fracción de la pizza le queda?", r"$\dfrac{1}{5}$"),
    (r"Si $\dfrac{3}{8}$ de un número es $27$, ¿cuánto es $\dfrac{5}{6}$ de ese número?", r"Número $72$; $\dfrac{5}{6}\cdot72=60$."),
    (r"Una llave llena un estanque en $4$ horas y otra en $12$ horas. ¿Qué fracción llenan juntas en $1$ hora? ¿Cuánto tardan?", r"$\dfrac{1}{4}+\dfrac{1}{12}=\dfrac{1}{3}$: $3$ horas."),
    (r"\desafio Calcula $\left(1-\dfrac{1}{2}\right)\left(1-\dfrac{1}{3}\right)\left(1-\dfrac{1}{4}\right)\cdots\left(1-\dfrac{1}{10}\right)$.", r"$\dfrac{1}{2}\cdot\dfrac{2}{3}\cdots\dfrac{9}{10}=\dfrac{1}{10}$"),
    (r"\desafio Encuentra dos fracciones de numerador $1$ y distinto denominador cuya suma sea $\dfrac{1}{2}$.", r"Por ejemplo $\dfrac{1}{3}+\dfrac{1}{6}=\dfrac{2}{6}+\dfrac{1}{6}=\dfrac{1}{2}$."),
]
b.seccion("Problemas no rutinarios y desafíos", "", [x + ("A",) for x in it], cols=1, cols_sol=1)
b.guardar("banco_7b_racionales")

# ============================================================== FICHA
f = Ficha(r"$7^\circ$ Básico", "Fracciones y decimales positivos", "2", OA_TXT, r"$7^\circ$ básico",
          ["Representan fracciones en modelos de área, barras, colecciones y la recta numérica.",
           "Amplifican y simplifican fracciones hasta la fracción irreductible.",
           "Comparan y ordenan fracciones y decimales.",
           "Transforman fracciones impropias en números mixtos y viceversa.",
           "Suman, restan, multiplican y dividen fracciones positivas, explicando el procedimiento con modelos.",
           "Relacionan fracciones con decimales finitos y operan con decimales.",
           "Resuelven problemas en contexto con fracciones y decimales."],
          r"Una \textbf{fracción} $\dfrac{a}{b}$ (con $b\neq0$) representa $a$ partes de una unidad dividida en $b$ partes iguales. El número $a$ es el \textbf{numerador} y $b$ el \textbf{denominador}.",
          r"\fcirc{4}{3}\ $=\dfrac{3}{4}$ \qquad \fbarra{5}{2}\ $=\dfrac{2}{5}$ \qquad $2\dfrac{1}{3}$ \qquad $0{,}25=\dfrac{1}{4}$",
          oa_guia=r"Explicar y resolver la multiplicación y la división de fracciones positivas mediante representaciones concretas, pictóricas y simbólicas, relacionándolas con los números decimales.")

f.sub("Representaciones de una fracción",
      r"Una misma fracción puede representarse como parte de una figura, parte de una colección, parte de una medida o un punto en la recta. Lo importante es que las partes sean \textbf{iguales}.",
      ejemplos=[r"\fcirc{6}{5} \ representa $\dfrac{5}{6}$ \qquad \fbarra{8}{3} \ representa $\dfrac{3}{8}$",
                r"De $24$ lápices, $9$ son rojos: los rojos son $\dfrac{9}{24}=\ro{\dfrac{3}{8}}$ del total.",
                r"$45$ minutos son $\dfrac{45}{60}=\ro{\dfrac{3}{4}}$ de hora."],
      instr="Escribir la fracción que corresponde.",
      ejercicios=[r"\fcirc{8}{5}", r"\fbarra{10}{3}", r"\fcirc{3}{2}", r"\fbarra{6}{5}", r"$15$ minutos de una hora", r"$4$ meses de un año",
                  r"$\$\,200$ de $\$\,1{.}000$", r"$18$ de $30$ estudiantes"])

f.sub("Amplificación de fracciones",
      r"Amplificar es multiplicar numerador y denominador por un mismo número distinto de cero. Se obtiene una \textbf{fracción equivalente}: representa la misma cantidad, con partes más pequeñas.",
      formula=r"\dfrac{a}{b}=\dfrac{a}{b}\cdot\ro{\dfrac{c}{c}}=\dfrac{a\cdot c}{b\cdot c},\quad c\neq0",
      extra=r"\begin{center}\fbarra{2}{1}\ $=\dfrac{1}{2}$\qquad \fbarra{4}{2}\ $=\dfrac{2}{4}$\qquad \fbarra{8}{4}\ $=\dfrac{4}{8}$\end{center}",
      ejemplos=[r"$\dfrac{2}{5}\cdot\az{\dfrac{3}{3}}=\dfrac{6}{15}$", r"$\dfrac{7}{4}\cdot\az{\dfrac{5}{5}}=\dfrac{35}{20}$",
                r"Para escribir $\dfrac{3}{8}$ con denominador $40$, amplificamos por $5$: $\dfrac{3}{8}=\ro{\dfrac{15}{40}}$."],
      instr="Amplificar como se indica.",
      ejercicios=[r"$\dfrac{1}{3}$ por $4$", r"$\dfrac{2}{9}$ por $3$", r"$\dfrac{3}{7}$ por $2$", r"$\dfrac{5}{6}$ por $12$", r"$\dfrac{7}{8}$ por $5$",
                  r"$\dfrac{4}{15}$ por $8$", r"$\dfrac{3}{4}$ a denominador $28$", r"$\dfrac{5}{12}$ a denominador $60$"])

f.sub("Simplificación de fracciones",
      r"Simplificar es dividir numerador y denominador por un mismo número. Si dividimos por el \textbf{M.C.D.} llegamos de inmediato a la \textbf{fracción irreductible (F.I.)}, que ya no se puede simplificar.",
      formula=r"\dfrac{a}{b}=\dfrac{a}{b}:\ro{\dfrac{c}{c}}=\dfrac{a:c}{b:c},\quad c\neq0",
      ejemplos=[r"$\dfrac{36}{45}:\az{\dfrac{3}{3}}=\dfrac{12}{15}:\az{\dfrac{3}{3}}=\ro{\dfrac{4}{5}}$, F.I.",
                r"$\dfrac{100}{150}$: el M.C.D. es $50$, \ $\dfrac{100}{150}:\az{\dfrac{50}{50}}=\ro{\dfrac{2}{3}}$, F.I.",
                r"¿Es irreductible $\dfrac{14}{27}$? Sí: $14=2\cdot7$ y $27=3^3$ no tienen factores comunes."],
      instr="Simplificar al máximo.",
      ejercicios=[r"$\dfrac{50}{35}$", r"$\dfrac{56}{72}$", r"$\dfrac{48}{14}$", r"$\dfrac{96}{108}$", r"$\dfrac{24}{64}$", r"$\dfrac{60}{54}$",
                  r"$\dfrac{212}{120}$", r"$\dfrac{75}{125}$", r"$\dfrac{144}{180}$", r"$\dfrac{91}{117}$"])

f.sub("Comparación y orden de fracciones",
      r"Con \textbf{igual denominador} es mayor la de mayor numerador. Con \textbf{igual numerador} es mayor la de menor denominador (partes más grandes). Con distinto denominador, igualamos denominadores con el m.c.m. o usamos la \textbf{multiplicación cruzada}.",
      formula=r"\dfrac{a}{b}>\dfrac{c}{d}\quad\Longleftrightarrow\quad a\cdot d>c\cdot b",
      ejemplos=[r"$\dfrac{5}{8}$ y $\dfrac{5}{6}$: igual numerador, sextos son más grandes que octavos: $\ro{\dfrac{5}{8}<\dfrac{5}{6}}$.",
                r"$\dfrac{5}{3}$ y $\dfrac{3}{2}$: m.c.m. $6$; $\dfrac{10}{6}>\dfrac{9}{6}$, entonces $\ro{\dfrac{5}{3}>\dfrac{3}{2}}$.",
                r"$\dfrac{4}{5}$ y $\dfrac{5}{7}$: $\az{4\cdot7=28}$ y $\ro{5\cdot5=25}$; como $28>25$, $\ro{\dfrac{4}{5}>\dfrac{5}{7}}$."],
      instr=r"Escribir $<$, $>$ o $=$. En los dos últimos, ordenar de menor a mayor.",
      ejercicios=[r"$\dfrac{1}{2}\ \square\ \dfrac{3}{2}$", r"$\dfrac{3}{5}\ \square\ \dfrac{5}{9}$", r"$\dfrac{10}{18}\ \square\ \dfrac{8}{12}$", r"$\dfrac{9}{5}\ \square\ \dfrac{9}{10}$",
                  r"$\dfrac{6}{8}\ \square\ \dfrac{9}{12}$", r"$\dfrac{35}{18}\ \square\ \dfrac{29}{20}$", r"$\dfrac{2}{3},\ \dfrac{3}{5},\ \dfrac{7}{10}$", r"$\dfrac{5}{4},\ \dfrac{7}{6},\ \dfrac{4}{3}$"])

f.sub("Fracciones impropias y números mixtos",
      r"Una fracción es \textbf{propia} si el numerador es menor que el denominador (vale menos que $1$) e \textbf{impropia} si es mayor (vale más que $1$). Toda impropia se puede escribir como \textbf{número mixto}.",
      formula=r"a:b=C\ \text{resto}\ r\ \Longrightarrow\ \dfrac{a}{b}=C\dfrac{r}{b}\qquad\qquad C\dfrac{r}{b}=\dfrac{b\cdot C+r}{b}",
      extra=r"\begin{center}\fcirc{4}{4}\ \fcirc{4}{4}\ \fcirc{4}{3}\quad$=\dfrac{11}{4}=2\dfrac{3}{4}$\end{center}",
      ejemplos=[r"$\dfrac{25}{7}$: \ $25:7=\az{3}$, resto \ro{$4$}. \ $\dfrac{25}{7}=\az{3}\dfrac{\ro{4}}{7}$",
                r"$4\dfrac{3}{5}=\dfrac{5\cdot4+3}{5}=\ro{\dfrac{23}{5}}$"],
      instr="Escribir como número mixto (1 a 5) o como fracción impropia (6 a 10).",
      ejercicios=[r"$\dfrac{14}{3}$", r"$\dfrac{19}{6}$", r"$\dfrac{9}{4}$", r"$\dfrac{48}{21}$", r"$\dfrac{67}{10}$", r"$1\dfrac{2}{3}$", r"$4\dfrac{5}{9}$",
                  r"$7\dfrac{1}{6}$", r"$3\dfrac{1}{4}$", r"$2\dfrac{10}{17}$"])

f.sub("Fracciones en la recta numérica",
      r"El \textbf{denominador} indica en cuántas partes iguales se divide cada unidad; el \textbf{numerador}, cuántas partes avanzamos desde el cero.",
      extra=r"\begin{center}\rectafrac{0}{2}{5}{0.4/\dfrac{2}{5},0.8/\dfrac{4}{5},1.4/\dfrac{7}{5}}{4.2}\end{center}",
      instr="Ubicar en una recta numérica.",
      ejercicios=[r"$\dfrac{1}{4},\ \dfrac{3}{4},\ \dfrac{5}{4},\ \dfrac{7}{4}$ \cuadrorespuesta[2cm]", r"$\dfrac{1}{3},\ \dfrac{1}{2},\ \dfrac{5}{6},\ \dfrac{3}{2}$ \cuadrorespuesta[2cm]"], cols=1)

f.sub("Adición y sustracción de fracciones",
      r"Con \textbf{igual denominador} se suman o restan los numeradores. Con \textbf{distinto denominador}, primero se igualan denominadores usando el m.c.m. y luego se opera.",
      formula=r"\dfrac{a}{b}\pm\dfrac{c}{b}=\dfrac{a\pm c}{b}\qquad\qquad\dfrac{a}{b}\pm\dfrac{c}{d}=\dfrac{a\cdot d\pm c\cdot b}{b\cdot d}",
      ejemplos=[r"$\dfrac{7}{5}-\dfrac{10}{5}+\dfrac{3}{5}=\dfrac{7-10+3}{5}=\ro{0}$",
                r"$\dfrac{1}{5}+\dfrac{4}{15}-\dfrac{1}{6}$: \ m.c.m. $30$: \ $\dfrac{6}{30}+\dfrac{8}{30}-\dfrac{5}{30}=\ro{\dfrac{9}{30}=\dfrac{3}{10}}$",
                r"$2\dfrac{1}{3}+1\dfrac{1}{2}=\dfrac{7}{3}+\dfrac{3}{2}=\dfrac{14}{6}+\dfrac{9}{6}=\ro{\dfrac{23}{6}=3\dfrac{5}{6}}$"],
      instr="Resolver y simplificar.",
      ejercicios=[F(1, 5) + F(6, 5), F(9, 10) - F(7, 10), F(1, 3) + F(3, 4), F(5, 4) - F(1, 8), F(2, 5) + F(3, 20), F(7, 9) - F(13, 36),
                  F(5, 6) + F(3, 8) - F(1, 4), M(3, 1, 4) - M(1, 2, 3), 4 - F(11, 6), F(7, 8) - P(F(1, 4) + F(1, 3))])

f.sub("Multiplicación de fracciones",
      r"Se multiplican numeradores entre sí y denominadores entre sí. El \textbf{modelo de área} lo explica: en un cuadrado unidad, $\dfrac{2}{3}$ de ancho y $\dfrac{3}{4}$ de alto cubren $\dfrac{6}{12}$ del cuadrado.",
      extra=r"\begin{center}" + modelo_area(2, 3, 3, 4) + r"\qquad\raisebox{1.2cm}{$\dfrac{2}{3}\cdot\dfrac{3}{4}=\dfrac{6}{12}=\dfrac{1}{2}$}\end{center}",
      formula=r"\dfrac{a}{b}\cdot\dfrac{c}{d}=\dfrac{a\cdot c}{b\cdot d}",
      ejemplos=[r"$\dfrac{12}{10}\cdot\dfrac{15}{20}=\dfrac{\ro{\cancel{12}}\,6}{\ro{\cancel{10}}\,5}\cdot\dfrac{\az{\cancel{15}}\,3}{\az{\cancel{20}}\,4}=\dfrac{\ci{\cancel{6}}\,3}{5}\cdot\dfrac{3}{\ci{\cancel{4}}\,2}=\ro{\dfrac{9}{10}}$",
                r"$\dfrac{3}{4}$ de $\$\,24{.}000$: \ $\dfrac{3}{4}\cdot24{.}000=\ro{\$\,18{.}000}$",
                r"$1\dfrac{1}{2}\cdot2\dfrac{2}{3}=\dfrac{3}{2}\cdot\dfrac{8}{3}=\ro{4}$"],
      instr="Multiplicar y simplificar.",
      ejercicios=[F(1, 2) * F(3, 4), F(5, 4) * F(7, 5), F(3, 7) * F(14, 12), F(4, 9) * F(15, 2) * F(3, 5), F(5, 12) * F(8, 15), M(5, 1, 2) * M(3, 2, 3),
                  F(2, 3) * F(9, 10) * F(5, 6), 18 * F(5, 6), r"$\dfrac{2}{5}$ de $\$\,45{.}000=$", r"$\dfrac{3}{4}$ de $\dfrac{2}{3}$ de $60=$"])

f.sub("División de fracciones",
      r"Dividir por una fracción es \textbf{multiplicar por su inverso}. Interpretación: $3:\dfrac{1}{4}$ pregunta \textit{cuántos cuartos caben en $3$}, y caben $12$.",
      extra=r"\begin{center}\fbarra{4}{4}\ \fbarra{4}{4}\ \fbarra{4}{4}\quad$3:\dfrac{1}{4}=3\cdot4=12$\end{center}",
      formula=r"\dfrac{a}{b}:\dfrac{c}{d}=\dfrac{a}{b}\cdot\dfrac{d}{c}=\dfrac{a\cdot d}{b\cdot c}",
      ejemplos=[r"$\dfrac{1}{3}:\dfrac{9}{5}=\dfrac{1\cdot5}{3\cdot9}=\ro{\dfrac{5}{27}}$",
                r"$\dfrac{15}{8}:\dfrac{12}{20}=\dfrac{\ro{\cancel{15}}\,5}{\az{\cancel{8}}\,2}\cdot\dfrac{\az{\cancel{20}}\,5}{\ro{\cancel{12}}\,4}=\ro{\dfrac{25}{8}}$",
                r"$\dfrac{20}{8}:\dfrac{6}{8}:\dfrac{16}{12}=\dfrac{20}{8}\cdot\dfrac{8}{6}\cdot\dfrac{12}{16}=\ro{\dfrac{5}{2}}$"],
      instr="Dividir y simplificar.",
      ejercicios=[F(1, 2) / F(3, 4), F(5, 4) / F(7, 5), F(3, 7) / F(9, 14), 6 / F(3, 4), F(8, 9) / 4, M(2, 1, 4) / M(1, 1, 3),
                  F(5, 6) / F(10, 9), F(9, 10) / F(3, 5) / F(3, 4), r"¿Cuántos $\dfrac{1}{8}$ caben en $\dfrac{3}{4}$?", r"$\square:\dfrac{2}{3}=\dfrac{9}{4}$"])

f.sub("Fracciones y decimales finitos",
      r"Toda fracción es una división: $\dfrac{a}{b}=a:b$. Si el denominador (irreductible) solo tiene factores $2$ y $5$, el decimal es \textbf{finito}. Un decimal finito se escribe como fracción con denominador $10$, $100$, $1{.}000$, \dots",
      formula=r"\dfrac{7}{20}=\dfrac{35}{100}=0{,}35\qquad\qquad 2{,}13=\dfrac{213}{100}",
      ejemplos=[r"$\dfrac{3}{8}=3:8=\ro{0{,}375}$", r"$1{,}45=\dfrac{145}{100}=\ro{\dfrac{29}{20}}$", r"$\dfrac{3}{5}=0{,}6$ y $0{,}6<0{,}65$, entonces $\ro{\dfrac{3}{5}<0{,}65}$."],
      instr="Transformar o comparar.",
      ejercicios=[r"$\dfrac{9}{25}$ a decimal", r"$\dfrac{13}{8}$ a decimal", r"$\dfrac{7}{40}$ a decimal", r"$0{,}6$ a fracción", r"$2{,}08$ a fracción",
                  r"$0{,}125$ a fracción", r"$\dfrac{3}{4}\ \square\ 0{,}7$", r"$\dfrac{5}{8}\ \square\ 0{,}6$"])

f.sub("Operaciones con decimales",
      r"Para sumar o restar se alinean las comas. Para multiplicar se opera sin coma y el resultado lleva tantas cifras decimales como la suma de las de los factores. Para dividir se amplifican ambos números por $10$, $100$, \dots hasta que el divisor sea entero.",
      ejemplos=[r"$2{,}25+1{,}8=2{,}25+1{,}80=\ro{4{,}05}$", r"$2{,}4\cdot0{,}15$: \ $24\cdot15=360$, con $3$ decimales: $\ro{0{,}36}$",
                r"$3{,}6:0{,}12=360:12=\ro{30}$"],
      instr="Calcular.",
      ejercicios=[D("3,6") - D("1,75"), D("12,4") + D("0,86"), D("2,4") * D("0,15"), D("0,6") * D("0,5"), D("7,5") / D("0,25"), D("4,8") / D("1,6"),
                  D("10") - D("3,07"), D("1,2") * D("1,2")])

f.sub("Operaciones combinadas",
      r"Se respeta la prioridad: \textbf{1)} paréntesis, \textbf{2)} multiplicaciones y divisiones de izquierda a derecha, \textbf{3)} adiciones y sustracciones.",
      ejemplos=[r"$\dfrac{1}{2}+\az{\dfrac{1}{3}\cdot\dfrac{3}{4}}=\dfrac{1}{2}+\az{\dfrac{1}{4}}=\ro{\dfrac{3}{4}}$",
                r"$\dfrac{3}{4}:\az{\left(\dfrac{1}{2}+\dfrac{1}{4}\right)}=\dfrac{3}{4}:\az{\dfrac{3}{4}}=\ro{1}$"],
      instr="Resolver.",
      ejercicios=[F(5, 6) - F(1, 2) / F(3, 2), P(F(2, 3) + F(1, 6)) * F(4, 5), 2 - F(3, 5) * P(1 + F(2, 3)), F(2, 5) * F(10, 3) + F(9, 4) / F(3, 2),
                  F(1, 2) / F(1, 4) - F(1, 3) / F(1, 6), C(F(3, 4) - F(1, 2)) * C(F(2, 3) + F(4, 3))])

f.problemas(r"Renata dispone de $\$\,30{.}000$. El jueves gastó $\dfrac{2}{5}$ y el sábado $\dfrac{3}{4}$ de lo que le quedaba. ¿Cuánto gastó cada día y cuánto le queda?",
            [r"Se pide el gasto de cada día y el dinero final.", r"Datos: total $\$\,30{.}000$; jueves $\dfrac{2}{5}$ del total; sábado $\dfrac{3}{4}$ del resto.",
             r"Jueves: $\dfrac{2}{5}\cdot30{.}000=12{.}000$; quedan $18{.}000$. Sábado: $\dfrac{3}{4}\cdot18{.}000=13{.}500$; quedan $4{.}500$.",
             r"$12{.}000+13{.}500+4{.}500=30{.}000$ \checkmark. \ Le quedan \ro{$\$\,4{.}500$}."],
            [r"Una piscina contiene $1{.}200$ L cuando está a $\dfrac{1}{4}$ de su capacidad. ¿Cuál es su capacidad total?",
             r"Una botella tiene $1\dfrac{3}{4}$ L de jugo. Se llenan $5$ vasos de $\dfrac{1}{4}$ L. ¿Cuánto queda?",
             r"Una carrera es de $90$ km y he recorrido $\dfrac{7}{12}$. ¿Cuántos km me faltan?",
             r"Los dos tercios de los tres cuartos de $\$\,18{.}000$ es:", r"¿Cuántos novenos hay en $\dfrac{17}{3}$?",
             r"Una cinta de $5\dfrac{1}{4}$ m se corta en trozos de $\dfrac{7}{8}$ m. ¿Cuántos trozos salen?",
             r"Un estanque contiene $\dfrac{1}{6}$ de su capacidad y con $64$ L más llega a la mitad. ¿Cuál es su capacidad?",
             r"Carlos tiene $\dfrac{3}{5}$ de una pizza y regala $\dfrac{2}{3}$ de lo que tiene. ¿Qué fracción de la pizza le queda?",
             r"Un kilo de paltas cuesta $\$\,4{.}800$. ¿Cuánto se paga por $1{,}25$ kg?",
             r"Un viaje de $750$ km tiene paradas al recorrer $\dfrac{5}{12}$ y $\dfrac{5}{6}$ de la ruta. ¿En qué kilómetros se detienen?"])
f.guardar("ficha_7b_racionales")

if __name__ == "__main__":
    assert Q(30000) * Q(3, 5) * Q(1, 4) == 4500
    assert Q(7, 4) - Q(5, 4) == Q(1, 2) and Q(1200) * 4 == 4800 and 90 * Q(5, 12) == Q(75, 2)
    assert 36 - 36 * Q(4, 9) - 36 * Q(1, 3) == 8 and Q(2, 3) * Q(18, 4) == 3 and 12 / Q(3, 4) == 16
    assert Q(21, 4) / Q(7, 8) == 6 and Q(4800) * Q("1.25") == 6000 and Q(4800) * Q("0.75") == 3600
    assert Q("12.5") + Q("8.75") + Q("15.3") == Q("36.55") and Q(5, 6) - Q(4, 5) == Q(1, 30)
    assert 240 * Q(2, 3) * Q(3, 4) == 120 and Q(25, 2) * Q(42, 5) == 105
    assert Q(64) / (Q(1, 2) - Q(1, 6)) == 192 and 12000 * 3 == 36000 and Q(3, 4) * Q(2, 3) == Q(1, 2)
    assert Q(3, 5) * Q(1, 3) == Q(1, 5) and 27 / Q(3, 8) * Q(5, 6) == 60 and Q(1, 4) + Q(1, 12) == Q(1, 3)
    assert Q(5, 6) * Q(3, 10) * 240 == 60 and Q(96) / 2 / 3 / 4 == 4 and Q(3, 4) * 36000 == 27000
    p = Q(1)
    for k in range(2, 11):
        p *= 1 - Q(1, k)
    assert p == Q(1, 10)
