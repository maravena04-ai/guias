"""algebra_teoria_complemento.py · Completa la teoría de Álgebra (regla 7 del validador).

Cada subtema debe tener una definición (o recuadro) y al menos dos ejemplos resueltos. Las fichas traían
bloques con un solo ejemplo, sin recuadro, o problemas sin resolución. Este post-procesador agrega lo que
falta, sin tocar lo que venía de las fichas:
  - "definicion" o "recuadro" si el bloque no tenía ninguno de los dos;
  - "explicacion" si estaba vacía;
  - la resolución del primer ejemplo si estaba vacía;
  - ejemplos nuevos, marcados con "origen": "complemento".
Cada bloque guarda en "complemento" la lista de campos agregados, para poder deshacerlo: si se vuelve a
ejecutar, primero quita lo que agregó (es idempotente). Va después de las fábricas de nivel.

Uso (desde la raíz):  python3 herramientas/fabricas/algebra_teoria_complemento.py"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_2m import RAIZ  # noqa: E402

ORIGEN = "complemento"
PASOS = ("Pasos para resolver un problema:",
         r"\text{1) Define la incógnita.}\\\text{2) Plantea con los datos.}\\\text{3) Resuelve.}\\"
         r"\text{4) Comprueba y responde en el contexto.}")
EXP_PROB = ("Para resolver un problema, identifica qué se pregunta y qué representa cada letra, traduce el enunciado "
            "al lenguaje algebraico, resuelve y responde con una oración en el contexto del problema.")

# subtema -> qué agregar. def: definición (modo matemático); rec: (título, contenido) del recuadro;
# exp: explicación (si estaba vacía); res0: resolución del primer ejemplo (si estaba vacía); ej: ejemplos nuevos.
C = {
    # ---------------- 7° básico · Expresiones algebraicas
    "7B-ALG-EXPR-02": dict(rec=("Traducciones frecuentes:",
                                r"\text{doble: }2x\qquad\text{triple: }3x\qquad\text{mitad: }\dfrac{x}{2}\qquad\text{cuadrado: }x^2\\"
                                r"\text{sucesor: }x+1\qquad\text{antecesor: }x-1\qquad\text{par: }2n\qquad\text{impar: }2n+1")),
    "7B-ALG-EXPR-04": dict(rec=("Valorizar:", r"\text{reemplazar cada variable por su valor, entre paréntesis, y operar}\\"
                                r"\text{potencias}\ \to\ \cdot\ \text{y}\ :\ \to\ +\ \text{y}\ -"),
                           ej=[(r"$\dfrac{a^2-b}{2}+ab$, con $a=-3$ y $b=5$.",
                                r"$\dfrac{(-3)^2-5}{2}+(-3)\cdot5=\dfrac{9-5}{2}-15=2-15=\ro{-13}$.")]),
    "7B-ALG-EXPR-05": dict(defin=r"ax^n+bx^n=(a+b)\,x^n"),
    "7B-ALG-EXPR-06": dict(rec=("Signos de agrupación:", r"+(a-b)=a-b\qquad-(a-b)=-a+b\qquad k(a+b)=ka+kb")),
    "7B-ALG-EXPR-07": dict(exp=EXP_PROB, rec=PASOS,
                           res0=r"$P=2\cdot3x+2(x+2)=6x+2x+4=\ro{8x+4}$.",
                           ej=[(r"Ana tiene $x$ años; su hermano tiene el doble de su edad más $3$ años, y su padre, el triple "
                                r"de la edad de Ana más $5$. Escribe la suma de las tres edades y calcúlala si Ana tiene $10$ años.",
                                r"$x+(2x+3)+(3x+5)=\ro{6x+8}$. Con $x=10$: $6\cdot10+8=\ro{68}$ años.")]),
    # ---------------- 7° básico · Razones y proporciones
    "7B-ALG-PROP-01": dict(ej=[(r"En un curso hay $18$ mujeres y $12$ hombres. ¿Cuál es la razón entre mujeres y hombres?",
                                r"$18:12=3:2$; su valor es $\dfrac{18}{12}=\ro{1{,}5}$: hay $1{,}5$ mujeres por cada hombre.")]),
    "7B-ALG-PROP-03": dict(defin=r"\dfrac{a}{b}=\dfrac{c}{d}\ \Rightarrow\ \dfrac{a+b}{b}=\dfrac{c+d}{d}\quad\text{y}\quad\dfrac{a-b}{b}=\dfrac{c-d}{d}",
                           ej=[(r"Dos números están en la razón $5:2$ y su diferencia es $21$.",
                                r"$\dfrac{a-b}{5-2}=\dfrac{21}{3}=7$: los números son $\ro{35}$ y $\ro{14}$.")]),
    "7B-ALG-PROP-04": dict(ej=[(r"Tres hermanos se reparten $\$72{.}000$ en la razón $1:2:3$.",
                                r"$k=\dfrac{72{.}000}{1+2+3}=12{.}000$: reciben $\ro{\$12{.}000}$, $\ro{\$24{.}000}$ y $\ro{\$36{.}000}$.")]),
    "7B-ALG-PROP-05": dict(ej=[(r"$3$ kg de pan cuestan $\$5{.}400$. ¿Cuánto cuestan $5$ kg?",
                                r"$k=\dfrac{5{.}400}{3}=1{.}800$ pesos por kg: $5\cdot1{.}800=\ro{\$9{.}000}$.")]),
    "7B-ALG-PROP-06": dict(ej=[(r"$4$ pintores tardan $9$ días en pintar una casa. ¿Cuánto tardan $6$ pintores al mismo ritmo?",
                                r"$4\cdot9=6\cdot x\Rightarrow x=\dfrac{36}{6}=\ro{6}$ días.")]),
    "7B-ALG-PROP-07": dict(exp=("Antes de calcular, decide si las magnitudes son directa o inversamente proporcionales: si al "
                                "aumentar una la otra aumenta en la misma razón, es directa (cociente constante); si al "
                                "aumentar una la otra disminuye en la misma razón, es inversa (producto constante)."),
                           rec=("Directa o inversa:", r"\text{directa: }\dfrac{y}{x}=k\qquad\text{inversa: }x\cdot y=k"),
                           res0=r"Más máquinas, menos horas: es inversa. $6\cdot10=4\cdot x\Rightarrow x=\ro{15}$ horas.",
                           ej=[(r"Una receta para $4$ personas usa $300$ g de harina. ¿Cuánta harina se necesita para $10$ personas?",
                                r"Es directa: $\dfrac{300}{4}=\dfrac{x}{10}\Rightarrow x=\ro{750}$ g.")]),
    # ---------------- 8° básico · Función afín
    "8B-ALG-AFIN-01": dict(ej=[(r"$f(x)=\dfrac{1}{2}x-3$",
                                r"Pendiente $m=\ro{\dfrac{1}{2}}$; coeficiente de posición $n=\ro{-3}$.")]),
    "8B-ALG-AFIN-02": dict(defin=r"\text{eje }Y:\ (0,n)\qquad\text{eje }X:\ \left(-\dfrac{n}{m},\,0\right)",
                           ej=[(r"$f(x)=3x-6$", r"$f(0)=-6$: $\ro{(0,-6)}$. $3x-6=0\Rightarrow x=2$: $\ro{(2,0)}$.")]),
    "8B-ALG-AFIN-03": dict(defin=r"m>0:\ \text{creciente}\qquad m<0:\ \text{decreciente}\qquad m=0:\ \text{constante}"),
    "8B-ALG-AFIN-04": dict(defin=r"\text{imagen de }a:\ f(a)\qquad\text{preimagen de }k:\ \text{resolver }f(x)=k",
                           ej=[(r"$f(x)=4x-1$: imagen de $-2$ y preimagen de $11$.",
                                r"$f(-2)=-8-1=\ro{-9}$; $4x-1=11\Rightarrow x=\ro{3}$.")]),
    "8B-ALG-AFIN-05": dict(ej=[(r"Un auto avanza a $80$ km/h. Escribe la distancia recorrida $d$ en función del tiempo $t$ (en horas).",
                                r"$\ro{d(t)=80t}$: es lineal ($n=0$). En $3$ horas, $d(3)=\ro{240}$ km.")]),
    "8B-ALG-AFIN-06": dict(ej=[(r"Un estacionamiento cobra $\$2{.}000$ por día, sin importar cuántas horas se use. Escribe el cobro $C$ según las horas $h$.",
                                r"$\ro{C(h)=2{.}000}$: $C(1)=C(5)=C(10)=2{.}000$. Pendiente $0$; la gráfica es horizontal.")]),
    "8B-ALG-AFIN-07": dict(ej=[(r"Pasa por $(1,4)$ y $(3,0)$.",
                                r"$m=\dfrac{0-4}{3-1}=-2$; $4=-2\cdot1+n\Rightarrow n=6$: $f(x)=\ro{-2x+6}$.")]),
    "8B-ALG-AFIN-08": dict(exp=EXP_PROB, rec=PASOS,
                           res0=r"$f(x)=500x+800$, con $x$ en km. $f(7)=500\cdot7+800=\ro{\$4{.}300}$.",
                           ej=[(r"Un plan de celular cobra $\$9{.}000$ fijos más $\$40$ por cada minuto adicional. Si un mes se "
                                r"pagaron $\$11{.}000$, ¿cuántos minutos adicionales se usaron?",
                                r"$f(x)=40x+9{.}000$. $40x+9{.}000=11{.}000\Rightarrow40x=2{.}000\Rightarrow x=\ro{50}$ minutos.")]),
    # ---------------- 8° básico · Ecuaciones
    "8B-ALG-ECU-02": dict(defin=r"a(b+c)=ab+ac\qquad-(b-c)=-b+c",
                          ej=[(r"$4(2x-1)-3(x+2)=5$",
                               r"$8x-4-3x-6=5\Rightarrow5x-10=5\Rightarrow5x=15\Rightarrow x=\ro{3}$.")]),
    "8B-ALG-ECU-03": dict(rec=("Coeficientes fraccionarios:",
                               r"\text{se multiplica toda la ecuación por el m.c.m. de los denominadores}")),
    "8B-ALG-ECU-04": dict(defin=r"ax+b=c\ \Rightarrow\ x=\dfrac{c-b}{a},\quad a\ne0"),
    "8B-ALG-ECU-05": dict(exp=EXP_PROB, rec=PASOS,
                          res0=r"$2x+5=35\Rightarrow2x=30\Rightarrow x=\ro{15}$. Comprobación: $2\cdot15+5=35$ \checkmark.",
                          ej=[(r"La suma de dos números consecutivos es $47$. ¿Cuáles son?",
                               r"$x+(x+1)=47\Rightarrow2x=46\Rightarrow x=23$: los números son $\ro{23}$ y $\ro{24}$.")]),
    # ---------------- 8° básico · Relaciones y funciones
    "8B-ALG-FUN-01": dict(ej=[(r"$A=\{1,2,3\}$, $B=\{4,5,6,7\}$ y $R=\{(a,b)\in A\times B\mid b=a+3\}$.",
                               r"$R=\{(1,4),(2,5),(3,6)\}$; $\mathrm{Dom}(R)=\ro{\{1,2,3\}}$, $\mathrm{Rec}(R)=\ro{\{4,5,6\}}$; "
                               r"el $7$ está en el codominio, pero no en el recorrido.")]),
    "8B-ALG-FUN-02": dict(ej=[(r"$A=\{a,b,c\}$, $B=\{0,1\}$.",
                               r"$A\times B=\ro{\{(a,0),(a,1),(b,0),(b,1),(c,0),(c,1)\}}$: $3\cdot2=6$ pares.")]),
    "8B-ALG-FUN-03": dict(defin=r"(a,b)\in R:\quad b\ \text{es imagen de}\ a\quad\text{y}\quad a\ \text{es preimagen de}\ b",
                          ej=[(r"$f(x)=x^2$, con dominio $\{-2,-1,0,1,2\}$: imagen de $-2$ y preimágenes de $1$.",
                               r"$f(-2)=\ro{4}$. $x^2=1$ tiene dos preimágenes: $\ro{-1}$ y $\ro{1}$.")]),
    "8B-ALG-FUN-05": dict(defin=r"f(a)=\text{valor de la regla cuando }x=a",
                          ej=[(r"$g(x)=x^2-2x$", r"$g(3)=9-6=\ro{3}$; $g(-2)=4+4=\ro{8}$.")]),
    "8B-ALG-FUN-06": dict(rec=("Prueba de la recta vertical:",
                               r"\text{un gráfico es función si toda recta vertical lo corta a lo más en un punto}"),
                          ej=[(r"Tabla: $x=1,2,3,4$ e $y=3,6,9,12$. Escribe la regla y los pares ordenados.",
                               r"Cada $y$ es el triple de $x$: $\ro{f(x)=3x}$. Pares: $(1,3),(2,6),(3,9),(4,12)$.")]),
    # ---------------- 8° básico · Inecuaciones
    "8B-ALG-INEC-01": dict(ej=[(r"Si $x<5$, ¿qué se cumple para $-3x$?",
                                r"Se multiplica por $-3$ (negativo) y se invierte el signo: $\ro{-3x>-15}$.")]),
    "8B-ALG-INEC-03": dict(defin=r"ax<b,\ a<0\ \Rightarrow\ x>\dfrac{b}{a}"),
    "8B-ALG-INEC-04": dict(rec=("Coeficientes fraccionarios:",
                                r"\text{se multiplica por el m.c.m. (positivo): el signo se mantiene}")),
    "8B-ALG-INEC-05": dict(exp=EXP_PROB, rec=PASOS,
                           res0=r"$2{.}500x\le20{.}000\Rightarrow x\le8$: puede comprar \ro{a lo más $8$} cuadernos.",
                           ej=[(r"Un taxi cobra $\$800$ fijos más $\$500$ por km. Con $\$5{.}800$, ¿cuántos kilómetros se pueden recorrer como máximo?",
                                r"$800+500x\le5{.}800\Rightarrow500x\le5{.}000\Rightarrow x\le10$: \ro{a lo más $10$ km}.")]),
    # ---------------- 1° medio · Factorización
    "1M-ALG-FACT-01": dict(ej=[(r"$6a^2b-9ab^2+3ab$",
                                r"El factor común es $3ab$: $\ro{3ab(2a-3b+1)}$.")]),
    "1M-ALG-FACT-02": dict(defin=r"a(x+y)+b(x+y)=(x+y)(a+b)",
                           ej=[(r"$a(m+1)-(m+1)$", r"$a(m+1)-1\cdot(m+1)=\ro{(m+1)(a-1)}$.")]),
    "1M-ALG-FACT-03": dict(defin=r"ax+ay+bx+by=a(x+y)+b(x+y)=(x+y)(a+b)"),
    "1M-ALG-FACT-06": dict(ej=[(r"$x^2-2x-15$",
                                r"$(-5)\cdot3=-15$ y $-5+3=-2$: $\ro{(x-5)(x+3)}$.")]),
    "1M-ALG-FACT-07": dict(ej=[(r"$27x^3-8$",
                                r"$a=3x$, $b=2$: $\ro{(3x-2)(9x^2+6x+4)}$.")]),
    "1M-ALG-FACT-08": dict(defin=r"ax^2+bx+c=ax^2+px+qx+c,\quad p\cdot q=a\cdot c,\ p+q=b",
                           ej=[(r"$3x^2-5x-2$",
                                r"$a\cdot c=-6$: $-6$ y $1$. $3x^2-6x+x-2=3x(x-2)+(x-2)=\ro{(x-2)(3x+1)}$.")]),
    "1M-ALG-FACT-09": dict(rec=("Orden para factorizar:",
                                r"\text{1) factor común}\\\text{2) caso que corresponda}\\\text{3) revisar si algún factor se puede seguir factorizando}"),
                           ej=[(r"$3x^3-12x^2+12x$",
                                r"$3x(x^2-4x+4)=\ro{3x(x-2)^2}$.")]),
    # ---------------- 1° medio · Productos notables
    "1M-ALG-PNOT-02": dict(ej=[(r"$2ab(3a-b+4)$", r"$\ro{6a^2b-2ab^2+8ab}$.")]),
    "1M-ALG-PNOT-03": dict(ej=[(r"$(3a-2b)(a+4b)$", r"$3a^2+12ab-2ab-8b^2=\ro{3a^2+10ab-8b^2}$.")]),
    "1M-ALG-PNOT-06": dict(ej=[(r"$(y+4)(y+5)$", r"$y^2+(4+5)y+4\cdot5=\ro{y^2+9y+20}$.")]),
    "1M-ALG-PNOT-07": dict(ej=[(r"$(x+3)^3$", r"$x^3+3\cdot x^2\cdot3+3\cdot x\cdot9+27=\ro{x^3+9x^2+27x+27}$.")]),
    "1M-ALG-PNOT-08": dict(ej=[(r"$(x+1)^5$",
                                r"Fila $5$: $1,5,10,10,5,1$: $\ro{x^5+5x^4+10x^3+10x^2+5x+1}$.")]),
    # ---------------- 1° medio · Ecuación de la recta
    "1M-ALG-RECTA-01": dict(defin=r"P(x,y):\ x\ \text{abscisa},\ y\ \text{ordenada}\qquad\text{origen }O(0,0)",
                            ej=[(r"$B(-4,-1)$ y $C(0,-3)$",
                                 r"$B$: $4$ a la izquierda y $1$ hacia abajo: cuadrante \ro{III}. $C$ tiene abscisa $0$: está \ro{sobre el eje $Y$}.")]),
    "1M-ALG-RECTA-02": dict(ej=[(r"$A(-2,3)$ y $B(4,-5)$",
                                 r"$d=\sqrt{6^2+(-8)^2}=\sqrt{100}=\ro{10}$.")]),
    "1M-ALG-RECTA-03": dict(ej=[(r"$(1,5)$ y $(3,1)$",
                                 r"$m=\dfrac{1-5}{3-1}=\ro{-2}$: la recta es decreciente.")]),
    "1M-ALG-RECTA-04": dict(ej=[(r"$y=-\dfrac{1}{2}x-4$",
                                 r"$m=\ro{-\dfrac{1}{2}}$ (baja $1$ cada $2$ unidades en $x$) y corta al eje $Y$ en $\ro{(0,-4)}$.")]),
    "1M-ALG-RECTA-05": dict(ej=[(r"Pasa por $P(-2,1)$ con $m=\dfrac{1}{2}$",
                                 r"$y-1=\dfrac{1}{2}(x+2)\Rightarrow y=\dfrac{1}{2}x+1+1$: $\ro{y=\dfrac{1}{2}x+2}$.")]),
    "1M-ALG-RECTA-06": dict(defin=r"y-y_1=\dfrac{y_2-y_1}{x_2-x_1}\,(x-x_1)",
                            ej=[(r"$A(-1,5)$ y $B(2,-1)$",
                                 r"$m=\dfrac{-1-5}{2+1}=-2$; $y-5=-2(x+1)$: $\ro{y=-2x+3}$.")]),
    "1M-ALG-RECTA-07": dict(ej=[(r"$4x+2y-8=0$",
                                 r"$2y=-4x+8\Rightarrow\ro{y=-2x+4}$: $m=-2$ y $b=4$.")]),
    "1M-ALG-RECTA-08": dict(defin=r"\text{horizontal: }y=c\ \ (m=0)\qquad\text{vertical: }x=a\ \ (m\ \text{no definida})"),
    "1M-ALG-RECTA-09": dict(defin=r"m=\dfrac{p}{q}:\ \text{desde }(0,b)\text{ avanza }q\text{ en }x\text{ y }p\text{ en }y",
                            ej=[(r"$y=-\dfrac{2}{3}x+2$",
                                 r"Pasa por $(0,2)$; avanzando $3$ en $x$ baja $2$: $\ro{(3,0)}$.")]),
    # ---------------- 1° medio · Sistemas
    "1M-ALG-SIST-01": dict(ej=[(r"$\begin{cases}2x-y=4\\x+y=6\end{cases}$, ¿es $(3,2)$ solución?",
                                r"$2\cdot3-2=4$ cumple, pero $3+2=5\ne6$: \ro{no}; debe cumplir las dos.")]),
    "1M-ALG-SIST-03": dict(defin=r"\dfrac{a_1}{a_2}\ne\dfrac{b_1}{b_2}:\ \text{única}\qquad"
                                 r"\dfrac{a_1}{a_2}=\dfrac{b_1}{b_2}\ne\dfrac{c_1}{c_2}:\ \text{ninguna}\qquad"
                                 r"\dfrac{a_1}{a_2}=\dfrac{b_1}{b_2}=\dfrac{c_1}{c_2}:\ \text{infinitas}",
                           ej=[(r"$\begin{cases}kx+2y=3\\6x+4y=5\end{cases}$",
                                r"$\dfrac{k}{6}=\dfrac{2}{4}\Rightarrow k=3$, y $\dfrac{3}{5}\ne\dfrac{2}{4}$: ninguna solución si $\ro{k=3}$; "
                                r"única si $\ro{k\ne3}$.")]),
    "1M-ALG-SIST-04": dict(rec=("Sustitución:", r"\text{despejar una incógnita}\ \to\ \text{reemplazarla en la otra ecuación}"),
                           ej=[(r"$\begin{cases}y=2x-1\\3x+y=9\end{cases}$",
                                r"$3x+(2x-1)=9\Rightarrow5x=10\Rightarrow x=2$; $y=2\cdot2-1=3$: $\ro{(2,3)}$.")]),
    "1M-ALG-SIST-05": dict(defin=r"y=f(x)\ \ \text{e}\ \ y=g(x)\ \Rightarrow\ f(x)=g(x)",
                           ej=[(r"$\begin{cases}y=3x-2\\y=-x+6\end{cases}$",
                                r"$3x-2=-x+6\Rightarrow4x=8\Rightarrow x=2$; $y=4$: $\ro{(2,4)}$.")]),
    "1M-ALG-SIST-06": dict(rec=("Reducción:", r"\text{amplificar para que una incógnita tenga coeficientes opuestos y sumar}"),
                           ej=[(r"$\begin{cases}x+y=10\\x-y=4\end{cases}$",
                                r"Sumando: $2x=14\Rightarrow x=7$; $7+y=10\Rightarrow y=3$: $\ro{(7,3)}$.")]),
    "1M-ALG-SIST-07": dict(rec=PASOS,
                           res0=r"$c$: precio del café; $p$: del pastel. $2c+3p=6{.}600$ y $3c+2p=6{.}900$. Sumando, $c+p=2{.}700$; "
                                r"restando, $c-p=300$. Café $\ro{\$1{.}500}$ y pastel $\ro{\$1{.}200}$.",
                           ej=[(r"En un corral hay gallinas y conejos: $20$ cabezas y $56$ patas. ¿Cuántos hay de cada uno?",
                                r"$g+c=20$ y $2g+4c=56$. Restando el doble de la primera: $2c=16\Rightarrow c=8$; $g=12$: "
                                r"$\ro{12}$ gallinas y $\ro{8}$ conejos.")]),
    # ---------------- 2° medio · Ecuación cuadrática
    "2M-ALG-ECUAD-01": dict(ej=[(r"$(x+2)(x-3)=2x$",
                                 r"$x^2-x-6-2x=0\Rightarrow x^2-3x-6=0$: $a=\ro{1}$, $b=\ro{-3}$, $c=\ro{-6}$.")]),
    "2M-ALG-ECUAD-02": dict(defin=r"ax^2+c=0:\ x^2=-\dfrac{c}{a}\qquad ax^2+bx=0:\ x=0\ \ \text{o}\ \ x=-\dfrac{b}{a}"),
    "2M-ALG-ECUAD-03": dict(defin=r"p\cdot q=0\ \Rightarrow\ p=0\ \ \text{o}\ \ q=0"),
    "2M-ALG-ECUAD-04": dict(ej=[(r"$x^2-4x-12=0$",
                                 r"$(x-2)^2-4-12=0\Rightarrow(x-2)^2=16\Rightarrow x-2=\pm4$: $\ro{x=6}$ o $\ro{x=-2}$.")]),
    "2M-ALG-ECUAD-06": dict(ej=[(r"$4x^2-12x+9=0$",
                                 r"$\Delta=144-144=0$: \ro{una solución real (doble)}, $x=\dfrac{12}{8}=\dfrac{3}{2}$.")]),
    "2M-ALG-ECUAD-07": dict(ej=[(r"$x^2-7x+10=0$",
                                 r"$x_1+x_2=\ro{7}$; $x_1\cdot x_2=\ro{10}$ (las soluciones son $2$ y $5$).")]),
    "2M-ALG-ECUAD-09": dict(rec=("Condiciones frecuentes:",
                                 r"\text{solución conocida: se reemplaza}\qquad\text{raíces iguales: }\Delta=0\\"
                                 r"\text{suma o producto dado: }x_1+x_2=-\dfrac{b}{a},\ \ x_1x_2=\dfrac{c}{a}")),
    "2M-ALG-ECUAD-10": dict(rec=PASOS,
                            res0=r"Ancho $x$, largo $x+3$: $x(x+3)=40\Rightarrow x^2+3x-40=0\Rightarrow(x+8)(x-5)=0$. "
                                 r"Se descarta $-8$: mide $\ro{5}$ cm por $\ro{8}$ cm.",
                            ej=[(r"El producto de dos números naturales consecutivos es $132$. ¿Cuáles son?",
                                 r"$n(n+1)=132\Rightarrow n^2+n-132=0\Rightarrow(n+12)(n-11)=0$. Como son naturales, "
                                 r"$n=11$: los números son $\ro{11}$ y $\ro{12}$.")]),
    # ---------------- 2° medio · Cambio porcentual
    "2M-ALG-EXP-06": dict(rec=("Cambio porcentual constante:",
                               r"C_n=C_0\cdot\left(1\pm\dfrac{r}{100}\right)^n"),
                          res0=r"Factor $1{,}04$: $50{.}000\cdot1{,}04^3=50{.}000\cdot1{,}124864\approx\ro{56{.}243}$ habitantes.",
                          ej=[(r"Un auto de $\$12{.}000{.}000$ pierde un $15\%$ de su valor cada año. ¿Cuánto valdrá en $2$ años?",
                               r"Factor $0{,}85$: $12{.}000{.}000\cdot0{,}85^2=12{.}000{.}000\cdot0{,}7225=\ro{\$8{.}670{.}000}$.")]),
    # ---------------- 2° medio · Función cuadrática
    "2M-ALG-FCUAD-02": dict(ej=[(r"$f(x)=-3x^2+x-7$", r"$f(0)=-7$: $\ro{(0,-7)}$.")]),
    "2M-ALG-FCUAD-03": dict(ej=[(r"$f(x)=2x^2-8$",
                                 r"$2x^2-8=0\Rightarrow x^2=4\Rightarrow x=\pm2$: $\ro{(2,0)}$ y $\ro{(-2,0)}$.")]),
    "2M-ALG-FCUAD-04": dict(ej=[(r"$f(x)=x^2-6x+9$",
                                 r"$\Delta=36-36=0$: la parábola \ro{toca al eje $X$ en un punto}, $(3,0)$.")]),
    "2M-ALG-FCUAD-05": dict(ej=[(r"$f(x)=-x^2+6x-5$",
                                 r"$x_v=\dfrac{-6}{-2}=3$; $f(3)=-9+18-5=4$: $\ro{V(3,4)}$, un máximo porque $a<0$.")]),
    "2M-ALG-FCUAD-06": dict(ej=[(r"$f(x)=2x^2-8x+3$", r"$x=\dfrac{8}{4}$: $\ro{x=2}$.")]),
    "2M-ALG-FCUAD-07": dict(defin=r"a>0:\ \text{mínimo}\ f\!\left(-\dfrac{b}{2a}\right)\qquad a<0:\ \text{máximo}\ f\!\left(-\dfrac{b}{2a}\right)",
                            ej=[(r"$f(x)=x^2+2x-8$",
                                 r"$x_v=-1$; $f(-1)=1-2-8=-9$: \ro{mínimo $-9$}, porque $a>0$.")]),
    "2M-ALG-FCUAD-08": dict(defin=r"\mathrm{Dom}\,f=\mathbb{R}\qquad a>0:\ \mathrm{Rec}\,f=\left[k,+\infty\right[\qquad a<0:\ \mathrm{Rec}\,f=\left]-\infty,k\right]",
                            ej=[(r"$f(x)=x^2-4x+7$",
                                 r"$x_v=2$; $f(2)=4-8+7=3$ y $a>0$: $\mathrm{Rec}\,f=\ro{\left[3,+\infty\right[}$.")]),
    "2M-ALG-FCUAD-09": dict(defin=r"|a|>1:\ \text{más cerrada}\qquad0<|a|<1:\ \text{más abierta}\qquad a<0:\ \text{abre hacia abajo}",
                            ej=[(r"$h(x)=-\dfrac{1}{3}x^2$",
                                 r"$|a|=\dfrac{1}{3}<1$: \ro{más abierta} que $x^2$; como $a<0$, \ro{abre hacia abajo}.")]),
    "2M-ALG-FCUAD-10": dict(ej=[(r"$f(x)=x^2-8x+10$",
                                 r"$(x^2-8x+16)-16+10=\ro{(x-4)^2-6}$; $V(4,-6)$.")]),
    "2M-ALG-FCUAD-11": dict(rec=("Análisis de una función cuadrática:",
                                 r"\text{concavidad}\ \to\ \text{cortes con los ejes}\ \to\ \text{vértice y eje}\ \to\ \text{máximo o mínimo}\ \to\ \text{recorrido}"),
                            res0=r"$a=6>0$: el vértice es un mínimo. $v=\dfrac{240}{2\cdot6}=\ro{20}$.",
                            ej=[(r"Se lanza una pelota hacia arriba y su altura, en metros, es $h(t)=-5t^2+20t$, con $t$ en segundos. "
                                 r"¿Cuál es la altura máxima y en qué instante la alcanza?",
                                 r"$t_v=\dfrac{-20}{-10}=2$ s; $h(2)=-20+40=20$: \ro{$20$ m a los $2$ s}.")]),
    # ---------------- 2° medio · Función inversa
    "2M-ALG-INV-07": dict(defin=r"y=f(x)\ \Leftrightarrow\ x=f^{-1}(y)",
                          res0=r"$600k+900=7{.}500\Rightarrow600k=6{.}600\Rightarrow k=\ro{11}$ km. Con la inversa: "
                               r"$C^{-1}(y)=\dfrac{y-900}{600}$ y $C^{-1}(7{.}500)=11$.",
                          ej=[(r"La temperatura en grados Fahrenheit es $F(c)=1{,}8c+32$. Encuentra la inversa y úsala para "
                               r"convertir $77$ °F a grados Celsius.",
                               r"$F^{-1}(f)=\dfrac{f-32}{1{,}8}$; $F^{-1}(77)=\dfrac{45}{1{,}8}=\ro{25}$ °C.")]),
    # ---------------- 3° medio · Función exponencial
    "3M-ALG-FEXP-01": dict(ej=[(r"$f(x)=\left(\dfrac{1}{2}\right)^x$: calcula $f(3)$ y $f(-2)$.",
                                r"$f(3)=\ro{\dfrac{1}{8}}$; $f(-2)=2^2=\ro{4}$.")]),
    "3M-ALG-FEXP-02": dict(defin=r"f(x)=b^x:\ \mathrm{Dom}=\mathbb{R},\ \mathrm{Rec}=\left]0,+\infty\right[,\ \text{asíntota }y=0,\ \text{pasa por }(0,1)",
                           ej=[(r"$f(x)=\left(\dfrac{1}{2}\right)^x$",
                                r"Puntos $(-1,2)$, $(0,1)$, $\left(1,\dfrac12\right)$; base entre $0$ y $1$: \ro{decreciente}.")]),
    "3M-ALG-FEXP-03": dict(ej=[(r"$f(x)=-3^x+2$",
                                r"$A=-1$ refleja: asíntota $y=2$ y recorrido $\ro{\left]-\infty,2\right[}$; $f(0)=-1+2=\ro{1}$.")]),
    "3M-ALG-FEXP-05": dict(ej=[(r"$f(0)=80$, $f(2)=20$",
                                r"$C=80$; $80a^2=20\Rightarrow a^2=\dfrac14\Rightarrow a=\dfrac12$: $\ro{f(x)=80\cdot\left(\dfrac{1}{2}\right)^x}$.")]),
    "3M-ALG-FEXP-06": dict(ej=[(r"Un auto de $\$10{.}000{.}000$ pierde un $20\%$ de su valor cada año.",
                                r"$V(t)=10{.}000{.}000\cdot0{,}8^t$; $V(2)=\ro{\$6{.}400{.}000}$.")]),
    "3M-ALG-FEXP-07": dict(defin=r"\text{duplicación: }Q(t)=Q_0\cdot2^{t/T}\qquad\text{vida media: }Q(t)=Q_0\cdot\left(\dfrac12\right)^{t/T}",
                           ej=[(r"Una sustancia de $80$ g tiene una vida media de $5$ años. ¿Cuánto queda a los $15$ años?",
                                r"$Q(15)=80\cdot\left(\dfrac12\right)^{15/5}=80\cdot\dfrac18=\ro{10}$ g.")]),
    # ---------------- 3° medio · Función logarítmica
    "3M-ALG-LOG-02": dict(ej=[(r"$f(x)=\log_2x$",
                               r"Pasa por $\left(\dfrac12,-1\right)$, $(1,0)$, $(2,1)$ y $(8,3)$; base mayor que $1$: \ro{creciente}.")]),
    "3M-ALG-LOG-04": dict(ej=[(r"$\log_5125$", r"$\dfrac{\log125}{\log5}=\dfrac{3\log5}{\log5}=\ro{3}$; en efecto, $5^3=125$.")]),
    "3M-ALG-LOG-05": dict(ej=[(r"$f(x)=\log_2(x-3)+1$",
                               r"Derecha $3$, arriba $1$; asíntota $x=3$; dominio $\left]3,+\infty\right[$; \ro{creciente}.")]),
    "3M-ALG-LOG-06": dict(defin=r"f(x)=A\log_b(x-h)+k:\ \ \mathrm{Dom}=\left]h,+\infty\right[,\ \ \text{asíntota }x=h",
                          ej=[(r"$f(x)=\log_3(x+9)-2$",
                               r"Dominio $x>-9$, asíntota $x=-9$. $\log_3(x+9)=2\Rightarrow x+9=9\Rightarrow x=0$, y $f(0)=2-2=0$: "
                               r"corta a ambos ejes en el \ro{origen $(0,0)$}.")]),
    "3M-ALG-LOG-07": dict(ej=[(r"$\log_3(2x+1)=2$",
                               r"$2x+1=3^2=9\Rightarrow\ro{x=4}$. El argumento queda $9>0$ \checkmark.")]),
    "3M-ALG-LOG-08": dict(ej=[(r"Un sonido tiene intensidad $I=10^6I_0$. ¿Cuál es su nivel en decibeles?",
                               r"$L=10\log10^6=10\cdot6=\ro{60}$ dB.")]),
    # ---------------- 4° medio · Funciones potencia
    "4M-ALG-POT-01": dict(ej=[(r"$g(x)=-3x^2$; $g(-2)$", r"$-3\cdot(-2)^2=-3\cdot4=\ro{-12}$.")]),
    "4M-ALG-POT-02": dict(defin=r"n\ \text{par}:\ \mathrm{Dom}=\mathbb{R},\ \mathrm{Rec}=\left[0,+\infty\right[,\ f(-x)=f(x)",
                          ej=[(r"Compara $x^2$ y $x^4$ en $x=\dfrac12$ y en $x=2$.",
                               r"En $\dfrac12$: $\dfrac14$ y $\dfrac1{16}$ ($x^4$ \ro{más plana} cerca de $0$). En $2$: $4$ y $16$ ($x^4$ \ro{más empinada}).")]),
    "4M-ALG-POT-03": dict(defin=r"n\ \text{impar}:\ \mathrm{Dom}=\mathrm{Rec}=\mathbb{R},\ f(-x)=-f(x)",
                          ej=[(r"$f(x)=x^5$", r"$f(-x)=(-x)^5=-x^5=-f(x)$: \ro{impar}; $f(-1)=-1$, $f(1)=1$; creciente.")]),
    "4M-ALG-POT-04": dict(defin=r"x^{-n}=\dfrac{1}{x^n},\ \ x\ne0\qquad\text{asíntotas }x=0\ \text{e}\ y=0",
                          ej=[(r"$f(x)=x^{-3}$", r"$f(x)=\dfrac{1}{x^3}$: impar; $f(-1)=-1$, $f(2)=\dfrac18$; recorrido $\ro{\mathbb{R}-\{0\}}$.")]),
    "4M-ALG-POT-05": dict(defin=r"|a|>1:\ \text{estira}\qquad0<|a|<1:\ \text{comprime}\qquad a<0:\ \text{refleja respecto del eje }x",
                          ej=[(r"$f(x)=\dfrac{1}{2}x^3$",
                               r"$f(2)=4$ en vez de $8$: \ro{compresión} vertical a la mitad; sigue creciente y su recorrido es $\mathbb{R}$.")]),
    "4M-ALG-POT-06": dict(defin=r"f(-x)=f(x):\ \text{par}\qquad f(-x)=-f(x):\ \text{impar}"),
    "4M-ALG-POT-07": dict(ej=[(r"$f(x)=(x+1)^2-4$",
                               r"$(0,0)$ pasa a $\ro{(-1,-4)}$: es el mínimo; recorrido $\left[-4,+\infty\right[$.")]),
    "4M-ALG-POT-08": dict(defin=r"f(x)=ax^n\ \Rightarrow\ f(cx)=c^n\cdot f(x)",
                          res0=r"$I(3d)=\dfrac{k}{9d^2}=\dfrac{1}{9}I(d)$: la intensidad \ro{se reduce a la novena parte}.",
                          ej=[(r"El volumen de un cubo de arista $x$ es $V(x)=x^3$. ¿Qué pasa con el volumen si la arista se duplica?",
                               r"$V(2x)=(2x)^3=8x^3$: el volumen \ro{se multiplica por $8$}.")]),
}


def deshacer(b):
    agregados = b.pop("complemento", [])
    for k in agregados:
        if k == "definicion":
            b["definicion"] = ""
        elif k == "recuadro":
            b["recuadro"] = None
        elif k == "explicacion":
            b["explicacion"] = ""
        elif k == "resolucion":
            b["ejemplos"][0]["resolucion"] = ""
    b["ejemplos"] = [e for e in b["ejemplos"] if e.get("origen") != ORIGEN]


def aplicar(b, c):
    agregados = []
    tiene_def = bool(b.get("definicion") or b.get("recuadro") or b.get("recordemos"))
    if not tiene_def and c.get("defin"):
        b["definicion"] = c["defin"]
        agregados.append("definicion")
    elif not tiene_def and c.get("rec"):
        b["recuadro"] = {"titulo": c["rec"][0], "contenido": c["rec"][1]}
        agregados.append("recuadro")
    if c.get("exp") and not b.get("explicacion", "").strip():
        b["explicacion"] = c["exp"]
        agregados.append("explicacion")
    if c.get("res0") and b["ejemplos"] and not b["ejemplos"][0].get("resolucion", "").strip():
        b["ejemplos"][0]["resolucion"] = c["res0"]
        agregados.append("resolucion")
    for e, r in c.get("ej", []):
        b["ejemplos"].append({"enunciado": e, "resolucion": r, "origen": ORIGEN})
    if c.get("ej"):
        agregados.append("ejemplos")
    if agregados:
        b["complemento"] = agregados


def main():
    cat = json.load(open(os.path.join(RAIZ, "curriculo", "algebra.json"), encoding="utf-8"))
    usados, n = set(), {"definicion": 0, "recuadro": 0, "explicacion": 0, "resolucion": 0, "ejemplos": 0}
    for cont in cat["contenidos"]:
        ruta = os.path.join(RAIZ, cont["carpeta"], "teoria.json")
        teo = json.load(open(ruta, encoding="utf-8"))
        for b in teo["bloques"]:
            deshacer(b)
            c = C.get(b["subtema"])
            if not c:
                continue
            usados.add(b["subtema"])
            aplicar(b, c)
            for k in b.get("complemento", []):
                n[k] += len(c["ej"]) if k == "ejemplos" else 1
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(teo, f, ensure_ascii=False, indent=1)
    sobran = set(C) - usados
    if sobran:
        sys.exit(f"subtemas del complemento que no existen: {sorted(sobran)}")
    print(f"bloques completados: {len(usados)} · definiciones {n['definicion']} · recuadros {n['recuadro']} · "
          f"explicaciones {n['explicacion']} · resoluciones {n['resolucion']} · ejemplos nuevos {n['ejemplos']}")


if __name__ == "__main__":
    main()
