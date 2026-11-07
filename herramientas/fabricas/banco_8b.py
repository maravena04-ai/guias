"""Banco de ejercicios 8.º básico · Números racionales (con negativos)."""
from fractions import Fraction as Q
from mp import F, D, P, C, NEG, fr, dec
from doc import Banco, calc

b = Banco(r"8.\textsuperscript{o} básico", "Números racionales (OA 2)",
          "Números racionales",
          "Multiplicación y división de números racionales positivos y negativos",
          "OA 2")

# 1. Orden en la recta ------------------------------------------------------
def comp(x, y):
    return "<" if x < y else (">" if x > y else "=")

pares = [(Q(-2, 3), Q(-3, 4)), (Q(-5, 8), Q(1, 2)), (Q(-7, 4), Q(-9, 5)), (Q(-1, 6), Q(-2, 12))]
it = [(rf"Completa con $<$, $>$ o $=$: \; ${fr(x)}\;\square\;{fr(y)}$", f"${fr(x)}{comp(x, y)}{fr(y)}$") for x, y in pares]
c1 = [Q(-1, 2), Q(3, 4), Q(-5, 6), Q(0), Q(1, 3), Q(-4, 3)]
it.append(("Ordena de menor a mayor: \\; $" + ",\\ ".join(fr(x) for x in c1) + "$",
           "$" + "<".join(fr(x) for x in sorted(c1)) + "$"))
it.append((r"Escribe el opuesto y el inverso multiplicativo de: \; a) $-\dfrac{3}{7}$ \quad b) $\dfrac{5}{2}$ \quad c) $-4$",
           r"a) $\dfrac{3}{7}$ y $-\dfrac{7}{3}$ \; b) $-\dfrac{5}{2}$ y $\dfrac{2}{5}$ \; c) $4$ y $-\dfrac{1}{4}$"))
it.append((r"Escribe la fracción de cada punto.\\[2pt]\rectafrac{-2}{1}{4}{-1.75/A,-0.5/B,0.25/C,-1.25/D}{1.7}",
           r"$A=-\dfrac{7}{4}$, \ $B=-\dfrac{1}{2}$, \ $C=\dfrac{1}{4}$, \ $D=-\dfrac{5}{4}$"))
it.append((r"Escribe un número racional entre $-\dfrac{1}{2}$ y $-\dfrac{1}{3}$.",
           r"Por ejemplo $-\dfrac{5}{12}$ (pues $-\dfrac{6}{12}<-\dfrac{5}{12}<-\dfrac{4}{12}$)."))
b.seccion("Orden de racionales en la recta numérica", "Recuerda: $-\\dfrac{a}{b}=\\dfrac{-a}{b}=\\dfrac{a}{-b}$.", it, cols=1, cols_sol=1)

# 2. Adición y sustracción con negativos ------------------------------------
ex = [F(-3, 5) + F(1, 5), F(-2, 3) - F(1, 6), F(5, 4) + F(-7, 6), F(-3, 8) - F(-5, 12),
      F(-1, 2) - F(2, 3) + F(5, 6), D("-2,5") + D("1,75"), D("0,8") - D("3,15"), 2 + F(-9, 4),
      F(-7, 10) - P(F(-1, 5) + F(1, 2)), D("-1,2") - P(D("-0,45"))]
b.seccion("Adición y sustracción de racionales", "Calcula. Expresa los decimales como decimal y las fracciones como fracción irreductible.",
          [calc(e, forma="dec" if i in (5, 6, 9) else "fr") for i, e in enumerate(ex)], cols=2, cols_sol=4)

# 3. Multiplicación ---------------------------------------------------------
ex = [F(-2, 3) * F(9, 4), F(-5, 6) * F(-3, 10), F(7, 8) * F(-4, 21), (-6) * F(5, 9),
      F(-3, 4) * F(-2, 5) * F(-10, 9), F(-1, 2) * F(-1, 2) * F(-1, 2), D("-0,4") * D("2,5"), D("-1,5") * D("-0,6"),
      D("0,25") * F(-8, 3), F(-12, 25) * F(-5, 6) * 3]
b.seccion("Multiplicación de racionales", "Determina primero el signo del resultado y luego simplifica.",
          [calc(e, forma="dec" if i in (6, 7) else "fr") for i, e in enumerate(ex)], cols=3, cols_sol=4)

# 4. División ---------------------------------------------------------------
ex = [F(-4, 5) / F(2, 3), F(9, 10) / F(-3, 5), F(-7, 12) / F(-14, 9), F(-5, 6) / 10,
      (-8) / F(4, 3), D("-1,8") / D("0,6"), D("-4,5") / D("-0,15"), F(-3, 4) / F(1, 2) / F(-3, 8)]
it = [calc(e, forma="dec" if i in (5, 6) else "fr") for i, e in enumerate(ex)]
it.append((r"\mbox{$-\dfrac{2}{3}\cdot\square=\dfrac{4}{9}$}", r"$-\dfrac{2}{3}$"))
it.append((r"\mbox{$\square:\left(-\dfrac{5}{2}\right)=\dfrac{3}{10}$}", r"$-\dfrac{3}{4}$"))
b.seccion("División de racionales", "Multiplica por el inverso multiplicativo del divisor. En los dos últimos, encuentra el número que falta.",
          it, cols=3, cols_sol=4)

# 5. Combinadas -------------------------------------------------------------
ex = [F(-1, 2) + F(3, 4) * F(-2, 3), F(5, 6) - F(-1, 3) / F(2, 9), P(F(-2, 5) + F(1, 2)) * (-10),
      F(3, 4) / P(F(-1, 2) - F(1, 4)), F(-2, 3) * F(9, 4) - F(-1, 2) * F(3, 5),
      P(F(-3, 2)) * P(F(2, 3) - 1) + F(1, 4), C(F(-5, 6) + F(1, 3)) / P(F(-3, 4)),
      D("-0,5") * P(D("1,2") - D("3,2")) + D("0,25"), F(7, 8) - F(3, 4) * P(F(1, 2) - F(5, 6)) / F(-2, 3),
      NEG(F(2, 5)) - F(3, 10) * P(-4)]
b.seccion("Operaciones combinadas", "Respeta la prioridad: paréntesis, multiplicaciones y divisiones, adiciones y sustracciones.",
          [calc(e, forma="dec" if i == 7 else "fr") for i, e in enumerate(ex)], cols=2, cols_sol=4)

# 6. Problemas rutinarios ---------------------------------------------------
it = [
    (r"La temperatura bajó $1{,}5\,^\circ$C cada hora durante $4$ horas. ¿Cuál fue la variación total?",
     r"$4\cdot(-1{,}5)=-6\,^\circ$C"),
    (r"Una deuda de $\$\,45{.}000$ se paga en $\dfrac{1}{3}$ el primer mes y $\dfrac{2}{5}$ del total el segundo. ¿Cuánto queda por pagar?",
     r"$45{.}000\cdot\left(1-\dfrac{1}{3}-\dfrac{2}{5}\right)=\$\,12{.}000$"),
    (r"Un buzo está a $-12{,}6$ m y sube $\dfrac{2}{3}$ de esa profundidad. ¿A qué profundidad queda?",
     r"Sube $8{,}4$ m: queda a $-4{,}2$ m."),
    (r"Una acción perdió $\dfrac{3}{4}$ de peso cada día durante $6$ días. Escribe la variación total como número racional.",
     r"$6\cdot\left(-\dfrac{3}{4}\right)=-\dfrac{9}{2}=-4{,}5$ pesos"),
    (r"El saldo de una cuenta es $-\$\,18{.}000$ y se reparte en partes iguales entre $4$ hermanos. ¿Qué número representa la deuda de cada uno?",
     r"$(-18{.}000):4=-4{.}500$"),
    (r"Un estanque pierde $2{,}4$ litros por hora. ¿Cuál es la variación de agua en $\dfrac{3}{4}$ de hora?",
     r"$\dfrac{3}{4}\cdot(-2{,}4)=-1{,}8$ L"),
    (r"En Punta Arenas la temperatura a las 6:00 era $-3{,}2\,^\circ$C y al mediodía $4{,}6\,^\circ$C. ¿Cuántos grados subió?",
     r"$4{,}6-(-3{,}2)=7{,}8\,^\circ$C"),
    (r"Las variaciones de una ruta fueron $-\dfrac{1}{2}$ km, $+\dfrac{3}{4}$ km y $-\dfrac{5}{8}$ km respecto del nivel inicial. ¿Cuál es el cambio total?",
     r"$-\dfrac{1}{2}+\dfrac{3}{4}-\dfrac{5}{8}=-\dfrac{3}{8}$ km"),
]
b.seccion("Problemas rutinarios", "Escribe la operación con números racionales y responde.", it, cols=1, cols_sol=1)

# 7. No rutinarios ----------------------------------------------------------
it = [
    (r"El producto de dos números racionales es $-\dfrac{3}{4}$. Si uno de ellos es $\dfrac{5}{6}$, ¿cuál es el otro?",
     r"$-\dfrac{3}{4}:\dfrac{5}{6}=-\dfrac{9}{10}$"),
    (r"Sin calcular, decide el signo de $\left(-\dfrac{1}{2}\right)\cdot\left(-\dfrac{2}{3}\right)\cdot\left(-\dfrac{3}{4}\right)\cdots\left(-\dfrac{9}{10}\right)$. Luego calcula su valor.",
     r"Hay $9$ factores negativos: es negativo. Los factores se simplifican en cadena: $-\dfrac{1}{10}$."),
    (r"Valentina afirma: ``dividir por un número entre $0$ y $1$ siempre agranda el resultado''. ¿Es cierto si el dividendo es negativo? Da un ejemplo.",
     r"No: $(-2):\dfrac{1}{2}=-4$, que es menor que $-2$ (aumenta su valor absoluto, no su valor)."),
    (r"Pienso un número, lo multiplico por $-\dfrac{2}{3}$ y le sumo $\dfrac{1}{2}$. Obtengo $-\dfrac{3}{2}$. ¿Qué número pensé?",
     r"$\left(-\dfrac{3}{2}-\dfrac{1}{2}\right):\left(-\dfrac{2}{3}\right)=3$"),
    (r"Encuentra dos números racionales cuya suma sea $\dfrac{1}{6}$ y cuyo producto sea $-\dfrac{1}{6}$.",
     r"$\dfrac{1}{2}$ y $-\dfrac{1}{3}$"),
    (r"\desafio ¿Qué número racional $x$ cumple $\dfrac{x}{-3}+\dfrac{x}{6}=\dfrac{5}{4}$?",
     r"$x\left(-\dfrac{1}{3}+\dfrac{1}{6}\right)=\dfrac{5}{4}\Rightarrow -\dfrac{x}{6}=\dfrac{5}{4}\Rightarrow x=-\dfrac{15}{2}$"),
]
b.seccion("Problemas no rutinarios", "", it, cols=1, cols_sol=1)

if __name__ == "__main__":
    assert 45000 * (1 - Q(1, 3) - Q(2, 5)) == 12000
    assert Q("-12.6") * (1 - Q(2, 3)) == Q("-4.2")
    assert Q(-1, 2) + Q(3, 4) - Q(5, 8) == Q(-3, 8)
    assert (Q(-3, 2) - Q(1, 2)) / Q(-2, 3) == 3
    assert Q(1, 2) + Q(-1, 3) == Q(1, 6) and Q(1, 2) * Q(-1, 3) == Q(-1, 6)
    x = Q(-15, 2); assert x / -3 + x / 6 == Q(5, 4)
    p = Q(1)
    for k in range(1, 10):
        p *= Q(-k, k + 1)
    assert p == Q(-1, 10)
    open("../../salida/fabricas/banco_8b_racionales.tex", "w").write(b.latex())
    print("8B:", b.total(), "ejercicios")
