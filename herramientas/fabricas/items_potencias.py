"""Bancos de ítems: potencias de base 10 (7°), potencias (8°), potencias 1° medio y potencias de exponente racional 2° medio."""
from fractions import Fraction as Q
from mp import fr
from items import BancoItems


def m(x):
    return f"${fr(Q(x))}$"


def e(p, q):
    """Exponente fraccionario en LaTeX: \\frac{p}{q} (con signo fuera)."""
    s = "-" if p * q < 0 else ""
    return f"{s}\\frac{{{abs(p)}}}{{{abs(q)}}}"


# =================================================================== 7° potencias de base 10
TER, P10, CERO, VP, DES, MUL, DIV, MD, NC, LC, PR = (
    "Términos de una potencia", "Potencias de base 10", "El exponente cero", "Valor posicional y potencias de 10", "Descomposición con potencias de 10",
    "Multiplicación por potencias de 10", "División por potencias de 10", "Multiplicación y división de potencias de base 10", "Notación científica",
    "Lectura y comparación en notación científica", "Resolución de problemas")
B = BancoItems(r"7.\textsuperscript{o} básico", "7B", "Potencias de base 10", "Potencias de base 10", "OA 5", "7B-P10", semilla=31)
S = B.s
S(TER, "B", r"En la potencia $10^4$, el número $4$ es:", "el exponente.", "la base.", "confunde base y exponente", "el valor de la potencia.", "el valor es $10{.}000$",
  r"el resultado de $10\cdot4$.", "cree que la base se multiplica por el exponente")
S(TER, "M", r"¿Cuál de las siguientes expresiones es igual a $10^5$?", r"$10\cdot10\cdot10\cdot10\cdot10$",
  r"$10\cdot5$", "multiplica la base por el exponente", r"$10+10+10+10+10$", "suma en vez de multiplicar", r"$5\cdot5\cdot\dots\cdot5$ (diez veces)", "intercambia base y exponente")
S(P10, "B", r"$10^3=$", r"$1{.}000$", "$30$", "multiplica la base por el exponente", "$100$", "escribe un cero menos", r"$10{.}000$", "escribe un cero más")
S(P10, "B", r"$1{.}000{.}000$ escrito como potencia de $10$ es:", "$10^6$", "$10^7$", "cuenta todas las cifras en vez de los ceros", "$10^5$", "cuenta un cero menos", "$6^{10}$", "intercambia base y exponente")
S(CERO, "B", r"$10^0=$", "$1$", "$0$", "cree que el exponente $0$ da $0$", "$10$", "cree que el resultado es la base", "No está definido.", "el patrón $10^1:10=10^0=1$ lo define")
S(CERO, "M", r"$5\cdot10^0+3\cdot10^1=$", "$35$", "$30$", "cree que $10^0=0$", "$53$", "intercambia las posiciones", "$80$", "cree que $10^0=10$")
S(VP, "B", r"En el número $47{.}305$, el valor de la cifra $7$ es:", r"$7\cdot10^3$", r"$7\cdot10^4$", "cuenta las cifras de la derecha más uno", r"$7\cdot10^2$", "cuenta mal las posiciones", "$7$", "da la cifra sin su valor posicional")
S(DES, "M", r"La descomposición de $40{.}206$ con potencias de $10$ es:", r"$4\cdot10^4+2\cdot10^2+6\cdot10^0$",
  r"$4\cdot10^4+2\cdot10^3+6\cdot10^1$", "corre las cifras al omitir los ceros", r"$4\cdot10^5+2\cdot10^3+6$", "cuenta las posiciones desde $1$",
  r"$4\cdot10^4+2\cdot10^2+6\cdot10^1$", "ubica el $6$ en las decenas")
S(DES, "M", r"$3\cdot10^5+8\cdot10^3+5\cdot10^1=$", r"$308{.}050$", "$385$", "escribe solo las cifras", r"$30{.}805$", "cuenta mal las posiciones", r"$3{.}080{.}500$", "agrega un cero a cada término")
assert 3 * 10**5 + 8 * 10**3 + 50 == 308050
S(MUL, "B", r"$3{,}47\cdot10^2=$", "$347$", r"$34{,}7$", "corre la coma un solo lugar", r"$3{,}4700$", "agrega ceros al final del decimal", r"$0{,}0347$", "corre la coma hacia la izquierda")
S(MUL, "M", r"$0{,}08\cdot10^4=$", "$800$", r"$8{.}000$", "corre la coma cinco lugares", "$80$", "corre la coma tres lugares", r"$0{,}080000$", "agrega ceros al final del decimal")
S(DIV, "B", r"$52:10^3=$", r"$0{,}052$", r"$52{.}000$", "multiplica en lugar de dividir", r"$0{,}52$", "corre la coma dos lugares", r"$5{,}2$", "corre la coma un lugar")
S(MD, "B", r"$10^3\cdot10^4=$", "$10^7$", "$10^{12}$", "multiplica los exponentes", "$100^7$", "multiplica las bases", "$20^7$", "suma las bases")
S(MD, "M", r"$10^8:10^2=$", "$10^6$", "$10^4$", "divide los exponentes", "$1^6$", "divide las bases", "$10^{10}$", "suma los exponentes")
S(MD, "M", r"$\left(10^5\cdot10^3\right):10^6=$", "$10^2$", "$10^{14}$", "suma todos los exponentes", "$10^9$", "multiplica $5\\cdot3$ y resta $6$", "$10^8$", "omite la división")
S(NC, "B", r"$45{.}000$ en notación científica es:", r"$4{,}5\cdot10^4$", r"$45\cdot10^3$", "el factor debe ser menor que $10$", r"$4{,}5\cdot10^3$", "cuenta mal los lugares de la coma",
  r"$0{,}45\cdot10^5$", "el factor debe ser mayor o igual que $1$")
S(NC, "M", r"$7{.}300{.}000{.}000$ en notación científica es:", r"$7{,}3\cdot10^9$", r"$7{,}3\cdot10^8$", "cuenta solo los ceros", r"$73\cdot10^8$", "el factor debe ser menor que $10$",
  r"$7{,}3\cdot10^{10}$", "cuenta todas las cifras")
S(NC, "M", r"$2{,}05\cdot10^6=$", r"$2{.}050{.}000$", r"$205{.}000{.}000$", "agrega seis ceros a $205$", r"$205{.}000$", "corre la coma cinco lugares", r"$20{.}500{.}000$", "corre la coma siete lugares")
S(NC, "A", r"$\left(6\cdot10^5\right)\cdot\left(3\cdot10^4\right)$ en notación científica es:", r"$1{,}8\cdot10^{10}$",
  r"$18\cdot10^9$", "no ajusta el factor a notación científica", r"$1{,}8\cdot10^9$", "ajusta el factor pero no el exponente", r"$18\cdot10^{20}$", "multiplica los exponentes")
S(LC, "M", r"¿Cuál de los siguientes números es el mayor?", r"$3\cdot10^8$", r"$9\cdot10^7$", "compara los factores sin mirar el exponente", r"$2{,}9\cdot10^8$", "tiene el mismo exponente y un factor menor",
  r"$8{,}5\cdot10^7$", "compara los factores sin mirar el exponente")
S(LC, "M", r"La distancia de la Tierra al Sol es de unos $1{,}5\cdot10^8$ km. Esto se lee:", "ciento cincuenta millones de kilómetros.",
  "quince millones de kilómetros.", "cuenta un lugar menos", "un millón quinientos mil kilómetros.", "cuenta dos lugares menos", "mil quinientos millones de kilómetros.", "cuenta un lugar más")
S(PR, "M", r"Un año tiene unos $3{,}15\cdot10^7$ segundos. ¿Cuántos segundos tienen $100$ años, en notación científica?", r"$3{,}15\cdot10^9$",
  r"$3{,}15\cdot10^{14}$", "multiplica los exponentes", r"$315\cdot10^7$", "es el valor correcto, pero no está en notación científica", r"$3{,}15\cdot10^8$", "suma un $1$ al exponente en vez de $2$")
S(PR, "A", r"En una ciudad de $1{,}9\cdot10^7$ habitantes cada persona produce $1$ kg de basura al día. ¿Cuántas toneladas se producen al día? ($1$ t $=10^3$ kg)", r"$1{,}9\cdot10^4$ t",
  r"$1{,}9\cdot10^{10}$ t", "multiplica por $1{.}000$ en vez de dividir", r"$1{,}9\cdot10^{21}$ t", "multiplica los exponentes", r"$1{,}9\cdot10^7$ t", "no convierte a toneladas")
S(PR, "A", r"Un disco guarda $2\cdot10^{12}$ bytes y cada video ocupa $4\cdot10^9$ bytes. ¿Cuántos videos caben?", "$500$",
  r"$8\cdot10^{21}$", "multiplica en lugar de dividir", r"$2\cdot10^3$", "divide $4:2$ en vez de $2:4$", "$50$", "ajusta mal el factor: $0{,}5\\cdot10^3$ no es $50$")
V = B.vf
V(TER, "B", r"$10^3=30$", False, r"$10^3=10\cdot10\cdot10=1{.}000$; el exponente cuenta factores.")
V(CERO, "B", r"$10^0=1$", True, r"Siguiendo el patrón, $10^1:10=1$.")
V(P10, "B", r"$10^6$ es un millón.", True, r"$10^6=1{.}000{.}000$.")
V(MUL, "B", r"Al multiplicar un decimal por $10^2$, la coma se corre dos lugares a la derecha.", True, r"Por ejemplo, $3{,}47\cdot10^2=347$.")
V(DIV, "M", r"$4{,}5:10^3=4{.}500$", False, r"Al dividir la coma se corre a la izquierda: $0{,}0045$.")
V(MD, "M", r"$10^4\cdot10^3=10^{12}$", False, r"Se suman los exponentes: $10^7$.")
V(NC, "M", r"$38\cdot10^3$ está escrito en notación científica.", False, r"El factor debe ser mayor o igual que $1$ y menor que $10$: $3{,}8\cdot10^4$.")
V(NC, "M", r"En notación científica, el factor es mayor o igual que $1$ y menor que $10$.", True, r"Por ejemplo, $4{,}5\cdot10^4$.")
V(LC, "M", r"$2\cdot10^5>9\cdot10^4$", True, r"$200{.}000>90{.}000$: primero se compara el exponente.")
V(DES, "M", r"La descomposición de $40{.}206$ debe incluir un término con $10^3$.", False, r"La cifra de las unidades de mil es $0$, así que no aporta término.")
V(PR, "A", r"Si cada uno de los $2\cdot10^5$ habitantes de una ciudad usa $10^2$ L de agua al día, la ciudad usa $2\cdot10^7$ L diarios.", True, r"$2\cdot10^5\cdot10^2=2\cdot10^7$.")
V(MD, "A", r"$10^5:10^5=10^0=1$", True, r"Un número dividido por sí mismo es $1$.")
B.pareados(P10, "B", "Une cada potencia con su valor.",
           [("$10^1$", "$10$"), ("$10^2$", "$100$"), ("$10^4$", r"$10{.}000$"), ("$10^6$", r"$1{.}000{.}000$"), ("$10^0$", "$1$")], ["$0$", "$40$"])
B.pareados(NC, "M", "Une cada número con su notación científica.",
           [(r"$3{.}200$", r"$3{,}2\cdot10^3$"), (r"$450{.}000$", r"$4{,}5\cdot10^5$"), (r"$70{.}000{.}000$", r"$7\cdot10^7$"), (r"$9{.}100$", r"$9{,}1\cdot10^3$"),
            (r"$1{.}050{.}000$", r"$1{,}05\cdot10^6$")], [r"$32\cdot10^2$", r"$4{,}5\cdot10^4$"])
B.pareados(TER, "B", "Une cada término con su descripción.",
           [("Base", "Factor que se repite."), ("Exponente", "Cantidad de veces que se repite la base."), ("Potencia", "Resultado de la multiplicación iterada."),
            ("Notación científica", r"Escritura $a\cdot10^n$ con $1\le a<10$."), ("Exponente cero", r"Hace que $10^0=1$.")], ["Multiplica la base por el exponente."])
# --- ampliación items_7b_potencias10
S(TER, "B", r"En la potencia $10^6$, la base es:", "$10$", "$6$", "confunde base con exponente", r"$1{.}000{.}000$", "confunde la base con el valor de la potencia", "$60$", "multiplica base por exponente")
S(P10, "M", r"¿Cuántos ceros tiene $10^9$ escrito en forma estándar?", "$9$", "$10$", "cuenta también el $1$", "$8$", "cuenta un cero menos", "$90$", "multiplica base por exponente")
S(CERO, "M", r"$4\cdot10^2+7\cdot10^0=$", "$407$", "$470$", "cree que $10^0=10$", "$400$", "cree que $10^0=0$", r"$4{.}007$", "pone dos ceros entre las cifras")
S(VP, "M", r"En el número $3{.}508{.}142$, la cifra $5$ tiene un valor de:", r"$5\cdot10^5$", r"$5\cdot10^6$", "cuenta las cifras desde la izquierda", r"$5\cdot10^4$", "cuenta un lugar menos", "$5$", "da la cifra y no su valor")
S(VP, "A", r"¿Cuál es el valor de la cifra $6$ en el número $2{,}046$?", r"$6\cdot10^{-3}$", r"$6\cdot10^{3}$", "olvida que está después de la coma", r"$6\cdot10^{-2}$", "cuenta un lugar menos", "$6$", "da la cifra y no su valor")
S(DES, "B", r"$2\cdot10^4+6\cdot10^2+9\cdot10^0=$", r"$20{.}609$", r"$269$", "escribe las cifras sin los ceros", r"$2{.}609$", "cuenta un lugar menos para el $2$", r"$20{.}690$", "cree que $10^0=10$")
assert 2 * 10**4 + 6 * 10**2 + 9 == 20609
S(MUL, "M", r"$0{,}0075\cdot10^3=$", r"$7{,}5$", r"$75$", "corre la coma cuatro lugares", r"$0{,}75$", "corre la coma dos lugares", r"$0{,}0000075$", "corre la coma a la izquierda")
S(DIV, "M", r"$3{,}8:10^2=$", r"$0{,}038$", r"$380$", "multiplica en lugar de dividir", r"$0{,}38$", "corre la coma un lugar", r"$0{,}0038$", "corre la coma tres lugares")
S(DIV, "A", r"¿Por qué potencia de $10$ hay que dividir $4{.}500$ para obtener $0{,}45$?", "$10^4$", "$10^3$", "cuenta solo los ceros", "$10^2$", "cuenta los ceros de $4{.}500$", "$10^{-4}$", "confunde dividir con usar exponente negativo")
S(MD, "A", r"$\dfrac{10^6\cdot10^2}{10^3\cdot10}=$", "$10^4$", "$10^5$", "olvida que $10=10^1$", "$10^{12}$", "suma todos los exponentes", "$10^8$", "calcula solo el numerador")
S(NC, "B", r"$6{,}2\cdot10^3=$", r"$6{.}200$", r"$62{.}000$", "corre la coma cuatro lugares", r"$620$", "corre la coma dos lugares", r"$6{,}2000$", "agrega ceros sin correr la coma")
S(NC, "M", r"La masa de la Tierra es de unos $5{.}970{.}000{.}000{.}000{.}000{.}000{.}000$ kg. En notación científica es:", r"$5{,}97\cdot10^{24}$ kg", r"$597\cdot10^{22}$ kg", "el factor no está entre $1$ y $10$", r"$5{,}97\cdot10^{21}$ kg", "cuenta solo los ceros", r"$5{,}97\cdot10^{25}$ kg", "cuenta todas las cifras")
assert len("5970000000000000000000000") - 1 == 24
S(LC, "B", r"¿Cuál de los siguientes números es el menor?", r"$9{,}9\cdot10^3$", r"$1{,}1\cdot10^4$", "compara solo los factores", r"$2\cdot10^4$", "compara solo los factores", r"$1\cdot10^5$", "cree que $1$ es el factor más pequeño")
S(PR, "M", r"Un camión transporta $2\cdot10^3$ kg por viaje. ¿Cuántos kilogramos transporta en $10^2$ viajes?", r"$2\cdot10^5$ kg", r"$2\cdot10^6$ kg", "multiplica los exponentes", r"$4\cdot10^5$ kg", "multiplica también el $2$ por $2$", r"$20\cdot10^3$ kg", "multiplica el factor por $10$ y no los exponentes")
V(VP, "M", r"En $8{.}405$, la cifra $4$ vale $4\cdot10^2$.", True, r"Está en la posición de las centenas.")
V(MUL, "M", r"$0{,}5\cdot10^3=50$", False, r"Se corre la coma tres lugares: $500$.")
V(NC, "A", r"$0{,}7\cdot10^5$ está escrito en notación científica.", False, r"El factor debe estar entre $1$ y $10$: $7\cdot10^4$.")
V(CERO, "M", r"$10^0+10^1=11$", True, r"$1+10=11$.")
B.pareados(MD, "M", "Une cada expresión con su resultado.",
           [("$10^2\\cdot10^3$", "$10^5$"), ("$10^6:10^2$", "$10^4$"), ("$10^3\\cdot10^3$", "$10^6$"), ("$10^5:10^5$", "$10^0$"), ("$10\\cdot10^2$", "$10^3$")], ["$10^9$", "$10^1$"])
B.guardar("items_7b_potencias10")

# =================================================================== 8° potencias
IT, CU, CB, CP, MIB, MIE, DIB, DIE, CO, CR, PB = (
    "La potencia como multiplicación iterada", "Cuadrados", "Cubos", "Comparación de potencias", "Multiplicación de potencias de igual base",
    "Multiplicación de potencias de igual exponente", "División de potencias de igual base", "División de potencias de igual exponente",
    "Operaciones combinadas con potencias", "Potencias y crecimiento", "Resolución de problemas")
B = BancoItems(r"8.\textsuperscript{o} básico", "8B", "Potencias", "Potencias de base y exponente natural", "OA 3", "8B-POT", semilla=32)
S = B.s
S(IT, "B", r"$2^5=$", "$32$", "$10$", "multiplica la base por el exponente", "$25$", "escribe las cifras juntas", "$7$", "suma la base y el exponente")
S(IT, "B", r"$3\cdot3\cdot3\cdot3$ escrito como potencia es:", "$3^4$", "$4^3$", "intercambia base y exponente", r"$3\cdot4$", "multiplica la base por la cantidad de factores", "$3^3$", "cuenta los signos de multiplicación")
S(CU, "B", r"$7^2=$", "$49$", "$14$", "multiplica la base por el exponente", "$9$", "suma la base y el exponente", "$72$", "escribe las cifras juntas")
S(CU, "M", r"Un cuadrado tiene $64$ cm$^2$ de área. ¿Cuánto mide su lado?", "$8$ cm", "$16$ cm", "divide por $4$ (confunde con el perímetro)", "$32$ cm", "divide por $2$",
  r"$4{.}096$ cm", "eleva al cuadrado en vez de sacar la raíz")
S(CB, "B", r"$4^3=$", "$64$", "$12$", "multiplica la base por el exponente", "$16$", "eleva al cuadrado", "$7$", "suma la base y el exponente")
S(CB, "M", r"¿Cuál es el volumen de un cubo de $5$ cm de arista?", "$125$ cm$^3$", "$25$ cm$^3$", "calcula el área de una cara", "$150$ cm$^3$", "calcula el área total",
  "$15$ cm$^3$", "multiplica la arista por $3$")
S(CP, "B", r"Al comparar $2^5$ y $5^2$ se cumple que:", r"$2^5>5^2$", r"$2^5=5^2$", "cree que con las mismas cifras se obtiene el mismo valor",
  r"$2^5<5^2$", "cree que la mayor base da la mayor potencia", "No se pueden comparar.", "basta calcular: $32$ y $25$")
S(CP, "M", r"¿Cuál es el orden de menor a mayor de $3^4$, $4^3$ y $2^5$?", r"$2^5<4^3<3^4$", r"$4^3<3^4<2^5$", "ordena según el exponente",
  r"$3^4<4^3<2^5$", "ordena de mayor a menor", r"$2^5<3^4<4^3$", "ordena según la base")
S(MIB, "B", r"$2^3\cdot2^4=$", "$2^7$", "$2^{12}$", "multiplica los exponentes", "$4^7$", "multiplica las bases", "$4^{12}$", "multiplica bases y exponentes")
S(MIB, "M", r"$5^2\cdot5\cdot5^3=$", "$5^6$", "$5^5$", "considera que $5$ tiene exponente $0$", "$15^6$", "multiplica las bases", "$5^7$", "considera que $5$ tiene exponente $2$")
S(MIE, "B", r"$2^3\cdot5^3=$", "$10^3$", "$10^6$", "suma los exponentes", "$7^3$", "suma las bases", "$10^9$", "multiplica los exponentes")
S(MIE, "M", r"$4^2\cdot25^2=$", r"$10{.}000$", "$100^4$", "suma los exponentes", "$841$", "suma las bases ($29^2$)", r"$1{.}000$", "cuenta mal los ceros de $100^2$")
S(DIB, "B", r"$7^8:7^2=$", "$7^6$", "$7^4$", "divide los exponentes", "$1^6$", "divide las bases", "$7^{10}$", "suma los exponentes")
S(DIB, "M", r"$3^5:3^5=$", "$1$", "$0$", "cree que $3^0=0$", "$3$", "cree que $3^0=3$", "$3^{10}$", "suma los exponentes")
S(DIE, "B", r"$12^3:4^3=$", "$27$", "$8^3$", "resta las bases", "$1$", "resta los exponentes", "$3$", "divide las bases y olvida el exponente")
S(DIE, "M", r"$15^4:5^4=$", "$81$", r"$10{.}000$", "resta las bases ($10^4$)", "$3$", "divide las bases y olvida el exponente", "$1$", "resta los exponentes")
S(CO, "M", r"$2^3+2^2=$", "$12$", "$32$", "suma los exponentes como si fuera producto", "$10$", "multiplica base por exponente", "$64$", "suma las bases ($4^3$)")
S(CO, "M", r"$(3+4)^2=$", "$49$", "$25$", "eleva cada sumando ($3^2+4^2$)", "$14$", "multiplica por $2$", "$98$", "calcula $2\\cdot7^2$")
S(CO, "A", r"$6^2:3^2\cdot2=$", "$8$", "$2$", "multiplica antes de dividir", "$4$", "olvida el factor $2$", "$16$", "eleva todo al cuadrado: $(6:3\\cdot2)^2$")
assert 36 // 9 * 2 == 8 and 36 // 18 == 2
S(CO, "A", r"$10^3:\left(2^3\cdot5^3\right)=$", "$1$", "$0$", "cree que $10^0=0$", r"$1{.}000$", "olvida dividir", "$10$", "cree que $10^0=10$")
S(CR, "M", r"Una bacteria se duplica cada hora. Si al inicio hay $1$, ¿cuántas hay después de $6$ horas?", "$64$", "$12$", "suma $2$ cada hora", "$36$", "calcula $6^2$", "$32$", "cuenta una hora menos")
S(CR, "A", r"Una persona cuenta un rumor a $3$ personas; al día siguiente, cada una lo cuenta a otras $3$, y así sucesivamente. ¿Cuántas personas nuevas lo escuchan el día $5$?", "$243$",
  "$15$", "multiplica $3\\cdot5$", "$125$", "calcula $5^3$", "$81$", "cuenta un día menos")
S(PB, "M", r"Una caja cúbica de $3$ dm de arista se llena con cubitos de $1$ dm de arista. ¿Cuántos cubitos caben?", "$27$", "$9$", "calcula solo una capa", "$18$", "calcula dos capas",
  "$54$", "calcula el área total")
S(PB, "A", r"Un tablero tiene $64$ casillas. ¿Qué potencia de $2$ es $64\cdot64$?", "$2^{12}$", "$2^{36}$", "multiplica los exponentes de $2^6\\cdot2^6$", "$4^{12}$", "multiplica las bases",
  "$2^7$", "suma $64+64=128$")
V = B.vf
V(IT, "B", r"$2^3=6$", False, r"$2^3=2\cdot2\cdot2=8$.")
V(CU, "B", r"El cuadrado de un número natural siempre es mayor que el número.", False, r"$1^2=1$.")
V(CB, "M", r"El volumen de un cubo de $2$ cm de arista es $8$ cm$^3$.", True, r"$2^3=8$.")
V(CP, "M", r"$2^4=4^2$", True, r"Ambas son $16$.")
V(MIB, "B", r"$a^3\cdot a^2=a^5$", True, r"Se conserva la base y se suman los exponentes.")
V(MIB, "M", r"$2^2+2^3=2^5$", False, r"$4+8=12$ y $2^5=32$; la propiedad es para la multiplicación.")
V(MIE, "M", r"$4^2\cdot5^2=20^2$", True, r"Se multiplican las bases y se conserva el exponente.")
V(DIB, "M", r"$5^6:5^2=5^3$", False, r"Se restan los exponentes: $5^4$.")
V(DIE, "M", r"$12^3:4^3=8^3$", False, r"Se dividen las bases: $3^3=27$.")
V(CO, "M", r"$(2+3)^2=2^2+3^2$", False, r"$25\ne13$: la potencia no se distribuye en la suma.")
V(CR, "A", r"Si una cantidad se duplica cada día, en $10$ días se multiplica por $20$.", False, r"Se multiplica por $2^{10}=1{.}024$.")
V(PB, "A", r"Para duplicar el volumen de un cubo basta con duplicar su arista.", False, r"Al duplicar la arista el volumen se multiplica por $2^3=8$.")
B.pareados(IT, "B", "Une cada potencia con su valor.",
           [("$2^4$", "$16$"), ("$3^3$", "$27$"), ("$5^2$", "$25$"), ("$10^3$", r"$1{.}000$"), ("$1^8$", "$1$")], ["$8$", "$12$"])
B.pareados(MIB, "M", "Une cada expresión con su forma reducida.",
           [(r"$3^2\cdot3^5$", "$3^7$"), (r"$6^9:6^3$", "$6^6$"), (r"$2^4\cdot5^4$", "$10^4$"), (r"$15^2:3^2$", "$5^2$"), (r"$7^3\cdot7$", "$7^4$")], ["$3^{10}$", "$6^3$"])
B.pareados(CU, "M", "Une cada situación con la potencia que la representa.",
           [("Área de un cuadrado de lado $6$", "$6^2$"), ("Volumen de un cubo de arista $6$", "$6^3$"), ("Casillas de un tablero de $8\\times8$", "$8^2$"),
            ("Bacterias tras $5$ duplicaciones, partiendo de $1$", "$2^5$"), ("Cubitos en un cubo de arista $4$", "$4^3$")], ["$5^2$", r"$6\cdot2$"])
# --- ampliación items_8b_potencias
S(IT, "M", r"$5\cdot5\cdot5+5\cdot5=$", "$150$", "$5^5$", "suma los exponentes de los dos términos", "$25$", "multiplica base por exponente ($15+10$)", "$10^5$", "suma las bases y los exponentes")
assert 5**3 + 5**2 == 150
S(IT, "A", r"¿Cuál es la cifra de las unidades de $3^{20}$?", "$1$", "$3$", "cree que siempre termina en $3$", "$9$", "toma el patrón con un desfase", "$0$", "multiplica $3\\cdot20$")
assert 3**20 % 10 == 1
S(CU, "B", r"¿Cuál de los siguientes números es un cuadrado perfecto?", "$49$", "$50$", "cree que todo número terminado en $0$ es cuadrado", "$27$", "confunde con cubo perfecto", "$18$", "calcula $9\\cdot2$")
S(CU, "A", r"Si el lado de un cuadrado se triplica, su área:", "se multiplica por $9$.", "se triplica.", "cree que el área es proporcional al lado", "se multiplica por $6$.", "multiplica por $3\\cdot2$", "aumenta en $9$.", "suma en vez de multiplicar")
S(CB, "M", r"Un cubo tiene un volumen de $125$ cm$^3$. ¿Cuánto mide su arista?", "$5$ cm", r"$41{,}6$ cm", "divide por $3$", r"$11{,}2$ cm", "calcula la raíz cuadrada", "$25$ cm", "divide por $5$")
S(CP, "A", r"¿Cuál de los siguientes números es el mayor?", "$2^{10}$", "$10^2$", "compara solo los exponentes", "$5^4$", "suma base y exponente", "$3^6$", "multiplica base por exponente")
assert 2**10 > 3**6 > 5**4 > 10**2
S(MIB, "M", r"$3^4\cdot3^x=3^{10}$. ¿Cuál es el valor de $x$?", "$6$", r"$\dfrac{5}{2}$", "divide los exponentes", "$14$", "suma los exponentes", "$40$", "multiplica los exponentes")
S(MIB, "A", r"$2^5+2^5=$", "$2^6$", "$2^{10}$", "suma los exponentes", "$4^5$", "suma las bases", "$4^{10}$", "suma bases y exponentes")
S(MIE, "M", r"$2^4\cdot5^4=$", r"$10{.}000$", r"$10^8$", "suma los exponentes", "$7^4$", "suma las bases", r"$1{.}000$", "cuenta un cero menos")
S(DIB, "A", r"$\dfrac{6^7}{6^4\cdot6^2}=$", "$6$", "$6^5$", "resta solo el primer exponente", "$1$", "cree que se anula todo", "$6^{13}$", "suma todos los exponentes")
S(DIE, "A", r"$\dfrac{20^3}{5^3}=$", "$64$", "$4$", "olvida el exponente", "$15^0$", "resta las bases y los exponentes", "$12$", "multiplica $4\\cdot3$")
S(CO, "B", r"$3^2+4^2=$", "$25$", "$49$", "suma las bases y eleva", "$14$", "multiplica base por exponente", "$7^4$", "suma bases y exponentes")
S(CR, "M", r"Una hoja se dobla por la mitad $5$ veces. ¿En cuántas capas queda?", "$32$", "$10$", "multiplica $2\\cdot5$", "$25$", "calcula $5^2$", "$16$", "cuenta un doblez menos")
S(PB, "M", r"Un edificio tiene $4$ pisos; cada piso tiene $4$ departamentos y cada departamento tiene $4$ ventanas. ¿Cuántas ventanas hay?", "$64$", "$12$", "suma $4+4+4$", "$16$", "olvida un nivel", "$256$", "calcula $4^4$")
V(CU, "M", r"El área de un cuadrado de lado $9$ cm es $81$ cm$^2$.", True, r"$9^2=81$.")
V(CB, "M", r"$3^3=9$", False, r"$3^3=3\cdot3\cdot3=27$.")
V(DIE, "A", r"$\dfrac{a^n}{b^n}=\left(\dfrac{a}{b}\right)^n$ si $b\ne0$.", True, r"Es la división de potencias de igual exponente.")
V(CP, "A", r"Si $a>b$, entonces $a^2>b^2$ para todos los números naturales $a$ y $b$.", True, r"Para naturales, multiplicar un número mayor por sí mismo da un resultado mayor.")
B.pareados(CO, "M", "Une cada expresión con su valor.",
           [("$2^3+3^2$", "$17$"), ("$(2+3)^2$", "$25$"), ("$2^3\\cdot3^2$", "$72$"), ("$4^3:2^3$", "$8$"), ("$10^2-9^2$", "$19$")], ["$1$", "$13$"])
B.guardar("items_8b_potencias")

# =================================================================== 1° medio potencias
BE, BR, BD, EC, EN, MU, DI, PP, RE, NC1, ONC, CD = (
    "Potencias de base entera", "Potencias de base racional", "Potencias de base decimal", "Exponente cero", "Exponente negativo", "Multiplicación de potencias",
    "División de potencias", "Potencia de una potencia", "Reducción de expresiones con potencias", "Notación científica", "Operaciones en notación científica",
    "Crecimiento y decrecimiento")
B = BancoItems(r"1.\textsuperscript{o} medio", "1M", "Potencias", "Potencias de base racional y exponente entero", "OA 2", "1M-POT", semilla=33)
S = B.s
S(BE, "B", r"$(-2)^4=$", "$16$", "$-16$", "cree que una base negativa siempre da un resultado negativo", "$-8$", "multiplica la base por el exponente", "$8$", "multiplica y olvida el signo")
S(BE, "M", r"$-2^4=$", "$-16$", "$16$", "cree que el signo está dentro de la potencia", "$-8$", "multiplica la base por el exponente", "$8$", "multiplica y cambia el signo")
S(BE, "M", r"$(-1)^{101}=$", "$-1$", "$1$", "no considera que el exponente es impar", "$-101$", "multiplica la base por el exponente", "$101$", "multiplica y olvida el signo")
S(BR, "B", r"$\left(\dfrac{2}{3}\right)^3=$", m(Q(8, 27)), m(Q(6, 9)), "multiplica por el exponente", m(Q(8, 3)), "eleva solo el numerador", m(Q(2, 27)), "eleva solo el denominador")
S(BR, "M", r"$\left(-\dfrac{3}{2}\right)^2=$", m(Q(9, 4)), m(Q(-9, 4)), "conserva el signo con exponente par", "$-3$", "multiplica por el exponente", m(Q(9, 2)), "eleva solo el numerador")
S(BD, "B", r"$0{,}2^3=$", r"$0{,}008$", r"$0{,}6$", "multiplica por el exponente", r"$0{,}08$", "cuenta mal las cifras decimales", r"$0{,}8$", "eleva la cifra y conserva un decimal")
S(BD, "M", r"$1{,}5^2=$", r"$2{,}25$", "$3$", "multiplica por el exponente", r"$1{,}25$", "eleva por separado la parte entera y la decimal", r"$22{,}5$", "cuenta mal las cifras decimales")
S(EC, "B", r"$(-7)^0=$", "$1$", "$0$", "cree que el exponente $0$ da $0$", "$-1$", "conserva el signo de la base", "$-7$", "cree que el resultado es la base")
S(EC, "M", r"$-7^0=$", "$-1$", "$1$", "cree que el signo está dentro de la potencia", "$0$", "cree que el exponente $0$ da $0$", "$-7$", "cree que el resultado es la base")
S(EN, "B", r"$2^{-3}=$", m(Q(1, 8)), "$-8$", "cree que el exponente negativo hace negativo el resultado", "$-6$", "multiplica la base por el exponente", m(Q(1, 6)), "invierte y multiplica por el exponente")
S(EN, "M", r"$\left(\dfrac{2}{5}\right)^{-2}=$", m(Q(25, 4)), m(Q(4, 25)), "no invierte la base", m(Q(-4, 25)), "cree que el exponente negativo hace negativo el resultado", m(Q(5, 2)), "invierte sin elevar")
S(EN, "A", r"$\left(-\dfrac{1}{3}\right)^{-3}=$", "$-27$", "$27$", "pierde el signo con exponente impar", m(Q(-1, 27)), "no invierte la base", m(Q(1, 27)), "no invierte y pierde el signo")
S(MU, "B", r"$x^3\cdot x^{-5}=$", "$x^{-2}$", "$x^{-15}$", "multiplica los exponentes", "$x^8$", "resta en vez de sumar", "$x^2$", "comete un error de signo")
S(MU, "M", r"$\left(\dfrac{2}{3}\right)^4\cdot\left(\dfrac{2}{3}\right)^{-1}=$", r"$\left(\dfrac{2}{3}\right)^3$", r"$\left(\dfrac{2}{3}\right)^{-4}$", "multiplica los exponentes",
  r"$\left(\dfrac{4}{9}\right)^3$", "multiplica las bases", r"$\left(\dfrac{2}{3}\right)^5$", "resta los exponentes")
S(DI, "B", r"$5^{-2}:5^3=$", "$5^{-5}$", "$5^1$", "calcula $-2+3$", "$5^{-6}$", "multiplica los exponentes", "$1^{-5}$", "divide las bases")
S(DI, "M", r"$a^{-4}:a^{-6}=$", "$a^2$", "$a^{-10}$", "suma los exponentes", "$a^{-2}$", "resta en el orden contrario", "$a^{24}$", "multiplica los exponentes")
S(PP, "B", r"$\left(3^2\right)^3=$", "$3^6$", "$3^5$", "suma los exponentes", "$3^8$", "calcula $2^3$ en el exponente", "$9^5$", "eleva la base y suma los exponentes")
S(PP, "M", r"$\left[\left(\dfrac{1}{2}\right)^{-1}\right]^2=$", "$4$", m(Q(1, 4)), "no invierte la base", "$2$", "solo invierte la base", "$-4$", "cree que el exponente negativo cambia el signo")
S(RE, "M", r"$\dfrac{8^2\cdot2^{-3}}{4}=$", "$2$", "$-128$", "calcula $2^{-3}$ como $-8$", m(Q(1, 2)), "calcula $8^2$ como $16$", "$8$", "olvida dividir por $4$")
assert Q(64) * Q(1, 8) / 4 == 2
S(RE, "A", r"$\dfrac{9^3}{27^2}=$", "$1$", "$3$", "escribe $27^2$ como $3^{3+2}$", "$27$", "escribe $9^3$ como $3^{2^3}$", m(Q(1, 3)), "escribe $9^3$ como $3^{2+3}$")
S(NC1, "B", r"$0{,}00045$ en notación científica es:", r"$4{,}5\cdot10^{-4}$", r"$4{,}5\cdot10^{4}$", "olvida el signo del exponente", r"$45\cdot10^{-5}$", "el factor debe ser menor que $10$",
  r"$4{,}5\cdot10^{-5}$", "cuenta los ceros en vez de los lugares de la coma")
S(ONC, "A", r"$\left(3\cdot10^4\right)\cdot\left(5\cdot10^{-6}\right)=$", r"$1{,}5\cdot10^{-1}$", r"$15\cdot10^{-2}$", "no ajusta el factor", r"$1{,}5\cdot10^{-24}$", "multiplica los exponentes",
  r"$1{,}5\cdot10^{-3}$", "ajusta el exponente en sentido contrario")
S(ONC, "A", r"$\dfrac{9\cdot10^{-6}}{3\cdot10^{-8}}=$", r"$3\cdot10^{2}$", r"$3\cdot10^{-14}$", "suma los exponentes", r"$3\cdot10^{-2}$", "resta los exponentes en el orden contrario",
  r"$6\cdot10^{2}$", "resta los factores")
S(CD, "M", r"Una muestra de $3{.}200$ bacterias se reduce a la mitad cada hora. ¿Cuántas quedan después de $5$ horas?", "$100$", "$640$", "divide por $5$",
  r"$102{.}400$", "multiplica por $2^5$", "$200$", "cuenta una hora menos")
V = B.vf
V(BE, "B", r"$(-3)^2=-9$", False, r"$(-3)\cdot(-3)=9$.")
V(BE, "M", r"Una potencia de base negativa y exponente par es positiva.", True, r"La cantidad de factores negativos es par.")
V(BR, "M", r"$\left(\dfrac{1}{2}\right)^3=\dfrac{1}{6}$", False, r"Se elevan numerador y denominador: $\frac18$.")
V(BD, "M", r"$0{,}1^2=0{,}01$", True, r"$0{,}1\cdot0{,}1=0{,}01$.")
V(EC, "B", r"$a^0=1$ para todo $a\ne0$.", True, r"$a^n:a^n=a^0=1$.")
V(EN, "M", r"$2^{-1}=-2$", False, r"$2^{-1}=\frac12$; el exponente negativo invierte la base.")
V(EN, "M", r"$\left(\dfrac{3}{4}\right)^{-1}=\dfrac{4}{3}$", True, r"Es el inverso multiplicativo.")
V(MU, "M", r"$a^m\cdot a^n=a^{m\cdot n}$", False, r"Se suman los exponentes: $a^{m+n}$.")
V(PP, "M", r"$\left(2^3\right)^2=2^9$", False, r"Se multiplican los exponentes: $2^6$.")
V(NC1, "B", r"$0{,}0032=3{,}2\cdot10^{-3}$", True, r"La coma se corre $3$ lugares a la derecha.")
V(CD, "A", r"Si una cantidad se reduce a la mitad tres veces, queda multiplicada por $2^{-3}$.", True, r"$\frac12\cdot\frac12\cdot\frac12=2^{-3}$.")
V(RE, "A", r"$2^{10}\cdot5^{10}$ tiene $11$ cifras.", True, r"Es $10^{10}$: un $1$ seguido de $10$ ceros.")
B.pareados(EN, "B", "Une cada potencia con su valor.",
           [("$2^{-2}$", m(Q(1, 4))), (r"$\left(\frac{1}{3}\right)^{-1}$", "$3$"), ("$10^{-3}$", r"$0{,}001$"), ("$(-2)^{-1}$", m(Q(-1, 2))), ("$5^0$", "$1$")], ["$-4$", "$0$"])
B.pareados(PP, "M", "Une cada expresión con su forma reducida.",
           [(r"$\left(x^3\right)^4$", "$x^{12}$"), (r"$x^3\cdot x^4$", "$x^7$"), (r"$x^{12}:x^4$", "$x^8$"), (r"$\left(x^{-2}\right)^3$", "$x^{-6}$"), (r"$x^{-2}\cdot x^3$", "$x$")],
           ["$x^{-1}$", "$x^{81}$"])
B.pareados(NC1, "M", "Une cada número con su notación científica.",
           [(r"$0{,}0007$", r"$7\cdot10^{-4}$"), (r"$0{,}056$", r"$5{,}6\cdot10^{-2}$"), (r"$0{,}00103$", r"$1{,}03\cdot10^{-3}$"), (r"$820{.}000$", r"$8{,}2\cdot10^{5}$"),
            (r"$0{,}5$", r"$5\cdot10^{-1}$")], [r"$56\cdot10^{-3}$", r"$7\cdot10^{-3}$"])
# --- ampliación items_1m_potencias
S(BE, "A", r"$(-2)^3-(-3)^2=$", "$-17$", "$1$", "toma $(-3)^2=-9$", "$-1$", "toma $(-2)^3=8$", "$17$", "comete ambos errores de signo")
assert (-2)**3 - (-3)**2 == -17
S(BR, "A", r"$\left(-\dfrac{1}{2}\right)^5=$", m(Q(-1, 32)), m(Q(1, 32)), "olvida que el exponente es impar", m(Q(-5, 2)), "multiplica por el exponente", m(Q(-1, 10)), "multiplica el denominador por $5$")
S(BD, "A", r"$0{,}3^2\cdot10^2=$", "$9$", r"$0{,}9$", "corre la coma un solo lugar", "$90$", "calcula $0{,}3^2=0{,}9$", "$60$", "calcula $0{,}3^2$ como $0{,}6$")
S(EC, "M", r"$3^0+3^1+3^{-1}=$", m(Q(13, 3)), m(Q(10, 3)), "cree que $3^0=0$", "$1$", "toma $3^{-1}=-3$", "$4$", "toma $3^{-1}=0$")
S(EN, "M", r"$4^{-1}+2^{-2}=$", m(Q(1, 2)), "$-8$", "cree que el exponente negativo hace negativa la potencia", m(Q(1, 16)), "multiplica en lugar de sumar", m(Q(-1, 2)), "pone signo negativo al resultado")
S(MU, "A", r"$\left(-\dfrac{3}{4}\right)^{-2}\cdot\left(-\dfrac{3}{4}\right)^{3}=$", m(Q(-3, 4)), m(Q(3, 4)), "pierde el signo (exponente final impar)", m(Q(-4, 3)), "invierte la base", m(Q(-243, 1024)), "suma los valores absolutos de los exponentes")
S(DI, "A", r"$\dfrac{2^{-3}\cdot2^5}{2^{-1}}=$", "$8$", "$4$", "olvida dividir por $2^{-1}$", "$2$", "calcula $2^{2+(-1)}$ sin cambiar el signo", "$64$", "olvida el factor $2^{-3}$")
assert Q(2)**-3 * 2**5 / Q(2)**-1 == 8
S(PP, "A", r"$\left[\left(-2\right)^{-1}\right]^{-3}=$", "$-8$", "$8$", "pierde el signo", m(Q(-1, 8)), "olvida que $(-1)\\cdot(-3)=3$", m(Q(1, 8)), "comete ambos errores")
assert Q(-2)**3 == -8
S(RE, "M", r"$\dfrac{a^5\cdot a^{-2}}{a^4}=$, con $a\ne0$", "$a^{-1}$", "$a^{11}$", "suma todos los exponentes", "$a$", "resta $4-3$", "$a^{-14}$", "multiplica los exponentes del numerador")
S(NC1, "M", r"$4{,}05\cdot10^{-4}$ escrito como decimal es:", r"$0{,}000405$", r"$0{,}00405$", "corre la coma tres lugares", r"$40{.}500$", "corre la coma a la derecha", r"$0{,}0000405$", "corre la coma cinco lugares")
S(ONC, "M", r"$\left(4\cdot10^{-3}\right)\cdot\left(2\cdot10^{5}\right)=$", r"$8\cdot10^{2}$", r"$8\cdot10^{-15}$", "multiplica los exponentes", r"$6\cdot10^{2}$", "suma los factores", r"$8\cdot10^{8}$", "resta los exponentes")
S(ONC, "A", r"$\left(2\cdot10^{-4}\right)^3=$", r"$8\cdot10^{-12}$", r"$6\cdot10^{-12}$", "multiplica el $2$ por $3$", r"$8\cdot10^{-7}$", "suma $-4+3$", r"$2\cdot10^{-12}$", "olvida elevar el factor")
S(CD, "M", r"Un auto pierde la mitad de su valor cada $4$ años. Si hoy vale $\$\,16{.}000{.}000$, ¿cuánto valdrá en $12$ años?", r"$\$\,2{.}000{.}000$", r"$\$\,8{.}000{.}000$", "aplica una sola reducción", r"$\$\,4{.}000{.}000$", "aplica dos reducciones", r"$\$\,1{.}333{.}333$", "divide por $12$")
S(CD, "A", r"Una población de $5\cdot10^3$ insectos se triplica cada semana. ¿Cuántos habrá en $4$ semanas?", r"$405{.}000$", r"$60{.}000$", "multiplica por $3\\cdot4$", r"$135{.}000$", "considera tres semanas", r"$20{.}000$", "multiplica por $4$")
assert 5000 * 3**4 == 405000
V(EN, "A", r"$a^{-n}=\dfrac{1}{a^n}$ para todo $a\ne0$.", True, r"Es la definición de exponente negativo.")
V(DI, "M", r"$5^{3}:5^{-2}=5^{1}$", False, r"$5^{3-(-2)}=5^5$.")
V(ONC, "M", r"$\left(3\cdot10^5\right):\left(6\cdot10^2\right)=5\cdot10^2$", True, r"$0{,}5\cdot10^3=5\cdot10^2$.")
V(BR, "M", r"$\left(-\dfrac{2}{3}\right)^2=-\dfrac{4}{9}$", False, r"El exponente es par: $\frac49$.")
B.pareados(BE, "M", "Une cada potencia con su valor.",
           [("$(-3)^2$", "$9$"), ("$-3^2$", "$-9$"), ("$(-3)^3$", "$-27$"), ("$(-3)^{-1}$", m(Q(-1, 3))), ("$(-3)^0$", "$1$")], ["$-1$", m(Q(1, 9))])
B.guardar("items_1m_potencias")

# =================================================================== 2° medio potencias de exponente racional
RN, EU, ER, ERN, RP, PR2, PRO, PPR, CMP, ECU, RES = (
    "Raíz enésima", "Exponente fraccionario unitario", "Exponente racional", "Exponente racional negativo", "De raíz a potencia", "De potencia a raíz",
    "Propiedades con exponente racional", "Potencia de una potencia y raíz de una raíz", "Comparación en la recta numérica",
    "Ecuaciones con potencias de exponente racional", "Resolución de problemas")
B = BancoItems(r"2.\textsuperscript{o} medio", "2M", "Potencias de exponente racional", "Potencias de exponente racional", "OA 2", "2M-PRA", semilla=34)
S = B.s
S(RN, "B", r"$\sqrt[3]{-27}=$", "$-3$", "$3$", "pierde el signo", "$-9$", "divide por el índice", r"No existe en $\mathbb{R}$.", "con índice impar sí existe la raíz de un negativo")
S(RN, "M", r"$\sqrt[4]{-16}=$", r"No existe en $\mathbb{R}$.", "$-2$", "la trata como si el índice fuera impar", "$2$", "ignora el signo del radicando", "$-4$", "divide por el índice")
S(EU, "B", r"$64^{\frac{1}{2}}=$", "$8$", "$32$", "multiplica por $\\frac12$", "$4$", "calcula la raíz cúbica", m(Q(1, 8)), "invierte el resultado")
S(EU, "M", r"$81^{\frac{1}{4}}=$", "$3$", r"$20{,}25$", "divide por $4$", "$9$", "calcula la raíz cuadrada", m(Q(1, 3)), "invierte el resultado")
S(ER, "B", r"$8^{\frac{2}{3}}=$", "$4$", m(Q(16, 3)), "multiplica la base por el exponente", "$64$", "eleva al cuadrado sin extraer la raíz", "$2$", "extrae la raíz y olvida elevar")
S(ER, "M", r"$27^{\frac{4}{3}}=$", "$81$", "$36$", "multiplica la base por el exponente", "$9$", "usa el exponente $\\frac23$", "$243$", "calcula $3^5$")
S(ER, "M", r"$0{,}25^{\frac{1}{2}}=$", r"$0{,}5$", r"$0{,}125$", "divide por $2$", r"$0{,}05$", "cuenta mal las cifras decimales", r"$0{,}0625$", "eleva al cuadrado")
S(ERN, "M", r"$16^{-\frac{1}{2}}=$", m(Q(1, 4)), "$-4$", "cree que el exponente negativo hace negativo el resultado", "$-8$", "multiplica la base por el exponente", "$4$", "ignora el signo del exponente")
S(ERN, "A", r"$\left(\dfrac{8}{27}\right)^{-\frac{2}{3}}=$", m(Q(9, 4)), m(Q(4, 9)), "no invierte la base", m(Q(-4, 9)), "cree que el exponente negativo cambia el signo", m(Q(3, 2)), "invierte y extrae la raíz, pero no eleva")
S(RP, "B", r"$\sqrt[4]{x^3}$ escrito como potencia es:", f"$x^{{{e(3, 4)}}}$", f"$x^{{{e(4, 3)}}}$", "invierte la fracción del exponente", "$x^{12}$", "multiplica índice y exponente", "$x^{-1}$", "resta índice y exponente")
S(RP, "M", r"$\sqrt{x}\cdot\sqrt[3]{x}=$", f"$x^{{{e(5, 6)}}}$", f"$x^{{{e(1, 6)}}}$", "multiplica los exponentes", f"$x^{{{e(2, 5)}}}$", "suma numeradores y denominadores",
  r"$\sqrt[5]{x}$", "suma los índices")
S(PR2, "B", r"$5^{\frac{2}{3}}$ escrito como raíz es:", r"$\sqrt[3]{25}$", r"$\sqrt{125}$", "invierte índice y exponente", r"$\sqrt[3]{10}$", "multiplica la base por el numerador",
  r"$2\sqrt[3]{5}$", "pone el numerador como factor")
S(PR2, "M", r"$a^{-\frac{3}{4}}$ escrito con raíces es:", r"$\dfrac{1}{\sqrt[4]{a^3}}$", r"$-\sqrt[4]{a^3}$", "cree que el exponente negativo cambia el signo",
  r"$\dfrac{1}{\sqrt[3]{a^4}}$", "invierte índice y exponente", r"$\sqrt[3]{a^4}$", "ignora el signo e invierte índice y exponente")
S(PRO, "B", r"$2^{\frac{1}{2}}\cdot2^{\frac{1}{3}}=$", f"$2^{{{e(5, 6)}}}$", f"$2^{{{e(1, 6)}}}$", "multiplica los exponentes", f"$2^{{{e(2, 5)}}}$", "suma numeradores y denominadores",
  f"$4^{{{e(5, 6)}}}$", "multiplica también las bases")
S(PRO, "M", r"$27^{\frac{2}{3}}:9^{\frac{1}{2}}=$", "$3$", m(Q(1, 3)), "divide en el orden contrario", "$6$", "resta $9-3$", f"$9^{{{e(1, 6)}}}$", "resta exponentes con bases distintas")
S(PPR, "B", r"$\left(16^{\frac{1}{2}}\right)^{\frac{3}{2}}=$", "$8$", "$256$", "suma los exponentes ($16^2$)", "$4$", "aplica solo el primer exponente", "$64$", "calcula $4^3$")
S(PPR, "M", r"$\sqrt{\sqrt[3]{64}}=$", "$2$", "$4$", "extrae solo la raíz cúbica", "$8$", "extrae solo la raíz cuadrada", r"$\sqrt[5]{64}$", "suma los índices")
S(CMP, "M", r"¿Cuál de los siguientes números es el mayor?", r"$3^{\frac{1}{3}}$", r"$2^{\frac{1}{2}}$", "no compara: $\\sqrt2\\approx1{,}414<\\sqrt[3]3\\approx1{,}442$",
  r"$5^{\frac{1}{5}}$", "cree que la mayor base da el mayor valor", "$1$", "cree que los exponentes fraccionarios dan valores menores que $1$")
assert 3 ** (1 / 3) > 2 ** .5 > 5 ** .2 > 1
S(CMP, "A", r"Al comparar $4^{\frac{1}{2}}$, $8^{\frac{1}{3}}$ y $16^{\frac{1}{4}}$ se cumple que:", "son iguales.",
  r"$4^{\frac{1}{2}}<8^{\frac{1}{3}}<16^{\frac{1}{4}}$", "cree que la mayor base da el mayor valor", r"$16^{\frac{1}{4}}<8^{\frac{1}{3}}<4^{\frac{1}{2}}$", "cree que el mayor índice da el menor valor",
  "no se pueden comparar.", "las tres valen $2$")
S(ECU, "M", r"Si $x^{\frac{1}{3}}=4$, entonces $x=$", "$64$", m(Q(4, 3)), "divide por $3$", "$12$", "multiplica por $3$", r"$\sqrt[3]{4}$", "extrae la raíz en vez de elevar")
S(ECU, "A", r"Si $x^{\frac{2}{3}}=9$ y $x>0$, entonces $x=$", "$27$", "$6$", "multiplica $9\\cdot\\frac23$", r"$13{,}5$", "divide $9:\\frac23$", "$3$", "extrae la raíz cuadrada")
S(ECU, "A", r"Si $2^x=\sqrt{8}$, entonces $x=$", m(Q(3, 2)), "$3$", "olvida la raíz", "$4$", "calcula $\\sqrt8$ como $8:2$", m(Q(2, 3)), "invierte la fracción")
S(RES, "M", r"Un cuadrado tiene $50$ cm$^2$ de área. ¿Cuánto mide su lado?", r"$5\sqrt{2}$ cm", "$25$ cm", "divide por $2$", r"$12{,}5$ cm", "divide por $4$",
  r"$2\sqrt{5}$ cm", "intercambia factores al simplificar")
S(RES, "A", r"Un cubo tiene un volumen de $0{,}001$ m$^3$. ¿Cuánto mide su arista?", r"$0{,}1$ m", r"$0{,}01$ m", "cuenta mal las cifras decimales",
  r"$0{,}0003$ m", "divide por $3$ en vez de extraer la raíz cúbica", "$1$ m", "ignora la coma")
V = B.vf
V(RN, "B", r"$\sqrt[3]{-8}=-2$", True, r"$(-2)^3=-8$.")
V(RN, "M", r"$\sqrt{-4}=-2$", False, r"$(-2)^2=4$: la raíz cuadrada de un negativo no existe en $\mathbb{R}$.")
V(EU, "B", r"Si $a\ge0$, entonces $a^{\frac{1}{n}}=\sqrt[n]{a}$.", True, r"Es la definición del exponente fraccionario unitario.")
V(ER, "M", r"$8^{\frac{2}{3}}=\dfrac{16}{3}$", False, r"$8^{\frac23}=(\sqrt[3]8)^2=4$.")
V(ERN, "M", r"$4^{-\frac{1}{2}}=-2$", False, r"$4^{-\frac12}=\frac{1}{\sqrt4}=\frac12$.")
V(RP, "M", r"$\sqrt[3]{x^2}=x^{\frac{3}{2}}$", False, r"El índice va en el denominador: $x^{\frac23}$.")
V(PRO, "M", r"$a^{\frac{1}{2}}\cdot a^{\frac{1}{2}}=a$, si $a\ge0$.", True, r"$a^{\frac12+\frac12}=a^1$.")
V(PPR, "M", r"$\sqrt{\sqrt{x}}=\sqrt[4]{x}$, si $x\ge0$.", True, r"$\left(x^{\frac12}\right)^{\frac12}=x^{\frac14}$.")
V(CMP, "A", r"$\sqrt{2}<\sqrt[3]{3}$", True, r"Elevando a $6$: $2^3=8<3^2=9$.")
V(PRO, "A", r"$(a+b)^{\frac{1}{2}}=a^{\frac{1}{2}}+b^{\frac{1}{2}}$ para todo $a,b\ge0$.", False, r"$\sqrt{9+16}=5$, pero $\sqrt9+\sqrt{16}=7$.")
V(ECU, "M", r"Si $x^{\frac{1}{2}}=5$, entonces $x=25$.", True, r"Se eleva al cuadrado.")
V(RES, "A", r"Si el volumen de un cubo se multiplica por $8$, su arista se duplica.", True, r"$8^{\frac13}=2$.")
B.pareados(RP, "B", "Une cada raíz con su forma de potencia.",
           [(r"$\sqrt{x}$", f"$x^{{{e(1, 2)}}}$"), (r"$\sqrt[3]{x^2}$", f"$x^{{{e(2, 3)}}}$"), (r"$\sqrt[4]{x^3}$", f"$x^{{{e(3, 4)}}}$"), (r"$\dfrac{1}{\sqrt{x}}$", f"$x^{{{e(-1, 2)}}}$"),
            (r"$\sqrt[5]{x}$", f"$x^{{{e(1, 5)}}}$")], [f"$x^{{{e(3, 2)}}}$", "$x^5$"])
B.pareados(ER, "M", "Une cada potencia con su valor.",
           [(r"$9^{\frac{1}{2}}$", "$3$"), (r"$8^{\frac{1}{3}}$", "$2$"), (r"$32^{\frac{3}{5}}$", "$8$"), (r"$25^{-\frac{1}{2}}$", m(Q(1, 5))), (r"$1000^{\frac{2}{3}}$", "$100$")],
           ["$-5$", r"$4{,}5$"])
B.pareados(PPR, "M", "Une cada expresión con su forma reducida ($x>0$).",
           [(r"$\left(x^{\frac{1}{2}}\right)^4$", "$x^2$"), (r"$\sqrt{\sqrt[3]{x}}$", f"$x^{{{e(1, 6)}}}$"), (r"$x^{\frac{1}{3}}\cdot x^{\frac{2}{3}}$", "$x$"),
            (r"$x^{\frac{3}{4}}:x^{\frac{1}{4}}$", f"$x^{{{e(1, 2)}}}$"), (r"$\left(x^{-\frac{1}{3}}\right)^3$", "$x^{-1}$")], [f"$x^{{{e(5, 6)}}}$", "$x^3$"])
# --- ampliación items_2m_potencias_racionales
S(RN, "M", r"$\sqrt[5]{-32}+\sqrt[3]{8}=$", "$0$", "$4$", "pierde el signo de la raíz impar", r"No existe en $\mathbb{R}$.", "cree que no existen raíces de negativos", "$-4$", "toma $\\sqrt[3]{8}=-2$")
S(RN, "A", r"¿Para qué valores de $a$ está definida $\sqrt[6]{a}$ en $\mathbb{R}$?", r"$a\ge0$", r"Para todo $a$.", "la trata como raíz de índice impar", r"$a>0$", "excluye el $0$", r"$a\le0$", "invierte la condición")
S(EU, "A", r"$\left(\dfrac{1}{125}\right)^{\frac{1}{3}}=$", m(Q(1, 5)), m(Q(1, 375)), "multiplica por el índice", m(Q(-1, 5)), "cree que el resultado es negativo", "$5$", "invierte el resultado")
S(ER, "A", r"$32^{\frac{3}{5}}+4^{\frac{3}{2}}=$", "$16$", "$36^{\\frac{9}{10}}$", "suma bases y exponentes", "$10$", "olvida elevar al cubo una de las raíces", "$64$", "multiplica en lugar de sumar")
assert round(32 ** 0.6) + round(4 ** 1.5) == 16
S(ERN, "M", r"$27^{-\frac{1}{3}}=$", m(Q(1, 3)), "$-3$", "cree que el exponente negativo cambia el signo", "$-9$", "multiplica la base por el exponente", "$3$", "ignora el signo del exponente")
S(RP, "A", r"$\dfrac{\sqrt[3]{x^2}}{\sqrt{x}}$ escrito como una potencia de $x$ es ($x>0$):", f"$x^{{{e(1, 6)}}}$", f"$x^{{{e(4, 3)}}}$", "divide los exponentes", f"$x^{{{e(7, 6)}}}$", "suma los exponentes", "$x$", "simplifica raíces de distinto índice")
S(PR2, "A", r"$x^{1{,}5}$ escrito con raíces es ($x\ge0$):", r"$\sqrt{x^3}$", r"$\sqrt[3]{x^2}$", "invierte la fracción", r"$\sqrt[5]{x}$", "lee la cifra decimal como índice", r"$\sqrt[3]{x}$", "toma $1{,}5$ como $\\frac13$")
S(PRO, "A", r"$\left(a^{\frac{1}{2}}\cdot b^{\frac{1}{3}}\right)^6=$, con $a,b>0$", r"$a^3b^2$", r"$a^{3}b^{3}$", "multiplica mal un exponente", r"$a^{\frac{13}{2}}b^{\frac{19}{3}}$", "suma $6$ a cada exponente", r"$ab$", "cree que los exponentes se anulan")
S(PPR, "A", r"$\sqrt[3]{\sqrt{\sqrt{x}}}=$, con $x\ge0$", r"$\sqrt[12]{x}$", r"$\sqrt[7]{x}$", "suma los índices", r"$\sqrt[6]{x}$", "olvida una de las raíces", r"$\sqrt[4]{x}$", "olvida la raíz cúbica")
S(CMP, "M", r"¿Entre qué enteros consecutivos se encuentra $10^{\frac{1}{2}}$?", "$3$ y $4$", "$5$ y $6$", "divide por $2$", "$9$ y $10$", "olvida extraer la raíz", "$2$ y $3$", "estima mal el cuadrado")
S(ECU, "M", r"Si $x^{\frac{3}{2}}=8$ y $x>0$, entonces $x=$", "$4$", r"$\dfrac{16}{3}$", "multiplica por $\\frac23$", "$512$", "eleva a $3$ sin extraer la raíz", "$2$", "olvida elevar al cuadrado")
S(ECU, "A", r"Si $9^{x}=27$, entonces $x=$", m(Q(3, 2)), "$3$", "iguala solo los resultados", m(Q(2, 3)), "invierte la fracción", "$18$", "resta $27-9$")
S(RES, "M", r"Un cubo tiene $27$ cm$^3$ de volumen. ¿Cuál es el área de una de sus caras?", "$9$ cm$^2$", "$3$ cm$^2$", "da la arista", "$54$ cm$^2$", "calcula el área total", r"$\sqrt{27}$ cm$^2$", "usa raíz cuadrada en lugar de raíz cúbica")
S(RES, "A", r"Un capital se multiplica por $x$ cada año y en $4$ años se multiplicó por $16$. ¿Por cuánto se multiplicó en $\dfrac{1}{2}$ año?", r"$\sqrt{2}$", "$2$", "da el factor anual", "$8$", "divide $16$ por $2$", "$4$", "calcula $16^{\\frac12}$")
assert abs((16 ** 0.25) ** 0.5 - 2 ** 0.5) < 1e-12
V(RN, "M", r"$\sqrt[3]{-1}=-1$", True, r"$(-1)^3=-1$.")
V(ERN, "A", r"Si $a>1$, entonces $a^{-\frac12}<1$.", True, r"$a^{-\frac12}=\frac{1}{\sqrt a}$ y $\sqrt a>1$.")
V(ER, "M", r"$9^{\frac{3}{2}}=\dfrac{27}{2}$", False, r"$9^{\frac32}=(\sqrt9)^3=27$.")
V(PR2, "M", r"$x^{\frac{2}{5}}=\sqrt[5]{x^2}$, si $x\ge0$.", True, r"El denominador es el índice y el numerador, el exponente del radicando.")
B.pareados(ERN, "M", "Une cada potencia con su valor.",
           [(f"$4^{{{e(-1, 2)}}}$", m(Q(1, 2))), (f"$8^{{{e(-2, 3)}}}$", m(Q(1, 4))), (f"$16^{{{e(-3, 4)}}}$", m(Q(1, 8))), (f"$25^{{{e(-1, 2)}}}$", m(Q(1, 5)))], ["$-2$", "$-5$"])
B.guardar("items_2m_potencias_racionales")
