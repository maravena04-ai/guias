"""Bancos de ítems: raíz cuadrada (8°), raíces enésimas, números reales y logaritmos (2° medio)."""
from fractions import Fraction as Q
from math import sqrt, log10, pi
from mp import fr
from items import BancoItems


def m(x):
    return f"${fr(Q(x))}$"


N8, N2 = r"8.\textsuperscript{o} básico", r"2.\textsuperscript{o} medio"

# =================================================================== 8° raíz cuadrada
CP, LC, OI, NG, ES, AP, RN, FD, PRP, OC, SG, PR = (
    "Cuadrados perfectos", "La raíz cuadrada como lado de un cuadrado", "La raíz cuadrada como operación inversa", "Raíz cuadrada de números grandes",
    "Estimación de raíces no exactas", "Aproximación a la décima", "Raíces cuadradas en la recta numérica", "Raíz cuadrada de fracciones y decimales",
    "Propiedades de la raíz cuadrada", "Operaciones combinadas con raíces", "Raíces en situaciones geométricas", "Resolución de problemas")
B = BancoItems(N8, "8B", "Raíz cuadrada", "Raíz cuadrada", "OA 4", "8B-RAIZ", semilla=41)
S = B.s
S(OI, "B", r"$\sqrt{81}=$", "$9$", r"$40{,}5$", "divide por $2$", r"$6{.}561$", "eleva al cuadrado en vez de extraer la raíz", "$8$", "se equivoca en la tabla: $8^2=64$")
S(CP, "B", r"¿Cuál de los siguientes números es un cuadrado perfecto?", "$144$", "$24$", "es múltiplo de $4$, pero no es cuadrado", "$50$", "es $2\\cdot25$, no un cuadrado",
  r"$1{.}000$", "es $10^3$, no un cuadrado")
S(CP, "M", r"¿Cuántos cuadrados perfectos hay entre $1$ y $100$, incluyendo ambos?", "$10$", "$9$", "excluye uno de los extremos", "$50$", "divide $100$ por $2$", "$25$", "divide $100$ por $4$")
S(LC, "B", r"Un cuadrado tiene $49$ cm$^2$ de área. ¿Cuánto mide su lado?", "$7$ cm", r"$24{,}5$ cm", "divide el área por $2$", r"$12{,}25$ cm", "divide el área por $4$", r"$2{.}401$ cm", "eleva el área al cuadrado")
S(LC, "M", r"Un cuadrado tiene $36$ cm de perímetro. ¿Cuál es su área?", "$81$ cm$^2$", "$36$ cm$^2$", "confunde perímetro y área", "$9$ cm$^2$", "da el lado como área",
  r"$1{.}296$ cm$^2$", "eleva el perímetro al cuadrado")
S(NG, "M", r"$\sqrt{1{.}600}=$", "$40$", "$400$", "extrae la raíz de $16$ y conserva los dos ceros", "$4$", "olvida los ceros", "$800$", "divide por $2$")
S(NG, "M", r"$\sqrt{40{.}000}=$", "$200$", r"$2{.}000$", "extrae la raíz de $4$ y conserva los cuatro ceros", r"$20{.}000$", "divide por $2$", "$20$", "conserva solo un cero")
S(ES, "B", r"$\sqrt{50}$ está entre:", "$7$ y $8$", "$25$ y $26$", "divide por $2$", "$6$ y $7$", "se equivoca en los cuadrados ($7^2=49<50$)", "$49$ y $64$", "da los cuadrados perfectos y no sus raíces")
S(ES, "M", r"¿Cuál es el número entero más cercano a $\sqrt{90}$?", "$9$", "$10$", "cree que $90$ está más cerca de $100$ que de $81$", "$45$", "divide por $2$", "$81$", "da el cuadrado perfecto")
assert abs(sqrt(90) - 9) < abs(sqrt(90) - 10)
S(AP, "M", r"La aproximación de $\sqrt{20}$ a la décima es:", r"$4{,}5$", "$10$", "divide por $2$", r"$4{,}2$", "lee el radicando como parte decimal", "$5$", "toma el entero siguiente")
assert round(sqrt(20), 1) == 4.5
S(RN, "M", r"En la recta numérica, $\sqrt{10}$ se ubica:", "entre $3$ y $4$, más cerca de $3$.", "entre $3$ y $4$, más cerca de $4$.", "cree que $10$ está más cerca de $16$ que de $9$",
  "entre $5$ y $6$.", "divide por $2$", "entre $9$ y $10$.", "ubica el radicando y no la raíz")
S(FD, "B", r"$\sqrt{\dfrac{25}{36}}=$", m(Q(5, 6)), m(Q(25, 6)), "extrae la raíz solo del denominador", m(Q(5, 36)), "extrae la raíz solo del numerador", m(Q(25, 72)), "divide por $2$")
S(FD, "M", r"$\sqrt{0{,}09}=$", r"$0{,}3$", r"$0{,}03$", "cuenta mal las cifras decimales", r"$0{,}045$", "divide por $2$", r"$0{,}0081$", "eleva al cuadrado")
S(FD, "A", r"¿Cuál es el valor aproximado de $\sqrt{0{,}9}$?", r"$0{,}95$", r"$0{,}3$", "$0{,}3^2=0{,}09$, no $0{,}9$", r"$0{,}03$", "cuenta mal las cifras decimales", r"$0{,}45$", "divide por $2$")
S(PRP, "M", r"$\sqrt{16\cdot25}=$", "$20$", "$9$", "suma las raíces", "$400$", "no extrae la raíz", "$200$", "divide por $2$")
S(PRP, "M", r"$\sqrt{9}+\sqrt{16}=$", "$7$", "$5$", "calcula $\\sqrt{9+16}$", "$25$", "suma los radicandos sin extraer la raíz", r"$12{,}5$", "suma los radicandos y divide por $2$")
S(PRP, "A", r"$\sqrt{3}\cdot\sqrt{12}=$", "$6$", "$36$", "no extrae la raíz del producto", r"$\sqrt{15}$", "suma los radicandos", "$2$", "divide los radicandos")
S(OC, "M", r"$\sqrt{5^2-4^2}=$", "$3$", "$1$", "extrae la raíz de cada término ($5-4$)", "$9$", "olvida la raíz", "$41$", "suma los cuadrados y olvida la raíz")
S(OC, "A", r"$\sqrt{13^2-12^2}+\sqrt{3^2+4^2}=$", "$10$", "$8$", "extrae la raíz de cada término", "$50$", "olvida las raíces", r"$\sqrt{50}$", "suma los radicandos antes de extraer las raíces")
S(SG, "M", r"Un triángulo rectángulo tiene catetos de $6$ cm y $8$ cm. ¿Cuánto mide la hipotenusa?", "$10$ cm", "$14$ cm", "suma los catetos", "$100$ cm", "olvida extraer la raíz", "$48$ cm", "multiplica los catetos")
S(SG, "M", r"¿Cuánto mide la diagonal de un cuadrado de lado $1$?", r"$\sqrt{2}$", "$2$", "suma los lados", "$1$", "cree que mide lo mismo que el lado", r"$1{,}5$", "promedia el lado y su doble")
S(SG, "A", r"Un terreno cuadrado de $2{.}500$ m$^2$ se cerca con $3$ vueltas de alambre. ¿Cuántos metros de alambre se necesitan?", "$600$ m",
  "$200$ m", "calcula una sola vuelta", r"$7{.}500$ m", "multiplica el área por $3$", "$150$ m", "multiplica el lado por $3$")
S(PR, "M", r"Con $200$ baldosas cuadradas se arma el cuadrado más grande posible. ¿Cuántas baldosas sobran?", "$4$", "$0$", "cree que $200$ es cuadrado perfecto",
  "$25$", "calcula lo que falta para $15^2$", "$100$", "divide por $2$")
S(PR, "A", r"Un cuadrado tiene la misma área que un rectángulo de $8$ cm por $18$ cm. ¿Cuánto mide el lado del cuadrado?", "$12$ cm", "$13$ cm", "promedia los lados",
  "$26$ cm", "suma los lados", "$144$ cm", "olvida extraer la raíz")
V = B.vf
V(OI, "B", r"$\sqrt{16}=8$", False, r"$\sqrt{16}=4$, porque $4^2=16$.")
V(OI, "B", r"$\sqrt{64}=8$ porque $8^2=64$.", True, r"La raíz cuadrada es la operación inversa de elevar al cuadrado.")
V(CP, "B", r"Todo número que termina en $0$ es un cuadrado perfecto.", False, r"$10$ no es cuadrado perfecto.")
V(ES, "M", r"$\sqrt{50}$ está entre $7$ y $8$.", True, r"$49<50<64$.")
V(PRP, "M", r"$\sqrt{9+16}=\sqrt{9}+\sqrt{16}$", False, r"$\sqrt{25}=5$, pero $3+4=7$.")
V(PRP, "M", r"$\sqrt{4\cdot9}=\sqrt{4}\cdot\sqrt{9}$", True, r"Ambos lados valen $6$.")
V(FD, "M", r"$\sqrt{0{,}04}=0{,}2$", True, r"$0{,}2^2=0{,}04$.")
V(FD, "M", r"$\sqrt{0{,}4}=0{,}2$", False, r"$0{,}2^2=0{,}04$; $\sqrt{0{,}4}\approx0{,}63$.")
V(SG, "M", r"Si el área de un cuadrado es $36$ cm$^2$, su perímetro es $36$ cm.", False, r"El lado mide $6$ cm y el perímetro $24$ cm.")
V(OI, "A", r"$\left(\sqrt{7}\right)^2=7$", True, r"Elevar al cuadrado deshace la raíz cuadrada.")
V(ES, "A", r"$\sqrt{a}<a$ para todo número natural $a$.", False, r"Para $a=1$ se cumple $\sqrt1=1$.")
V(PR, "A", r"Con $150$ cuadraditos iguales se puede armar un cuadrado sin que sobre ninguno.", False, r"$150$ no es cuadrado perfecto ($12^2=144$, $13^2=169$).")
B.pareados(OI, "B", "Une cada raíz con su valor.",
           [(r"$\sqrt{36}$", "$6$"), (r"$\sqrt{121}$", "$11$"), (r"$\sqrt{1}$", "$1$"), (r"$\sqrt{400}$", "$20$"), (r"$\sqrt{2{,}25}$", r"$1{,}5$")], ["$18$", "$200$"])
B.pareados(ES, "M", "Une cada raíz con los enteros entre los que se encuentra.",
           [(r"$\sqrt{8}$", "Entre $2$ y $3$"), (r"$\sqrt{30}$", "Entre $5$ y $6$"), (r"$\sqrt{60}$", "Entre $7$ y $8$"), (r"$\sqrt{95}$", "Entre $9$ y $10$"),
            (r"$\sqrt{3}$", "Entre $1$ y $2$")], ["Entre $15$ y $16$"])
B.pareados(SG, "M", "Une cada situación con su resultado.",
           [("Lado de un cuadrado de área $81$", "$9$"), ("Diagonal de un cuadrado de lado $3$", r"$3\sqrt{2}$"), ("Hipotenusa de catetos $5$ y $12$", "$13$"),
            ("Lado de un cuadrado de perímetro $20$", "$5$"), (r"Área de un cuadrado de lado $\sqrt{7}$", "$7$")], ["$17$", r"$20{,}25$"])
# --- ampliación items_8b_raiz_cuadrada
S(CP, "M", r"¿Cuál es el menor número natural por el que hay que multiplicar $12$ para obtener un cuadrado perfecto?", "$3$", "$12$", "multiplica el número por sí mismo", "$2$", "completa el exponente del factor equivocado", "$4$", "busca el siguiente cuadrado ($16$) y no un producto")
S(OI, "M", r"Si $\sqrt{x}=7$, entonces $x=$", "$49$", r"$\sqrt{7}$", "aplica la raíz otra vez", "$14$", "multiplica por $2$", r"$3{,}5$", "divide por $2$")
S(OI, "A", r"$\sqrt{\sqrt{81}}=$", "$3$", "$9$", "extrae una sola raíz", r"$40{,}5$", "divide por $2$", "$27$", "divide por $3$")
S(LC, "A", r"Un cuadrado tiene $100$ cm$^2$ de área. Si su lado aumenta en $2$ cm, ¿cuál es su nueva área?", "$144$ cm$^2$", "$102$ cm$^2$", "suma $2$ al área", "$104$ cm$^2$", "suma $2\\cdot2$ al área", "$400$ cm$^2$", "duplica el lado de $10$ a $20$")
S(NG, "B", r"$\sqrt{900}=$", "$30$", "$300$", "extrae la raíz solo de $9$ y deja los ceros", "$450$", "divide por $2$", "$90$", "pone un cero de más")
S(NG, "A", r"$\sqrt{250{.}000}=$", "$500$", r"$5{.}000$", "deja un cero de más", "$50$", "pierde un cero", r"$125{.}000$", "divide por $2$")
S(ES, "A", r"¿Cuántos números naturales $n$ cumplen que $\sqrt{n}$ está entre $4$ y $5$ (sin incluirlos)?", "$8$", "$9$", "incluye un extremo", "$1$", "cree que solo hay un número entre $4$ y $5$", "$10$", "incluye ambos extremos")
assert len([n for n in range(1, 30) if 4 < n**0.5 < 5]) == 8
S(AP, "A", r"Si $4{,}5^2=20{,}25$ y $4{,}4^2=19{,}36$, entonces la aproximación a la décima de $\sqrt{20}$ por defecto es:", r"$4{,}4$", r"$4{,}5$", "redondea en vez de truncar", r"$10$", "divide por $2$", r"$4{,}47$", "da más cifras de las pedidas")
S(RN, "B", r"¿Qué número está entre $\sqrt{4}$ y $\sqrt{9}$ en la recta numérica?", r"$\sqrt{6}$", r"$\sqrt{10}$", "compara solo los radicandos de forma equivocada", "$4$", "confunde la raíz con el radicando", r"$\sqrt{3}$", "elige un radicando menor")
S(FD, "M", r"$\sqrt{\dfrac{49}{100}}=$", r"$0{,}7$", r"$0{,}07$", "cuenta mal las cifras decimales", r"$\dfrac{49}{10}$", "extrae la raíz solo del denominador", r"$0{,}49$", "no extrae la raíz")
S(PRP, "B", r"$\sqrt{36}\cdot\sqrt{4}=$", "$12$", r"$\sqrt{40}$", "suma los radicandos", "$144$", "multiplica sin extraer raíces", "$8$", "suma las raíces")
S(OC, "M", r"$2\sqrt{25}-\sqrt{9}=$", "$7$", r"$\sqrt{41}$", "opera dentro de una raíz", "$4$", "resta antes de multiplicar: $2(5-3)$", "$13$", "suma en vez de restar")
S(SG, "M", r"Una escalera de $10$ m se apoya en un muro con su base a $6$ m del muro. ¿A qué altura toca el muro?", "$8$ m", "$4$ m", "resta las longitudes", r"$\sqrt{136}$ m", "suma los cuadrados", "$16$ m", "suma las longitudes")
S(PR, "A", r"Un huerto cuadrado tiene $169$ m$^2$. Se planta un árbol cada metro en todo el borde, incluyendo las esquinas. ¿Cuántos árboles se plantan?", "$52$", "$13$", "da el lado", "$56$", "cuenta dos veces cada esquina", "$169$", "usa el área")
V(NG, "M", r"$\sqrt{3{.}600}=60$", True, r"$60^2=3{.}600$.")
V(OC, "M", r"$\sqrt{25-16}=5-4$", False, r"$\sqrt{9}=3$ y $5-4=1$: la raíz no se distribuye en la resta.")
V(AP, "M", r"$\sqrt{2}\approx1{,}41$", True, r"$1{,}41^2=1{,}9881$ y $1{,}42^2=2{,}0164$.")
V(RN, "A", r"En la recta numérica, $\sqrt{17}$ está más cerca de $4$ que de $5$.", True, r"$17$ está mucho más cerca de $16$ que de $25$; $\sqrt{17}\approx4{,}12$.")
B.pareados(FD, "M", "Une cada raíz con su valor.",
           [(r"$\sqrt{0{,}25}$", r"$0{,}5$"), (r"$\sqrt{0{,}0004}$", r"$0{,}02$"), (r"$\sqrt{\dfrac{9}{16}}$", r"$\dfrac{3}{4}$"), (r"$\sqrt{1{,}44}$", r"$1{,}2$"), (r"$\sqrt{\dfrac{1}{100}}$", r"$0{,}1$")], [r"$0{,}2$", r"$0{,}05$"])
B.guardar("items_8b_raiz_cuadrada")

# =================================================================== 2° medio raíces
RE, RPW, MI, DIR, SIM, INT, AS, ME, RR, RAC, RB, EST, PRB = (
    "Cálculo de raíces enésimas", "Raíz de una potencia", "Multiplicación de raíces de igual índice", "División de raíces de igual índice",
    "Descomposición (simplificación) de raíces", "Introducción de factores en una raíz", "Adición y sustracción de raíces", "Multiplicación de expresiones con raíces",
    "Raíz de una raíz y raíces de distinto índice", "Racionalización", "Racionalización con binomios", "Estimación de expresiones con raíces", "Resolución de problemas")
B = BancoItems(N2, "2M", "Raíces enésimas", "Raíces enésimas", "OA 1", "2M-RAIZ", semilla=42)
S = B.s
S(RE, "B", r"$\sqrt[3]{125}=$", "$5$", m(Q(125, 3)), "divide por el índice", "$25$", "divide por $5$ sin elevar al cubo", "$375$", "multiplica por el índice")
S(RE, "M", r"$\sqrt[5]{-32}=$", "$-2$", "$2$", "pierde el signo", r"No existe en $\mathbb{R}$.", "con índice impar sí existe la raíz de un negativo", r"$-6{,}4$", "divide por el índice")
S(RPW, "B", r"$\sqrt{x^6}=$ (con $x\ge0$)", "$x^3$", "$x^4$", "resta el índice al exponente", "$x^{12}$", "multiplica el exponente por el índice", r"$x^{\frac{1}{3}}$", "divide el índice por el exponente")
S(MI, "B", r"$\sqrt{2}\cdot\sqrt{8}=$", "$4$", r"$\sqrt{10}$", "suma los radicandos", "$16$", "no extrae la raíz", "$8$", "calcula $\\sqrt{16}$ como $8$")
S(DIR, "M", r"$\sqrt[3]{54}:\sqrt[3]{2}=$", "$3$", r"$\sqrt[3]{52}$", "resta los radicandos", "$27$", "no extrae la raíz", "$9$", "divide $27$ por el índice")
S(SIM, "B", r"$\sqrt{72}$ simplificada es:", r"$6\sqrt{2}$", r"$36\sqrt{2}$", "saca el $36$ sin extraer su raíz", r"$12\sqrt{6}$", "saca el $12$ sin extraer su raíz",
  r"$6\sqrt{12}$", "divide $72$ por $6$ y saca el $6$ sin extraer raíz")
S(SIM, "M", r"$\sqrt[3]{54}$ simplificada es:", r"$3\sqrt[3]{2}$", r"$27\sqrt[3]{2}$", "saca el $27$ sin extraer su raíz", r"$2\sqrt[3]{27}$", "intercambia factor y radicando",
  r"$3\sqrt{6}$", "usa raíz cuadrada en vez de cúbica")
S(SIM, "A", r"$\sqrt{2^5\cdot3^3}$ simplificada es:", r"$12\sqrt{6}$", r"$144\sqrt{6}$", "saca $2^4\\cdot3^2$ sin extraer su raíz", r"$6\sqrt{6}$", "saca solo un $2$ y un $3$",
  r"$12\sqrt{3}$", "olvida el factor $2$ que queda dentro")
assert sqrt(2**5 * 3**3) - 12 * sqrt(6) < 1e-9
S(INT, "M", r"$2\sqrt{3}$ escrito como una sola raíz es:", r"$\sqrt{12}$", r"$\sqrt{6}$", "introduce el $2$ sin elevarlo al cuadrado", r"$\sqrt{24}$", "eleva el $2$ al cubo",
  r"$\sqrt{5}$", "suma el factor y el radicando")
S(AS, "B", r"$\sqrt{50}+\sqrt{18}=$", r"$8\sqrt{2}$", r"$\sqrt{68}$", "suma los radicandos", r"$8\sqrt{4}$", "suma también los radicandos", r"$15\sqrt{2}$", "multiplica los coeficientes")
S(AS, "M", r"$3\sqrt{12}-\sqrt{27}=$", r"$3\sqrt{3}$", "$9$", "introduce los factores y resta los radicandos", r"$2\sqrt{3}$", "resta los coeficientes sin simplificar las raíces",
  r"$6\sqrt{3}$", "simplifica, pero olvida restar")
S(ME, "M", r"$\left(\sqrt{7}+1\right)\left(\sqrt{7}-1\right)=$", "$6$", "$8$", "suma $1$ en vez de restarlo", "$7$", "olvida el término $1$", r"$6+2\sqrt{7}$", "desarrolla como cuadrado de binomio")
S(ME, "A", r"$\left(2+\sqrt{5}\right)^2=$", r"$9+4\sqrt{5}$", "$9$", "eleva cada término al cuadrado", r"$9+2\sqrt{5}$", "olvida el $2$ del doble producto",
  r"$29+4\sqrt{5}$", "calcula $(\\sqrt5)^2$ como $25$")
S(RR, "M", r"$\sqrt{\sqrt[3]{x}}=$ (con $x\ge0$)", r"$\sqrt[6]{x}$", r"$\sqrt[5]{x}$", "suma los índices", r"$\sqrt[3]{x^2}$", "invierte índice y exponente", r"$\sqrt{x}$", "ignora la raíz interior")
S(RR, "A", r"$\sqrt{3}\cdot\sqrt[4]{3}=$", r"$\sqrt[4]{27}$", r"$\sqrt[4]{9}$", "multiplica los radicandos con índice $4$ sin igualar índices", r"$\sqrt[6]{9}$", "suma los índices",
  "$3$", "cree que los índices se compensan")
S(RAC, "B", r"Al racionalizar $\dfrac{6}{\sqrt{3}}$ se obtiene:", r"$2\sqrt{3}$", r"$6\sqrt{3}$", "multiplica solo el numerador por $\\sqrt3$", "$2$", "divide $6:3$ ignorando la raíz",
  r"$\dfrac{2\sqrt{3}}{3}$", "calcula $(\\sqrt3)^2$ como $9$")
S(RAC, "M", r"Al racionalizar $\dfrac{1}{\sqrt[3]{2}}$ se obtiene:", r"$\dfrac{\sqrt[3]{4}}{2}$", r"$\dfrac{\sqrt[3]{2}}{2}$", "amplifica por $\\sqrt[3]2$ como si fuera raíz cuadrada",
  r"$\dfrac{\sqrt[3]{4}}{4}$", "cree que $\\sqrt[3]2\\cdot\\sqrt[3]4=4$", r"$\sqrt[3]{4}$", "olvida el denominador")
S(RB, "M", r"Al racionalizar $\dfrac{1}{\sqrt{2}+1}$ se obtiene:", r"$\sqrt{2}-1$", r"$\sqrt{2}+1$", "no cambia el signo del conjugado", r"$\dfrac{\sqrt{2}-1}{3}$", "suma $(\\sqrt2)^2+1^2$ en el denominador",
  r"$1-\sqrt{2}$", "calcula el denominador como $1-2$")
S(RB, "A", r"Al racionalizar $\dfrac{3}{\sqrt{5}-\sqrt{2}}$ se obtiene:", r"$\sqrt{5}+\sqrt{2}$", r"$\dfrac{3\left(\sqrt{5}+\sqrt{2}\right)}{7}$", "suma $5+2$ en el denominador",
  r"$\sqrt{5}-\sqrt{2}$", "amplifica por la misma expresión", r"$\dfrac{3}{\sqrt{3}}$", "resta los radicandos")
S(EST, "M", r"$\sqrt{12}-1\approx$", r"$2{,}46$", r"$3{,}32$", "resta dentro de la raíz ($\\sqrt{11}$)", "$5$", "divide $12$ por $2$ y resta $1$", r"$3{,}46$", "olvida restar $1$")
S(EST, "A", r"$\sqrt{20}+\sqrt{45}\approx$", r"$11{,}18$", r"$8{,}06$", "suma los radicandos ($\\sqrt{65}$)", r"$32{,}5$", "divide los radicandos por $2$", r"$5{,}48$", "calcula $\\sqrt{30}$: promedia los radicandos")
assert abs(sqrt(20) + sqrt(45) - 11.18) < 0.01 and abs(sqrt(65) - 8.06) < 0.01
S(PRB, "M", r"Un cuadrado tiene $48$ cm$^2$ de área. ¿Cuánto mide su lado?", r"$4\sqrt{3}$ cm", "$12$ cm", "divide por $4$", "$24$ cm", "divide por $2$", r"$16\sqrt{3}$ cm", "saca el $16$ sin extraer su raíz")
S(PRB, "A", r"Un triángulo rectángulo tiene catetos $\sqrt{3}$ cm y $\sqrt{6}$ cm. ¿Cuánto mide la hipotenusa?", "$3$ cm", r"$\sqrt{3}+\sqrt{6}$ cm", "suma los catetos",
  "$9$ cm", "olvida extraer la raíz", r"$3\sqrt{2}$ cm", "multiplica los catetos")
S(PRB, "A", r"Un cubo tiene $54$ cm$^3$ de volumen. ¿Cuánto mide su arista?", r"$3\sqrt[3]{2}$ cm", "$18$ cm", "divide por $3$", r"$3\sqrt{6}$ cm", "usa raíz cuadrada",
  r"$27\sqrt[3]{2}$ cm", "saca el $27$ sin extraer su raíz")
V = B.vf
V(RE, "B", r"$\sqrt[3]{-64}=-4$", True, r"$(-4)^3=-64$.")
V(RE, "M", r"$\sqrt[4]{-81}=-3$", False, r"$(-3)^4=81$: con índice par no existe la raíz de un negativo en $\mathbb{R}$.")
V(MI, "B", r"$\sqrt{2}\cdot\sqrt{3}=\sqrt{6}$", True, r"Igual índice: se multiplican los radicandos.")
V(AS, "M", r"$\sqrt{2}+\sqrt{3}=\sqrt{5}$", False, r"$\sqrt2+\sqrt3\approx3{,}15$ y $\sqrt5\approx2{,}24$.")
V(SIM, "M", r"$\sqrt{50}=5\sqrt{2}$", True, r"$\sqrt{25\cdot2}=5\sqrt2$.")
V(SIM, "M", r"$\sqrt{18}=9\sqrt{2}$", False, r"$\sqrt{9\cdot2}=3\sqrt2$.")
V(ME, "M", r"$\left(\sqrt{5}-\sqrt{3}\right)\left(\sqrt{5}+\sqrt{3}\right)=2$", True, r"Suma por diferencia: $5-3=2$.")
V(RAC, "M", r"$\dfrac{1}{\sqrt{2}}=\dfrac{\sqrt{2}}{2}$", True, r"Se amplifica por $\sqrt2$.")
V(RR, "M", r"$\sqrt{\sqrt{16}}=2$", True, r"$\sqrt[4]{16}=2$.")
V(RB, "A", r"$\dfrac{1}{\sqrt{3}-1}=\dfrac{\sqrt{3}+1}{2}$", True, r"Se amplifica por el conjugado: el denominador es $3-1=2$.")
V(AS, "A", r"$2\sqrt{3}+3\sqrt{2}=5\sqrt{5}$", False, r"Las raíces no son semejantes y no se pueden reducir.")
V(PRB, "A", r"La diagonal de un cuadrado de lado $5$ mide $5\sqrt{2}$.", True, r"$\sqrt{5^2+5^2}=\sqrt{50}=5\sqrt2$.")
B.pareados(SIM, "B", "Une cada raíz con su forma simplificada.",
           [(r"$\sqrt{8}$", r"$2\sqrt{2}$"), (r"$\sqrt{27}$", r"$3\sqrt{3}$"), (r"$\sqrt{45}$", r"$3\sqrt{5}$"), (r"$\sqrt{98}$", r"$7\sqrt{2}$"), (r"$\sqrt{200}$", r"$10\sqrt{2}$")],
           [r"$4\sqrt{2}$", r"$9\sqrt{3}$"])
B.pareados(RAC, "M", "Une cada expresión con su forma racionalizada.",
           [(r"$\dfrac{1}{\sqrt{5}}$", r"$\dfrac{\sqrt{5}}{5}$"), (r"$\dfrac{2}{\sqrt{2}}$", r"$\sqrt{2}$"), (r"$\dfrac{3}{\sqrt{6}}$", r"$\dfrac{\sqrt{6}}{2}$"),
            (r"$\dfrac{1}{\sqrt{3}+1}$", r"$\dfrac{\sqrt{3}-1}{2}$"), (r"$\dfrac{4}{\sqrt{5}+1}$", r"$\sqrt{5}-1$")], [r"$\sqrt{5}$", r"$\dfrac{\sqrt{3}+1}{2}$"])
B.pareados(AS, "M", "Une cada operación con su resultado.",
           [(r"$\sqrt{8}+\sqrt{2}$", r"$3\sqrt{2}$"), (r"$\sqrt{12}-\sqrt{3}$", r"$\sqrt{3}$"), (r"$\sqrt{2}\cdot\sqrt{18}$", "$6$"), (r"$\sqrt{50}:\sqrt{2}$", "$5$"),
            (r"$\left(\sqrt{3}\right)^2+1$", "$4$")], [r"$\sqrt{10}$", r"$2\sqrt{3}$"])
# --- ampliación items_2m_raices
S(RE, "M", r"$\sqrt[3]{-\dfrac{8}{125}}=$", m(Q(-2, 5)), m(Q(2, 5)), "pierde el signo", m(Q(-8, 375)), "divide por el índice", r"No existe en $\mathbb{R}$.", "cree que no hay raíz de un negativo")
S(RPW, "M", r"$\sqrt[3]{x^{12}}=$", "$x^4$", "$x^9$", "resta índice y exponente", "$x^{36}$", "multiplica índice y exponente", "$x^{15}$", "suma índice y exponente")
S(RPW, "A", r"$\sqrt{(-5)^2}=$", "$5$", "$-5$", "simplifica índice y exponente sin considerar el valor absoluto", r"No existe en $\mathbb{R}$.", "cree que la base negativa impide la raíz", "$25$", "olvida extraer la raíz")
S(MI, "M", r"$\sqrt[3]{4}\cdot\sqrt[3]{16}=$", "$4$", r"$\sqrt[3]{20}$", "suma los radicandos", "$8$", "calcula la raíz cuadrada de $64$", r"$\sqrt[6]{64}$", "suma los índices")
S(DIR, "B", r"$\dfrac{\sqrt{75}}{\sqrt{3}}=$", "$5$", "$25$", "olvida extraer la raíz", r"$\sqrt{72}$", "resta los radicandos", r"$\dfrac{5}{3}$", "divide solo una parte")
S(INT, "A", r"$3\sqrt[3]{2}$ escrito como una sola raíz es:", r"$\sqrt[3]{54}$", r"$\sqrt[3]{18}$", "eleva el $3$ al cuadrado", r"$\sqrt[3]{6}$", "multiplica sin elevar", r"$\sqrt[3]{8}$", "suma el factor al radicando")
S(AS, "A", r"$\sqrt{8}+\sqrt{32}-\sqrt{18}=$", r"$3\sqrt{2}$", r"$\sqrt{22}$", "opera los radicandos", r"$9\sqrt{2}$", "suma todos los términos", r"$\sqrt{2}$", "simplifica $\\sqrt{32}$ como $2\\sqrt2$")
S(ME, "M", r"$\sqrt{3}\left(\sqrt{12}-\sqrt{3}\right)=$", "$3$", r"$\sqrt{27}$", "calcula $\\sqrt{12}-\\sqrt3$ como $\\sqrt9$", "$9$", "suma los productos en vez de restarlos", r"$\sqrt{3}$", "olvida multiplicar por $\\sqrt3$")
S(ME, "A", r"$\left(\sqrt{6}-\sqrt{2}\right)^2=$", r"$8-4\sqrt{3}$", "$4$", "eleva cada término por separado", r"$8+4\sqrt{3}$", "cambia el signo del doble producto", r"$8-2\sqrt{3}$", "olvida el $2$ del doble producto")
assert abs((6**0.5 - 2**0.5)**2 - (8 - 4 * 3**0.5)) < 1e-12
S(RR, "B", r"$\sqrt[3]{\sqrt{64}}=$", "$2$", "$4$", "extrae una sola raíz", "$8$", "extrae solo la raíz cuadrada", r"$\sqrt[5]{64}$", "suma los índices")
S(RAC, "A", r"Al racionalizar $\dfrac{10}{\sqrt{5}}$ se obtiene:", r"$2\sqrt{5}$", r"$\dfrac{\sqrt{5}}{2}$", "simplifica al revés ($\\frac{5}{10}$)", r"$10\sqrt{5}$", "olvida dividir por $5$", "$2$", "cancela la raíz")
S(EST, "B", r"¿Entre qué enteros consecutivos está $\sqrt{30}$?", "$5$ y $6$", "$15$ y $16$", "divide por $2$", "$29$ y $31$", "ubica el radicando", "$6$ y $7$", "se equivoca en la cota superior ($6^2=36$)")
S(PRB, "M", r"La diagonal de un rectángulo de lados $\sqrt{5}$ cm y $2$ cm mide:", "$3$ cm", r"$\sqrt{5}+2$ cm", "suma los lados", r"$\sqrt{7}$ cm", "suma sin elevar el $2$", "$9$ cm", "olvida extraer la raíz")
S(PRB, "A", r"El área de un triángulo equilátero de lado $2\sqrt{3}$ cm es $\dfrac{\sqrt{3}}{4}\ell^2$. ¿Cuánto vale?", r"$3\sqrt{3}$ cm$^2$", r"$\dfrac{3\sqrt{3}}{2}$ cm$^2$", "calcula $(2\\sqrt3)^2$ como $6$", r"$12\sqrt{3}$ cm$^2$", "olvida dividir por $4$", "$3$ cm$^2$", "omite el factor $\\sqrt3$")
V(DIR, "M", r"$\dfrac{\sqrt[3]{81}}{\sqrt[3]{3}}=3$", True, r"$\sqrt[3]{27}=3$.")
V(INT, "M", r"$2\sqrt{5}=\sqrt{10}$", False, r"$2\sqrt5=\sqrt{4\cdot5}=\sqrt{20}$.")
V(RPW, "A", r"$\sqrt{x^2}=x$ para todo número real $x$.", False, r"$\sqrt{x^2}=|x|$; por ejemplo, $\sqrt{(-3)^2}=3$.")
V(EST, "M", r"$\sqrt{2}+\sqrt{3}>3$", True, r"$1{,}41+1{,}73\approx3{,}15$.")
B.pareados(RR, "A", r"Une cada expresión con su forma de una sola raíz ($x\ge0$).",
           [(r"$\sqrt{\sqrt{x}}$", r"$\sqrt[4]{x}$"), (r"$\sqrt[3]{\sqrt{x}}$", r"$\sqrt[6]{x}$"), (r"$\sqrt{x}\cdot\sqrt[3]{x}$", r"$\sqrt[6]{x^5}$"), (r"$\sqrt[3]{x}\cdot\sqrt[3]{x^2}$", "$x$")], [r"$\sqrt[5]{x}$", r"$\sqrt[6]{x^2}$"])
B.guardar("items_2m_raices")

# =================================================================== 2° medio reales
CN, EDR, NI, SQ2, API, IE, URN, ESP, ORR, DEN, CL, ERR, PRR = (
    "Conjuntos numéricos", "Expresión decimal de los racionales", "Números irracionales", r"¿Por qué $\sqrt{2}$ es irracional?", "Aproximación de irracionales",
    "Intervalos encajados", "Ubicación en la recta numérica", "Espiral de raíces", "Orden y comparación de números reales", "Densidad de los números reales",
    "Operaciones y clausura", "Cálculos con aproximaciones y error", "Resolución de problemas")
B = BancoItems(N2, "2M", "Números reales", "Números reales", "OA 1", "2M-REAL", semilla=43)
S = B.s
S(CN, "B", r"¿Cuál de los siguientes números es irracional?", r"$\sqrt{7}$", r"$\sqrt{9}$", "$\\sqrt9=3$ es racional", r"$0{,}\overline{3}$", "es periódico, por lo tanto racional",
  r"$\dfrac{22}{7}$", "es una aproximación de $\\pi$, pero es una fracción")
S(CN, "B", r"El número $-5$ pertenece a:", r"$\mathbb{Z}$, $\mathbb{Q}$ y $\mathbb{R}$.", r"solo $\mathbb{Z}$.", "olvida que $\\mathbb{Z}\\subset\\mathbb{Q}\\subset\\mathbb{R}$",
  r"$\mathbb{N}$ y $\mathbb{Z}$.", "ignora el signo", "los irracionales.", "un entero no es irracional")
S(EDR, "M", r"La expresión decimal de $\dfrac{3}{7}$ es:", "periódica.", "finita.", "cree que toda fracción tiene decimal finito", "infinita no periódica.", "confunde con un irracional",
  "un número entero.", "$3$ no es múltiplo de $7$")
S(NI, "M", r"¿Cuál de las siguientes afirmaciones sobre $\pi$ es correcta?", "No se puede escribir como fracción de enteros.", r"$\pi=\dfrac{22}{7}$", "es solo una aproximación",
  r"$\pi=3{,}14$", "es solo una aproximación", "Su decimal es periódico.", "si fuera periódico sería racional")
S(NI, "A", r"¿Cuál de los siguientes números es racional?", r"$\sqrt{2}\cdot\sqrt{8}$", r"$\sqrt{2}+\sqrt{8}$", "es $3\\sqrt2$, irracional", r"$\dfrac{\sqrt{2}}{2}$", "un racional no nulo por un irracional es irracional",
  r"$\pi-3$", "restar un racional a un irracional da un irracional")
S(NI, "M", r"¿Cuál de los siguientes decimales representa un número irracional?", r"$0{,}101001000100001\ldots$", r"$0{,}\overline{10}$", "es periódico", r"$0{,}1010$", "es finito",
  r"$0{,}1\overline{01}$", "es semiperiódico")
S(SQ2, "A", r"Al demostrar que $\sqrt{2}$ es irracional se supone $\sqrt{2}=\dfrac{p}{q}$ irreductible y se concluye que:", "$p$ y $q$ son pares, lo que contradice que la fracción es irreductible.",
  "$p=q$, lo que es imposible.", "no se deduce: $p^2=2q^2$", "$q=2p$, lo que es imposible.", "no se deduce de $p^2=2q^2$", "$p$ es impar.", "de $p^2=2q^2$ se deduce que $p$ es par")
S(API, "B", r"La aproximación de $\sqrt{5}$ a la centésima es:", r"$2{,}24$", r"$2{,}5$", "divide por $2$", r"$2{,}23$", "trunca en vez de redondear", r"$2{,}25$", "cree que $\\sqrt5$ está en la mitad entre $2$ y $2{,}5$")
assert round(sqrt(5), 2) == 2.24
S(API, "M", r"Si se usa $\pi\approx\dfrac{22}{7}$, el error absoluto es aproximadamente:", r"$0{,}0013$", r"$0{,}14$", "compara $\\frac{22}{7}$ con $3$",
  r"$0{,}04$", "compara $\\frac{22}{7}$ con $3{,}1$", "$0$", "cree que $\\frac{22}{7}=\\pi$")
assert abs(22 / 7 - pi - 0.00126) < 1e-4
S(IE, "M", r"$\sqrt{3}$ está entre las décimas:", r"$1{,}7$ y $1{,}8$", r"$1{,}5$ y $1{,}6$", "divide por $2$", r"$1{,}8$ y $1{,}9$", "$1{,}8^2=3{,}24>3$", r"$1{,}3$ y $1{,}4$", "$1{,}4^2=1{,}96<3$")
S(IE, "A", r"¿Cuál de los siguientes intervalos contiene a $\sqrt{10}$?", r"$[3{,}16;\ 3{,}17]$", r"$[3{,}17;\ 3{,}18]$", "redondea antes de verificar: $3{,}17^2>10$",
  r"$[5;\ 5{,}01]$", "divide por $2$", r"$[3{,}15;\ 3{,}16]$", "$3{,}16^2=9{,}9856<10$, así que $\\sqrt{10}>3{,}16$")
assert 3.16 < sqrt(10) < 3.17
S(URN, "M", r"¿Cuál de los siguientes números está más cerca de $\sqrt{8}$?", r"$2{,}8$", r"$2{,}9$", "redondea hacia arriba", "$4$", "divide por $2$", "$3$", "cree que $\\sqrt8\\approx\\sqrt9$")
S(ESP, "M", r"En la espiral de raíces (triángulos rectángulos con un cateto $1$), la hipotenusa del cuarto triángulo mide:", r"$\sqrt{5}$", r"$\sqrt{4}$", "cuenta un triángulo menos",
  "$4$", "cree que la hipotenusa es el número del triángulo", r"$\sqrt{6}$", "cuenta un triángulo más")
S(ESP, "A", r"¿Qué catetos enteros permiten construir un segmento de longitud $\sqrt{13}$?", "$2$ y $3$", "$1$ y $12$", "suma los catetos sin elevarlos al cuadrado",
  "$4$ y $9$", "usa los cuadrados como catetos", "$6$ y $7$", "suma $6+7$")
S(ORR, "B", r"¿Cuál de los siguientes números es el mayor?", r"$\sqrt{10}$", r"$\pi$", "$\\pi\\approx3{,}142<\\sqrt{10}\\approx3{,}162$", r"$3{,}15$", "$3{,}15<3{,}162$", r"$3{,}1$", "es el menor de todos")
S(ORR, "M", r"¿Cuál es el orden correcto de menor a mayor?", r"$1{,}4<1{,}41<\sqrt{2}<1{,}\overline{4}$", r"$1{,}4<\sqrt{2}<1{,}41<1{,}\overline{4}$", "cree que $\\sqrt2<1{,}41$",
  r"$\sqrt{2}<1{,}4<1{,}41<1{,}\overline{4}$", "subestima $\\sqrt2\\approx1{,}414$", r"$1{,}\overline{4}<1{,}4<1{,}41<\sqrt{2}$", "cree que el periódico es menor")
S(DEN, "M", r"Entre $\sqrt{2}$ y $\sqrt{3}$ hay:", "infinitos racionales e irracionales.", "ningún número real.", "cree que son consecutivos", r"solo el $1{,}5$.", "hay infinitos números",
  "solo números irracionales.", "también hay racionales, como $1{,}5$")
S(CL, "B", r"La suma de dos números irracionales:", "puede ser racional o irracional.", "es siempre irracional.", "$\\sqrt2+(-\\sqrt2)=0$ es racional",
  "es siempre racional.", "$\\sqrt2+\\sqrt3$ es irracional", "es siempre un entero.", "$\\sqrt2+\\sqrt3$ no es entero")
S(CL, "M", r"El producto de un racional distinto de $0$ y un irracional:", "es siempre irracional.", "es siempre racional.", "si fuera racional, el irracional sería un cociente de racionales",
  "puede ser un entero.", "si fuera entero, el irracional sería racional", "depende del racional.", "es irracional para todo racional no nulo")
S(CL, "A", r"¿Cuál de las siguientes expresiones da un número racional?", r"$\left(\sqrt{3}+1\right)\left(\sqrt{3}-1\right)$", r"$\sqrt{3}+1$", "es irracional",
  r"$\left(\sqrt{3}+1\right)^2$", "es $4+2\\sqrt3$, irracional", r"$\dfrac{\sqrt{3}}{3}$", "es irracional")
S(ERR, "M", r"Se calcula el área de un círculo de radio $10$ cm con $\pi\approx3{,}14$. ¿Cuál es el error absoluto aproximado?", r"$0{,}16$ cm$^2$",
  r"$0{,}0016$ cm$^2$", "da el error de $\\pi$ sin multiplicar por $100$", r"$1{,}6$ cm$^2$", "cuenta mal las cifras decimales", r"$3{,}14$ cm$^2$", "confunde el error con la aproximación")
S(ERR, "A", r"Se calcula $100\sqrt{2}$ usando $\sqrt{2}\approx1{,}4$. ¿Cuál es el error absoluto aproximado?", r"$1{,}42$", r"$0{,}014$", "da el error de $\\sqrt2$ sin multiplicar por $100$",
  r"$14{,}2$", "cuenta mal las cifras decimales", "$0$", "cree que la aproximación es exacta")
assert abs(100 * sqrt(2) - 140 - 1.42) < 0.01
S(PRR, "M", r"Una pantalla mide $30$ cm por $40$ cm. ¿Cuánto mide su diagonal?", "$50$ cm", "$70$ cm", "suma los lados", "$35$ cm", "promedia los lados", r"$2{.}500$ cm", "olvida extraer la raíz")
S(PRR, "A", r"Un cuadrado tiene $2$ m$^2$ de área. ¿Cuánto mide su lado?", r"$\sqrt{2}$ m, un número irracional.", "$1$ m", "divide el área por $2$", r"$0{,}5$ m", "divide el área por $4$",
  r"exactamente $1{,}41$ m.", "$1{,}41$ es solo una aproximación")
V = B.vf
V(CN, "B", r"Todo número entero es racional.", True, r"$n=\frac n1$.")
V(CN, "B", r"Todo número real es racional.", False, r"$\sqrt2$ es real y no es racional.")
V(NI, "M", r"$\pi=3{,}14$", False, r"$3{,}14$ es una aproximación; $\pi$ es irracional.")
V(NI, "M", r"$\sqrt{16}$ es un número irracional.", False, r"$\sqrt{16}=4$.")
V(EDR, "M", r"Todo decimal infinito es irracional.", False, r"$0{,}\overline{3}=\frac13$ es infinito y racional.")
V(SQ2, "A", r"La demostración de que $\sqrt{2}$ es irracional usa el método por contradicción.", True, r"Supone que es racional y llega a una contradicción.")
V(IE, "M", r"$\sqrt{7}$ está entre $2{,}6$ y $2{,}7$.", True, r"$2{,}6^2=6{,}76<7<7{,}29=2{,}7^2$.")
V(ORR, "M", r"$\sqrt{5}>2{,}25$", False, r"$2{,}25^2=5{,}0625>5$, así que $\sqrt5<2{,}25$.")
V(DEN, "M", r"Entre dos números reales distintos siempre hay otro número real.", True, r"Por ejemplo, su promedio.")
V(CL, "A", r"El producto de dos números irracionales siempre es irracional.", False, r"$\sqrt2\cdot\sqrt2=2$.")
V(ERR, "A", r"Al calcular un perímetro, usar $\pi\approx3$ da un error mayor que usar $\pi\approx3{,}14$.", True, r"$|\pi-3|\approx0{,}14>|\pi-3{,}14|\approx0{,}0016$.")
V(ESP, "A", r"En la espiral de raíces, la hipotenusa del triángulo número $n$ mide $\sqrt{n+1}$.", True, r"Cada triángulo agrega $1^2$ al cuadrado de la hipotenusa anterior.")
B.pareados(CN, "B", "Une cada número con el conjunto más pequeño al que pertenece.",
           [("$7$", r"$\mathbb{N}$"), ("$-3$", r"$\mathbb{Z}$"), (r"$\dfrac{2}{5}$", r"$\mathbb{Q}$"), (r"$\sqrt{3}$", "Irracionales")], ["Ningún conjunto numérico"])
B.pareados(API, "M", "Une cada número con su aproximación a la centésima.",
           [(r"$\sqrt{2}$", r"$1{,}41$"), (r"$\sqrt{3}$", r"$1{,}73$"), (r"$\pi$", r"$3{,}14$"), (r"$\sqrt{5}$", r"$2{,}24$"), (r"$\sqrt{10}$", r"$3{,}16$")], [r"$1{,}71$", r"$2{,}23$"])
for a, v in [(sqrt(2), 1.41), (sqrt(3), 1.73), (pi, 3.14), (sqrt(5), 2.24), (sqrt(10), 3.16)]:
    assert round(a, 2) == v
B.pareados(EDR, "M", "Une cada número con el tipo de expresión decimal que tiene.",
           [(r"$\dfrac{1}{4}$", "Decimal finito"), (r"$\dfrac{1}{3}$", "Periódico"), (r"$\dfrac{1}{6}$", "Semiperiódico"), (r"$\sqrt{2}$", "Infinito no periódico"), ("$5$", "Entero")],
           ["Periódico de período $2$"])
# --- ampliación items_2m_reales
S(CN, "M", r"¿Cuál de las siguientes afirmaciones es verdadera?", r"$\mathbb{N}\subset\mathbb{Z}\subset\mathbb{Q}\subset\mathbb{R}$", r"$\mathbb{Q}\subset\mathbb{Z}$", "invierte la inclusión", r"$\mathbb{I}\subset\mathbb{Q}$", "cree que los irracionales son racionales", r"$\mathbb{R}\subset\mathbb{Q}$", "cree que todo real es racional")
S(EDR, "B", r"¿Qué tipo de expresión decimal tiene $\dfrac{5}{12}$?", "periódica mixta", "finita", "no revisa los factores del denominador", "periódica pura", "no detecta el anteperíodo", "infinita no periódica", "cree que es irracional")
S(NI, "B", r"¿Cuál de los siguientes números es irracional?", r"$\sqrt{7}$", r"$\sqrt{49}$", "no verifica si es cuadrado perfecto", r"$0{,}\overline{7}$", "confunde decimal periódico con irracional", r"$\dfrac{7}{3}$", "cree que una fracción no exacta es irracional")
S(SQ2, "M", r"En la demostración de que $\sqrt{2}$ es irracional, al suponer $\sqrt{2}=\dfrac{p}{q}$ y elevar al cuadrado se obtiene:", r"$p^2=2q^2$", r"$p=2q$", "olvida elevar al cuadrado", r"$p^2=4q^2$", "eleva también el $2$", r"$2p^2=q^2$", "despeja al revés")
S(API, "A", r"Usando $\sqrt{3}\approx1{,}732$, la aproximación a la centésima de $2\sqrt{3}$ es:", r"$3{,}46$", r"$3{,}47$", "redondea hacia arriba", r"$3{,}4$", "da la décima", r"$1{,}73$", "olvida multiplicar por $2$")
S(IE, "B", r"¿Entre qué décimas consecutivas está $\sqrt{2}$?", r"$1{,}4$ y $1{,}5$", r"$1{,}3$ y $1{,}4$", "no compara con los cuadrados ($1{,}4^2=1{,}96$)", r"$1$ y $2$", "da los enteros, no las décimas", r"$1{,}5$ y $1{,}6$", "calcula $1{,}5^2$ como $2{,}0$")
S(URN, "B", r"En la recta numérica, ¿qué letra corresponde a $-\sqrt{5}$ si $P=-3$, $Q=-2{,}24$, $R=-2$ y $S=2{,}2$?", "$Q$", "$S$", "olvida el signo", "$R$", "toma $\\sqrt5\\approx2$", "$P$", "cree que $-\\sqrt5<-3$")
S(ESP, "M", r"En la espiral de raíces, el primer triángulo tiene catetos $1$ y $1$. ¿Cuánto mide la hipotenusa del tercer triángulo?", "$2$", r"$\sqrt{3}$", "da la hipotenusa del segundo triángulo", r"$\sqrt{5}$", "cuenta un triángulo de más", "$3$", "suma $1$ en cada triángulo")
S(ORR, "A", r"¿Cuál es el orden de menor a mayor de $a=\sqrt{10}$, $b=\pi$ y $c=3{,}15$?", "$b<c<a$", "$a<b<c$", "cree que la raíz es menor que $\\pi$", "$c<b<a$", "compara mal $\\pi$ y $3{,}15$", "$b<a<c$", "aproxima $\\sqrt{10}$ como $3{,}1$")
assert pi < 3.15 < sqrt(10)
S(DEN, "A", r"¿Cuál de los siguientes números está entre $1{,}41$ y $1{,}42$?", r"$\sqrt{2}$", r"$\sqrt{3}$", "no compara con los cuadrados", r"$1{,}4$", "olvida la centésima", r"$1{,}425$", "compara solo las milésimas")
assert 1.41 < sqrt(2) < 1.42
S(CL, "M", r"¿Cuál de las siguientes operaciones da siempre un número irracional, si $r$ es racional no nulo?", r"$r+\sqrt{2}$", r"$\sqrt{2}\cdot\sqrt{2}$", "no calcula: da $2$", r"$\sqrt{2}-\sqrt{2}$", "no calcula: da $0$", r"$r\cdot0$", "olvida que el producto por $0$ es $0$")
S(ERR, "B", r"Se aproxima $\dfrac{2}{3}=0{,}\overline{6}$ por $0{,}67$. El error absoluto es aproximadamente:", r"$0{,}003$", r"$0{,}03$", "cuenta mal las cifras decimales", r"$0{,}67$", "da la aproximación", r"$0{,}0003$", "cuenta una cifra decimal de más")
assert abs(abs(0.67 - 2 / 3) - 0.0033) < 1e-4
S(PRR, "M", r"Un círculo tiene área $50$ cm$^2$. Usando $\pi\approx3{,}14$, su radio es aproximadamente:", r"$4$ cm", r"$16$ cm", "olvida extraer la raíz", r"$8$ cm", "divide por $2\\pi$", r"$7{,}1$ cm", "calcula $\\sqrt{50}$")
assert round(sqrt(50 / 3.14)) == 4
S(PRR, "A", r"Un rectángulo tiene lados $\sqrt{8}$ m y $\sqrt{2}$ m. ¿Qué tipo de número es su área?", r"Racional: $4$ m$^2$.", r"Irracional: $\sqrt{10}$ m$^2$.", "suma los radicandos", r"Irracional: $2\sqrt{2}$ m$^2$.", "simplifica solo uno de los lados", r"Racional: $16$ m$^2$.", "multiplica sin extraer la raíz")
V(CN, "M", r"Un número no puede ser racional e irracional a la vez.", True, r"Los conjuntos $\mathbb{Q}$ e $\mathbb{I}$ son disjuntos.")
V(NI, "B", r"$0{,}101001000100001\ldots$ (cada vez un $0$ más) es irracional.", True, r"Es infinito y no periódico.")
V(URN, "M", r"$-\sqrt{3}$ está a la derecha de $-1$ en la recta numérica.", False, r"$-\sqrt3\approx-1{,}73<-1$: está a la izquierda.")
V(API, "M", r"Truncar y redondear $\sqrt{3}=1{,}7320\ldots$ a la centésima dan el mismo resultado.", True, r"Ambos dan $1{,}73$, porque la milésima es $2<5$.")
B.pareados(ORR, "M", "Une cada número con su aproximación a la décima.",
           [(r"$\sqrt{3}$", r"$1{,}7$"), (r"$\pi$", r"$3{,}1$"), (r"$\sqrt{8}$", r"$2{,}8$"), (r"$\sqrt{15}$", r"$3{,}9$"), (r"$\dfrac{\sqrt{2}}{2}$", r"$0{,}7$")], [r"$1{,}4$", r"$4{,}0$"])
B.guardar("items_2m_reales")

# =================================================================== 2° medio logaritmos
RPL, CLG, LFR, EX, LD, LP, LCO, LPO, PC, CB, EC, PRL = (
    "Relación entre potencias y logaritmos", "Cálculo de logaritmos", "Logaritmos con fracciones y raíces", "Existencia y casos especiales", "Logaritmo decimal",
    "Logaritmo de un producto", "Logaritmo de un cociente", "Logaritmo de una potencia y de una raíz", "Propiedades combinadas", "Cambio de base",
    "Ecuaciones exponenciales y logarítmicas simples", "Resolución de problemas")
B = BancoItems(N2, "2M", "Logaritmos", "Logaritmos", "OA 2", "2M-LOG", semilla=44)
S = B.s
S(RPL, "B", r"La igualdad $2^5=32$ equivale a:", r"$\log_2 32=5$", r"$\log_5 32=2$", "intercambia base y exponente", r"$\log_2 5=32$", "intercambia argumento y resultado",
  r"$\log_{32}2=5$", "intercambia base y argumento")
S(RPL, "M", r"Si $\log_3 x=4$, entonces $x=$", "$81$", "$12$", "multiplica base y logaritmo", "$64$", "calcula $4^3$", m(Q(4, 3)), "divide el logaritmo por la base")
S(CLG, "B", r"$\log_2 64=$", "$6$", "$32$", "divide el argumento por la base", "$8$", "calcula la raíz cuadrada", "$128$", "multiplica el argumento por la base")
S(CLG, "M", r"$\log 0{,}001=$", "$-3$", "$3$", "olvida el signo", "$-2$", "cuenta solo los ceros después de la coma", r"$-0{,}003$", "multiplica en vez de buscar el exponente")
S(LFR, "M", r"$\log_2\dfrac{1}{8}=$", "$-3$", "$3$", "olvida el signo", m(Q(1, 3)), "invierte el resultado", m(Q(-1, 3)), "invierte y cambia el signo")
S(LFR, "M", r"$\log_3\sqrt{3}=$", m(Q(1, 2)), "$2$", "invierte el exponente de la raíz", m(Q(3, 2)), "suma $1+\\frac12$", "$1$", "ignora la raíz")
S(LFR, "A", r"$\log_4 8=$", m(Q(3, 2)), "$2$", "divide $8:4$", m(Q(2, 3)), "invierte el resultado", "$32$", "multiplica el argumento por la base")
S(EX, "B", r"$\log_b 1=$ (con $b>0$, $b\ne1$)", "$0$", "$1$", "confunde con $\\log_b b$", "$b$", "cree que el resultado es la base", "No existe.", "existe: $b^0=1$")
S(EX, "B", r"$\log_5 5=$", "$1$", "$0$", "confunde con $\\log_5 1$", "$5$", "cree que el resultado es la base", "$25$", "multiplica base por argumento")
S(EX, "M", r"$\log_2(-8)=$", r"No existe en $\mathbb{R}$.", "$-3$", "cree que el logaritmo de un negativo es negativo", "$3$", "ignora el signo", m(Q(-1, 3)), "invierte y conserva el signo")
S(LD, "M", r"$\log 450$ está entre:", "$2$ y $3$", "$3$ y $4$", "usa la cantidad de cifras como logaritmo", "$45$ y $46$", "divide por $10$", "$1$ y $2$", "cuenta solo dos cifras")
assert 2 < log10(450) < 3
S(LP, "B", r"$\log_2 8+\log_2 4=$", "$5$", r"$\log_2 12$", "suma los argumentos", "$6$", "multiplica los resultados", "$12$", "suma los argumentos y olvida el logaritmo")
S(LP, "M", r"$\log 2+\log 50=$", "$2$", r"$\log 52$", "suma los argumentos", "$100$", "olvida aplicar el logaritmo al producto", "$1$", "cuenta un cero menos")
S(LCO, "B", r"$\log_3 81-\log_3 3=$", "$3$", r"$\log_3 78$", "resta los argumentos", "$27$", "olvida aplicar el logaritmo al cociente", "$4$", "divide los resultados")
S(LCO, "M", r"$\log_2 40-\log_2 5=$", "$3$", r"$\log_2 35$", "resta los argumentos", "$8$", "olvida aplicar el logaritmo al cociente", r"$\dfrac{\log_2 40}{\log_2 5}$", "divide los logaritmos")
S(LPO, "B", r"$\log_2 8^5=$", "$15$", "$243$", "eleva el logaritmo a $5$", "$40$", "multiplica $8\\cdot5$", "$5$", "ignora el $8$")
S(LPO, "M", r"$\log_5\sqrt{125}=$", m(Q(3, 2)), "$3$", "ignora la raíz", m(Q(1, 2)), "considera solo la raíz", "$6$", "multiplica por $2$")
S(PC, "A", r"Si $\log2\approx0{,}301$ y $\log3\approx0{,}477$, entonces $\log12\approx$", r"$1{,}079$", r"$0{,}778$", "calcula $\\log6$", r"$1{,}255$", "calcula $\\log18$",
  r"$0{,}144$", "multiplica los logaritmos")
assert abs(2 * 0.301 + 0.477 - 1.079) < 1e-9
S(PC, "A", r"$\log_2\left(8\sqrt{2}\right)=$", m(Q(7, 2)), m(Q(3, 2)), "multiplica los logaritmos", "$3$", "ignora $\\sqrt2$", "$4$", "cree que $\\log_2\\sqrt2=1$")
S(CB, "M", r"$\log_9 27=$", m(Q(3, 2)), "$3$", "divide $27:9$", m(Q(2, 3)), "invierte el resultado", m(Q(1, 3)), "divide $9:27$")
S(CB, "A", r"$\log_2 5\cdot\log_5 8=$", "$3$", "$40$", "multiplica los argumentos", "$1$", "cree que los logaritmos se cancelan", r"$\log_2 13$", "suma los argumentos")
S(EC, "A", r"Si $2^{x+1}=32$, entonces $x=$", "$4$", "$5$", "olvida restar $1$", "$15$", "divide $32:2$ y resta $1$", "$16$", "divide $32:2$")
S(PRL, "M", r"El pH es $-\log\left[H^+\right]$. Si $\left[H^+\right]=10^{-5}$, el pH es:", "$5$", "$-5$", "olvida el signo de la fórmula", "$10^5$", "invierte la concentración",
  r"$0{,}00001$", "da la concentración")
S(PRL, "A", r"Cada grado de la escala de Richter multiplica la amplitud por $10$. ¿Cuántas veces mayor es la amplitud de un sismo de magnitud $8$ que la de uno de $5$?", r"$1{.}000$",
  "$3$", "resta las magnitudes", "$30$", "multiplica la diferencia por $10$", r"$1{,}6$", "divide las magnitudes")
V = B.vf
V(RPL, "B", r"$\log_2 16=4$ porque $2^4=16$.", True, r"El logaritmo es el exponente.")
V(EX, "B", r"$\log 0=0$", False, r"No existe: ninguna potencia de $10$ es $0$.")
V(EX, "M", r"$\log_a 1=0$ para toda base válida $a$.", True, r"$a^0=1$.")
V(LP, "M", r"$\log(a+b)=\log a+\log b$", False, r"$\log(1+1)=\log2\ne0=\log1+\log1$.")
V(LP, "M", r"$\log(a\cdot b)=\log a+\log b$, si $a,b>0$.", True, r"Es la propiedad del producto.")
V(LPO, "M", r"$\log 100^3=6$", True, r"$3\cdot\log100=3\cdot2=6$.")
V(LCO, "M", r"$\dfrac{\log_2 8}{\log_2 2}=\log_2 4$", False, r"$\frac31=3$, pero $\log_2 4=2$.")
V(LD, "M", r"$\log 5{.}000$ está entre $3$ y $4$.", True, r"$10^3<5{.}000<10^4$.")
V(CB, "A", r"$\log_a b\cdot\log_b a=1$", True, r"Por cambio de base: $\frac{\log b}{\log a}\cdot\frac{\log a}{\log b}=1$.")
V(LFR, "M", r"$\log_2\dfrac{1}{4}=\dfrac{1}{2}$", False, r"$2^{-2}=\frac14$: es $-2$.")
V(PRL, "A", r"Un sismo de magnitud $7$ tiene el doble de amplitud que uno de magnitud $6$.", False, r"Tiene $10$ veces la amplitud.")
V(EC, "A", r"Si $5^x=1$, entonces $x=0$.", True, r"$5^0=1$.")
B.pareados(RPL, "B", "Une cada potencia con su forma logarítmica.",
           [(r"$3^4=81$", r"$\log_3 81=4$"), (r"$10^{-2}=0{,}01$", r"$\log 0{,}01=-2$"), (r"$2^0=1$", r"$\log_2 1=0$"), (r"$5^{\frac{1}{2}}=\sqrt{5}$", r"$\log_5\sqrt{5}=\frac12$"),
            (r"$4^3=64$", r"$\log_4 64=3$")], [r"$\log_4 3=64$", r"$\log_{81}3=4$"])
B.pareados(CLG, "M", "Une cada logaritmo con su valor.",
           [(r"$\log_2 32$", "$5$"), (r"$\log_3\dfrac{1}{9}$", "$-2$"), (r"$\log 1{.}000$", "$3$"), (r"$\log_4 2$", m(Q(1, 2))), (r"$\log_7 1$", "$0$")], [m(Q(-1, 2)), "$7$"])
B.pareados(LP, "M", "Une cada igualdad con el nombre de la propiedad.",
           [(r"$\log(a\cdot b)=\log a+\log b$", "Logaritmo de un producto"), (r"$\log\dfrac{a}{b}=\log a-\log b$", "Logaritmo de un cociente"),
            (r"$\log a^n=n\log a$", "Logaritmo de una potencia"), (r"$\log_b a=\dfrac{\log a}{\log b}$", "Cambio de base"), (r"$\log_a a=1$", "Logaritmo de la base")],
           ["Logaritmo de una suma"])
# --- ampliación items_2m_logaritmos
S(RPL, "A", r"Si $\log_x 49=2$, entonces $x=$", "$7$", r"$24{,}5$", "divide por $2$", r"$2{.}401$", "eleva al cuadrado", "$-7$", "acepta una base negativa")
S(CLG, "B", r"$\log_5 125=$", "$3$", "$25$", "divide $125:5$", "$5$", "cree que el resultado es la base", r"$\dfrac{1}{3}$", "invierte el resultado")
S(CLG, "A", r"$\log_{\frac{1}{2}} 8=$", "$-3$", "$3$", "no considera que la base es menor que $1$", "$16$", "divide por $\\frac12$", r"$-\dfrac{1}{3}$", "invierte el resultado")
assert abs(log10(8) / log10(0.5) + 3) < 1e-12
S(LFR, "B", r"$\log_5\dfrac{1}{25}=$", "$-2$", "$2$", "olvida que el argumento es una fracción", r"$\dfrac{1}{2}$", "invierte el resultado", "$-5$", "divide $25:5$")
S(EX, "M", r"¿Para qué valores de $x$ está definido $\log_3(x-2)$?", "$x>2$", r"$x\ge2$", "incluye el $0$ en el argumento", "$x>0$", "olvida restar $2$", "$x<2$", "invierte la desigualdad")
S(LD, "B", r"$\log 10{.}000=$", "$4$", r"$1{.}000$", "divide por $10$", "$5$", "cuenta todas las cifras", "$40$", "multiplica $4\\cdot10$")
S(LD, "A", r"Si $\log x=2{,}5$, ¿entre qué números está $x$?", "$100$ y $1{.}000$", "$2$ y $3$", "confunde el logaritmo con el número", "$10$ y $100$", "cuenta una potencia menos", r"$1{.}000$ y $10{.}000$", "cuenta una potencia más")
S(LP, "A", r"$\log_6 4+\log_6 9=$", "$2$", r"$\log_6 13$", "suma los argumentos", "$13$", "suma los argumentos y omite el logaritmo", "$36$", "da el producto de los argumentos")
S(LCO, "A", r"$\log_3 54-\log_3 2=$", "$3$", r"$\log_3 52$", "resta los argumentos", "$27$", "da el cociente de los argumentos", r"$\log_3 108$", "multiplica los argumentos")
S(LPO, "A", r"$\log_2\sqrt[3]{16}=$", r"$\dfrac{4}{3}$", r"$\dfrac{3}{4}$", "invierte la fracción", "$12$", "multiplica por el índice", r"$\dfrac{16}{3}$", "divide el argumento por el índice")
S(PC, "M", r"Si $\log 2\approx0{,}3$, entonces $\log 5\approx$", r"$0{,}7$", r"$0{,}75$", "multiplica $0{,}3\\cdot2{,}5$", r"$1{,}5$", "multiplica $0{,}3\\cdot5$", r"$0{,}6$", "calcula $\\log4$")
S(CB, "M", r"$\log_8 2=$", r"$\dfrac{1}{3}$", "$3$", "invierte el resultado", "$4$", "divide $8:2$", "$6$", "resta $8-2$")
S(EC, "M", r"Si $3^x=81$, entonces $x=$", "$4$", "$27$", "divide $81:3$", "$9$", "calcula la raíz cuadrada", "$78$", "resta $81-3$")
S(PRL, "A", r"Una sustancia tiene pH $3$ y otra pH $5$. ¿Cuántas veces mayor es la concentración $\left[H^+\right]$ de la primera?", "$100$", "$2$", "resta los pH", r"$\dfrac{1}{100}$", "invierte la comparación", r"$\dfrac{5}{3}$", "divide los pH")
V(CLG, "M", r"$\log_3 27=9$", False, r"$3^3=27$, por lo tanto $\log_3 27=3$.")
V(LPO, "M", r"$\log_b a^n=n\log_b a$, con $a>0$.", True, r"Es la propiedad del logaritmo de una potencia.")
V(LCO, "A", r"$\log\dfrac{a}{b}=\dfrac{\log a}{\log b}$", False, r"$\log\frac ab=\log a-\log b$.")
V(EC, "M", r"Si $\log_2 x=5$, entonces $x=32$.", True, r"$2^5=32$.")
B.pareados(LFR, "A", "Une cada logaritmo con su valor.",
           [(r"$\log_2\dfrac{1}{2}$", "$-1$"), (r"$\log_9 3$", r"$\dfrac{1}{2}$"), (r"$\log_8 4$", r"$\dfrac{2}{3}$"), (r"$\log_{10}0{,}01$", "$-2$"), (r"$\log_3\sqrt[4]{3}$", r"$\dfrac{1}{4}$")], ["$2$", r"$\dfrac{3}{2}$"])
B.guardar("items_2m_logaritmos")
