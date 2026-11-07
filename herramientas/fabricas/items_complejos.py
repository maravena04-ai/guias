"""Banco de ítems: números complejos (3° medio, OA 1)."""
from items import BancoItems

UI, PI, FB, RP, AS, MRI, MU, CJ, MO, DV, INV, EC, ECC, PRC = (
    "La unidad imaginaria", r"Potencias de $i$", "Forma binomial e igualdad de complejos", "Representación en el plano complejo", "Adición y sustracción",
    r"Multiplicación por un real y por $i$", "Multiplicación", "Conjugado", "Módulo", "División", "Inverso multiplicativo", "Ecuaciones con números complejos",
    "Ecuaciones cuadráticas con soluciones complejas", "Resolución de problemas")
B = BancoItems(r"3.\textsuperscript{o} medio", "3M", "Números complejos", "Números complejos", "OA 1", "3M-COMP", semilla=61)
S = B.s
S(UI, "B", r"$i^2=$", "$-1$", "$1$", "cree que todo cuadrado es positivo", "$2i$", "multiplica por $2$", "$-i$", "confunde con $i^3$")
S(UI, "B", r"$\sqrt{-16}=$", "$4i$", "$-4$", "saca el signo fuera de la raíz", "$16i$", "olvida extraer la raíz", "$4$", "ignora el signo del radicando")
S(PI, "M", r"$i^{27}=$", "$-i$", "$i$", "calcula el resto $3$, pero cree que $i^3=i$", "$-1$", "calcula mal el resto de $27:4$", "$1$", "cree que no queda resto")
assert 1j ** 27 == -1j or abs(1j ** 27 + 1j) < 1e-9
S(PI, "A", r"$i+i^2+i^3+i^4=$", "$0$", "$-1$", "suma los exponentes ($i^{10}$)", "$2i$", "cree que $i^3=i$", "$4$", "cree que todas las potencias valen $1$")
S(FB, "B", r"La parte imaginaria de $3-5i$ es:", "$-5$", "$-5i$", "incluye la $i$ en la parte imaginaria", "$5$", "pierde el signo", "$3$", "da la parte real")
S(FB, "M", r"Si $a+2i=5-bi$, con $a$ y $b$ reales, entonces:", "$a=5$ y $b=-2$", "$a=5$ y $b=2$", "pierde el signo de $-bi$", "$a=2$ y $b=5$", "iguala parte real con parte imaginaria",
  "$a=-5$ y $b=2$", "cambia todos los signos")
S(RP, "B", r"El punto $(-2,3)$ del plano complejo representa al número:", "$-2+3i$", "$3-2i$", "intercambia las coordenadas", "$-2-3i$", "cambia el signo de la parte imaginaria",
  "$2+3i$", "pierde el signo de la parte real")
S(RP, "M", r"El número $-4i$ se ubica en:", "el eje imaginario, bajo el origen.", "el eje real, a la izquierda del origen.", "confunde los ejes",
  "el segundo cuadrante.", "su parte real es $0$", "el cuarto cuadrante.", "su parte real es $0$")
S(AS, "B", r"$(3+2i)+(1-5i)=$", "$4-3i$", "$4+7i$", "suma los valores absolutos de las partes imaginarias", "$1$", "suma todo como si fueran reales", "$3-10i$", "multiplica las partes imaginarias")
S(AS, "M", r"$(2-i)-(-3+4i)=$", "$5-5i$", "$-1+3i$", "no distribuye el signo $-$", "$5+3i$", "distribuye el signo solo a la parte real", "$-1-5i$", "distribuye el signo solo a la parte imaginaria")
assert (2 - 1j) - (-3 + 4j) == 5 - 5j
S(MRI, "B", r"$i\cdot(3+4i)=$", "$-4+3i$", "$4+3i$", "olvida que $i^2=-1$", "$-4-3i$", "cambia todos los signos", "$7i$", "suma en vez de multiplicar")
assert 1j * (3 + 4j) == -4 + 3j
S(MRI, "M", r"$-2(1-3i)=$", "$-2+6i$", "$-2-6i$", "no aplica el signo a la parte imaginaria", "$-2-3i$", "multiplica solo la parte real", "$2+6i$", "pierde el signo de la parte real")
S(MU, "B", r"$(2+i)(3-i)=$", "$7+i$", "$6-i$", "multiplica parte real con real e imaginaria con imaginaria", "$5+i$", "toma $i^2=1$", "$7$", "olvida los productos cruzados")
assert (2 + 1j) * (3 - 1j) == 7 + 1j
S(MU, "M", r"$(1+i)^2=$", "$2i$", "$0$", "eleva cada término ($1+i^2$)", "$2+2i$", "toma $i^2=1$", "$1+2i$", "olvida el término $i^2$")
S(CJ, "B", r"El conjugado de $-3+7i$ es:", "$-3-7i$", "$3-7i$", "cambia ambos signos", "$3+7i$", "cambia el signo de la parte real", "$7-3i$", "intercambia las partes")
S(CJ, "M", r"Si $z=2-3i$, entonces $z\cdot\overline{z}=$", "$13$", "$-5$", "calcula $4+9i^2$", "$4-9i$", "multiplica componente a componente", r"$\sqrt{13}$", "confunde con el módulo")
S(MO, "B", r"$|3-4i|=$", "$5$", "$7$", "suma las partes", "$25$", "olvida extraer la raíz", "$1$", "calcula $|3-4|$")
S(MO, "M", r"$|-5+12i|=$", "$13$", "$17$", "suma los valores absolutos de las partes", "$169$", "olvida extraer la raíz", "$7$", "resta las partes")
S(DV, "M", r"$\dfrac{4+2i}{1+i}=$", "$3-i$", "$4+2i$", "divide componente a componente", "$6-2i$", "olvida dividir por $|1+i|^2=2$", "$1+3i$", "amplifica por $1+i$ en vez del conjugado")
assert (4 + 2j) / (1 + 1j) == 3 - 1j
S(DV, "A", r"$\dfrac{i}{2-i}=$", r"$-\dfrac{1}{5}+\dfrac{2}{5}i$", r"$\dfrac{-1+2i}{3}$", "calcula el denominador como $2^2-1^2$", r"$\dfrac{1+2i}{5}$", "toma $i^2=1$",
  r"$\dfrac{i}{2}$", "ignora la parte imaginaria del denominador")
assert abs(1j / (2 - 1j) - (-0.2 + 0.4j)) < 1e-12
S(INV, "M", r"El inverso multiplicativo de $1+i$ es:", r"$\dfrac{1-i}{2}$", "$1-i$", "olvida dividir por $|z|^2$", "$-1-i$", "calcula el opuesto", r"$\dfrac{1+i}{2}$", "no conjuga")
S(EC, "M", r"Si $z+(2-3i)=5+i$, entonces $z=$", "$3+4i$", "$7-2i$", "suma en vez de restar", "$3-2i$", "resta solo la parte real", "$3-4i$", "comete un error de signo en la parte imaginaria")
S(ECC, "A", r"Las soluciones de $x^2+4=0$ son:", r"$x=\pm2i$", r"$x=\pm2$", "ignora el signo de $-4$", r"$x=\pm4i$", "olvida extraer la raíz", "No tiene soluciones.", "no considera los números complejos")
S(ECC, "A", r"Las soluciones de $x^2-2x+5=0$ son:", r"$x=1\pm2i$", r"$x=2\pm4i$", "olvida dividir por $2a$", r"$x=-1\pm2i$", "usa $b$ en vez de $-b$", r"$x=1\pm4i$", "divide solo la parte real")
assert all(abs(z * z - 2 * z + 5) < 1e-12 for z in (1 + 2j, 1 - 2j))
V = B.vf
V(UI, "B", r"$i^2=-1$", True, r"Es la definición de la unidad imaginaria.")
V(UI, "M", r"$\sqrt{-9}=-3$", False, r"$\sqrt{-9}=3i$; $(-3)^2=9$.")
V(PI, "M", r"$i^{100}=1$", True, r"$100$ es múltiplo de $4$.")
V(FB, "B", r"Todo número real es un número complejo.", True, r"$a=a+0i$.")
V(RP, "M", r"El número $3i$ se ubica en el eje real.", False, r"Su parte real es $0$: está en el eje imaginario.")
V(AS, "M", r"La suma de un complejo y su conjugado es un número real.", True, r"$(a+bi)+(a-bi)=2a$.")
V(MU, "M", r"$(3+i)(3-i)=9-i^2=8$", False, r"$9-i^2=9+1=10$.")
V(CJ, "M", r"El producto de un complejo por su conjugado es un real no negativo.", True, r"$(a+bi)(a-bi)=a^2+b^2$.")
V(MO, "M", r"$|z|=|\overline{z}|$", True, r"Ambos valen $\sqrt{a^2+b^2}$.")
V(DV, "A", r"Para dividir complejos se amplifica por el conjugado del denominador.", True, r"Así el denominador queda real: $c^2+d^2$.")
V(ECC, "A", r"La ecuación $x^2+1=0$ no tiene soluciones en $\mathbb{C}$.", False, r"Sus soluciones son $\pm i$.")
V(PRC, "A", r"Multiplicar un complejo por $i$ equivale a rotarlo $90^\circ$ en sentido antihorario.", True, r"$i(a+bi)=-b+ai$.")
B.pareados(PI, "B", r"Une cada potencia de $i$ con su valor.", [("$i^0$", "$1$"), ("$i^1$", "$i$"), ("$i^2$", "$-1$"), ("$i^3$", "$-i$")], ["$0$", "$2i$"])
B.pareados(AS, "M", "Une cada operación con su resultado.",
           [("$(1+i)+(2-3i)$", "$3-2i$"), ("$(1+i)-(2-3i)$", "$-1+4i$"), ("$(1+i)(2-3i)$", "$5-i$"), ("$i(1+i)$", "$-1+i$"), ("$(1+i)(1-i)$", "$2$")], ["$2-3i$", "$-1-i$"])
assert (1 + 1j) * (2 - 3j) == 5 - 1j and 1j * (1 + 1j) == -1 + 1j
B.pareados(MO, "M", "Une cada complejo con su módulo.",
           [("$3+4i$", "$5$"), ("$6-8i$", "$10$"), ("$-7i$", "$7$"), ("$1+i$", r"$\sqrt{2}$"), ("$5+12i$", "$13$")], ["$14$", "$2$"])
# --- ampliación items_3m_complejos
S(UI, "M", r"$\sqrt{-25}+\sqrt{-9}=$", "$8i$", "$-8$", "saca el signo fuera de la raíz", r"$\sqrt{-34}$", "suma los radicandos", "$2i$", "resta las raíces")
S(PI, "M", r"$i^{50}+i^{51}=$", "$-1-i$", "$1+i$", "calcula mal los restos", "$-1+i$", "cree que $i^3=i$", "$i^{101}$", "suma los exponentes")
assert abs(1j**50 + 1j**51 - (-1 - 1j)) < 1e-9
S(FB, "A", r"Si $(x-2)+(y+1)i=3-4i$, con $x$ e $y$ reales, entonces $x+y=$", "$0$", "$2$", "calcula $y=-3$", "$8$", "toma $y+1=4$", "$-4$", "resta $2$ en vez de sumarlo al despejar $x$")
S(RP, "A", r"¿En qué cuadrante del plano complejo está el conjugado de $-3+2i$?", "En el tercero.", "En el segundo.", "ubica el número y no su conjugado", "En el primero.", "cambia el signo de la parte real", "En el cuarto.", "conjuga cambiando la parte real")
S(AS, "A", r"Si $z=2+3i$ y $w=1-i$, entonces $2z-3w=$", "$1+9i$", "$1+3i$", "no multiplica la parte imaginaria de $w$", "$7+3i$", "suma en vez de restar", "$1-3i$", "comete un error de signo en $-3(-i)$")
assert 2 * (2 + 3j) - 3 * (1 - 1j) == 1 + 9j
S(MRI, "A", r"$i^3\cdot(2-5i)=$", "$-5-2i$", "$5+2i$", "toma $i^3=i$", "$5-2i$", "toma $i^2=1$", "$-2+5i$", "multiplica por $-1$ en vez de $-i$")
S(MU, "M", r"$(3-2i)(3+2i)=$", "$13$", "$5$", "toma $i^2=1$", "$9-4i$", "multiplica componente a componente", "$9+4i^2$", "no simplifica $i^2$")
S(MU, "A", r"$(1-i)^3=$", "$-2-2i$", "$1-i^3$", "eleva cada término", "$2+2i$", "comete un error de signo", "$-2i$", "calcula solo $(1-i)^2$")
assert abs((1 - 1j)**3 - (-2 - 2j)) < 1e-12
S(CJ, "A", r"Si $z=a+bi$, entonces $z-\overline{z}=$", "$2bi$", "$2a$", "confunde con $z+\\overline z$", "$0$", "cree que se anulan", "$2b$", "olvida la $i$")
S(MO, "A", r"Si $|a+3i|=5$, con $a$ real, entonces $a$ puede ser:", "$-4$", "$2$", "resta $5-3$", "$8$", "suma $5+3$", r"$\sqrt{34}$", "suma los cuadrados")
S(DV, "M", r"$\dfrac{5}{2+i}=$", "$2-i$", r"$\dfrac{5}{2}+5i$", "divide componente a componente", "$10-5i$", "olvida dividir por $|2+i|^2$", "$2+i$", "no conjuga")
assert abs(5 / (2 + 1j) - (2 - 1j)) < 1e-12
S(INV, "A", r"El inverso multiplicativo de $3-4i$ es:", r"$\dfrac{3+4i}{25}$", r"$\dfrac{3+4i}{5}$", "divide por el módulo en vez de su cuadrado", r"$-3+4i$", "calcula el opuesto", r"$\dfrac{1}{3}-\dfrac{1}{4}i$", "invierte cada parte")
assert abs(1 / (3 - 4j) - (3 + 4j) / 25) < 1e-12
S(EC, "A", r"Si $(1+i)z=2i$, entonces $z=$", "$1+i$", "$i$", "divide $2i$ solo por $2$", "$1-i$", "conjuga el resultado", "$2+2i$", "multiplica en vez de dividir")
assert abs(2j / (1 + 1j) - (1 + 1j)) < 1e-12
S(PRC, "M", r"El número $z=1+i$ se multiplica por $i$. ¿Dónde queda el resultado?", "En el segundo cuadrante.", "En el primer cuadrante.", "cree que multiplicar no cambia la posición", "En el cuarto cuadrante.", "rota en sentido horario", "En el eje real.", "cree que $i\\cdot i$ elimina la parte imaginaria")
V(PI, "M", r"$i^{4n}=1$ para todo natural $n$.", True, r"$i^{4n}=(i^4)^n=1^n=1$.")
V(FB, "M", r"$3i$ es un número imaginario puro.", True, r"Su parte real es $0$.")
V(MO, "A", r"$|z+w|=|z|+|w|$ para todo par de complejos.", False, r"$|1+(-1)|=0$, pero $|1|+|-1|=2$.")
V(DV, "M", r"$\dfrac{1}{i}=i$", False, r"$\frac1i=\frac{-i}{1}=-i$.")
B.pareados(CJ, "M", "Une cada complejo con su conjugado.",
           [("$2+5i$", "$2-5i$"), ("$-4i$", "$4i$"), ("$-1-i$", "$-1+i$"), ("$7$", "$7$"), ("$-3+2i$", "$-3-2i$")], ["$-2-5i$", "$3+2i$"])
B.guardar("items_3m_complejos")
