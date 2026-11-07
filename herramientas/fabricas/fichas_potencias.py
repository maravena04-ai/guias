"""Fichas ampliadas (v3) de la línea potencias: 7° base 10 · 8° base natural · 1°M base racional · 2°M exponente racional.
Cada ficha: 8 a 13 subtemas, 2 a 4 ejemplos resueltos y 8 a 10 ejercicios por subtema. Los recuadros
¡Importante!/Observación se agregan después con destacados.py."""
from fractions import Fraction as Q
from ficha import Ficha

CUADRADO_CUBO = r"""\begin{center}\begin{tikzpicture}[scale=0.45]
\foreach \i in {0,1,2} \foreach \j in {0,1,2} \draw[fill=mpazul!15] (\i,\j) rectangle +(1,1);
\node[below] at (1.5,-0.2) {$3^2=3\cdot3=9$};
\begin{scope}[xshift=7cm]
\foreach \x in {0,1,2} \foreach \y in {0,1,2} {\draw[fill=mprojo!12] (\x,\y) rectangle +(1,1);}
\foreach \x in {0,1,2} \draw[fill=mprojo!25] (\x,3)--(\x+0.6,3.6)--(\x+1.6,3.6)--(\x+1,3)--cycle;
\foreach \y in {0,1,2} \draw[fill=mprojo!35] (3,\y)--(3.6,\y+0.6)--(3.6,\y+1.6)--(3,\y+1)--cycle;
\node[below] at (1.8,-0.2) {$3^3=3\cdot3\cdot3=27$};
\end{scope}\end{tikzpicture}\end{center}"""

CUADRADOS_FILA = r"""\begin{center}\begin{tikzpicture}[scale=0.36]
\foreach \n/\x in {1/0,2/2.5,3/6,4/10.5,5/16} {\foreach \i in {1,...,\n} \foreach \j in {1,...,\n} \draw[fill=mpazul!15] (\x+\i-1,\j-1) rectangle +(1,1);
\pgfmathtruncatemacro{\a}{\n*\n} \node[below] at (\x+\n/2,-0.2) {\small $\n^2=\a$};}
\end{tikzpicture}\end{center}"""

BACTERIAS = r"""\begin{center}\begin{tikzpicture}[scale=0.55]
\foreach \h/\n in {0/1,1/2,2/4,3/8} {\node at (\h*4,-1.2) {\small hora $\h$: $2^{\h}=\n$};
\foreach \k in {1,...,\n} \fill[mpazul!60] (\h*4-1.4+0.35*\k,0) circle (0.13);}
\end{tikzpicture}\end{center}"""

ARBOL = r"""\begin{center}\begin{tikzpicture}[scale=0.5,every node/.style={circle,fill=mpazul!60,inner sep=1.6pt}]
\node (r) at (0,0) {};
\foreach \a in {-1,0,1} {\node (n\a) at (\a*4,-1.4) {}; \draw (r)--(n\a);
 \foreach \b in {-1,0,1} {\node (m\a\b) at (\a*4+\b*1.2,-2.8) {}; \draw (n\a)--(m\a\b);}}
\node[fill=none] at (8,0) {\small $3^0=1$}; \node[fill=none] at (8,-1.4) {\small $3^1=3$}; \node[fill=none] at (8,-2.8) {\small $3^2=9$};
\end{tikzpicture}\end{center}"""

VALOR_POSICIONAL = r"""\begin{center}\renewcommand{\arraystretch}{1.3}\begin{tabular}{|c|c|c|c|c|c|c|}\hline
CM & DM & UM & C & D & U \\\hline
$10^5$ & $10^4$ & $10^3$ & $10^2$ & $10^1$ & $10^0$\\\hline
$100{.}000$ & $10{.}000$ & $1{.}000$ & $100$ & $10$ & $1$\\\hline
\end{tabular}\end{center}"""
VALOR_POSICIONAL = VALOR_POSICIONAL.replace("{|c|c|c|c|c|c|c|}", "{|c|c|c|c|c|c|}")

PATRON_CERO = r"""\begin{center}\begin{tikzpicture}[x=1.55cm]
\foreach \e/\v [count=\k] in {4/10{.}000,3/1{.}000,2/100,1/10,0/1} {\node at (\k,0.6) {$10^{\e}$}; \node at (\k,0) {$\v$};}
\foreach \k in {1,2,3,4} \draw[->,mprojo] (\k+0.15,-0.35) to[bend right=40] node[below,font=\scriptsize]{$:10$} (\k+0.85,-0.35);
\end{tikzpicture}\end{center}"""

CRECIMIENTO = r"""\begin{center}\begin{tikzpicture}[scale=0.55]
\draw[->] (0,0)--(6.6,0) node[right]{\small $t$}; \draw[->] (0,0)--(0,6.4) node[above]{\small $N$};
\foreach \t in {0,...,6} \draw (\t,0.08)--(\t,-0.08) node[below,font=\scriptsize]{$\t$};
\draw[mpazul,thick,domain=0:6,samples=40] plot (\x,{0.1*2^\x}); \node[mpazul,font=\scriptsize] at (5.0,5.6) {$N=2^t$};
\draw[mprojo,thick,domain=0:6,samples=40] plot (\x,{5.6*0.5^\x}); \node[mprojo,font=\scriptsize] at (2.2,3.4) {$N=\left(\frac12\right)^t$};
\end{tikzpicture}\end{center}"""

RECTA_RAICES = r"""\begin{center}\begin{tikzpicture}[scale=1.9]
\draw[<->] (-0.2,0)--(4.4,0); \foreach \x in {0,1,2,3,4} \draw (\x,0.05)--(\x,-0.05) node[below]{$\x$};
\foreach \p/\l/\h in {1.414/{2^{\frac12}}/0.32,1.587/{4^{\frac13}}/0.62,2/{8^{\frac13}}/0.32,2.828/{8^{\frac12}}/0.32,3/{27^{\frac13}}/0.62,4/{16^{\frac12}}/0.32}
 {\fill[mpazul] (\p,0) circle (0.035); \draw[gray] (\p,0.04)--(\p,\h-0.08); \node[font=\small] at (\p,\h) {$\l$};}
\end{tikzpicture}\end{center}"""

# ======================================================================= 7° básico
f = Ficha(r"$7^\circ$ Básico", "Potencias de base 10", "5",
          r"Utilizar potencias de base 10 con exponente natural:\begin{itemize}\item usando los términos \textit{potencia}, \textit{base}, \textit{exponente}, \textit{elevado};"
          r"\item definiendo y usando el exponente $0$ en el sistema decimal;\item expresando números naturales en notación científica (sistema decimal);"
          r"\item resolviendo problemas, usando la notación científica.\end{itemize}", r"$7^\circ$ básico",
          ["Identifican la base, el exponente y el valor de una potencia, y la leen usando el término \\textit{elevado}.",
           "Explican con patrones por qué $10^0=1$ y usan el exponente $0$ en el sistema decimal.",
           "Relacionan el valor posicional con las potencias de base 10 y descomponen y componen números.",
           "Multiplican y dividen por potencias de 10 desplazando la coma.",
           "Multiplican y dividen potencias de base 10 contando ceros.",
           "Escriben números naturales en notación científica y en forma estándar, y los comparan.",
           "Resuelven problemas con cantidades muy grandes usando notación científica."],
          r"Una \textbf{potencia} es una multiplicación de factores iguales. En $10^n$, el $10$ es la \textbf{base} y $n$ es el \textbf{exponente}: indica cuántas veces se multiplica la base.",
          r"$10^4=10\cdot10\cdot10\cdot10=10{.}000$ \ (se lee ``diez elevado a cuatro'')",
          oa_guia=r"Utilizar potencias de base 10 con exponente natural para descomponer números, operar y escribir cantidades muy grandes en notación científica.")
f.sub("Términos de una potencia",
      r"En una potencia distinguimos la \textbf{base} (el factor que se repite), el \textbf{exponente} (cuántas veces se repite) y la \textbf{potencia} o valor (el resultado). Se lee ``base \textbf{elevado a} exponente''.",
      recuadro=("Recordemos que:", r"10^{3}=\underbrace{10\cdot10\cdot10}_{3\text{ factores}}=1{.}000\\\text{base}=10\qquad\text{exponente}=3\qquad\text{potencia}=1{.}000"),
      ejemplos=[r"En $10^5$: la base es \az{$10$}, el exponente es \ro{$5$}; se lee ``diez elevado a cinco'' y vale $100{.}000$.",
                r"$10\cdot10\cdot10\cdot10\cdot10\cdot10=\ro{10^6}$ \ (seis factores iguales a $10$).",
                r"``Diez elevado a ocho'' se escribe $\ro{10^8}$ y vale $100{.}000{.}000$."],
      instr="Indicar base y exponente (1 a 3), escribir como potencia (4 a 7) o escribir cómo se lee (8 a 10).",
      ejercicios=[r"$10^7$", r"$10^2$", r"$10^{12}$", r"$10\cdot10\cdot10$", r"$10\cdot10\cdot10\cdot10\cdot10$", r"``diez elevado a nueve''",
                  r"``diez elevado a uno''", r"$10^4$", r"$10^{10}$", r"$10^6$"], cols=2)
f.sub("Potencias de base 10",
      r"Una potencia de base 10 es un $1$ seguido de tantos ceros como indica el exponente.",
      formula=r"10^n=1\underbrace{00\dots0}_{n\text{ ceros}}",
      ejemplos=[r"$10^3=\ro{1{.}000}$ \qquad $10^6=\ro{1{.}000{.}000}$", r"$100{.}000=\ro{10^5}$ \ (tiene $5$ ceros)",
                r"Un millón es $10^6$ y mil millones es $\ro{10^9}$."],
      instr="Calcular (1 a 5) o escribir como potencia de 10 (6 a 10).",
      ejercicios=[r"$10^2$", r"$10^7$", r"$10^1$", r"$10^5$", r"$10^{11}$", r"$10{.}000$", r"$1{.}000{.}000{.}000$", r"$100$", r"$10{.}000{.}000$", r"cien mil"], cols=3)
f.sub("El exponente cero",
      r"Cada vez que el exponente baja en $1$, el valor se divide por $10$. Siguiendo el patrón, después de $10^1=10$ viene $10^0=10:10=1$.",
      extra=PATRON_CERO, formula=r"10^0=1",
      ejemplos=[r"$7\cdot10^0=7\cdot1=\ro{7}$", r"$10^0+10^1+10^2=1+10+100=\ro{111}$", r"$10^3:10^3=1{.}000:1{.}000=1$, y también $10^{3-3}=10^0=\ro{1}$."],
      instr="Calcular.",
      ejercicios=[r"$10^0$", r"$4\cdot10^0$", r"$10^0+10^3$", r"$10^1-10^0$", r"$6\cdot10^1+3\cdot10^0$", r"$10^2:10^2$", r"$10^0\cdot10^4$",
                  r"$9\cdot10^0+9\cdot10^1$", r"Completa: $10^{\square}=1$", r"¿Es cierto que $10^0=0$? Explica."], cols=3)
f.sub("Valor posicional y potencias de 10",
      r"En el sistema decimal cada posición vale $10$ veces la posición de su derecha, por eso cada posición corresponde a una potencia de $10$.",
      extra=VALOR_POSICIONAL,
      ejemplos=[r"En $3\underline{8}4{.}512$ el $8$ está en las decenas de mil: vale $8\cdot10^4=\ro{80{.}000}$.",
                r"En $70{.}2\underline{6}1$ el $6$ está en las decenas: vale $6\cdot10^1=\ro{60}$.",
                r"La cifra de las unidades se multiplica por $10^0=1$: en $459$ el $9$ vale $9\cdot10^0=\ro{9}$."],
      instr="Escribir el valor de la cifra subrayada como producto con una potencia de 10 y como número.",
      ejercicios=[r"$4\underline{5}6$", r"$\underline{9}{.}120$", r"$12{.}\underline{3}04$", r"$\underline{7}0{.}000$", r"$5\underline{2}8{.}001$", r"$1{.}00\underline{8}$",
                  r"$\underline{3}{.}450{.}000$", r"$64\underline{1}{.}900$", r"$2{.}0\underline{7}0{.}500$", r"$\underline{6}5{.}432{.}100$"], cols=2)
f.sub("Descomposición con potencias de 10",
      r"Cada cifra de un número se multiplica por la potencia de 10 que corresponde a su posición (unidades $10^0$, decenas $10^1$, centenas $10^2$, \dots). Las cifras $0$ se pueden omitir.",
      formula=r"3{.}405=3\cdot10^3+4\cdot10^2+0\cdot10^1+5\cdot10^0",
      ejemplos=[r"$52{.}718=\ro{5\cdot10^4+2\cdot10^3+7\cdot10^2+1\cdot10^1+8\cdot10^0}$",
                r"$600{.}090=\ro{6\cdot10^5+9\cdot10^1}$ \ (los ceros no se escriben)",
                r"$1{.}020{.}300=\ro{1\cdot10^6+2\cdot10^4+3\cdot10^2}$"],
      instr="Descomponer usando potencias de 10.",
      ejercicios=[r"$8{.}352$", r"$40{.}206$", r"$1{.}007{.}500$", r"$999$", r"$70{.}070$", r"$305{.}000$", r"$2{.}468{.}000$", r"$10{.}101$",
                  r"$80{.}000{.}008$", r"$123{.}456$"], cols=2)
f.sub("Composición de números",
      r"Para componer un número a partir de su descomposición se calcula cada término y se suman. Conviene ordenar por posición y completar con ceros las posiciones que faltan.",
      ejemplos=[r"$6\cdot10^5+3\cdot10^2+9\cdot10^0=600{.}000+300+9=\ro{600{.}309}$",
                r"$2\cdot10^1+4\cdot10^3+1\cdot10^0=4{.}000+20+1=\ro{4{.}021}$ \ (el orden de los términos no importa)",
                r"$5{.}080=5\cdot10^3+\square\cdot10^1$: falta $\ro{8}$."],
      instr="Componer (1 a 8) o completar el término que falta (9 y 10).",
      ejercicios=[r"$7\cdot10^3+5\cdot10^1$", r"$2\cdot10^6+4\cdot10^4+1\cdot10^0$", r"$9\cdot10^5+9\cdot10^2$", r"$3\cdot10^4+3\cdot10^0$",
                  r"$8\cdot10^2+1\cdot10^7$", r"$5\cdot10^1+6\cdot10^0+4\cdot10^3$", r"$1\cdot10^9$", r"$4\cdot10^8+4\cdot10^4$",
                  r"$30{.}607=3\cdot10^4+6\cdot10^{\square}+7\cdot10^0$", r"$902{.}000=9\cdot10^5+\square$"], cols=2)
f.sub("Multiplicación por potencias de 10",
      r"Multiplicar por $10^n$ desplaza la coma $n$ lugares a la \textbf{derecha}. Si faltan cifras, se agregan ceros.",
      formula=r"a\cdot10^n:\ \text{la coma avanza } n \text{ lugares a la derecha}",
      ejemplos=[r"$3{,}25\cdot10^3=\ro{3{.}250}$", r"$48\cdot10^4=\ro{480{.}000}$", r"$0{,}07\cdot10^2=\ro{7}$"],
      instr="Calcular.",
      ejercicios=[r"$27\cdot10^4$", r"$1{,}6\cdot10^2$", r"$0{,}045\cdot10^5$", r"$9\cdot10^6$", r"$12{,}3\cdot10^1$", r"$0{,}8\cdot10^3$", r"$5{,}02\cdot10^4$",
                  r"$305\cdot10^2$", r"$0{,}0009\cdot10^4$", r"$7{,}777\cdot10^3$"], cols=3)
f.sub("División por potencias de 10",
      r"Dividir por $10^n$ desplaza la coma $n$ lugares a la \textbf{izquierda}. Si faltan cifras, se agregan ceros a la izquierda.",
      formula=r"a:10^n:\ \text{la coma retrocede } n \text{ lugares a la izquierda}",
      ejemplos=[r"$4{.}700:10^2=\ro{47}$", r"$58:10^3=\ro{0{,}058}$", r"$3{,}6:10^1=\ro{0{,}36}$"],
      instr="Calcular.",
      ejercicios=[r"$350{.}000:10^3$", r"$9:10^2$", r"$12{.}000:10^4$", r"$845:10^1$", r"$63:10^4$", r"$7{,}5:10^2$", r"$1{.}000{.}000:10^6$",
                  r"$40{.}500:10^3$", r"$2:10^3$", r"$0{,}3:10^1$"], cols=3)
f.sub("Multiplicación y división de potencias de base 10",
      r"Al multiplicar potencias de base 10 se juntan los ceros: los exponentes se \textbf{suman}. Al dividir se quitan ceros: los exponentes se \textbf{restan}.",
      formula=r"10^m\cdot10^n=10^{m+n}\qquad\qquad 10^m:10^n=10^{m-n}\ \ (m\ge n)",
      ejemplos=[r"$10^3\cdot10^2=1{.}000\cdot100=100{.}000=\ro{10^5}$", r"$10^7:10^4=10{.}000{.}000:10{.}000=1{.}000=\ro{10^3}$",
                r"$10^2\cdot10^4:10^5=10^{6}:10^5=\ro{10^1}=10$"],
      instr="Escribir como una sola potencia de 10.",
      ejercicios=[r"$10^4\cdot10^3$", r"$10\cdot10^5$", r"$10^2\cdot10^2\cdot10^2$", r"$10^9:10^3$", r"$10^6:10$", r"$10^8:10^8$", r"$1{.}000\cdot10^4$",
                  r"$10^{10}:100$", r"$10^3\cdot10^5:10^6$", r"$(10^2\cdot10^7):10^4$"], cols=3)
f.sub("Notación científica",
      r"Sirve para escribir números muy grandes de forma breve: un número mayor o igual que $1$ y menor que $10$, multiplicado por una potencia de $10$.",
      formula=r"a\cdot10^n,\qquad 1\le a<10",
      ejemplos=[r"La distancia de la Tierra al Sol es $150{.}000{.}000$ km $=\ro{1{,}5\cdot10^8}$ km (la coma se movió $8$ lugares).",
                r"$7{.}200{.}000=\ro{7{,}2\cdot10^6}$", r"$38\cdot10^3$ \textbf{no} está en notación científica, porque $38\ge10$: \ $38\cdot10^3=\ro{3{,}8\cdot10^4}$."],
      instr="Escribir en notación científica.",
      ejercicios=[r"$38{.}000$", r"$7{.}200{.}000$", r"$19{.}000{.}000{.}000$", r"$605{.}000$", r"$4{.}000$", r"$123{.}000{.}000$", r"$90{.}000{.}000$",
                  r"$5{.}060{.}000$", r"$27\cdot10^5$", r"$410\cdot10^2$"], cols=3)
f.sub("Lectura y comparación en notación científica",
      r"Para escribir en forma estándar, la coma se mueve a la derecha tantos lugares como indica el exponente. Para comparar, primero se mira el \textbf{exponente}: es mayor el de mayor exponente; si son iguales, se compara el número que acompaña.",
      ejemplos=[r"$4{,}02\cdot10^6=\ro{4{.}020{.}000}$", r"$9\cdot10^5<1{,}2\cdot10^6$, porque $5<6$.",
                r"$3{,}7\cdot10^8>3{,}1\cdot10^8$, porque igual exponente y $3{,}7>3{,}1$."],
      instr="Escribir en forma estándar (1 a 5) o comparar con $<$, $>$ o $=$ (6 a 10).",
      ejercicios=[r"$3\cdot10^4$", r"$2{,}7\cdot10^5$", r"$8{,}04\cdot10^7$", r"$1{,}11\cdot10^3$", r"$6{,}5\cdot10^9$",
                  r"$5\cdot10^6\ \square\ 9\cdot10^5$", r"$2{,}4\cdot10^3\ \square\ 2{,}41\cdot10^3$", r"$1\cdot10^4\ \square\ 10{.}000$",
                  r"$7{,}2\cdot10^{8}\ \square\ 72\cdot10^7$", r"Ordena: $1{,}2\cdot10^7$, $\ 5\cdot10^6$, $\ 9{,}9\cdot10^5$"], cols=2)
f.problemas(r"Chile tiene aproximadamente $19{.}600{.}000$ habitantes. Escribe esa cantidad en notación científica y como descomposición en potencias de 10.",
            [r"Se pide la población en dos formas de escritura.", r"Dato: $19{.}600{.}000$ habitantes.",
             r"La coma se desplaza $7$ lugares: $1{,}96\cdot10^7$. Descomposición: $1\cdot10^7+9\cdot10^6+6\cdot10^5$.",
             r"$1{,}96\cdot10^7=19{.}600{.}000$ \checkmark. \ Respuesta: \ro{$1{,}96\cdot10^7$} habitantes."],
            [r"La luz recorre aproximadamente $300{.}000$ km por segundo. Escríbelo en notación científica.",
             r"Un estadio tiene $4\cdot10^4$ asientos. ¿Cuántos asientos hay en $10^2$ estadios iguales?",
             r"Un libro tiene $3{,}2\cdot10^5$ palabras. ¿Cuántas palabras hay en $10$ libros como ese?",
             r"Ordena de menor a mayor las distancias al Sol: Marte $2{,}28\cdot10^8$ km, Venus $1{,}08\cdot10^8$ km, Júpiter $7{,}78\cdot10^8$ km.",
             r"La Región Metropolitana tiene unos $8{.}400{.}000$ habitantes y la de Magallanes unos $170{.}000$. Escribe ambas en notación científica.",
             r"Un camión transporta $10^4$ kg de fruta. ¿Cuántos kilogramos transportan $10^3$ camiones? ¿Y cuántas toneladas, si $1$ t $=10^3$ kg?",
             r"El corazón late unas $100{.}000$ veces al día. ¿Cuántas veces late en $1{.}000$ días? Usa notación científica.",
             r"Un banco reparte $\$\,5\cdot10^7$ en partes iguales entre $10^3$ emprendedores. ¿Cuánto recibe cada uno?"])
f.guardar("ficha_7b_potencias10")

# ======================================================================= 8° básico
f = Ficha(r"$8^\circ$ Básico", "Potencias de base y exponente natural", "3",
          r"Explicar la multiplicación y la división de potencias de base natural y exponente natural hasta 3, de manera concreta, pictórica y simbólica.",
          r"$8^\circ$ básico",
          ["Representan potencias como multiplicación iterada y de forma pictórica (cuadrados, cubos y diagramas de árbol).",
           "Calculan cuadrados y cubos y comparan potencias.",
           "Multiplican potencias de igual base y de igual exponente, explicando la regla con la multiplicación iterada.",
           "Dividen potencias de igual base y de igual exponente, explicando la regla con la simplificación.",
           "Calculan operaciones combinadas respetando la prioridad de las potencias.",
           "Resuelven problemas geométricos y de crecimiento usando potencias."],
          r"Una \textbf{potencia} $a^n$ es la multiplicación de la \textbf{base} $a$ por sí misma tantas veces como indica el \textbf{exponente} $n$.\[a^n=\underbrace{a\cdot a\cdot\ldots\cdot a}_{n\text{ veces}}\]",
          r"$2^3=2\cdot2\cdot2=8$ \ ; \ $5^2=25$ \ ; \ $4^1=4$",
          oa_guia=r"Explicar y aplicar la multiplicación y la división de potencias de base y exponente natural, de manera concreta, pictórica y simbólica.")
f.sub("La potencia como multiplicación iterada",
      r"Cuando un mismo factor se repite, la multiplicación se puede abreviar como potencia. El exponente cuenta los factores, \textbf{no} multiplica a la base.",
      formula=r"\underbrace{a\cdot a\cdot\ldots\cdot a}_{n\text{ factores}}=a^n",
      ejemplos=[r"$6\cdot6\cdot6=\ro{6^3}=216$", r"$5^2=5\cdot5=\ro{25}$, \textbf{no} $5\cdot2=10$.", r"$3^1=\ro{3}$: un solo factor."],
      instr="Escribir como potencia (1 a 5) o como multiplicación iterada y calcular (6 a 10).",
      ejercicios=[r"$7\cdot7$", r"$4\cdot4\cdot4$", r"$12\cdot12$", r"$9\cdot9\cdot9$", r"$1\cdot1\cdot1$", r"$8^2$", r"$3^3$", r"$11^2$", r"$10^3$", r"$13^1$"], cols=3)
f.sub("Cuadrados",
      r"Un número elevado a $2$ se llama \textbf{cuadrado} porque representa el \textbf{área} de un cuadrado cuyo lado es la base.",
      extra=CUADRADOS_FILA, formula=r"a^2=a\cdot a=\text{área de un cuadrado de lado }a",
      ejemplos=[r"$7^2=7\cdot7=\ro{49}$: un cuadrado de lado $7$ cm tiene $49$ cm$^2$.", r"$20^2=20\cdot20=\ro{400}$",
                r"$144$ es un cuadrado perfecto porque $144=\ro{12^2}$."],
      instr="Calcular (1 a 6) o escribir como cuadrado de un natural (7 a 10).",
      ejercicios=[r"$6^2$", r"$9^2$", r"$13^2$", r"$15^2$", r"$30^2$", r"$1^2$", r"$64$", r"$121$", r"$225$", r"$10{.}000$"], cols=3)
f.sub("Cubos",
      r"Un número elevado a $3$ se llama \textbf{cubo} porque representa el \textbf{volumen} de un cubo cuya arista es la base.",
      extra=CUADRADO_CUBO, formula=r"a^3=a\cdot a\cdot a=\text{volumen de un cubo de arista }a",
      ejemplos=[r"$4^3=4\cdot4\cdot4=\ro{64}$", r"Un cubo de $5$ cm de arista tiene $5^3=\ro{125}$ cm$^3$.", r"$1{.}000=\ro{10^3}$"],
      instr="Calcular (1 a 6) o escribir como cubo de un natural (7 a 10).",
      ejercicios=[r"$2^3$", r"$5^3$", r"$6^3$", r"$7^3$", r"$20^3$", r"$1^3$", r"$27$", r"$512$", r"$729$", r"$8{.}000$"], cols=3)
f.sub("Comparación de potencias",
      r"Para comparar potencias se pueden calcular, o razonar: con \textbf{igual exponente} es mayor la de mayor base; con \textbf{igual base} (mayor que $1$) es mayor la de mayor exponente.",
      ejemplos=[r"$5^3$ y $6^3$: igual exponente, $5<6$, entonces $\ro{5^3<6^3}$.", r"$2^3$ y $3^2$: $8>9$ es falso, entonces $\ro{2^3<3^2}$.",
                r"$4^2$ y $2^4$: $16=16$, entonces $\ro{4^2=2^4}$ aunque las bases y exponentes sean distintos."],
      instr="Escribir $<$, $>$ o $=$.",
      ejercicios=[r"$3^3\ \square\ 3^2$", r"$7^2\ \square\ 8^2$", r"$2^3\ \square\ 3^2$", r"$5^2\ \square\ 2^5$", r"$10^2\ \square\ 2^{10}$ \ (calcula)", r"$1^3\ \square\ 1^2$",
                  r"$9^2\ \square\ 3^4$", r"$4^3\ \square\ 8^2$", r"$6^2\ \square\ 2^6$", r"$5^3\ \square\ 11^2$"], cols=3)
f.sub("Multiplicación de potencias de igual base",
      r"Si las potencias tienen \textbf{igual base}, se conserva la base y se suman los exponentes: se cuentan todos los factores.",
      formula=r"a^m\cdot a^n=a^{m+n}",
      ejemplos=[r"$2^3\cdot2^2=(2\cdot2\cdot2)\cdot(2\cdot2)=\ro{2^5}=32$", r"$5\cdot5^2=5^1\cdot5^2=\ro{5^3}=125$",
                r"$4^2\cdot4=4^{2+1}=\ro{4^3}=64$"],
      instr="Escribir como una sola potencia y calcular.",
      ejercicios=[r"$3^2\cdot3^3$", r"$5\cdot5^2$", r"$2^3\cdot2^3$", r"$10^2\cdot10^3$", r"$7\cdot7^2$", r"$4^2\cdot4$", r"$2\cdot2^2\cdot2^3$",
                  r"$6^2\cdot6$", r"$9\cdot9$", r"$1^3\cdot1^2$"], cols=3)
f.sub("Multiplicación de potencias de igual exponente",
      r"Si las potencias tienen \textbf{igual exponente}, se multiplican las bases y se conserva el exponente: se reagrupan los factores de a pares (o tríos).",
      formula=r"a^n\cdot b^n=(a\cdot b)^n",
      ejemplos=[r"$2^3\cdot5^3=(2\cdot5)\cdot(2\cdot5)\cdot(2\cdot5)=\ro{10^3}=1{.}000$", r"$4^2\cdot3^2=(4\cdot3)^2=\ro{12^2}=144$",
                r"$25^2\cdot4^2=(25\cdot4)^2=\ro{100^2}=10{.}000$ \ (más fácil que calcular $625\cdot16$)."],
      instr="Escribir como una sola potencia y calcular.",
      ejercicios=[r"$4^2\cdot5^2$", r"$2^3\cdot3^3$", r"$5^3\cdot2^3$", r"$3^2\cdot7^2$", r"$20^2\cdot5^2$", r"$2^2\cdot2^2$", r"$50^3\cdot2^3$",
                  r"$6^2\cdot5^2$", r"$4^3\cdot25^3$", r"$2^3\cdot3^3\cdot5^3$"], cols=3)
f.sub("División de potencias de igual base",
      r"Si tienen \textbf{igual base}, se conserva la base y se restan los exponentes: al simplificar, se cancelan los factores comunes.",
      formula=r"a^m:a^n=a^{m-n}\qquad(m\ge n)",
      ejemplos=[r"$5^3:5^2=\dfrac{\cancel{5}\cdot\cancel{5}\cdot5}{\cancel{5}\cdot\cancel{5}}=\ro{5^1}=5$", r"$2^3:2=\ro{2^2}=4$",
                r"$7^3:7^3=\dfrac{343}{343}=1$, y por la regla $7^{3-3}=7^0$; por eso se define $\ro{7^0=1}$."],
      instr="Escribir como una sola potencia y calcular.",
      ejercicios=[r"$7^3:7^2$", r"$2^3:2$", r"$10^3:10^3$", r"$9^3:9$", r"$4^3:4^2$", r"$12^2:12$", r"$3^3:3^3$", r"$6^3:6^2$",
                  r"$11^3:11^2$", r"$5^2:5^2$"], cols=3)
f.sub("División de potencias de igual exponente",
      r"Si tienen \textbf{igual exponente}, se dividen las bases y se conserva el exponente.",
      formula=r"a^n:b^n=(a:b)^n",
      ejemplos=[r"$12^2:4^2=(12:4)^2=\ro{3^2}=9$", r"$\dfrac{6^3}{2^3}=\dfrac{6\cdot6\cdot6}{2\cdot2\cdot2}=\dfrac{6}{2}\cdot\dfrac{6}{2}\cdot\dfrac{6}{2}=\ro{3^3}=27$",
                r"$100^3:50^3=\ro{2^3}=8$"],
      instr="Escribir como una sola potencia y calcular.",
      ejercicios=[r"$9^3:3^3$", r"$20^2:5^2$", r"$6^3:2^3$", r"$15^2:3^2$", r"$40^3:20^3$", r"$18^2:6^2$", r"$80^2:8^2$", r"$27^3:9^3$",
                  r"$35^2:7^2$", r"$100^2:25^2$"], cols=3)
f.sub("Operaciones combinadas con potencias",
      r"Se respeta la prioridad: \textbf{1)} paréntesis, \textbf{2)} potencias, \textbf{3)} multiplicaciones y divisiones de izquierda a derecha, \textbf{4)} sumas y restas.",
      ejemplos=[r"$2^3+3^2=8+9=\ro{17}$", r"$5^2-2^3\cdot2=25-8\cdot2=25-16=\ro{9}$", r"$(2+3)^2-2^2-3^2=25-4-9=\ro{12}$"],
      instr="Calcular.",
      ejercicios=[r"$3^2+4^2$", r"$(3+4)^2$", r"$10^2-6^2$", r"$2\cdot5^2$", r"$(2\cdot5)^2$", r"$4^3:4^2+1^3$", r"$3\cdot2^3-2\cdot3^2$",
                  r"$(9-6)^3+2^2$", r"$6^2:3^2\cdot2$", r"$10^3:(2^3\cdot5^3)$"], cols=3)
f.sub("Potencias y crecimiento",
      r"Cuando una cantidad se multiplica por el mismo número en cada etapa, la cantidad en la etapa $n$ es una potencia. Un \textbf{diagrama de árbol} ayuda a verlo.",
      extra=ARBOL,
      ejemplos=[r"Cada rama se divide en $3$: en la etapa $2$ hay $3^2=\ro{9}$ ramas y en la etapa $3$, $3^3=\ro{27}$.",
                r"Una bacteria se duplica cada hora: después de $3$ horas hay $2^3=\ro{8}$.",
                r"Una cadena de mensajes: cada persona envía a $5$ personas. En la tercera ronda reciben $5^3=\ro{125}$ personas."],
      instr="Escribir como potencia y calcular.",
      ejercicios=[r"Ramas en la etapa $3$ si cada rama se divide en $2$.", r"Ramas en la etapa $2$ si cada rama se divide en $4$.",
                  r"Bacterias a las $3$ horas si se triplican cada hora.", r"Mensajes en la ronda $2$ si cada uno reenvía a $10$.",
                  r"Cuadraditos de un cuadrado de lado $8$.", r"Cubitos de un cubo de arista $4$.", r"Cajas en $3$ niveles: $6$ cajas con $6$ cajas con $6$ cajas.",
                  r"Abuelos y bisabuelos: ¿cuántos bisabuelos tiene una persona?"], cols=2)
f.problemas(r"Una bacteria se divide en dos cada hora. Si al inicio hay $1$ bacteria, ¿cuántas hay después de $3$ horas?",
            [r"Se pide la cantidad de bacterias a las $3$ horas.", r"Datos: parte con $1$; se duplica cada hora.",
             r"Cada hora se multiplica por $2$: $1\cdot2\cdot2\cdot2=2^3=8$." + BACTERIAS,
             r"Contando en el dibujo: $1\to2\to4\to8$ \checkmark. Hay \ro{$8$ bacterias}."],
            [r"Un terreno cuadrado mide $9$ m de lado. ¿Cuál es su área?", r"Un cubo tiene $5$ cm de arista. ¿Cuál es su volumen?",
             r"Una caja contiene $4$ bolsas, cada bolsa $4$ paquetes y cada paquete $4$ dulces. ¿Cuántos dulces hay? Escríbelo como potencia.",
             r"Una noticia la recibe $1$ persona, que la envía a $3$; cada una la reenvía a $3$ más. ¿Cuántas la reciben en la tercera ronda?",
             r"Un estanque cúbico de $2$ m de arista se llena de agua. ¿Cuántos litros caben si $1$ m$^3=1{.}000$ L?",
             r"Se juntan $5^3$ cubitos de un color y $5^3$ de otro. ¿Se puede armar un cubo con todos? Explica usando $2\cdot5^3$.",
             r"Un piso cuadrado de $6$ m de lado se cubre con baldosas cuadradas de $2$ m de lado. Usa $6^2:2^2$ para saber cuántas baldosas se necesitan.",
             r"Un cubo de $3$ cm de arista se pinta por fuera y se corta en cubitos de $1$ cm. ¿Cuántos cubitos hay? ¿Cuántos no tienen pintura?"])
f.guardar("ficha_8b_potencias")

# ======================================================================= 1° medio
f = Ficha(r"$1^\circ$ Medio", "Potencias de base racional y exponente entero", "2",
          r"Mostrar que comprenden las potencias de base racional y exponente entero:\begin{itemize}"
          r"\item transfiriendo propiedades de la multiplicación y división de potencias a los ámbitos numéricos correspondientes;"
          r"\item relacionándolas con el crecimiento y decrecimiento de cantidades;"
          r"\item resolviendo problemas de la vida diaria y otras asignaturas.\end{itemize}", r"$1^\circ$ medio",
          ["Calculan potencias de base entera, fraccionaria y decimal, y determinan su signo.",
           "Interpretan el exponente cero y el exponente negativo.",
           "Aplican las propiedades de multiplicación, división y potencia de una potencia para reducir expresiones.",
           "Escriben y operan números muy grandes y muy pequeños en notación científica.",
           "Modelan crecimiento y decrecimiento con potencias y resuelven problemas."],
          r"Si $\dfrac{a}{b}\in\mathbb{Q}$ y $n\in\mathbb{N}$: \ $\left(\dfrac{a}{b}\right)^n=\dfrac{a^n}{b^n}$. Una base negativa con exponente \textbf{par} da resultado positivo; con exponente \textbf{impar}, negativo.",
          r"$\left(-\dfrac{2}{3}\right)^3=-\dfrac{8}{27}$ \ ; \ $(-0{,}5)^2=0{,}25$",
          oa_guia=r"Aplicar las propiedades de las potencias de base racional y exponente entero para reducir expresiones y modelar crecimiento y decrecimiento.")
f.sub("Potencias de base entera",
      r"El signo del resultado depende de la base y del exponente. Atención a la diferencia entre $(-a)^n$, donde el signo se eleva, y $-a^n$, donde no se eleva.",
      formula=r"(-a)^n=\begin{cases}a^n & n\text{ par}\\ -a^n & n\text{ impar}\end{cases}\qquad\qquad -a^n=-(a^n)",
      ejemplos=[r"$(-2)^4=\ro{16}$, \ pero \ $-2^4=-(2\cdot2\cdot2\cdot2)=\ro{-16}$", r"$(-3)^3=(-3)(-3)(-3)=\ro{-27}$", r"$(-1)^{101}=\ro{-1}$ (exponente impar)."],
      instr="Calcular.",
      ejercicios=[r"$(-5)^2$", r"$-5^2$", r"$(-2)^5$", r"$(-10)^4$", r"$-(-3)^2$", r"$(-1)^{50}$", r"$(-4)^3$", r"$-2^6$", r"$(-6)^2-6^2$", r"$(-1)^{7}+(-1)^{8}$"], cols=3)
f.sub("Potencias de base racional",
      r"Se eleva el numerador y el denominador al exponente; el signo se decide como en los enteros.",
      formula=r"\left(\dfrac{a}{b}\right)^n=\dfrac{a^n}{b^n}",
      ejemplos=[r"$\left(\dfrac{3}{4}\right)^2=\dfrac{3^2}{4^2}=\ro{\dfrac{9}{16}}$", r"$\left(-\dfrac{1}{3}\right)^3=\ro{-\dfrac{1}{27}}$",
                r"$-\left(\dfrac{2}{5}\right)^2=\ro{-\dfrac{4}{25}}$, mientras que $\left(-\dfrac{2}{5}\right)^2=\ro{\dfrac{4}{25}}$."],
      instr="Calcular.",
      ejercicios=[r"$\left(\dfrac{2}{5}\right)^2$", r"$\left(-\dfrac{1}{3}\right)^4$", r"$\left(-\dfrac{3}{2}\right)^3$", r"$\left(\dfrac{1}{10}\right)^3$",
                  r"$\left(\dfrac{5}{3}\right)^2$", r"$-\left(\dfrac{4}{7}\right)^2$", r"$\left(-\dfrac{2}{3}\right)^5$", r"$\left(1\dfrac{1}{2}\right)^2$",
                  r"$\left(-\dfrac{10}{9}\right)^2$"], cols=3)
f.sub("Potencias de base decimal",
      r"Se puede multiplicar directamente (el resultado tiene $n$ veces la cantidad de decimales de la base) o transformar el decimal a fracción.",
      ejemplos=[r"$(0{,}3)^2=0{,}3\cdot0{,}3=\ro{0{,}09}$ \ (2 decimales)", r"$(-0{,}2)^3=\ro{-0{,}008}$ \ (3 decimales)",
                r"$(1{,}5)^2=\left(\dfrac{3}{2}\right)^2=\dfrac{9}{4}=\ro{2{,}25}$"],
      instr="Calcular.",
      ejercicios=[r"$(0{,}4)^2$", r"$(0{,}1)^4$", r"$(-0{,}5)^3$", r"$(1{,}2)^2$", r"$(-0{,}3)^4$", r"$(0{,}05)^2$", r"$(2{,}5)^2$", r"$(-1{,}1)^2$", r"$(0{,}2)^5$"], cols=3)
f.sub("Exponente cero",
      r"Por la división de potencias de igual base, $a^n:a^n=a^0$; pero cualquier número no nulo dividido por sí mismo da $1$. Por eso:",
      formula=r"a^0=1,\qquad a\neq0\qquad(0^0\text{ no está definido})",
      ejemplos=[r"$\left(-\dfrac{7}{9}\right)^0=\ro{1}$", r"$-5^0=-(5^0)=\ro{-1}$, \ pero \ $(-5)^0=\ro{1}$", r"$3^0+3^1=1+3=\ro{4}$"],
      instr="Calcular.",
      ejercicios=[r"$\left(\dfrac{9}{7}\right)^0$", r"$(-0{,}25)^0$", r"$-8^0$", r"$(-8)^0$", r"$2^0+0^2$", r"$5\cdot5^0$", r"$(2^0+2^1)^2$",
                  r"$\left(\dfrac{1}{2}\right)^0-1$", r"$10^0\cdot10^2$", r"$(a^2+1)^0$"], cols=3)
f.sub("Exponente negativo",
      r"Un exponente negativo indica el \textbf{inverso multiplicativo} de la base elevado al exponente positivo.",
      formula=r"a^{-n}=\dfrac{1}{a^n}\qquad\left(\dfrac{a}{b}\right)^{-n}=\left(\dfrac{b}{a}\right)^n\qquad(a,b\neq0)",
      ejemplos=[r"$2^{-3}=\dfrac{1}{2^3}=\ro{\dfrac{1}{8}}$", r"$\left(\dfrac{2}{5}\right)^{-2}=\left(\dfrac{5}{2}\right)^2=\ro{\dfrac{25}{4}}$",
                r"$(-3)^{-3}=\dfrac{1}{(-3)^3}=\ro{-\dfrac{1}{27}}$", r"$(0{,}5)^{-2}=\left(\dfrac12\right)^{-2}=2^2=\ro{4}$"],
      instr="Calcular.",
      ejercicios=[r"$3^{-2}$", r"$10^{-3}$", r"$\left(\dfrac{1}{4}\right)^{-2}$", r"$\left(-\dfrac{2}{3}\right)^{-3}$", r"$(-5)^{-1}$", r"$(0{,}2)^{-2}$",
                  r"$2^{-1}+2^{-2}$", r"$\left(\dfrac{3}{4}\right)^{-1}$", r"$-4^{-2}$", r"$(-0{,}1)^{-3}$"], cols=3)
f.sub("Multiplicación de potencias",
      r"Con \textbf{igual base} se conserva la base y se suman los exponentes (también enteros negativos). Con \textbf{igual exponente} se multiplican las bases.",
      formula=r"a^m\cdot a^n=a^{m+n}\qquad\qquad a^n\cdot b^n=(a\cdot b)^n",
      ejemplos=[r"$\left(\dfrac{2}{3}\right)^5\cdot\left(\dfrac{2}{3}\right)^{-3}=\left(\dfrac{2}{3}\right)^{5+(-3)}=\left(\dfrac{2}{3}\right)^2=\ro{\dfrac{4}{9}}$",
                r"$(0{,}5)^3\cdot2^3=(0{,}5\cdot2)^3=\ro{1}$", r"$5^{-2}\cdot5^{-1}\cdot5^4=5^{-2-1+4}=\ro{5}$"],
      instr="Reducir a una sola potencia y calcular.",
      ejercicios=[r"$5^{-2}\cdot5^4$", r"$2^{-3}\cdot2^{-2}$", r"$\left(\dfrac{1}{3}\right)^{4}\cdot\left(\dfrac{1}{3}\right)^{-2}$", r"$(-2)^3\cdot(-2)^2$",
                  r"$\left(\dfrac{3}{4}\right)^2\cdot\left(\dfrac{4}{3}\right)^2$", r"$(0{,}25)^2\cdot4^2$", r"$7^{-5}\cdot7^5$", r"$\left(-\dfrac{1}{2}\right)^{-1}\cdot\left(-\dfrac{1}{2}\right)^{3}$",
                  r"$\left(\dfrac{2}{5}\right)^{-3}\cdot\left(\dfrac{5}{4}\right)^{-3}$", r"$10^{-4}\cdot10^{6}\cdot10^{-1}$"], cols=2)
f.sub("División de potencias",
      r"Con \textbf{igual base} se conserva la base y se restan los exponentes; cuidado con restar un negativo. Con \textbf{igual exponente} se dividen las bases.",
      formula=r"a^m:a^n=a^{m-n}\qquad\qquad a^n:b^n=(a:b)^n",
      ejemplos=[r"$\left(\dfrac{3}{2}\right)^{-2}:\left(\dfrac{3}{2}\right)^{-4}=\left(\dfrac{3}{2}\right)^{-2-(-4)}=\left(\dfrac{3}{2}\right)^{2}=\ro{\dfrac{9}{4}}$",
                r"$\dfrac{3^7\cdot3^{-2}}{3^3}=3^{5-3}=\ro{9}$", r"$(1{,}5)^3:(0{,}5)^3=3^3=\ro{27}$"],
      instr="Reducir a una sola potencia y calcular.",
      ejercicios=[r"$2^{5}:2^{8}$", r"$4^{-1}:4^{-3}$", r"$\left(\dfrac{2}{7}\right)^{3}:\left(\dfrac{2}{7}\right)^{5}$", r"$\dfrac{6^{-2}}{6^{-2}}$",
                  r"$(-3)^{4}:(-3)^{7}$", r"$\dfrac{5^{3}\cdot5^{-4}}{5^{-3}}$", r"$\left(\dfrac{9}{4}\right)^{2}:\left(\dfrac{3}{2}\right)^{2}$", r"$(0{,}6)^2:(0{,}2)^2$",
                  r"$10^{-2}:10^{3}$"], cols=3)
f.sub("Potencia de una potencia",
      r"Cuando una potencia se eleva a otro exponente, se conserva la base y se \textbf{multiplican} los exponentes.",
      formula=r"\left(a^m\right)^n=a^{m\cdot n}",
      ejemplos=[r"$(4^{-1})^{-2}=4^{(-1)(-2)}=4^2=\ro{16}$", r"$\left[\left(-\dfrac{1}{2}\right)^{2}\right]^{-3}=\left(-\dfrac{1}{2}\right)^{-6}=2^6=\ro{64}$",
                r"$(2^3)^2=2^6=64$, \ pero \ $2^{3^2}=2^9=512$: no es lo mismo."],
      instr="Reducir a una sola potencia y calcular.",
      ejercicios=[r"$(3^2)^2$", r"$(2^{-1})^3$", r"$\left[\left(\dfrac{2}{3}\right)^{-1}\right]^{2}$", r"$\left((-1)^3\right)^5$", r"$(10^{-2})^{-2}$",
                  r"$\left[(0{,}5)^2\right]^{-2}$", r"$\dfrac{(2^3)^2\cdot2^{-4}}{2^{-1}}$", r"$\left(5^{-2}\right)^{0}$", r"$(9^2)^{-1}\cdot3^4$", r"$\left[\left(-\dfrac{1}{3}\right)^{-1}\right]^{-3}$"], cols=3)
f.sub("Reducción de expresiones con potencias",
      r"Se combinan las propiedades: primero se escriben las bases como potencias de un mismo número primo cuando es posible, y luego se suman o restan exponentes.",
      recuadro=("Propiedades:", r"a^m\cdot a^n=a^{m+n}\qquad a^m:a^n=a^{m-n}\qquad(a^m)^n=a^{m\cdot n}\\(a\cdot b)^n=a^n\cdot b^n\qquad\left(\dfrac{a}{b}\right)^n=\dfrac{a^n}{b^n}\qquad a^{-n}=\dfrac{1}{a^n}"),
      ejemplos=[r"$\dfrac{4^3\cdot8^{-1}}{2^2}=\dfrac{2^6\cdot2^{-3}}{2^2}=2^{6-3-2}=\ro{2}$", r"$\dfrac{9^2\cdot27^{-1}}{3^{-2}}=\dfrac{3^4\cdot3^{-3}}{3^{-2}}=3^{1+2}=\ro{27}$",
                r"$\left(\dfrac{1}{2}\right)^{-2}+2^{-1}=4+\dfrac12=\ro{\dfrac{9}{2}}$"],
      instr="Reducir y calcular.",
      ejercicios=[r"$\dfrac{8^2\cdot2^{-3}}{4}$", r"$\dfrac{25^{-1}\cdot5^{4}}{125}$", r"$\dfrac{9^{3}}{27^{2}}$", r"$6^{-2}\cdot3^{2}\cdot2^{2}$",
                  r"$\dfrac{10^{3}\cdot10^{-5}}{(10^{-1})^{2}}$", r"$\left(\dfrac{1}{3}\right)^{-2}-3^{2}$", r"$\dfrac{2^{-1}+2^{-2}}{2^{-3}}$",
                  r"$\left(\dfrac{2}{3}\right)^{-1}-\left(\dfrac{3}{2}\right)^{2}$", r"$\dfrac{(-2)^{3}\cdot4^{-1}}{(-2)^{-1}}$", r"$\dfrac{16^{2}\cdot4^{-3}}{8^{-1}}$"], cols=2)
f.sub("Notación científica",
      r"Los números muy grandes se escriben con exponente positivo y los muy pequeños con exponente negativo: la coma se desplaza tantos lugares como indica el exponente (en valor absoluto).",
      formula=r"a\cdot10^{n},\quad 1\le a<10,\quad n\in\mathbb{Z}",
      ejemplos=[r"El diámetro de un glóbulo rojo es $0{,}000007$ m $=\ro{7\cdot10^{-6}}$ m.", r"$0{,}000402=\ro{4{,}02\cdot10^{-4}}$",
                r"$3{,}1\cdot10^{-3}=\ro{0{,}0031}$"],
      instr="Escribir en notación científica (1 a 6) o en forma estándar (7 a 10).",
      ejercicios=[r"$0{,}00045$", r"$0{,}0000302$", r"$560{.}000{.}000$", r"$0{,}5$", r"$0{,}0000000019$", r"$45\cdot10^{-6}$", r"$6{,}1\cdot10^{-5}$",
                  r"$1\cdot10^{-8}$", r"$9{,}07\cdot10^{-2}$", r"$2{,}5\cdot10^{6}$"], cols=3)
f.sub("Operaciones en notación científica",
      r"Para multiplicar o dividir se operan los números y las potencias de $10$ por separado. Si el resultado no queda entre $1$ y $10$, se ajusta.",
      formula=r"(a\cdot10^m)(b\cdot10^n)=(a\cdot b)\cdot10^{m+n}\qquad\dfrac{a\cdot10^m}{b\cdot10^n}=\dfrac{a}{b}\cdot10^{m-n}",
      ejemplos=[r"$(3\cdot10^{5})\cdot(4\cdot10^{-2})=12\cdot10^{3}=\ro{1{,}2\cdot10^4}$", r"$\dfrac{8\cdot10^{4}}{2\cdot10^{-2}}=4\cdot10^{4-(-2)}=\ro{4\cdot10^{6}}$",
                r"$\dfrac{1{,}5\cdot10^{-3}}{5\cdot10^{2}}=0{,}3\cdot10^{-5}=\ro{3\cdot10^{-6}}$"],
      instr="Operar y expresar en notación científica.",
      ejercicios=[r"$(2\cdot10^{-3})\cdot(3\cdot10^{7})$", r"$(8\cdot10^{4}):(2\cdot10^{-2})$", r"$(5\cdot10^{-4})\cdot(6\cdot10^{-3})$", r"$(1{,}2\cdot10^{5}):(4\cdot10^{9})$",
                  r"$(7\cdot10^{3})^2$", r"$(2{,}5\cdot10^{-2})\cdot(4\cdot10^{-5})$", r"$\dfrac{9\cdot10^{-6}}{3\cdot10^{-8}}$", r"$\dfrac{(4\cdot10^{3})(3\cdot10^{-1})}{6\cdot10^{-4}}$",
                  r"$(1{,}1\cdot10^{8})\cdot(1\cdot10^{-8})$"], cols=2)
f.sub("Crecimiento y decrecimiento",
      r"Si una cantidad inicial $C$ se multiplica por un factor $k$ en cada período, después de $n$ períodos vale $C\cdot k^n$. Si $k>1$ hay \textbf{crecimiento}; si $0<k<1$, \textbf{decrecimiento}.",
      extra=CRECIMIENTO, formula=r"N=C\cdot k^{n}",
      ejemplos=[r"$200$ bacterias que se duplican cada hora: a las $4$ h hay $200\cdot2^4=\ro{3{.}200}$.",
                r"Una sustancia de $96$ g pierde la mitad cada día: a los $3$ días quedan $96\cdot\left(\dfrac12\right)^3=\ro{12}$ g.",
                r"Con exponente negativo se ``retrocede'': si hoy hay $3{.}200$ bacterias que se duplican cada hora, hace $2$ h había $3{.}200\cdot2^{-2}=\ro{800}$."],
      instr="Escribir la expresión con potencias y calcular.",
      ejercicios=[r"$500$ células que se triplican cada día, a los $3$ días.", r"$1{.}024$ g que se reducen a la mitad cada hora, a las $5$ h.",
                  r"$\$\,10{.}000$ que crecen en un factor $1{,}1$ por año, a los $2$ años.", r"$81$ cm de altura que bajan a $\dfrac{2}{3}$ en cada rebote, al tercer rebote.",
                  r"$4{.}000$ insectos que se duplican cada semana: ¿cuántos había hace $2$ semanas?", r"Un auto de $\$\,8{.}000{.}000$ que conserva $\dfrac{3}{4}$ de su valor por año, a los $2$ años.",
                  r"Una hoja de $0{,}1$ mm doblada $5$ veces (el grosor se duplica).", r"Un cultivo de $10^6$ bacterias que se divide por $10$ cada hora, a las $4$ horas."], cols=1)
f.problemas(r"Un medicamento pierde la mitad de su efecto cada $6$ horas. Si una dosis tiene $800$ mg activos, ¿cuántos mg quedan activos después de $24$ horas?",
            [r"Se pide la cantidad activa a las $24$ horas.", r"Datos: $800$ mg; se reduce a la mitad cada $6$ h; $24$ h son $4$ períodos.",
             r"$800\cdot\left(\dfrac{1}{2}\right)^4=800\cdot\dfrac{1}{16}=50$ mg.",
             r"$800\to400\to200\to100\to50$ \checkmark. Quedan \ro{$50$ mg}."],
            [r"Una población de $5{.}000$ insectos se duplica cada semana. ¿Cuántos habrá en $5$ semanas? Escríbelo como potencia.",
             r"Un auto pierde $\dfrac{1}{4}$ de su valor cada año (conserva $\dfrac{3}{4}$). Si costó $\$\,16{.}000{.}000$, ¿cuánto vale a los $2$ años?",
             r"Un virus mide $1{,}2\cdot10^{-7}$ m y una bacteria $3\cdot10^{-6}$ m. ¿Cuántas veces mayor es la bacteria?",
             r"Una pelota rebota a $\dfrac{2}{3}$ de la altura anterior. Si cae desde $81$ cm, ¿a qué altura llega en el cuarto rebote?",
             r"La masa de la Tierra es $6\cdot10^{24}$ kg y la de la Luna $7{,}2\cdot10^{22}$ kg. ¿Cuántas veces mayor es la masa de la Tierra?",
             r"Un archivo pesa $2^{-3}$ GB. ¿Cuántos archivos iguales caben en $2^5$ GB?",
             r"Una colonia tiene hoy $2{.}430$ bacterias y se triplica cada hora. ¿Cuántas había hace $5$ horas? Usa un exponente negativo.",
             r"\desafio ¿Para qué valor entero de $n$ se cumple $\left(\dfrac{2}{3}\right)^{n}=\dfrac{81}{16}$?"])
f.guardar("ficha_1m_potencias")

# ======================================================================= 2° medio
f = Ficha(r"$2^\circ$ Medio", "Potencias de exponente racional", "2",
          r"Mostrar que comprenden las relaciones entre potencias, raíces enésimas y logaritmos:\begin{itemize}"
          r"\item comparando representaciones de potencias de exponente racional con raíces enésimas en la recta numérica;"
          r"\item convirtiendo raíces enésimas a potencias de exponente racional y viceversa;"
          r"\item describiendo la relación entre potencias y logaritmos;"
          r"\item resolviendo problemas rutinarios y no rutinarios que involucren potencias, logaritmos y raíces enésimas.\end{itemize}", r"$2^\circ$ medio",
          [r"Calculan raíces enésimas exactas e interpretan $a^{\frac{1}{n}}$ como la raíz enésima de $a$.",
           "Calculan potencias de exponente racional positivo y negativo.",
           "Convierten raíces enésimas a potencias de exponente racional y viceversa.",
           "Aplican las propiedades de las potencias con exponente racional.",
           "Comparan y ubican potencias de exponente racional en la recta numérica.",
           "Resuelven ecuaciones y problemas que involucran potencias de exponente racional."],
          r"Una potencia de \textbf{exponente racional} $a^{\frac{m}{n}}$ (con $a>0$, $n\in\mathbb{N}$, $n\ge2$) se define como la raíz enésima de $a^m$.\[a^{\frac{m}{n}}=\sqrt[n]{a^m}=\left(\sqrt[n]{a}\right)^m\]",
          r"$9^{\frac{1}{2}}=\sqrt{9}=3$ \ ; \ $8^{\frac{2}{3}}=\left(\sqrt[3]{8}\right)^2=4$",
          oa_guia=r"Relacionar potencias de exponente racional con raíces enésimas, convirtiendo entre ambas y calculando con sus propiedades.")
f.sub("Raíz enésima",
      r"La raíz enésima de $a$ es el número que elevado a $n$ da $a$. Con índice \textbf{par} el radicando debe ser no negativo; con índice \textbf{impar} puede ser negativo.",
      formula=r"\sqrt[n]{a}=b\quad\Longleftrightarrow\quad b^n=a",
      ejemplos=[r"$\sqrt[4]{81}=\ro{3}$ porque $3^4=81$.", r"$\sqrt[3]{-125}=\ro{-5}$ porque $(-5)^3=-125$.", r"$\sqrt[4]{-16}$ \ro{no existe} en $\mathbb{R}$: ninguna cuarta potencia es negativa."],
      instr="Calcular, si existe en $\\mathbb{R}$.",
      ejercicios=[r"$\sqrt[3]{64}$", r"$\sqrt[5]{32}$", r"$\sqrt[4]{625}$", r"$\sqrt[3]{-1}$", r"$\sqrt[6]{64}$", r"$\sqrt{-49}$", r"$\sqrt[3]{-216}$",
                  r"$\sqrt[3]{\dfrac{8}{27}}$", r"$\sqrt[5]{-\dfrac{1}{32}}$", r"$\sqrt[4]{0{,}0016}$"], cols=3)
f.sub("Exponente fraccionario unitario",
      r"Elevar a $\dfrac{1}{n}$ es lo mismo que calcular la raíz enésima, porque así se cumple la propiedad de potencia de una potencia.",
      formula=r"a^{\frac{1}{n}}=\sqrt[n]{a}\qquad\text{porque}\qquad\left(a^{\frac{1}{n}}\right)^n=a^{\frac{n}{n}}=a",
      ejemplos=[r"$25^{\frac{1}{2}}=\sqrt{25}=\ro{5}$", r"$27^{\frac{1}{3}}=\sqrt[3]{27}=\ro{3}$", r"$\left(\dfrac{16}{81}\right)^{\frac{1}{4}}=\dfrac{\sqrt[4]{16}}{\sqrt[4]{81}}=\ro{\dfrac{2}{3}}$"],
      instr="Calcular.",
      ejercicios=[r"$49^{\frac{1}{2}}$", r"$64^{\frac{1}{3}}$", r"$32^{\frac{1}{5}}$", r"$\left(\dfrac{9}{100}\right)^{\frac{1}{2}}$", r"$\left(\dfrac{1}{125}\right)^{\frac{1}{3}}$",
                  r"$81^{\frac{1}{4}}$", r"$1000^{\frac{1}{3}}$", r"$(0{,}04)^{\frac{1}{2}}$", r"$(0{,}027)^{\frac{1}{3}}$", r"$1^{\frac{1}{7}}$"], cols=3)
f.sub("Exponente racional",
      r"El denominador del exponente es el \textbf{índice} de la raíz y el numerador es el \textbf{exponente} del radicando. Conviene calcular primero la raíz.",
      formula=r"a^{\frac{m}{n}}=\left(\sqrt[n]{a}\right)^m=\sqrt[n]{a^m}",
      ejemplos=[r"$16^{\frac{3}{4}}=\left(\sqrt[4]{16}\right)^3=2^3=\ro{8}$", r"$\left(\dfrac{4}{9}\right)^{\frac{3}{2}}=\left(\dfrac{2}{3}\right)^3=\ro{\dfrac{8}{27}}$",
                r"$(0{,}001)^{\frac{2}{3}}=(0{,}1)^2=\ro{0{,}01}$"],
      instr="Calcular.",
      ejercicios=[r"$8^{\frac{2}{3}}$", r"$25^{\frac{3}{2}}$", r"$32^{\frac{2}{5}}$", r"$\left(\dfrac{4}{9}\right)^{\frac{5}{2}}$", r"$81^{\frac{3}{4}}$", r"$1000^{\frac{2}{3}}$",
                  r"$\left(\dfrac{1}{8}\right)^{\frac{4}{3}}$", r"$4^{\frac{5}{2}}$", r"$(0{,}09)^{\frac{3}{2}}$", r"$16^{\frac{5}{4}}$"], cols=3)
f.sub("Exponente racional negativo",
      r"Como en los enteros, el signo negativo del exponente indica el \textbf{inverso multiplicativo}. El resultado no se vuelve negativo.",
      formula=r"a^{-\frac{m}{n}}=\dfrac{1}{a^{\frac{m}{n}}}=\left(\dfrac{1}{a}\right)^{\frac{m}{n}}",
      ejemplos=[r"$27^{-\frac{2}{3}}=\dfrac{1}{\left(\sqrt[3]{27}\right)^2}=\dfrac{1}{3^2}=\ro{\dfrac{1}{9}}$", r"$\left(\dfrac{8}{27}\right)^{-\frac{1}{3}}=\left(\dfrac{27}{8}\right)^{\frac{1}{3}}=\ro{\dfrac{3}{2}}$",
                r"$16^{-\frac{1}{2}}=\dfrac{1}{4}=\ro{0{,}25}$"],
      instr="Calcular.",
      ejercicios=[r"$4^{-\frac{1}{2}}$", r"$8^{-\frac{2}{3}}$", r"$81^{-\frac{3}{4}}$", r"$\left(\dfrac{8}{27}\right)^{-\frac{2}{3}}$", r"$32^{-\frac{4}{5}}$",
                  r"$\left(\dfrac{1}{81}\right)^{-\frac{1}{4}}$", r"$100^{-\frac{3}{2}}$", r"$\left(\dfrac{9}{4}\right)^{-\frac{3}{2}}$", r"$125^{-\frac{1}{3}}$"], cols=3)
f.sub("De raíz a potencia",
      r"Toda raíz enésima se puede escribir como potencia de exponente racional: el índice va al denominador. Si la raíz está en un denominador, el exponente queda negativo.",
      formula=r"\sqrt[n]{a^m}=a^{\frac{m}{n}}\qquad\dfrac{1}{\sqrt[n]{a^m}}=a^{-\frac{m}{n}}",
      ejemplos=[r"$\sqrt[5]{x^3}=\ro{x^{\frac{3}{5}}}$", r"$\dfrac{1}{\sqrt{7}}=\ro{7^{-\frac{1}{2}}}$", r"$\sqrt[3]{2^6}=2^{\frac{6}{3}}=\ro{2^2}=4$"],
      instr="Escribir como potencia de exponente racional.",
      ejercicios=[r"$\sqrt{5}$", r"$\sqrt[3]{2^4}$", r"$\sqrt[4]{a^3}$", r"$\sqrt[7]{x}$", r"$\dfrac{1}{\sqrt[3]{10}}$", r"$\sqrt{a^5}$", r"$\sqrt[6]{3^2}$",
                  r"$\dfrac{1}{\sqrt[4]{b^3}}$", r"$\left(\sqrt[5]{y}\right)^2$", r"$\sqrt[3]{x^{-2}}$"], cols=3)
f.sub("De potencia a raíz",
      r"Una potencia de exponente racional se escribe como raíz: el denominador es el índice y el numerador el exponente del radicando. Conviene simplificar primero la fracción del exponente.",
      ejemplos=[r"$7^{\frac{2}{3}}=\ro{\sqrt[3]{7^2}}=\sqrt[3]{49}$", r"$5^{\frac{4}{6}}=5^{\frac{2}{3}}=\ro{\sqrt[3]{25}}$", r"$x^{-\frac{1}{2}}=\ro{\dfrac{1}{\sqrt{x}}}$"],
      instr="Escribir como raíz.",
      ejercicios=[r"$3^{\frac{1}{4}}$", r"$10^{\frac{2}{5}}$", r"$b^{\frac{5}{2}}$", r"$2^{\frac{3}{4}}$", r"$a^{\frac{1}{3}}$", r"$6^{-\frac{1}{2}}$", r"$x^{\frac{6}{9}}$",
                  r"$y^{\frac{7}{3}}$", r"$10^{-\frac{2}{5}}$", r"$m^{\frac{3}{8}}$"], cols=3)
f.sub("Propiedades con exponente racional",
      r"Se aplican las mismas propiedades de las potencias, operando los exponentes como fracciones (sumando, restando o multiplicando).",
      recuadro=("Propiedades:", r"a^{p}\cdot a^{q}=a^{p+q}\qquad a^{p}:a^{q}=a^{p-q}\qquad\left(a^{p}\right)^{q}=a^{p\cdot q}\qquad (ab)^p=a^pb^p"),
      ejemplos=[r"$2^{\frac{1}{2}}\cdot2^{\frac{3}{2}}=2^{\frac{1}{2}+\frac{3}{2}}=2^2=\ro{4}$", r"$\sqrt{2}\cdot\sqrt[3]{2}=2^{\frac{1}{2}+\frac{1}{3}}=\ro{2^{\frac{5}{6}}}=\sqrt[6]{32}$",
                r"$\dfrac{10^{\frac{3}{4}}\cdot10^{\frac{1}{2}}}{10^{\frac{1}{4}}}=10^{\frac{3}{4}+\frac{2}{4}-\frac{1}{4}}=\ro{10}$"],
      instr="Reducir a una sola potencia y calcular si es posible.",
      ejercicios=[r"$5^{\frac{1}{3}}\cdot5^{\frac{2}{3}}$", r"$3^{\frac{5}{2}}:3^{\frac{1}{2}}$", r"$7^{\frac{1}{4}}\cdot7^{\frac{3}{4}}$", r"$2^{\frac{5}{3}}:2^{\frac{2}{3}}$",
                  r"$\sqrt{3}\cdot\sqrt[4]{3}$", r"$\dfrac{\sqrt[3]{x^2}}{\sqrt{x}}$", r"$4^{\frac{1}{2}}\cdot9^{\frac{1}{2}}$", r"$\dfrac{5^{\frac{3}{2}}\cdot5^{\frac{1}{2}}}{5}$",
                  r"$\left(\dfrac{4}{9}\right)^{\frac{1}{2}}\cdot\left(\dfrac{27}{8}\right)^{\frac{1}{3}}$", r"$x^{\frac{2}{3}}\cdot x^{-\frac{1}{6}}$"], cols=2)
f.sub("Potencia de una potencia y raíz de una raíz",
      r"Al elevar una potencia de exponente racional se multiplican los exponentes. Una raíz de una raíz es una raíz cuyo índice es el producto de los índices.",
      formula=r"\left(a^{\frac{m}{n}}\right)^{\frac{p}{q}}=a^{\frac{m\cdot p}{n\cdot q}}\qquad\sqrt[m]{\sqrt[n]{a}}=\sqrt[m\cdot n]{a}=a^{\frac{1}{mn}}",
      ejemplos=[r"$\left(9^{\frac{3}{4}}\right)^{\frac{2}{3}}=9^{\frac{3}{4}\cdot\frac{2}{3}}=9^{\frac{1}{2}}=\ro{3}$", r"$\sqrt{\sqrt{256}}=\sqrt[4]{256}=\ro{4}$",
                r"$\sqrt{2\sqrt{2}}=\left(2\cdot2^{\frac12}\right)^{\frac12}=\left(2^{\frac32}\right)^{\frac12}=\ro{2^{\frac{3}{4}}}$"],
      instr="Reducir y calcular.",
      ejercicios=[r"$\left(16^{\frac{1}{2}}\right)^{\frac{3}{2}}$", r"$\left(25^{\frac{1}{4}}\right)^{2}$", r"$\left(8^{\frac{2}{3}}\right)^{\frac{3}{2}}$", r"$\sqrt[3]{\sqrt{64}}$",
                  r"$\sqrt{\sqrt[3]{729}}$", r"$\left(27^{-\frac{1}{2}}\right)^{\frac{2}{3}}$", r"$\sqrt[4]{\sqrt{x}}$", r"$\left(a^{\frac{3}{5}}\right)^{\frac{10}{3}}$",
                  r"$\sqrt{3\sqrt{3}}$", r"$\sqrt[3]{x\sqrt{x}}$"], cols=3)
f.sub("Comparación en la recta numérica",
      r"Para comparar potencias de exponente racional se pueden calcular, aproximar o escribir con igual base o igual índice. Ubicarlas en la recta numérica permite ver su orden.",
      extra=RECTA_RAICES,
      ejemplos=[r"$8^{\frac{1}{3}}=2$ y $2^{\frac{1}{2}}\approx1{,}41$, entonces $\ro{2^{\frac{1}{2}}<8^{\frac{1}{3}}}$.",
                r"$4^{\frac{1}{3}}$ y $2^{\frac{1}{2}}$: se elevan ambos a $6$: $(4^{\frac13})^6=16$ y $(2^{\frac12})^6=8$, entonces $\ro{2^{\frac{1}{2}}<4^{\frac{1}{3}}}$.",
                r"$27^{\frac{1}{3}}=3$ está entre $8^{\frac{1}{2}}\approx2{,}83$ y $16^{\frac{1}{2}}=4$."],
      instr="Escribir $<$, $>$ o $=$ (1 a 6) u ordenar de menor a mayor (7 y 8).",
      ejercicios=[r"$9^{\frac{1}{2}}\ \square\ 27^{\frac{1}{3}}$", r"$16^{\frac{1}{4}}\ \square\ 3^{\frac{1}{2}}$", r"$5^{\frac{1}{2}}\ \square\ 2$", r"$3^{\frac{1}{3}}\ \square\ 2^{\frac{1}{2}}$",
                  r"$32^{\frac{2}{5}}\ \square\ 8^{\frac{2}{3}}$", r"$10^{\frac{1}{2}}\ \square\ 3$", r"$4^{\frac{1}{2}},\ 8^{\frac{1}{2}},\ 27^{\frac{2}{3}},\ 16^{\frac{3}{4}}$",
                  r"$2^{\frac{1}{2}},\ 2^{\frac{1}{3}},\ 2^{\frac{3}{4}},\ 2$"], cols=2)
f.sub("Ecuaciones con potencias de exponente racional",
      r"Para despejar $x$ en $x^{\frac{m}{n}}=c$ (con $x>0$) se eleva a la fracción inversa $\dfrac{n}{m}$, porque $\left(x^{\frac{m}{n}}\right)^{\frac{n}{m}}=x$.",
      formula=r"x^{\frac{m}{n}}=c\quad\Longrightarrow\quad x=c^{\frac{n}{m}}",
      ejemplos=[r"$x^{\frac{1}{3}}=5\Rightarrow x=5^3=\ro{125}$", r"$x^{\frac{2}{3}}=9\Rightarrow x=9^{\frac{3}{2}}=3^3=\ro{27}$",
                r"$x^{-\frac{1}{2}}=\dfrac{1}{4}\Rightarrow x=\left(\dfrac{1}{4}\right)^{-2}=\ro{16}$"],
      instr="Resolver ($x>0$).",
      ejercicios=[r"$x^{\frac{1}{2}}=7$", r"$x^{\frac{1}{4}}=2$", r"$x^{\frac{3}{2}}=8$", r"$x^{\frac{2}{3}}=16$", r"$x^{\frac{3}{4}}=27$", r"$x^{-\frac{1}{3}}=\dfrac{1}{2}$",
                  r"$2x^{\frac{1}{2}}=10$", r"$x^{\frac{5}{2}}=32$", r"$x^{\frac{2}{5}}=4$", r"$x^{-\frac{3}{2}}=\dfrac{1}{8}$"], cols=3)
f.problemas(r"El área de un cuadrado es $A$ cm$^2$ y su lado es $A^{\frac{1}{2}}$. Si el área es $\dfrac{49}{4}$ cm$^2$, ¿cuánto mide el lado?",
            [r"Se pide el lado del cuadrado.", r"Dato: $A=\dfrac{49}{4}$ cm$^2$; lado $=A^{\frac{1}{2}}$.",
             r"$\left(\dfrac{49}{4}\right)^{\frac{1}{2}}=\dfrac{\sqrt{49}}{\sqrt{4}}=\dfrac{7}{2}=3{,}5$ cm.",
             r"$3{,}5^2=12{,}25=\dfrac{49}{4}$ \checkmark. El lado mide \ro{$3{,}5$ cm}."],
            [r"El volumen de un cubo es $343$ cm$^3$. Calcula su arista usando $V^{\frac{1}{3}}$.",
             r"Si $x^{\frac{2}{3}}=9$, ¿cuánto vale $x$? (Considera $x>0$.)",
             r"Ordena de menor a mayor: $4^{\frac{1}{2}}$, \ $8^{\frac{1}{3}}$, \ $27^{\frac{2}{3}}$, \ $16^{\frac{3}{4}}$.",
             r"Una colonia crece según $N=100\cdot4^{\frac{t}{2}}$ ($t$ en horas). ¿Cuántos individuos hay a las $3$ horas?",
             r"Según la tercera ley de Kepler, $T=a^{\frac{3}{2}}$ ($T$ en años, $a$ en unidades astronómicas). ¿Cuánto tarda en orbitar un planeta con $a=4$?",
             r"Una esfera de volumen $V$ tiene radio proporcional a $V^{\frac{1}{3}}$. Si el volumen se multiplica por $8$, ¿por cuánto se multiplica el radio?",
             r"Una sustancia decae según $m=64\cdot2^{-\frac{t}{3}}$ gramos ($t$ en días). ¿Cuánta masa queda a los $6$ y a los $9$ días?",
             r"\desafio Escribe $\sqrt{2\sqrt{2}}$ como una sola potencia de base $2$."])
f.guardar("ficha_2m_potencias_racionales")
