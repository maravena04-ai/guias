"""8.º básico · Números racionales (positivos y negativos) · ficha + banco, estándar v2."""
from fractions import Fraction as Q
from mp import F, M, D, P, C, NEG, fr, dec
from doc import Banco, calc
from ficha import Ficha

NIVEL = r"8.\textsuperscript{o} básico"
OA_TXT = (r"Utilizar las operaciones de multiplicación y división con los números racionales en el contexto de la resolución de problemas:"
          r"\begin{itemize}\item representándolos en la recta numérica;"
          r"\item involucrando diferentes conjuntos numéricos (fracciones, decimales y números enteros).\end{itemize}")


def cmp_(x, y):
    return "<" if x < y else (">" if x > y else "=")


def V(z):
    return Q(z) if isinstance(z, str) else z


def S(z):
    return dec(Q(z)) if isinstance(z, str) else fr(z)


def cf(e, d, forma="fr"):
    return calc(e, forma=forma) + (d,)


b = Banco(NIVEL, "Números racionales (OA 2)", "Números racionales",
          "Orden, operatoria y problemas con números racionales positivos y negativos", "OA 2")

# 1 --------------------------------------------------------------------
memb = [("-\\dfrac{3}{4}", "\\mathbb{Q}", True), ("-7", "\\mathbb{N}", False), ("-7", "\\mathbb{Q}", True), ("0{,}25", "\\mathbb{Z}", False),
        ("\\dfrac{12}{3}", "\\mathbb{Z}", True), ("-2{,}5", "\\mathbb{Q}", True), ("\\dfrac{0}{5}", "\\mathbb{Q}", True), ("\\dfrac{5}{0}", "\\mathbb{Q}", False)]
it = [(f"Escribe $\\in$ o $\\notin$: \\; ${n}\\ \\square\\ {c}$", "$\\in$" if v else "$\\notin$", "B") for n, c, v in memb]
it += [(r"Escribe $-\dfrac{5}{8}$ de otras dos formas equivalentes usando el signo en el numerador o en el denominador.", r"$\dfrac{-5}{8}=\dfrac{5}{-8}$", "B"),
       (r"¿Es $\dfrac{-6}{-9}$ positivo o negativo? Simplifícalo.", r"Positivo: $\dfrac{2}{3}$", "B"),
       (r"Escribe como fracción irreductible: $-0{,}75$, \ $-1{,}2$, \ $-0{,}05$.", r"$-\dfrac{3}{4}$, \ $-\dfrac{6}{5}$, \ $-\dfrac{1}{20}$", "B"),
       (r"Escribe como decimal: $-\dfrac{7}{4}$, \ $-\dfrac{3}{8}$, \ $\dfrac{-9}{-20}$.", r"$-1{,}75$, \ $-0{,}375$, \ $0{,}45$", "B")]
b.seccion("El conjunto de los números racionales", "Pertenencia y distintas escrituras de un mismo racional.", it, cols=2, cols_sol=4)

# 2 --------------------------------------------------------------------
pares = [(Q(-2, 3), Q(-3, 4), "B"), (Q(-5, 8), Q(1, 2), "B"), (Q(-7, 4), Q(-9, 5), "M"), (Q(-1, 6), Q(-2, 12), "B"), (Q(-4, 5), "-0.8", "M"),
         (Q(3, 7), Q(-3, 7), "B"), (Q(-11, 12), Q(-12, 13), "A"), (Q(-5, 2), "-2.4", "M"), (Q(-1, 3), "-0.3", "M"), (Q(-17, 6), Q(-14, 5), "A")]
it = [(rf"Completa con $<$, $>$ o $=$: \; ${S(x)}\;\square\;{S(y)}$", f"${S(x)}{cmp_(V(x), V(y))}{S(y)}$", d) for x, y, d in pares]
for cj, o in [([Q(-1, 2), Q(3, 4), Q(-5, 6), Q(0), Q(1, 3), Q(-4, 3)], "<"), ([Q(-2, 5), Q(-3, 4), Q(-1, 10), Q(-7, 8), Q(1, 4)], ">"),
              ([Q(-3, 2), "-1.6", Q(-7, 5), "-1.45"], "<"), ([Q(5, 6), "-0.9", Q(-8, 9), "0.8"], ">")]:
    srt = sorted(cj, key=V, reverse=(o == ">"))
    it.append(((f"Ordena de {'menor a mayor' if o == '<' else 'mayor a menor'}: \\; $") + ",\\ ".join(S(x) for x in cj) + "$", "$" + o.join(S(x) for x in srt) + "$", "M"))
it += [(r"Escribe la fracción de cada punto.\\[2pt]\rectafrac{-2}{1}{4}{-1.75/A,-0.5/B,0.25/C,-1.25/D}{1.8}", r"$A=-\dfrac{7}{4}$, $B=-\dfrac{1}{2}$, $C=\dfrac{1}{4}$, $D=-\dfrac{5}{4}$", "B"),
       (r"Escribe la fracción de cada punto.\\[2pt]\rectafrac{-1}{1}{6}{-0.8333/P,-0.3333/Q,0.5/R}{3}", r"$P=-\dfrac{5}{6}$, $Q=-\dfrac{1}{3}$, $R=\dfrac{1}{2}$", "M"),
       (r"Escribe tres racionales entre $-\dfrac{1}{2}$ y $-\dfrac{1}{3}$.", r"Ej.: $-\dfrac{11}{24},\ -\dfrac{10}{24},\ -\dfrac{9}{24}$", "M"),
       (r"¿Qué racional está en la mitad entre $-\dfrac{3}{4}$ y $\dfrac{1}{4}$?", r"$-\dfrac{1}{4}$", "M")]
b.seccion("Orden de racionales en la recta numérica", "Entre dos negativos es mayor el más cercano al cero.", it, cols=1, cols_sol=2)

# 3 --------------------------------------------------------------------
it = []
for q in [Q(-3, 7), Q(5, 2), Q(-4), Q(-1, 9), Q(-3, 5)]:
    it.append((f"Opuesto, inverso multiplicativo y valor absoluto de ${fr(q)}$", f"${fr(-q)}$; \\ ${fr(1/q)}$; \\ ${fr(abs(q))}$", "B"))
it += [(r"¿Qué número racional no tiene inverso multiplicativo? ¿Por qué?", r"El $0$: ningún número multiplicado por $0$ da $1$.", "M"),
       (r"¿Qué números son iguales a su propio inverso multiplicativo?", r"$1$ y $-1$", "A"),
       (r"Calcula $\left|-\dfrac{2}{3}\right|+\left|\dfrac{1}{6}\right|$ y $\left|-\dfrac{2}{3}+\dfrac{1}{6}\right|$. ¿Son iguales?", r"$\dfrac{5}{6}$ y $\dfrac{1}{2}$: no son iguales.", "M"),
       (r"Si $x=-\dfrac{4}{5}$, calcula $-x$, \ $\dfrac{1}{x}$ \ y \ $-\dfrac{1}{x}$.", r"$\dfrac{4}{5}$; \ $-\dfrac{5}{4}$; \ $\dfrac{5}{4}$", "M"),
       (r"Indica V o F: a) el opuesto de un negativo es positivo; b) el inverso de un negativo es positivo; c) $|q|\ge q$ para todo $q$.", r"a) V \; b) F \; c) V", "M")]
b.seccion("Opuesto, inverso multiplicativo y valor absoluto", "", it, cols=1, cols_sol=1)

# 4 --------------------------------------------------------------------
ex = [(F(-3, 5) + F(1, 5), "B"), (F(-2, 7) - F(3, 7), "B"), (F(-2, 3) - F(1, 6), "B"), (F(5, 4) + F(-7, 6), "B"), (F(-3, 8) - F(-5, 12), "M"),
      (F(-1, 2) - F(2, 3) + F(5, 6), "M"), (2 + F(-9, 4), "B"), (F(-7, 10) - P(F(-1, 5) + F(1, 2)), "M"), (F(-5, 6) - F(-1, 4) - F(1, 3), "M"),
      (M(1, 1, 2, -1) + M(2, 3, 4), "M"), (M(3, 1, 3, -1) - M(1, 1, 2), "M"), (F(-1, 2) + F(-1, 3) + F(-1, 6), "B"),
      (D("-2,5") + D("1,75"), "B"), (D("0,8") - D("3,15"), "B"), (D("-1,2") - D("-0,45"), "M"), (D("-4,6") + D("-1,08") - D("-2,7"), "M"),
      (F(3, 4) - C(F(-1, 2) - P(F(1, 3) - F(5, 6))), "A"), (NEG(P(F(-2, 5) + F(1, 10))) - F(7, 10), "A"), (F(-5, 12) + F(7, 18) - F(-1, 4), "A"),
      (D("-0,5") + F(3, 4) - D("1,25"), "A")]
b.seccion("Adición y sustracción de racionales", "Calcula. Usa fracción irreductible o decimal según los datos.",
          [cf(e, d, "dec" if i in (12, 13, 14, 15, 19) else "fr") for i, (e, d) in enumerate(ex)], cols=3, cols_sol=5)

# 5 --------------------------------------------------------------------
ex = [(F(-2, 3) * F(9, 4), "B"), (F(-5, 6) * F(-3, 10), "B"), (F(7, 8) * F(-4, 21), "B"), ((-6) * F(5, 9), "B"), (F(-12, 25) * F(-5, 6) * 3, "M"),
      (F(-3, 4) * F(-2, 5) * F(-10, 9), "M"), (F(-1, 2) * F(-1, 2) * F(-1, 2), "B"), (M(2, 1, 2, -1) * M(3, 1, 5), "M"), (M(1, 1, 3, -1) * M(1, 1, 2, -1), "M"),
      (D("-0,4") * D("2,5"), "B"), (D("-1,5") * D("-0,6"), "B"), (D("0,25") * F(-8, 3), "M"), (D("-1,2") * D("-0,5") * D("-10"), "M"),
      (F(-1, 2) * F(2, 3) * F(-3, 4) * F(4, 5) * F(-5, 6), "A"), (F(18, 14) * F(4, 9) * F(-7, 2) * F(3, 8), "A"), (P(F(-2, 3)) * P(F(-2, 3) + 1), "A")]
b.seccion("Multiplicación de racionales", "Determina primero el signo y luego simplifica.",
          [cf(e, d, "dec" if i in (9, 10, 12) else "fr") for i, (e, d) in enumerate(ex)], cols=3, cols_sol=5)

# 6 --------------------------------------------------------------------
ex = [(F(-4, 5) / F(2, 3), "B"), (F(9, 10) / F(-3, 5), "B"), (F(-7, 12) / F(-14, 9), "B"), (F(-5, 6) / 10, "B"), ((-8) / F(4, 3), "B"),
      (F(15, 2) / F(-3, 5), "B"), (M(1, 3, 5, -1) / M(2, 2, 3), "M"), (F(-18, 14) / F(4, 9) / F(-7, 2), "M"), (F(-1, 2) / F(2, 3) / F(-3, 4), "M"),
      (D("-1,8") / D("0,6"), "B"), (D("-4,5") / D("-0,15"), "M"), (D("7,2") / D("-0,9"), "B"), (D("-0,36") / D("-1,2"), "M"),
      (P(F(-3, 4) + F(1, 6)) / F(-7, 12), "A")]
it = [cf(e, d, "dec" if i in (9, 10, 11, 12) else "fr") for i, (e, d) in enumerate(ex)]
it += [(r"\mbox{$-\dfrac{2}{3}\cdot\square=\dfrac{4}{9}$}", r"$-\dfrac{2}{3}$", "A"), (r"\mbox{$\square:\left(-\dfrac{5}{2}\right)=\dfrac{3}{10}$}", r"$-\dfrac{3}{4}$", "A")]
b.seccion("División de racionales", "Multiplica por el inverso multiplicativo del divisor.", it, cols=3, cols_sol=5)

# 7 --------------------------------------------------------------------
ex = [(F(-1, 2) + F(3, 4) * F(-2, 3), "M"), (F(5, 6) - F(-1, 3) / F(2, 9), "M"), (P(F(-2, 5) + F(1, 2)) * (-10), "M"), (F(3, 4) / P(F(-1, 2) - F(1, 4)), "M"),
      (F(-2, 3) * F(9, 4) - F(-1, 2) * F(3, 5), "M"), (P(F(-3, 2)) * P(F(2, 3) - 1) + F(1, 4), "M"), (C(F(-5, 6) + F(1, 3)) / P(F(-3, 4)), "A"),
      (D("-0,5") * P(D("1,2") - D("3,2")) + D("0,25"), "M"), (F(7, 8) - F(3, 4) * P(F(1, 2) - F(5, 6)) / F(-2, 3), "A"),
      (NEG(F(2, 5)) - F(3, 10) * P(-4), "M"), (C(F(1, 2) - F(3, 4)) * C(F(-2, 3) - F(1, 3)) - F(1, 4), "A"), (F(-3, 5) / F(9, 10) + F(2, 3) * P(F(-1, 2)), "A"),
      (P(D("-1,5") + D("0,25")) / D("-0,5"), "A"), (F(1, 2) - C(F(-1, 3) - P(F(1, 4) - F(1, 2))) * 12, "A")]
b.seccion("Operaciones combinadas", "Respeta la prioridad de las operaciones.",
          [cf(e, d, "dec" if i in (7, 12) else "fr") for i, (e, d) in enumerate(ex)], cols=2, cols_sol=4)


# 7b -------------------------------------------------------------------
it = [(r"\mbox{$\square+\left(-\dfrac{2}{5}\right)=\dfrac{3}{10}$}", r"$\dfrac{7}{10}$", "M"), (r"\mbox{$-\dfrac{3}{4}-\square=\dfrac{1}{2}$}", r"$-\dfrac{5}{4}$", "M"),
      (r"\mbox{$\square\cdot\left(-\dfrac{6}{7}\right)=\dfrac{3}{14}$}", r"$-\dfrac{1}{4}$", "M"), (r"\mbox{$\left(-\dfrac{9}{4}\right):\square=-3$}", r"$\dfrac{3}{4}$", "M"),
      (r"\mbox{$-1{,}5+\square=-4{,}2$}", r"$-2{,}7$", "B"), (r"\mbox{$\square\cdot(-0{,}4)=1{,}2$}", r"$-3$", "B"),
      (r"\mbox{$\square:(-2{,}5)=-0{,}8$}", r"$2$", "M"), (r"\mbox{$\dfrac{2}{3}-\square=-\dfrac{5}{6}$}", r"$\dfrac{3}{2}$", "M"),
      (r"\mbox{$\left(\square-\dfrac{1}{2}\right)\cdot4=-1$}", r"$\dfrac{1}{4}$", "A"), (r"\mbox{$-\dfrac{1}{3}\cdot\square+\dfrac{1}{2}=0$}", r"$\dfrac{3}{2}$", "A")]
b.seccion("Número que falta", "Encuentra el número racional que completa cada igualdad.", it, cols=2, cols_sol=5)
it = [(r"Calcula mentalmente $(-0{,}5)\cdot48$.", r"$-24$", "B"), (r"Calcula mentalmente $(-36):(-0{,}25)$.", r"$144$", "M"),
      (r"Estima $(-2{,}98)\cdot(4{,}02)$ y luego calcula.", r"$\approx-12$; exacto $-11{,}9796$", "M"), (r"¿Cuánto es la cuarta parte de $-\dfrac{8}{9}$?", r"$-\dfrac{2}{9}$", "B"),
      (r"¿Cuánto es el doble del opuesto de $-\dfrac{3}{10}$?", r"$\dfrac{3}{5}$", "B"), (r"¿Qué fracción de $-12$ es $-9$?", r"$\dfrac{3}{4}$", "M"),
      (r"Calcula $-\dfrac{3}{8}$ de $-64$.", r"$24$", "B"), (r"Distancia en la recta entre $-\dfrac{5}{6}$ y $\dfrac{2}{3}$.", r"$\dfrac{3}{2}$", "M"),
      (r"Distancia entre $-2{,}75$ y $-0{,}4$.", r"$2{,}35$", "M"), (r"Punto medio entre $-1{,}6$ y $0{,}9$.", r"$-0{,}35$", "M")]
b.seccion("Cálculo mental, estimación y distancias", "", it, cols=2, cols_sol=3)

# 8 --------------------------------------------------------------------
it = [
    (r"Representa con un número racional: a) bajó $2{,}5\,^\circ$C; b) deuda de $\$\,1{.}250{,}5$; c) $\dfrac{3}{4}$ m bajo el nivel del mar; d) subió $0{,}3$ puntos.", r"a) $-2{,}5$ \; b) $-1{.}250{,}5$ \; c) $-\dfrac{3}{4}$ \; d) $+0{,}3$"),
    (r"¿Qué significa que la variación del precio de un producto sea $-\dfrac{1}{5}$ de su valor?", r"Que bajó un quinto (un $20\%$) de su valor."),
    (r"Inventa una situación que se represente con $4\cdot(-1{,}5)$ y resuélvela.", r"Ej.: la temperatura baja $1{,}5^\circ$ cada hora durante $4$ h: $-6^\circ$."),
    (r"Inventa una situación que se represente con $(-12):\dfrac{3}{4}$.", r"Ej.: una deuda de $12$ mil se paga en cuotas de $\dfrac{3}{4}$ mil: $16$ cuotas ($-16$ como variación)."),
    (r"En $-\dfrac{1}{2}-\left(-\dfrac{3}{4}\right)$, explica qué indica cada signo $-$.", r"1.º número negativo; 2.º resta; 3.º número negativo. Resultado: $\dfrac{1}{4}$."),
    (r"Une cada situación con su expresión: a) pierdo $\dfrac{1}{3}$ de $\$\,9{.}000$; b) mitad de una deuda de $\$\,9{.}000$; c) tres pérdidas de $\$\,1{,}5$ mil. \ (i) $3\cdot(-1{,}5)$ \ (ii) $\dfrac{1}{3}\cdot(-9{.}000)$ \ (iii) $(-9{.}000):2$", r"a)–(ii), b)–(iii), c)–(i)"),
]
b.seccion("Significado del signo según el contexto", "", [x + ("M",) for x in it], cols=1, cols_sol=1)

# 9 --------------------------------------------------------------------
it = [
    (r"La temperatura bajó $1{,}5\,^\circ$C cada hora durante $4$ horas. ¿Cuál fue la variación total?", r"$4\cdot(-1{,}5)=-6\,^\circ$C"),
    (r"Una deuda de $\$\,45{.}000$ se paga $\dfrac{1}{3}$ el primer mes y $\dfrac{2}{5}$ del total el segundo. ¿Cuánto falta?", r"$\$\,12{.}000$"),
    (r"Un buzo está a $-12{,}6$ m y sube $\dfrac{2}{3}$ de esa profundidad. ¿A qué profundidad queda?", r"$-4{,}2$ m"),
    (r"El saldo de una cuenta es $-\$\,18{.}000$ y se reparte entre $4$ hermanos. ¿Qué racional representa la deuda de cada uno?", r"$-4{.}500$"),
    (r"Un estanque pierde $2{,}4$ L por hora. ¿Cuál es la variación en $\dfrac{3}{4}$ de hora?", r"$-1{,}8$ L"),
    (r"En Punta Arenas la temperatura a las 6:00 era $-3{,}2\,^\circ$C y al mediodía $4{,}6\,^\circ$C. ¿Cuántos grados subió?", r"$7{,}8\,^\circ$C"),
    (r"Las variaciones de una ruta fueron $-\dfrac{1}{2}$ km, $+\dfrac{3}{4}$ km y $-\dfrac{5}{8}$ km. ¿Cuál es el cambio total?", r"$-\dfrac{3}{8}$ km"),
    (r"Una acción baja $\dfrac{3}{4}$ de peso cada día durante $6$ días. ¿Cuál es la variación total?", r"$-4{,}5$ pesos"),
    (r"Un submarino a $-84{,}5$ m sube a la superficie en $5$ etapas iguales. ¿Cuánto sube en cada etapa?", r"$16{,}9$ m"),
    (r"Las temperaturas de $4$ días fueron $-2{,}5$; $1{,}5$; $-3{,}25$ y $0{,}25\,^\circ$C. ¿Cuál fue el promedio?", r"$-1\,^\circ$C"),
    (r"Una botella de $1{,}5$ L se reparte en vasos de $\dfrac{3}{10}$ L. ¿Cuántos vasos se llenan?", r"$5$"),
    (r"Un congelador está a $4\,^\circ$C y baja $\dfrac{5}{2}\,^\circ$C cada $10$ minutos. ¿Qué temperatura tiene a los $40$ minutos?", r"$-6\,^\circ$C"),
]
b.seccion("Problemas rutinarios", "Escribe la operación con racionales y responde.", [x + ("M",) for x in it], cols=1, cols_sol=1)

# 10 -------------------------------------------------------------------
it = [
    (r"El producto de dos racionales es $-\dfrac{3}{4}$. Si uno es $\dfrac{5}{6}$, ¿cuál es el otro?", r"$-\dfrac{9}{10}$"),
    (r"Sin calcular, decide el signo de $\left(-\dfrac{1}{2}\right)\left(-\dfrac{2}{3}\right)\cdots\left(-\dfrac{9}{10}\right)$ y luego calcula su valor.", r"Negativo ($9$ factores): $-\dfrac{1}{10}$."),
    (r"Valentina dice: ``dividir por un número entre $0$ y $1$ siempre agranda el resultado''. ¿Vale con dividendos negativos?", r"No: $(-2):\dfrac{1}{2}=-4<-2$."),
    (r"Pienso un número, lo multiplico por $-\dfrac{2}{3}$ y le sumo $\dfrac{1}{2}$. Obtengo $-\dfrac{3}{2}$. ¿Qué número pensé?", r"$3$"),
    (r"Encuentra dos racionales cuya suma sea $\dfrac{1}{6}$ y cuyo producto sea $-\dfrac{1}{6}$.", r"$\dfrac{1}{2}$ y $-\dfrac{1}{3}$"),
    (r"\desafio ¿Qué racional $x$ cumple $\dfrac{x}{-3}+\dfrac{x}{6}=\dfrac{5}{4}$?", r"$x=-\dfrac{15}{2}$"),
    (r"Si $a<0$ y $b>0$, indica el signo de: $a\cdot b$, \ $\dfrac{a}{b}$, \ $b-a$, \ $a-b$, \ $\dfrac{1}{a}$.", r"$-,\ -,\ +,\ -,\ -$"),
    (r"\desafio Un número racional se multiplica por su inverso y al resultado se le resta su opuesto. Se obtiene $\dfrac{3}{2}$. ¿Cuál es el número?", r"$1-(-x)=\dfrac{3}{2}\Rightarrow x=\dfrac{1}{2}$"),
]
b.seccion("Problemas no rutinarios y desafíos", "", [x + ("A",) for x in it], cols=1, cols_sol=1)
b.guardar("banco_8b_racionales")

# ============================================================ FICHA
f = Ficha(r"$8^\circ$ Básico", r"Números Racionales ($\mathbb{Q}$)", "2", OA_TXT, r"$8^\circ$ básico",
          ["Reconocen y escriben números racionales como fracciones y decimales, positivos y negativos.",
           "Ordenan racionales y los ubican en la recta numérica.", "Determinan el opuesto, el inverso multiplicativo y el valor absoluto.",
           "Suman y restan racionales con distinto signo.", "Multiplican y dividen racionales aplicando la regla de los signos.",
           "Resuelven operaciones combinadas y problemas en contexto."],
          r"El conjunto de los \textbf{números racionales $(\mathbb{Q})$} está formado por todos los números que pueden escribirse como $\dfrac{a}{b}$, con $a,b\in\mathbb{Z}$ y $b\neq0$.\[\mathbb{Q}=\left\{\dfrac{a}{b}\ \Big/\ a,b\in\mathbb{Z},\ b\neq0\right\}\qquad\mathbb{N}\subset\mathbb{Z}\subset\mathbb{Q}\]",
          r"$\dfrac{1}{2}$ \ ; \ $-\dfrac{4}{3}$ \ ; \ $5=\dfrac{5}{1}$ \ ; \ $-0{,}25=-\dfrac{1}{4}$ \ ; \ $0$",
          oa_guia=r"Resolver multiplicaciones y divisiones de números racionales positivos y negativos aplicando la regla de los signos, en el contexto de la resolución de problemas.")
f.sub("Escritura de un racional negativo", r"El signo negativo puede ubicarse delante de la fracción, en el numerador o en el denominador: las tres escrituras representan el mismo número.",
      recordemos=r"\ro{-}\dfrac{a}{b}=\dfrac{\ro{-}a}{b}=\dfrac{a}{\ro{-}b}\qquad\qquad\dfrac{-a}{-b}=\dfrac{a}{b}",
      ejemplos=[r"$-\dfrac{3}{4}=\dfrac{-3}{4}=\dfrac{3}{-4}=\ro{-0{,}75}$", r"$\dfrac{-6}{-9}=\ro{\dfrac{2}{3}}$"],
      instr="Escribir como fracción irreductible y como decimal.", ejercicios=[r"$\dfrac{-9}{12}$", r"$\dfrac{14}{-8}$", r"$\dfrac{-3}{-15}$", r"$-\dfrac{18}{24}$", r"$-1{,}2$", r"$-0{,}05$"], cols=3)
f.sub("Orden en la recta numérica", r"Los negativos se ubican a la izquierda del $0$. Es mayor el que está más a la derecha; entre dos negativos, es mayor el de \textbf{menor valor absoluto}.",
      extra=r"\begin{center}\rectafrac{-2}{1}{4}{-1.25/-\dfrac{5}{4},-0.5/-\dfrac{1}{2},0.75/\dfrac{3}{4}}{2.6}\end{center}",
      ejemplos=[r"$-\dfrac{2}{3}$ y $-\dfrac{3}{4}$: \ $-\dfrac{8}{12}>-\dfrac{9}{12}$, entonces $\ro{-\dfrac{2}{3}>-\dfrac{3}{4}}$.",
                r"Ordenar $-\dfrac{1}{2},\ \dfrac{1}{3},\ -\dfrac{5}{6},\ 0$: \ $\ro{-\dfrac{5}{6}<-\dfrac{1}{2}<0<\dfrac{1}{3}}$"],
      instr=r"Escribir $<$, $>$ o $=$.",
      ejercicios=[r"$-\dfrac{7}{18}\ \square\ \dfrac{-1}{18}$", r"$-\dfrac{9}{8}\ \square\ -\dfrac{2}{5}$", r"$-\dfrac{7}{4}\ \square\ -\dfrac{11}{7}$", r"$\dfrac{1}{3}\ \square\ -\dfrac{5}{3}$",
                  r"$-\dfrac{1}{12}\ \square\ -\dfrac{2}{21}$", r"$-\dfrac{1}{8}\ \square\ \dfrac{7}{983}$", r"$-0{,}8\ \square\ -\dfrac{4}{5}$", r"$-\dfrac{5}{2}\ \square\ -2{,}4$"])
f.sub("Opuesto, inverso multiplicativo y valor absoluto", r"El \textbf{opuesto} de $q$ es $-q$ (suman $0$). El \textbf{inverso multiplicativo} de $q\neq0$ es $\dfrac{1}{q}$ (multiplican $1$). El \textbf{valor absoluto} es la distancia al $0$.",
      formula=r"q+(-q)=0\qquad q\cdot\dfrac{1}{q}=1\qquad\left(\dfrac{a}{b}\right)^{-1}=\dfrac{b}{a}",
      ejemplos=[r"$q=-\dfrac{3}{7}$: opuesto $\ro{\dfrac{3}{7}}$; inverso $\ro{-\dfrac{7}{3}}$; valor absoluto $\ro{\dfrac{3}{7}}$."],
      instr="Escribir opuesto, inverso y valor absoluto.", ejercicios=[r"$\dfrac{5}{2}$", r"$-4$", r"$-\dfrac{1}{9}$", r"$-0{,}6$", r"$\dfrac{-8}{-3}$", r"$1$"], cols=3)
f.sub("Adición y sustracción", r"Se igualan denominadores como en las fracciones positivas y los numeradores se operan como \textbf{números enteros}. Restar es sumar el opuesto.",
      formula=r"\dfrac{a}{b}-\left(-\dfrac{c}{d}\right)=\dfrac{a}{b}+\dfrac{c}{d}=\dfrac{a\cdot d+c\cdot b}{b\cdot d}",
      ejemplos=[r"$-\dfrac{2}{3}+\dfrac{1}{4}=\dfrac{-8+3}{12}=\ro{-\dfrac{5}{12}}$", r"$-\dfrac{1}{2}-\left(-\dfrac{3}{5}\right)=\dfrac{-5+6}{10}=\ro{\dfrac{1}{10}}$",
                r"$-2{,}5+1{,}75=-(2{,}50-1{,}75)=\ro{-0{,}75}$"],
      instr="Resolver.", ejercicios=[F(-3, 5) + F(1, 5), F(-2, 3) - F(1, 6), F(5, 4) + F(-7, 6), F(-3, 8) - F(-5, 12), F(-1, 2) - F(2, 3) + F(5, 6), 2 + F(-9, 4),
                                     D("0,8") - D("3,15"), D("-1,2") - D("-0,45")])
f.sub("Multiplicación de racionales", r"Se multiplican numeradores y denominadores; el \textbf{signo} sigue la regla de los enteros. Si hay una cantidad \textbf{par} de factores negativos el resultado es positivo; si es \textbf{impar}, negativo.",
      recuadro=("Regla de los signos:", r"(+)\cdot(+)=+\qquad(-)\cdot(-)=+\qquad(+)\cdot(-)=-\qquad(-)\cdot(+)=-"),
      ejemplos=[r"$-\dfrac{2}{3}\cdot\dfrac{9}{4}=-\dfrac{\ro{\cancel{2}}\,1}{\az{\cancel{3}}\,1}\cdot\dfrac{\az{\cancel{9}}\,3}{\ro{\cancel{4}}\,2}=\ro{-\dfrac{3}{2}}$",
                r"$\left(-\dfrac{5}{6}\right)\cdot\left(-\dfrac{3}{10}\right)=\ro{\dfrac{1}{4}}$ \quad (igual signo)", r"$(-0{,}4)\cdot2{,}5=\ro{-1}$"],
      instr="Multiplicar y simplificar.", ejercicios=[F(3, 7) * F(14, 12) * F(-1, 3), F(-4, 9) * F(15, 2) * F(-3, 5), (-6) * F(5, 9), F(18, 14) * F(4, 9) * F(-7, 2) * F(3, 8),
                                                        M(2, 1, 2, -1) * M(3, 1, 5), D("-1,5") * D("-0,6"), F(-1, 2) * F(-1, 2) * F(-1, 2), D("0,25") * F(-8, 3)])
f.sub("División de racionales", r"Dividir es multiplicar por el \textbf{inverso multiplicativo} del divisor; el signo sigue la misma regla.",
      formula=r"\dfrac{a}{b}:\dfrac{c}{d}=\dfrac{a}{b}\cdot\dfrac{d}{c}",
      ejemplos=[r"$-\dfrac{4}{5}:\dfrac{2}{3}=-\dfrac{4}{5}\cdot\az{\dfrac{3}{2}}=\ro{-\dfrac{6}{5}}$", r"$\dfrac{9}{10}:\left(-\dfrac{3}{5}\right)=\dfrac{9}{10}\cdot\az{\left(-\dfrac{5}{3}\right)}=\ro{-\dfrac{3}{2}}$",
                r"$(-1{,}8):0{,}6=(-18):6=\ro{-3}$"],
      instr="Dividir y simplificar.", ejercicios=[F(15, 2) / F(-3, 5), F(-7, 12) / F(-14, 9), F(-5, 6) / 10, F(-18, 14) / F(4, 9) / F(-7, 2), M(1, 3, 5, -1) / M(2, 2, 3),
                                                  D("-4,5") / D("-0,15"), D("7,2") / D("-0,9"), r"$-\dfrac{2}{3}\cdot\square=\dfrac{4}{9}$"])
f.sub("Operaciones combinadas", r"Prioridad: \textbf{1)} paréntesis, \textbf{2)} multiplicaciones y divisiones de izquierda a derecha, \textbf{3)} adiciones y sustracciones.",
      ejemplos=[r"$-\dfrac{1}{2}+\az{\dfrac{3}{4}\cdot\left(-\dfrac{2}{3}\right)}=-\dfrac{1}{2}+\az{\left(-\dfrac{1}{2}\right)}=\ro{-1}$",
                r"$\ro{\left(-\dfrac{2}{5}+\dfrac{1}{2}\right)}\cdot(-10)=\dfrac{1}{10}\cdot(-10)=\ro{-1}$"],
      instr="Resolver.", ejercicios=[F(5, 6) - F(-1, 3) / F(2, 9), F(3, 4) / P(F(-1, 2) - F(1, 4)), F(-2, 3) * F(9, 4) - F(-1, 2) * F(3, 5),
                                     D("-0,5") * P(D("1,2") - D("3,2")) + D("0,25"), C(F(-5, 6) + F(1, 3)) / P(F(-3, 4)), NEG(F(2, 5)) - F(3, 10) * P(-4)])
f.problemas(r"En Punta Arenas la temperatura a las 6:00 era $-3{,}2\,^\circ$C y subió $\dfrac{3}{4}$ de grado por hora hasta las 10:00. ¿Qué temperatura marcaba?",
            [r"Se pide la temperatura a las 10:00.", r"Datos: $-3{,}2\,^\circ$C; sube $0{,}75\,^\circ$C por hora durante $4$ h.",
             r"$-3{,}2+4\cdot0{,}75=-3{,}2+3=-0{,}2\,^\circ$C.", r"De $-3{,}2$ a $-0{,}2$ hay $3$ grados y $3:4=0{,}75$ \checkmark. Marcaba \ro{$-0{,}2\,^\circ$C}."],
            [r"¿Qué número sumado a $-\dfrac{5}{8}$ da $\dfrac{3}{2}$?", r"La suma de tres fracciones es $\dfrac{3}{5}$; dos son $\dfrac{3}{7}$ y $-\dfrac{1}{4}$. ¿Cuál es la tercera?",
             r"Un buzo está a $-12{,}6$ m y sube $\dfrac{2}{3}$ de esa profundidad. ¿Dónde queda?", r"Un saldo de $-\$\,18{.}000$ se reparte entre $4$ hermanos. ¿Cuánto debe cada uno?",
             r"Un estanque pierde $2{,}4$ L por hora. ¿Cuál es la variación en $\dfrac{3}{4}$ de hora?", r"El producto de dos racionales es $-\dfrac{3}{4}$ y uno es $\dfrac{5}{6}$. ¿Cuál es el otro?",
             r"Pienso un número, lo multiplico por $-\dfrac{2}{3}$, le sumo $\dfrac{1}{2}$ y obtengo $-\dfrac{3}{2}$. ¿Qué número pensé?",
             r"Las temperaturas de $4$ días fueron $-2{,}5$; $1{,}5$; $-3{,}25$ y $0{,}25\,^\circ$C. ¿Cuál fue el promedio?"])
f.guardar("ficha_8b_racionales")

if __name__ == "__main__":
    assert (Q("-2.5") + Q("1.5") + Q("-3.25") + Q("0.25")) / 4 == -1 and Q("-84.5") / 5 == Q("-16.9")
    assert 4 - Q(5, 2) * 4 == -6 and Q("1.5") / Q(3, 10) == 5 and Q("-12.6") * Q(1, 3) == Q("-4.2")
    x = Q(-15, 2); assert x / -3 + x / 6 == Q(5, 4)
