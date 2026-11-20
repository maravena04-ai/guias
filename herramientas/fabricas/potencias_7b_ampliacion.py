"""Ampliación del banco de ítems de Potencias de base 10, 7° básico (7B-NUM-POT).

Agrega preguntas de selección múltiple y de verdadero o falso (incluye problemas breves en contexto) a
contenido/numeros/7B/potencias/items.json, con el mismo formato del banco: instrucción completa, subtema,
dificultad B/M/A, alternativas con el error de cada distractor y justificación de los V o F.

- Cada respuesta numérica se calcula aquí y se comprueba con assert; las alternativas no se repiten.
- Los ítems nuevos llevan origen "ampliacion". Al volver a correr, se reemplazan (no se duplican).
- Las claves se reparten para que el banco completo quede equilibrado entre A, B, C y D.
- Orden del archivo (= orden impreso): selección múltiple, verdadero o falso y pareados; dentro de cada
  sección, por subtema en el orden de la ficha; dentro del subtema, primero los ítems que ya estaban y
  luego los nuevos de lo básico a lo avanzado. Los códigos existentes no cambian.

Uso: python3 herramientas/fabricas/potencias_7b_ampliacion.py
"""
import json
import os
import random
from collections import Counter
from decimal import Decimal as D

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RUTA = os.path.join(RAIZ, "contenido", "numeros", "7B", "potencias", "items.json")
COD = "7B-NUM-POT"


# ------------------------------------------------------------------------------------------- formato
def nl(x):
    """Número en LaTeX con punto de miles y coma decimal: 1{.}250{,}5"""
    x = D(x)
    s = format(x.normalize() if x != x.to_integral_value() else x.to_integral_value(), "f")
    neg = s.startswith("-")
    s = s.lstrip("-")
    ent, _, dec = s.partition(".")
    grupos = []
    while len(ent) > 3:
        grupos.insert(0, ent[-3:])
        ent = ent[:-3]
    grupos.insert(0, ent)
    out = "{.}".join(grupos) + ("{,}" + dec if dec else "")
    return ("-" if neg else "") + out


def N(x, u=""):
    return f"${nl(x)}$" + (f" {u}" if u else "")


def pot(n):
    return f"10^{{{n}}}" if n >= 10 else f"10^{n}"


def P(n, u=""):
    return f"${pot(n)}$" + (f" {u}" if u else "")


def sci(a, n):
    return f"{nl(a)}\\cdot{pot(n)}"


def S(a, n, u=""):
    return f"${sci(a, n)}$" + (f" {u}" if u else "")


def es_cientifica(a):
    return D(1) <= D(a) < D(10)


# ------------------------------------------------------------------------------------------- ítems
SM, VF = [], []


def sm(sub, dif, enunciado, ok, distractores):
    """distractores: lista de (alternativa, error típico)."""
    alts = [ok] + [d for d, _ in distractores]
    assert len(distractores) == 3 and len(set(alts)) == 4, (enunciado, alts)
    SM.append(dict(sub=sub, dif=dif, enunciado=enunciado, ok=ok, dist=distractores))


def vf(sub, dif, enunciado, valor, justificacion):
    assert isinstance(valor, bool)
    VF.append(dict(sub=sub, dif=dif, enunciado=enunciado, valor=valor, justificacion=justificacion))


# ===== 01 Términos de una potencia
sm("01", "B", "En la potencia $10^7$, ¿qué indica el exponente $7$?",
   "Cuántas veces se usa el $10$ como factor.",
   [("Por cuánto hay que multiplicar el $10$.", "multiplica la base por el exponente"),
    ("Cuántas veces se suma el $10$.", "confunde la potencia con una suma repetida"),
    ("El número que se repite como factor.", "confunde el exponente con la base")])
sm("01", "B", "¿Cómo se lee la potencia $10^8$?",
   "Diez elevado a ocho.",
   [("Ocho elevado a diez.", "intercambia la base y el exponente"),
    ("Diez por ocho.", "lee la potencia como una multiplicación de la base por el exponente"),
    ("Ochenta.", "calcula $10\\cdot8$")])
assert 10 ** 7 == 10 * 10 * 10 * 10 * 10 * 10 * 10
sm("01", "M", "Escribe como potencia el producto $10\\cdot10\\cdot10\\cdot10\\cdot10\\cdot10\\cdot10$.",
   P(7),
   [("$7^{10}$", "intercambia la base y el exponente"),
    (P(6), "cuenta los signos de multiplicación en vez de los factores"),
    (N(70), "multiplica la base por la cantidad de factores")])
assert 10 ** 5 == 100000
sm("01", "M", "En la igualdad $10^5=100{.}000$, ¿cuál es el valor de la potencia?",
   N(100000),
   [(N(10), "confunde el valor de la potencia con la base"),
    (N(5), "confunde el valor de la potencia con el exponente"),
    (N(50), "multiplica la base por el exponente")])
assert 10 ** 4 == 10000
sm("01", "A", "Una potencia de base $10$ tiene valor $10{.}000$. ¿Cuál es su exponente?",
   N(4),
   [(N(5), "cuenta todas las cifras en vez de los ceros"),
    (N(1000), "divide el valor por la base"),
    (N(10), "confunde el exponente con la base")])

# ===== 02 Potencias de base 10
sm("02", "B", "Calcula el valor de la potencia $10^5$.",
   N(10 ** 5),
   [(N(50), "multiplica la base por el exponente"),
    (N(10 ** 4), "escribe un cero menos"),
    (N(10 ** 6), "escribe un cero más")])
sm("02", "B", "Escribe el número $10{.}000$ como potencia de $10$.",
   P(4),
   [(P(5), "cuenta todas las cifras en vez de los ceros"),
    (P(3), "cuenta un cero menos"),
    ("$4^{10}$", "intercambia la base y el exponente")])
sm("02", "B", "Una ciudad tiene aproximadamente $10^6$ habitantes. ¿Cuántos habitantes son?",
   N(10 ** 6),
   [(N(60), "multiplica la base por el exponente"),
    (N(10 ** 5), "escribe un cero menos"),
    (N(10 ** 7), "escribe un cero más")])
assert 10 ** 9 == 1000 * 10 ** 6
sm("02", "M", "¿Cuál de las siguientes potencias es igual a mil millones?",
   P(9),
   [(P(6), "confunde mil millones con un millón"),
    (P(12), "confunde mil millones con un billón"),
    (P(8), "cuenta un cero menos")])
assert len(str(10 ** 12)) == 13
sm("02", "M", "¿Cuántas cifras tiene el número $10^{12}$ escrito en forma estándar?",
   N(13),
   [(N(12), "cuenta solo los ceros y olvida el $1$"),
    (N(11), "cuenta un cero menos"),
    (N(120), "multiplica la base por el exponente")])

# ===== 03 El exponente cero
assert 10 ** 0 + 10 ** 0 == 2
sm("03", "B", "Calcula el valor de $10^0+10^0$.",
   N(2),
   [(N(0), "cree que $10^0=0$"),
    (N(20), "cree que $10^0=10$"),
    (N(1), "suma los exponentes como si fuera una multiplicación: $10^{0+0}=1$")])
assert 7 * 10 ** 0 == 7
sm("03", "M", "Calcula el valor de $7\\cdot10^0$.",
   N(7),
   [(N(0), "cree que $10^0=0$"),
    (N(70), "cree que $10^0=10$"),
    (N(1), "cree que toda la expresión vale $1$ porque hay un exponente $0$")])
sm("03", "M", "Observa el patrón $10^3=1{.}000$, $10^2=100$, $10^1=10$. ¿Qué operación se repite para pasar de una potencia a la siguiente?",
   "Dividir por $10$.",
   [("Restar $10$.", "ve que el resultado disminuye y supone una resta"),
    ("Restar $1$ al resultado.", "confunde lo que pasa con el exponente con lo que pasa con el valor"),
    ("Dividir por $2$.", "no relaciona el patrón con la base $10$")])
assert 3 * 10 ** 2 + 5 * 10 ** 0 - 10 ** 0 == 304
sm("03", "A", "Calcula el valor de $3\\cdot10^2+5\\cdot10^0-10^0$.",
   N(304),
   [(N(300), "cree que $10^0=0$"),
    (N(340), "cree que $10^0=10$: $300+50-10$"),
    (N(306), "suma el último término en vez de restarlo")])

# ===== 04 Valor posicional y potencias de 10
assert str(256000)[0] == "2" and len(str(256000)) - 1 == 5
sm("04", "B", "En el número $256{.}000$, ¿qué valor tiene la cifra $2$?",
   f"${2}\\cdot{pot(5)}$",
   [(f"$2\\cdot{pot(6)}$", "cuenta todas las cifras para el exponente"),
    (f"$2\\cdot{pot(4)}$", "cuenta un lugar menos"),
    (N(2), "da la cifra y no su valor posicional")])


def valor_cifra(numero, cifra):
    s = str(numero)
    return [len(s) - 1 - k for k, c in enumerate(s) if c == str(cifra)]


assert valor_cifra(13502, 3) == [3] and valor_cifra(31502, 3) == [4] and valor_cifra(1352, 3) == [2] and valor_cifra(130502, 3) == [4]
sm("04", "M", "¿En cuál de los siguientes números la cifra $3$ vale $3\\cdot10^3$?",
   N(13502),
   [(N(31502), "toma la cifra de las decenas de mil"),
    (N(1352), "toma la cifra de las centenas"),
    (N(130502), "busca el $3$ en la tercera posición desde la izquierda")])
assert 8 * 10 ** 4 == 80000
sm("04", "M", "Una cifra vale $8\\cdot10^4$. ¿Qué posición ocupa en el número?",
   "Las decenas de mil.",
   [("Las unidades de mil.", "cuenta un lugar menos"),
    ("Las centenas de mil.", "cuenta un lugar más"),
    ("Las decenas.", "asocia $10^4$ con las decenas porque la base es $10$")])
assert valor_cifra(8390000, 3) == [5]
sm("04", "M", "Un auto cuesta $\\$8{.}390{.}000$. ¿Qué valor tiene la cifra $3$ en ese precio?",
   f"$3\\cdot{pot(5)}$ pesos",
   [(f"$3\\cdot{pot(6)}$ pesos", "cuenta todas las cifras para el exponente"),
    (f"$3\\cdot{pot(4)}$ pesos", "cuenta un lugar menos"),
    ("$3$ pesos", "da la cifra y no su valor posicional")])
assert (5 * 10 ** 6) // (5 * 10 ** 1) == 10 ** 5
sm("04", "A", "¿Cuántas veces mayor es el valor de la cifra $5$ en $5{.}000{.}000$ que el valor de la cifra $5$ en $50$?",
   P(5),
   [(P(6), "compara con el valor de $5$ unidades"),
    (P(7), "suma los exponentes en vez de restarlos"),
    (P(4), "cuenta un lugar menos")])

# ===== 05 Descomposición con potencias de 10
assert 3 * 10 ** 3 + 7 * 10 ** 2 + 4 == 3704
sm("05", "B", "¿Cuál es la descomposición de $3{.}704$ con potencias de $10$?",
   "$3\\cdot10^3+7\\cdot10^2+4\\cdot10^0$",
   [("$3\\cdot10^3+7\\cdot10^2+4\\cdot10^1$", "usa $10^1$ para las unidades"),
    ("$3\\cdot10^4+7\\cdot10^3+4\\cdot10^1$", "cuenta todas las cifras para el primer exponente"),
    ("$3\\cdot10^3+7\\cdot10^1+4\\cdot10^0$", "se salta el cero y corre la posición del $7$")])
assert 5 * 10 ** 5 + 8 * 10 == 500080
sm("05", "M", "¿Cuál es la descomposición de $500{.}080$ con potencias de $10$?",
   "$5\\cdot10^5+8\\cdot10^1$",
   [("$5\\cdot10^5+8\\cdot10^2$", "cuenta mal la posición del $8$"),
    ("$5\\cdot10^6+8\\cdot10^1$", "cuenta todas las cifras para el exponente del $5$"),
    ("$5\\cdot10^4+8\\cdot10^1$", "cuenta un lugar menos para el $5$")])
assert sum(c != "0" for c in "7006030") == 3 and "7006030".count("0") == 4
sm("05", "M", "¿Cuántos términos distintos de cero tiene la descomposición de $7{.}006{.}030$ con potencias de $10$?",
   N(3),
   [(N(7), "cuenta todas las cifras"),
    (N(4), "cuenta los ceros en vez de las cifras distintas de cero"),
    (N(1), "cree que solo se escribe la primera cifra")])
assert 6 * 10 ** 5 + 4 * 10 ** 3 + 9 * 10 ** 1 == 604090
sm("05", "A", "En la descomposición $604{.}090=6\\cdot10^5+4\\cdot10^3+9\\cdot10^{\\square}$, ¿qué exponente va en el recuadro?",
   N(1),
   [(N(2), "cuenta las posiciones partiendo desde $1$ en las unidades"),
    (N(0), "confunde las decenas con las unidades"),
    (N(5), "cuenta la posición del $9$ desde la izquierda")])

# ===== 06 Composición de números
assert 7 * 10 ** 3 + 5 * 10 == 7050
sm("06", "B", "Escribe el número que corresponde a la descomposición $7\\cdot10^3+5\\cdot10^1$.",
   N(7050),
   [(N(75), "junta las cifras sin completar con ceros"),
    (N(7500), "no deja el cero de las centenas"),
    (N(7005), "usa $10^1$ como si fueran las unidades")])
assert 2 * 10 ** 4 + 5 * 10 ** 2 + 3 == 20503
sm("06", "B", "Una biblioteca tiene $2\\cdot10^4+5\\cdot10^2+3\\cdot10^0$ libros. ¿Cuántos libros tiene?",
   N(20503),
   [(N(253), "junta las cifras sin completar con ceros"),
    (N(20530), "cree que $10^0=10$"),
    (N(2053), "cuenta un cero menos en $10^4$")])
assert 3 * 10 ** 5 + 4 * 10 ** 4 == 340000
sm("06", "M", "Un colegio reunió $3\\cdot10^5+4\\cdot10^4$ pesos en una campaña solidaria. ¿Cuánto dinero reunió?",
   "$\\$340{.}000$",
   [("$\\$34{.}000$", "cuenta un cero menos en cada potencia"),
    ("$\\$304{.}000$", "pone el $4$ en las unidades de mil"),
    ("$\\$3{.}400{.}000$", "cuenta un cero más en cada potencia")])
assert 4 * 10 + 9 * 10 ** 4 + 2 == 90042
sm("06", "M", "Escribe el número que corresponde a la descomposición $4\\cdot10^1+9\\cdot10^4+2\\cdot10^0$.",
   N(90042),
   [(N(492), "junta las cifras en el orden en que aparecen"),
    (N(942), "ordena las cifras pero no completa con ceros"),
    (N(9042), "cuenta un cero menos en $10^4$")])
assert 5 * 10 ** 3 + 12 * 10 ** 2 == 6200
sm("06", "A", "Ana escribió $5\\cdot10^3+12\\cdot10^2$. ¿Qué número representa?",
   N(6200),
   [(N(51200), "escribe las cifras una tras otra"),
    (N(1700), "suma $5+12$ y multiplica por $10^2$"),
    (N(5012), "pone el $12$ en las unidades")])

# ===== 07 Multiplicación por potencias de 10
assert 45 * 10 ** 3 == 45000
sm("07", "B", "Calcula el valor de $45\\cdot10^3$.",
   N(45000),
   [(N(4500), "agrega un cero menos"),
    (N(450000), "agrega un cero más"),
    (N(135), "multiplica $45$ por el exponente")])
assert D("2.6") * 10 == 26
sm("07", "B", "Calcula el valor de $2{,}6\\cdot10^1$.",
   N(26),
   [(N(260), "agrega un cero además de correr la coma"),
    (N(D("0.26")), "corre la coma hacia la izquierda"),
    ("$2{,}60$", "agrega un cero al final en vez de correr la coma")])
assert D("0.305") * 10 ** 2 == D("30.5")
sm("07", "M", "Calcula el valor de $0{,}305\\cdot10^2$.",
   N(D("30.5")),
   [(N(D("3.05")), "corre la coma un solo lugar"),
    (N(305), "corre la coma tres lugares"),
    ("$0{,}30500$", "agrega ceros al final en vez de correr la coma")])
assert D("4.5") * 10 ** 3 == 4500
sm("07", "M", "Una hoja de papel pesa $4{,}5$ g. ¿Cuánto pesa un paquete de $10^3$ hojas?",
   N(4500, "g"),
   [(N(450, "g"), "corre la coma dos lugares"),
    (N(45000, "g"), "corre la coma cuatro lugares"),
    (N(D("13.5"), "g"), "multiplica $4{,}5$ por el exponente")])
assert D("0.085") * 10 ** 4 == 850
sm("07", "A", "Un dron recorre $0{,}085$ km cada segundo. ¿Cuántos kilómetros recorre en $10^4$ segundos?",
   N(850, "km"),
   [(N(85, "km"), "corre la coma tres lugares"),
    (N(8500, "km"), "corre la coma cinco lugares"),
    (N(D("0.0000085"), "km"), "divide en vez de multiplicar")])

# ===== 08 División por potencias de 10
assert D(7300) / 10 ** 2 == 73
sm("08", "B", "Calcula el valor de $7{.}300:10^2$.",
   N(73),
   [(N(730000), "multiplica en vez de dividir"),
    (N(730), "corre la coma un solo lugar"),
    (N(D("7.3")), "corre la coma tres lugares")])
assert D(9) / 10 ** 4 == D("0.0009")
sm("08", "M", "Calcula el valor de $9:10^4$.",
   N(D("0.0009")),
   [(N(D("0.009")), "corre la coma tres lugares"),
    (N(90000), "multiplica en vez de dividir"),
    (N(D("0.00009")), "corre la coma cinco lugares")])
assert D(25) / 10 ** 2 == D("0.25")
sm("08", "M", "Una cinta de $25$ m se corta en $10^2$ trozos iguales. ¿Cuánto mide cada trozo?",
   N(D("0.25"), "m"),
   [(N(2500, "m"), "multiplica en vez de dividir"),
    (N(D("2.5"), "m"), "corre la coma un solo lugar"),
    (N(D("0.025"), "m"), "corre la coma tres lugares")])
assert D(480) / 10 ** 3 == D("0.48")
sm("08", "M", "¿Qué número dividido por $10^3$ da como resultado $0{,}48$?",
   N(480),
   [(N(48), "corre la coma dos lugares"),
    (N(4800), "corre la coma cuatro lugares"),
    (N(D("0.00048")), "divide $0{,}48$ por $10^3$ en vez de multiplicar")])
assert D(5000000) / 10 ** 3 == 5000
sm("08", "A", "Un premio de $\\$5{.}000{.}000$ se reparte en partes iguales entre $10^3$ personas. ¿Cuánto recibe cada una?",
   "$\\$5{.}000$",
   [("$\\$50{.}000$", "quita dos ceros en vez de tres"),
    ("$\\$500$", "quita cuatro ceros en vez de tres"),
    ("$\\$5{.}000{.}000{.}000$", "multiplica en vez de dividir")])

# ===== 09 Multiplicación y división de potencias de base 10
sm("09", "B", "Reduce a una sola potencia la expresión $10^2\\cdot10^6$.",
   P(2 + 6),
   [(P(2 * 6), "multiplica los exponentes"),
    ("$100^8$", "multiplica también las bases"),
    (P(6 - 2), "resta los exponentes")])
sm("09", "B", "Reduce a una sola potencia la expresión $10^9:10^3$.",
   P(9 - 3),
   [(P(9 // 3), "divide los exponentes"),
    (P(9 + 3), "suma los exponentes"),
    ("$1^6$", "divide también las bases")])
assert 10 * 10 ** 4 * 10 ** 2 == 10 ** 7
sm("09", "M", "Reduce a una sola potencia la expresión $10\\cdot10^4\\cdot10^2$.",
   P(7),
   [(P(6), "olvida que $10=10^1$"),
    (P(8), "multiplica los exponentes $4$ y $2$"),
    ("$30^7$", "suma las bases")])
assert D(10 ** 7) / (10 ** 3 * 10 ** 2) == 100
sm("09", "A", "Calcula el valor de $\\dfrac{10^7}{10^3\\cdot10^2}$.",
   N(100),
   [(N(10 ** 4), "resta solo el exponente $3$"),
    (N(10 ** 5), "resta solo el exponente $2$"),
    (N(10 ** 12), "suma todos los exponentes")])
assert 10 ** 6 * 10 ** 3 == 10 ** 9
sm("09", "A", "Un servidor procesa $10^6$ datos por segundo. ¿Cuántos datos procesa en $10^3$ segundos?",
   P(9),
   [(P(18), "multiplica los exponentes"),
    (P(3), "resta los exponentes"),
    ("$100^9$", "multiplica también las bases")])

# ===== 10 Notación científica
assert 3 * 10 ** 6 == 3000000
sm("10", "B", "Escribe el número $3{.}000{.}000$ en notación científica.",
   S(3, 6),
   [(S(3, 7), "cuenta todas las cifras para el exponente"),
    (S(30, 5), "el factor no queda entre $1$ y $10$"),
    (S(3, 5), "cuenta un cero menos")])
sm("10", "B", "¿Cuál de las siguientes expresiones está escrita en notación científica?",
   S(D("9.1"), 5),
   [(S(91, 4), "no revisa que el factor sea menor que $10$"),
    (S(D("0.91"), 6), "no revisa que el factor sea mayor o igual que $1$"),
    (f"${nl(D('9.1'))}+{pot(5)}$", "suma la potencia en vez de multiplicarla")])
assert es_cientifica(D("9.1")) and not es_cientifica(91) and not es_cientifica(D("0.91"))
assert D("6.04") * 10 ** 8 == 604000000
sm("10", "M", "Escribe el número $604{.}000{.}000$ en notación científica.",
   S(D("6.04"), 8),
   [(S(D("6.4"), 8), "omite el cero que está entre cifras"),
    (S(604, 6), "el factor no queda entre $1$ y $10$"),
    (S(D("6.04"), 9), "cuenta todas las cifras para el exponente")])
assert D("19800000") == D("1.98") * 10 ** 7
sm("10", "M", "La población de Chile es de aproximadamente $19{.}800{.}000$ habitantes. ¿Cómo se escribe en notación científica?",
   S(D("1.98"), 7, "habitantes"),
   [(S(D("19.8"), 6, "habitantes"), "el factor no queda entre $1$ y $10$"),
    (S(D("1.98"), 6, "habitantes"), "cuenta un lugar menos al correr la coma"),
    (S(D("1.98"), 8, "habitantes"), "cuenta todas las cifras para el exponente")])
assert (4 * 10 ** 6) * (5 * 10 ** 3) == 2 * 10 ** 10
sm("10", "A", "Calcula $\\left(4\\cdot10^6\\right)\\cdot\\left(5\\cdot10^3\\right)$ y escribe el resultado en notación científica.",
   S(2, 10),
   [(S(20, 9), "no ajusta el factor para que quede entre $1$ y $10$"),
    (S(2, 9), "ajusta el factor pero no aumenta el exponente"),
    (S(9, 9), "suma los factores en vez de multiplicarlos")])

# ===== 11 Lectura y comparación en notación científica
assert D("4.5") * 10 ** 5 == 450000
sm("11", "B", "Escribe en forma estándar el número $4{,}5\\cdot10^5$.",
   N(450000),
   [(N(4500000), "agrega cinco ceros después del $5$"),
    (N(45000), "corre la coma cuatro lugares"),
    ("$4{,}50000$", "agrega ceros al final en vez de correr la coma")])
assert 6 * 10 ** 4 < 5 * 10 ** 5
sm("11", "B", "¿Qué signo va en el recuadro? \\ $6\\cdot10^4\\ \\square\\ 5\\cdot10^5$",
   "$<$",
   [("$>$", "compara solo los factores: $6>5$"),
    ("$=$", "suma factor y exponente: $6+4=5+5$"),
    ("No se pueden comparar.", "cree que solo se comparan números con el mismo exponente")])
assert D("2.3") * 10 ** 9 == 2300000000
sm("11", "M", "¿Cómo se lee el número $2{,}3\\cdot10^9$?",
   "Dos mil trescientos millones.",
   [("Doscientos treinta millones.", "cuenta un lugar menos al correr la coma"),
    ("Veintitrés mil millones.", "cuenta un lugar más al correr la coma"),
    ("Dos millones trescientos mil.", "confunde $10^9$ con $10^6$")])
L = [3 * 10 ** 6, 9 * 10 ** 5, D("1.2") * 10 ** 6]
assert sorted(L) == [9 * 10 ** 5, D("1.2") * 10 ** 6, 3 * 10 ** 6]
sm("11", "M", "Ordena de menor a mayor los números $3\\cdot10^6$, $9\\cdot10^5$ y $1{,}2\\cdot10^6$.",
   "$9\\cdot10^5,\\ 1{,}2\\cdot10^6,\\ 3\\cdot10^6$",
   [("$1{,}2\\cdot10^6,\\ 3\\cdot10^6,\\ 9\\cdot10^5$", "compara solo los factores"),
    ("$9\\cdot10^5,\\ 3\\cdot10^6,\\ 1{,}2\\cdot10^6$", "con igual exponente, compara mal los factores"),
    ("$3\\cdot10^6,\\ 1{,}2\\cdot10^6,\\ 9\\cdot10^5$", "ordena de mayor a menor")])
assert D("5.8") * 10 ** 7 < D("1.08") * 10 ** 8 < D("2.28") * 10 ** 8
sm("11", "A", "Las distancias medias al Sol de tres planetas son: Mercurio $5{,}8\\cdot10^7$ km, Venus $1{,}08\\cdot10^8$ km y Marte $2{,}28\\cdot10^8$ km. ¿Cuál de las siguientes afirmaciones es correcta?",
   "Mercurio es el más cercano al Sol, porque su exponente es el menor.",
   [("Venus es el más cercano al Sol, porque $1{,}08$ es el factor menor.", "compara solo los factores"),
    ("Mercurio es el más lejano al Sol, porque $5{,}8$ es el factor mayor.", "compara solo los factores, sin mirar el exponente"),
    ("Venus y Marte están a la misma distancia, porque tienen el mismo exponente.", "cree que igual exponente significa igual número")])

# ===== 12 Resolución de problemas
assert 2 * 10 ** 4 * 10 ** 3 == 2 * 10 ** 7
sm("12", "M", "Una persona respira unas $2\\cdot10^4$ veces al día. ¿Cuántas veces respira en $10^3$ días?",
   S(2, 7, "veces"),
   [(S(2, 12, "veces"), "multiplica los exponentes"),
    (S(20, 7, "veces"), "multiplica también el factor por $10$"),
    (S(2, 1, "veces"), "resta los exponentes")])
assert D("3.5") * 10 ** 4 * 10 ** 2 == D("3.5") * 10 ** 6
sm("12", "M", "Una fábrica produce $3{,}5\\cdot10^4$ botellas al día. ¿Cuántas botellas produce en $10^2$ días?",
   S(D("3.5"), 6, "botellas"),
   [(S(D("3.5"), 8, "botellas"), "multiplica los exponentes"),
    (S(35, 6, "botellas"), "multiplica también el factor por $10$"),
    (S(D("3.5"), 2, "botellas"), "resta los exponentes")])
assert 4 * 10 ** 6 / 10 ** 3 == 4 * 10 ** 3
sm("12", "M", "Una mina extrae $4\\cdot10^6$ kg de cobre al año. ¿Cuántas toneladas son? ($1$ t $=10^3$ kg)",
   S(4, 3, "t"),
   [(S(4, 9, "t"), "multiplica en vez de dividir"),
    (S(4, 2, "t"), "divide los exponentes"),
    (S(4, 6, "t"), "no convierte los kilogramos a toneladas")])
assert D("0.02") * 10 ** 6 / 1000 == 20
sm("12", "A", "Un grano de arroz pesa unos $0{,}02$ g. ¿Cuántos kilogramos pesan $10^6$ granos? ($1$ kg $=10^3$ g)",
   N(20, "kg"),
   [(N(20000, "kg"), "calcula los gramos y no los convierte a kilogramos"),
    (N(2, "kg"), "corre la coma un lugar de más al convertir"),
    (N(200, "kg"), "corre la coma un lugar de menos al convertir")])
assert (3 * 10 ** 5) * (5 * 10 ** 2) == D("1.5") * 10 ** 8
sm("12", "A", "La luz recorre unos $3\\cdot10^5$ km por segundo y la luz del Sol tarda unos $5\\cdot10^2$ segundos en llegar a la Tierra. ¿Qué distancia recorre, en notación científica?",
   S(D("1.5"), 8, "km"),
   [(S(D("1.5"), 7, "km"), "ajusta el factor pero no aumenta el exponente"),
    (S(8, 7, "km"), "suma los factores en vez de multiplicarlos"),
    (S(D("1.5"), 10, "km"), "multiplica los exponentes")])
assert D(9 * 10 ** 6) / D("45000") == 200
sm("12", "A", "Un estadio tiene capacidad para $4{,}5\\cdot10^4$ personas. ¿Cuántos estadios llenos se necesitan para reunir a $9\\cdot10^6$ personas?",
   N(200),
   [(N(2000), "resta mal los exponentes"),
    (N(20), "cuenta un cero menos"),
    (S(D("4.05"), 11), "multiplica en vez de dividir")])

# =========================================================================== verdadero o falso
vf("01", "B", "En $10^6$, el número $10$ se usa $6$ veces como factor.", True,
   "$10^6=10\\cdot10\\cdot10\\cdot10\\cdot10\\cdot10$: el exponente indica cuántas veces se repite la base como factor.")
vf("01", "M", "$10^4=10\\cdot4=40$", False,
   "La potencia no es base por exponente: $10^4=10\\cdot10\\cdot10\\cdot10=10{.}000$.")
assert str(10 ** 5).count("0") == 5
vf("02", "B", "$10^5$ escrito en forma estándar tiene $5$ ceros.", True, "$10^5=100{.}000$: un $1$ seguido de $5$ ceros.")
assert 10 ** 5 // 10 ** 4 == 10
vf("02", "M", "Un juguete cuesta $10^4$ pesos. Con $\\$100{.}000$ se pueden comprar exactamente $10$ juguetes.", True,
   "$100{.}000=10^5$ y $10^5:10^4=10^1=10$ juguetes.")
vf("03", "B", "$10^0=0$, porque el exponente es cero.", False,
   "Siguiendo el patrón $10^2=100$, $10^1=10$, se divide por $10$: $10^0=10:10=1$.")
vf("03", "M", "Si Pedro tiene $10^0$ hermanos, entonces tiene un solo hermano.", True, "$10^0=1$.")
assert valor_cifra(9021, 9) == [3]
vf("04", "B", "En $9{.}021$, la cifra $9$ vale $9\\cdot10^4$.", False,
   "El $9$ está en las unidades de mil: vale $9\\cdot10^3=9{.}000$.")
assert valor_cifra(3450000, 4) == [5]
vf("04", "M", "En un precio de $\\$3{.}450{.}000$, la cifra $4$ vale $4\\cdot10^5$ pesos.", True,
   "El $4$ está en las centenas de mil: $4\\cdot10^5=400{.}000$ pesos.")
assert 6 * 10 ** 4 + 3 * 10 ** 2 == 60300
vf("05", "M", "$60{.}300=6\\cdot10^4+3\\cdot10^2$", True,
   "$6\\cdot10^4=60{.}000$ y $3\\cdot10^2=300$; las demás cifras son $0$.")
assert 8 * 10 ** 2 + 1 * 10 ** 0 == 801
vf("06", "B", "$8\\cdot10^2+1\\cdot10^0=801$", True, "$800+1=801$.")
assert 2 * 10 ** 5 + 5 * 10 ** 3 == 205000
vf("06", "M", "Una donación de $2\\cdot10^5+5\\cdot10^3$ pesos equivale a $\\$250{.}000$.", False,
   "$2\\cdot10^5+5\\cdot10^3=200{.}000+5{.}000=\\$205{.}000$; el $5$ va en las unidades de mil.")
assert 350 * 10 ** 2 == 35000
vf("07", "B", "Si un lápiz cuesta $\\$350$, entonces $10^2$ lápices cuestan $\\$35{.}000$.", True,
   "$350\\cdot10^2=35{.}000$: se agregan dos ceros.")
assert D("0.05") * 10 ** 3 == 50
vf("07", "M", "Una gota de agua tiene $0{,}05$ mL. Entonces $10^3$ gotas tienen $5$ mL.", False,
   "$0{,}05\\cdot10^3=50$: la coma se corre tres lugares, son $50$ mL.")
assert D(2500000) / 10 ** 2 == 25000
vf("08", "M", "Si $\\$2{.}500{.}000$ se reparten en partes iguales entre $10^2$ personas, cada una recibe $\\$25{.}000$.", True,
   "$2{.}500{.}000:10^2=25{.}000$: se quitan dos ceros.")
assert D(18) / 10 ** 3 == D("0.018")
vf("08", "A", "Una tela de $18$ m se corta en $10^3$ trozos iguales. Cada trozo mide $0{,}18$ m.", False,
   "$18:10^3=0{,}018$: la coma se corre tres lugares a la izquierda, cada trozo mide $0{,}018$ m.")
assert 10 ** 6 // 10 ** 2 == 10 ** 4
vf("09", "M", "$10^6:10^2=10^3$", False, "Se restan los exponentes, no se dividen: $10^{6-2}=10^4$.")
assert 10 ** 4 * 10 ** 2 == 10 ** 6
vf("09", "A", "Una biblioteca digital tiene $10^4$ libros de $10^2$ páginas cada uno. En total tiene $10^6$ páginas.", True,
   "$10^4\\cdot10^2=10^{4+2}=10^6$ páginas.")
assert es_cientifica(D("5.6"))
vf("10", "B", "$5{,}6\\cdot10^4$ está escrito en notación científica.", True,
   "El factor $5{,}6$ es mayor o igual que $1$ y menor que $10$.")
assert D(384000) == D("3.84") * 10 ** 5
vf("10", "M", "La distancia media de la Tierra a la Luna es de $384{.}000$ km, es decir, $3{,}84\\cdot10^5$ km.", True,
   "La coma se corre $5$ lugares: $384{.}000=3{,}84\\cdot10^5$.")
assert (2 * 10 ** 3) * (6 * 10 ** 4) == D("1.2") * 10 ** 8
vf("10", "A", "$\\left(2\\cdot10^3\\right)\\cdot\\left(6\\cdot10^4\\right)=12\\cdot10^7$ y ese resultado está escrito en notación científica.", False,
   "El producto vale $12\\cdot10^7$, pero $12\\ge10$: en notación científica es $1{,}2\\cdot10^8$.")
assert 3 * 10 ** 5 == 300000
vf("11", "B", "$3\\cdot10^5$ se lee «trescientos mil».", True, "$3\\cdot10^5=300{.}000$.")
assert D("8.5") * 10 ** 6 < D("1.2") * 10 ** 7
vf("11", "M", "Un país tiene $8{,}5\\cdot10^6$ habitantes y otro tiene $1{,}2\\cdot10^7$. El primero tiene más habitantes, porque $8{,}5>1{,}2$.", False,
   "Primero se compara el exponente: $10^7>10^6$, así que el segundo tiene más ($12{.}000{.}000>8{.}500{.}000$).")
assert D("1.5") * 10 ** 4 * 10 == D("1.5") * 10 ** 5
vf("12", "M", "Un auto recorre $1{,}5\\cdot10^4$ km al año. En $10$ años recorre $1{,}5\\cdot10^5$ km.", True,
   "$1{,}5\\cdot10^4\\cdot10^1=1{,}5\\cdot10^5$ km.")
assert 5 * 10 ** 3 / 10 ** 3 == 5
vf("12", "M", "Una hormiga mide $5$ mm. Si $10^3$ hormigas se ponen en fila, la fila mide $5$ m. ($1$ m $=10^3$ mm)", True,
   "$5\\cdot10^3=5{.}000$ mm y $5{.}000:10^3=5$ m.")
assert D(2 * 10 ** 6) / (5 * 10 ** 3) == 400
vf("12", "A", "Un camión lleva $5\\cdot10^3$ kg por viaje. Para trasladar $2\\cdot10^6$ kg necesita $4\\cdot10^2$ viajes.", True,
   "$2\\cdot10^6:\\left(5\\cdot10^3\\right)=0{,}4\\cdot10^3=400=4\\cdot10^2$ viajes.")
assert 3 * 10 ** 5 * 2 == 6 * 10 ** 5
vf("12", "A", "En una comuna de $3\\cdot10^5$ habitantes, cada persona recicla $2$ kg a la semana. En total se reciclan $6\\cdot10^6$ kg semanales.", False,
   "$3\\cdot10^5\\cdot2=6\\cdot10^5$ kg: multiplicar por $2$ no cambia el exponente.")


# =========================================================================== términos pareados
TP = []


def tp(sub, dif, enunciado, pares, sobrantes, semilla):
    """pares: lista de (columna A, columna B correcta). sobrantes: opciones de la columna B que no se usan."""
    a = [x for x, _ in pares]
    b = [y for _, y in pares] + list(sobrantes)
    assert len(set(a)) == len(a) and len(set(b)) == len(b), (enunciado, b)
    random.Random(semilla).shuffle(b)
    TP.append(dict(sub=sub, dif=dif, enunciado=enunciado, columna_a=a, columna_b=b,
                   pares={str(k + 1): chr(97 + b.index(y)) for k, (_, y) in enumerate(pares)}))


assert valor_cifra(4705, 7) == [2] and valor_cifra(17060, 7) == [3] and valor_cifra(370000, 7) == [4] and valor_cifra(7, 7) == [0] and valor_cifra(2470, 7) == [1]
tp("04", "M", "Une cada número con el valor de su cifra $7$.",
   [("$4{.}705$", "$7\\cdot10^2$"), ("$17{.}060$", "$7\\cdot10^3$"), ("$370{.}000$", "$7\\cdot10^4$"),
    ("$2{.}470$", "$7\\cdot10^1$"), ("$7$", "$7\\cdot10^0$")],
   ["$7\\cdot10^5$", "$7\\cdot10^6$"], 11)
C = [(6 * 10 ** 4 + 2 * 10 ** 1, "$6\\cdot10^4+2\\cdot10^1$"), (6 * 10 ** 3 + 2 * 10 ** 2, "$6\\cdot10^3+2\\cdot10^2$"),
     (2 * 10 ** 4 + 6 * 10 ** 0, "$2\\cdot10^4+6\\cdot10^0$"), (6 * 10 ** 5 + 2 * 10 ** 3, "$6\\cdot10^5+2\\cdot10^3$"),
     (6 * 10 ** 2 + 2 * 10 ** 0, "$6\\cdot10^2+2\\cdot10^0$")]
assert [v for v, _ in C] == [60020, 6200, 20006, 602000, 602]
tp("06", "B", "Une cada descomposición con el número que representa.",
   [(d, N(v)) for v, d in C], [N(62), N(60200)], 12)
O = [("$4{,}2\\cdot10^2$", D("4.2") * 10 ** 2), ("$0{,}042\\cdot10^3$", D("0.042") * 10 ** 3), ("$420:10^3$", D(420) / 10 ** 3),
     ("$4{.}200:10^5$", D(4200) / 10 ** 5), ("$0{,}42\\cdot10^4$", D("0.42") * 10 ** 4)]
assert [v for _, v in O] == [420, 42, D("0.42"), D("0.042"), 4200]
tp("08", "M", "Une cada operación con su resultado.",
   [(e, N(v)) for e, v in O], [N(D("4.2")), N(42000)], 14)
F = [("$6\\cdot10^4$", 6 * 10 ** 4), ("$6{,}2\\cdot10^5$", D("6.2") * 10 ** 5), ("$2{,}06\\cdot10^6$", D("2.06") * 10 ** 6),
     ("$2{,}6\\cdot10^3$", D("2.6") * 10 ** 3), ("$6{,}02\\cdot10^7$", D("6.02") * 10 ** 7)]
assert [v for _, v in F] == [60000, 620000, 2060000, 2600, 60200000]
tp("11", "M", "Une cada número en notación científica con su forma estándar.",
   [(e, N(v)) for e, v in F], [N(26000), N(6200000)], 15)


# =========================================================================== armado
def armar():
    d = json.load(open(RUTA, encoding="utf-8"))
    base = [i for i in d["items"] if i.get("origen") != "ampliacion"]
    subtemas = [f"{COD}-{k:02d}" for k in range(1, 13)]

    def sig(tipo):
        return max([int(i["id"][-2:]) for i in base if i["tipo"] == tipo] + [0])

    # claves: completar el banco para que A, B, C y D queden lo más parejas posible
    previas = Counter(i["clave"] for i in base if i["tipo"] == "seleccion_multiple")
    claves = []
    cuenta = Counter(previas)
    for _ in SM:
        L = min("ABCD", key=lambda x: (cuenta[x], x))
        cuenta[L] += 1
        claves.append(L)
    random.Random(705).shuffle(claves)

    nuevos = []
    orden_dif = {"B": 0, "M": 1, "A": 2}
    sm_ord = sorted(range(len(SM)), key=lambda k: (SM[k]["sub"], orden_dif[SM[k]["dif"]], k))
    n = sig("seleccion_multiple")
    for pos, k in enumerate(sm_ord):
        s = SM[k]
        clave = claves[pos]
        alts = [a for a, _ in s["dist"]]
        idx = "ABCD".index(clave)
        alts.insert(idx, s["ok"])
        errores = {}
        for a, e in s["dist"]:
            errores["ABCD"[alts.index(a)]] = e
        n += 1
        assert n <= 99
        nuevos.append({
            "id": f"{COD}-SM{n:02d}", "subtema": f"{COD}-{s['sub']}", "tipo": "seleccion_multiple",
            "dificultad": s["dif"], "enunciado": s["enunciado"], "alternativas": alts, "clave": clave,
            "errores": dict(sorted(errores.items())), "habilidad": "Resolver problemas",
            "habilidad_verificada": False, "origen": "ampliacion", "verificado": True})
    vf_ord = sorted(range(len(VF)), key=lambda k: (VF[k]["sub"], orden_dif[VF[k]["dif"]], k))
    n = sig("verdadero_falso")
    for k in vf_ord:
        v = VF[k]
        n += 1
        assert n <= 99
        nuevos.append({
            "id": f"{COD}-VF{n:02d}", "subtema": f"{COD}-{v['sub']}", "tipo": "verdadero_falso",
            "dificultad": v["dif"], "enunciado": v["enunciado"], "valor": v["valor"],
            "justificacion": v["justificacion"], "habilidad": "Argumentar", "habilidad_verificada": False,
            "origen": "ampliacion", "verificado": True})

    n = sig("terminos_pareados")
    for t in sorted(TP, key=lambda t: t["sub"]):
        n += 1
        nuevos.append({
            "id": f"{COD}-TP{n:02d}", "subtema": f"{COD}-{t['sub']}", "tipo": "terminos_pareados",
            "dificultad": t["dif"], "enunciado": t["enunciado"], "columna_a": t["columna_a"],
            "columna_b": t["columna_b"], "pares": t["pares"], "habilidad": "Representar",
            "habilidad_verificada": False, "origen": "ampliacion", "verificado": True})

    # orden: por tipo (SM, VF, TP), por subtema; en cada subtema, primero lo que ya estaba
    final = []
    for tipo in ("seleccion_multiple", "verdadero_falso", "terminos_pareados"):
        for sub in subtemas:
            final += [i for i in base if i["tipo"] == tipo and i["subtema"] == sub]
            final += [i for i in nuevos if i["tipo"] == tipo and i["subtema"] == sub]
    assert len(final) == len(base) + len(nuevos)
    assert len({i["id"] for i in final}) == len(final)
    for i in final:
        if i["tipo"] == "seleccion_multiple":
            assert len(set(i["alternativas"])) == 4

    d["items"] = final
    with open(RUTA, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write("\n")
    c = Counter(i["tipo"] for i in final)
    print(f"{RUTA}: {len(SM)} SM, {len(VF)} VF y {len(TP)} TP nuevos -> {dict(c)}")
    print("claves SM:", dict(sorted(Counter(i['clave'] for i in final if i['tipo'] == 'seleccion_multiple').items())))
    print("dificultad nuevos:", dict(Counter(i["dificultad"] for i in nuevos)))


if __name__ == "__main__":
    armar()
