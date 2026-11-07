"""Banco de ejercicios 7.º básico · Fracciones y decimales positivos."""
from fractions import Fraction as Q
from mp import F, M, D, P, fr, dec, mixto, num
from doc import Banco, calc

b = Banco(r"7.\textsuperscript{o} básico", "Fracciones y decimales positivos",
          "Fracciones y decimales",
          "Equivalencia, orden, operatoria y problemas con fracciones y decimales positivos",
          "OA 2 y OA 3")

# 1. Fracciones equivalentes ------------------------------------------------
it = []
for n, d, k in [(2, 3, 4), (5, 6, 3), (7, 9, 2), (4, 11, 6)]:
    it.append((rf"Amplifica $\dfrac{{{n}}}{{{d}}}$ por ${k}$.", rf"$\dfrac{{{n*k}}}{{{d*k}}}$"))
for n, d in [(18, 24), (35, 49), (42, 56), (60, 84), (45, 75), (72, 96)]:
    it.append((rf"Simplifica al máximo $\dfrac{{{n}}}{{{d}}}$.", f"${fr(Q(n, d))}$"))
it.append((r"Completa: $\dfrac{3}{5}=\dfrac{\square}{40}$", r"$\dfrac{3}{5}=\dfrac{24}{40}$"))
it.append((r"Completa: $\dfrac{7}{\square}=\dfrac{28}{36}$", r"$\dfrac{7}{9}=\dfrac{28}{36}$"))
it.append((r"¿Son equivalentes $\dfrac{6}{15}$ y $\dfrac{10}{25}$? Justifica.",
           r"Sí: ambas simplifican a $\dfrac{2}{5}$ (también $6\cdot25=15\cdot10=150$)."))
b.seccion("Fracciones equivalentes", "Amplificación, simplificación y fracción irreductible.", it, cols=2, cols_sol=3)

# 2. Comparación y orden ----------------------------------------------------
def comp(x, y):
    return "<" if x < y else (">" if x > y else "=")

pares = [(Q(3, 4), Q(5, 8)), (Q(2, 3), Q(7, 10)), (Q(5, 6), Q(10, 12)), (Q(4, 9), Q(3, 7)), (Q(7, 5), Q(4, 3))]
it = [(rf"Completa con $<$, $>$ o $=$: \; ${fr(x)}\;\square\;{fr(y)}$", f"${fr(x)}{comp(x, y)}{fr(y)}$") for x, y in pares]
c1 = [Q(1, 2), Q(2, 3), Q(3, 5), Q(7, 10)]
c2 = [Q(5, 4), Q(7, 6), Q(9, 8), Q(4, 3)]
it.append(("Ordena de menor a mayor: \\; $" + ",\\ ".join(fr(x) for x in c1) + "$",
           "$" + "<".join(fr(x) for x in sorted(c1)) + "$"))
it.append(("Ordena de mayor a menor: \\; $" + ",\\ ".join(fr(x) for x in c2) + "$",
           "$" + ">".join(fr(x) for x in sorted(c2, reverse=True)) + "$"))
it.append((r"Escribe una fracción que esté entre $\dfrac{1}{3}$ y $\dfrac{1}{2}$.",
           r"Por ejemplo $\dfrac{5}{12}$ (pues $\dfrac{4}{12}<\dfrac{5}{12}<\dfrac{6}{12}$)."))
b.seccion("Comparación y orden", "Iguala denominadores o usa la multiplicación cruzada.", it, cols=1, cols_sol=2)

# 3. Números mixtos ---------------------------------------------------------
it = []
for n, d in [(17, 5), (23, 4), (31, 6), (45, 7), (50, 9)]:
    it.append(calc(F(n, d), "$" + mixto(Q(n, d)) + "$"))
for e, n, d in [(3, 2, 5), (4, 1, 6), (2, 7, 8), (5, 3, 10), (1, 11, 12)]:
    it.append(calc(M(e, n, d)))
b.seccion("Fracciones impropias y números mixtos",
          "En los cinco primeros escribe el número mixto; en los cinco últimos, la fracción impropia.", it, cols=3, cols_sol=4)

# 4. Recta numérica ---------------------------------------------------------
it = [
    (r"Ubica en una misma recta numérica: $\dfrac{1}{4}$, $\dfrac{3}{4}$, $\dfrac{5}{4}$ y $\dfrac{7}{4}$.",
     r"Se divide cada unidad en 4 partes; los puntos quedan en la 1.ª, 3.ª, 5.ª y 7.ª marca desde $0$."),
    (r"Escribe la fracción que corresponde a cada punto.\\[2pt]\rectafrac{0}{2}{3}{0.6667/A,1.3333/B,1.6667/C}{1.6}",
     r"$A=\dfrac{2}{3}$, \ $B=\dfrac{4}{3}$, \ $C=\dfrac{5}{3}$"),
    (r"¿Qué fracción está justo en la mitad entre $\dfrac{1}{2}$ y $1$?", r"$\dfrac{3}{4}$"),
    (r"Ubica $0{,}5$, \ $\dfrac{3}{2}$ \ y \ $1{,}25$ en una recta numérica y ordénalos.",
     r"$0{,}5<1{,}25<\dfrac{3}{2}$"),
    (r"¿Cuántos quintos hay entre $0$ y $2$?", r"$10$ quintos ($2=\dfrac{10}{5}$)."),
]
b.seccion("Fracciones en la recta numérica", "", it, cols=1, cols_sol=1)

# 5. Adición y sustracción --------------------------------------------------
ex = [F(2, 7) + F(3, 7), F(5, 9) - F(2, 9), F(1, 3) + F(1, 4), F(5, 6) - F(1, 4),
      F(3, 8) + F(5, 12), F(7, 10) - F(2, 15), F(1, 2) + F(1, 3) + F(1, 6), F(3, 4) - F(1, 8) - F(1, 2),
      M(2, 1, 3) + M(1, 1, 2), M(3, 1, 4) - M(1, 2, 3), 2 - F(5, 8), F(9, 4) - P(F(1, 2) + F(1, 3))]
b.seccion("Adición y sustracción de fracciones", "Calcula y expresa el resultado como fracción irreductible.",
          [calc(e) for e in ex], cols=3, cols_sol=4)

# 6. Multiplicación ---------------------------------------------------------
ex = [F(2, 3) * F(4, 5), F(3, 8) * F(2, 9), F(5, 6) * F(9, 10), F(7, 12) * F(8, 21),
      F(3, 4) * 12, M(1, 1, 2) * F(4, 9), M(2, 1, 3) * M(1, 1, 7), F(2, 5) * F(10, 3) * F(9, 4)]
it = [calc(e) for e in ex]
it.append((r"Calcula $\dfrac{3}{5}$ de $\$\,25{.}000$.", r"$\$\,15{.}000$"))
it.append((r"Calcula $\dfrac{2}{3}$ de $\dfrac{3}{4}$ de $48$.", r"$\dfrac{2}{3}\cdot\dfrac{3}{4}\cdot 48=24$"))
b.seccion("Multiplicación de fracciones", "Simplifica antes de multiplicar cuando sea posible.", it, cols=2, cols_sol=4)

# 7. División ---------------------------------------------------------------
ex = [F(3, 4) / F(2, 5), F(5, 6) / F(10, 9), F(7, 8) / F(7, 4), F(4, 9) / 2,
      6 / F(3, 4), M(2, 1, 2) / F(5, 6), M(3, 3, 4) / M(1, 1, 4), F(9, 10) / F(3, 5) / F(3, 4)]
it = [calc(e) for e in ex]
it.append((r"¿Cuántos trozos de $\dfrac{1}{4}$ de metro se pueden cortar de una cuerda de $3$ metros?",
           r"$3:\dfrac{1}{4}=12$ trozos."))
it.append((r"Si $\dfrac{3}{5}$ de un número es $18$, ¿cuál es el número?", r"$18:\dfrac{3}{5}=30$"))
b.seccion("División de fracciones", "Multiplica por el inverso del divisor.", it, cols=2, cols_sol=4)

# 8. Decimales --------------------------------------------------------------
it = []
for n, d in [(3, 4), (7, 20), (9, 25), (13, 8)]:
    it.append((rf"Escribe como decimal: $\dfrac{{{n}}}{{{d}}}$", f"${dec(Q(n, d))}$"))
for t in ["0,6", "0,45", "1,25", "2,08"]:
    it.append((f"Escribe como fracción irreductible: ${t.replace(',', '{,}')}$", f"${fr(D(t).v)}$"))
ex = [D("1,5") * D("0,4"), D("3,6") / D("0,12"), D("2,25") + D("1,8"), 4 - D("1,35")]
it += [calc(e, forma="dec") for e in ex]
b.seccion("Fracciones y decimales finitos", "", it, cols=2, cols_sol=4)

# 9. Problemas --------------------------------------------------------------
it = [
    (r"Sofía tiene $\$\,30{.}000$. Gasta $\dfrac{2}{5}$ en un libro y $\dfrac{1}{3}$ de lo que le queda en una polera. ¿Cuánto dinero le queda?",
     r"Libro: $\$\,12{.}000$; quedan $\$\,18{.}000$; polera: $\$\,6{.}000$. Le quedan $\$\,12{.}000$."),
    (r"Una botella tiene $1\dfrac{1}{2}$ litros de jugo. ¿Cuántos vasos de $\dfrac{1}{4}$ de litro se pueden llenar?",
     r"$\dfrac{3}{2}:\dfrac{1}{4}=6$ vasos."),
    (r"En un curso de $36$ estudiantes, $\dfrac{5}{9}$ son mujeres. ¿Cuántos hombres hay?",
     r"Mujeres: $20$. Hombres: $16$."),
    (r"Un ciclista recorrió $\dfrac{3}{8}$ de una ruta de $64$ km en la mañana y $\dfrac{1}{4}$ de la ruta en la tarde. ¿Cuántos km le faltan?",
     r"$64\cdot\left(1-\dfrac{3}{8}-\dfrac{1}{4}\right)=64\cdot\dfrac{3}{8}=24$ km."),
    (r"Una receta usa $\dfrac{3}{4}$ de taza de azúcar para $6$ porciones. ¿Cuánta azúcar se necesita para $10$ porciones?",
     r"$\dfrac{3}{4}:6\cdot 10=\dfrac{5}{4}=1\dfrac{1}{4}$ tazas."),
    (r"Un estanque de $240$ litros está a $\dfrac{2}{3}$ de su capacidad. ¿Cuántos litros faltan para llenarlo?",
     r"Tiene $160$ L; faltan $80$ L."),
    (r"Diego camina $\dfrac{5}{6}$ de km al colegio y Martina $0{,}8$ km. ¿Quién camina más? ¿Cuánto más?",
     r"Diego: $\dfrac{5}{6}-\dfrac{4}{5}=\dfrac{1}{30}$ km más."),
    (r"En Puerto Montt llovió $12{,}5$ mm el lunes y $8{,}75$ mm el martes. ¿Cuántos mm llovió en total?", r"$21{,}25$ mm"),
    (r"Un kilo de paltas cuesta $\$\,4{.}800$. ¿Cuánto se paga por $1{,}25$ kg?", r"$4{.}800\cdot 1{,}25=\$\,6{.}000$"),
    (r"Una cinta de $4{,}2$ m se corta en trozos de $0{,}35$ m. ¿Cuántos trozos se obtienen?", r"$4{,}2:0{,}35=12$ trozos."),
]
b.seccion("Problemas en contexto", "Plantea la operación, resuelve y responde con una oración.", it, cols=1, cols_sol=1)

if __name__ == "__main__":
    # verificaciones de los problemas
    assert Q(30000) * (1 - Q(2, 5)) * (1 - Q(1, 3)) == 12000
    assert Q(3, 2) / Q(1, 4) == 6
    assert 64 * (1 - Q(3, 8) - Q(1, 4)) == 24
    assert Q(3, 4) / 6 * 10 == Q(5, 4)
    assert Q(5, 6) - Q(4, 5) == Q(1, 30)
    assert Q("4800") * Q("1.25") == 6000 and Q("4.2") / Q("0.35") == 12
    open("../../salida/fabricas/banco_7b_racionales.tex", "w").write(b.latex())
    print("7B:", b.total(), "ejercicios")
