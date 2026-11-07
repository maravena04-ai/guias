"""Bancos de ítems: racionales 8° básico (OA 2) y 1° medio (OA 1)."""
from fractions import Fraction as Q
from mp import fr, dec
from items import BancoItems


def m(x):
    return f"${fr(Q(x))}$"


def d(x):
    return f"${dec(Q(x))}$"


# =================================================================== 8° racionales
ESC, ORD, OPI, AS, MU, DV, CO, PR = ("Escritura de un racional negativo", "Orden en la recta numérica", "Opuesto, inverso multiplicativo y valor absoluto",
                                     "Adición y sustracción", "Multiplicación de racionales", "División de racionales", "Operaciones combinadas", "Resolución de problemas")
B = BancoItems(r"8.\textsuperscript{o} básico", "8B", "Números racionales", "Números racionales: multiplicación y división", "OA 2", "8B-RAC", semilla=21)
S = B.s
S(ESC, "B", r"¿Cuál de los siguientes números es igual a $-\dfrac{3}{4}$?", r"$\dfrac{3}{-4}$",
  r"$\dfrac{-3}{-4}$", "dos signos negativos en la fracción dan un número positivo", m(Q(-4, 3)), "invierte la fracción", r"$-0{,}34$", "escribe las cifras como decimal")
S(ESC, "B", r"$-\dfrac{2}{5}$ escrito como decimal es:", r"$-0{,}4$", r"$0{,}4$", "omite el signo", r"$-2{,}5$", "divide $5:2$", r"$-0{,}25$", "escribe las cifras después de la coma")
S(ORD, "B", r"¿Cuál de los siguientes números es el mayor?", m(Q(-1, 5)),
  m(Q(-3, 4)), "cree que el de mayor valor absoluto es mayor", m(Q(-2, 3)), "compara solo los numeradores", m(Q(-1, 2)), "compara como si fueran positivos: menor denominador, mayor fracción")
S(ORD, "M", r"¿Cuál es el orden de menor a mayor de $-\dfrac{1}{2}$, $\dfrac{1}{3}$, $-\dfrac{3}{4}$ y $0$?", r"$-\dfrac{3}{4}<-\dfrac{1}{2}<0<\dfrac{1}{3}$",
  r"$-\dfrac{1}{2}<-\dfrac{3}{4}<0<\dfrac{1}{3}$", "ordena los negativos por su valor absoluto", r"$0<\dfrac{1}{3}<-\dfrac{1}{2}<-\dfrac{3}{4}$", "ordena todos por su valor absoluto",
  r"$\dfrac{1}{3}<0<-\dfrac{1}{2}<-\dfrac{3}{4}$", "ordena de mayor a menor")
S(ORD, "M", r"¿Qué número está entre $-1$ y $-\dfrac{1}{2}$?", m(Q(-3, 4)),
  m(Q(-1, 4)), "está entre $-\\frac12$ y $0$", m(Q(-3, 2)), "es menor que $-1$", m(Q(3, 4)), "es positivo")
S(ORD, "A", r"Si $a=-\dfrac{2}{3}$ y $b=-\dfrac{3}{5}$, ¿cuál de las siguientes afirmaciones es verdadera?", "$a<b$",
  "$a>b$", "compara los valores absolutos", "$|a|<|b|$", "$|a|=\\frac23>\\frac35=|b|$", r"$a\cdot b<0$", "el producto de dos negativos es positivo")
assert Q(-2, 3) < Q(-3, 5)
S(OPI, "B", r"¿Cuál es el inverso multiplicativo de $-\dfrac{3}{5}$?", m(Q(-5, 3)),
  m(Q(5, 3)), "cambia también el signo", m(Q(3, 5)), "calcula el opuesto", m(Q(-3, 5)), "no invierte la fracción")
S(OPI, "B", r"¿Cuál es el opuesto de $-\dfrac{2}{7}$?", m(Q(2, 7)),
  m(Q(-7, 2)), "calcula el inverso multiplicativo", m(Q(7, 2)), "invierte y cambia el signo", m(Q(-2, 7)), "no cambia el signo")
S(OPI, "M", r"$\left|-\dfrac{5}{6}\right|+\left(-\dfrac{1}{3}\right)=$", m(Q(1, 2)),
  m(Q(-7, 6)), "no aplica el valor absoluto", m(Q(7, 6)), "ignora el signo de $-\\frac13$", m(Q(4, 3)), "resta numeradores y denominadores")
S(AS, "B", r"$-\dfrac{1}{2}+\dfrac{1}{3}=$", m(Q(-1, 6)), m(Q(1, 6)), "comete un error de signo", m(Q(-5, 6)), "suma los valores absolutos", "$0$", "suma numeradores y denominadores")
S(AS, "M", r"$-\dfrac{3}{4}-\left(-\dfrac{1}{2}\right)=$", m(Q(-1, 4)),
  m(Q(-5, 4)), "trata $-(-\\frac12)$ como $-\\frac12$", m(Q(1, 4)), "comete un error de signo", "$-1$", "resta numeradores y denominadores")
S(AS, "M", r"$0{,}5-1{,}25=$", r"$-0{,}75$", r"$0{,}75$", "resta el menor del mayor y olvida el signo", r"$-1{,}75$", "suma los valores absolutos",
  r"$-1{,}2$", "alinea mal las comas ($1{,}25-0{,}05$)")
S(MU, "B", r"$-\dfrac{2}{3}\cdot\dfrac{9}{4}=$", m(Q(-3, 2)), m(Q(3, 2)), "olvida la regla de los signos", m(Q(-8, 27)), "invierte la segunda fracción", m(Q(-11, 7)), "suma numeradores y denominadores")
S(MU, "M", r"$\left(-\dfrac{1}{2}\right)\cdot\left(-\dfrac{4}{5}\right)\cdot(-5)=$", "$-2$",
  "$2$", "no cuenta bien los factores negativos (son tres)", m(Q(-2, 25)), "divide por $5$ en vez de multiplicar", "$4$", "olvida el factor $-\\frac12$")
assert Q(-1, 2) * Q(-4, 5) * -5 == -2
S(MU, "M", r"$-0{,}3\cdot0{,}2=$", r"$-0{,}06$", r"$-0{,}6$", "cuenta mal las cifras decimales", r"$0{,}06$", "olvida el signo", r"$-0{,}1$", "resta en lugar de multiplicar")
S(DV, "B", r"$-\dfrac{3}{4}:\dfrac{3}{8}=$", "$-2$", m(Q(-9, 32)), "multiplica sin invertir el divisor", "$2$", "olvida el signo", m(Q(-1, 2)), "invierte el dividendo")
S(DV, "M", r"$\left(-\dfrac{2}{5}\right):(-4)=$", m(Q(1, 10)), m(Q(8, 5)), "multiplica en lugar de dividir", m(Q(-1, 10)), "aplica mal la regla de los signos", "$10$", "invierte el resultado")
S(DV, "A", r"$-1{,}2:0{,}04=$", "$-30$", r"$-0{,}3$", "corre la coma al revés", "$-3$", "amplifica solo el dividendo", "$30$", "olvida el signo")
assert Q("-1.2") / Q("0.04") == -30
S(CO, "M", r"$-\dfrac{1}{2}+\dfrac{1}{2}\cdot\left(-\dfrac{2}{3}\right)=$", m(Q(-5, 6)),
  "$0$", "suma antes de multiplicar", m(Q(-1, 6)), "comete un error de signo en el producto", m(Q(-1, 3)), "olvida el primer término")
S(CO, "A", r"$\left(\dfrac{2}{3}-1\right)\cdot\left(-\dfrac{3}{2}\right)+\dfrac{1}{4}=$", m(Q(3, 4)),
  m(Q(-1, 4)), "calcula el producto con signo negativo", m(Q(29, 12)), "no respeta el paréntesis: $\\frac23-1\\cdot(-\\frac32)$", m(Q(-3, 4)), "cambia el signo del resultado")
assert (Q(2, 3) - 1) * Q(-3, 2) + Q(1, 4) == Q(3, 4) and Q(2, 3) + Q(3, 2) + Q(1, 4) == Q(29, 12)
S(CO, "A", r"$-0{,}5\cdot(-4)-3:(-1{,}5)=$", "$4$", "$0$", "calcula $3:(-1{,}5)$ como $2$", "$-4$", "comete errores de signo en ambos términos", m(Q(2, 3)), "opera de izquierda a derecha")
S(PR, "M", r"La temperatura es $-2{,}5\,^\circ$C y baja $\dfrac{3}{4}$ de grado por hora durante $4$ horas. ¿Qué temperatura marca?", r"$-5{,}5\,^\circ$C",
  r"$0{,}5\,^\circ$C", "suma la bajada", r"$-3{,}25\,^\circ$C", "resta solo $\\frac34$", r"$-13\,^\circ$C", "multiplica también la temperatura inicial por $4$")
S(PR, "M", r"Una cuenta tiene saldo $-\$\,12{.}000$ y se cobra una comisión igual a $\dfrac{1}{4}$ de esa deuda. ¿Cuál es el nuevo saldo?", r"$-\$\,15{.}000$",
  r"$-\$\,9{.}000$", "suma la comisión como si fuera un abono", r"$-\$\,3{.}000$", "calcula solo la comisión", r"$\$\,15{.}000$", "olvida el signo")
S(PR, "A", r"Un submarino está a $-120$ m. Sube $\dfrac{2}{3}$ de esa profundidad. ¿A qué profundidad queda?", "$-40$ m",
  "$-80$ m", "toma los $\\frac23$ como la nueva posición", "$-200$ m", "baja en vez de subir", "$40$ m", "olvida el signo")
V = B.vf
V(ESC, "B", r"$-\dfrac{3}{4}=\dfrac{3}{-4}$", True, r"El signo puede ir en el numerador, en el denominador o delante de la fracción.")
V(ORD, "B", r"$-\dfrac{1}{2}>-\dfrac{1}{3}$", False, r"$-0{,}5<-0{,}\overline{3}$: el que está más cerca del $0$ es mayor.")
V(OPI, "B", r"El inverso multiplicativo de $-4$ es $4$.", False, r"Es $-\frac14$, porque $(-4)\cdot(-\frac14)=1$.")
V(OPI, "M", r"El inverso multiplicativo de un número negativo es negativo.", True, r"Su producto debe ser $1$, que es positivo.")
V(OPI, "M", r"Todo número racional tiene inverso multiplicativo.", False, r"El $0$ no tiene inverso.")
V(AS, "M", r"$-\dfrac{1}{3}-\dfrac{1}{3}=0$", False, r"Es $-\frac23$.")
V(MU, "B", r"El producto de dos racionales negativos es positivo.", True, r"Regla de los signos.")
V(MU, "M", r"Multiplicar un número por $-1$ da su opuesto.", True, r"$(-1)\cdot a=-a$.")
V(DV, "M", r"Dividir por $-\dfrac{1}{2}$ equivale a multiplicar por $-2$.", True, r"Se multiplica por el inverso del divisor.")
V(CO, "M", r"$-\dfrac{1}{2}+\dfrac{1}{2}\cdot2=0$", False, r"Primero se multiplica: $-\frac12+1=\frac12$.")
V(ORD, "A", r"Entre $-\dfrac{1}{2}$ y $-\dfrac{1}{3}$ hay infinitos números racionales.", True, r"Por ejemplo $-\frac{5}{12}$; entre dos racionales siempre hay otro.")
V(PR, "A", r"Si una temperatura de $-4{,}5\,^\circ$C sube $6\,^\circ$C, queda en $1{,}5\,^\circ$C.", True, r"$-4{,}5+6=1{,}5$.")
B.pareados(OPI, "B", "Une cada número con su inverso multiplicativo.",
           [(m(Q(-2, 3)), m(Q(-3, 2))), ("$5$", m(Q(1, 5))), (m(Q(-1, 4)), "$-4$"), (r"$0{,}5$", "$2$"), ("$-1$", "$-1$")], [m(Q(3, 2)), "$4$"])
B.pareados(AS, "M", "Une cada operación con su resultado.",
           [(r"$-\dfrac{1}{2}+\dfrac{1}{4}$", m(Q(-1, 4))), (r"$-\dfrac{1}{2}\cdot\dfrac{1}{4}$", m(Q(-1, 8))), (r"$-\dfrac{1}{2}:\dfrac{1}{4}$", "$-2$"),
            (r"$-\dfrac{1}{2}-\dfrac{1}{4}$", m(Q(-3, 4))), (r"$\dfrac{1}{4}-\left(-\dfrac{1}{2}\right)$", m(Q(3, 4)))], [m(Q(1, 8)), "$2$"])
B.pareados(ORD, "M", "Une cada número con el tramo de la recta numérica donde se ubica.",
           [(m(Q(-3, 4)), "Entre $-1$ y $0$"), (m(Q(-5, 4)), "Entre $-2$ y $-1$"), (m(Q(1, 3)), "Entre $0$ y $1$"), (r"$-2{,}5$", "Entre $-3$ y $-2$"),
            (m(Q(7, 4)), "Entre $1$ y $2$")], ["Entre $2$ y $3$"])
# --- ampliación items_8b_racionales
S(ESC, "M", r"¿Cuál de las siguientes expresiones NO es igual a $-\dfrac{6}{8}$?", r"$\dfrac{-6}{-8}$", r"$\dfrac{-3}{4}$", "no reconoce que se puede simplificar", r"$-0{,}75$", "no reconoce la forma decimal", r"$\dfrac{6}{-8}$", "cree que el signo en el denominador cambia el valor")
S(ORD, "B", r"¿Cuál de los siguientes números es el menor?", r"$-1{,}5$", r"$-\dfrac{1}{2}$", "compara sin considerar el valor absoluto", "$0$", "cree que el $0$ es el menor", r"$-1{,}05$", "compara las cifras como si fueran positivas")
S(ORD, "A", r"Si $x$ es un racional tal que $-1<x<0$, ¿cuál de las siguientes expresiones es la mayor?", r"$x^2$", "$x$", "olvida que $x$ es negativo", r"$2x$", "cree que multiplicar siempre aumenta", r"$x^3$", "cree que una potencia mayor da un número mayor")
x = Q(-1, 2); assert x * x > x ** 3 > x > 2 * x
S(OPI, "M", r"La suma de un número con su opuesto, más el producto del número $-\dfrac{4}{9}$ por su inverso multiplicativo, es:", "$1$", "$0$", "cree que el producto con el inverso es $0$", "$-1$", "cree que el producto con el inverso es $-1$", "$2$", "cree que la suma con el opuesto es $1$")
S(AS, "M", r"$\dfrac{2}{5}-\dfrac{3}{4}=$", m(Q(-7, 20)), m(Q(-1, 1)), "resta numeradores y denominadores", m(Q(7, 20)), "olvida el signo", m(Q(-1, 20)), "calcula $8-15$ como $-1$")
assert Q(2, 5) - Q(3, 4) == Q(-7, 20)
S(AS, "A", r"$-1{,}5+\dfrac{3}{4}-\left(-\dfrac{1}{2}\right)=$", m(Q(-1, 4)), m(Q(-5, 4)), "trata $-(-\\frac12)$ como $-\\frac12$", m(Q(1, 4)), "comete un error de signo al final", m(Q(-11, 4)), "suma todos como negativos")
assert Q(-3, 2) + Q(3, 4) + Q(1, 2) == Q(-1, 4)
S(MU, "B", r"$\dfrac{3}{5}\cdot\left(-\dfrac{10}{9}\right)=$", m(Q(-2, 3)), m(Q(2, 3)), "olvida la regla de los signos", m(Q(-30, 14)), "suma denominadores", m(Q(-27, 50)), "multiplica en cruz")
assert Q(3, 5) * Q(-10, 9) == Q(-2, 3)
S(MU, "A", r"Los $\dfrac{3}{4}$ de $-\dfrac{8}{15}$ es:", m(Q(-2, 5)), m(Q(2, 5)), "olvida la regla de los signos", m(Q(-45, 32)), "divide en vez de multiplicar", m(Q(-11, 19)), "suma numeradores y denominadores")
assert Q(3, 4) * Q(-8, 15) == Q(-2, 5)
S(DV, "M", r"$-6:\dfrac{3}{4}=$", "$-8$", m(Q(-9, 2)), "multiplica sin invertir", "$8$", "olvida la regla de los signos", m(Q(-1, 8)), "invierte el dividendo")
S(DV, "A", r"¿Por qué número hay que multiplicar $-\dfrac{2}{3}$ para obtener $\dfrac{4}{9}$?", m(Q(-2, 3)), m(Q(2, 3)), "olvida la regla de los signos", m(Q(-8, 27)), "multiplica en vez de dividir", m(Q(3, 2)), "invierte el divisor sin dividir")
assert Q(-2, 3) * Q(-2, 3) == Q(4, 9)
S(CO, "M", r"$\dfrac{1}{3}-\dfrac{2}{3}:\left(-\dfrac{1}{2}\right)=$", m(Q(5, 3)), m(Q(2, 3)), "resta antes de dividir", "$-1$", "comete un error de signo", m(Q(1, 3)), "divide sin invertir")
assert Q(1, 3) - Q(2, 3) / Q(-1, 2) == Q(5, 3) and (Q(1, 3) - Q(2, 3)) / Q(-1, 2) == Q(2, 3)
S(CO, "A", r"$\left(-\dfrac{1}{2}\right)^2-\dfrac{3}{4}\cdot\left(-2\right)=$", m(Q(7, 4)), m(Q(-5, 4)), "toma $(-\\frac12)^2=-\\frac14$", m(Q(-7, 4)), "comete un error de signo en el producto", m(Q(5, 4)), "comete ambos errores")
assert Q(1, 4) + Q(3, 2) == Q(7, 4)
S(PR, "M", r"Una botella tiene $1{,}5$ L de jugo. Se sirven $4$ vasos de $\dfrac{1}{4}$ L cada uno. ¿Cuánto jugo queda?", r"$0{,}5$ L", r"$1{,}25$ L", "resta un solo vaso", r"$1$ L", "resta $\\frac{1}{4}\\cdot2$", r"$0{,}75$ L", "resta $\\frac34$")
S(PR, "A", r"Una acción vale $\$\,2{.}400$. El lunes varía en $-\dfrac{1}{8}$ de su valor y el martes en $+\dfrac{1}{3}$ del nuevo valor. ¿Cuánto vale el martes?", r"$\$\,2{.}800$", r"$\$\,2{.}900$", "aplica el $\\frac13$ sobre el valor inicial", r"$\$\,2{.}100$", "olvida la variación del martes", r"$\$\,2{.}700$", "aplica el lunes un aumento de $\\frac18$ y omite el martes")
assert 2400 * Q(7, 8) * Q(4, 3) == 2800 and 2400 - 300 + 800 == 2900
V(ESC, "M", r"$-0{,}25=-\dfrac{1}{4}$", True, r"$0{,}25=\frac{25}{100}=\frac14$.")
V(MU, "A", r"Si se multiplica un número negativo por una fracción entre $0$ y $1$, el resultado es menor que el número.", False, r"Ejemplo: $-4\cdot\frac12=-2>-4$; el resultado se acerca al $0$.")
V(DV, "M", r"$\dfrac{3}{4}:\left(-\dfrac{3}{4}\right)=-1$", True, r"Un número dividido por su opuesto da $-1$.")
V(AS, "M", r"$-\dfrac{2}{3}+\dfrac{1}{3}=-1$", False, r"$-\frac23+\frac13=-\frac13$.")
B.pareados(MU, "M", "Une cada operación con su resultado.",
           [(r"$-\dfrac{1}{2}\cdot\dfrac{4}{5}$", m(Q(-2, 5))), (r"$-\dfrac{1}{2}:\dfrac{4}{5}$", m(Q(-5, 8))), (r"$\left(-\dfrac{1}{2}\right)\cdot\left(-\dfrac{4}{5}\right)$", m(Q(2, 5))),
            (r"$\dfrac{4}{5}:\left(-\dfrac{1}{2}\right)$", m(Q(-8, 5)))], [m(Q(5, 8)), m(Q(-3, 10))])
B.guardar("items_8b_racionales")

# =================================================================== 1° medio racionales
DEN, CB, FC, RD, TD, OP, PB = ("Densidad de los racionales", "Operaciones combinadas", "Fracciones compuestas", "Representación decimal de una fracción",
                               "Transformación de decimal a fracción", "Operatoria con decimales periódicos", "Resolución de problemas")
B = BancoItems(r"1.\textsuperscript{o} medio", "1M", "Números racionales", "Números racionales", "OA 1", "1M-RAC", semilla=22)
S = B.s
S(DEN, "B", r"¿Qué número está exactamente en la mitad entre $\dfrac{1}{4}$ y $\dfrac{1}{3}$?", m(Q(7, 24)),
  m(Q(1, 12)), "calcula la distancia entre ellos", m(Q(7, 12)), "suma y olvida dividir por $2$", m(Q(1, 7)), "suma los denominadores")
assert (Q(1, 4) + Q(1, 3)) / 2 == Q(7, 24)
S(DEN, "M", r"¿Cuántos números racionales hay entre $0{,}1$ y $0{,}2$?", "Infinitos.",
  "$9$", "cuenta solo las centésimas $0{,}11$, …, $0{,}19$", "Ninguno.", "cree que son consecutivos", "$10$", "cuenta las centésimas incluyendo un extremo")
S(DEN, "M", r"El promedio entre $-\dfrac{1}{2}$ y $\dfrac{1}{3}$ es:", m(Q(-1, 12)),
  m(Q(-1, 6)), "suma y olvida dividir por $2$", m(Q(1, 12)), "comete un error de signo", "$0$", "suma numeradores y denominadores")
S(CB, "B", r"$\dfrac{2}{3}-\dfrac{1}{4}\cdot2=$", m(Q(1, 6)), m(Q(5, 6)), "resta antes de multiplicar", m(Q(7, 6)), "suma en lugar de restar", m(Q(1, 2)), "olvida el término $\\frac23$")
assert Q(2, 3) - Q(1, 2) == Q(1, 6) and (Q(2, 3) - Q(1, 4)) * 2 == Q(5, 6)
S(CB, "M", r"$-\dfrac{3}{4}+\dfrac{5}{6}:\left(-\dfrac{5}{3}\right)=$", m(Q(-5, 4)),
  m(Q(-1, 20)), "opera de izquierda a derecha", m(Q(-1, 4)), "calcula el cociente con signo positivo", m(Q(-77, 36)), "multiplica en lugar de dividir")
assert Q(-3, 4) + Q(5, 6) / Q(-5, 3) == Q(-5, 4) and (Q(-3, 4) + Q(5, 6)) / Q(-5, 3) == Q(-1, 20) and Q(-3, 4) + Q(5, 6) * Q(-5, 3) == Q(-77, 36)
S(CB, "M", r"$1-\dfrac{2}{3}\cdot\left(\dfrac{1}{2}-\dfrac{3}{4}\right)=$", m(Q(7, 6)),
  m(Q(5, 6)), "comete un error de signo en el producto", m(Q(-1, 12)), "resta antes de multiplicar", m(Q(1, 6)), "olvida el $1$")
assert 1 - Q(2, 3) * (Q(1, 2) - Q(3, 4)) == Q(7, 6) and (1 - Q(2, 3)) * Q(-1, 4) == Q(-1, 12)
S(CB, "A", r"$-2-\left[\dfrac{1}{2}-\left(\dfrac{1}{3}-1\right)\right]=$", m(Q(-19, 6)),
  m(Q(-5, 6)), "comete un error de signo al restar el corchete", m(Q(-7, 6)), "trata $-(\\frac13-1)$ como $-\\frac13-1$", m(Q(19, 6)), "cambia el signo del resultado")
assert -2 - (Q(1, 2) - (Q(1, 3) - 1)) == Q(-19, 6) and -2 - (Q(1, 2) - Q(1, 3) - 1) == Q(-7, 6)
S(CB, "A", r"$\left(0{,}5-\dfrac{1}{3}\right):\dfrac{1}{6}=$", "$1$", m(Q(1, 36)), "multiplica en lugar de dividir", m(Q(6, 5)), "aproxima $\\frac13$ por $0{,}3$", m(Q(1, 6)), "olvida dividir")
S(FC, "M", r"El valor de la fracción compuesta es:", m(Q(2, 3)), m(Q(3, 8)), "multiplica las fracciones", m(Q(3, 2)), "divide al revés", m(Q(5, 4)), "suma las fracciones",
  extra=r"$\displaystyle\frac{\;\dfrac{1}{2}\;}{\;\dfrac{3}{4}\;}$")
S(FC, "M", r"El valor de la expresión es:", m(Q(5, 3)), m(Q(5, 2)), "trata $\\frac{1}{1+\\frac12}$ como $1+\\frac12$", m(Q(4, 3)), "calcula $\\frac{1}{\\frac32}$ como $\\frac13$", "$2$", "ignora el $\\frac12$", extra=r"$\displaystyle1+\frac{1}{1+\dfrac{1}{2}}$")
assert 1 + 1 / (1 + Q(1, 2)) == Q(5, 3)
S(FC, "A", r"El valor de la expresión es:", "$2$", m(Q(1, 2)), "divide al revés", m(Q(25, 18)), "multiplica en lugar de dividir", m(Q(25, 6)), "suma $\\frac12+\\frac13$ como $\\frac25$",
  extra=r"$\displaystyle\frac{2-\dfrac{1}{3}}{\dfrac{1}{2}+\dfrac{1}{3}}$")
assert (2 - Q(1, 3)) / (Q(1, 2) + Q(1, 3)) == 2 and Q(5, 3) / Q(2, 5) == Q(25, 6)
S(RD, "B", r"$\dfrac{5}{8}$ escrito como decimal es:", d(Q(5, 8)), r"$1{,}6$", "divide $8:5$", r"$0{,}58$", "escribe las cifras después de la coma", r"$5{,}8$", "escribe numerador, coma y denominador")
S(RD, "B", r"$\dfrac{2}{9}$ escrito como decimal es:", d(Q(2, 9)), r"$0{,}29$", "escribe las cifras después de la coma", r"$0{,}22$", "corta el período", r"$4{,}5$", "divide $9:2$")
S(RD, "M", r"$\dfrac{7}{12}$ escrito como decimal es:", d(Q(7, 12)), r"$0{,}\overline{583}$", "considera todas las cifras como período", r"$0{,}712$", "escribe las cifras después de la coma",
  r"$0{,}58$", "corta el desarrollo")
S(RD, "M", r"¿Cuál de las siguientes fracciones tiene un desarrollo decimal finito?", m(Q(7, 40)),
  m(Q(1, 6)), "su denominador tiene el factor $3$", m(Q(2, 15)), "su denominador tiene el factor $3$", m(Q(5, 12)), "su denominador tiene el factor $3$")
S(TD, "B", r"$0{,}35$ escrito como fracción irreductible es:", m(Q(7, 20)), m(Q(7, 2)), "usa denominador $10$", m(Q(7, 200)), "usa denominador $1{.}000$", m(Q(3, 5)), "usa las cifras como numerador y denominador")
S(TD, "M", r"$0{,}\overline{4}$ escrito como fracción es:", m(Q(4, 9)), m(Q(2, 5)), "lo trata como decimal finito", m(Q(4, 99)), "usa dos nueves para un período de una cifra", m(Q(2, 45)), "lo trata como semiperiódico")
S(TD, "M", r"$0{,}\overline{27}$ escrito como fracción irreductible es:", m(Q(27, 99)), m(Q(27, 100)), "lo trata como decimal finito", m(Q(3, 10)), "usa $90$ como denominador",
  m(Q(2, 7)), "usa las cifras como numerador y denominador")
S(TD, "A", r"$2{,}3\overline{1}$ escrito como fracción es:", m(Q(231 - 23, 90)),
  m(Q(231 - 2, 90)), "resta solo la parte entera (debe restar todo lo que está antes del período)", m(Q(231, 99)), "lo trata como periódico puro sin restar", m(Q(231 - 23, 99)), "usa $99$ en vez de $90$")
assert Q(231 - 23, 90) == Q(104, 45)
S(TD, "A", r"$1{,}0\overline{6}$ escrito como fracción es:", m(Q(106 - 10, 90)),
  m(Q(106 - 1, 90)), "resta solo la parte entera", m(Q(106, 99)), "lo trata como periódico puro sin restar", m(Q(106 - 10, 99)), "usa $99$ en vez de $90$")
S(OP, "M", r"$0{,}\overline{6}\cdot0{,}\overline{3}=$", m(Q(2, 9)), m(Q(2, 11)), "multiplica los períodos ($0{,}\\overline{18}$)", m(Q(9, 2)), "invierte el resultado", "$1$", "suma en lugar de multiplicar")
assert Q(2, 11) == Q(18, 99)
S(OP, "A", r"El número $0{,}\overline{9}$ es:", "igual a $1$.", r"igual a $\dfrac{9}{10}$.", "lo trata como decimal finito", r"igual a $0{,}99$.", "corta el período",
  "un poco menor que $1$.", "cree que no alcanza el $1$; pero $\\frac99=1$")
S(PB, "M", r"Una receta usa $\dfrac{3}{4}$ de taza de azúcar por cada $2$ tazas de harina. ¿Cuánta azúcar se necesita para $5$ tazas de harina?", r"$1\dfrac{7}{8}$ tazas",
  r"$3\dfrac{3}{4}$ tazas", "multiplica por $5$ sin dividir por $2$", r"$\dfrac{3}{10}$ de taza", "multiplica $\\frac34\\cdot\\frac25$", r"$\dfrac{8}{15}$ de taza", "invierte la razón")
assert Q(3, 4) / 2 * 5 == Q(15, 8)
S(PB, "A", r"Un estanque tiene agua hasta sus $\dfrac{2}{5}$. Se agregan $120$ L y queda a sus $\dfrac{4}{5}$. ¿Cuál es su capacidad?", r"$300$ L",
  "$96$ L", "calcula $\\frac45$ de $120$", "$150$ L", "divide $120$ por $\\frac45$", "$480$ L", "multiplica $120\\cdot4$")
assert 120 / (Q(4, 5) - Q(2, 5)) == 300
V = B.vf
V(DEN, "B", r"Entre $0$ y $1$ hay infinitos números racionales.", True, r"Entre dos racionales siempre hay otro, por ejemplo su promedio.")
V(DEN, "M", r"$\dfrac{1}{3}$ y $\dfrac{1}{2}$ son números racionales consecutivos.", False, r"Entre ellos está $\frac{5}{12}$; en $\mathbb{Q}$ no hay consecutivos.")
V(CB, "M", r"$-\left(\dfrac{1}{2}-\dfrac{3}{4}\right)=-\dfrac{1}{4}$", False, r"$-(-\frac14)=\frac14$.")
V(FC, "M", r"$\dfrac{\;\frac{1}{2}\;}{\;\frac{1}{4}\;}=\dfrac{1}{8}$", False, r"$\frac12:\frac14=2$.")
V(RD, "B", r"$\dfrac{1}{3}=0{,}33$", False, r"$\frac13=0{,}\overline{3}$; $0{,}33$ es solo una aproximación.")
V(RD, "M", r"Si el denominador de una fracción irreductible solo tiene los factores primos $2$ y $5$, su decimal es finito.", True, r"Se puede amplificar a una potencia de $10$.")
V(OP, "M", r"$0{,}\overline{9}=1$", True, r"$0{,}\overline{9}=\frac99=1$.")
V(TD, "M", r"$0{,}\overline{12}=\dfrac{12}{100}$", False, r"$0{,}\overline{12}=\frac{12}{99}=\frac{4}{33}$.")
V(TD, "A", r"Para escribir $2{,}3\overline{1}$ como fracción se calcula $\dfrac{231-2}{90}$.", False, r"Se resta todo lo que está antes del período: $\frac{231-23}{90}$.")
V(OP, "M", r"La suma de dos decimales periódicos puede ser un número entero.", True, r"$0{,}\overline{3}+0{,}\overline{6}=\frac13+\frac23=1$.")
V(RD, "A", r"Todo decimal periódico es un número racional.", True, r"Siempre se puede escribir como fracción.")
V(PB, "A", r"Si los $\dfrac{3}{4}$ de un número son $18$, el número es $13{,}5$.", False, r"$18:\frac34=24$; $13{,}5$ es $\frac34$ de $18$.")
B.pareados(RD, "B", "Une cada fracción con su desarrollo decimal.",
           [(m(Q(1, 4)), d(Q(1, 4))), (m(Q(1, 3)), d(Q(1, 3))), (m(Q(1, 6)), d(Q(1, 6))), (m(Q(2, 11)), d(Q(2, 11))), (m(Q(3, 8)), d(Q(3, 8)))],
           [r"$0{,}16$", d(Q(2, 9))])
B.pareados(TD, "M", "Une cada decimal con su fracción irreductible.",
           [(d(Q(5, 9)), m(Q(5, 9))), (d(Q(7, 45)), m(Q(7, 45))), (d(Q(3, 20)), m(Q(3, 20))), (d(Q(4, 3)), m(Q(4, 3))), (d(Q(5, 99)), m(Q(5, 99)))],
           [m(Q(5, 33)), m(Q(1, 3))])
B.pareados(CB, "A", "Une cada expresión con su valor.",
           [(r"$\dfrac{1}{2}-\dfrac{1}{3}\cdot3$", m(Q(-1, 2))), (r"$\left(\dfrac{1}{2}-\dfrac{1}{3}\right)\cdot3$", m(Q(1, 2))), (r"$\dfrac{1}{2}:\dfrac{1}{4}-1$", "$1$"),
            (r"$\dfrac{2}{\frac12+\frac12}$", "$2$"), (r"$-\left(\dfrac{1}{3}-1\right)$", m(Q(2, 3)))], [m(Q(-1, 6)), m(Q(3, 2))])
# --- ampliación items_1m_racionales
S(DEN, "M", r"¿Cuál de los siguientes números está entre $\dfrac{2}{5}$ y $\dfrac{1}{2}$?", m(Q(9, 20)), m(Q(3, 10)), "compara solo los numeradores", m(Q(11, 20)), "no amplifica bien a denominador $20$", m(Q(3, 5)), "cree que basta sumar $1$ al numerador")
assert Q(2, 5) < Q(9, 20) < Q(1, 2) and not Q(2, 5) < Q(3, 10) < Q(1, 2) and not Q(11, 20) < Q(1, 2)
S(DEN, "A", r"Si $a<b$ son racionales, ¿cuál de los siguientes números está siempre entre $a$ y $b$?", r"$\dfrac{2a+b}{3}$", r"$\dfrac{a+b}{3}$", "divide por $3$ sin ponderar", r"$b-a$", "confunde con la distancia", r"$\dfrac{a\cdot b}{2}$", "multiplica en lugar de sumar")
S(CB, "M", r"$\dfrac{3}{2}-\dfrac{1}{2}\cdot\left(\dfrac{1}{3}+1\right)=$", m(Q(5, 6)), m(Q(2, 3)), "resta antes de multiplicar", m(Q(4, 3)), "olvida sumar el $1$", m(Q(13, 6)), "suma el producto")
assert Q(3, 2) - Q(1, 2) * Q(4, 3) == Q(5, 6) and (Q(3, 2) - Q(1, 2)) * Q(4, 3) == Q(4, 3)
S(CB, "A", r"$\left(\dfrac{1}{2}\right)^{2}:\dfrac{3}{4}-\dfrac{1}{3}=$", "$0$", "$1$", "calcula $(\\frac12)^2$ como $\\frac12\\cdot2$", m(Q(8, 3)), "divide al revés", m(Q(-7, 48)), "multiplica en lugar de dividir")
assert Q(1, 4) / Q(3, 4) - Q(1, 3) == 0 and Q(1, 4) * Q(3, 4) - Q(1, 3) == Q(-7, 48)
S(FC, "M", r"El valor de la fracción compuesta es:", m(Q(4, 3)), m(Q(3, 4)), "divide al revés", m(Q(1, 3)), "multiplica en vez de dividir", m(Q(1, 2)), "suma numeradores y denominadores en el numerador ($\\frac{2}{8}$)",
  extra=r"$\displaystyle\frac{\;\dfrac{1}{2}+\dfrac{1}{6}\;}{\;\dfrac{1}{2}\;}$")
assert (Q(1, 2) + Q(1, 6)) / Q(1, 2) == Q(4, 3)
S(FC, "A", r"El valor de la expresión es:", m(Q(3, 5)), m(Q(5, 3)), "invierte al final", m(Q(2, 5)), "calcula $\\frac{1}{\\frac32}$ como $\\frac32$", m(Q(3, 2)), "omite el primer $1+$",
  extra=r"$\displaystyle\frac{1}{1+\dfrac{1}{1+\dfrac{1}{2}}}$")
assert 1 / (1 + 1 / (1 + Q(1, 2))) == Q(3, 5)
S(RD, "M", r"El desarrollo decimal de $\dfrac{5}{6}$ es:", r"$0{,}8\overline{3}$", r"$0{,}\overline{83}$", "pone todas las cifras en el período", r"$0{,}83$", "trunca el decimal", r"$1{,}2$", "divide $6:5$")
assert dec(Q(5, 6)) == "0,8\\overline{3}"
S(RD, "A", r"¿Cuál es la cifra que ocupa el lugar $50$ después de la coma en el desarrollo decimal de $\dfrac{3}{7}=0{,}\overline{428571}$?", "$2$", "$4$", "toma la primera cifra del período", "$1$", "cree que $50$ es múltiplo de $6$", "$5$", "calcula mal el resto de $50:6$")
assert "428571"[(50 - 1) % 6] == "2"
S(TD, "M", r"$0{,}1\overline{6}$ escrito como fracción irreductible es:", m(Q(1, 6)), m(Q(16, 99)), "lo trata como periódico puro", m(Q(16, 90)), "no resta la parte no periódica", m(Q(4, 25)), "lo trata como decimal finito")
assert Q(16 - 1, 90) == Q(1, 6)
S(TD, "A", r"$1{,}\overline{2}+0{,}\overline{7}=$", "$2$", r"$1{,}9$", "suma como decimales finitos ($1{,}2+0{,}7$)", m(Q(9, 10)), "suma solo las partes decimales", m(Q(20, 11)), "usa denominador $11$")
assert Q(11, 9) + Q(7, 9) == 2
S(OP, "M", r"$0{,}\overline{3}+0{,}\overline{5}=$", m(Q(8, 9)), m(Q(4, 5)), "suma como decimales finitos", m(Q(8, 18)), "suma los denominadores", m(Q(8, 99)), "usa denominador $99$")
S(OP, "A", r"$0{,}\overline{3}:0{,}\overline{1}=$", "$3$", m(Q(1, 3)), "divide al revés", m(Q(3, 81)), "multiplica en lugar de dividir", m(Q(4, 9)), "suma en lugar de dividir")
S(PB, "M", r"Pedro gastó $\dfrac{1}{3}$ de su dinero en libros y $\dfrac{1}{4}$ del total en ropa. Si le quedan $\$\,15{.}000$, ¿cuánto dinero tenía?", r"$\$\,36{.}000$", r"$\$\,26{.}250$", "calcula $15{.}000\\cdot\\frac74$", r"$\$\,21{.}000$", "suma $\\frac13+\\frac14$ como $\\frac27$", r"$\$\,180{.}000$", "multiplica por $12$")
assert 36000 * (1 - Q(1, 3) - Q(1, 4)) == 15000
S(PB, "A", r"Un estanque se llena con una llave en $3$ horas y con otra en $6$ horas. ¿Qué fracción del estanque se llena en una hora con ambas llaves abiertas?", m(Q(1, 2)), m(Q(2, 9)), "suma numeradores y denominadores", m(Q(1, 9)), "suma las horas", m(Q(1, 18)), "multiplica las fracciones")
assert Q(1, 3) + Q(1, 6) == Q(1, 2)
V(DEN, "A", r"Entre dos números racionales distintos cualesquiera hay al menos un número racional.", True, r"Su promedio $\frac{a+b}{2}$ está entre ellos y es racional.")
V(RD, "M", r"$\dfrac{7}{20}$ tiene un desarrollo decimal finito.", True, r"$20=2^2\cdot5$; $\frac{7}{20}=0{,}35$.")
V(TD, "M", r"$0{,}\overline{3}=\dfrac{3}{10}$", False, r"$0{,}\overline{3}=\frac39=\frac13$; $\frac{3}{10}=0{,}3$.")
V(CB, "A", r"$\dfrac{1}{2}+\dfrac{1}{3}=\dfrac{2}{5}$", False, r"$\frac12+\frac13=\frac{5}{6}$: no se suman numeradores y denominadores.")
B.pareados(TD, "A", "Une cada decimal con su fracción generatriz.",
           [(r"$0{,}\overline{5}$", m(Q(5, 9))), (r"$0{,}0\overline{5}$", m(Q(1, 18))), (r"$0{,}\overline{05}$", m(Q(5, 99))), (r"$0{,}05$", m(Q(1, 20)))], [m(Q(1, 9)), m(Q(1, 2))])
B.guardar("items_1m_racionales")
