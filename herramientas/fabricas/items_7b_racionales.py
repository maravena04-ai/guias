"""Banco de ítems 7° básico: fracciones y decimales positivos (OA 2 y OA 3).
Distractores construidos a partir de los errores de los recuadros ¡Importante! de la ficha; las alternativas se calculan y se verifican."""
from fractions import Fraction as Q
from mp import fr, mixto, num, dec
from items import BancoItems

R = ["Representaciones de una fracción", "Amplificación y simplificación", "Comparación y orden de fracciones",
     "Fracciones impropias y números mixtos", "Fracciones en la recta numérica", "Adición y sustracción de fracciones",
     "Multiplicación de fracciones", "División de fracciones", "Fracciones y decimales", "Operaciones con decimales",
     "Operaciones combinadas", "Resolución de problemas"]
REP, EQ, ORD, MIX, RECTA, SUMA, MULT, DIV, FD, DEC, COMB, PROB = R


def m(x):
    return f"${fr(Q(x))}$"


def mx(x):
    return f"${mixto(Q(x))}$"


def d(x):
    return f"${dec(Q(x))}$"


def ingenua(a, b, op="+"):
    """Error típico: opera numerador con numerador y denominador con denominador."""
    a, b = Q(a), Q(b)
    if op == "+":
        return Q(a.numerator + b.numerator, a.denominator + b.denominator)
    return Q(a.numerator - b.numerator, a.denominator - b.denominator)


B = BancoItems(r"7.\textsuperscript{o} básico", "7B", "Fracciones y decimales positivos", "Fracciones y decimales",
               "OA 2 y OA 3", "7B-RAC", semilla=7)

# ------------------------------------------------------------------ I. Selección múltiple
B.sm(REP, "B", r"¿Qué fracción del círculo está pintada?", m(Q(3, 8)),
     [(m(Q(5, 8)), "considera la parte no pintada"), (m(Q(3, 5)), "compara partes pintadas con no pintadas"), (m(Q(8, 3)), "invierte numerador y denominador")],
     extra=r"\fcirc{8}{3}")
B.sm(REP, "B", r"En un curso de $32$ estudiantes, $12$ son mujeres. ¿Qué fracción del curso son hombres?", m(Q(20, 32)),
     [(m(Q(12, 32)), "calcula la fracción de mujeres"), (m(Q(20, 12)), "compara hombres con mujeres (parte con parte)"), (m(Q(12, 20)), "compara mujeres con hombres (parte con parte)")])
B.sm(REP, "M", r"¿Qué barra representa $\dfrac{3}{4}$?", r"\fbarra{4}{3}",
     [(r"\fbarra{7}{3}", "pinta $3$ partes y deja $4$ sin pintar: usa el denominador como partes no pintadas"),
      (r"\fbarra{4}{1}", "pinta la parte que falta para completar el entero"), (r"\fbarra{3}{1}", "representa $\\frac13$: intercambia los papeles de los números")])
B.sm(EQ, "B", r"¿Cuál fracción es equivalente a $\dfrac{2}{3}$?", r"$\dfrac{8}{12}$",
     [(r"$\dfrac{4}{5}$", "suma $2$ al numerador y al denominador (sumar no da fracciones equivalentes)"),
      (r"$\dfrac{6}{7}$", "suma $4$ al numerador y al denominador"), (r"$\dfrac{3}{2}$", "invierte la fracción")])
assert Q(8, 12) == Q(2, 3)
B.sm(EQ, "B", r"Al simplificar $\dfrac{36}{45}$ hasta su forma irreductible se obtiene:", m(Q(36, 45)),
     [(r"$\dfrac{12}{15}$", "simplifica solo por $3$: la fracción aún no es irreductible"), (r"$\dfrac{3}{5}$", "divide el numerador por $12$ y el denominador por $9$ (números distintos)"),
      (m(Q(45, 36)), "invierte la fracción")])
assert 36 // 12 == 3 and 45 // 9 == 5
B.sm(EQ, "M", r"¿Qué número falta en $\dfrac{3}{8}=\dfrac{\square}{56}$?", "$21$",
     [("$51$", "suma $48$ (lo que aumentó el denominador) al numerador"), ("$7$", "calcula el factor $56:8=7$ y olvida multiplicar"), ("$24$", "multiplica $3\\cdot8$")])
assert Q(21, 56) == Q(3, 8)
B.sm(EQ, "M", r"¿Cuál de los siguientes números \underline{no} es equivalente a $0{,}75$?", r"$\dfrac{7}{5}$",
     [(r"$\dfrac{3}{4}$", "sí es equivalente: $0{,}75=\\frac{75}{100}=\\frac34$"), (r"$\dfrac{6}{8}$", "sí es equivalente: $\\frac68=\\frac34$"),
      (r"$\dfrac{75}{100}$", "sí es equivalente: es la lectura directa del decimal")])
B.sm(ORD, "B", r"¿Cuál de las siguientes fracciones es la mayor?", m(Q(5, 6)),
     [(m(Q(5, 9)), "cree que con igual numerador es mayor la de mayor denominador"), (m(Q(5, 8)), "no compara: con igual numerador, menor denominador da partes más grandes"),
      (m(Q(5, 7)), "elige una fracción intermedia sin comparar")])
B.sm(ORD, "M", r"¿Cuál es el orden de menor a mayor de $\dfrac{2}{3}$, $\dfrac{3}{4}$ y $\dfrac{5}{8}$?", r"$\dfrac{5}{8}<\dfrac{2}{3}<\dfrac{3}{4}$",
     [(r"$\dfrac{2}{3}<\dfrac{3}{4}<\dfrac{5}{8}$", "ordena según los numeradores"), (r"$\dfrac{5}{8}<\dfrac{3}{4}<\dfrac{2}{3}$", "cree que a mayor denominador, menor fracción"),
      (r"$\dfrac{3}{4}<\dfrac{2}{3}<\dfrac{5}{8}$", "ordena de mayor a menor")])
assert Q(5, 8) < Q(2, 3) < Q(3, 4)
B.sm(ORD, "A", r"Ana comió $\dfrac{3}{8}$ de una pizza y Bruno $\dfrac{2}{5}$ de otra pizza igual. ¿Quién comió más y cuánto más?",
     r"Bruno, $\dfrac{1}{40}$ de pizza más.",
     [(r"Ana, $\dfrac{1}{40}$ de pizza más.", "compara los numeradores ($3>2$)"), (r"Bruno, $\dfrac{1}{3}$ de pizza más.", "resta numeradores y denominadores por separado"),
      (r"Ana, $\dfrac{1}{3}$ de pizza más.", "compara numeradores y resta numeradores y denominadores")])
assert Q(2, 5) - Q(3, 8) == Q(1, 40) and ingenua(Q(3, 8), Q(2, 5), "-") == Q(1, 3)
B.sm(MIX, "B", r"La fracción $\dfrac{17}{5}$ escrita como número mixto es:", mx(Q(17, 5)),
     [(r"$2\dfrac{3}{5}$", "intercambia el cociente y el resto de $17:5$"), (r"$3\dfrac{2}{17}$", "usa el dividendo como denominador"), (r"$3{,}2$", "escribe el cociente, una coma y el resto")])
B.sm(MIX, "M", r"El número mixto $4\dfrac{3}{7}$ escrito como fracción impropia es:", m(Q(31, 7)),
     [(m(Q(19, 7)), "multiplica el entero por el numerador y suma el denominador ($4\\cdot3+7$)"), (r"$\dfrac{43}{7}$", "escribe las cifras $4$ y $3$ juntas"),
      (r"$\dfrac{12}{7}$", "multiplica el entero por el numerador")])
assert 4 + Q(3, 7) == Q(31, 7)
B.sm(RECTA, "B", r"¿Qué número representa el punto $P$?", m(Q(5, 4)),
     [(m(Q(5, 8)), "usa como denominador todas las divisiones de la recta y no las de una unidad"), (m(Q(1, 4)), "cuenta solo desde el $1$"),
      (m(Q(4, 5)), "invierte la fracción")], extra=r"\rectafrac{0}{2}{4}{1.25/P}{2}")
B.sm(RECTA, "A", r"¿Qué número está exactamente en la mitad entre $\dfrac{1}{3}$ y $\dfrac{1}{2}$?", m(Q(5, 12)),
     [(m(Q(2, 5)), "suma numeradores y denominadores: ese número está entre ambos, pero no en la mitad"), (m(Q(1, 6)), "calcula la distancia entre ellos"),
      (m(Q(5, 6)), "suma ambos y olvida dividir por $2$")])
assert (Q(1, 3) + Q(1, 2)) / 2 == Q(5, 12)
B.sm(SUMA, "B", r"$\dfrac{1}{2}+\dfrac{1}{3}=$", m(Q(5, 6)),
     [(m(Q(2, 5)), "suma numeradores con numeradores y denominadores con denominadores"), (r"$\dfrac{2}{6}$", "suma los numeradores y multiplica los denominadores"),
      (m(Q(1, 6)), "multiplica en vez de sumar")])
B.sm(SUMA, "B", r"$\dfrac{3}{4}-\dfrac{1}{6}=$", m(Q(7, 12)),
     [("$1$", "resta numeradores y denominadores: $\\frac{3-1}{6-4}$"), (m(Q(1, 3)), "resta los numeradores y conserva el mayor denominador ($\\frac26$)"),
      (m(Q(11, 12)), "suma en lugar de restar")])
assert Q(3, 4) - Q(1, 6) == Q(7, 12) and Q(3, 4) + Q(1, 6) == Q(11, 12)
B.sm(SUMA, "M", r"$2\dfrac{1}{4}+1\dfrac{2}{3}=$", mx(Q(9, 4) + Q(5, 3)),
     [(r"$3\dfrac{3}{7}$", "suma los enteros y luego numeradores y denominadores por separado"), (r"$3\dfrac{3}{12}$", "suma los numeradores sin amplificar"),
      (m(Q(11, 12)), "olvida sumar las partes enteras")])
assert Q(9, 4) + Q(5, 3) == 3 + Q(11, 12)
B.sm(SUMA, "M", r"Un estanque está lleno hasta sus $\dfrac{5}{6}$ y se usa $\dfrac{1}{4}$ del estanque. ¿Qué fracción del estanque queda con agua?", m(Q(7, 12)),
     [("$2$", "resta numeradores y denominadores; un resultado mayor que $1$ no tiene sentido"), (m(Q(13, 12)), "suma en lugar de restar"),
      (m(Q(5, 8)), "resta $\\frac14$ de lo que había y no $\\frac14$ del estanque")])
assert Q(5, 6) - Q(1, 4) == Q(7, 12) and Q(5, 6) - Q(1, 4) * Q(5, 6) == Q(5, 8) and ingenua(Q(5, 6), Q(1, 4), "-") == 2
B.sm(MULT, "B", r"$\dfrac{3}{4}\cdot\dfrac{2}{5}=$", m(Q(3, 10)),
     [(m(Q(15, 8)), "invierte la segunda fracción (resuelve una división)"), (m(Q(5, 9)), "suma numeradores y denominadores"), (m(Q(23, 20)), "suma en lugar de multiplicar")])
B.sm(MULT, "B", r"¿Cuánto es $\dfrac{2}{3}$ de $45$?", "$30$",
     [("$15$", "solo divide por $3$"), ("$90$", "solo multiplica por $2$"), (r"$67{,}5$", "divide por $2$ y multiplica por $3$")])
B.sm(MULT, "M", r"$2\dfrac{1}{2}\cdot1\dfrac{1}{3}=$", mx(Q(5, 2) * Q(4, 3)),
     [(r"$2\dfrac{1}{6}$", "multiplica enteros con enteros y fracciones con fracciones"), (mx(Q(5, 2) + Q(4, 3)), "suma en lugar de multiplicar"),
      (m(Q(15, 8)), "invierte la segunda fracción")])
assert Q(5, 2) * Q(4, 3) == Q(10, 3) and Q(5, 2) / Q(4, 3) == Q(15, 8)
B.sm(MULT, "A", r"En un curso, $\dfrac{3}{5}$ de los estudiantes practica deporte y, de ellos, $\dfrac{2}{3}$ juega fútbol. ¿Qué fracción del curso juega fútbol?", m(Q(2, 5)),
     [(m(Q(5, 8)), "suma numeradores y denominadores"), (m(Q(19, 15)), "suma las fracciones (``de'' significa multiplicar)"), (m(Q(9, 10)), "divide las fracciones")])
B.sm(DIV, "B", r"$\dfrac{3}{4}:\dfrac{2}{5}=$", m(Q(15, 8)),
     [(m(Q(3, 10)), "multiplica sin invertir el divisor"), (m(Q(8, 15)), "invierte la primera fracción en vez de la segunda"), (m(Q(10, 3)), "invierte ambas fracciones")])
assert Q(4, 3) * Q(5, 2) == Q(10, 3)
B.sm(DIV, "M", r"$6:\dfrac{3}{4}=$", "$8$",
     [(m(Q(9, 2)), "multiplica en lugar de dividir"), (m(Q(1, 8)), "invierte el resultado"), ("$2$", "divide solo por el numerador")])
B.sm(DIV, "M", r"¿Cuántas botellas de $\dfrac{3}{4}$ L se llenan con $12$ L de jugo?", "$16$",
     [("$9$", "multiplica $12\\cdot\\frac34$"), ("$4$", "divide solo por el numerador ($12:3$)"), ("$48$", "multiplica solo por el denominador")])
B.sm(DIV, "A", r"Una cinta de $7\dfrac{1}{2}$ m se corta en trozos de $\dfrac{5}{8}$ m. ¿Cuántos trozos se obtienen?", "$12$",
     [(mx(Q(15, 2) * Q(5, 8)), "multiplica en lugar de dividir"), (m(Q(1, 12)), "divide al revés ($\\frac58:7\\frac12$)"),
      (mx(Q(7) / Q(5, 8)), "ignora la parte fraccionaria del número mixto")])
assert Q(15, 2) / Q(5, 8) == 12
B.sm(FD, "B", r"$\dfrac{3}{8}$ escrito como número decimal es:", d(Q(3, 8)),
     [(r"$3{,}8$", "escribe el numerador, una coma y el denominador"), (r"$0{,}38$", "escribe las cifras de la fracción después de la coma"),
      (d(Q(8, 3)), "divide el denominador por el numerador")])
B.sm(FD, "B", r"$0{,}45$ escrito como fracción irreductible es:", m(Q(45, 100)),
     [(m(Q(45, 10)), "cuenta una sola cifra decimal (denominador $10$)"), (m(Q(45, 1000)), "cuenta tres cifras decimales (denominador $1{.}000$)"),
      (r"$\dfrac{4}{5}$", "usa las cifras del decimal como numerador y denominador")])
B.sm(FD, "M", r"¿Cuál de los siguientes números es el mayor?", r"$0{,}5$",
     [(r"$0{,}405$", "cree que el decimal con más cifras es mayor"), (r"$0{,}45$", "compara las partes decimales como enteros ($45>5$)"),
      (r"$0{,}39$", "compara las partes decimales como enteros ($39>5$)")])
B.sm(DEC, "B", r"$4{,}7+0{,}35=$", r"$5{,}05$",
     [(r"$0{,}82$", "alinea las cifras a la derecha, sin alinear las comas"), (r"$4{,}42$", "suma las partes decimales como enteros ($7+35$)"),
      (r"$8{,}2$", "corre la coma de $0{,}35$")])
B.sm(DEC, "B", r"$2{,}5\cdot0{,}4=$", "$1$",
     [("$10$", "ignora las comas"), (r"$0{,}1$", "cuenta mal las cifras decimales del producto"), (r"$2{,}9$", "suma en lugar de multiplicar")])
B.sm(DEC, "M", r"$3{,}6:0{,}12=$", "$30$",
     [(r"$0{,}3$", "corre la coma hacia la izquierda en vez de amplificar"), ("$3$", "amplifica solo el dividendo"), ("$300$", "amplifica por $1{.}000$ el dividendo y por $100$ el divisor")])
assert Q("3.6") / Q("0.12") == 30
B.sm(COMB, "M", r"$\dfrac{1}{2}+\dfrac{1}{2}\cdot\dfrac{2}{3}=$", m(Q(5, 6)),
     [(m(Q(2, 3)), "suma antes de multiplicar (opera de izquierda a derecha)"), (m(Q(1, 3)), "olvida sumar el primer término"),
      (m(Q(7, 6)), "omite el factor $\\frac12$")])
assert Q(1, 2) + Q(1, 3) == Q(5, 6)
B.sm(COMB, "A", r"$\left(\dfrac{3}{4}-\dfrac{1}{2}\right):\left(\dfrac{1}{3}+\dfrac{1}{6}\right)=$", m(Q(1, 2)),
     [(m(Q(1, 8)), "multiplica en lugar de dividir"), ("$2$", "divide al revés (invierte el dividendo)"), (m(Q(9, 2)), "resta y suma numeradores y denominadores por separado")])
assert (Q(3, 4) - Q(1, 2)) / (Q(1, 3) + Q(1, 6)) == Q(1, 2) and ingenua(Q(3, 4), Q(1, 2), "-") / ingenua(Q(1, 3), Q(1, 6)) == Q(9, 2)
B.sm(COMB, "A", r"$2-\dfrac{1}{3}\cdot\left(\dfrac{1}{2}+1\right)=$", m(Q(3, 2)),
     [(m(Q(5, 2)), "resta antes de multiplicar"), (m(Q(17, 6)), "ignora el paréntesis"), (m(Q(1, 2)), "olvida restar del $2$")])
assert 2 - Q(1, 3) * Q(3, 2) == Q(3, 2) and (2 - Q(1, 3)) * Q(3, 2) == Q(5, 2) and 2 - Q(1, 6) + 1 == Q(17, 6)
B.sm(PROB, "M", r"Se compran $3$ kg de manzanas a $\$\,1{.}290$ el kilo y $0{,}75$ kg de queso a $\$\,9{.}800$ el kilo. ¿Cuánto se paga en total?", r"$\$\,11{.}220$",
     [(r"$\$\,77{.}370$", "corre mal la coma: $0{,}75\\cdot9{.}800=73{.}500$"), (r"$\$\,11{.}090$", "suma los precios por kilo"),
      (r"$\$\,13{.}670$", "no multiplica el precio del queso por $0{,}75$")])
assert 3 * 1290 + Q("0.75") * 9800 == 11220 and 3 * 1290 + 9800 == 13670
B.sm(PROB, "A", r"Un terreno se reparte: Ana recibe $\dfrac{1}{3}$, Bruno $\dfrac{1}{4}$ y Carla el resto, que son $3{.}500$ m$^2$. ¿Cuál es la superficie total del terreno?",
     r"$8{.}400$ m$^2$",
     [(r"$6{.}000$ m$^2$", "usa $\\frac{7}{12}$ (la parte de Ana y Bruno) como la fracción de Carla"), (r"$7{.}000$ m$^2$", "supone que Carla recibe la mitad"),
      (r"$10{.}500$ m$^2$", "usa solo la fracción de Ana ($\\frac13$)")])
assert 3500 / (1 - Q(1, 3) - Q(1, 4)) == 8400 and 3500 / Q(7, 12) == 6000
B.sm(PROB, "A", r"Un auto gasta $\dfrac{3}{4}$ del estanque en $480$ km. ¿Cuántos km recorre con $\dfrac{2}{5}$ del estanque?", "$256$ km",
     [("$192$ km", "calcula $\\frac25$ de $480$ sin considerar el estanque completo"), ("$144$ km", "multiplica $480\\cdot\\frac34\\cdot\\frac25$"),
      ("$640$ km", "calcula lo que recorre con el estanque completo y se detiene")])
assert 480 / Q(3, 4) * Q(2, 5) == 256

# ------------------------------------------------------------------ II. Verdadero o falso
V = B.vf
V(REP, "B", r"Si una figura se divide en $4$ partes y se pinta $1$, la parte pintada siempre es $\dfrac{1}{4}$ de la figura.", False,
  r"Las $4$ partes deben ser \textbf{iguales}; si son de distinto tamaño, la parte pintada no es $\frac14$.")
V(EQ, "B", r"$\dfrac{3}{5}$ y $\dfrac{6}{10}$ son fracciones equivalentes.", True, r"$\frac{6}{10}$ se obtiene amplificando $\frac35$ por $2$.")
V(EQ, "B", r"Al simplificar una fracción, su valor disminuye.", False, r"Simplificar no cambia el valor: $\frac{36}{45}=\frac45$.")
V(ORD, "M", r"Entre dos fracciones de igual numerador, es mayor la de mayor denominador.", False,
  r"Es mayor la de \textbf{menor} denominador: $\frac56>\frac58$, porque los sextos son más grandes que los octavos.")
V(MIX, "M", r"Todo número mixto es mayor que $1$.", True, r"Tiene una parte entera de al menos $1$ más una fracción positiva.")
V(SUMA, "B", r"$\dfrac{1}{2}+\dfrac{1}{3}=\dfrac{2}{5}$", False, r"$\frac12+\frac13=\frac36+\frac26=\frac56$. No se suman numeradores y denominadores.")
V(MULT, "M", r"Al multiplicar un número positivo por una fracción menor que $1$, el resultado es menor que ese número.", True,
  r"Por ejemplo, $\frac34$ de $20$ es $15<20$.")
V(DIV, "M", r"Dividir un número por $\dfrac{1}{2}$ da la mitad de ese número.", False, r"Da el \textbf{doble}: $6:\frac12=6\cdot2=12$.")
V(FD, "M", r"$\dfrac{3}{8}=0{,}375$", True, r"$3:8=0{,}375$.")
V(DEC, "M", r"$2{,}5\cdot0{,}4=10$", False, r"$25\cdot4=100$ y el producto lleva $2$ cifras decimales: $1{,}00=1$.")
V(FD, "B", r"$0{,}5>0{,}45$", True, r"$0{,}5=0{,}50$ y $50$ centésimas es mayor que $45$ centésimas.")
V(DIV, "M", r"Para dividir dos fracciones se invierte la primera y se multiplica.", False, r"Se invierte \textbf{solo el divisor} (la segunda fracción).")
V(RECTA, "A", r"Entre $\dfrac{1}{3}$ y $\dfrac{1}{2}$ no hay ninguna fracción.", False, r"Por ejemplo, $\frac{5}{12}$ está entre ellas; entre dos fracciones siempre hay otra.")
V(DIV, "A", r"El cociente de dos fracciones propias siempre es una fracción propia.", False, r"$\frac12:\frac14=2$, que no es fracción propia.")
V(ORD, "A", r"Si a $\dfrac{2}{5}$ se le suma $1$ al numerador y $1$ al denominador, se obtiene una fracción mayor.", True,
  r"$\frac36=\frac12=0{,}5>0{,}4=\frac25$.")
V(MULT, "A", r"El doble de $\dfrac{3}{4}$ es $\dfrac{6}{8}$.", False, r"$\frac68=\frac34$. El doble es $2\cdot\frac34=\frac64=\frac32$.")
assert Q(3, 6) > Q(2, 5) and Q(1, 2) / Q(1, 4) == 2

# ------------------------------------------------------------------ III. Términos pareados
B.pareados(EQ, "B", "Une cada fracción con su forma irreductible.",
           [(r"$\dfrac{12}{16}$", r"$\dfrac{3}{4}$"), (r"$\dfrac{10}{25}$", r"$\dfrac{2}{5}$"), (r"$\dfrac{14}{21}$", r"$\dfrac{2}{3}$"),
            (r"$\dfrac{35}{40}$", r"$\dfrac{7}{8}$"), (r"$\dfrac{9}{27}$", r"$\dfrac{1}{3}$")], [r"$\dfrac{4}{5}$", r"$\dfrac{3}{5}$"])
assert [Q(12, 16), Q(10, 25), Q(14, 21), Q(35, 40), Q(9, 27)] == [Q(3, 4), Q(2, 5), Q(2, 3), Q(7, 8), Q(1, 3)]
B.pareados(FD, "B", "Une cada fracción con su expresión decimal.",
           [(m(Q(1, 4)), d(Q(1, 4))), (m(Q(3, 5)), d(Q(3, 5))), (m(Q(7, 8)), d(Q(7, 8))), (m(Q(1, 20)), d(Q(1, 20))), (m(Q(3, 2)), d(Q(3, 2)))],
           [r"$0{,}35$", r"$0{,}4$"])
B.pareados(MIX, "M", "Une cada concepto con su descripción.",
           [("Fracción propia", "Su numerador es menor que su denominador."), ("Fracción impropia", "Su numerador es mayor o igual que su denominador."),
            ("Fracciones equivalentes", "Representan la misma cantidad."), ("Fracción irreductible", "Numerador y denominador solo tienen al $1$ como divisor común."),
            (r"Inverso multiplicativo de $\frac{a}{b}$", r"Es $\frac{b}{a}$; multiplicado por $\frac ab$ da $1$."),
            ("Número mixto", "Tiene una parte entera y una fracción propia.")],
           ["Se obtiene sumando numeradores y denominadores."])
B.pareados(COMB, "M", "Une cada operación con su resultado.",
           [(r"$\dfrac{1}{2}+\dfrac{1}{4}$", m(Q(3, 4))), (r"$\dfrac{2}{3}\cdot\dfrac{3}{4}$", m(Q(1, 2))), (r"$\dfrac{3}{4}:\dfrac{3}{8}$", "$2$"),
            (r"$\dfrac{5}{6}-\dfrac{1}{2}$", m(Q(1, 3))), (r"$1\dfrac{1}{2}\cdot\dfrac{2}{3}$", "$1$")],
           [m(Q(9, 32)), m(Q(7, 6))])
assert Q(1, 2) + Q(1, 4) == Q(3, 4) and Q(3, 4) / Q(3, 8) == 2 and Q(5, 6) - Q(1, 2) == Q(1, 3) and Q(3, 2) * Q(2, 3) == 1

B.guardar("items_7b_racionales")
