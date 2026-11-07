"""Fichas línea enteros: 7° adición/sustracción, 7° divisibilidad, 8° multiplicación/división."""
from mp import F, P, C, NEG
from ficha import Ficha


def z(n):
    """Entero con paréntesis si es negativo: (-7)."""
    return P(F(n)) if n < 0 else F(n)


RECTA = r"""\begin{center}\begin{tikzpicture}[scale=0.7]
\draw[<->] (-6.6,0)--(6.6,0);
\foreach \x in {-6,...,6} \draw (\x,0.12)--(\x,-0.12) node[below,font=\small]{$\x$};
\draw[mpazul,thick] (-6.3,0.5)--(-0.3,0.5) node[midway,above,font=\small]{negativos};
\draw[mprojo,thick] (0.3,0.5)--(6.3,0.5) node[midway,above,font=\small]{positivos};
\end{tikzpicture}\end{center}"""

RECTA_SUMA = r"""\begin{center}\begin{tikzpicture}[scale=0.65]
\draw[<->] (-6.6,0)--(6.6,0);
\foreach \x in {-6,...,6} \draw (\x,0.12)--(\x,-0.12) node[below,font=\small]{$\x$};
\fill[mpazul] (-2,0) circle (3pt);
\draw[mprojo,thick,->] (-2,0.25) to[bend left=35] node[above,font=\small]{$+5$} (3,0.25);
\fill[mprojo] (3,0) circle (3pt);
\end{tikzpicture}\\[-2pt]{\small $(-2)+5=3$: se parte en $-2$ y se avanzan $5$ unidades a la derecha.}\end{center}"""

# =========================================================== 7° enteros
f = Ficha(r"$7^\circ$ Básico", r"Números Enteros ($\mathbb{Z}$)", "1",
          r"Mostrar que comprenden la adición y la sustracción de números enteros:\begin{itemize}"
          r"\item representando los números enteros en la recta numérica;"
          r"\item representándolas de manera concreta, pictórica y simbólica;"
          r"\item dándole significado a los símbolos $+$ y $-$ según el contexto (por ejemplo: un movimiento en una dirección seguido de un movimiento equivalente en la posición opuesta no representa ningún cambio de posición);"
          r"\item resolviendo problemas en contextos cotidianos.\end{itemize}", r"$7^\circ$ básico",
          ["Ubican y ordenan números enteros en la recta numérica.",
           "Determinan el opuesto y el valor absoluto de un número entero.",
           "Resuelven adiciones y sustracciones de enteros de forma concreta, pictórica y simbólica.",
           "Resuelven operaciones combinadas con paréntesis.",
           "Calculan distancias y variaciones entre números enteros.",
           "Interpretan los signos $+$ y $-$ según el contexto y resuelven problemas cotidianos."],
          r"El conjunto de los \textbf{números enteros $(\mathbb{Z})$} está formado por los números naturales, sus opuestos y el cero.\["
          r"\mathbb{Z}=\{\dots,-3,-2,-1,0,1,2,3,\dots\}\]",
          r"$-12$ (temperatura bajo cero) \ ; \ $0$ \ ; \ $+5{.}000$ (ganancia) \ ; \ $-3$ (tercer subterráneo)",
          oa_guia=r"Resolver adiciones y sustracciones de números enteros representándolas en la recta numérica y con fichas, y dando significado a los signos según el contexto.")

f.sub("Los números enteros en contexto",
      r"Los signos $+$ y $-$ indican \textbf{sentidos opuestos} respecto de un punto de referencia, que se representa con el $0$: sobre o bajo cero, sobre o bajo el nivel del mar, ganancia o pérdida, subir o bajar, después o antes de Cristo.",
      extra=r"""\begin{center}\renewcommand{\arraystretch}{1.25}\begin{tabular}{|l|c|c|}\hline \textbf{Situación} & \textbf{Referencia ($0$)} & \textbf{Entero}\\\hline
$5\,^\circ$C bajo cero & $0\,^\circ$C & $-5$\\ Ganancia de $\$\,3{.}000$ & sin ganar ni perder & $+3{.}000$\\ Segundo subterráneo & primer piso (calle) & $-2$\\
$200$ m sobre el nivel del mar & nivel del mar & $+200$\\\hline\end{tabular}\end{center}""",
      ejemplos=[r"Un buzo a $15$ m de profundidad: \ \ro{$-15$}.",
                r"Un depósito de $\$\,8{.}000$ es $+8{.}000$; un cargo de $\$\,2{.}500$ es \ro{$-2{.}500$}.",
                r"Subir $4$ pisos y luego bajar $4$ pisos: $(+4)+(-4)=\ro{0}$, no hay cambio de posición."],
      instr="Representar cada situación con un número entero.",
      ejercicios=[r"$8\,^\circ$C bajo cero", r"Una ganancia de $\$\,12{.}000$", r"El año $300$ a.\,C.", r"Una cima a $2{.}500$ m de altura",
                  r"Un submarino a $90$ m de profundidad", r"Retroceder $6$ casillas", r"Una deuda de $\$\,4{.}500$", r"Ni subir ni bajar"])

f.sub("Números enteros en la recta numérica",
      r"Los enteros negativos se ubican a la izquierda del cero y los positivos a la derecha. Un número es \textbf{mayor} que otro si está más a la derecha.",
      extra=RECTA,
      recuadro=("Orden:", r"a<b\quad\Longleftrightarrow\quad a\text{ está a la izquierda de }b"),
      ejemplos=[r"$-4<2$, porque $-4$ está a la izquierda de $2$.",
                r"$-7<-3$: \ entre dos negativos es mayor el que está \textbf{más cerca del cero}.",
                r"Ordenar de menor a mayor $3,\ -8,\ 0,\ -1$: \ \ro{$-8<-1<0<3$}"],
      instr=r"Completar con $<$, $>$ o $=$. En los dos últimos, ordenar.",
      ejercicios=[r"$-4\ \square\ 2$", r"$-7\ \square\ -3$", r"$0\ \square\ -5$", r"$-10\ \square\ -12$", r"$-999\ \square\ -1000$", r"$|-3|\ \square\ |-5|$", r"$-|9|\ \square\ -|8|$", r"$-(-5)\ \square\ |-5|$",
                  r"De menor a mayor: $5,\ -2,\ -9,\ 0,\ 7$", r"De mayor a menor: $-15,\ 7,\ -2,\ 0,\ -20$"])

f.sub("Opuesto y valor absoluto",
      r"El \textbf{opuesto} de un número está a la misma distancia del cero, pero al otro lado. El \textbf{valor absoluto} es la distancia de un número al cero, por eso nunca es negativo.",
      formula=r"\text{opuesto de }a=-a\qquad\qquad |a|=\text{distancia de }a\text{ al }0",
      ejemplos=[r"El opuesto de $8$ es $-8$; el opuesto de $-13$ es $\ro{13}$.",
                r"$|-9|=\ro{9}$ \quad $|14|=\ro{14}$ \quad $|0|=\ro{0}$"],
      instr="Escribir el opuesto y el valor absoluto de cada número.",
      ejercicios=[r"$-6$", r"$25$", r"$-1$", r"$0$", r"$-100$", r"$37$", r"$-(-4)$", r"$-12+5$", r"$|-10|$"], cols=3)

f.sub("Distancia entre dos enteros",
      r"La \textbf{distancia} entre dos enteros es la cantidad de unidades que los separan en la recta numérica. Se calcula restando el menor al mayor (o con el valor absoluto de la diferencia), y nunca es negativa.",
      formula=r"d(a,b)=|a-b|",
      ejemplos=[r"Entre $-4$ y $3$: \ $3-(-4)=3+4=\ro{7}$ unidades.",
                r"Entre $-9$ y $-2$: \ $-2-(-9)=-2+9=\ro{7}$ unidades.",
                r"Los enteros que están a $5$ unidades de $-1$ son $-1+5=\ro{4}$ y $-1-5=\ro{-6}$."],
      instr="Calcular la distancia entre los números o encontrar los números pedidos.",
      ejercicios=[r"$-6$ y $2$", r"$-10$ y $-3$", r"$0$ y $-15$", r"$7$ y $-7$", r"$-25$ y $-40$", r"$12$ y $30$",
                  r"Enteros a distancia $4$ de $-2$", r"Enteros a distancia $10$ de $3$"])

f.sub("Adición de números enteros",
      r"Podemos sumar con \textbf{fichas}: \fp\ vale $+1$ y \fn\ vale $-1$. Un par \fp\fn\ es un \textbf{par nulo} y vale $0$.",
      recuadro=("Regla de la adición:",
                r"\text{Igual signo: se suman los valores absolutos y se conserva el signo.}\\"
                r"\text{Distinto signo: se restan los valores absolutos y se conserva}\\"
                r"\text{el signo del número de mayor valor absoluto.}"),
      ejemplos=[r"$(-3)+5$: \ \fn\fn\fn\ \fp\fp\fp\fp\fp. Se forman $3$ pares nulos y quedan \fp\fp: \ \ro{$2$}.",
                r"$(-7)+(-5)$: igual signo, $7+5=12$, signo negativo: \ \ro{$-12$}.",
                r"$15+(-22)$: distinto signo, $22-15=7$, gana el negativo: \ \ro{$-7$}."],
      instr="Calcular.",
      ejercicios=[z(-12) + z(-9), z(8) + z(-3), z(-14) + 6, z(-9) + 9, z(27) + z(-30), z(-6) + z(-4) + 10,
                  z(-11) + 7 + z(-3), z(-100) + 45, z(-15) + 20 + z(-5) + z(-7), r"$(-6)+\square=-10$", r"$13+\square=-4$", r"\fp\fp\fp\fp\fp\ \fn\fn\fn\ representa:"])

f.sub("Adición en la recta numérica",
      r"Para sumar en la recta se parte del \textbf{primer sumando}. Si el segundo sumando es positivo se avanza hacia la derecha; si es negativo, hacia la izquierda.",
      extra=RECTA_SUMA,
      ejemplos=[r"$3+(-7)$: desde $3$ se avanzan $7$ unidades a la izquierda: \ \ro{$-4$}.",
                r"$(-1)+(-4)$: desde $-1$ se avanzan $4$ unidades a la izquierda: \ \ro{$-5$}.",
                r"$(-6)+6$: desde $-6$ se avanzan $6$ unidades a la derecha y se llega al \ro{$0$} (son opuestos)."],
      instr="Representar en la recta numérica y calcular.",
      ejercicios=[z(-3) + 6, F(4) + z(-9), z(-2) + z(-5), z(-6) + 6, F(5) + z(-5) + z(-3), z(-4) + 7 + z(-2), F(0) + z(-8), z(-7) + 10])

f.sub("Propiedades de la adición",
      r"Las propiedades permiten \textbf{reordenar y agrupar} los sumandos para calcular de forma más simple.",
      recuadro=("Propiedades:", r"\text{Conmutativa: }a+b=b+a\qquad\text{Asociativa: }(a+b)+c=a+(b+c)\\"
                                r"\text{Elemento neutro: }a+0=a\qquad\text{Inverso aditivo: }a+(-a)=0"),
      ejemplos=[r"$(-8)+15+8=\az{[(-8)+8]}+15=\az{0}+15=\ro{15}$",
                r"$(-13)+27+(-7)+3=\az{[(-13)+(-7)]}+\az{[27+3]}=(-20)+30=\ro{10}$"],
      instr="Calcular agrupando convenientemente o completar.",
      ejercicios=[z(-25) + 17 + z(-75), z(-9) + 14 + 9 + z(-14), F(38) + z(-19) + z(-38), z(-12) + z(-8) + z(-30) + 50,
                  r"$(-7)+\square=0$", r"$\square+(-15)=-15$", r"¿Qué propiedad muestra $(-3)+5=5+(-3)$?", r"¿Qué propiedad muestra $[(-2)+6]+(-4)=(-2)+[6+(-4)]$?"])

f.sub("Sustracción de números enteros",
      r"Restar un número es lo mismo que \textbf{sumar su opuesto}. Así, toda sustracción se transforma en una adición.",
      formula=r"a-b=a+(-b)\qquad\qquad a-(-b)=a+b",
      ejemplos=[r"$5-8=5+(-8)=\ro{-3}$",
                r"$(-7)-(-3)=(-7)+3=\ro{-4}$",
                r"$9-(-5)=9+5=\ro{14}$"],
      instr="Transformar en adición y calcular.",
      ejercicios=[z(-4) - 6, z(-12) - z(-12), 0 - z(-15), z(-20) - 15, z(-3) - z(-10), z(-25) - z(-8), F(6) - 11 - z(-4), 14 - z(-14), r"Resta $-8$ de $-3$", r"¿Qué número restado a $4$ da $-6$?"])

f.sub("La sustracción como variación o diferencia",
      r"Para saber cuánto cambió una cantidad se calcula \textbf{valor final menos valor inicial}. Si la variación es positiva hubo un aumento; si es negativa, una disminución.",
      formula=r"\text{variación}=\text{valor final}-\text{valor inicial}",
      ejemplos=[r"De $-5\,^\circ$C a $7\,^\circ$C: \ $7-(-5)=12$. La temperatura \ro{subió $12\,^\circ$C}.",
                r"De $4\,^\circ$C a $-9\,^\circ$C: \ $-9-4=-13$. La temperatura \ro{bajó $13\,^\circ$C}.",
                r"Del piso $-2$ al piso $6$: \ $6-(-2)=8$. Subió \ro{$8$ pisos}."],
      instr="Calcular la variación e indicar si es aumento o disminución.",
      ejercicios=[r"De $-3\,^\circ$C a $5\,^\circ$C", r"De $10\,^\circ$C a $-2\,^\circ$C", r"De $-15\,^\circ$C a $-4\,^\circ$C", r"De $-1\,^\circ$C a $-11\,^\circ$C",
                  r"Un saldo pasa de $-\$\,3{.}000$ a $\$\,8{.}000$", r"Del piso $7$ al piso $-3$", r"De $120$ m de altura a $30$ m de profundidad", r"De $-40$ puntos a $-65$ puntos"])

f.sub("Adición y sustracción de varios términos",
      r"Se transforman las sustracciones en adiciones, se \textbf{agrupan} los números positivos y los negativos, y al final se suman ambos grupos.",
      ejemplos=[r"$8-12+5-(-3)-9=8+(-12)+5+3+(-9)=\az{(8+5+3)}+\az{[(-12)+(-9)]}=16+(-21)=\ro{-5}$",
                r"$-7+4-10+13=\az{(4+13)}+\az{[(-7)+(-10)]}=17+(-17)=\ro{0}$"],
      instr="Calcular agrupando positivos y negativos.",
      ejercicios=[F(5) - 9 + 3 - 7 + 2, z(-6) + 10 - z(-3) - 12 + 1, F(-15) + 8 - 4 - z(-11), F(20) - 35 + 15 - z(-5) - 5,
                  F(-1) + 2 - 3 + 4 - 5 + 6, z(-50) - z(-20) + z(-30) - 40, F(-8) - 8 - z(-8) + 8, F(100) - 250 + 75 - z(-25)])

f.sub("Operaciones combinadas con paréntesis",
      r"Primero se resuelve lo que está dentro de los paréntesis (o corchetes) y luego las adiciones y sustracciones de izquierda a derecha. Un signo $-$ delante de un paréntesis cambia el signo de su resultado.",
      ejemplos=[r"$10-\az{(4-9)}=10-\az{(-5)}=10+5=\ro{15}$",
                r"$15-\az{[8-(-3)]}=15-\az{[8+3]}=15-11=\ro{4}$"],
      instr="Resolver paso a paso.",
      ejercicios=[z(-3) + 5 - z(-2) - 8, NEG(P(F(6) - 11)) + z(-3), z(-20) + C(5 - z(-10)), P(F(12) - 20) - P(F(-5) + 3),
                  7 - C(z(-2) + P(F(3) - 8)), 100 - z(-50) - 200, z(-18) + C(NEG(P(F(2) - 9)) - z(-4)), C(z(-5) + z(-5)) - C(z(-5) - z(-6)), z(-1) - z(-2) - z(-3) - z(-4)])

f.sub("Término desconocido en adiciones y sustracciones",
      r"Para encontrar un \textbf{sumando} desconocido se resta al resultado el sumando conocido. Para un \textbf{minuendo} desconocido se suma el sustraendo al resultado.",
      formula=r"\square+a=b\ \Rightarrow\ \square=b-a\qquad\qquad\square-a=b\ \Rightarrow\ \square=b+a",
      ejemplos=[r"$\square+(-8)=-3$: \ $\square=-3-(-8)=-3+8=\ro{5}$. \ Comprobación: $5+(-8)=-3$ \checkmark",
                r"$\square-6=-10$: \ $\square=-10+6=\ro{-4}$.",
                r"$-4-\square=7$: \ se resta $\square=-4-7=\ro{-11}$. \ Comprobación: $-4-(-11)=-4+11=7$ \checkmark"],
      instr="Encontrar el número que falta y comprobar.",
      ejercicios=[r"$\square+5=-2$", r"$\square+(-9)=4$", r"$(-12)+\square=-20$", r"$\square-7=-15$",
                  r"$\square-(-3)=1$", r"$10-\square=-6$", r"$-8-\square=-8$", r"$\square+(-25)=-25+10$"])

f.problemas(r"Un buzo está a $18$ m bajo el nivel del mar. Sube $7$ m y luego baja $12$ m. ¿A qué profundidad queda?",
            [r"Se pide la posición final del buzo.",
             r"Datos: parte en $-18$ m; sube $7$ m ($+7$); baja $12$ m ($-12$).",
             r"$-18+7-12=-11-12=-23$.",
             r"Bajó en total $12-7=5$ m más que su posición inicial: $-18-5=-23$ \checkmark. Queda a \ro{$23$ m de profundidad}."],
            [r"En Punta Arenas la temperatura a las 7:00 fue $-3\,^\circ$C y al mediodía $8\,^\circ$C. ¿Cuántos grados subió?",
             r"Camila tiene $\$\,15{.}000$ y paga una compra de $\$\,22{.}000$ con la línea de crédito. ¿Cuál es su saldo?",
             r"Un ascensor está en el piso $3$. Baja $5$ pisos, sube $2$ y luego baja $4$. ¿En qué piso queda?",
             r"El Ojos del Salado mide $6.893$ m y la fosa de Atacama alcanza $-8.065$ m. ¿Cuál es la diferencia de altura?",
             r"Arquímedes nació el año $287$ a.\,C. y murió el $212$ a.\,C. ¿Cuántos años vivió?"])
f.guardar("ficha_7b_enteros")

# =========================================================== 7° divisibilidad
TABLA_MCD = r"""\begin{center}\begin{tabular}{cc|c}$12$ & $18$ & $\boxed{2}$\\$6$ & $9$ & $2$\\$3$ & $9$ & $\boxed{3}$\\$1$ & $3$ & $3$\\$1$ & $1$ & \\\end{tabular}\qquad
\begin{minipage}{0.5\linewidth}m.c.m. $=2\cdot2\cdot3\cdot3=\ro{36}$ \ (todos los primos usados)\\[4pt] MCD $=2\cdot3=\ro{6}$ \ (solo los encerrados, que dividieron a ambos)\end{minipage}\end{center}"""

ARBOL = r"""\begin{center}\begin{tikzpicture}[level distance=0.9cm,sibling distance=1.3cm,every node/.style={font=\small}]
\node {$72$} child {node[mprojo] {$2$}} child {node {$36$} child {node[mprojo] {$2$}} child {node {$18$} child {node[mprojo] {$2$}} child {node {$9$} child {node[mprojo] {$3$}} child {node[mprojo] {$3$}}}}};
\end{tikzpicture}\qquad\raisebox{1.5cm}{$72=\ro{2^3\cdot3^2}$}\end{center}"""

f = Ficha(r"$7^\circ$ Básico", "Divisibilidad, MCD y m.c.m.", "1",
          r"Demostrar que comprenden los factores y múltiplos:\begin{itemize}"
          r"\item determinando los múltiplos y los factores de números naturales;"
          r"\item identificando números primos y compuestos;"
          r"\item resolviendo problemas que involucran múltiplos.\end{itemize}",
          r"$6^\circ$ básico · nivelación para $7^\circ$",
          ["Determinan múltiplos y divisores de números naturales.",
           "Aplican los criterios de divisibilidad por 2, 3, 4, 5, 6, 8, 9 y 10.",
           "Clasifican números en primos y compuestos, y los descomponen en factores primos.",
           "Calculan el MCD y el m.c.m. mediante tabla.",
           "Calculan el MCD y el m.c.m. por descomposición en factores primos y reconocen números primos entre sí.",
           "Deciden si un problema requiere MCD o m.c.m. y lo resuelven."],
          r"Un número $a$ es \textbf{divisible} por $b$ si al dividir $a$ por $b$ el resto es cero. Entonces $b$ es \textbf{divisor} de $a$ y $a$ es \textbf{múltiplo} de $b$.",
          r"$24$ es divisible por $6$ porque $24:6=4$ con resto $0$.",
          oa_guia=r"Calcular el MCD y el m.c.m. de números naturales mediante tabla y descomposición en primos, y usarlos para resolver problemas.")

f.sub("Múltiplos y divisores",
      r"Los \textbf{múltiplos} de un número se obtienen multiplicándolo por $1,2,3,\dots$ (son infinitos). Los \textbf{divisores} son los números que lo dividen exactamente (son finitos).",
      formula=r"a=b\cdot k\quad\Longrightarrow\quad a\text{ es múltiplo de }b\ \ \text{y}\ \ b\text{ es divisor de }a",
      ejemplos=[r"Múltiplos de $7$: \ $7,\ 14,\ 21,\ 28,\ 35,\ \dots$",
                r"Divisores de $18$: buscamos pares que multiplicados den $18$: $1\cdot18$, $2\cdot9$, $3\cdot6$. \ Divisores: \ro{$1,\ 2,\ 3,\ 6,\ 9,\ 18$}."],
      instr="Escribir lo que se pide.",
      ejercicios=[r"Seis primeros múltiplos de $9$", r"Seis primeros múltiplos de $12$", r"Seis primeros múltiplos de $15$", r"Divisores de $24$",
                  r"Divisores de $36$", r"Divisores de $45$", r"Divisores de $60$", r"Divisores de $100$", r"¿De cuántas maneras se reparten $36$ dulces en bolsas iguales?", r"¿Es $0$ múltiplo de $7$?"])

f.sub("Números pares e impares",
      r"Un número es \textbf{par} si es múltiplo de $2$ ($2k$) e \textbf{impar} si no lo es ($2k+1$). La paridad de una suma o de un producto se puede predecir sin calcular.",
      extra=r"""\begin{center}\renewcommand{\arraystretch}{1.25}\begin{tabular}{|c|c|c|}\hline & \textbf{Suma} & \textbf{Producto}\\\hline
par y par & par & par\\ par e impar & impar & par\\ impar e impar & par & impar\\\hline\end{tabular}\end{center}""",
      ejemplos=[r"$347+589$: impar $+$ impar, el resultado es \ro{par} ($936$).",
                r"$13\cdot15\cdot17$: todos impares, el producto es \ro{impar}.",
                r"La suma de tres números consecutivos $n+(n+1)+(n+2)=3n+3$ es siempre \ro{múltiplo de $3$}."],
      instr="Indicar si el resultado es par o impar, sin calcular.",
      ejercicios=[r"$245+378$", r"$129+457$", r"$36\cdot71$", r"$43\cdot87$", r"$1+2+3+\dots+10$", r"$99\cdot99+1$",
                  r"¿La suma de dos impares puede ser impar?", r"Si $n$ es impar, ¿$n^2+n$ es par o impar?"])

f.sub("Criterios de divisibilidad",
      "Permiten saber si un número es divisible por otro sin hacer la división.",
      extra=r"""\begin{center}\renewcommand{\arraystretch}{1.3}\begin{tabular}{|c|l|}\hline \textbf{Por} & \textbf{Criterio}\\\hline
$2$ & termina en cifra par ($0,2,4,6,8$)\\ $3$ & la suma de sus cifras es múltiplo de $3$\\ $5$ & termina en $0$ o $5$\\
$9$ & la suma de sus cifras es múltiplo de $9$\\ $10$ & termina en $0$\\\hline\end{tabular}\end{center}""",
      ejemplos=[r"$360$: termina en $0$ (divisible por $2$, $5$ y $10$) y $3+6+0=9$ (divisible por $3$ y $9$)."],
      instr="Indicar si cada número es divisible por $2$, $3$, $5$, $9$ y $10$.",
      ejercicios=[r"$1.245$", r"$2.718$", r"$4.050$", r"$936$", r"$7.290$", r"$5.555$", r"¿Qué dígitos pueden ir en $4\square5$ para que sea divisible por $3$?", r"Dígito $b$ para que $5b38$ sea divisible por $9$"])

f.sub("Criterios de divisibilidad por 4, 6 y 8",
      r"Estos criterios completan la tabla anterior y se usan mucho para simplificar y para descomponer en factores.",
      extra=r"""\begin{center}\renewcommand{\arraystretch}{1.3}\begin{tabular}{|c|l|}\hline \textbf{Por} & \textbf{Criterio}\\\hline
$4$ & sus dos últimas cifras forman un múltiplo de $4$ (o son $00$)\\ $6$ & es divisible por $2$ y por $3$ a la vez\\
$8$ & sus tres últimas cifras forman un múltiplo de $8$ (o son $000$)\\\hline\end{tabular}\end{center}""",
      ejemplos=[r"$5{.}316$: $16$ es múltiplo de $4$, luego \ro{es divisible por $4$}.",
                r"$2{.}754$: es par y $2+7+5+4=18$ es múltiplo de $3$, luego \ro{es divisible por $6$}.",
                r"$13{.}120$: $120=8\cdot15$, luego \ro{es divisible por $8$}."],
      instr="Indicar si cada número es divisible por $4$, por $6$ y por $8$.",
      ejercicios=[r"$1{.}324$", r"$2{.}418$", r"$7{.}000$", r"$9{.}816$", r"$3{.}330$", r"$4{.}444$",
                  r"Menor cifra para que $57\square$ sea divisible por $4$", r"¿Todo número divisible por $8$ es divisible por $4$? ¿Y al revés?"])

f.sub("Números primos y descomposición en factores primos",
      r"Un número \textbf{primo} tiene exactamente dos divisores: $1$ y él mismo. Un número \textbf{compuesto} tiene más de dos. El $1$ no es primo ni compuesto. Todo número compuesto se puede escribir como producto de primos usando un \textbf{árbol de factores}.",
      extra=ARBOL,
      ejemplos=[r"$13$ es primo (divisores $1$ y $13$); $21$ es compuesto ($21=3\cdot7$).",
                r"$84=2\cdot42=2\cdot2\cdot21=\ro{2^2\cdot3\cdot7}$"],
      instr="Descomponer en factores primos.",
      ejercicios=[r"$48$", r"$90$", r"$150$", r"$360$", r"$196$", r"$1.001$", r"Clasifica: $29,\ 51,\ 57,\ 61,\ 91$", r"Primos menores que $50$", r"¿Es $1$ primo? Justifica."])

f.sub("La criba de Eratóstenes",
      r"Es un método para encontrar todos los primos hasta un número: se tacha el $1$; se encierra el $2$ y se tachan sus múltiplos; se encierra el siguiente número no tachado ($3$) y se tachan sus múltiplos, y así sucesivamente. Los números encerrados son los primos.",
      ejemplos=[r"Primos menores que $30$: \ \ro{$2,\ 3,\ 5,\ 7,\ 11,\ 13,\ 17,\ 19,\ 23,\ 29$}.",
                r"Para encontrar los primos hasta $100$ basta tachar los múltiplos de $2$, $3$, $5$ y $7$, porque $11\cdot11=121>100$."],
      instr="Responder usando la criba.",
      ejercicios=[r"Primos entre $30$ y $60$", r"Primos entre $60$ y $100$", r"¿Cuántos primos hay menores que $100$?", r"¿Es primo $91$?",
                  r"¿Es primo $97$?", r"Dos primos que sumen $40$", r"Primos gemelos (diferencia $2$) menores que $50$", r"¿Por qué el $2$ es el único primo par?"])

f.sub("Divisores comunes y múltiplos comunes",
      r"Los \textbf{divisores comunes} de dos números son los que dividen a ambos; el mayor de ellos es el MCD. Los \textbf{múltiplos comunes} son los que son múltiplos de ambos; el menor (distinto de $0$) es el m.c.m.",
      ejemplos=[r"Divisores de $12$: $1,2,3,4,6,12$. \ Divisores de $18$: $1,2,3,6,9,18$. \ Comunes: $1,2,3,6$. \ \ro{$\mathrm{MCD}=6$}.",
                r"Múltiplos de $4$: $4,8,12,16,20,24,\dots$ \ Múltiplos de $6$: $6,12,18,24,\dots$\newline Comunes: $12,24,\dots$ \ \ro{$\mathrm{m.c.m.}=12$}."],
      instr="Listar los divisores comunes y los primeros múltiplos comunes; indicar el MCD y el m.c.m.",
      ejercicios=[r"$8$ y $20$", r"$9$ y $15$", r"$10$ y $25$", r"$16$ y $24$", r"$6$ y $7$", r"$5$ y $15$", r"$18$ y $27$", r"$4$, $6$ y $10$"])

f.sub("MCD y m.c.m. mediante tabla",
      r"Se dividen los números por primos hasta llegar a $1$. El \textbf{m.c.m.} (mínimo común múltiplo) es el producto de todos los primos usados. El \textbf{MCD} (máximo común divisor) es el producto de los primos que dividieron a \textbf{todos} los números a la vez (los encerramos).",
      extra=TABLA_MCD,
      formula=r"\mathrm{MCD}(a,b)\cdot\mathrm{m.c.m.}(a,b)=a\cdot b",
      instr="Calcular el MCD y el m.c.m. usando una tabla.",
      ejercicios=[r"$8$ y $12$", r"$15$ y $20$", r"$24$ y $36$", r"$30$ y $45$", r"$14$ y $21$", r"$36$ y $48$", r"$6$, $8$ y $12$", r"$12$, $18$ y $30$", r"$10$, $15$ y $25$", r"$9$ y $16$"])

f.sub("MCD y m.c.m. con descomposición en factores primos",
      r"Se descompone cada número en factores primos. El \textbf{MCD} es el producto de los factores primos \textbf{comunes}, con el \textbf{menor} exponente. El \textbf{m.c.m.} es el producto de \textbf{todos} los factores primos, con el \textbf{mayor} exponente.",
      ejemplos=[r"$72=2^3\cdot3^2$ \ y \ $60=2^2\cdot3\cdot5$. \ $\mathrm{MCD}=2^2\cdot3=\ro{12}$; \ $\mathrm{m.c.m.}=2^3\cdot3^2\cdot5=\ro{360}$.",
                r"Comprobación: $12\cdot360=4{.}320=72\cdot60$ \checkmark"],
      instr="Calcular el MCD y el m.c.m. por descomposición en primos.",
      ejercicios=[r"$24$ y $90$", r"$48$ y $180$", r"$50$ y $75$", r"$84$ y $126$", r"$2^3\cdot5$ y $2\cdot3\cdot5^2$", r"$2^2\cdot3^3$ y $2^4\cdot3$",
                  r"$12$, $40$ y $90$", r"$100$ y $150$"])

f.sub("Números primos entre sí",
      r"Dos números son \textbf{primos entre sí} (o coprimos) si su único divisor común es el $1$, es decir, si su MCD es $1$. No es necesario que sean primos. En ese caso su m.c.m. es su producto.",
      ejemplos=[r"$8$ y $15$ son primos entre sí ($8=2^3$, $15=3\cdot5$): \ $\mathrm{m.c.m.}=8\cdot15=\ro{120}$.",
                r"$14$ y $21$ \textbf{no} lo son: ambos son divisibles por $7$."],
      instr="Indicar si son primos entre sí y calcular su m.c.m.",
      ejercicios=[r"$9$ y $16$", r"$12$ y $35$", r"$15$ y $25$", r"$7$ y $49$", r"$11$ y $13$", r"$20$ y $21$",
                  r"¿Dos números consecutivos son siempre primos entre sí?", r"¿Dos números pares pueden ser primos entre sí?"])

f.sub("¿MCD o m.c.m.?",
      r"Antes de calcular hay que decidir qué se busca. Si se trata de \textbf{repartir o dividir} en partes iguales lo más grandes posible, se usa el \textbf{MCD}. Si se busca cuándo \textbf{vuelven a coincidir} sucesos que se repiten, o la menor cantidad que se puede agrupar de varias formas, se usa el \textbf{m.c.m.}",
      ejemplos=[r"``Bolsas iguales con $24$ manzanas y $36$ peras, la mayor cantidad posible'': se reparte, \ro{MCD}.",
                r"``Dos alarmas suenan cada $15$ y cada $20$ minutos; ¿cuándo coinciden?'': se repite, \ro{m.c.m.}"],
      instr="Indicar si se usa MCD o m.c.m. y resolver.",
      ejercicios=[r"Trozos iguales y lo más largos posible de cuerdas de $20$ m y $30$ m.",
                  r"Dos luces parpadean cada $6$ s y cada $9$ s. ¿Cada cuánto parpadean juntas?",
                  r"Menor cantidad de alumnos que se pueden ordenar en filas de $4$, de $5$ o de $6$.",
                  r"Grupos iguales, los más numerosos posibles, con $18$ niñas y $24$ niños.",
                  r"Un cometa pasa cada $12$ años y otro cada $30$. ¿Cada cuánto coinciden?",
                  r"Lado mayor de baldosas cuadradas para un piso de $240$ cm por $180$ cm."], cols=1)

f.problemas(r"Dos buses salen juntos del terminal a las 8:00. Uno sale cada $12$ minutos y el otro cada $18$. ¿A qué hora vuelven a salir juntos?",
            [r"Se pide la próxima hora en que coinciden.",
             r"Datos: salen cada $12$ y cada $18$ minutos.",
             r"Coinciden en un múltiplo común; el primero es el m.c.m.: $\mathrm{m.c.m.}(12,18)=36$ minutos.",
             r"$36$ es múltiplo de $12$ ($3$ viajes) y de $18$ ($2$ viajes) \checkmark. Salen juntos a las \ro{8:36}."],
            [r"Se tienen cintas de $24$ cm y $36$ cm. Se cortan en trozos iguales, lo más largos posible, sin que sobre. ¿Cuánto mide cada trozo?",
             r"Un faro enciende una luz roja cada $8$ s y una verde cada $10$ s. Si se encienden juntas, ¿cuándo vuelven a coincidir?",
             r"Se arman paquetes iguales con $48$ lápices y $60$ gomas, la mayor cantidad posible y sin que sobre. ¿Cuántos paquetes y qué lleva cada uno?",
             r"Un patio de $30$ m por $42$ m se cubre con baldosas cuadradas iguales lo más grandes posible. ¿Cuánto mide su lado?"])
f.guardar("ficha_7b_divisibilidad")

# =========================================================== 8° enteros
f = Ficha(r"$8^\circ$ Básico", r"Números Enteros ($\mathbb{Z}$): multiplicación y división", "1",
          r"Mostrar que comprenden la multiplicación y la división de números enteros:\begin{itemize}"
          r"\item representándolas de manera concreta, pictórica y simbólica;"
          r"\item aplicando procedimientos usados en la multiplicación y la división de números naturales;"
          r"\item aplicando la regla de los signos de la operación;"
          r"\item resolviendo problemas rutinarios y no rutinarios.\end{itemize}", r"$8^\circ$ básico",
          ["Representan multiplicaciones y divisiones de enteros con fichas, recta numérica y patrones.",
           "Aplican la regla de los signos en multiplicaciones y divisiones.",
           "Reconocen las propiedades conmutativa, asociativa y distributiva.",
           "Resuelven operaciones combinadas respetando la prioridad de las operaciones.",
           "Calculan promedios y completan secuencias con números enteros.",
           "Resuelven problemas rutinarios y no rutinarios con enteros."],
          r"Multiplicar dos enteros es una \textbf{adición iterada}: $3\cdot(-4)=(-4)+(-4)+(-4)$. Dividir es la operación inversa: $a:b=c$ si y solo si $b\cdot c=a$, con $b\neq0$.",
          r"$3\cdot(-4)=-12$ \ ; \ $(-12):3=-4$, porque $3\cdot(-4)=-12$.",
          oa_guia=r"Multiplicar y dividir números enteros aplicando la regla de los signos, explicándola con fichas y patrones, en la resolución de problemas.")

f.sub("Multiplicación de números enteros",
      r"Con fichas, $3\cdot(-4)$ son $3$ grupos de $4$ fichas \fn. El signo del resultado se obtiene con la \textbf{regla de los signos}.",
      extra=r"\begin{center}\fbox{\fn\fn\fn\fn}\quad\fbox{\fn\fn\fn\fn}\quad\fbox{\fn\fn\fn\fn}\qquad$\Rightarrow\quad3\cdot(-4)=\ro{-12}$\end{center}",
      recuadro=("Regla de los signos:", r"(+)\cdot(+)=+\qquad(-)\cdot(-)=+\qquad(+)\cdot(-)=-\qquad(-)\cdot(+)=-"),
      ejemplos=[r"$(-8)\cdot(-3)=\ro{24}$ \ (igual signo: positivo)",
                r"$12\cdot(-5)=\ro{-60}$ \ (distinto signo: negativo)",
                r"$(-2)\cdot(-3)\cdot(-5)=6\cdot(-5)=\ro{-30}$ \ (tres factores negativos: negativo)"],
      instr="Calcular.",
      ejercicios=[z(-4) * 5, z(6) * z(-7), z(-9) * z(-9), z(-15) * 4, z(-25) * z(-4), z(4) * z(-2) * z(-6),
                  z(-3) * 5 * z(-2) * z(-1), z(-10) * z(-10) * z(-10), z(-1) * z(-1) * z(-1) * z(-1), r"$(-7)\cdot\square=28$", r"$8\cdot\square=-72$"])

f.sub("¿Por qué negativo por negativo da positivo?",
      r"Observemos un \textbf{patrón}: cada vez que el primer factor baja en $1$, el producto aumenta en $2$.",
      extra=r"\[3\cdot(-2)=-6,\quad 2\cdot(-2)=-4,\quad 1\cdot(-2)=-2,\quad 0\cdot(-2)=0,\quad (-1)\cdot(-2)=\ro{2},\quad(-2)\cdot(-2)=\ro{4}\]",
      instr="Completar el patrón.",
      ejercicios=[r"$(-4)\cdot3=-12,\ (-4)\cdot2=-8,\ (-4)\cdot1=\square,\ (-4)\cdot0=\square,\ (-4)\cdot(-1)=\square$",
                  r"$5\cdot(-3)=-15,\ 4\cdot(-3)=\square,\ \dots,\ (-2)\cdot(-3)=\square$"], cols=1)

f.sub("Multiplicación por $0$, por $1$ y por $-1$",
      r"Tres multiplicaciones especiales: por $0$ el resultado es siempre $0$; por $1$ el número no cambia (elemento neutro); por $-1$ se obtiene el \textbf{opuesto} del número.",
      formula=r"a\cdot0=0\qquad\qquad a\cdot1=a\qquad\qquad a\cdot(-1)=-a",
      ejemplos=[r"$(-357)\cdot0=\ro{0}$ \ y \ $0\cdot(-8)=\ro{0}$",
                r"$(-1)\cdot(-23)=\ro{23}$: el opuesto de $-23$.",
                r"$-(-(-6))=(-1)\cdot(-1)\cdot(-1)\cdot6=\ro{-6}$"],
      instr="Calcular.",
      ejercicios=[z(-45) * 0, z(-1) * 19, z(-1) * z(-19), z(-72) * 1, F(0) * z(-1), z(-1) * z(-1) * z(-5), r"$-(-(-(-2)))$", r"$(-1)\cdot\square=40$"])

f.sub("Signo de un producto de varios factores",
      r"Para conocer el signo de un producto basta \textbf{contar los factores negativos}: si la cantidad es par el producto es positivo; si es impar, negativo. Si algún factor es $0$, el producto es $0$.",
      ejemplos=[r"$(-2)\cdot3\cdot(-1)\cdot(-5)$: tres factores negativos (impar), $2\cdot3\cdot1\cdot5=30$: \ \ro{$-30$}.",
                r"$(-1)\cdot(-1)\cdot\ldots\cdot(-1)$ con $20$ factores: cantidad par: \ \ro{$1$}.",
                r"$(-4)\cdot7\cdot0\cdot(-9)=\ro{0}$, porque hay un factor $0$."],
      instr="Indicar el signo del resultado sin calcular; luego calcular.",
      ejercicios=[z(-2) * z(-2) * z(-2), z(-3) * 4 * z(-5), z(-1) * 2 * z(-3) * 4 * z(-5), z(-6) * z(-5) * z(-4) * z(-3),
                  z(-7) * 0 * z(-8), z(-10) * z(-10) * z(-10) * z(-10), r"Producto de $15$ factores iguales a $-1$", r"Producto de $8$ factores iguales a $-2$"])

f.sub("División de números enteros",
      r"La división cumple la misma regla de los signos que la multiplicación, porque es su operación inversa. \textbf{No se puede dividir por cero}.",
      formula=r"a:b=c\quad\Longleftrightarrow\quad b\cdot c=a,\qquad b\neq0",
      ejemplos=[r"$(-48):(-8)=\ro{6}$, porque $(-8)\cdot6=-48$.",
                r"$35:(-7)=\ro{-5}$, porque $(-7)\cdot(-5)=35$."],
      instr="Calcular.",
      ejercicios=[z(-24) / 6, z(-81) / 9, z(100) / z(-25), z(-144) / 12, z(-90) / z(-15), z(-120) / z(-10),
                  r"$\square:(-4)=7$", r"$(-36):\square=9$", z(-63) / z(-1), z(72) / z(-8), r"¿Por qué no existe $(-8):0$?"])

f.sub("Relación entre multiplicación y división",
      r"Cada multiplicación da origen a dos divisiones, y viceversa. Esta relación permite \textbf{comprobar} una división y encontrar \textbf{factores desconocidos}.",
      formula=r"a\cdot b=c\quad\Longleftrightarrow\quad c:a=b\quad\text{y}\quad c:b=a\qquad(a,b\neq0)",
      ejemplos=[r"$(-6)\cdot4=-24$, \ luego $(-24):(-6)=4$ \ y \ $(-24):4=-6$.",
                r"$(-9)\cdot\square=54$: \ $\square=54:(-9)=\ro{-6}$.",
                r"$\square:(-3)=-12$: \ $\square=(-12)\cdot(-3)=\ro{36}$."],
      instr="Escribir las dos divisiones asociadas o encontrar el número que falta.",
      ejercicios=[r"$(-7)\cdot8=-56$", r"$(-5)\cdot(-11)=55$", r"$(-4)\cdot\square=-48$", r"$\square\cdot(-6)=42$",
                  r"$\square:(-5)=9$", r"$(-90):\square=-15$", r"$\square:7=-13$", r"$(-121):\square=11$"])

f.sub("Propiedades de la multiplicación",
      r"Las propiedades permiten calcular de forma más simple.",
      recuadro=("Propiedades:", r"\text{Conmutativa: }a\cdot b=b\cdot a\qquad\text{Asociativa: }(a\cdot b)\cdot c=a\cdot(b\cdot c)\\"
                                r"\text{Distributiva: }a\cdot(b+c)=a\cdot b+a\cdot c"),
      ejemplos=[r"$(-5)\cdot102=(-5)\cdot100+(-5)\cdot2=-500-10=\ro{-510}$",
                r"$(-4)\cdot(-8)\cdot(-25)=\az{[(-4)\cdot(-25)]}\cdot(-8)=\az{100}\cdot(-8)=\ro{-800}$"],
      instr="Calcular usando la propiedad más conveniente.",
      ejercicios=[r"$(-3)\cdot[4+(-7)]$ de dos formas", r"$(-6)\cdot99$", r"$25\cdot(-7)\cdot4$", r"$(-2)\cdot(-13)\cdot(-50)$",
                  r"$(-8)\cdot101$", r"$(-12)\cdot7+(-12)\cdot3$", r"$(-5)\cdot(-17)\cdot(-20)$", r"$15\cdot(-9)-15\cdot(-19)$"])

f.sub("Múltiplos y divisores en los enteros",
      r"En $\mathbb{Z}$ un número tiene divisores positivos y negativos: si $d$ divide a $a$, también lo divide $-d$. Los múltiplos de un entero también pueden ser negativos.",
      ejemplos=[r"Divisores de $-12$: \ \ro{$\pm1,\ \pm2,\ \pm3,\ \pm4,\ \pm6,\ \pm12$}.",
                r"Múltiplos de $-5$: \ $\dots,\ -15,\ -10,\ -5,\ 0,\ 5,\ 10,\ 15,\ \dots$ \ (los mismos que de $5$).",
                r"$-36$ es múltiplo de $-4$, porque $(-4)\cdot9=-36$."],
      instr="Responder.",
      ejercicios=[r"Divisores enteros de $18$", r"Divisores enteros de $-20$", r"Cinco múltiplos negativos de $7$", r"¿Es $-45$ múltiplo de $-9$?",
                  r"¿Es $6$ divisor de $-50$?", r"¿Cuántos divisores enteros tiene $-7$?", r"Múltiplos de $-3$ entre $-20$ y $-10$", r"Pares de enteros cuyo producto es $-6$"])

f.sub("Operaciones combinadas",
      r"Se respeta la prioridad: paréntesis, luego multiplicaciones y divisiones (de izquierda a derecha) y al final adiciones y sustracciones.",
      ejemplos=[r"$20+\az{(-5)\cdot3}=20+\az{(-15)}=\ro{5}$",
                r"$\az{(-7+3)}\cdot(-5)=\az{(-4)}\cdot(-5)=\ro{20}$"],
      instr="Resolver respetando la prioridad.",
      ejercicios=[z(-3) * 4 + 10, z(-36) / z(-4) - 7, 5 * z(-6) - z(-8) * 2, z(-2) * C(3 - z(-5)),
                  10 - 4 * z(-3) + z(-20) / 5, z(-60) / C(z(-2) * z(-5)), z(-1) * z(-2) * z(-3) - z(-4) * 5, C(z(-8) + 2) / z(-3) - z(-2) * z(-7), z(-100) / z(-25) * z(-3) + z(-9) / z(-3)])

f.sub("El signo menos delante de un paréntesis",
      r"Un signo $-$ delante de un paréntesis equivale a multiplicar por $-1$: al eliminarlo, \textbf{cambia el signo de cada término} del interior. Un signo $+$ deja los términos igual.",
      formula=r"-(a+b)=-a-b\qquad\qquad-(a-b)=-a+b",
      ejemplos=[r"$-(7-12)=-7+12=\ro{5}$",
                r"$15-(-3+8-2)=15+3-8+2=\ro{12}$",
                r"$-2\cdot(4-9)=-8+18=\ro{10}$"],
      instr="Eliminar los paréntesis y calcular.",
      ejercicios=[NEG(P(F(-4) + 9)), F(10) - P(F(6) - 15), F(-3) - P(F(-5) - 2), NEG(P(F(-8) - 3 + 1)), F(-3) * P(F(2) - 7), z(-4) * P(F(-1) - 5) - 6,
                  F(20) - C(F(5) - P(F(3) - 10)), NEG(P(F(-2) * 3)) - P(F(-4) * z(-5))])

f.sub("Promedio de números enteros",
      r"El \textbf{promedio} de varios enteros es la suma de todos ellos dividida por la cantidad de datos. Puede ser negativo, y si la división no es exacta puede no ser entero.",
      formula=r"\text{promedio}=\dfrac{a_1+a_2+\dots+a_n}{n}",
      ejemplos=[r"Temperaturas mínimas de $5$ días: $-3,\ 2,\ -6,\ -1,\ -2$. \ Suma $=-10$; \ promedio $=(-10):5=\ro{-2\,^\circ\mathrm{C}}$.",
                r"Si el promedio de $4$ números es $-5$, su suma es $4\cdot(-5)=\ro{-20}$."],
      instr="Calcular.",
      ejercicios=[r"Promedio de $-4,\ 6,\ -8,\ 2$", r"Promedio de $-10,\ -20,\ -30$", r"Promedio de $-7,\ 7,\ -7,\ 7,\ 0$", r"Promedio de $15,\ -9,\ -12,\ -6,\ 2$",
                  r"Suma de $6$ números cuyo promedio es $-3$", r"El promedio de $-5$, $3$ y $x$ es $-2$. ¿Cuánto vale $x$?",
                  r"Temperaturas: $-1,\ -4,\ 0,\ -3$. ¿Cuál fue el promedio?", r"¿Puede el promedio de enteros negativos ser positivo?"])

f.sub("Secuencias con números enteros",
      r"En una secuencia, cada término se obtiene del anterior con una regla: sumar o restar un entero, o multiplicar por un entero (por ejemplo por $-2$, que alterna los signos).",
      ejemplos=[r"$7,\ 4,\ 1,\ -2,\ -5,\ \dots$: \ se suma $-3$. Los dos siguientes: \ro{$-8,\ -11$}.",
                r"$1,\ -2,\ 4,\ -8,\ 16,\ \dots$: \ se multiplica por $-2$. El siguiente: \ro{$-32$}."],
      instr="Descubrir la regla y escribir los dos términos siguientes.",
      ejercicios=[r"$10,\ 6,\ 2,\ -2,\ \dots$", r"$-20,\ -15,\ -10,\ \dots$", r"$3,\ -6,\ 12,\ -24,\ \dots$", r"$-1,\ 3,\ -9,\ 27,\ \dots$",
                  r"$-50,\ -42,\ -34,\ \dots$", r"$64,\ -32,\ 16,\ \dots$", r"$5,\ -5,\ 5,\ -5,\ \dots$ \ (término $100$)", r"$-2,\ -4,\ -7,\ -11,\ \dots$"])

f.problemas(r"En una prueba cada respuesta correcta suma $4$ puntos y cada incorrecta resta $1$. Sofía tuvo $12$ correctas y $8$ incorrectas. ¿Cuántos puntos obtuvo?",
            [r"Se pide el puntaje total de Sofía.",
             r"Datos: correcta $+4$; incorrecta $-1$; $12$ correctas y $8$ incorrectas.",
             r"$12\cdot4+8\cdot(-1)=48-8=40$.",
             r"Si todas fueran correctas tendría $80$; cada incorrecta le quita $5$ respecto de eso: $80-8\cdot5=40$ \checkmark. Obtuvo \ro{$40$ puntos}."],
            [r"La temperatura baja $3\,^\circ$C cada hora durante $6$ horas. ¿Cuál es la variación total?",
             r"Una deuda de $\$\,36{.}000$ se reparte en partes iguales entre $4$ hermanos. ¿Qué entero representa la parte de cada uno?",
             r"Un ascensor parte del piso $8$ y baja $2$ pisos en cada parada. Después de $6$ paradas, ¿en qué piso está?",
             r"El producto de tres enteros consecutivos es $-24$. ¿Cuáles son?",
             r"Pienso un número, lo multiplico por $-3$, le sumo $5$ y obtengo $-16$. ¿Qué número pensé?"])
f.guardar("ficha_8b_enteros")
print("ok enteros")
