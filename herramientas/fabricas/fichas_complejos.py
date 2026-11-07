"""Ficha ampliada (v3): números complejos 3°M. 13 subtemas, 2 a 4 ejemplos y 8 a 10 ejercicios por subtema."""
from fractions import Fraction as Q
from ficha import Ficha


def plano(puntos, esc=0.45, r=5, extra=""):
    t = [rf"\begin{{tikzpicture}}[scale={esc}]\draw[->] ({-r-0.5},0)--({r+0.6},0) node[right]{{\small Re}};\draw[->] (0,{-r-0.5})--(0,{r+0.6}) node[above]{{\small Im}};"]
    t.append(rf"\foreach \k in {{-{r},...,{r}}} {{\draw[gray!40] (\k,-{r})--(\k,{r}); \draw[gray!40] (-{r},\k)--({r},\k);}}")
    t.append(extra)
    for x, y, lab in puntos:
        t.append(rf"\fill[mprojo] ({x},{y}) circle (3pt) node[above right,font=\small]{{${lab}$}};")
    t.append(r"\end{tikzpicture}")
    return "".join(t)


PARALELOGRAMO = r"\begin{center}" + plano([(3, 1, "z_1=3+i"), (1, 3, "z_2=1+3i"), (4, 4, "z_1+z_2")], 0.42,
    extra=r"\draw[->,thick,mpazul] (0,0)--(3,1); \draw[->,thick,mpazul] (0,0)--(1,3); \draw[->,thick,mprojo] (0,0)--(4,4); \draw[dashed] (3,1)--(4,4)--(1,3);") + r"\end{center}"
ROTACION = r"\begin{center}" + plano([(2, 1, "z=2+i"), (-1, 2, "iz"), (-2, -1, "i^2z"), (1, -2, "i^3z")], 0.42,
    extra=r"\foreach \x/\y in {2/1,-1/2,-2/-1,1/-2} \draw[->,mpazul] (0,0)--(\x,\y); \draw[->,mprojo,dashed] (1.2,0.6) arc (26.57:116.57:1.34);") + r"\end{center}"
CONJ_MOD = r"\begin{center}" + plano([(3, 4, "z=3+4i"), (3, -4, r"\bar z=3-4i")], 0.42,
    extra=r"\draw[thick,mpazul] (0,0)--(3,4) node[midway,left,font=\small]{$|z|=5$}; \draw[dashed] (3,4)--(3,-4); \draw[gray] (0,0)--(3,-4);") + r"\end{center}"
CICLO_I = r"""\begin{center}\begin{tikzpicture}[scale=1.1]
\draw[gray] (0,0) circle (1); \foreach \a/\l in {0/{i^0=1},90/{i^1=i},180/{i^2=-1},270/{i^3=-i}} {\fill[mprojo] (\a:1) circle (1.6pt); \node[font=\small] at (\a:1.55) {$\l$};}
\draw[->,mpazul,thick] (20:0.6) arc (20:340:0.6); \node[mpazul,font=\scriptsize] at (0,0) {$\cdot\,i$};
\end{tikzpicture}\end{center}"""

f = Ficha(r"$3^\circ$ Medio", r"Números Complejos ($\mathbb{C}$)", "1",
          r"Resolver problemas de adición, sustracción, multiplicación y división de números complejos C, en forma pictórica, simbólica y con uso de herramientas tecnológicas.",
          r"$3^\circ$ medio",
          ["Reconocen la unidad imaginaria, calculan raíces de números negativos y potencias de $i$.",
           "Escriben complejos en forma binomial, identifican parte real e imaginaria y aplican la igualdad de complejos.",
           "Representan complejos en el plano complejo e interpretan geométricamente la suma y la multiplicación por $i$.",
           "Suman, restan, multiplican y dividen complejos en forma binomial.",
           "Calculan el conjugado, el módulo y el inverso multiplicativo.",
           "Resuelven ecuaciones lineales y cuadráticas en $\\mathbb{C}$ y problemas en contexto, verificando con herramientas tecnológicas."],
          r"Un \textbf{número complejo} es de la forma $z=a+bi$, con $a,b\in\mathbb{R}$ e $i$ la \textbf{unidad imaginaria}, que cumple $i^2=-1$. $a$ es la \textbf{parte real} y $b$ la \textbf{parte imaginaria}.\[\mathbb{C}=\{a+bi\ /\ a,b\in\mathbb{R}\}\qquad\mathbb{R}\subset\mathbb{C}\]",
          r"$3+2i$ \ ; \ $-5i$ \ ; \ $7$ \ ; \ $\sqrt{-16}=4i$",
          oa_guia=r"Operar con números complejos en forma binomial y representarlos en el plano complejo para resolver problemas y ecuaciones.")
f.sub("La unidad imaginaria",
      r"La ecuación $x^2+1=0$ no tiene solución real. Se define $i=\sqrt{-1}$, de modo que $i^2=-1$. Así, la raíz cuadrada de un número negativo se escribe con $i$.",
      formula=r"\sqrt{-a}=\sqrt{a}\cdot i\qquad(a>0)",
      ejemplos=[r"$\sqrt{-49}=\sqrt{49}\cdot i=\ro{7i}$", r"$\sqrt{-12}=\sqrt{4\cdot3}\,i=\ro{2\sqrt3\,i}$", r"$\sqrt{-4}\cdot\sqrt{-9}=2i\cdot3i=6i^2=\ro{-6}$ \ (no $\sqrt{36}=6$)."],
      instr="Escribir con $i$ y calcular.",
      ejercicios=[r"$\sqrt{-25}$", r"$\sqrt{-7}$", r"$\sqrt{-4}+\sqrt{-9}$", r"$\sqrt{-12}$", r"$\sqrt{-50}$", r"$-\sqrt{-81}$", r"$\sqrt{-1}\cdot\sqrt{-1}$",
                  r"$\sqrt{-2}\cdot\sqrt{-8}$", r"$3\sqrt{-16}-\sqrt{-36}$", r"$\sqrt{-\dfrac{9}{4}}$"], cols=3)
f.sub("Potencias de $i$",
      r"Las potencias de $i$ se repiten cada $4$: para calcular $i^n$ se divide $n$ por $4$ y se usa el resto.",
      extra=CICLO_I, recuadro=("Potencias de $i$:", r"i^1=i\qquad i^2=-1\qquad i^3=-i\qquad i^4=1\qquad i^n=i^{\,r},\ r=\text{resto de }n:4"),
      ejemplos=[r"$i^{23}$: \ $23=4\cdot5+3$, entonces $i^{23}=i^3=\ro{-i}$", r"$i^{100}=(i^4)^{25}=\ro{1}$", r"$i^{-1}=\dfrac{1}{i}=\dfrac{i}{i^2}=\ro{-i}$"],
      instr="Calcular.",
      ejercicios=[r"$i^6$", r"$i^{15}$", r"$i^{40}$", r"$i^{101}$", r"$i^{2026}$", r"$i^{-2}$", r"$i^5+i^6$", r"$i^{10}\cdot i^{7}$", r"$i+i^2+i^3+i^4$", r"$(-i)^3$"], cols=4)
f.sub("Forma binomial e igualdad de complejos",
      r"Un complejo en \textbf{forma binomial} es $a+bi$. Dos complejos son iguales si tienen igual parte real e igual parte imaginaria. Si $b=0$ es real; si $a=0$ (y $b\neq0$) es \textbf{imaginario puro}.",
      formula=r"a+bi=c+di\quad\Longleftrightarrow\quad a=c\ \text{ y }\ b=d",
      ejemplos=[r"$z=-2+5i$: \ $\mathrm{Re}(z)=\ro{-2}$, $\mathrm{Im}(z)=\ro{5}$.", r"$(x+2)+(y-1)i=5+3i\Rightarrow x+2=5,\ y-1=3\Rightarrow\ro{x=3,\ y=4}$",
                r"$z=(k-4)+7i$ es imaginario puro si $k-4=0$, es decir, $\ro{k=4}$."],
      instr="Identificar $\\mathrm{Re}(z)$ e $\\mathrm{Im}(z)$ (1 a 6) o encontrar los reales $x$, $y$ o $k$ (7 a 10).",
      ejercicios=[r"$4-3i$", r"$-1+6i$", r"$-7i$", r"$5$", r"$\dfrac12+2i$", r"$\sqrt{2}-\pi i$", r"$x+yi=3-8i$", r"$(2x)+(y+3)i=6$",
                  r"$(x-y)+(x+y)i=2+6i$", r"$(k+1)+(k^2-1)i$ es real"], cols=2)
f.sub("Representación en el plano complejo",
      r"El complejo $z=a+bi$ se representa como el punto $(a,b)$ (o como un vector desde el origen) del \textbf{plano complejo}: el eje horizontal es el \textbf{real} y el vertical el \textbf{imaginario}.",
      extra=r"\begin{center}" + plano([(3, 2, "3+2i"), (-4, 1, "-4+i"), (-2, -3, "-2-3i"), (0, 4, "4i")], 0.42) + r"\end{center}",
      ejemplos=[r"$-2+5i$ es el punto $(-2,5)$, en el \ro{II cuadrante}.", r"$4i$ está sobre el \ro{eje imaginario} y $-3$ sobre el \ro{eje real}.",
                r"El punto $(1,-6)$ representa a $\ro{1-6i}$."],
      instr="Representar en el plano complejo (1 a 6) o escribir el complejo (7 a 9).",
      ejercicios=[r"$4-3i$", r"$-1+4i$", r"$-5i$", r"$2$", r"$-3-3i$", r"$\dfrac{5}{2}+i$", r"Punto $(0,-2)$", r"Punto $(-4,4)$", r"Punto $(3,0)$"], cols=3)
f.sub("Adición y sustracción",
      r"Se suman (o restan) las partes reales entre sí y las imaginarias entre sí. Gráficamente, la suma corresponde a la \textbf{regla del paralelogramo}.",
      extra=PARALELOGRAMO, formula=r"(a+bi)\pm(c+di)=(a\pm c)+(b\pm d)i",
      ejemplos=[r"$(3+i)+(1+3i)=\ro{4+4i}$", r"$(-4+7i)-(6-3i)=-4-6+(7+3)i=\ro{-10+10i}$", r"$(2+3i)+(1-i)-(4+5i)=\ro{-1-3i}$"],
      instr="Calcular.",
      ejercicios=[r"$(2-i)+(-2-i)$", r"$5i-(-3)$", r"$(1-6i)+(4+6i)$", r"$(2+3i)+(1-i)-(4+5i)$", r"$(7-2i)-(7+2i)$", r"$\left(\tfrac12+\tfrac34i\right)-\left(\tfrac14-\tfrac12i\right)$",
                  r"$(-3+4i)+(3-4i)$", r"$(0{,}5-1{,}2i)+(1{,}5+0{,}2i)$", r"$(\sqrt2+i)-(\sqrt2-i)$", r"$-(4-i)-(2+3i)$"], cols=2)
f.sub("Multiplicación por un real y por $i$",
      r"Multiplicar por un real $k$ multiplica ambas partes (estira o encoge el vector). Multiplicar por $i$ \textbf{rota} el vector $90^\circ$ en sentido antihorario.",
      extra=ROTACION, formula=r"k(a+bi)=ka+kbi\qquad i(a+bi)=-b+ai",
      ejemplos=[r"$3(1-2i)-2(4+i)=3-6i-8-2i=\ro{-5-8i}$", r"$i(2+i)=2i+i^2=\ro{-1+2i}$ \ (rotó $90^\circ$)", r"$-1\cdot(2+i)=\ro{-2-i}$ \ (rotó $180^\circ$, como $i^2$)."],
      instr="Calcular y, en 7 a 9, describir la transformación en el plano.",
      ejercicios=[r"$4(2-3i)$", r"$-\dfrac12(6+4i)$", r"$3(1-2i)-2(4+i)$", r"$i(3+4i)$", r"$-i(1-i)$", r"$2i(5-3i)$", r"$i(1+2i)$", r"$i^2(3-i)$", r"$-i(4i)$"], cols=3)
f.sub("Multiplicación", r"Se aplica la propiedad distributiva y se reemplaza $i^2=-1$.",
      formula=r"(a+bi)(c+di)=(ac-bd)+(ad+bc)i",
      ejemplos=[r"$(2+3i)(1+4i)=2+8i+3i+12\az{i^2}=2+11i\az{-12}=\ro{-10+11i}$", r"$(1+i)^2=1+2i+i^2=\ro{2i}$", r"$(3+4i)(3-4i)=9-16i^2=\ro{25}$"],
      instr="Calcular.",
      ejercicios=[r"$(3-i)(2+5i)$", r"$(4+2i)(-3+i)$", r"$(1+i)(1-i)$", r"$(2-3i)^2$", r"$(1-2i)^3$", r"$(5+i)(2-3i)$", r"$(1+i)^4$", r"$(-2+i)(-2-i)$",
                  r"$(2+i)(3-i)+(1-4i)$", r"$(\sqrt3+i)^2$"], cols=3)
f.sub("Conjugado",
      r"El \textbf{conjugado} de $z=a+bi$ es $\bar z=a-bi$: es el reflejo de $z$ respecto del eje real. La suma y el producto de un complejo con su conjugado son reales.",
      formula=r"\bar z=a-bi\qquad z+\bar z=2a\qquad z\cdot\bar z=a^2+b^2",
      ejemplos=[r"$z=-5+2i$: \ $\bar z=\ro{-5-2i}$", r"$z=2-3i$: \ $z+\bar z=\ro{4}$, \ $z\cdot\bar z=4+9=\ro{13}$", r"$\overline{(1+i)(2-i)}=\overline{3+i}=\ro{3-i}$, igual a $(1-i)(2+i)$."],
      instr="Calcular.",
      ejercicios=[r"$\overline{4+7i}$", r"$\overline{-3i}$", r"$\overline{6}$", r"$z+\bar z$ si $z=-1+5i$", r"$z-\bar z$ si $z=3-2i$", r"$z\cdot\bar z$ si $z=4+i$",
                  r"$z\cdot\bar z$ si $z=-6-8i$", r"$\overline{(2+i)+(3-4i)}$", r"$\overline{(2+i)^2}$", r"$z$ si $\bar z=1-9i$"], cols=3)
f.sub("Módulo",
      r"El \textbf{módulo} $|z|$ es la distancia de $z$ al origen; se calcula con el teorema de Pitágoras. La distancia entre dos complejos es el módulo de su diferencia.",
      extra=CONJ_MOD, formula=r"|z|=\sqrt{a^2+b^2}=\sqrt{z\cdot\bar z}\qquad d(z,w)=|z-w|",
      ejemplos=[r"$z=3+4i$: \ $|z|=\sqrt{9+16}=\ro{5}$", r"$|-2+2i|=\sqrt{8}=\ro{2\sqrt2}$", r"Distancia entre $1+2i$ y $4+6i$: $|3+4i|=\ro{5}$"],
      instr="Calcular el módulo (1 a 7) o la distancia (8 a 10).",
      ejercicios=[r"$-5+12i$", r"$6-8i$", r"$1+i$", r"$-9i$", r"$8+15i$", r"$-2+3i$", r"$\dfrac35-\dfrac45i$", r"$2+i$ y $5+5i$", r"$-1-i$ y $2+3i$", r"$i$ y $-i$"], cols=3)
f.sub("División", r"Se amplifica la fracción por el \textbf{conjugado del denominador}, que así se vuelve real.",
      formula=r"\dfrac{a+bi}{c+di}=\dfrac{(a+bi)(c-di)}{c^2+d^2}",
      ejemplos=[r"$\dfrac{5}{1+2i}=\dfrac{5(1-2i)}{(1+2i)(1-2i)}=\dfrac{5-10i}{5}=\ro{1-2i}$", r"$\dfrac{3+4i}{1-i}=\dfrac{(3+4i)(1+i)}{2}=\dfrac{-1+7i}{2}=\ro{-\dfrac12+\dfrac72i}$",
                r"$\dfrac{2+3i}{i}=\dfrac{(2+3i)(-i)}{1}=\ro{3-2i}$"],
      instr="Dividir y expresar en forma binomial.",
      ejercicios=[r"$\dfrac{10+5i}{2+i}$", r"$\dfrac{2+3i}{i}$", r"$\dfrac{7-i}{3+4i}$", r"$\dfrac{4+2i}{1+i}$", r"$\dfrac{13}{2+3i}$", r"$\dfrac{1+i}{1-i}$", r"$\dfrac{6i}{1-i}$",
                  r"$\dfrac{-4+3i}{2-i}$", r"$\dfrac{(2+i)^2}{1-i}$"], cols=3)
f.sub("Inverso multiplicativo",
      r"Todo complejo distinto de $0$ tiene \textbf{inverso}: el número que multiplicado por él da $1$. Se obtiene dividiendo el conjugado por el cuadrado del módulo.",
      formula=r"z^{-1}=\dfrac{1}{z}=\dfrac{\bar z}{|z|^2}=\dfrac{a-bi}{a^2+b^2}",
      ejemplos=[r"$(3+4i)^{-1}=\dfrac{3-4i}{25}=\ro{\dfrac{3}{25}-\dfrac{4}{25}i}$", r"$i^{-1}=\dfrac{-i}{1}=\ro{-i}$", r"$(1-i)^{-1}=\dfrac{1+i}{2}=\ro{\dfrac12+\dfrac12i}$; \ comprobación: $(1-i)\dfrac{1+i}{2}=\dfrac{2}{2}=1$."],
      instr="Calcular el inverso y comprobar.",
      ejercicios=[r"$1+i$", r"$2-i$", r"$-i$", r"$3i$", r"$1+2i$", r"$5$", r"$-3+4i$", r"$\dfrac{1}{2}+\dfrac{\sqrt3}{2}i$"], cols=4)
f.sub("Ecuaciones con números complejos",
      r"Las ecuaciones de primer grado se resuelven como en $\mathbb{R}$, despejando y dividiendo en forma binomial. También se puede plantear $z=x+yi$ e igualar partes.",
      ejemplos=[r"$(2+i)z=5\Rightarrow z=\dfrac{5}{2+i}=\dfrac{5(2-i)}{5}=\ro{2-i}$", r"$z+3i=2-iz\Rightarrow z(1+i)=2-3i\Rightarrow z=\dfrac{2-3i}{1+i}=\ro{-\dfrac12-\dfrac52i}$",
                r"$z+2\bar z=6-i$ con $z=x+yi$: $3x-yi=6-i\Rightarrow x=2,\ y=1$: \ $\ro{z=2+i}$"],
      instr="Resolver en $\\mathbb{C}$.",
      ejercicios=[r"$z+(3-i)=5+2i$", r"$2z-4i=6$", r"$iz=3+i$", r"$(1-i)z=4$", r"$(3+4i)z=25$", r"$(1+i)z=3-i$", r"$z-\bar z=8i$ y $\mathrm{Re}(z)=1$",
                  r"$2z+\bar z=9+2i$", r"$(a+bi)(1+i)=4+2i$", r"$\dfrac{z}{1-i}=2+i$"], cols=2)
f.sub("Ecuaciones cuadráticas con soluciones complejas", r"Si el discriminante $\Delta=b^2-4ac$ es negativo, la ecuación tiene dos soluciones complejas \textbf{conjugadas}.",
      formula=r"x=\dfrac{-b\pm\sqrt{\Delta}}{2a},\qquad\Delta<0\ \Rightarrow\ \sqrt{\Delta}=i\sqrt{|\Delta|}",
      ejemplos=[r"$x^2-2x+5=0$: \ $\Delta=4-20=-16$, \ $x=\dfrac{2\pm4i}{2}=\ro{1\pm2i}$", r"$x^2+9=0$: \ $x^2=-9$, \ $x=\ro{\pm3i}$",
                r"Comprobación con $1+2i$: $(1+2i)^2-2(1+2i)+5=(-3+4i)-2-4i+5=\ro{0}$ \checkmark"],
      instr="Resolver en $\\mathbb{C}$ (puedes verificar con una calculadora o software).",
      ejercicios=[r"$x^2+16=0$", r"$x^2+2=0$", r"$x^2+4x+13=0$", r"$x^2-6x+10=0$", r"$x^2+x+1=0$", r"$x^2-4x+8=0$", r"$2x^2+2x+5=0$", r"$x^2+6x+25=0$",
                  r"$x^2-2x+2=0$", r"Ecuación con soluciones $3\pm i$"], cols=3)
f.problemas(r"Dos impedancias de un circuito, $Z_1=3+4i$ y $Z_2=1-2i$ (en ohm), están en serie. ¿Cuál es la impedancia total y su módulo?",
            [r"Se pide $Z_1+Z_2$ y su módulo.", r"Datos: $Z_1=3+4i$, $Z_2=1-2i$; en serie se suman.", r"$Z=4+2i$; $|Z|=\sqrt{16+4}=\sqrt{20}=2\sqrt5$.",
             r"$2\sqrt5\approx4{,}47$ \checkmark. Impedancia \ro{$4+2i$}, módulo \ro{$2\sqrt5\,\Omega$}."],
            [r"Calcula $i+i^2+i^3+\dots+i^{100}$.", r"Encuentra $z$ tal que $z^2=-5+12i$.", r"Multiplicar por $i$, ¿qué transformación produce en el plano? Prueba con $1+2i$.",
             r"Encuentra $a$ y $b$ reales: $(a+bi)(1+i)=4+2i$.", r"Si $z+\bar z=6$ y $z\cdot\bar z=13$, encuentra $z$.", r"Calcula $(1+i)^8$.",
             r"En un circuito, la corriente es $I=\dfrac{V}{Z}$. Si $V=10$ y $Z=3+4i$, calcula $I$ y su módulo.",
             r"Los vértices de un triángulo son $0$, $4$ y $2+2i$. Calcula sus lados con módulos y clasifícalo."])
f.guardar("ficha_3m_complejos")
