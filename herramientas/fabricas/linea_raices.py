"""Raíz cuadrada 8° · Raíces enésimas 2°M · Números reales 2°M · Logaritmos 2°M."""
from fractions import Fraction as Q
from math import isqrt, log, isclose
from mp import F, RAIZ, fr, num
from doc import Banco, calc
from ficha import Ficha
import raices_extra as X
import bancos_150 as B150


def simp(n, k=2):
    """sqrt[k]{n} = c * sqrt[k]{r}."""
    c, r = 1, n
    for p in range(2, int(round(n ** (1 / k))) + 2):
        while r % (p ** k) == 0:
            r //= p ** k; c *= p
    return c, r


def rlat(c, r, k=2):
    idx = "" if k == 2 else f"[{k}]"
    if r == 1:
        return str(c)
    return (str(c) if c != 1 else "") + f"\\sqrt{idx}{{{r}}}"


def lg(b, x):
    return round(log(x) / log(b), 9)


CUADRADOS = r"""\begin{center}\begin{tikzpicture}[scale=0.38]
\foreach \n/\x in {1/0,2/2.5,3/6,4/10.5} {\foreach \i in {1,...,\n} \foreach \j in {1,...,\n} \draw[fill=mpazul!15] (\x+\i-1,\j-1) rectangle +(1,1);
\pgfmathtruncatemacro{\a}{\n*\n} \node[below] at (\x+\n/2,-0.2) {\small $\sqrt{\a}=\n$};}
\end{tikzpicture}\end{center}"""

RECTA_RAIZ = r"""\begin{center}\begin{tikzpicture}[scale=1.6]
\draw[<->] (-0.3,0)--(3.3,0); \foreach \x in {0,1,2,3} \draw (\x,0.06)--(\x,-0.06) node[below]{$\x$};
\draw[thick,mpazul] (0,0)--(1,0)--(1,1)--cycle; \node[right,font=\small] at (1,0.5) {$1$}; \node[below,font=\small] at (0.5,0) {};
\draw[mprojo,dashed] (1,1) arc (45:0:1.4142); \fill[mprojo] (1.4142,0) circle (0.03) node[above right]{$\sqrt{2}$};
\node[mpazul,above left,font=\small] at (0.5,0.5) {$\sqrt{2}$};
\end{tikzpicture}\end{center}"""

CONJUNTOS = r"""\begin{center}\begin{tikzpicture}
\draw[thick,fill=mpazul!5] (0,0) rectangle (8,3.3); \node at (7.6,3) {$\mathbb{R}$};
\draw[fill=mpazul!12] (0.2,0.2) rectangle (5.4,3.1); \node at (5.0,2.8) {$\mathbb{Q}$};
\draw[fill=mpazul!22] (0.4,0.4) rectangle (3.6,2.6); \node at (3.25,2.3) {$\mathbb{Z}$};
\draw[fill=mpazul!35] (0.6,0.6) ellipse (0) ; \draw[fill=mpazul!35] (0.6,0.6) rectangle (2.2,1.9); \node at (1.95,1.65) {$\mathbb{N}$};
\node[font=\small] at (1.2,1.1) {$1,\,7$}; \node[font=\small] at (2.9,1.2) {$-4$}; \node[font=\small] at (4.5,1.2) {$\frac{3}{5}$};
\node[mprojo] at (5.7,1.9) {$\mathbb{I}$}; \node[font=\small] at (6.7,1.2) {$\sqrt{2},\ \pi$};
\end{tikzpicture}\end{center}"""

# ======================================================== 8° raíz cuadrada
# Ficha: ver fichas_*.py (versión ampliada v3).

b = Banco(r"8.\textsuperscript{o} básico", "Raíz cuadrada (OA 4)", "Raíz cuadrada",
          "Cuadrados perfectos, estimación y problemas", "OA 4")
b.seccion("Raíces cuadradas exactas", "Calcula.", [(f"$\\sqrt{{{num(n*n)}}}$", f"${n}$") for n in [4, 7, 9, 11, 13, 15, 16, 20, 25, 30, 40, 100]], cols=4, cols_sol=6)
it = []
for n in [8, 20, 45, 60, 85, 110, 130, 175]:
    r = isqrt(n); it.append((f"$\\sqrt{{{n}}}$", f"${r}<\\sqrt{{{n}}}<{r+1}$"))
b.seccion("Estimación", "Indica entre qué naturales consecutivos está cada raíz.", it, cols=4, cols_sol=2)
fr_ = [(Q(4, 9)), Q(81, 100), Q(1, 25), Q(144, 49), Q(36, 121)]
it = [(f"$\\sqrt{{{fr(q)}}}$", f"${fr(Q(isqrt(q.numerator), isqrt(q.denominator)))}$") for q in fr_]
it += [(r"$\sqrt{0{,}64}$", r"$0{,}8$"), (r"$\sqrt{1{,}21}$", r"$1{,}1$"), (r"$\sqrt{0{,}0025}$", r"$0{,}05$")]
b.seccion("Raíces de fracciones y decimales", "Calcula.", it, cols=4, cols_sol=4)
b.seccion("Operaciones", "Calcula.", [(r"$\sqrt{25}+\sqrt{144}$", "$17$"), (r"$\sqrt{100}-\sqrt{36}$", "$4$"), (r"$3\cdot\sqrt{49}$", "$21$"),
          (r"$\sqrt{9\cdot16}$", "$12$"), (r"$\sqrt{9}\cdot\sqrt{16}$", "$12$"), (r"$\sqrt{9+16}$", "$5$"), (r"$\sqrt{9}+\sqrt{16}$", "$7$"), (r"$\sqrt{2^6}$", "$8$")], cols=4, cols_sol=4)
b.seccion("Problemas", "", [
    (r"Un terreno cuadrado tiene $196$ m$^2$. ¿Cuántos metros de malla se necesitan para cercarlo?", r"Lado $14$ m; perímetro $56$ m."),
    (r"Se quieren ordenar $225$ sillas formando un cuadrado. ¿Cuántas sillas van por lado?", r"$15$"),
    (r"¿Qué es mayor, $\sqrt{80}$ o $9$?", r"$9=\sqrt{81}>\sqrt{80}$"),
    (r"Un cuadrado tiene área $50$ cm$^2$. Estima su lado con un decimal.", r"$7{,}1$ cm ($7{,}1^2=50{,}41$)."),
    (r"Observa: $\sqrt{9+16}\neq\sqrt9+\sqrt{16}$. ¿Se puede sumar dentro de la raíz por separado? Explica.", r"No: $\sqrt{25}=5$ y $3+4=7$. La raíz no se distribuye en la suma."),
    (r"\desafio El área de un cuadrado es el doble de la de otro de lado $5$ cm. ¿Cuánto mide su lado?", r"$\sqrt{50}=5\sqrt2\approx7{,}07$ cm.")], cols=1, cols_sol=1)
X.extra_8b(b); B150.c150_8b_raiz(b); b.guardar("banco_8b_raiz_cuadrada")

# ======================================================== 2°M raíces enésimas
OA1_2M = (r"Realizar cálculos y estimaciones que involucren operaciones con números reales:\begin{itemize}"
          r"\item utilizando la descomposición de raíces y las propiedades de las raíces;\item combinando raíces con números racionales;"
          r"\item resolviendo problemas que involucren estas operaciones en contextos diversos.\end{itemize}")
# Ficha: ver fichas_*.py (versión ampliada v3).

b = Banco(r"2.\textsuperscript{o} medio", "Raíces (OA 1)", "Raíces enésimas",
          "Propiedades, simplificación, adición y racionalización", "OA 1")
ex = [(16, 4, 2), (-27, 3, -3), (32, 5, 2), (625, 4, 5), (-1000, 3, -10), (1, 7, 1)]
b.seccion("Raíces exactas", "Calcula, si existe en $\\mathbb{R}$.", [(f"$\\sqrt[{k}]{{{n}}}$", f"${r}$") for n, k, r in ex] +
          [(r"$\sqrt[4]{-16}$", r"No existe en $\mathbb{R}$"), (r"$\sqrt[3]{\dfrac{8}{125}}$", r"$\dfrac{2}{5}$")], cols=4, cols_sol=4)
it = []
for n, k in [(8, 2), (20, 2), (48, 2), (72, 2), (200, 2), (24, 3), (81, 3), (128, 3), (48, 4), (162, 4)]:
    c, r = simp(n, k); assert c ** k * r == n
    it.append((f"$\\sqrt{'' if k == 2 else f'[{k}]'}{{{n}}}$", f"${rlat(c, r, k)}$"))
b.seccion("Simplificación", "Simplifica cada raíz.", it, cols=5, cols_sol=5)
b.seccion("Multiplicación y división", "Calcula.", [(r"$\sqrt{2}\cdot\sqrt{32}$", "$8$"), (r"$\sqrt{5}\cdot\sqrt{20}$", "$10$"), (r"$\sqrt[3]{9}\cdot\sqrt[3]{3}$", "$3$"),
          (r"$\dfrac{\sqrt{75}}{\sqrt{3}}$", "$5$"), (r"$\dfrac{\sqrt[3]{80}}{\sqrt[3]{10}}$", "$2$"), (r"$\sqrt{\sqrt{81}}$", "$3$"), (r"$2\sqrt{3}\cdot5\sqrt{6}$", r"$30\sqrt{2}$"),
          (r"$\sqrt{6}\cdot\sqrt{15}$", r"$3\sqrt{10}$")], cols=4, cols_sol=4)
b.seccion("Adición y sustracción", "Reduce.", [(r"$7\sqrt{3}-2\sqrt{3}$", r"$5\sqrt3$"), (r"$\sqrt{50}+\sqrt{32}$", r"$9\sqrt2$"), (r"$\sqrt{27}-\sqrt{12}+\sqrt{3}$", r"$2\sqrt3$"),
          (r"$3\sqrt{20}-\sqrt{80}$", r"$2\sqrt5$"), (r"$\sqrt[3]{16}+\sqrt[3]{54}$", r"$5\sqrt[3]{2}$"), (r"$2\sqrt{18}+\sqrt{8}-\sqrt{2}$", r"$7\sqrt2$")], cols=3, cols_sol=3)
b.seccion("Racionalización", "Racionaliza y simplifica.", [(r"$\dfrac{6}{\sqrt{2}}$", r"$3\sqrt2$"), (r"$\dfrac{15}{\sqrt{5}}$", r"$3\sqrt5$"), (r"$\dfrac{1}{2\sqrt{7}}$", r"$\dfrac{\sqrt7}{14}$"),
          (r"$\dfrac{\sqrt{3}}{\sqrt{6}}$", r"$\dfrac{\sqrt2}{2}$"), (r"$\dfrac{4}{\sqrt{5}+1}$", r"$\sqrt5-1$"), (r"$\dfrac{1}{\sqrt{3}-\sqrt{2}}$", r"$\sqrt3+\sqrt2$")], cols=3, cols_sol=3)
b.seccion("Problemas", "", [
    (r"Un cuadrado tiene área $48$ cm$^2$. Expresa su lado simplificado.", r"$4\sqrt3$ cm"),
    (r"Calcula el perímetro de un rectángulo de lados $\sqrt{50}$ cm y $\sqrt{8}$ cm.", r"$2(5\sqrt2+2\sqrt2)=14\sqrt2$ cm"),
    (r"Un cubo tiene volumen $54$ cm$^3$. Expresa su arista simplificada.", r"$3\sqrt[3]{2}$ cm"),
    (r"La diagonal de un cuadrado de lado $6$ cm es $\sqrt{72}$ cm. Simplifícala.", r"$6\sqrt2$ cm"),
    (r"\desafio Demuestra que $(\sqrt3+\sqrt2)(\sqrt3-\sqrt2)=1$.", r"Suma por diferencia: $3-2=1$.")], cols=1, cols_sol=1)
X.extra_2m_raices(b); BR = b

# ======================================================== 2°M números reales
# Ficha: ver fichas_*.py (versión ampliada v3).

b = Banco(r"2.\textsuperscript{o} medio", "Números reales (OA 1)", "Números reales",
          "Racionales e irracionales, aproximación, recta numérica y operaciones", "OA 1")
cl = [(r"$\sqrt{49}$", r"$\mathbb{N},\mathbb{Z},\mathbb{Q},\mathbb{R}$"), (r"$-\dfrac{3}{4}$", r"$\mathbb{Q},\mathbb{R}$"), (r"$\sqrt{7}$", r"$\mathbb{I},\mathbb{R}$"),
      (r"$0{,}\overline{12}$", r"$\mathbb{Q},\mathbb{R}$"), (r"$-\sqrt{25}$", r"$\mathbb{Z},\mathbb{Q},\mathbb{R}$"), (r"$2\pi$", r"$\mathbb{I},\mathbb{R}$"),
      (r"$1{,}010010001\dots$", r"$\mathbb{I},\mathbb{R}$"), (r"$\dfrac{\sqrt{18}}{\sqrt{2}}$", r"$=3$: $\mathbb{N},\mathbb{Z},\mathbb{Q},\mathbb{R}$")]
b.seccion("Clasificación", "Indica a qué conjuntos numéricos pertenece cada número.", cl, cols=4, cols_sol=2)
ap = [(r"\sqrt{6}", 6 ** .5), (r"\sqrt{11}", 11 ** .5), (r"\sqrt{2}+1", 2 ** .5 + 1), (r"2\pi", 6.283185307), (r"\sqrt{3}\cdot\sqrt{5}", 15 ** .5), (r"\dfrac{1+\sqrt5}{2}", (1 + 5 ** .5) / 2)]
b.seccion("Aproximación", "Aproxima a la centésima por redondeo.", [(f"${l}$", f"${('%.2f' % v).replace('.', '{,}')}$") for l, v in ap], cols=3, cols_sol=3)
it = []
for n in [3, 12, 40, 55, 99]:
    r = isqrt(n); it.append((f"$\\sqrt{{{n}}}$", f"${r}<\\sqrt{{{n}}}<{r+1}$"))
b.seccion("Acotación", "Indica entre qué enteros consecutivos se encuentra.", it, cols=5, cols_sol=3)
b.seccion("Operaciones y clausura", "Calcula y clasifica el resultado.", [(r"$\sqrt{5}\cdot\sqrt{20}$", r"$10\in\mathbb{Q}$"), (r"$\sqrt{3}+\sqrt{3}$", r"$2\sqrt3\in\mathbb{I}$"),
          (r"$(4-\sqrt2)+(4+\sqrt2)$", r"$8\in\mathbb{Q}$"), (r"$\sqrt{2}\cdot\sqrt{3}$", r"$\sqrt6\in\mathbb{I}$"), (r"$(\sqrt7)^2-3$", r"$4\in\mathbb{Q}$"), (r"$\pi-\pi$", r"$0\in\mathbb{Q}$")], cols=3, cols_sol=3)
b.seccion("Orden y razonamiento", "", [
    (r"Ordena de menor a mayor: $\pi$, \ $\sqrt{10}$, \ $3{,}1\overline{4}$, \ $\dfrac{22}{7}$.", r"$3{,}1\overline4<\pi<\dfrac{22}{7}<\sqrt{10}$"),
    (r"¿Es verdad que la suma de dos irracionales siempre es irracional? Da un ejemplo.", r"No: $\sqrt2+(-\sqrt2)=0$."),
    (r"Encuentra un irracional entre $1$ y $2$ y otro entre $\sqrt2$ y $\sqrt3$.", r"Por ejemplo $\sqrt3$; y $\sqrt{2{,}5}$."),
    (r"Una circunferencia mide $10$ cm de diámetro. ¿Su perímetro es racional?", r"$10\pi$: irracional."),
    (r"\desafio Si $\sqrt2$ fuera racional, $\sqrt2=\dfrac{a}{b}$ irreductible. Muestra que $a$ y $b$ serían ambos pares (contradicción).", r"$a^2=2b^2\Rightarrow a$ par, $a=2k\Rightarrow b^2=2k^2\Rightarrow b$ par.")], cols=1, cols_sol=1)
X.extra_reales(b); BRE = b

# ======================================================== 2°M logaritmos
OA2_2M = (r"Mostrar que comprenden las relaciones entre potencias, raíces enésimas y logaritmos:\begin{itemize}"
          r"\item describiendo la relación entre potencias y logaritmos;"
          r"\item resolviendo problemas rutinarios y no rutinarios que involucren potencias, logaritmos y raíces enésimas.\end{itemize}")
# Ficha: ver fichas_*.py (versión ampliada v3).

lgs = [(2, 16), (3, 27), (10, 100000), (5, 625), (2, Q(1, 4)), (10, Q(1, 100)), (8, 2), (27, 3), (Q(1, 2), 8), (6, 6), (4, 8), (12, 1)]
it = []
for bb, x in lgs:
    v = lg(float(bb), float(x)); vq = Q(v).limit_denominator(10)
    assert isclose(float(vq), v)
    base = "" if bb == 10 else f"_{{{fr(Q(bb))}}}"
    it.append((f"$\\log{base} {fr(Q(x))}$", f"${fr(vq)}$"))
b = Banco(r"2.\textsuperscript{o} medio", "Logaritmos (OA 2)", "Logaritmos", "Definición, propiedades, ecuaciones y problemas", "OA 2")
b.seccion("Cálculo de logaritmos", "Calcula aplicando la definición.", it, cols=4, cols_sol=6)
b.seccion("Potencia y logaritmo", "Escribe en forma logarítmica (1 a 3) o exponencial (4 a 6).", [
    (r"$2^5=32$", r"$\log_2 32=5$"), (r"$10^{-2}=0{,}01$", r"$\log 0{,}01=-2$"), (r"$9^{\frac12}=3$", r"$\log_9 3=\dfrac12$"),
    (r"$\log_4 64=3$", r"$4^3=64$"), (r"$\log 1=0$", r"$10^0=1$"), (r"$\log_5\dfrac{1}{25}=-2$", r"$5^{-2}=\dfrac{1}{25}$")], cols=3, cols_sol=3)
pp = [(r"$\log_3 12-\log_3 4$", "1"), (r"$\log_2 4+\log_2 16$", "6"), (r"$\log 20+\log 5$", "2"), (r"$\log_6 2+\log_6 18$", "2"),
      (r"$2\log_3 9$", "4"), (r"$\log_2 8^4$", "12"), (r"$\dfrac{\log 8}{\log 2}$", "3"), (r"$\log_5 250-\log_5 2$", "3")]
b.seccion("Propiedades", "Calcula usando propiedades.", [(e, f"${v}$") for e, v in pp], cols=4, cols_sol=4)
eq = [(r"$2^x=128$", "x=7"), (r"$3^{x-1}=81$", "x=5"), (r"$10^x=0{,}001$", "x=-3"), (r"$\log_x 36=2$", "x=6"),
      (r"$\log_2(x+3)=4$", "x=13"), (r"$\log x=-1$", "x=0{,}1"), (r"$4^x=8$", r"x=\dfrac32"), (r"$\log_3 x+\log_3 3=4$", "x=27")]
b.seccion("Ecuaciones", "Resuelve.", [(e, f"${v}$") for e, v in eq], cols=4, cols_sol=4)
b.seccion("Problemas", "", [
    (r"Una colonia se duplica cada hora. ¿Cuántas horas para pasar de $1$ a $1{.}024$ bacterias?", r"$\log_2 1{.}024=10$ h"),
    (r"$\mathrm{pH}=-\log[H^+]$. ¿pH si $[H^+]=10^{-3}$? ¿Y si $[H^+]=10^{-9}$?", r"$3$ (ácido) y $9$ (básico)."),
    (r"Una cantidad se triplica cada año. ¿En cuántos años se multiplica por $243$?", r"$\log_3 243=5$ años."),
    (r"Un sismo de magnitud $7$ tiene $10^{7-4}$ veces la amplitud de uno de magnitud $4$. ¿Cuántas veces es?", r"$1{.}000$ veces."),
    (r"\desafio Si $\log 2\approx0{,}301$, calcula $\log 8$ y $\log 5$.", r"$\log8=3\log2\approx0{,}903$; $\log5=\log10-\log2\approx0{,}699$.")], cols=1, cols_sol=1)
X.extra_log(b); X.extra_fin(BR, BRE, b); B150.c150_2m_raices(BR); B150.c150_2m_reales(BRE); B150.c150_2m_logaritmos(b); BR.guardar("banco_2m_raices"); BRE.guardar("banco_2m_reales"); b.guardar("banco_2m_logaritmos")
