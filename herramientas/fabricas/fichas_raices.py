"""Fichas ampliadas (v3): raíz cuadrada 8° · raíces enésimas 2°M · números reales 2°M · logaritmos 2°M.
Cada ficha: 8 a 13 subtemas, 2 a 4 ejemplos resueltos y 8 a 10 ejercicios por subtema."""
from ficha import Ficha

CUADRADOS = r"""\begin{center}\begin{tikzpicture}[scale=0.38]
\foreach \n/\x in {1/0,2/2.5,3/6,4/10.5} {\foreach \i in {1,...,\n} \foreach \j in {1,...,\n} \draw[fill=mpazul!15] (\x+\i-1,\j-1) rectangle +(1,1);
\pgfmathtruncatemacro{\a}{\n*\n} \node[below] at (\x+\n/2,-0.2) {\small $\sqrt{\a}=\n$};}
\end{tikzpicture}\end{center}"""

LADO_AREA = r"""\begin{center}\begin{tikzpicture}[scale=0.42]
\draw[fill=mpazul!12] (0,0) rectangle (6,6); \node at (3,3) {$A=36$ cm$^2$};
\draw[<->,mprojo] (0,-0.5)--(6,-0.5) node[midway,below]{\small lado $=\sqrt{36}=6$ cm};
\begin{scope}[xshift=10cm]\draw[fill=mprojo!10] (0,0) rectangle (4.5,4.5); \node at (2.25,2.25) {$A=20$ cm$^2$};
\draw[<->,mpazul] (0,-0.5)--(4.5,-0.5) node[midway,below]{\small lado $=\sqrt{20}\approx4{,}5$ cm};\end{scope}
\end{tikzpicture}\end{center}"""

RECTA_RAIZ = r"""\begin{center}\begin{tikzpicture}[scale=1.6]
\draw[<->] (-0.3,0)--(3.3,0); \foreach \x in {0,1,2,3} \draw (\x,0.06)--(\x,-0.06) node[below]{$\x$};
\draw[thick,mpazul] (0,0)--(1,0)--(1,1)--cycle; \node[right,font=\small] at (1,0.5) {$1$};
\draw[mprojo,dashed] (1,1) arc (45:0:1.4142); \fill[mprojo] (1.4142,0) circle (0.03) node[above right]{$\sqrt{2}$};
\node[mpazul,above left,font=\small] at (0.5,0.5) {$\sqrt{2}$};
\end{tikzpicture}\end{center}"""

RECTA_SQ5 = r"""\begin{center}\begin{tikzpicture}[scale=1.5]
\draw[<->] (-0.3,0)--(3.3,0); \foreach \x in {0,1,2,3} \draw (\x,0.06)--(\x,-0.06) node[below]{$\x$};
\draw[thick,mpazul] (0,0)--(2,0)--(2,1)--cycle; \node[right,font=\small] at (2,0.5) {$1$};
\draw[mprojo,dashed] (2,1) arc (26.565:0:2.2361); \fill[mprojo] (2.2361,0) circle (0.03) node[above right]{$\sqrt{5}$};
\node[mpazul,above left,font=\small] at (1,0.5) {$\sqrt{5}$};
\end{tikzpicture}\end{center}"""

def _espiral():
    from math import atan, sqrt, degrees
    t = [r"\begin{center}\begin{tikzpicture}[scale=1.1]"]
    ang = 0.0
    for n in range(1, 8):
        r, rr = sqrt(n), sqrt(n + 1)
        nxt = ang + degrees(atan(1 / r))
        t.append(f"\\draw[fill=mpazul!{8 + 6 * n}] (0,0)--({ang:.2f}:{r:.3f})--({nxt:.2f}:{rr:.3f})--cycle;")
        t.append(f"\\node[font=\\scriptsize,mprojo] at ({(ang + nxt) / 2:.2f}:{0.62 * rr:.3f}) {{$\\sqrt{{{n + 1}}}$}};")
        ang = nxt
    t.append(r"\end{tikzpicture}\end{center}")
    return "\n".join(t)


ESPIRAL = _espiral()

CONJUNTOS = r"""\begin{center}\begin{tikzpicture}
\draw[thick,fill=mpazul!5] (0,0) rectangle (8,3.3); \node at (7.6,3) {$\mathbb{R}$};
\draw[fill=mpazul!12] (0.2,0.2) rectangle (5.4,3.1); \node at (5.0,2.8) {$\mathbb{Q}$};
\draw[fill=mpazul!22] (0.4,0.4) rectangle (3.6,2.6); \node at (3.25,2.3) {$\mathbb{Z}$};
\draw[fill=mpazul!35] (0.6,0.6) rectangle (2.2,1.9); \node at (1.95,1.65) {$\mathbb{N}$};
\node[font=\small] at (1.2,1.1) {$1,\,7$}; \node[font=\small] at (2.9,1.2) {$-4$}; \node[font=\small] at (4.5,1.2) {$\frac{3}{5}$};
\node[mprojo] at (5.7,1.9) {$\mathbb{I}$}; \node[font=\small] at (6.7,1.2) {$\sqrt{2},\ \pi$};
\end{tikzpicture}\end{center}"""

def _encaje():
    X = lambda v: f"{(v - 1.35) * 60:.2f}"
    t = [r"\begin{center}\begin{tikzpicture}", f"\\draw[<->] (0,0)--({X(1.5)},0);"]
    for v, l in [(1.4, "1{,}4"), (1.41, "1{,}41"), (1.42, "1{,}42"), (1.5, "1{,}5")]:
        t.append(f"\\draw ({X(v)},0.08)--({X(v)},-0.08) node[below,font=\\scriptsize]{{${l}$}};")
    t.append(f"\\fill[mprojo] ({X(2 ** 0.5)},0) circle (1.5pt) node[above,font=\\small]{{$\\sqrt2$}};")
    t.append(f"\\draw[mpazul,thick] ({X(1.41)},0.5)--({X(1.42)},0.5) node[right,font=\\scriptsize]{{$1{{,}}41<\\sqrt2<1{{,}}42$}};")
    t.append(r"\end{tikzpicture}\end{center}")
    return "\n".join(t)


ENCAJE = _encaje()

LOG_GRAF = r"""\begin{center}\begin{tikzpicture}[scale=0.62]
\draw[->] (-0.3,0)--(8.6,0) node[right]{\small $x$}; \draw[->] (0,-2.6)--(0,3.4) node[above]{\small $y$};
\foreach \x in {1,2,4,8} \draw (\x,0.08)--(\x,-0.08) node[below,font=\scriptsize]{$\x$};
\foreach \y in {-2,-1,1,2,3} \draw (0.08,\y)--(-0.08,\y) node[left,font=\scriptsize]{$\y$};
\draw[mpazul,thick,domain=0.17:8.4,samples=60] plot (\x,{ln(\x)/ln(2)}); \node[mpazul,font=\small] at (7.2,2.4) {$y=\log_2x$};
\foreach \x/\y in {0.25/-2,0.5/-1,1/0,2/1,4/2,8/3} \fill[mprojo] (\x,\y) circle (2pt);
\end{tikzpicture}\end{center}"""

OA1_2M = (r"Realizar cálculos y estimaciones que involucren operaciones con números reales:\begin{itemize}"
          r"\item utilizando la descomposición de raíces y las propiedades de las raíces;\item combinando raíces con números racionales;"
          r"\item resolviendo problemas que involucren estas operaciones en contextos diversos.\end{itemize}")
OA2_2M = (r"Mostrar que comprenden las relaciones entre potencias, raíces enésimas y logaritmos:\begin{itemize}"
          r"\item comparando representaciones de potencias de exponente racional con raíces enésimas en la recta numérica;"
          r"\item convirtiendo raíces enésimas a potencias de exponente racional y viceversa;"
          r"\item describiendo la relación entre potencias y logaritmos;"
          r"\item resolviendo problemas rutinarios y no rutinarios que involucren potencias, logaritmos y raíces enésimas.\end{itemize}")

# ======================================================================= 8° raíz cuadrada
f = Ficha(r"$8^\circ$ Básico", "Raíz cuadrada", "4",
          r"Mostrar que comprenden las raíces cuadradas de números naturales:\begin{itemize}\item estimándolas de manera intuitiva;"
          r"\item representándolas de manera concreta, pictórica y simbólica;\item aplicándolas en situaciones geométricas y en la vida diaria.\end{itemize}",
          r"$8^\circ$ básico",
          ["Reconocen cuadrados perfectos y relacionan la raíz cuadrada con el lado de un cuadrado de área dada.",
           "Calculan raíces cuadradas exactas, también de números grandes mediante descomposición en factores primos.",
           "Estiman raíces no exactas entre dos naturales consecutivos y las aproximan a la décima.",
           "Ubican raíces cuadradas en la recta numérica.",
           "Aplican propiedades de la raíz cuadrada y calculan operaciones combinadas.",
           "Resuelven problemas geométricos y cotidianos con raíces cuadradas."],
          r"La \textbf{raíz cuadrada} de un número $a\ge0$ es el número $b\ge0$ que elevado al cuadrado da $a$.\[\sqrt{a}=b\quad\Longleftrightarrow\quad b^2=a\]",
          r"$\sqrt{49}=7$ porque $7^2=49$.",
          oa_guia=r"Calcular y estimar raíces cuadradas de números naturales, representándolas de forma pictórica y aplicándolas en situaciones geométricas y cotidianas.")
f.sub("Cuadrados perfectos", r"Un \textbf{cuadrado perfecto} es el cuadrado de un natural: $1,4,9,16,25,\dots$ Se pueden ordenar como cuadrados de puntos o de baldosas.",
      extra=CUADRADOS, formula=r"n^2=n\cdot n:\qquad 1,\ 4,\ 9,\ 16,\ 25,\ 36,\ 49,\ 64,\ 81,\ 100,\ 121,\ 144,\dots",
      ejemplos=[r"$196$ es cuadrado perfecto porque $14^2=\ro{196}$.", r"$50$ \ro{no} es cuadrado perfecto: $7^2=49$ y $8^2=64$.",
                r"La última cifra de un cuadrado perfecto nunca es $2,3,7$ u $8$: $\ro{378}$ no es cuadrado perfecto."],
      instr="Indicar si es cuadrado perfecto; si lo es, escribirlo como $n^2$.",
      ejercicios=[r"$64$", r"$90$", r"$169$", r"$200$", r"$225$", r"$289$", r"$300$", r"$400$", r"$1{.}000$", r"$2{.}500$"], cols=3)
f.sub("La raíz cuadrada como lado de un cuadrado",
      r"Si un cuadrado tiene área $A$, su lado mide $\sqrt{A}$. Si $A$ no es cuadrado perfecto, el lado existe igual, pero no es un número natural.",
      extra=LADO_AREA,
      ejemplos=[r"Un cuadrado de $81$ cm$^2$ tiene lado $\sqrt{81}=\ro{9}$ cm.", r"Con $25$ baldosas cuadradas iguales se arma un cuadrado de $\sqrt{25}=\ro{5}$ baldosas por lado.",
                r"Con $30$ baldosas \ro{no} se puede armar un cuadrado completo: $5^2=25<30<36=6^2$."],
      instr="Calcular el lado del cuadrado o responder.",
      ejercicios=[r"Área $16$ cm$^2$", r"Área $121$ m$^2$", r"Área $400$ cm$^2$", r"Área $1$ m$^2$", r"Área $10{.}000$ m$^2$", r"Área $625$ cm$^2$",
                  r"¿Se puede armar un cuadrado con $48$ fichas?", r"¿Y con $144$ fichas?", r"¿Cuántas fichas faltan a $40$ para armar un cuadrado?"], cols=3)
f.sub("La raíz cuadrada como operación inversa",
      r"Elevar al cuadrado y sacar raíz cuadrada son operaciones \textbf{inversas}: una deshace a la otra (para números no negativos).",
      formula=r"\sqrt{a^2}=a\qquad\left(\sqrt{a}\right)^2=a\qquad(a\ge0)",
      ejemplos=[r"$\sqrt{13^2}=\ro{13}$", r"$\left(\sqrt{7}\right)^2=\ro{7}$", r"$\sqrt{81}=9$ (no $-9$): la raíz cuadrada es siempre \ro{no negativa}, aunque $(-9)^2=81$."],
      instr="Calcular.",
      ejercicios=[r"$\sqrt{36}$", r"$\sqrt{8^2}$", r"$\left(\sqrt{11}\right)^2$", r"$\sqrt{0}$", r"$\sqrt{1}$", r"$\left(\sqrt{5}\right)^2+\sqrt{5^2}$",
                  r"$\sqrt{100}$", r"$\sqrt{20^2}$", r"$\left(\sqrt{3}\right)^2\cdot\left(\sqrt{3}\right)^2$", r"$\sqrt{144}-\sqrt{12^2}$"], cols=3)
f.sub("Raíz cuadrada de números grandes",
      r"Se descompone el número en factores primos y se agrupan de a pares iguales: de cada par sale un factor fuera de la raíz.",
      formula=r"\sqrt{p^2\cdot q^2}=p\cdot q",
      ejemplos=[r"$\sqrt{3{.}600}=\sqrt{36\cdot100}=6\cdot10=\ro{60}$", r"$\sqrt{1{.}764}=\sqrt{2^2\cdot3^2\cdot7^2}=2\cdot3\cdot7=\ro{42}$",
                r"$\sqrt{576}=\sqrt{2^6\cdot3^2}=2^3\cdot3=\ro{24}$"],
      instr="Calcular usando la descomposición en factores primos.",
      ejercicios=[r"$\sqrt{324}$", r"$\sqrt{441}$", r"$\sqrt{784}$", r"$\sqrt{900}$", r"$\sqrt{1{.}296}$", r"$\sqrt{2{.}025}$", r"$\sqrt{4{.}900}$",
                  r"$\sqrt{1{.}225}$", r"$\sqrt{10{.}000}$", r"$\sqrt{3{.}136}$"], cols=3)
f.sub("Estimación de raíces no exactas",
      r"Si un número no es cuadrado perfecto, su raíz está entre las raíces de los cuadrados perfectos más cercanos.",
      formula=r"a^2<n<b^2\quad\Longrightarrow\quad a<\sqrt{n}<b",
      ejemplos=[r"$\sqrt{30}$: \ $25<30<36$, entonces $\ro{5<\sqrt{30}<6}$, más cerca de $5$.",
                r"$\sqrt{99}$: \ $81<99<100$, entonces $\ro{9<\sqrt{99}<10}$, muy cerca de $10$.",
                r"$\sqrt{150}$: \ $144<150<169$, entonces $\ro{12<\sqrt{150}<13}$."],
      instr="Indicar entre qué naturales consecutivos está cada raíz y a cuál está más cerca.",
      ejercicios=[r"$\sqrt{10}$", r"$\sqrt{50}$", r"$\sqrt{70}$", r"$\sqrt{90}$", r"$\sqrt{150}$", r"$\sqrt{200}$", r"$\sqrt{3}$", r"$\sqrt{27}$",
                  r"$\sqrt{115}$", r"$\sqrt{620}$"], cols=3)
f.sub("Aproximación a la décima",
      r"Después de ubicar la raíz entre dos naturales, se prueba con decimales (\textbf{tanteo}) elevando al cuadrado hasta encerrarla entre dos décimas.",
      ejemplos=[r"$\sqrt{20}$: $4^2=16$ y $5^2=25$. Probamos $4{,}4^2=19{,}36$ y $4{,}5^2=20{,}25$: entonces $\ro{4{,}4<\sqrt{20}<4{,}5}$, $\sqrt{20}\approx4{,}5$.",
                r"$\sqrt{2}$: $1{,}4^2=1{,}96$ y $1{,}5^2=2{,}25$, entonces $\sqrt2\approx\ro{1{,}4}$.",
                r"$\sqrt{60}$: $7{,}7^2=59{,}29$ y $7{,}8^2=60{,}84$, entonces $\sqrt{60}\approx\ro{7{,}7}$ (más cerca de $7{,}7$)."],
      instr="Aproximar a la décima por tanteo (sin calculadora).",
      ejercicios=[r"$\sqrt{5}$", r"$\sqrt{8}$", r"$\sqrt{12}$", r"$\sqrt{18}$", r"$\sqrt{30}$", r"$\sqrt{40}$", r"$\sqrt{55}$", r"$\sqrt{75}$"], cols=4)
f.sub("Raíces cuadradas en la recta numérica",
      r"Una raíz no exacta se ubica entre los naturales que la encierran. También puede construirse con la diagonal de un cuadrado y trasladarse con un compás.",
      extra=RECTA_RAIZ,
      ejemplos=[r"$\sqrt{2}$ es la diagonal de un cuadrado de lado $1$: con el compás se lleva a la recta y queda entre $1$ y $2$.",
                r"$\sqrt{7}$ está entre $2$ y $3$, más cerca de $3$ porque $7$ está más cerca de $9$ que de $4$.",
                r"Orden: $\sqrt{5}<\sqrt{8}<3<\sqrt{10}$, porque $5<8<9<10$."],
      instr="Ubicar en una recta numérica (1 a 4) u ordenar de menor a mayor (5 a 8).",
      ejercicios=[r"$\sqrt{3}$", r"$\sqrt{6}$", r"$\sqrt{15}$", r"$\sqrt{24}$", r"$\sqrt{12},\ 3,\ \sqrt{8},\ 4$", r"$\sqrt{50},\ 7{,}5,\ \sqrt{40},\ 6$",
                  r"$\sqrt{17},\ \sqrt{26},\ 5,\ 4$", r"$\sqrt{99},\ 10,\ \sqrt{80},\ 9{,}5$"], cols=2)
f.sub("Raíz cuadrada de fracciones y decimales",
      r"Se calcula la raíz del numerador y la del denominador. Un decimal se transforma primero a fracción decimal.",
      formula=r"\sqrt{\dfrac{a}{b}}=\dfrac{\sqrt{a}}{\sqrt{b}}",
      ejemplos=[r"$\sqrt{\dfrac{25}{64}}=\ro{\dfrac{5}{8}}$", r"$\sqrt{0{,}49}=\sqrt{\dfrac{49}{100}}=\ro{0{,}7}$", r"$\sqrt{1{,}44}=\sqrt{\dfrac{144}{100}}=\ro{1{,}2}$"],
      instr="Calcular.",
      ejercicios=[r"$\sqrt{\dfrac{9}{16}}$", r"$\sqrt{\dfrac{100}{49}}$", r"$\sqrt{\dfrac{1}{81}}$", r"$\sqrt{0{,}36}$", r"$\sqrt{0{,}01}$", r"$\sqrt{2{,}25}$",
                  r"$\sqrt{0{,}0004}$", r"$\sqrt{\dfrac{121}{144}}$", r"$\sqrt{6{,}25}$"], cols=3)
f.sub("Propiedades de la raíz cuadrada",
      r"La raíz de un producto es el producto de las raíces, y la raíz de un cociente es el cociente de las raíces. Pero la raíz \textbf{no} se distribuye en sumas ni restas.",
      formula=r"\sqrt{a\cdot b}=\sqrt{a}\cdot\sqrt{b}\qquad\sqrt{a:b}=\sqrt{a}:\sqrt{b}\qquad\sqrt{a+b}\neq\sqrt{a}+\sqrt{b}",
      ejemplos=[r"$\sqrt{4\cdot25}=\sqrt4\cdot\sqrt{25}=2\cdot5=\ro{10}$", r"$\sqrt{2}\cdot\sqrt{8}=\sqrt{16}=\ro{4}$",
                r"$\sqrt{9+16}=\sqrt{25}=5$, pero $\sqrt9+\sqrt{16}=3+4=7$: \ro{no son iguales}."],
      instr="Calcular aplicando propiedades.",
      ejercicios=[r"$\sqrt{9\cdot49}$", r"$\sqrt{3}\cdot\sqrt{12}$", r"$\sqrt{5}\cdot\sqrt{20}$", r"$\sqrt{900:36}$", r"$\dfrac{\sqrt{72}}{\sqrt{2}}$",
                  r"$\sqrt{36+64}$", r"$\sqrt{36}+\sqrt{64}$", r"$\sqrt{169-25}$", r"$\sqrt{2}\cdot\sqrt{3}\cdot\sqrt{6}$", r"$\sqrt{16\cdot81\cdot100}$"], cols=3)
f.sub("Operaciones combinadas con raíces",
      r"La raíz se calcula antes que las multiplicaciones y sumas, como las potencias. Lo que está bajo la raíz se calcula primero (actúa como paréntesis).",
      ejemplos=[r"$3\cdot\sqrt{49}-2^3=3\cdot7-8=\ro{13}$", r"$\sqrt{5^2-4^2}=\sqrt{25-16}=\sqrt9=\ro{3}$", r"$\dfrac{\sqrt{81}+\sqrt{9}}{\sqrt{16}}=\dfrac{9+3}{4}=\ro{3}$"],
      instr="Calcular.",
      ejercicios=[r"$\sqrt{25}+\sqrt{144}$", r"$\sqrt{100}-\sqrt{36}$", r"$2\cdot\sqrt{64}+1$", r"$\sqrt{3^2+4^2}$", r"$\sqrt{13^2-12^2}$", r"$(\sqrt{49}-\sqrt{4})^2$",
                  r"$\sqrt{2^6}$", r"$\sqrt{121}:\sqrt{1}+\sqrt{0}$", r"$\dfrac{\sqrt{400}}{\sqrt{25}}-\sqrt{4}$", r"$10-\sqrt{10^2-8^2}$"], cols=3)
f.sub("Raíces en situaciones geométricas",
      r"Cuando se conoce el área de un cuadrado, la raíz da el lado; con el lado se obtienen el perímetro, la diagonal o la cantidad de piezas por lado.",
      formula=r"\text{lado}=\sqrt{A}\qquad P=4\sqrt{A}",
      ejemplos=[r"Un huerto cuadrado de $64$ m$^2$ tiene lado $8$ m y perímetro $4\cdot8=\ro{32}$ m.",
                r"Un cuadrado de $50$ cm$^2$ tiene lado $\sqrt{50}\approx\ro{7{,}1}$ cm (porque $7{,}1^2=50{,}41$).",
                r"Dos cuadrados de áreas $9$ y $16$ cm$^2$ unidos por un lado forman un rectángulo de $3+4=\ro{7}$ cm de largo."],
      instr="Resolver.",
      ejercicios=[r"Perímetro de un cuadrado de área $81$ cm$^2$.", r"Lado de un cuadrado de área $2{,}25$ m$^2$.", r"Área de un cuadrado de perímetro $36$ cm.",
                  r"Perímetro de un cuadrado de área $1{.}600$ m$^2$.", r"Lado aproximado (a la décima) de un cuadrado de área $30$ m$^2$.",
                  r"Cuadrado formado por $4$ cuadrados de $25$ cm$^2$: ¿cuánto mide su lado?", r"Área del cuadrado si su lado se duplica (área inicial $49$ cm$^2$).",
                  r"¿Cuántos metros de cerco necesita un corral cuadrado de $121$ m$^2$?"], cols=1)
f.problemas(r"Un terreno cuadrado tiene $196$ m$^2$ de área. ¿Cuántos metros de malla se necesitan para cercarlo?",
            [r"Se pide el perímetro del terreno.", r"Dato: área $196$ m$^2$.",
             r"Lado: $\sqrt{196}=14$ m. Perímetro: $4\cdot14=56$ m.", r"$14^2=196$ \checkmark. Se necesitan \ro{$56$ m} de malla."],
            [r"Una cerámica cuadrada tiene $900$ cm$^2$ de área. ¿Cuánto mide su lado?",
             r"Un tablero de ajedrez tiene $64$ casillas cuadradas. ¿Cuántas casillas tiene por lado?",
             r"Sin calculadora, ¿qué es mayor: $\sqrt{80}$ o $9$? Justifica.",
             r"Un cuadrado tiene área $50$ cm$^2$. Estima su lado con un decimal.",
             r"En el patio de un colegio se ordenan $324$ estudiantes formando un cuadrado. ¿Cuántos estudiantes hay por fila?",
             r"Una plaza cuadrada de $2{.}500$ m$^2$ se rodea con árboles cada $5$ m. ¿Cuántos árboles se necesitan?",
             r"Las áreas de dos cuadrados son $36$ cm$^2$ y $100$ cm$^2$. ¿Cuántas veces mayor es el lado del segundo?",
             r"\desafio El área de un cuadrado es el doble de la de otro de lado $5$ cm. ¿Su lado mide $10$ cm? Explica y estima la medida correcta."])
f.guardar("ficha_8b_raiz_cuadrada")

# ======================================================================= 2°M raíces enésimas
f = Ficha(r"$2^\circ$ Medio", "Raíces enésimas", "1", OA1_2M, r"$2^\circ$ medio",
          ["Calculan raíces enésimas exactas e identifican cuándo existen en $\\mathbb{R}$.",
           "Aplican las propiedades de las raíces para multiplicar, dividir y simplificar.",
           "Descomponen raíces y agregan factores a una raíz para compararlas.",
           "Suman y restan raíces semejantes y multiplican expresiones con raíces.",
           "Racionalizan denominadores con monomios y binomios.",
           "Estiman el valor de expresiones que combinan raíces con números racionales y resuelven problemas."],
          r"La \textbf{raíz enésima} de $a$ es el número $b$ que elevado a $n$ da $a$. Se llama \textbf{índice} a $n$ y \textbf{radicando} a $a$.\[\sqrt[n]{a}=b\quad\Longleftrightarrow\quad b^n=a\]"
          r"Si $n$ es par, el radicando debe ser $\ge0$; si $n$ es impar, puede ser negativo.",
          r"$\sqrt[3]{-8}=-2$ \ ; \ $\sqrt[4]{81}=3$ \ ; \ $\sqrt{-4}\notin\mathbb{R}$",
          oa_guia=r"Operar con raíces enésimas aplicando sus propiedades: simplificar, reducir raíces semejantes, racionalizar y estimar resultados.")
f.sub("Cálculo de raíces enésimas",
      r"Se busca el número que elevado al índice da el radicando. Ayuda conocer las potencias más usadas.",
      recuadro=("Recordemos que:", r"2^5=32\quad 2^6=64\quad 2^{10}=1{.}024\quad 3^4=81\quad 3^5=243\quad 4^3=64\quad 5^3=125\quad 5^4=625"),
      ejemplos=[r"$\sqrt[5]{243}=\ro{3}$", r"$\sqrt[3]{-\dfrac{27}{64}}=\ro{-\dfrac{3}{4}}$", r"$\sqrt[4]{-1}$ \ro{no existe} en $\mathbb{R}$."],
      instr="Calcular, si existe en $\\mathbb{R}$.",
      ejercicios=[r"$\sqrt[3]{125}$", r"$\sqrt[4]{16}$", r"$\sqrt[5]{-32}$", r"$\sqrt[6]{729}$", r"$\sqrt[3]{0{,}008}$", r"$\sqrt[4]{-81}$", r"$\sqrt[3]{-\dfrac{1}{1000}}$",
                  r"$\sqrt[10]{1{.}024}$", r"$\sqrt[7]{-1}$", r"$\sqrt[4]{\dfrac{16}{625}}$"], cols=3)
f.sub("Raíz de una potencia",
      r"Si el exponente del radicando es múltiplo del índice, la raíz es exacta: se divide el exponente por el índice. Con índice par y base negativa el resultado es el valor absoluto.",
      formula=r"\sqrt[n]{a^{m}}=a^{\frac{m}{n}}\qquad\sqrt[n]{a^n}=\begin{cases}a & n\text{ impar}\\ |a| & n\text{ par}\end{cases}",
      ejemplos=[r"$\sqrt[3]{5^6}=5^{2}=\ro{25}$", r"$\sqrt{(-7)^2}=|-7|=\ro{7}$", r"$\sqrt[4]{x^{12}}=\ro{x^3}$ \ (con $x\ge0$)"],
      instr="Calcular o reducir (considera las letras positivas).",
      ejercicios=[r"$\sqrt{3^4}$", r"$\sqrt[3]{2^9}$", r"$\sqrt[4]{10^8}$", r"$\sqrt{(-5)^2}$", r"$\sqrt[3]{(-4)^3}$", r"$\sqrt[5]{a^{10}}$", r"$\sqrt{x^6}$",
                  r"$\sqrt[3]{8a^3}$", r"$\sqrt[4]{16b^8}$", r"$\sqrt{25x^2y^4}$"], cols=3)
f.sub("Multiplicación de raíces de igual índice",
      r"Las raíces de igual índice se multiplican juntando los radicandos en una sola raíz. También se usa al revés, para separar.",
      formula=r"\sqrt[n]{a}\cdot\sqrt[n]{b}=\sqrt[n]{a\cdot b}",
      ejemplos=[r"$\sqrt{2}\cdot\sqrt{18}=\sqrt{36}=\ro{6}$", r"$\sqrt[3]{4}\cdot\sqrt[3]{16}=\sqrt[3]{64}=\ro{4}$", r"$2\sqrt{3}\cdot5\sqrt{6}=10\sqrt{18}=10\cdot3\sqrt2=\ro{30\sqrt{2}}$"],
      instr="Calcular o reducir.",
      ejercicios=[r"$\sqrt{3}\cdot\sqrt{12}$", r"$\sqrt{5}\cdot\sqrt{45}$", r"$\sqrt[3]{9}\cdot\sqrt[3]{3}$", r"$\sqrt[3]{2}\cdot\sqrt[3]{32}$", r"$\sqrt{2}\cdot\sqrt{3}\cdot\sqrt{6}$",
                  r"$3\sqrt{2}\cdot4\sqrt{8}$", r"$\sqrt[4]{8}\cdot\sqrt[4]{2}$", r"$\sqrt{7}\cdot\sqrt{14}$", r"$\sqrt[5]{4}\cdot\sqrt[5]{8}$", r"$\left(2\sqrt{5}\right)^2$"], cols=3)
f.sub("División de raíces de igual índice",
      r"Las raíces de igual índice se dividen juntando los radicandos en una fracción bajo una sola raíz.",
      formula=r"\dfrac{\sqrt[n]{a}}{\sqrt[n]{b}}=\sqrt[n]{\dfrac{a}{b}}\qquad(b\neq0)",
      ejemplos=[r"$\dfrac{\sqrt[3]{54}}{\sqrt[3]{2}}=\sqrt[3]{27}=\ro{3}$", r"$\dfrac{\sqrt{75}}{\sqrt{3}}=\sqrt{25}=\ro{5}$", r"$\sqrt{\dfrac{7}{25}}=\dfrac{\sqrt7}{\sqrt{25}}=\ro{\dfrac{\sqrt{7}}{5}}$"],
      instr="Calcular o reducir.",
      ejercicios=[r"$\dfrac{\sqrt{72}}{\sqrt{2}}$", r"$\dfrac{\sqrt{48}}{\sqrt{3}}$", r"$\dfrac{\sqrt[3]{250}}{\sqrt[3]{2}}$", r"$\dfrac{\sqrt[4]{162}}{\sqrt[4]{2}}$",
                  r"$\dfrac{6\sqrt{20}}{3\sqrt{5}}$", r"$\sqrt{\dfrac{3}{49}}$", r"$\dfrac{\sqrt[3]{-24}}{\sqrt[3]{3}}$", r"$\dfrac{\sqrt{50}}{\sqrt{8}}$", r"$\dfrac{\sqrt{2}\cdot\sqrt{30}}{\sqrt{15}}$"], cols=3)
f.sub("Descomposición (simplificación) de raíces",
      r"Se descompone el radicando buscando factores que sean potencias del índice, y se extraen de la raíz.",
      formula=r"\sqrt[n]{a^n\cdot b}=a\sqrt[n]{b}",
      ejemplos=[r"$\sqrt{50}=\sqrt{25\cdot2}=\ro{5\sqrt{2}}$", r"$\sqrt[3]{54}=\sqrt[3]{27\cdot2}=\ro{3\sqrt[3]{2}}$", r"$\sqrt{72}=\sqrt{36\cdot2}=\ro{6\sqrt{2}}$ \ (conviene buscar el mayor cuadrado)"],
      instr="Simplificar.",
      ejercicios=[r"$\sqrt{12}$", r"$\sqrt{75}$", r"$\sqrt{98}$", r"$\sqrt[3]{16}$", r"$\sqrt[3]{250}$", r"$\sqrt{180}$", r"$\sqrt{200}$", r"$\sqrt[4]{48}$",
                  r"$\sqrt[3]{-81}$", r"$\sqrt{x^3}$ \ ($x\ge0$)"], cols=3)
f.sub("Introducción de factores en una raíz",
      r"Un factor que multiplica a una raíz se puede ``entrar'' elevándolo al índice. Sirve para comparar raíces.",
      formula=r"a\sqrt[n]{b}=\sqrt[n]{a^n\cdot b}\qquad(a\ge0)",
      ejemplos=[r"$3\sqrt{2}=\sqrt{9\cdot2}=\ro{\sqrt{18}}$", r"$2\sqrt[3]{5}=\sqrt[3]{8\cdot5}=\ro{\sqrt[3]{40}}$",
                r"¿Qué es mayor, $4\sqrt{3}$ o $5\sqrt{2}$? \ $\sqrt{48}$ y $\sqrt{50}$: $\ro{5\sqrt{2}>4\sqrt{3}}$."],
      instr="Introducir el factor en la raíz (1 a 6) o comparar (7 a 9).",
      ejercicios=[r"$2\sqrt{3}$", r"$5\sqrt{2}$", r"$3\sqrt[3]{2}$", r"$10\sqrt{5}$", r"$2\sqrt[4]{3}$", r"$\dfrac{1}{2}\sqrt{8}$",
                  r"$3\sqrt{5}\ \square\ 2\sqrt{11}$", r"$2\sqrt[3]{3}\ \square\ 3\sqrt[3]{1}$", r"$6\sqrt{2}\ \square\ 4\sqrt{5}$"], cols=3)
f.sub("Adición y sustracción de raíces",
      r"Solo se pueden sumar o restar \textbf{raíces semejantes}: igual índice e igual radicando. Muchas veces hay que simplificar primero.",
      formula=r"p\sqrt[n]{a}+q\sqrt[n]{a}=(p+q)\sqrt[n]{a}",
      ejemplos=[r"$3\sqrt{5}+4\sqrt{5}=\ro{7\sqrt{5}}$", r"$\sqrt{12}+\sqrt{27}=2\sqrt{3}+3\sqrt{3}=\ro{5\sqrt{3}}$",
                r"$\sqrt{8}+\sqrt{3}-\sqrt{2}=2\sqrt2-\sqrt2+\sqrt3=\ro{\sqrt{2}+\sqrt{3}}$ \ (no se reduce más)"],
      instr="Reducir.",
      ejercicios=[r"$5\sqrt{2}-2\sqrt{2}+\sqrt{2}$", r"$\sqrt{8}+\sqrt{18}$", r"$\sqrt{75}-\sqrt{12}$", r"$2\sqrt{20}+\sqrt{45}-\sqrt{5}$", r"$\sqrt{50}-\sqrt{32}+\sqrt{2}$",
                  r"$\sqrt[3]{16}+\sqrt[3]{54}$", r"$3\sqrt{48}-2\sqrt{27}$", r"$\sqrt{200}-\sqrt{98}-\sqrt{8}$", r"$\dfrac{1}{2}\sqrt{12}+\dfrac{1}{3}\sqrt{27}$", r"$\sqrt{3}+\sqrt{2}+\sqrt{12}$"], cols=2)
f.sub("Multiplicación de expresiones con raíces",
      r"Se aplica la propiedad distributiva y los productos notables. El producto de \textbf{conjugados} elimina las raíces cuadradas.",
      formula=r"(a+b)^2=a^2+2ab+b^2\qquad(a+b)(a-b)=a^2-b^2",
      ejemplos=[r"$\sqrt{2}\left(\sqrt{8}+3\right)=\sqrt{16}+3\sqrt2=\ro{4+3\sqrt{2}}$", r"$\left(\sqrt{5}+2\right)\left(\sqrt{5}-2\right)=5-4=\ro{1}$",
                r"$\left(1+\sqrt{3}\right)^2=1+2\sqrt3+3=\ro{4+2\sqrt{3}}$"],
      instr="Desarrollar y reducir.",
      ejercicios=[r"$\sqrt{3}\left(\sqrt{3}+1\right)$", r"$\sqrt{2}\left(\sqrt{18}-\sqrt{2}\right)$", r"$\left(\sqrt{7}+1\right)\left(\sqrt{7}-1\right)$",
                  r"$\left(\sqrt{3}+\sqrt{2}\right)\left(\sqrt{3}-\sqrt{2}\right)$", r"$\left(2+\sqrt{5}\right)^2$", r"$\left(\sqrt{6}-\sqrt{2}\right)^2$",
                  r"$\left(1+\sqrt{2}\right)\left(3+\sqrt{2}\right)$", r"$\left(2\sqrt{3}-1\right)\left(2\sqrt{3}+1\right)$", r"$\left(\sqrt{5}-\sqrt{3}\right)^2$"], cols=2)
f.sub("Raíz de una raíz y raíces de distinto índice",
      r"Una raíz de una raíz es una raíz cuyo índice es el producto de los índices. Para multiplicar raíces de distinto índice se lleva a un \textbf{índice común} (el m.c.m.).",
      formula=r"\sqrt[m]{\sqrt[n]{a}}=\sqrt[m\cdot n]{a}\qquad\sqrt[n]{a^m}=\sqrt[n\cdot k]{a^{m\cdot k}}",
      ejemplos=[r"$\sqrt{\sqrt[3]{64}}=\sqrt[6]{64}=\ro{2}$", r"$\sqrt{2}\cdot\sqrt[3]{2}=\sqrt[6]{2^3}\cdot\sqrt[6]{2^2}=\ro{\sqrt[6]{32}}$",
                r"$\dfrac{\sqrt{3}}{\sqrt[4]{3}}=\dfrac{\sqrt[4]{9}}{\sqrt[4]{3}}=\ro{\sqrt[4]{3}}$"],
      instr="Escribir como una sola raíz y calcular si es posible.",
      ejercicios=[r"$\sqrt[3]{\sqrt{729}}$", r"$\sqrt{\sqrt{81}}$", r"$\sqrt[3]{\sqrt[3]{512}}$", r"$\sqrt{3}\cdot\sqrt[4]{3}$", r"$\sqrt[3]{4}\cdot\sqrt{2}$",
                  r"$\sqrt{5}\cdot\sqrt[3]{5}$", r"$\dfrac{\sqrt[3]{9}}{\sqrt{3}}$", r"$\sqrt{2\sqrt{2}}$", r"$\sqrt[4]{\sqrt{256}}$"], cols=3)
f.sub("Racionalización",
      r"Racionalizar es eliminar la raíz del denominador amplificando por una expresión conveniente. Con $\sqrt[n]{a^m}$ se amplifica por $\sqrt[n]{a^{n-m}}$.",
      formula=r"\dfrac{a}{\sqrt{b}}=\dfrac{a\sqrt{b}}{b}\qquad\dfrac{a}{\sqrt[n]{b^m}}=\dfrac{a\sqrt[n]{b^{n-m}}}{b}",
      ejemplos=[r"$\dfrac{6}{\sqrt{3}}=\dfrac{6\sqrt{3}}{3}=\ro{2\sqrt{3}}$", r"$\dfrac{5}{2\sqrt{5}}=\dfrac{5\sqrt5}{2\cdot5}=\ro{\dfrac{\sqrt{5}}{2}}$",
                r"$\dfrac{4}{\sqrt[3]{2}}\cdot\dfrac{\sqrt[3]{2^2}}{\sqrt[3]{2^2}}=\dfrac{4\sqrt[3]{4}}{2}=\ro{2\sqrt[3]{4}}$"],
      instr="Racionalizar.",
      ejercicios=[r"$\dfrac{4}{\sqrt{2}}$", r"$\dfrac{10}{\sqrt{5}}$", r"$\dfrac{3}{2\sqrt{3}}$", r"$\dfrac{1}{\sqrt{7}}$", r"$\dfrac{\sqrt{2}}{\sqrt{6}}$", r"$\dfrac{12}{\sqrt{8}}$",
                  r"$\dfrac{6}{\sqrt[3]{3}}$", r"$\dfrac{1}{\sqrt[3]{4}}$", r"$\dfrac{2}{\sqrt[4]{2}}$"], cols=3)
f.sub("Racionalización con binomios",
      r"Si el denominador es un binomio con raíces cuadradas, se amplifica por su \textbf{conjugado}, que cambia el signo central.",
      formula=r"\dfrac{c}{\sqrt{a}+\sqrt{b}}\cdot\dfrac{\sqrt{a}-\sqrt{b}}{\sqrt{a}-\sqrt{b}}=\dfrac{c\left(\sqrt{a}-\sqrt{b}\right)}{a-b}",
      ejemplos=[r"$\dfrac{1}{\sqrt{5}-2}\cdot\dfrac{\sqrt5+2}{\sqrt5+2}=\dfrac{\sqrt5+2}{5-4}=\ro{\sqrt5+2}$",
                r"$\dfrac{2}{\sqrt{3}+1}\cdot\dfrac{\sqrt3-1}{\sqrt3-1}=\dfrac{2(\sqrt3-1)}{2}=\ro{\sqrt3-1}$",
                r"$\dfrac{\sqrt2}{\sqrt3-\sqrt2}=\dfrac{\sqrt2(\sqrt3+\sqrt2)}{3-2}=\ro{\sqrt6+2}$"],
      instr="Racionalizar.",
      ejercicios=[r"$\dfrac{1}{\sqrt{2}+1}$", r"$\dfrac{3}{\sqrt{5}-\sqrt{2}}$", r"$\dfrac{4}{\sqrt{7}+\sqrt{3}}$", r"$\dfrac{1}{3-\sqrt{8}}$", r"$\dfrac{2}{\sqrt{6}-2}$",
                  r"$\dfrac{\sqrt{3}}{\sqrt{3}+1}$", r"$\dfrac{5}{\sqrt{6}+1}$", r"$\dfrac{\sqrt{5}+1}{\sqrt{5}-1}$"], cols=3)
f.sub("Estimación de expresiones con raíces",
      r"Para estimar se simplifica primero y luego se usan aproximaciones conocidas. Así se combinan raíces con números racionales.",
      recuadro=("Recordemos que:", r"\sqrt{2}\approx1{,}414\qquad\sqrt{3}\approx1{,}732\qquad\sqrt{5}\approx2{,}236\qquad\sqrt{7}\approx2{,}646"),
      ejemplos=[r"$\sqrt{50}+1=5\sqrt2+1\approx5\cdot1{,}414+1=\ro{8{,}07}$", r"$\dfrac{6}{\sqrt{3}}=2\sqrt3\approx\ro{3{,}46}$",
                r"$3-\sqrt{5}\approx3-2{,}236=\ro{0{,}76}$: es positivo."],
      instr="Simplificar y estimar a la centésima.",
      ejercicios=[r"$\sqrt{8}+2$", r"$\sqrt{12}-1$", r"$\sqrt{75}$", r"$\dfrac{10}{\sqrt{5}}$", r"$2\sqrt{7}-5$", r"$\dfrac{1+\sqrt{3}}{2}$", r"$\sqrt{20}+\sqrt{45}$",
                  r"$\dfrac{3}{\sqrt{2}}+\dfrac{1}{2}$", r"$\left(1+\sqrt{2}\right)^2$"], cols=3)
f.problemas(r"La diagonal de un cuadrado de lado $6$ cm mide $\sqrt{6^2+6^2}$. Exprésala en su forma más simple.",
            [r"Se pide la diagonal simplificada.", r"Dato: lado $6$ cm; diagonal $\sqrt{72}$.",
             r"$\sqrt{72}=\sqrt{36\cdot2}=6\sqrt{2}$ cm.", r"$(6\sqrt2)^2=72$ \checkmark. La diagonal mide \ro{$6\sqrt{2}\approx8{,}49$ cm}."],
            [r"Un cuadrado tiene área $48$ cm$^2$. Expresa su lado simplificado.",
             r"Calcula el perímetro de un rectángulo de lados $\sqrt{50}$ y $\sqrt{8}$ cm.",
             r"Un cubo tiene volumen $54$ cm$^3$. Expresa su arista simplificada.",
             r"Un triángulo rectángulo tiene catetos $\sqrt{3}$ y $\sqrt{6}$ cm. Calcula su hipotenusa y su área.",
             r"El período de un péndulo es $T=2\pi\sqrt{\dfrac{L}{9{,}8}}$ s. ¿Cuánto vale aproximadamente si $L=2{,}45$ m? (Usa $\pi\approx3{,}14$.)",
             r"Un terreno rectangular mide $\sqrt{180}$ m por $\sqrt{20}$ m. ¿Es cuadrado un terreno de igual área y lado $\sqrt{60}$ m? Justifica.",
             r"Expresa el área de un triángulo equilátero de lado $4$ cm (altura $2\sqrt{3}$ cm) y estímala.",
             r"\desafio Demuestra que $\left(\sqrt{3}+\sqrt{2}\right)\left(\sqrt{3}-\sqrt{2}\right)=1$ y usa este resultado para racionalizar $\dfrac{1}{\sqrt{3}+\sqrt{2}}$."])
f.guardar("ficha_2m_raices")

# ======================================================================= 2°M números reales
f = Ficha(r"$2^\circ$ Medio", r"Números Irracionales y Reales ($\mathbb{R}$)", "1", OA1_2M, r"$2^\circ$ medio",
          ["Reconocen la relación entre los conjuntos $\\mathbb{N}$, $\\mathbb{Z}$, $\\mathbb{Q}$, $\\mathbb{I}$ y $\\mathbb{R}$.",
           "Distinguen números racionales e irracionales según su expresión decimal y argumentan por qué un número es irracional.",
           "Aproximan irracionales por truncamiento, redondeo e intervalos encajados.",
           "Ubican números irracionales en la recta numérica con construcciones geométricas.",
           "Ordenan números reales y encuentran números entre dos reales dados.",
           "Operan con números reales, analizan el conjunto del resultado y estiman el error de una aproximación."],
          r"Un número \textbf{irracional} $(\mathbb{I})$ no puede escribirse como fracción: su decimal es infinito y \textbf{no} periódico. Los racionales y los irracionales forman los \textbf{números reales}: $\mathbb{R}=\mathbb{Q}\cup\mathbb{I}$.",
          r"$\sqrt{2}=1{,}41421356\dots$ \ ; \ $\pi=3{,}14159265\dots$ \ ; \ $\sqrt{3}$",
          oa_guia=r"Distinguir números racionales e irracionales, aproximarlos, ordenarlos, ubicarlos en la recta numérica y operar con ellos.")
f.sub("Conjuntos numéricos", r"Cada conjunto amplía al anterior para resolver operaciones que antes no tenían solución; los irracionales completan la recta numérica.",
      extra=CONJUNTOS, formula=r"\mathbb{N}\subset\mathbb{Z}\subset\mathbb{Q}\subset\mathbb{R}\qquad\mathbb{I}\subset\mathbb{R}\qquad\mathbb{Q}\cap\mathbb{I}=\varnothing",
      ejemplos=[r"$-\dfrac{18}{6}=-3$ pertenece a $\ro{\mathbb{Z},\ \mathbb{Q},\ \mathbb{R}}$.", r"$\sqrt{49}=7$ pertenece a $\ro{\mathbb{N},\ \mathbb{Z},\ \mathbb{Q},\ \mathbb{R}}$.",
                r"$\sqrt{7}$ pertenece a $\ro{\mathbb{I}}$ y a $\ro{\mathbb{R}}$."],
      instr="Indicar a qué conjuntos ($\\mathbb{N},\\mathbb{Z},\\mathbb{Q},\\mathbb{I},\\mathbb{R}$) pertenece cada número.",
      ejercicios=[r"$-7$", r"$\dfrac{12}{4}$", r"$0{,}\overline{3}$", r"$\sqrt{16}$", r"$\sqrt{10}$", r"$-\dfrac{\pi}{2}$", r"$0$", r"$-\sqrt{25}$", r"$2{,}5$", r"$\sqrt[3]{-8}$"], cols=3)
f.sub("Expresión decimal de los racionales",
      r"Todo racional tiene una expresión decimal \textbf{finita} o \textbf{infinita periódica}, y todo decimal de ese tipo se puede escribir como fracción.",
      formula=r"0{,}\overline{ab}=\dfrac{ab}{99}\qquad 0{,}a\overline{b}=\dfrac{ab-a}{90}",
      ejemplos=[r"$\dfrac{3}{8}=\ro{0{,}375}$ (finito)", r"$\dfrac{5}{11}=\ro{0{,}\overline{45}}$ (periódico)", r"$1{,}2\overline{3}=\dfrac{123-12}{90}=\dfrac{111}{90}=\ro{\dfrac{37}{30}}$"],
      instr="Escribir como decimal (1 a 5) o como fracción irreductible (6 a 10).",
      ejercicios=[r"$\dfrac{7}{20}$", r"$\dfrac{2}{3}$", r"$\dfrac{5}{6}$", r"$\dfrac{4}{7}$", r"$\dfrac{13}{40}$", r"$0{,}24$", r"$0{,}\overline{7}$", r"$0{,}\overline{18}$",
                  r"$2{,}1\overline{6}$", r"$0{,}0\overline{3}$"], cols=3)
f.sub("Números irracionales",
      r"Son irracionales: las raíces no exactas (como $\sqrt{2}$, $\sqrt[3]{5}$), números como $\pi$, $e$ y $\varphi=\dfrac{1+\sqrt5}{2}$, y los decimales infinitos sin período.",
      ejemplos=[r"$\sqrt{20}$ es \ro{irracional}: $20$ no es cuadrado perfecto.", r"$\sqrt{\dfrac{9}{4}}=\dfrac32$ es \ro{racional}.",
                r"$0{,}101001000100001\dots$ (cada vez un $0$ más) es \ro{irracional}: no tiene período."],
      instr="Clasificar como racional o irracional. Justificar.",
      ejercicios=[r"$\sqrt{50}$", r"$\sqrt{0{,}25}$", r"$\sqrt[3]{27}$", r"$\sqrt[3]{9}$", r"$\pi+1$", r"$\dfrac{22}{7}$", r"$3{,}1415$", r"$\sqrt{8}\cdot\sqrt{2}$",
                  r"$1{,}2345678910111213\dots$", r"$\dfrac{1+\sqrt{5}}{2}$"], cols=3)
f.sub("¿Por qué $\\sqrt{2}$ es irracional?",
      r"Se razona \textbf{por contradicción}: se supone que es racional y se llega a algo imposible.",
      recuadro=("Argumento:", r"\text{Si }\sqrt2=\dfrac{p}{q}\text{ irreductible}\Rightarrow p^2=2q^2\Rightarrow p\text{ par}\Rightarrow p=2k\\\Rightarrow4k^2=2q^2\Rightarrow q^2=2k^2\Rightarrow q\text{ par}:\ \text{¡contradicción!}"),
      ejemplos=[r"Si $p^2$ es par, $p$ es par: un impar al cuadrado es impar, por ejemplo $7^2=49$.",
                r"Con el mismo razonamiento, $\sqrt{3}$ es irracional (usando múltiplos de $3$).",
                r"$\sqrt{2}+1$ es irracional: si fuera racional $r$, entonces $\sqrt2=r-1$ sería racional, lo que es falso."],
      instr="Responder y justificar.",
      ejercicios=[r"¿Es par $p$ si $p^2=196$?", r"¿Por qué $\sqrt{9}$ \textbf{no} sirve como ejemplo de irracional?", r"Adapta el argumento para $\sqrt{3}$.",
                  r"Muestra que $3\sqrt{2}$ es irracional.", r"Muestra que $5-\sqrt{2}$ es irracional.", r"¿Es irracional $\dfrac{\sqrt{2}}{2}$? Explica.",
                  r"¿Es irracional $\sqrt{2}\cdot\sqrt{8}$? Calcula.", r"Da un irracional entre $1$ y $2$ distinto de $\sqrt2$."], cols=2)
f.sub("Aproximación de irracionales",
      r"Un irracional se puede \textbf{aproximar} por defecto (truncando) o por exceso. Por \textbf{redondeo}, si la cifra siguiente es $5$ o más, se sube la anterior.",
      ejemplos=[r"$\sqrt{2}=1{,}41421\dots$: \ truncado a la centésima $1{,}41$; redondeado a la milésima $\ro{1{,}414}$.",
                r"$\pi=3{,}14159\dots$: redondeado a la centésima $\ro{3{,}14}$; a la diezmilésima $\ro{3{,}1416}$.",
                r"$\sqrt{5}=2{,}23606\dots$: por defecto $2{,}23$ y por exceso $2{,}24$ a la centésima."],
      instr="Aproximar como se indica (usa calculadora si lo necesitas).",
      ejercicios=[r"$\sqrt{3}$ a la centésima por redondeo", r"$\sqrt{5}$ a la décima por truncamiento", r"$\pi$ a la milésima por redondeo",
                  r"$\sqrt{2}+\sqrt{3}$ a la centésima", r"$\sqrt{7}$ por defecto y por exceso a la centésima", r"$e=2{,}71828\dots$ a la centésima",
                  r"$\varphi=1{,}61803\dots$ a la milésima", r"$\sqrt{10}$ a la décima por redondeo", r"$2\pi$ a la centésima"], cols=2)
f.sub("Intervalos encajados",
      r"Sin calculadora se encierra un irracional entre decimales cada vez más cercanos, elevando al cuadrado para comprobar.",
      extra=ENCAJE,
      ejemplos=[r"$1^2<2<2^2\Rightarrow1<\sqrt2<2$; \ $1{,}4^2=1{,}96<2<2{,}25=1{,}5^2\Rightarrow\ro{1{,}4<\sqrt2<1{,}5}$.",
                r"$1{,}41^2=1{,}9881<2<2{,}0164=1{,}42^2\Rightarrow\ro{1{,}41<\sqrt{2}<1{,}42}$.",
                r"$\sqrt{10}$: $3{,}1^2=9{,}61$ y $3{,}2^2=10{,}24$, entonces $\ro{3{,}1<\sqrt{10}<3{,}2}$."],
      instr="Encerrar entre dos décimas (1 a 6) o entre dos centésimas (7 y 8).",
      ejercicios=[r"$\sqrt{3}$", r"$\sqrt{6}$", r"$\sqrt{11}$", r"$\sqrt{15}$", r"$\sqrt{30}$", r"$\sqrt{0{,}5}$", r"$\sqrt{7}$", r"$\sqrt{5}$"], cols=4)
f.sub("Ubicación en la recta numérica",
      r"Con el teorema de Pitágoras se construyen segmentos de longitud $\sqrt{2}$, $\sqrt{5}$, \dots, y se trasladan a la recta con un compás.",
      extra=RECTA_SQ5,
      ejemplos=[r"$\sqrt{2}$: hipotenusa de un triángulo de catetos $1$ y $1$.", r"$\sqrt{5}$: catetos $2$ y $1$, porque $2^2+1^2=5$.",
                r"$\sqrt{10}$: catetos $3$ y $1$; \ $\sqrt{13}$: catetos $3$ y $2$."],
      instr="Indicar los catetos que permiten construir cada raíz y ubicarla en una recta numérica.",
      ejercicios=[r"$\sqrt{2}$ y $-\sqrt{2}$", r"$\sqrt{5}$", r"$\sqrt{10}$", r"$\sqrt{8}$", r"$\sqrt{13}$", r"$\sqrt{17}$", r"$1+\sqrt{2}$", r"$\sqrt{20}$"], cols=4)
f.sub("Espiral de raíces",
      r"Repitiendo triángulos rectángulos con un cateto $1$ se obtienen todas las raíces $\sqrt{2},\sqrt3,\sqrt4,\dots$: es la \textbf{espiral de Teodoro}.",
      extra=ESPIRAL,
      ejemplos=[r"Si la hipotenusa anterior es $\sqrt{n}$ y el otro cateto es $1$, la nueva hipotenusa es $\sqrt{n+1}$ porque $\left(\sqrt n\right)^2+1^2=n+1$.",
                r"En la espiral aparece $\sqrt{4}=\ro{2}$, que es racional.", r"La hipotenusa del sexto triángulo es $\ro{\sqrt{7}}$."],
      instr="Responder usando la espiral.",
      ejercicios=[r"¿Cuál es la hipotenusa del triángulo $8$?", r"¿Qué hipotenusas racionales aparecen hasta $\sqrt{17}$?", r"¿Entre qué naturales está $\sqrt{7}$?",
                  r"¿Cuánto mide el cateto que siempre se agrega?", r"Si la hipotenusa es $\sqrt{12}$, ¿cuál era la anterior?", r"Calcula el área del triángulo con catetos $\sqrt3$ y $1$.",
                  r"¿Cuántos triángulos se necesitan para llegar a $\sqrt{10}$?", r"¿Qué número sigue a $\sqrt{15}$ en la espiral? Escríbelo sin raíz."], cols=2)
f.sub("Orden y comparación de números reales",
      r"Para comparar raíces cuadradas positivas se comparan sus cuadrados. Para comparar con decimales se aproxima.",
      formula=r"0\le a<b\quad\Longleftrightarrow\quad\sqrt{a}<\sqrt{b}",
      ejemplos=[r"$\sqrt{10}$ y $\pi$: $\left(\sqrt{10}\right)^2=10>\pi^2\approx9{,}87$, entonces $\ro{\pi<\sqrt{10}}$.",
                r"$2\sqrt3$ y $3\sqrt2$: $\sqrt{12}<\sqrt{18}$, entonces $\ro{2\sqrt3<3\sqrt2}$.",
                r"$-\sqrt{5}$ y $-2$: como $\sqrt5>2$, $\ro{-\sqrt{5}<-2}$."],
      instr="Escribir $<$, $>$ o $=$ (1 a 7) u ordenar de menor a mayor (8 y 9).",
      ejercicios=[r"$\sqrt{8}\ \square\ 3$", r"$\sqrt{15}\ \square\ 3{,}9$", r"$2\sqrt{5}\ \square\ \sqrt{20}$", r"$-\sqrt{3}\ \square\ -1{,}7$", r"$\pi\ \square\ \dfrac{22}{7}$",
                  r"$5\sqrt{2}\ \square\ 7$", r"$\sqrt{2}+\sqrt{3}\ \square\ \sqrt{5}$", r"$\pi,\ \sqrt{10},\ 3{,}1\overline{4},\ \dfrac{22}{7}$", r"$-\sqrt{2},\ -1{,}5,\ -\dfrac{4}{3},\ -\sqrt{3}$"], cols=2)
f.sub("Densidad de los números reales",
      r"Entre dos números reales distintos siempre hay infinitos racionales e infinitos irracionales. El \textbf{promedio} da un racional intermedio.",
      formula=r"a<b\quad\Longrightarrow\quad a<\dfrac{a+b}{2}<b",
      ejemplos=[r"Entre $\dfrac{1}{3}$ y $\dfrac{1}{2}$: $\dfrac{\frac13+\frac12}{2}=\ro{\dfrac{5}{12}}$.",
                r"Entre $1{,}4$ y $1{,}5$ hay un irracional: $\ro{\sqrt{2}}\approx1{,}414$.",
                r"Entre $\sqrt2$ y $\sqrt3$ hay un racional: $\ro{1{,}5}$, porque $1{,}5^2=2{,}25$ está entre $2$ y $3$."],
      instr="Encontrar un número del tipo pedido entre los dos dados.",
      ejercicios=[r"Racional entre $\dfrac{2}{5}$ y $\dfrac{1}{2}$", r"Racional entre $0{,}7$ y $0{,}71$", r"Irracional entre $2$ y $3$", r"Racional entre $\sqrt{5}$ y $\sqrt{6}$",
                  r"Irracional entre $3{,}1$ y $3{,}2$", r"Tres racionales entre $1$ y $\sqrt{2}$", r"Irracional entre $0$ y $0{,}1$", r"Racional entre $\pi$ y $\sqrt{10}$"], cols=2)
f.sub("Operaciones y clausura",
      r"La suma o el producto de dos irracionales \textbf{puede} ser racional. La suma de un racional y un irracional siempre es irracional, y el producto de un racional no nulo por un irracional también.",
      ejemplos=[r"$\sqrt{2}\cdot\sqrt{2}=\ro{2}\in\mathbb{Q}$", r"$(1+\sqrt3)+(1-\sqrt3)=\ro{2}\in\mathbb{Q}$", r"$3+\sqrt{5}\in\ro{\mathbb{I}}$ \qquad $\dfrac{\sqrt{8}}{\sqrt{3}}=\dfrac{2\sqrt6}{3}\in\ro{\mathbb{I}}$"],
      instr="Calcular e indicar si el resultado es racional o irracional.",
      ejercicios=[r"$\sqrt{3}\cdot\sqrt{12}$", r"$\sqrt{2}+\sqrt{8}$", r"$\dfrac{\sqrt{50}}{\sqrt{2}}$", r"$(2+\sqrt5)-\sqrt5$", r"$(\sqrt{3})^4$", r"$\pi\cdot\dfrac{2}{\pi}$",
                  r"$\sqrt{6}\cdot\sqrt{3}$", r"$(\sqrt{5}+1)(\sqrt{5}-1)$", r"$\dfrac{\sqrt{18}}{3}$", r"$(1+\sqrt2)^2$"], cols=2)
f.sub("Cálculos con aproximaciones y error",
      r"Al reemplazar un irracional por una aproximación se comete un \textbf{error}. El error absoluto es la diferencia entre el valor exacto y el aproximado.",
      formula=r"E_a=\left|\,\text{valor exacto}-\text{valor aproximado}\,\right|",
      ejemplos=[r"Usar $\pi\approx3{,}14$ en lugar de $3{,}14159\dots$ da un error de $\approx\ro{0{,}0016}$.",
                r"El perímetro de una circunferencia de radio $10$ cm es $20\pi\approx62{,}83$ cm; con $\pi\approx3$ resultaría $60$ cm: error $\approx\ro{2{,}83}$ cm.",
                r"$\sqrt2\approx1{,}4$ tiene error $\approx0{,}014$; en $100\sqrt2$ el error se multiplica: $\approx\ro{1{,}4}$."],
      instr="Calcular el valor aproximado y el error absoluto (usa calculadora para el valor exacto).",
      ejercicios=[r"$\sqrt{3}\approx1{,}7$", r"$\pi\approx\dfrac{22}{7}$", r"$\sqrt{5}\approx2{,}24$", r"Área de un círculo de radio $5$ con $\pi\approx3{,}14$",
                  r"Diagonal de un cuadrado de lado $10$ con $\sqrt{2}\approx1{,}41$", r"$e\approx2{,}7$", r"$10\sqrt{3}$ con $\sqrt{3}\approx1{,}73$", r"$\varphi\approx1{,}6$"], cols=2)
f.problemas(r"Un cuadrado tiene lado $1$ m. ¿Su diagonal es un número racional?",
            [r"Se pregunta si la diagonal es racional.", r"Dato: lado $1$ m.",
             r"Por Pitágoras, diagonal $=\sqrt{1^2+1^2}=\sqrt{2}$.",
             r"$\sqrt{2}$ no es cuadrado de ningún racional: su decimal es infinito no periódico. La diagonal es \ro{irracional}."],
            [r"Una circunferencia tiene diámetro $1$ m. ¿Su perímetro es racional o irracional?",
             r"Encuentra dos irracionales cuyo producto sea $6$.",
             r"Ordena de menor a mayor: $\pi$, \ $\sqrt{10}$, \ $3{,}1\overline{4}$, \ $\dfrac{22}{7}$.",
             r"Una hoja tamaño A4 mide $21$ cm por $29{,}7$ cm. Compara $\dfrac{29{,}7}{21}$ con $\sqrt{2}$ y calcula el error.",
             r"Un terreno cuadrado tiene $200$ m$^2$. Calcula su lado exacto y aproximado, y los metros de cerco con ambos valores.",
             r"La razón áurea es $\varphi=\dfrac{1+\sqrt5}{2}$. Comprueba que $\varphi^2=\varphi+1$.",
             r"¿Es cierto que la suma de dos irracionales siempre es irracional? Da un ejemplo o un contraejemplo.",
             r"\desafio Encuentra un número irracional entre $\dfrac{1}{3}$ y $\dfrac{1}{2}$ y justifica que lo es."])
f.guardar("ficha_2m_reales")

# ======================================================================= 2°M logaritmos
f = Ficha(r"$2^\circ$ Medio", "Logaritmos", "2", OA2_2M, r"$2^\circ$ medio",
          ["Relacionan potencias y logaritmos y transforman una expresión en la otra.",
           "Calculan logaritmos aplicando la definición, también con argumentos fraccionarios y raíces.",
           "Reconocen las condiciones de existencia y los casos especiales del logaritmo.",
           "Aplican las propiedades del producto, cociente, potencia y cambio de base.",
           "Resuelven ecuaciones exponenciales y logarítmicas simples.",
           "Resuelven problemas en contextos científicos (pH, sismos, sonido, crecimiento)."],
          r"El \textbf{logaritmo} en base $b$ de $a$ es el exponente al que hay que elevar $b$ para obtener $a$ (con $a>0$, $b>0$, $b\neq1$).\[\log_b a=c\quad\Longleftrightarrow\quad b^c=a\]",
          r"$\log_2 8=3$ porque $2^3=8$ \ ; \ $\log 1000=3$ (base $10$)",
          oa_guia=r"Relacionar potencias y logaritmos y aplicar las propiedades de los logaritmos para calcular, resolver ecuaciones y modelar situaciones.")
f.sub("Relación entre potencias y logaritmos",
      r"Toda igualdad con potencias se puede escribir con logaritmos y viceversa: la base se mantiene, el exponente es el logaritmo y la potencia es el argumento.",
      extra=LOG_GRAF, formula=r"b^{c}=a\quad\Longleftrightarrow\quad\log_b a=c\\b:\ \text{base}\qquad c:\ \text{logaritmo (exponente)}\qquad a:\ \text{argumento}",
      ejemplos=[r"$3^4=81\ \Longleftrightarrow\ \ro{\log_3 81=4}$", r"$10^{-2}=0{,}01\ \Longleftrightarrow\ \ro{\log 0{,}01=-2}$", r"$\log_{25}5=\dfrac12\ \Longleftrightarrow\ \ro{25^{\frac12}=5}$"],
      instr="Escribir en forma logarítmica (1 a 5) o en forma de potencia (6 a 10).",
      ejercicios=[r"$2^5=32$", r"$5^3=125$", r"$10^4=10{.}000$", r"$4^{-1}=\dfrac14$", r"$8^{\frac{1}{3}}=2$", r"$\log_7 49=2$", r"$\log_3\dfrac{1}{27}=-3$",
                  r"$\log 100=2$", r"$\log_{16}4=\dfrac12$", r"$\log_6 1=0$"], cols=3)
f.sub("Cálculo de logaritmos",
      r"Se busca el exponente escribiendo el argumento como potencia de la base.",
      ejemplos=[r"$\log_3 81=\ro{4}$, porque $3^4=81$.", r"$\log_5 625=\ro{4}$, porque $5^4=625$.", r"$\log_{0{,}5}8=\ro{-3}$, porque $\left(\dfrac12\right)^{-3}=8$."],
      instr="Calcular.",
      ejercicios=[r"$\log_2 32$", r"$\log_5 125$", r"$\log 10{.}000$", r"$\log_4 64$", r"$\log_7 1$", r"$\log_{12} 144$", r"$\log_2 1{.}024$", r"$\log_3 243$",
                  r"$\log_{\frac12}\dfrac{1}{16}$", r"$\log_{0{,}1}0{,}001$"], cols=3)
f.sub("Logaritmos con fracciones y raíces",
      r"Si el argumento es una fracción o una raíz, se escribe como potencia de la base con exponente negativo o fraccionario.",
      ejemplos=[r"$\log_2\dfrac{1}{8}=\ro{-3}$, porque $2^{-3}=\dfrac{1}{8}$.", r"$\log_4 2=\ro{\dfrac{1}{2}}$, porque $4^{\frac12}=2$.",
                r"$\log_3\sqrt[5]{9}=\log_3 3^{\frac25}=\ro{\dfrac{2}{5}}$", r"$\log_8 4=\log_8 8^{\frac23}=\ro{\dfrac23}$"],
      instr="Calcular.",
      ejercicios=[r"$\log_3\dfrac{1}{9}$", r"$\log_9 3$", r"$\log_5\dfrac{1}{125}$", r"$\log 0{,}0001$", r"$\log_2\sqrt{2}$", r"$\log_{27}3$", r"$\log_7\sqrt[3]{7}$",
                  r"$\log_{4}\dfrac{1}{2}$", r"$\log_{2}\sqrt[3]{16}$", r"$\log_{100}10$"], cols=3)
f.sub("Existencia y casos especiales",
      r"El logaritmo existe solo si la base es positiva y distinta de $1$ y el argumento es positivo. Hay valores que conviene memorizar.",
      recuadro=("Casos especiales:", r"\log_b 1=0\qquad\log_b b=1\qquad\log_b b^n=n\qquad b^{\log_b a}=a\qquad\log a=\log_{10}a"),
      ejemplos=[r"$\log_9 9=\ro{1}$ \qquad $\log_{13}1=\ro{0}$", r"$5^{\log_5 7}=\ro{7}$", r"$\log_2 0$ y $\log_{-3}9$ \ro{no existen} en $\mathbb{R}$."],
      instr="Calcular o indicar si no existe en $\\mathbb{R}$.",
      ejercicios=[r"$\log_{20}20$", r"$\log_{0{,}3}1$", r"$\log_5(-25)$", r"$3^{\log_3 10}$", r"$\log_1 5$", r"$\log_6 6^{11}$", r"$\log_4 0$", r"$10^{\log 2}$",
                  r"$\log_{\pi}\pi^2$", r"$\log_{x}x^{3}$ \ ($x>0$, $x\neq1$)"], cols=3)
f.sub("Logaritmo decimal",
      r"El logaritmo en base $10$ se escribe sin base: $\log a$. Para potencias de $10$ es el exponente; para otros números se puede \textbf{estimar} entre dos enteros o usar calculadora.",
      formula=r"\log10^n=n\qquad 10^k<a<10^{k+1}\Rightarrow k<\log a<k+1",
      ejemplos=[r"$\log 1{.}000{.}000=\ro{6}$ \qquad $\log 0{,}001=\ro{-3}$", r"$100<350<1{.}000\Rightarrow\ro{2<\log350<3}$",
                r"Con calculadora: $\log 2\approx\ro{0{,}301}$, por eso $2\approx10^{0{,}301}$."],
      instr="Calcular (1 a 5) o estimar entre qué enteros consecutivos está (6 a 10).",
      ejercicios=[r"$\log 100{.}000$", r"$\log 0{,}1$", r"$\log 1$", r"$\log 10^{-5}$", r"$\log\sqrt{10}$", r"$\log 45$", r"$\log 7{.}800$", r"$\log 0{,}5$", r"$\log 2{.}026$", r"$\log 0{,}03$"], cols=3)
f.sub("Logaritmo de un producto",
      r"El logaritmo de un producto es la \textbf{suma} de los logaritmos, porque al multiplicar potencias de igual base se suman los exponentes.",
      formula=r"\log_b(x\cdot y)=\log_b x+\log_b y",
      ejemplos=[r"$\log_2 4+\log_2 8=\log_2 32=\ro{5}$", r"$\log 50+\log 2=\log 100=\ro{2}$", r"$\log_3(9\cdot27)=\log_3 9+\log_3 27=2+3=\ro{5}$"],
      instr="Calcular usando la propiedad.",
      ejercicios=[r"$\log_6 4+\log_6 9$", r"$\log 25+\log 4$", r"$\log_2 16+\log_2 4$", r"$\log_3 3+\log_3 27$", r"$\log 20+\log 50$", r"$\log_{12}3+\log_{12}48$",
                  r"$\log_5 0{,}2+\log_5 125$", r"$\log 2+\log 5+\log 10$", r"$\log_4 2+\log_4 32$", r"$\log 125+\log 8$"], cols=3)
f.sub("Logaritmo de un cociente",
      r"El logaritmo de un cociente es la \textbf{resta} de los logaritmos (del dividendo menos el del divisor).",
      formula=r"\log_b\dfrac{x}{y}=\log_b x-\log_b y",
      ejemplos=[r"$\log_2 80-\log_2 5=\log_2 16=\ro{4}$", r"$\log 5{.}000-\log 5=\log 1{.}000=\ro{3}$", r"$\log_3\dfrac{1}{81}=\log_3 1-\log_3 81=0-4=\ro{-4}$"],
      instr="Calcular usando la propiedad.",
      ejercicios=[r"$\log_3 54-\log_3 2$", r"$\log 300-\log 3$", r"$\log_2 96-\log_2 3$", r"$\log_5 50-\log_5 2$", r"$\log 2-\log 200$", r"$\log_7 98-\log_7 2$",
                  r"$\log_4 48-\log_4 3$", r"$\log 0{,}6-\log 6$", r"$\log_2 1-\log_2 32$", r"$\log_6 72-\log_6 2$"], cols=3)
f.sub("Logaritmo de una potencia y de una raíz",
      r"El exponente del argumento ``baja'' multiplicando al logaritmo. Una raíz se escribe como exponente fraccionario.",
      formula=r"\log_b x^n=n\log_b x\qquad\log_b\sqrt[n]{x}=\dfrac{1}{n}\log_b x",
      ejemplos=[r"$\log_3 9^5=5\log_3 9=5\cdot2=\ro{10}$", r"$\log\sqrt[3]{100}=\dfrac13\log100=\ro{\dfrac{2}{3}}$", r"Si $\log2\approx0{,}301$: $\log 32=5\log2\approx\ro{1{,}505}$."],
      instr="Calcular (usa $\\log2\\approx0{,}301$ y $\\log3\\approx0{,}477$ cuando corresponda).",
      ejercicios=[r"$3\log_5 25$", r"$\log_2 4^{6}$", r"$\log\sqrt{1000}$", r"$\log_4\sqrt[3]{16}$", r"$\log 8$", r"$\log 9$", r"$\log\sqrt{3}$", r"$\log 2^{10}$",
                  r"$\log_7 49^{-2}$", r"$\log\sqrt[5]{10^{3}}$"], cols=3)
f.sub("Propiedades combinadas",
      r"Las propiedades permiten \textbf{desarrollar} un logaritmo en sumas y restas o \textbf{reducir} varias expresiones a un solo logaritmo.",
      recuadro=("Propiedades:", r"\log_b(x\cdot y)=\log_b x+\log_b y\qquad\log_b\dfrac{x}{y}=\log_b x-\log_b y\qquad\log_b x^n=n\log_b x"),
      ejemplos=[r"$\log\dfrac{x^2y}{z}=\ro{2\log x+\log y-\log z}$", r"$2\log 5+\log 4=\log(25\cdot4)=\log100=\ro{2}$",
                r"Si $\log2\approx0{,}301$ y $\log3\approx0{,}477$: $\log 12=2\log2+\log3\approx\ro{1{,}079}$."],
      instr="Desarrollar (1 a 3), reducir a un solo logaritmo y calcular (4 a 7) o estimar (8 a 10).",
      ejercicios=[r"$\log(ab^3)$", r"$\log_2\dfrac{8x}{y^2}$", r"$\log\sqrt{\dfrac{a}{b}}$", r"$2\log 2+\log 25$", r"$\log_3 18+\log_3 6-\log_3 4$", r"$3\log_2 4-\log_2 8$",
                  r"$\dfrac12\log 16+\log 25-\log 2$", r"$\log 6$", r"$\log 1{,}5$", r"$\log 18$"], cols=2)
f.sub("Cambio de base",
      r"Para calcular un logaritmo en una base cualquiera con la calculadora (que trae base $10$) se usa el cambio de base.",
      formula=r"\log_b a=\dfrac{\log_c a}{\log_c b}=\dfrac{\log a}{\log b}",
      ejemplos=[r"$\log_2 10=\dfrac{\log10}{\log2}\approx\dfrac{1}{0{,}301}\approx\ro{3{,}32}$", r"$\log_8 32=\dfrac{\log_2 32}{\log_2 8}=\ro{\dfrac{5}{3}}$",
                r"$\log_3 7\cdot\log_7 9=\dfrac{\log7}{\log3}\cdot\dfrac{\log9}{\log7}=\dfrac{2\log3}{\log3}=\ro{2}$"],
      instr="Calcular exactamente (1 a 6) o aproximar con calculadora (7 a 10).",
      ejercicios=[r"$\log_4 8$", r"$\log_{27}9$", r"$\log_{9}27$", r"$\log_{25}125$", r"$\log_2 5\cdot\log_5 8$", r"$\log_{16}32$", r"$\log_3 20$", r"$\log_2 100$",
                  r"$\log_5 2$", r"$\log_7 50$"], cols=3)
f.sub("Ecuaciones exponenciales y logarítmicas simples",
      r"Se usa la definición para pasar de una forma a la otra, o se igualan bases. Si las bases no se pueden igualar, se aplica logaritmo a ambos lados.",
      ejemplos=[r"$2^x=64\Rightarrow 2^x=2^6\Rightarrow \ro{x=6}$", r"$\log_3(x-1)=2\Rightarrow x-1=9\Rightarrow\ro{x=10}$",
                r"$3^x=20\Rightarrow x=\log_3 20=\dfrac{\log20}{\log3}\approx\ro{2{,}73}$"],
      instr="Resolver.",
      ejercicios=[r"$3^x=243$", r"$5^{x+1}=125$", r"$\log_2 x=5$", r"$\log_x 1000=3$", r"$4^x=\dfrac{1}{16}$", r"$9^x=27$", r"$\log_5(2x+1)=2$", r"$\log x=-2$",
                  r"$2^{x}=7$ \ (aproximar)", r"$10^{2x}=1000$"], cols=3)
f.problemas(r"Una colonia de bacterias se duplica cada hora. ¿Cuántas horas pasan para que $1$ bacteria llegue a $1{.}024$?",
            [r"Se pide el tiempo $t$ en horas.", r"Datos: $N=2^t$; $N=1{.}024$.",
             r"$2^t=1{.}024\Rightarrow t=\log_2 1{.}024=10$.",
             r"$2^{10}=1{.}024$ \checkmark. Pasan \ro{$10$ horas}."],
            [r"La escala de pH es $\mathrm{pH}=-\log[H^+]$. ¿Cuál es el pH si $[H^+]=10^{-3}$? ¿Es ácido o básico?",
             r"Una cantidad se triplica cada año. ¿En cuántos años se multiplica por $243$?",
             r"En la escala de Richter, cada grado más equivale a $10$ veces la amplitud. ¿Cuántas veces más amplitud tiene un sismo de magnitud $8$ que uno de $5$?",
             r"El nivel de sonido es $\beta=10\log\dfrac{I}{I_0}$ decibeles. ¿Cuántos dB tiene un sonido con $I=10^{6}I_0$?",
             r"Un capital se duplica cada $8$ años. ¿Cuántos años tarda en multiplicarse por $16$?",
             r"Si el pH del jugo de limón es $2$ y el del agua pura es $7$, ¿cuántas veces mayor es $[H^+]$ en el limón?",
             r"Un medicamento se elimina a la mitad cada $4$ h. Escribe $t$ en función de la cantidad que queda, usando logaritmos, y calcula cuándo queda $\dfrac{1}{32}$ de la dosis.",
             r"\desafio Sin calculadora, ¿cuántas cifras tiene $2^{100}$? (Usa $\log2\approx0{,}301$.)"])
f.guardar("ficha_2m_logaritmos")
