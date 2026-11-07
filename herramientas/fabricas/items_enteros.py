"""Bancos de ítems: enteros 7° (adición y sustracción), divisibilidad (nivelación 7°) y enteros 8° (multiplicación y división).
Distractores basados en los recuadros ¡Importante! de las fichas; los cálculos se verifican con assert."""
from math import gcd, lcm
from items import BancoItems

NIV7, NIV8 = r"7.\textsuperscript{o} básico", r"8.\textsuperscript{o} básico"

# =================================================================== 7° enteros
RECTA, OPU, AD, SUS, COMB, PROB = ("Números enteros en la recta numérica", "Opuesto y valor absoluto", "Adición de números enteros",
                                   "Sustracción de números enteros", "Operaciones combinadas con paréntesis", "Resolución de problemas")
B = BancoItems(NIV7, "7B", "Números enteros", "Números enteros: adición y sustracción", "OA 1", "7B-ENT", semilla=11)
S = B.s
S(RECTA, "B", r"¿Cuál es el orden de menor a mayor de $-3$, $5$, $-8$ y $0$?", r"$-8<-3<0<5$",
  r"$-3<-8<0<5$", "ordena los negativos por su valor absoluto", r"$0<-3<5<-8$", "ordena todos por su valor absoluto", r"$5<0<-3<-8$", "ordena de mayor a menor")
S(RECTA, "B", r"¿Cuál de los siguientes números es el mayor?", "$-7$",
  "$-20$", "cree que el de mayor valor absoluto es mayor", "$-12$", "cree que el número con más cifras es mayor", "$-9$", "compara $9>7$ sin considerar el signo")
S(RECTA, "M", r"Si se suma $-4$ al antecesor de $-12$, se obtiene:", "$-17$",
  "$-15$", "usa el sucesor ($-11$) en vez del antecesor", "$-16$", "olvida calcular el antecesor", "$-9$", "suma $4$ en vez de $-4$")
assert (-12 - 1) + (-4) == -17
S(RECTA, "M", r"¿Cuántos números enteros hay entre $-4$ y $3$, sin contar estos dos?", "$6$",
  "$7$", "calcula la distancia $3-(-4)$", "$8$", "incluye ambos extremos", "$1$", "calcula $|3+(-4)|$")
assert len(range(-3, 3)) == 6
S(OPU, "B", r"El valor absoluto de $-15$ es:", "$15$",
  "$-15$", "cree que el valor absoluto conserva el signo", r"$\pm15$", "da los dos signos", r"$\dfrac{1}{15}$", "confunde valor absoluto con inverso")
S(OPU, "B", r"El opuesto de $-(-8)$ es:", "$-8$",
  "$8$", "calcula $-(-8)$ y olvida tomar el opuesto", "$0$", "suma el número con su opuesto", r"$\dfrac{1}{8}$", "confunde opuesto con inverso multiplicativo")
S(OPU, "M", r"$|-9|-|4|=$", "$5$",
  "$-13$", "no aplica el valor absoluto", "$13$", "suma los valores absolutos", "$-5$", "conserva el signo de $-9$")
S(AD, "B", r"$-8+5=$", "$-3$",
  "$-13$", "suma los valores absolutos y conserva el signo negativo", "$3$", "resta los valores absolutos y usa el signo del menor", "$13$", "suma los valores absolutos")
S(AD, "B", r"$(-6)+(-9)=$", "$-15$",
  "$15$", "aplica la regla de signos de la multiplicación", "$-3$", "resta los valores absolutos", "$3$", "resta los valores absolutos y cambia el signo")
S(AD, "M", r"$-14+20+(-9)=$", "$-3$",
  "$-43$", "suma todos los números como negativos", "$15$", "ignora el signo de $-9$", "$3$", "comete un error de signo al final")
assert -14 + 20 - 9 == -3
S(SUS, "B", r"$7-(-5)=$", "$12$",
  "$2$", "trata $-(-5)$ como $-5$", "$-12$", "cambia el signo del resultado", "$-2$", "calcula $5-7$")
S(SUS, "B", r"$-4-9=$", "$-13$",
  "$5$", "calcula $9-4$", "$-5$", "suma $-4+9$ y cambia el signo", "$13$", "pierde el signo negativo")
S(SUS, "M", r"$-10-(-15)=$", "$5$",
  "$-25$", "trata $-(-15)$ como $-15$", "$-5$", "invierte el signo del resultado", "$25$", "suma los valores absolutos")
S(SUS, "M", r"En Punta Arenas la mínima fue $-7\,^\circ$C y la máxima $12\,^\circ$C. ¿Cuál fue la variación de temperatura?", r"$19\,^\circ$C",
  r"$5\,^\circ$C", "resta $12-7$ sin considerar el signo", r"$-19\,^\circ$C", "calcula mínima menos máxima", r"$-5\,^\circ$C", "suma $-7+12$ y cambia el signo")
S(COMB, "M", r"Al resolver $5-3\cdot(5-9)+2$ se obtiene:", "$19$",
  "$-6$", "resta $5-3$ antes de multiplicar", "$-5$", "multiplica $-3\\cdot(-4)$ con signo negativo", "$15$", "cambia el signo del último término")
assert 5 - 3 * (5 - 9) + 2 == 19 and (5 - 3) * (5 - 9) + 2 == -6
S(COMB, "M", r"$-(6-11)+4=$", "$9$",
  "$-1$", "no aplica el signo $-$ delante del paréntesis", "$-13$", "aplica el signo solo al $6$: $-6-11+4$", "$-9$", "cambia el signo del resultado")
S(COMB, "A", r"$4\cdot(12:4-2\cdot3)-2\cdot(8:2-3\cdot5)=$", "$10$",
  "$-34$", "calcula $-2\\cdot(-11)$ como $-22$", "$34$", "comete errores de signo en ambos productos", "$-10$", "cambia el signo del resultado")
assert 4 * (12 // 4 - 6) - 2 * (8 // 2 - 15) == 10
S(COMB, "A", r"$[-3-(-8+2)]-(-4)=$", "$7$",
  "$-1$", "resta $4$ en vez de sumarlo", "$-5$", "trata $-(-6)$ como $-6$", "$-13$", "comete los dos errores de signo")
assert (-3 - (-8 + 2)) - (-4) == 7
S(PROB, "M", r"Un ascensor está en el piso $-3$, sube $8$ pisos y luego baja $6$. ¿En qué piso queda?", "$-1$",
  "$11$", "suma la bajada", "$-17$", "resta la subida", "$5$", "ignora el signo del piso inicial")
S(PROB, "M", r"Una cuenta tiene saldo $-\$\,15{.}000$. Se depositan $\$\,40{.}000$ y se gastan $\$\,32{.}000$. ¿Cuál es el saldo final?", r"$-\$\,7{.}000$",
  r"$\$\,7{.}000$", "comete un error de signo al final", r"$-\$\,87{.}000$", "resta todas las cantidades", r"$\$\,23{.}000$", "ignora que el saldo inicial es negativo")
S(PROB, "A", r"Arquímedes nació el año $287$ a.C. y murió el $212$ a.C. ¿Cuántos años vivió aproximadamente?", "$75$",
  "$499$", "suma los dos años", "$-75$", "resta en el orden contrario", "$76$", "agrega un año como si cruzara el cambio de era")
S(PROB, "A", r"Augusto nació el año $63$ a.C. y murió el $14$ d.C. Si no existe el año $0$, ¿cuántos años vivió aproximadamente?", "$76$",
  "$77$", "calcula $14-(-63)$ sin considerar que no existe el año $0$", "$49$", "resta $63-14$", "$-49$", "calcula $-63+14$")
S(PROB, "M", r"A las 6:00 la temperatura era $-4\,^\circ$C. Bajó $3\,^\circ$C por hora durante $2$ horas y luego subió $5\,^\circ$C. ¿Cuál es la temperatura final?", r"$-5\,^\circ$C",
  r"$7\,^\circ$C", "suma la bajada", r"$-15\,^\circ$C", "resta también la subida", r"$3\,^\circ$C", "ignora el signo de la temperatura inicial")
assert -4 - 6 + 5 == -5 and 4 - 6 + 5 == 3
S(RECTA, "A", r"Si $m<0$ y $n>0$, ¿cuál de las siguientes expresiones es siempre positiva?", "$n-m$",
  r"$m\cdot n$", "es siempre negativa", "$m+n$", "depende de los valores: si $m=-5$ y $n=1$ es negativa", "$m-n$", "es siempre negativa")
V = B.vf
V(RECTA, "B", r"$-10<-3$", True, r"$-10$ está más a la izquierda en la recta numérica.")
V(RECTA, "B", r"El $0$ es un número entero positivo.", False, r"El $0$ no es positivo ni negativo.")
V(OPU, "B", r"$|-7|=7$", True, r"El valor absoluto es la distancia al $0$.")
V(OPU, "M", r"El valor absoluto de un número entero siempre es positivo.", False, r"$|0|=0$, que no es positivo. Es siempre \textbf{no negativo}.")
V(AD, "B", r"La suma de dos enteros negativos es positiva.", False, r"$(-3)+(-5)=-8$.")
V(AD, "M", r"La suma de un número entero y su opuesto es $0$.", True, r"Por ejemplo, $7+(-7)=0$.")
V(SUS, "B", r"Restar un número negativo es lo mismo que sumar su opuesto.", True, r"$9-(-5)=9+5=14$.")
V(SUS, "M", r"$a-b=b-a$ para todos los enteros $a$ y $b$.", False, r"$5-2=3$, pero $2-5=-3$.")
V(SUS, "M", r"La diferencia entre dos números negativos siempre es negativa.", False, r"$-3-(-8)=5$.")
V(COMB, "M", r"$-(4-9)=-5$", False, r"$-(4-9)=-(-5)=5$.")
V(PROB, "A", r"Si la temperatura pasa de $-6\,^\circ$C a $4\,^\circ$C, aumentó $10\,^\circ$C.", True, r"$4-(-6)=10$.")
V(RECTA, "A", r"Entre $-1$ y $0$ no hay números enteros.", True, r"Son enteros consecutivos.")
B.pareados(OPU, "B", "Une cada número con su opuesto.",
           [("$-7$", "$7$"), ("$12$", "$-12$"), ("$0$", "$0$"), ("$-(-3)$", "$-3$"), ("$|-5|$", "$-5$")], ["$3$", "$5$"])
B.pareados(SUS, "B", "Une cada operación con su resultado.",
           [("$-3+8$", "$5$"), ("$-3-8$", "$-11$"), ("$3-8$", "$-5$"), ("$8-(-3)$", "$11$"), ("$-8-(-11)$", "$3$")], ["$-3$", "$-24$"])
assert [-3 + 8, -3 - 8, 3 - 8, 8 + 3, -8 + 11] == [5, -11, -5, 11, 3]
B.pareados(PROB, "M", "Une cada situación con el número entero que la representa.",
           [("Tercer subterráneo", "$-3$"), (r"Deuda de $\$\,5{.}000$", r"$-5{.}000$"), (r"$12\,^\circ$C sobre cero", "$12$"), ("Año $2$ a.C.", "$-2$"),
            ("Nivel del mar", "$0$")], ["$3$", r"$5{.}000$"])
# --- ampliación items_7b_enteros
S(RECTA, "B", r"¿Cuál de los siguientes números está más a la izquierda en la recta numérica?", "$-11$", "$-8$", "compara $8>11$ sin considerar el signo", "$0$", "cree que el $0$ es el menor de todos", "$3$", "cree que los positivos están a la izquierda")
S(RECTA, "M", r"¿Cuántos números enteros hay estrictamente entre $-4$ y $3$?", "$6$", "$7$", "calcula la distancia $3-(-4)$", "$8$", "incluye ambos extremos", "$5$", "olvida contar el $0$")
assert len(range(-3, 3)) == 6
S(RECTA, "M", r"Al ordenar de menor a mayor $-2$, $5$, $-7$, $0$ y $-1$, el número que queda en el centro es:", "$-1$", "$0$", "pone el $0$ siempre al centro", "$-2$", "ordena por valor absoluto", "$-7$", "ordena de mayor a menor los negativos como si fueran positivos")
assert sorted([-2, 5, -7, 0, -1])[2] == -1
S(OPU, "M", r"$|-6|-|4|=$", "$2$", "$-10$", "conserva el signo de $-6$", "$10$", "suma los valores absolutos", "$-2$", "calcula $|4|-|-6|$")
S(OPU, "A", r"¿Qué números enteros están a $5$ unidades de $-2$?", "$3$ y $-7$", "$5$ y $-5$", "calcula la distancia al $0$", "$3$ y $7$", "suma $5$ en ambos sentidos", "$-3$ y $7$", "cambia el signo de las respuestas")
S(AD, "B", r"$-14+6=$", "$-8$", "$-20$", "suma los valores absolutos y conserva el signo negativo", "$8$", "resta los valores absolutos y usa el signo del número menor en valor absoluto", "$20$", "suma los valores absolutos")
S(AD, "M", r"$-7+(-3)+12+(-5)=$", "$-3$", "$3$", "comete un error de signo al final", "$-27$", "suma todos los números como negativos", "$17$", "ignora los signos negativos de $-3$ y $-5$")
assert -7 - 3 + 12 - 5 == -3
S(SUS, "B", r"$-3-8=$", "$-11$", "$5$", "resta los valores absolutos ($8-3$)", "$-5$", "resta los valores absolutos y usa signo negativo", "$11$", "suma los valores absolutos y pierde el signo")
S(SUS, "M", r"$-10-(-4)=$", "$-6$", "$-14$", "trata $-(-4)$ como $-4$", "$6$", "cambia el signo del resultado", "$14$", "suma los valores absolutos")
S(SUS, "A", r"Si $a=-5$ y $b=-9$, entonces $a-b=$", "$4$", "$-14$", "suma los dos números", "$-4$", "calcula $b-a$", "$14$", "suma los valores absolutos")
assert -5 - (-9) == 4
S(COMB, "M", r"$-(8-12)+(-3)=$", "$1$", "$-7$", "no aplica el signo $-$ delante del paréntesis", "$-1$", "cambia el signo del resultado", "$17$", "calcula $8+12-3$")
assert -(8 - 12) + (-3) == 1
S(COMB, "A", r"$15-[-(4-9)+2]=$", "$8$", "$22$", "no aplica el signo $-$ delante del paréntesis interno", "$18$", "elimina el corchete sin cambiar el signo de $2$", "$-8$", "cambia el signo del resultado")
assert 15 - (-(4 - 9) + 2) == 8
S(PROB, "M", r"La temperatura mínima de un día fue $-6\,^\circ$C y la máxima $9\,^\circ$C. ¿Cuál fue la variación entre la mínima y la máxima?", r"$15\,^\circ$C", r"$3\,^\circ$C", "suma $-6+9$", r"$-15\,^\circ$C", "resta en el orden contrario", r"$-3\,^\circ$C", "suma y cambia el signo")
S(PROB, "A", r"Un submarino está a $-120$ m. Sube $45$ m, luego baja $70$ m y después sube $30$ m. ¿A qué profundidad queda?", "$-115$ m", "$-125$ m", "cambia el sentido del último movimiento", "$-5$ m", "resta los valores absolutos de la posición inicial", "$-265$ m", "suma todos los movimientos como bajadas")
assert -120 + 45 - 70 + 30 == -115
V(RECTA, "B", r"Todo número negativo es menor que $0$.", True, r"En la recta numérica, los negativos están a la izquierda del $0$.")
V(OPU, "M", r"El valor absoluto de un número entero puede ser negativo.", False, r"Es una distancia: $|a|\geq0$ para todo $a$.")
V(SUS, "M", r"$-4-(-4)=-8$", False, r"$-4-(-4)=-4+4=0$.")
V(COMB, "A", r"$-(a-b)=b-a$ para cualesquiera enteros $a$ y $b$.", True, r"$-(a-b)=-a+b=b-a$.")
B.pareados(SUS, "M", "Une cada sustracción con su resultado.",
           [("$-5-3$", "$-8$"), ("$5-(-3)$", "$8$"), ("$-5-(-3)$", "$-2$"), ("$-3-(-5)$", "$2$"), ("$0-7$", "$-7$")], ["$7$", "$-15$"])
B.guardar("items_7b_enteros")

# =================================================================== divisibilidad (nivelación 7°)
MD, CR, PR, MC, PB = ("Múltiplos y divisores", "Criterios de divisibilidad", "Números primos y descomposición en factores primos",
                      "MCD y m.c.m. mediante tabla", "Resolución de problemas")
B = BancoItems(NIV7, "7B", "Divisibilidad", "Divisibilidad: múltiplos, divisores, MCD y m.c.m.", "OA 1 de 6.\\textsuperscript{o} (nivelación)", "7B-DIV", semilla=12)
S = B.s
S(MD, "B", r"¿Cuál de los siguientes números es múltiplo de $6$?", "$42$",
  "$3$", "confunde múltiplo con divisor", "$16$", "es par, pero no es múltiplo de $3$", "$63$", "es múltiplo de $3$, pero no de $2$")
S(MD, "B", r"El conjunto de todos los divisores de $18$ es:", r"$\{1,2,3,6,9,18\}$",
  r"$\{2,3,6,9\}$", "omite el $1$ y el propio número", r"$\{18,36,54\}$", "escribe múltiplos en vez de divisores", r"$\{1,2,3,4,6,9,18\}$", "incluye el $4$, que no divide a $18$")
S(MD, "M", r"¿Cuántos divisores tiene $36$?", "$9$",
  "$10$", "cuenta dos veces el $6$ (porque $6\\cdot6=36$)", "$7$", "omite el $1$ y el $36$", "$2$", "cuenta solo los factores primos distintos")
assert sum(36 % k == 0 for k in range(1, 37)) == 9
S(MD, "M", r"¿Cuál es el menor número de tres cifras que es múltiplo de $7$?", "$105$",
  "$100$", "no verifica la divisibilidad", "$107$", "cree que termina en $7$", "$98$", "no tiene tres cifras")
S(CR, "B", r"¿Cuál de los siguientes números es divisible por $3$?", r"$2{.}457$",
  r"$2{.}453$", "cree que basta con que termine en $3$", r"$3{.}104$", "cree que basta con que empiece con $3$", r"$1{.}475$", "cree que basta con que sea impar")
assert 2457 % 3 == 0 and 2453 % 3 and 3104 % 3 and 1475 % 3
S(CR, "B", r"¿Cuál de los siguientes números es divisible por $2$ y por $5$?", r"$3{.}470$",
  r"$3{.}475$", "solo verifica la divisibilidad por $5$", r"$3{.}472$", "solo verifica la divisibilidad por $2$", r"$3{.}457$", "cree que basta con que tenga la cifra $5$")
S(CR, "M", r"¿Qué cifra debe ir en el recuadro para que $4\square8$ sea divisible por $9$?", "$6$",
  "$3$", "busca divisibilidad por $3$ y no por $9$", "$9$", "elige el $9$ sin sumar las cifras", "$0$", "no verifica la suma de las cifras")
assert 468 % 9 == 0 and 438 % 9 and 498 % 9 and 408 % 9
S(CR, "M", r"Un número es divisible por $6$ cuando:", r"es divisible por $2$ y por $3$.",
  r"termina en $6$.", "aplica un criterio que no existe ($16$ no es divisible por $6$)", r"la suma de sus cifras es $6$.", "confunde con el criterio del $3$",
  r"es divisible por $2$ o por $3$.", "basta una sola condición ($9$ no es divisible por $6$)")
S(PR, "B", r"¿Cuál de los siguientes números es primo?", "$29$",
  "$1$", "cree que el $1$ es primo", "$27$", "cree que todo impar es primo", "$51$", "no detecta que $51=3\\cdot17$")
S(PR, "B", r"La descomposición en factores primos de $60$ es:", r"$2^2\cdot3\cdot5$",
  r"$2\cdot3\cdot10$", "el $10$ no es primo", r"$4\cdot15$", "los factores no son primos", r"$2\cdot3\cdot5$", "omite un factor $2$")
S(PR, "M", r"¿Cuál de las siguientes afirmaciones es correcta?", r"El $2$ es el único número primo par.",
  r"El $1$ es un número primo.", "el $1$ tiene un solo divisor", r"Todos los números impares son primos.", "$9$ es impar y no es primo",
  r"Un número primo tiene exactamente un divisor.", "tiene exactamente dos divisores")
S(PR, "M", r"¿Qué número tiene la descomposición $2^3\cdot3^2\cdot5$?", "$360$",
  "$180$", "multiplica base por exponente ($6\\cdot6\\cdot5$)", "$30$", "ignora los exponentes", "$22$", "suma las potencias ($8+9+5$)")
assert 8 * 9 * 5 == 360
S(PR, "A", r"¿Por cuál es el menor número natural que hay que multiplicar $72$ para obtener un cuadrado perfecto?", "$2$",
  "$3$", "cree que el exponente impar es el del $3$ ($72=2^3\\cdot3^2$)", "$6$", "multiplica por todos los primos de la descomposición", "$8$", "multiplica por $2^3$ en vez de completar el exponente")
assert int((72 * 2) ** .5) ** 2 == 144
S(MC, "B", r"El MCD de $12$ y $18$ es:", "$6$",
  "$36$", "calcula el m.c.m.", "$3$", "elige un divisor común que no es el máximo", "$216$", "multiplica los números")
S(MC, "B", r"El m.c.m. de $4$ y $6$ es:", "$12$",
  "$24$", "multiplica los números", "$2$", "calcula el MCD", "$6$", "elige el mayor de los números")
S(MC, "M", r"El MCD de $36$, $48$ y $60$ es:", "$12$",
  "$6$", "elige un divisor común que no es el máximo", "$720$", "calcula el m.c.m.", "$24$", "$24$ divide a $48$, pero no a $36$ ni a $60$")
assert gcd(36, 48, 60) == 12 and lcm(36, 48, 60) == 720
S(MC, "M", r"El m.c.m. de $8$, $12$ y $18$ es:", "$72$",
  "$144$", "usa $2^4$ en vez de $2^3$", r"$1{.}728$", "multiplica los tres números", "$24$", "olvida el $18$")
assert lcm(8, 12, 18) == 72
S(MC, "A", r"El MCD de $12$ y $b$ es $4$, y su m.c.m. es $60$. ¿Cuál es el valor de $b$?", "$20$",
  "$15$", "divide $60:4$", "$48$", "resta $60-12$", "$5$", "divide $60:12$")
assert gcd(12, 20) == 4 and lcm(12, 20) == 60
S(PB, "M", r"Tres corredores tardan $60$, $90$ y $120$ segundos en dar una vuelta a la pista. Si parten juntos, ¿en cuántos segundos vuelven a coincidir en la partida?", "$360$",
  "$30$", "calcula el MCD", "$270$", "suma los tiempos", "$120$", "olvida el tiempo de $90$ s")
assert lcm(60, 90, 120) == 360
S(PB, "M", r"Se quieren cortar dos cintas de $24$ cm y $36$ cm en trozos iguales lo más largos posible, sin que sobre. ¿Cuánto mide cada trozo?", "$12$ cm",
  "$72$ cm", "calcula el m.c.m.", "$6$ cm", "elige un divisor común que no es el máximo", "$60$ cm", "suma los largos")
S(PB, "M", r"Se reparten $48$ lápices y $72$ gomas en bolsas iguales, con la mayor cantidad de bolsas posible y sin que sobre nada. ¿Cuántas bolsas se arman?", "$24$",
  "$144$", "calcula el m.c.m.", "$12$", "elige un divisor común que no es el máximo", "$120$", "suma las cantidades")
assert gcd(48, 72) == 24
S(PB, "A", r"Un bus sale cada $12$ minutos y otro cada $18$ minutos. Si salieron juntos a las 7:00, ¿a qué hora vuelven a salir juntos?", "7:36",
  "7:06", "calcula el MCD", "10:36", "multiplica $12\\cdot18=216$ minutos", "7:30", "suma $12+18$")
S(PB, "A", r"Al agrupar unas fichas de a $4$, de a $6$ o de a $9$, siempre sobra $1$. Si hay más de $50$ y menos de $100$ fichas, ¿cuántas hay?", "$73$",
  "$72$", "olvida sumar la ficha que sobra", "$37$", "no considera que hay más de $50$", "$217$", "multiplica $4\\cdot6\\cdot9$ y suma $1$")
assert all(73 % k == 1 for k in (4, 6, 9))
S(CR, "A", r"Si un número es divisible por $4$ y por $6$, entonces siempre es divisible por:", "$12$",
  "$24$", "multiplica $4\\cdot6$; $12$ es divisible por $4$ y $6$, pero no por $24$", "$10$", "suma $4+6$", "$8$", "cree que debe ser divisible por $2\\cdot4$")
V = B.vf
V(MD, "B", r"El $1$ es divisor de todos los números naturales.", True, r"$n=1\cdot n$.")
V(MD, "B", r"Todo número natural es múltiplo de sí mismo.", True, r"$n=n\cdot1$.")
V(MD, "M", r"Un número tiene una cantidad finita de múltiplos.", False, r"Los múltiplos son infinitos: $n, 2n, 3n,\dots$")
V(CR, "B", r"Un número es divisible por $3$ si termina en $3$.", False, r"$13$ termina en $3$ y no es divisible por $3$. El criterio es que la suma de sus cifras sea múltiplo de $3$.")
V(CR, "M", r"Todo número divisible por $9$ es divisible por $3$.", True, r"Porque $9=3\cdot3$.")
V(CR, "M", r"Todo número divisible por $3$ es divisible por $9$.", False, r"$12$ es divisible por $3$, pero no por $9$.")
V(PR, "B", r"El $1$ es un número primo.", False, r"Un primo tiene exactamente dos divisores; el $1$ tiene uno solo.")
V(PR, "M", r"Todos los números primos son impares.", False, r"El $2$ es primo y es par.")
V(PR, "M", r"La descomposición en factores primos de un número es única, salvo el orden de los factores.", True, r"Es el teorema fundamental de la aritmética.")
V(MC, "M", r"El m.c.m. de dos números siempre es mayor que ambos.", False, r"El m.c.m. de $4$ y $12$ es $12$.")
V(MC, "A", r"Si dos números no tienen divisores comunes salvo el $1$, su m.c.m. es su producto.", True, r"Por ejemplo, m.c.m.$(8,15)=120$.")
V(PB, "A", r"Para repartir en grupos iguales lo más grandes posible se usa el m.c.m.", False, r"Se usa el \textbf{MCD}; el m.c.m. sirve para saber cuándo coinciden eventos que se repiten.")
B.pareados(PR, "B", "Une cada número con su descomposición en factores primos.",
           [("$12$", r"$2^2\cdot3$"), ("$30$", r"$2\cdot3\cdot5$"), ("$49$", r"$7^2$"), ("$100$", r"$2^2\cdot5^2$"), ("$81$", r"$3^4$")], [r"$2\cdot3^2$", r"$2^3\cdot5$"])
B.pareados(MD, "M", "Une cada concepto con su descripción.",
           [("Múltiplo de $n$", "Resultado de multiplicar $n$ por un número natural."), ("Divisor de $n$", "Número que divide a $n$ en forma exacta."),
            ("Número primo", "Tiene exactamente dos divisores."), ("Número compuesto", "Tiene más de dos divisores."),
            ("MCD", "Mayor de los divisores comunes."), ("m.c.m.", "Menor de los múltiplos comunes distintos de $0$.")], ["Tiene un solo divisor."])
B.pareados(MC, "M", "Une cada par de números con su MCD y su m.c.m.",
           [("$6$ y $8$", "MCD $2$; m.c.m. $24$"), ("$10$ y $15$", "MCD $5$; m.c.m. $30$"), ("$9$ y $12$", "MCD $3$; m.c.m. $36$"), ("$5$ y $7$", "MCD $1$; m.c.m. $35$"),
            ("$14$ y $21$", "MCD $7$; m.c.m. $42$")], ["MCD $2$; m.c.m. $48$", "MCD $3$; m.c.m. $108$"])
for a, b, g, l in [(6, 8, 2, 24), (10, 15, 5, 30), (9, 12, 3, 36), (5, 7, 1, 35), (14, 21, 7, 42)]:
    assert gcd(a, b) == g and lcm(a, b) == l
# --- ampliación items_7b_divisibilidad
S(MD, "B", r"¿Cuál de los siguientes números es divisor de $45$?", "$9$", "$90$", "confunde divisor con múltiplo", "$4$", "cree que $45$ es divisible por $4$ porque $4+5=9$", "$6$", "cree que todo divisor de $3$ sirve")
S(MD, "M", r"¿Cuántos múltiplos de $8$ hay entre $1$ y $100$?", "$12$", "$13$", "cuenta también el $0$ o el $104$", "$8$", "confunde con la cantidad de divisores", "$11$", "olvida el $96$")
assert len([k for k in range(1, 101) if k % 8 == 0]) == 12
S(MD, "A", r"La suma de todos los divisores de $28$, sin contar el $28$, es:", "$28$", "$56$", "incluye el propio $28$", "$27$", "omite el $1$", "$14$", "suma solo los divisores pares")
assert sum(k for k in range(1, 28) if 28 % k == 0) == 28
S(CR, "B", r"¿Cuál de los siguientes números es divisible por $4$?", "$316$", "$314$", "cree que basta que sea par", "$406$", "cree que basta que termine en $6$", "$1{.}022$", "cree que basta que sea par")
assert 316 % 4 == 0 and 314 % 4 and 406 % 4 and 1022 % 4
S(CR, "M", r"¿Cuál de las siguientes cifras puede ir en el recuadro para que $73\square$ sea divisible por $3$ y por $2$ a la vez?", "$2$", "$5$", "solo verifica la divisibilidad por $3$", "$4$", "solo verifica que sea par", "$0$", "cree que el $0$ sirve siempre")
assert 732 % 6 == 0 and 735 % 2 and 734 % 3 and 730 % 3
S(CR, "A", r"¿Cuál de los siguientes números es divisible por $3$, por $4$ y por $5$?", "$1{.}020$", "$1{.}015$", "no verifica la divisibilidad por $4$", "$1{.}005$", "no verifica la divisibilidad por $4$", "$1{.}040$", "no verifica la divisibilidad por $3$")
assert 1020 % 60 == 0 and 1015 % 4 and 1005 % 4 and 1040 % 3
S(PR, "B", r"¿Cuántos números primos hay entre $20$ y $30$?", "$2$", "$5$", "cuenta los impares", "$3$", "cuenta el $27$ como primo", "$1$", "olvida el $23$ o el $29$")
S(PR, "M", r"La descomposición en factores primos de $84$ es:", r"$2^2\cdot3\cdot7$", r"$4\cdot3\cdot7$", "deja un factor no primo", r"$2\cdot3\cdot7$", "olvida repetir el $2$", r"$2^2\cdot21$", "no termina de descomponer")
assert 4 * 3 * 7 == 84
S(PR, "A", r"Si $n=2^2\cdot3\cdot5$, ¿cuántos divisores tiene $n$?", "$12$", "$4$", "cuenta solo los factores ($2$, $2$, $3$, $5$)", "$3$", "cuenta los primos distintos", "$60$", "da el número en lugar de sus divisores")
assert len([k for k in range(1, 61) if 60 % k == 0]) == 12
S(MC, "M", r"El MCD de $45$ y $75$ es:", "$15$", "$5$", "elige un divisor común que no es el máximo", "$225$", "calcula el m.c.m.", "$3$", "elige un divisor común que no es el máximo")
assert gcd(45, 75) == 15 and lcm(45, 75) == 225
S(MC, "A", r"Si el MCD de dos números es $6$ y su producto es $216$, su m.c.m. es:", "$36$", "$1{.}296$", "multiplica en vez de dividir", "$210$", "resta $216-6$", "$6$", "confunde MCD con m.c.m.")
S(PB, "M", r"Dos semáforos cambian a verde cada $40$ s y cada $60$ s. Si ahora cambian juntos, ¿en cuántos segundos vuelven a coincidir?", "$120$ s", "$20$ s", "calcula el MCD", "$100$ s", "suma los tiempos", r"$2{.}400$ s", "multiplica los tiempos")
S(PB, "M", r"Un patio rectangular de $12$ m por $18$ m se cubre con baldosas cuadradas iguales, lo más grandes posible y sin cortarlas. ¿Cuánto mide el lado de cada baldosa?", "$6$ m", "$36$ m", "calcula el m.c.m.", "$3$ m", "elige un divisor común que no es el máximo", "$2$ m", "elige el menor divisor común distinto de $1$")
S(PB, "A", r"En el problema anterior (patio de $12$ m por $18$ m con baldosas de lado máximo), ¿cuántas baldosas se necesitan?", "$6$", "$216$", "calcula el área del patio", "$36$", "divide el área por $6$", "$5$", "suma $2+3$")
assert (12 // 6) * (18 // 6) == 6
V(MD, "M", r"El $0$ es múltiplo de todos los números naturales.", True, r"$0=n\cdot0$ para todo $n$.")
V(CR, "M", r"Si un número es divisible por $2$ y por $4$, entonces es divisible por $8$.", False, r"$4$ es divisible por $2$ y por $4$, pero no por $8$.")
V(PR, "A", r"El producto de dos números primos distintos tiene exactamente cuatro divisores.", True, r"Si $n=p\cdot q$, sus divisores son $1$, $p$, $q$ y $pq$.")
V(MC, "M", r"El MCD de dos números es siempre menor que ambos.", False, r"El MCD de $6$ y $12$ es $6$, que es igual a uno de ellos.")
B.pareados(CR, "M", "Une cada condición con el número por el cual el número es divisible.",
           [("La suma de sus cifras es múltiplo de $9$.", "$9$"), ("Termina en $0$ o en $5$.", "$5$"),
            ("Sus dos últimas cifras forman un múltiplo de $4$.", "$4$"), ("Es par y la suma de sus cifras es múltiplo de $3$.", "$6$"),
            ("Termina en $0$.", "$10$")], ["$7$", "$8$"])
B.guardar("items_7b_divisibilidad")

# =================================================================== 8° enteros
MU, PQ, DI, PP, CO, PE = ("Multiplicación de números enteros", "¿Por qué negativo por negativo da positivo?", "División de números enteros",
                          "Propiedades de la multiplicación", "Operaciones combinadas", "Resolución de problemas")
B = BancoItems(NIV8, "8B", "Números enteros", "Números enteros: multiplicación y división", "OA 1", "8B-ENT", semilla=13)
S = B.s
S(MU, "B", r"$(-6)\cdot7=$", "$-42$", "$42$", "olvida la regla de los signos", "$1$", "suma en lugar de multiplicar", "$-13$", "resta en lugar de multiplicar")
S(MU, "B", r"$(-8)\cdot(-5)=$", "$40$", "$-40$", "cree que negativo por negativo da negativo (regla de la suma)", "$-13$", "suma en lugar de multiplicar", "$13$", "suma los valores absolutos")
S(MU, "B", r"El triple de $-15$ es:", "$-45$", "$45$", "olvida el signo", "$-18$", "suma $3$", "$-5$", "divide por $3$")
S(MU, "M", r"$(-2)\cdot(-3)\cdot(-4)=$", "$-24$", "$24$", "no cuenta los factores negativos: son tres (cantidad impar)", "$-9$", "suma los factores", "$9$", "suma los valores absolutos")
S(MU, "M", r"El producto de $15$ factores iguales a $-1$ es:", "$-1$", "$1$", "cree que el producto siempre es positivo", "$-15$", "multiplica $-1$ por la cantidad de factores", "$15$", "cuenta los factores")
S(PQ, "M", r"Observa el patrón: $(-3)\cdot2=-6$, $(-3)\cdot1=-3$, $(-3)\cdot0=0$. ¿Cuánto es $(-3)\cdot(-1)$?", "$3$",
  "$-3$", "conserva el signo del primer factor", "$-4$", "cree que el resultado disminuye en $1$", "$6$", "salta un paso del patrón (aumenta de $3$ en $3$)")
S(PQ, "A", r"¿Cuál de los siguientes argumentos justifica que $(-1)\cdot(-1)=1$?",
  r"$-1\cdot\big(1+(-1)\big)=0$; por la distributiva, $-1+(-1)\cdot(-1)=0$.",
  r"Dos signos iguales se cancelan en cualquier operación.", "en la adición no ocurre: $(-1)+(-1)=-2$",
  r"Porque $-1-1=-2$ y el signo se invierte.", "mezcla sustracción con multiplicación",
  r"El producto de dos enteros siempre es positivo.", "$(-1)\\cdot2=-2$ es negativo")
S(DI, "B", r"$(-56):8=$", "$-7$", "$7$", "olvida la regla de los signos", "$-48$", "suma en lugar de dividir", "$-64$", "resta en lugar de dividir")
S(DI, "B", r"$(-81):(-9)=$", "$9$", "$-9$", "cree que negativo entre negativo da negativo", "$-90$", "suma en lugar de dividir", "$-72$", "resta en lugar de dividir")
S(DI, "M", r"$0:(-5)=$", "$0$", "No está definido.", "confunde con la división por $0$", "$-5$", "cree que el $0$ es neutro de la división", "$5$", "cambia el signo del divisor")
S(DI, "M", r"$(-5):0=$", "No está definido.", "$0$", "confunde con $0:(-5)$", "$-5$", "cree que dividir por $0$ deja igual el número", "$5$", "cambia el signo")
S(DI, "A", r"Si $a\cdot b<0$ y $a<0$, entonces:", "$b>0$", "$b<0$", "aplica la regla de los signos al revés", "$b=0$", "si $b=0$ el producto sería $0$", "No se puede saber.", "la regla de los signos determina el signo de $b$")
S(PP, "B", r"La igualdad $(-4)\cdot7=7\cdot(-4)$ muestra la propiedad:", "conmutativa", "asociativa", "la asociativa cambia la agrupación, no el orden",
  "distributiva", "no hay suma ni resta", "del elemento neutro", "el neutro es el $1$")
S(PP, "M", r"Al aplicar la propiedad distributiva en $-3\cdot(5-2)$ se obtiene:", "$-15+6$",
  "$-15-2$", "multiplica solo el primer término", "$-15-6$", "no aplica la regla de los signos al $-2$", "$15-6$", "cambia el signo de ambos productos")
S(PP, "M", r"El elemento neutro de la multiplicación de números enteros es:", "$1$", "$0$", "confunde con el neutro de la adición", "$-1$", "$(-1)\\cdot a$ cambia el signo de $a$",
  "el opuesto de cada número", "el opuesto es el inverso aditivo")
S(CO, "M", r"$-2\cdot(-3)+4\cdot(-5)=$", "$-14$", "$-26$", "calcula $-2\\cdot(-3)$ como $-6$", "$26$", "suma los valores absolutos de los productos", "$-50$", "opera de izquierda a derecha: $(6+4)\\cdot(-5)$")
assert -2 * -3 + 4 * -5 == -14
S(CO, "M", r"$(-12):(-3)\cdot(-2)=$", "$-8$", "$-2$", "multiplica antes de dividir", "$8$", "comete un error de signo", "$2$", "multiplica antes de dividir y cambia el signo")
S(CO, "M", r"$-4-3\cdot(-5)=$", "$11$", "$35$", "resta antes de multiplicar: $(-7)\\cdot(-5)$", "$-19$", "calcula $-3\\cdot(-5)$ como $-15$", "$-11$", "cambia el signo del resultado")
S(CO, "A", r"$(-5)\cdot[3-(-4)\cdot2]=$", "$-55$", "$55$", "olvida el signo del factor $-5$", "$25$", "calcula $-(-4)\\cdot2$ como $-8$", "$-70$", "resta antes de multiplicar dentro del corchete")
assert -5 * (3 - (-4) * 2) == -55 and -5 * ((3 + 4) * 2) == -70
S(CO, "A", r"$(-36):(-4)-3\cdot(-2)\cdot(-1)=$", "$3$", "$15$", "cuenta mal los signos del producto de tres factores", "$-15$", "cambia el signo del cociente", "$-3$", "cambia el signo del resultado")
assert 9 - 3 * -2 * -1 == 3
S(PE, "M", r"La temperatura era $2\,^\circ$C y bajó $3\,^\circ$C por hora durante $5$ horas. ¿Qué temperatura marca ahora?", r"$-13\,^\circ$C",
  r"$17\,^\circ$C", "suma la bajada", r"$-15\,^\circ$C", "olvida la temperatura inicial", r"$-17\,^\circ$C", "toma la temperatura inicial como $-2$")
S(PE, "M", r"Un buzo desciende $4$ m por minuto desde la superficie. ¿A qué profundidad está a los $7$ minutos?", "$-28$ m",
  "$28$ m", "olvida que descender se representa con signo negativo", "$-11$ m", "suma $4+7$", "$-24$ m", "cuenta un minuto menos")
S(PE, "A", r"En una prueba, cada respuesta correcta suma $4$ puntos y cada incorrecta resta $1$. Ana tuvo $12$ correctas y $8$ incorrectas. ¿Cuál es su puntaje?", "$40$",
  "$56$", "suma los puntos de las incorrectas", "$48$", "ignora las incorrectas", "$80$", "multiplica $4$ por el total de respuestas")
S(PE, "A", r"El producto de dos enteros es $-24$ y su suma es $-2$. ¿Cuáles son?", "$4$ y $-6$",
  "$-4$ y $6$", "su suma es $2$", "$-3$ y $8$", "su suma es $5$", "$3$ y $-8$", "su suma es $-5$")
V = B.vf
V(MU, "B", r"El producto de dos enteros negativos es positivo.", True, r"Por ejemplo, $(-3)\cdot(-4)=12$.")
V(MU, "B", r"$(-3)+(-5)$ es positivo porque ``menos por menos es más''.", False, r"Es $-8$. La regla de los signos es para multiplicar y dividir, no para sumar.")
V(MU, "M", r"Un producto con $5$ factores negativos, y ninguno igual a $0$, es negativo.", True, r"La cantidad de factores negativos es impar.")
V(DI, "B", r"$(-20):4=-5$", True, r"Signos distintos: cociente negativo.")
V(DI, "M", r"$0:(-7)$ no está definido.", False, r"$0:(-7)=0$, porque $(-7)\cdot0=0$.")
V(DI, "M", r"$(-7):0=0$", False, r"La división por $0$ no está definida.")
V(PP, "M", r"La división de números enteros es conmutativa.", False, r"$8:(-2)=-4$, pero $(-2):8$ ni siquiera es entero.")
V(PP, "M", r"$a\cdot(b+c)=a\cdot b+a\cdot c$ para todos los enteros $a$, $b$ y $c$.", True, r"Es la propiedad distributiva.")
V(CO, "M", r"$-2\cdot3+4=-10$", False, r"Primero se multiplica: $-6+4=-2$.")
V(PQ, "A", r"El patrón $(-2)\cdot2=-4$, $(-2)\cdot1=-2$, $(-2)\cdot0=0$ continúa con $(-2)\cdot(-1)=2$.", True, r"Cada resultado aumenta en $2$.")
V(PE, "A", r"Si un buzo está a $-18$ m y sube $3$ m por minuto, en $6$ minutos llega a la superficie.", True, r"$-18+3\cdot6=0$.")
V(DI, "A", r"El cociente de dos enteros siempre es un número entero.", False, r"$7:(-2)$ no es entero.")
B.pareados(MU, "B", "Une cada operación con su resultado.",
           [(r"$(-3)\cdot4$", "$-12$"), (r"$(-3)\cdot(-4)$", "$12$"), (r"$(-24):(-6)$", "$4$"), (r"$24:(-6)$", "$-4$"), (r"$(-1)\cdot(-7)\cdot2$", "$14$")], ["$-7$", "$-14$"])
B.pareados(PP, "M", "Une cada igualdad con la propiedad que muestra.",
           [(r"$(-2)\cdot5=5\cdot(-2)$", "Conmutativa"), (r"$[(-2)\cdot3]\cdot4=(-2)\cdot[3\cdot4]$", "Asociativa"), (r"$-3\cdot(4+1)=-12-3$", "Distributiva"),
            (r"$(-9)\cdot1=-9$", "Elemento neutro"), (r"$(-9)\cdot0=0$", "Elemento absorbente")], ["Conmutatividad de la división"])
B.pareados(PE, "M", "Une cada situación con la operación que la representa.",
           [("Bajar $3$ pisos, $4$ veces", r"$(-3)\cdot4$"), (r"Repartir una deuda de $\$\,12$ entre $3$ personas", r"$(-12):3$"),
            ("Perder $5$ puntos dos veces", r"$(-5)\cdot2$"), (r"Eliminar $3$ deudas de $\$\,4$", r"$(-3)\cdot(-4)$")], [r"$(-3)+4$", r"$12:(-3)$"])
# --- ampliación items_8b_enteros
S(MU, "B", r"$(-9)\cdot(-4)=$", "$36$", "$-36$", "aplica mal la regla de los signos", "$-13$", "suma en vez de multiplicar", "$13$", "suma los valores absolutos")
S(MU, "M", r"$(-1)\cdot(-2)\cdot(-3)\cdot(-4)=$", "$24$", "$-24$", "cree que hay un número impar de factores negativos", "$-10$", "suma los factores", "$10$", "suma los valores absolutos")
S(MU, "A", r"Si el producto de $7$ números enteros distintos de $0$ es negativo, ¿cuántos de ellos pueden ser negativos?", "$1$, $3$, $5$ o $7$", "solo $1$", "cree que basta un negativo", "$2$, $4$ o $6$", "invierte la regla de los signos", "solo $7$", "cree que todos deben ser negativos")
S(PQ, "M", r"Según el patrón $2\cdot(-4)=-8$, $1\cdot(-4)=-4$, $0\cdot(-4)=0$, el producto $(-2)\cdot(-4)$ es:", "$8$", "$-8$", "aplica mal la regla de los signos", "$4$", "cree que aumenta de $4$ en $4$ un solo paso", "$-6$", "suma los factores")
S(DI, "B", r"$72:(-8)=$", "$-9$", "$9$", "aplica mal la regla de los signos", "$-64$", "resta los números", "$-80$", "suma los valores absolutos con signo negativo")
S(DI, "M", r"¿Qué número multiplicado por $-6$ da $54$?", "$-9$", "$9$", "no considera el signo", "$48$", "resta $54-6$", "$-324$", "multiplica en vez de dividir")
S(DI, "A", r"Si $a:b=-3$ y $b=-7$, entonces $a=$", "$21$", "$-21$", "aplica mal la regla de los signos", r"$\dfrac{7}{3}$", "divide $b$ por $a:b$", "$-10$", "suma los números")
S(PP, "M", r"¿Qué propiedad se usa en $(-2)\cdot(5\cdot(-3))=((-2)\cdot5)\cdot(-3)$?", "asociativa", "conmutativa", "no distingue cambio de orden y de agrupación", "distributiva", "no hay suma ni resta", "del elemento neutro", "no aparece el $1$")
S(PP, "A", r"$(-25)\cdot17\cdot(-4)=$", r"$1{.}700$", r"$-1{.}700$", "aplica mal la regla de los signos", "$-12$", "suma los factores", r"$170$", "olvida un cero")
assert (-25) * 17 * (-4) == 1700
S(CO, "M", r"$-3\cdot4-(-20):5=$", "$-8$", "$-16$", "trata $-(-20):5$ como $-4$", "$-28$", "opera de izquierda a derecha sin prioridad", "$8$", "cambia el signo del resultado")
assert -3 * 4 - (-20) // 5 == -8
S(CO, "A", r"$[(-2)\cdot(-3)-10]:(-2)=$", "$2$", "$-2$", "aplica mal la regla de los signos", "$8$", "calcula $(-6-10):(-2)$", "$-8$", "suma $6+10$ y conserva el signo")
assert ((-2) * (-3) - 10) // (-2) == 2
S(CO, "A", r"$-2^2\cdot(-3)+(-2)^3=$", "$4$", "$-20$", "toma $-2^2=4$", "$20$", "cree que $(-2)^3=8$", "$-4$", "cambia el signo del resultado")
assert -2 ** 2 * (-3) + (-2) ** 3 == 4
S(PE, "M", r"Una cuenta tiene un saldo de $-\$\,15{.}000$. Si se cobran $4$ cargos de $\$\,2{.}500$, ¿cuál es el nuevo saldo?", r"$-\$\,25{.}000$", r"$-\$\,5{.}000$", "suma los cargos como abonos", r"$-\$\,17{.}500$", "cobra un solo cargo", r"$\$\,25{.}000$", "pierde el signo del saldo")
S(PE, "A", r"La temperatura bajó desde $6\,^\circ$C hasta $-9\,^\circ$C en $5$ horas, a ritmo constante. ¿Cuál fue la variación por hora?", r"$-3\,^\circ$C", r"$3\,^\circ$C", "olvida que la temperatura baja", r"$-0{,}6\,^\circ$C", "calcula la variación total como $-9+6=-3$", r"$-15\,^\circ$C", "da la variación total")
V(MU, "M", r"El producto de dos números enteros negativos es siempre positivo.", True, r"Por la regla de los signos: $(-)\cdot(-)=(+)$.")
V(DI, "M", r"El cociente de dos enteros siempre es un entero.", False, r"$(-7):2$ no es entero.")
V(PP, "A", r"La división de números enteros es conmutativa.", False, r"$(-8):2=-4$, pero $2:(-8)=-\frac14$.")
V(CO, "M", r"$-3^2=-9$", True, r"La potencia se aplica solo al $3$: $-(3^2)=-9$.")
B.pareados(DI, "M", "Une cada división con su cociente.",
           [("$(-48):6$", "$-8$"), ("$(-48):(-6)$", "$8$"), ("$48:(-12)$", "$-4$"), ("$(-12):(-12)$", "$1$"), ("$0:(-6)$", "$0$")], ["$-1$", "$-6$"])
B.guardar("items_8b_enteros")
