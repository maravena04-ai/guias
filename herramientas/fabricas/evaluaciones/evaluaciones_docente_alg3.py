"""Preguntas de las evaluaciones del docente: ecuaciones e inecuaciones, función inversa y funciones (4° medio)
(formato y verificación en evaluaciones_docente_datos.py)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as Fr

from alg_graficos import Plano
from evaluaciones_docente_alg2 import ROM4, graf, pan
from evaluaciones_docente_datos import AR, MO, Q, RE, RP, afirm, fig

EQ, IN, IV, FC, AF, FX, LG = ("8B-ALG-ECU", "8B-ALG-INEC", "2M-ALG-INV", "2M-ALG-FCUAD", "8B-ALG-AFIN", "3M-ALG-FEXP", "3M-ALG-LOG")
H1 = "Evaluación sumativa Ecuaciones e inecuaciones, 1° medio"
H2 = "Evaluación N°2 Ecuaciones e inecuaciones, 4° medio"
H3 = "Evaluación N°2 Función inversa, 2° medio"
H4 = "Evaluación N°1 Funciones, 4° medio"


def sq(x):
    return math.sqrt(x) if x >= 0 else None


def lg2(x):
    return math.log2(x) if x > 0 else None


# ------------------------------------------------------------------------------------- ecuaciones e inecuaciones (1° medio)
Q(EQ, "02", "B", RP, r"¿Cuál es el valor de $x$ en la ecuación $2(x-3)=10$?", ["$x=4$", "$x=8$", "$x=12$", "$x=16$"], 1,
  ["resta $6$ en vez de sumarlo", "", "no distribuye el $2$", "multiplica en vez de dividir"], H1, v=["4", "8", "12", "16"], ans="10/2+3")
Q(EQ, "03", "M", RP, r"¿Qué valor de $x$ satisface la ecuación $\dfrac{x+1}{2}+1=\dfrac{2x-3}{3}$?", [r"$x=\dfrac{1}{5}$", "$x=5$", "$x=15$", "$x=18$"], 2,
  ["se equivoca al reducir", "olvida multiplicar el $1$ por $6$", "", "se equivoca en un signo"], H1, v=["R(1,5)", "5", "15", "18"], ans="15",
  ok=Fr(15 + 1, 2) + 1 == Fr(2 * 15 - 3, 3))
Q(EQ, "04", "M", RP, r"¿Cuál es el resultado de despejar $m$ en la ecuación $2x+m=3-2m$?",
  ["$m=3-2x$", r"$m=\dfrac{3-2x}{3}$", "$m=1-2x$", r"$m=\dfrac{3-2x}{x}$"], 1, ["olvida dividir por $3$", "", "divide solo el $3$", "divide por $x$"], H1,
  v=["3-2*x", "(3-2*x)/3", "1-2*x", "(3-2*x)/x"], ans="(3-2*x)/3")
Q(EQ, "01", "B", RP, r"¿En cuál de las siguientes ecuaciones $x=-1$ es solución?",
  ["$2x+3=5$", "$-x+1=0$", r"$\dfrac{x+2}{5}=\dfrac{1}{5}$", r"$\dfrac{1-x}{2}=4$"], 2, ["la solución es $1$", "la solución es $1$", "", "la solución es $-7$"], H1,
  ok=Fr(-1 + 2, 5) == Fr(1, 5))
Q(EQ, "04", "M", MO, r"La energía cinética de un objeto es $E_k=\dfrac{1}{2}mv^2$, donde $m$ es la masa y $v$ la velocidad. ¿Qué expresión permite calcular la masa?",
  [r"$m=2E_kv^2$", r"$m=\dfrac{2E_k}{v^2}$", r"$m=\dfrac{2v^2}{E_k}$", r"$m=\dfrac{E_k}{2v^2}$"], 1,
  ["multiplica en vez de dividir por $v^2$", "", "invierte la fracción", "divide por $2$ en vez de multiplicar"], H1,
  v=["2*s*v**2", "2*s/v**2", "2*v**2/s", "s/(2*v**2)"], ans="2*s/v**2")
Q(EQ, "05", "B", MO, r"La suma de tres números consecutivos es $279$. ¿Qué ecuación permite resolver el problema?",
  ["$x+y+z=279$", "$x+2x+3x=279$", "$x+(x+1)+(x+2)=279$", "$a+a+a=279$"], 2, ["no expresa que son consecutivos", "usa múltiplos", "", "usa tres números iguales"], H1, manual=True)
Q(EQ, "05", "M", MO, r"Si a la tercera parte de un número se le suma su doble, se obtiene $35$. ¿Cuál es el número?", ["$7$", "$15$", "$18$", "$21$"], 1,
  ["divide por $5$", "", "se equivoca al despejar", "olvida la tercera parte"], H1, v=["7", "15", "18", "21"], ans="35*3/7")
Q(IN, "02", "B", RE, r"¿Qué significa que la solución de una desigualdad sea $\left]-\infty,8\right]$?",
  ["Los números desde menos infinito hasta $8$, sin incluir el $8$.", "Los números desde menos infinito hasta $8$, incluido el $8$.",
   "Los números desde $8$ hasta más infinito, sin incluir el $8$.", "Los números desde $8$ hasta más infinito, incluido el $8$."], 1,
  ["el corchete hacia adentro incluye el $8$", "", "invierte el sentido", "invierte el sentido"], H1, manual=True)
Q(IN, "02", "B", RE, r"¿Qué intervalo representa el conjunto $A=\{x\in\mathbb{Q}\mid x\leq -5\}$?",
  [r"$\left]-\infty,-5\right]$", r"$\left]-\infty,-5\right[$", r"$\left]-5,+\infty\right[$", r"$\left[5,+\infty\right[$"], 0,
  ["", "no incluye el $-5$", "invierte el sentido", "cambia el signo y el sentido"], H1, manual=True)
Q(IN, "02", "M", RE, r"¿Qué conjunto contiene a todos los números enteros mayores que $-3$ y menores o iguales que $2$?",
  [r"$\{-3,-2,-1,0,1,2\}$", r"$\{-2,-1,1,2\}$", r"$\{-2,-1,0,1,2\}$", r"$\{-2,-1,0,1\}$"], 2,
  ["incluye el $-3$", "olvida el $0$", "", "no incluye el $2$"], H1, ok=[x for x in range(-5, 5) if -3 < x <= 2] == [-2, -1, 0, 1, 2],
  nota="La original decía «mayores que −3 o menores e iguales a 2» (serían todos los enteros); se cambió «o» por «y».")
Q(IN, "01", "B", AR, r"Si $a<0$ y $b<0$, ¿cuál de las siguientes afirmaciones es siempre verdadera?",
  ["$a\\cdot b<0$", "$a-b<0$", "$a+b<0$", "$a:b<0$"], 2, ["el producto es positivo", "depende de los valores", "", "el cociente es positivo"], H1,
  ok=all(a + b < 0 and a * b > 0 for a in (-3, -1) for b in (-5, -2)), nota="En la original la D ($a:b>0$) también era siempre verdadera; se cambió a $a:b<0$.")
Q(IN, "02", "M", RE, r"Si $x<4$ y $x\geq 8$, ¿qué números enteros cumplen ambas condiciones?",
  [r"$\{5,6,7,8\}$", r"$\{4,5,6,7,8\}$", r"$\{4,5,6,7\}$", r"$\varnothing$ (ninguno)"], 3, ["toma los números entre $4$ y $8$", "toma los números entre $4$ y $8$", "toma los números entre $4$ y $8$", ""], H1,
  ok=[x for x in range(-20, 20) if x < 4 and x >= 8] == [])
Q(IN, "03", "B", RP, r"¿Cuál es la solución de la inecuación $3x-5\leq x-15$?", [r"$x\leq -10$", r"$x\leq -5$", r"$x\leq 5$", r"$x\leq 10$"], 1,
  ["no divide por $2$", "", "se equivoca en el signo", "se equivoca en el signo y no divide"], H1, ok=3 * -5 - 5 == -5 - 15)
Q(IN, "03", "M", RP, r"¿Cuál es la solución de $2(x-5)-x>4(1-x)$?",
  [r"$\left[\dfrac{3}{2},+\infty\right[$", r"$\left]\dfrac{3}{2},+\infty\right[$", r"$\left[\dfrac{14}{5},+\infty\right[$", r"$\left]\dfrac{14}{5},+\infty\right[$"], 3,
  ["se equivoca al reducir e incluye el extremo", "se equivoca al reducir", "incluye el extremo", ""], H1, ok=2 * (Fr(14, 5) - 5) - Fr(14, 5) == 4 * (1 - Fr(14, 5)))
Q(IN, "04", "M", RP, r"¿Cuál es la solución de la inecuación $\dfrac{x+3}{2}\geq\dfrac{x}{6}$?",
  [r"$\left\{x\in\mathbb{Q}\mid x\geq\dfrac{9}{2}\right\}$", r"$\left\{x\in\mathbb{Q}\mid x\leq\dfrac{3}{2}\right\}$",
   r"$\left\{x\in\mathbb{Q}\mid x\leq -\dfrac{3}{2}\right\}$", r"$\left\{x\in\mathbb{Q}\mid x\geq -\dfrac{9}{2}\right\}$"], 3,
  ["se equivoca en el signo", "se equivoca al reducir", "se equivoca al reducir y en el sentido", ""], H1, ok=Fr(-Fr(9, 2) + 3, 2) == Fr(-9, 2) / 6)
Q(IN, "04", "M", RP, r"¿Cuál es la solución de la inecuación $\dfrac{x}{5}+\dfrac{x}{10}<\dfrac{x-1}{2}$?",
  [r"$x<\dfrac{3}{4}$", r"$x>\dfrac{7}{5}$", r"$x>\dfrac{5}{2}$", r"$x<\dfrac{1}{2}$"], 2, ["se equivoca al reducir", "se equivoca al reducir", "", "invierte el sentido"], H1,
  ok=Fr(5, 2) / 5 + Fr(5, 2) / 10 == (Fr(5, 2) - 1) / 2)
Q(IN, "01", "M", AR, r"Si $a$, $b$ y $c$ son números reales con $b>c>a>0$, ¿cuál de las siguientes desigualdades es FALSA?",
  ["$b+a>c+a$", "$b-c>a-c$", r"$b\cdot a<c\cdot a$", r"$\dfrac{1}{a}>\dfrac{1}{b}$"], 2, ["es verdadera", "es verdadera", "", "es verdadera"], H1,
  ok=not (5 * 1 < 3 * 1))
Q(IN, "02", "B", RE, r"¿Qué conjunto es igual al intervalo $\left]-1,+\infty\right[$?",
  [r"$\{x\in\mathbb{Q}\mid x<-1\}$", r"$\{x\in\mathbb{Q}\mid x>-1\}$", r"$\{x\in\mathbb{Q}\mid x\geq -1\}$", r"$\{x\in\mathbb{Q}\mid x\leq -1\}$"], 1,
  ["invierte el sentido", "", "incluye el $-1$", "invierte e incluye"], H1, manual=True)
Q(IN, "03", "B", RP, r"¿Cuál es la solución de la inecuación $3x-5>x-1$?", ["$x>4$", "$x>3$", "$x>2$", "$x>1$"], 2,
  ["no divide por $2$", "se equivoca al reducir", "", "se equivoca al reducir"], H1, ok=3 * 2 - 5 == 2 - 1)
Q(IN, "03", "M", RP, r"¿Cuál de los siguientes valores es una solución de $4(x-25)>5(x+10)$?", ["$x=-187$", "$x=-65$", "$x=28$", "$x=87$"], 0,
  ["", "no cumple: $x<-150$", "no cumple", "no cumple"], H1, ok=4 * (-187 - 25) > 5 * (-187 + 10) and not 4 * (-65 - 25) > 5 * (-65 + 10))
Q(IN, "04", "A", RP, r"¿Cuál es la solución de $\dfrac{3x+4}{2}-\dfrac{x-1}{4}\leq\dfrac{x+1}{6}$?",
  [r"$x\leq -\dfrac{25}{13}$", r"$x\leq -\dfrac{8}{9}$", r"$x\leq -1$", r"$x\leq -\dfrac{5}{12}$"], 0, ["", "se equivoca al reducir", "se equivoca al reducir", "se equivoca al reducir"], H1,
  ok=Fr(3 * Fr(-25, 13) + 4, 2) - Fr(Fr(-25, 13) - 1, 4) == Fr(Fr(-25, 13) + 1, 6))
Q(IN, "05", "M", MO, r"Gaspar tiene $\$\,100{.}000$ para comprar videojuegos que cuestan $\$\,15{.}000$ o $\$\,8{.}000$. ¿Entre cuántos juegos puede comprar, según cuáles elija?",
  ["Entre $10$ y $12$ juegos.", "Entre $9$ y $11$ juegos.", "Entre $6$ y $12$ juegos.", "Entre $8$ y $13$ juegos."], 2,
  ["no considera comprar solo juegos caros", "no considera los extremos", "", "sobrepasa el presupuesto"], H1, ok=100000 // 15000 == 6 and 100000 // 8000 == 12)
Q(IN, "05", "M", MO, r"Un estudiante tiene $\$\,200{.}000$ ahorrados y ahorra $\$\,50{.}000$ cada semana. ¿Cuántas semanas necesita, como mínimo, para comprar un portátil de $\$\,800{.}000$?",
  ["$7$ semanas", "$10$ semanas", "$12$ semanas", "$15$ semanas"], 2, ["se equivoca al dividir", "se equivoca al dividir", "", "se equivoca al operar"], H1,
  v=["7", "10", "12", "15"], ans="(800000-200000)/50000")

# ------------------------------------------------------------------------------------- ecuaciones e inecuaciones (4° medio)
Q(EQ, "03", "M", RP, r"¿Cuál es la solución de $\dfrac{2x+3}{5}-\dfrac{x-2}{3}=\dfrac{x+1}{6}$?", ["$x=3$", "$x=6$", "$x=9$", "$x=11$"], 3,
  ["se equivoca en un signo", "se equivoca en un signo", "se equivoca en un signo", ""], H2, ok=Fr(25, 5) - Fr(9, 3) == Fr(12, 6))
Q(IN, "03", "M", RP, r"¿Cuál es el conjunto solución de $3(x-2)+4x<2(3x+1)+7$?",
  [r"$\left]-\infty,15\right]$", r"$\left]-\infty,15\right[$", r"$\left[15,+\infty\right[$", r"$\left]15,+\infty\right[$"], 1,
  ["incluye el extremo", "", "invierte el sentido e incluye", "invierte el sentido"], H2, ok=3 * 13 + 60 == 2 * 46 + 7)
Q(EQ, "04", "M", RP, r"Si $4p-q=2p+5q$, con $q\neq 0$, ¿cuál es el valor de $\dfrac{p}{q}$?", ["$1$", "$-1$", "$3$", "$-3$"], 2,
  ["se equivoca al reducir", "se equivoca al reducir", "", "se equivoca en el signo"], H2, ok=4 * 3 - 1 == 2 * 3 + 5)


def _recta_num(cerrado, derecha):
    ini, fin, sig = (0.3, 3.0, r"+\infty") if derecha else (-2.4, 0.3, r"-\infty")
    lado = (r"\fill[azulC] (0.3,0) rectangle (3.0,0.4); \draw[->, thick] (3.0,0.4)--(3.5,0.4);" if derecha else
            r"\fill[azulC] (-2.4,0) rectangle (0.3,0.4); \draw[->, thick] (-2.4,0.4)--(-2.9,0.4);")
    punto = r"\draw[fill=" + ("black" if cerrado else "white") + r"] (0.3,0) circle (0.1);"
    return (r"\draw[->] (-3,0)--(3.7,0);" + lado + punto + r"\node[below] at (0.3,-0.1){$4$};")


def _paneles_recta(opciones):
    partes = []
    for i, (c, d) in enumerate(opciones):
        y = -1.3 * i
        partes.append(rf"\begin{{scope}}[shift={{(0,{y})}}]\node[font=\bfseries\small] at (-3.5,0.2){{{ROM4[i]}}};{_recta_num(c, d)}\end{{scope}}")
    return r"\begin{tikzpicture}[scale=0.8, font=\scriptsize]" + "\n".join(partes) + r"\end{tikzpicture}"


Q(IN, "02", "M", RE, r"¿Cuál de las siguientes representaciones corresponde al conjunto solución de la inecuación $5x-4\geq 2x+8$?"
  + fig(IN, _paneles_recta([(False, True), (False, False), (True, False), (True, True)])),
  ROM4, 3, ["no incluye el $4$", "no incluye el $4$ e invierte el sentido", "invierte el sentido", ""], H2, fijo=True, ok=5 * 4 - 4 == 2 * 4 + 8)
Q(IN, "01", "M", AR, r"Si $a<0$ y $b>0$, ¿cuál de las siguientes afirmaciones podría ser FALSA?",
  [r"$a\cdot b<0$", "$a+b>0$", r"$\dfrac{a}{b}<0$", "$a-b<0$"], 1, ["siempre es verdadera", "", "siempre es verdadera", "siempre es verdadera"], H2, ok=-5 + 1 < 0)
Q(EQ, "05", "B", MO, r"El perímetro de un terreno rectangular es $60$ m y el largo mide $4$ m más que el ancho. ¿Qué ecuación modela la situación?",
  ["$x+(x+4)=60$", "$2x+4=60$", "$2x+2(x+4)=60$", "$x(x+4)=60$"], 2, ["suma solo dos lados", "olvida duplicar el largo", "", "usa el área"], H2, manual=True)
Q(EQ, "05", "M", RP, r"Si el doble de un número disminuido en $5$ es igual al triple del número disminuido en $14$, ¿cuál es el número?",
  ["$9$", "$11$", "$14$", "$19$"], 0, ["", "se equivoca al despejar", "se equivoca al despejar", "suma en vez de restar"], H2, v=["9", "11", "14", "19"], ans="14-5")
Q(IN, "04", "M", RP, r"¿Cuál de los siguientes valores NO satisface la inecuación $\dfrac{5x-1}{3}\leq\dfrac{x}{2}+4$?", ["$-2$", "$0$", "$2$", "$5$"], 3,
  ["sí la satisface", "sí la satisface", "sí la satisface", ""], H2, ok=Fr(24, 3) > Fr(5, 2) + 4 and Fr(9, 3) <= 1 + 4)
Q(EQ, "02", "M", RP, r"¿Cuál es la solución de $5(x-1)-2(x+3)=2(x-4)-2$?", ["$x=1$", "$x=2$", "$x=3$", "$x=-1$"], 0,
  ["", "se equivoca en un signo", "se equivoca en un signo", "se equivoca en el signo final"], H2, ok=5 * 0 - 2 * 4 == 2 * -3 - 2)
Q(IN, "03", "M", RP, r"¿Cuál de las siguientes inecuaciones tiene como solución $\left]-\infty,\dfrac{5}{2}\right]$?",
  [r"$2x-5\geq 0$", r"$5-2x\geq 0$", r"$2x+5\leq 0$", r"$5-2x\leq 0$"], 1, ["da $x\\geq\\frac52$", "", "da $x\\leq -\\frac52$", "da $x\\geq\\frac52$"], H2, manual=True)
Q(IN, "03", "M", RP, r"Si $x$ es entero y $-5\leq 2x-1<7$, ¿cuántos valores puede tomar $x$?", ["$4$", "$6$", "$7$", "$8$"], 1,
  ["no cuenta los extremos", "", "incluye el $4$", "cuenta los valores de $2x-1$"], H2, ok=len([x for x in range(-10, 10) if -5 <= 2 * x - 1 < 7]) == 6)
Q(EQ, "05", "M", MO, r"La suma de tres impares consecutivos es $75$. Si el menor es $2n+1$, ¿cuál es el valor de $n$?", ["$10$", "$11$", "$12$", "$13$"], 1,
  ["se equivoca al despejar", "", "usa el número del medio", "usa el mayor"], H2, ok=(2 * 11 + 1) + (2 * 11 + 3) + (2 * 11 + 5) == 75)
Q(IN, "05", "M", MO, r"Un estanque de $1{.}800$ L se llena a razón de $75$ L por minuto. ¿Cuántos minutos completos se requieren, como mínimo, para llenarlo al $80\%$?",
  ["$16$ minutos", "$18$ minutos", "$19$ minutos", "$20$ minutos"], 3, ["se equivoca al calcular el $80\\%$", "se equivoca al dividir", "redondea hacia abajo", ""], H2,
  ok=math.ceil(1800 * 0.8 / 75) == 20)
Q(EQ, "04", "M", RP, r"¿Cuál es el resultado de despejar $m$ en $\dfrac{3m+n}{4}=\dfrac{m-3n}{3}$?", ["$m=17n$", "$m=-17n$", "$m=3n$", "$m=-3n$"], 3,
  ["se equivoca al multiplicar", "se equivoca al multiplicar", "se equivoca en el signo", ""], H2, v=["17*n", "-17*n", "3*n", "-3*n"], ans="-3*n",
  ok=all(Fr(3 * (-3 * n) + n, 4) == Fr(-3 * n - 3 * n, 3) for n in range(1, 4)))
Q(IN, "03", "M", AR, r"Un estudiante resuelve $6x-9>6x+1$ y dice que la solución es $\mathbb{R}$. ¿Tiene razón?",
  ["Sí, porque siempre se cumple.", "No, porque queda $-9>1$, que es falso, así que no tiene solución.",
   "Sí, porque al cancelar $6x$ queda $-9>1$, que es verdadero.", "No, la solución es $x>0$."], 1,
  ["$-9>1$ es falso", "", "$-9>1$ es falso", "la $x$ se cancela"], H2, manual=True)
Q(IN, "02", "B", RE, r"¿Qué representa el intervalo $\left]-\infty,-6\right[$?",
  ["Todos los números menores o iguales que $-6$.", "Todos los números mayores que $-6$.", "Todos los números mayores o iguales que $-6$.", "Todos los números menores que $-6$."], 3,
  ["el $-6$ no está incluido", "invierte el sentido", "invierte el sentido e incluye", ""], H2, manual=True)
Q(IN, "03", "M", RP, r"Si $x\in\{-4,-3,-2,-1,0,1,2\}$, ¿cuántos elementos cumplen $4(x-1)\geq 3x-6$?", ["$4$", "$5$", "$6$", "$7$"], 1,
  ["no incluye el $-2$", "", "se equivoca al despejar", "cree que todos cumplen"], H2, ok=len([x for x in range(-4, 3) if 4 * (x - 1) >= 3 * x - 6]) == 5)
Q(IN, "01", "M", AR, r"Si $p>q>0$ y $r<0$, ¿qué desigualdad es siempre verdadera?",
  ["$pr>qr$", r"$\dfrac{p}{r}>\dfrac{q}{r}$", "$p-r>q-r$", "$q+r>p+r$"], 2, ["al multiplicar por negativo se invierte", "al dividir por negativo se invierte", "", "invierte sin razón"], H2,
  ok=5 - (-2) > 3 - (-2))
Q(EQ, "04", "M", RP, r"¿Qué valor de $k$ hace que la ecuación $3x+k=kx-5$ tenga solución $x=4$?", [r"$k=\dfrac{17}{3}$", r"$k=-\dfrac{17}{3}$", "$k=7$", "$k=-7$"], 0,
  ["", "se equivoca en el signo", "se equivoca al despejar", "se equivoca al despejar"], H2, ok=3 * 4 + Fr(17, 3) == Fr(17, 3) * 4 - 5)
Q(IN, "01", "B", AR, r"Si $a>b>0$, ¿qué se cumple siempre?", ["$a+b<0$", r"$\dfrac{1}{a}<\dfrac{1}{b}$", r"$a\cdot b<0$", "$a-b<0$"], 1,
  ["ambos son positivos", "", "ambos son positivos", "$a$ es mayor"], H2, ok=Fr(1, 5) < Fr(1, 3))
Q(IN, "04", "M", RP, r"¿Cuál es el intervalo solución de $\dfrac{x-1}{4}+\dfrac{x+2}{3}\leq\dfrac{x+17}{12}$?",
  [r"$\left]-\infty,2\right]$", r"$\left[2,+\infty\right[$", r"$\left]-\infty,-2\right]$", r"$\left[-2,+\infty\right[$"], 0,
  ["", "invierte el sentido", "se equivoca en el signo", "invierte y cambia el signo"], H2, ok=Fr(1, 4) + Fr(4, 3) == Fr(19, 12))
Q(EQ, "05", "M", MO, r"Una madre tiene $42$ años y su hija $12$. ¿Dentro de cuántos años la madre tendrá el doble de la edad de la hija?",
  ["$12$ años", "$14$ años", "$16$ años", "$18$ años"], 3, ["no verifica", "no verifica", "no verifica", ""], H2, ok=42 + 18 == 2 * (12 + 18))
Q(IN, "03", "A", RP, r"¿Cuál es la solución de $4(2x-1)-3(x-2)\geq 5x+2$?",
  [r"$\{x\in\mathbb{R}\mid x\geq 0\}$", r"$\{x\in\mathbb{R}\mid x\leq 4\}$", "Todos los números reales.", "No tiene solución."], 2,
  ["no reduce bien", "no reduce bien", "", "la desigualdad final $2\\geq 2$ es verdadera"], H2, ok=all(4 * (2 * x - 1) - 3 * (x - 2) >= 5 * x + 2 for x in range(-5, 6)))
Q(IN, "05", "M", MO, r"Un número más su cuádruple es menor o igual que su triple aumentado en $12$. ¿Qué números reales cumplen la condición?",
  [r"$\left]-\infty,6\right]$", r"$\left[6,+\infty\right[$", r"$\left]-\infty,12\right]$", r"$\left[12,+\infty\right[$"], 0,
  ["", "invierte el sentido", "no divide por $2$", "no divide e invierte"], H2, ok=6 + 24 == 18 + 12)
Q(EQ, "04", "B", RP, r"Si $d=v\cdot t$, con $v\neq 0$, ¿cuál es la expresión de $t$?", [r"$t=\dfrac{d}{v}$", r"$t=\dfrac{v}{d}$", r"$t=d\cdot v$", "$t=d+v$"], 0,
  ["", "invierte el cociente", "multiplica en vez de dividir", "suma en vez de dividir"], H2, v=["d/v", "v/d", "d*v", "d+v"], ans="d/v")

# ------------------------------------------------------------------------------------- función inversa
Q(IV, "08", "B", RP, r"Sea $f(x)=3x-5$. ¿Cuál es la imagen de $4$?", ["$7$", "$12$", "$15$", "$20$"], 0,
  ["", "olvida restar $5$", "se equivoca al operar", "multiplica por $5$"], H3, v=["7", "12", "15", "20"], ans="12-5",
  nota="La clave marcada en la original (20) era incorrecta; la imagen es 7.")
Q(IV, "08", "B", RP, r"Sea $h(x)=x^2-4x+6$. ¿Cuál es la imagen de $-2$?", ["$8$", "$12$", "$18$", "$24$"], 2,
  ["se equivoca al operar", "se equivoca al sumar", "", "se equivoca al sumar"], H3, v=["8", "12", "18", "24"], ans="4+8+6",
  nota="La clave marcada en la original (8) era incorrecta; la imagen es 18.")
Q(IV, "08", "M", RP, r"Sean $f(x)=2x+3$ y $g(x)=x^2-2x+1$. ¿Cuál es el valor de $f(5)+g(3)$?", ["$13$", "$15$", "$17$", "$19$"], 2,
  ["da solo $f(5)$", "se equivoca al evaluar $g$", "", "se equivoca al evaluar $g$"], H3, v=["13", "15", "17", "19"], ans="13+4",
  nota="La clave marcada en la original (15) era incorrecta; el resultado es 17.")
Q(IV, "08", "B", RP, r"Sea $f(x)=4x-7$. ¿Cuál es la preimagen de $9$?", ["$3$", "$4$", "$5$", "$6$"], 1,
  ["resta en vez de sumar", "", "se equivoca al dividir", "se equivoca al dividir"], H3, v=["3", "4", "5", "6"], ans="(9+7)/4",
  nota="La clave marcada en la original (3) era incorrecta; la preimagen es 4.")
Q(IV, "08", "B", RP, r"Sea $g(x)=x^2-1$. ¿Cuál(es) es (son) la(s) preimagen(es) de $3$?",
  ["Solo $x=2$", "$x=-4$ y $x=4$", "$x=2$ y $x=-2$", "$x=1$ y $x=-1$"], 2, ["olvida la negativa", "olvida sacar la raíz", "", "resta en vez de sumar"], H3, ok=2 * 2 - 1 == 3)
Q(IV, "04", "B", RP, r"Sea $f(x)=2x-7$. ¿Cuál es su función inversa?",
  [r"$f^{-1}(x)=\dfrac{x+7}{2}$", r"$f^{-1}(x)=\dfrac{x-7}{2}$", "$f^{-1}(x)=2x+7$", r"$f^{-1}(x)=-\dfrac{x}{2}+7$"], 0,
  ["", "no cambia el signo del $7$", "no divide por $2$", "cambia mal los signos"], H3, v=["(x+7)/2", "(x-7)/2", "2*x+7", "-x/2+7"], ans="(x+7)/2",
  ok=all(2 * ((x + 7) / 2) - 7 == x for x in range(5)))
Q(IV, "06", "M", RP, r"Sea $f(x)=(x-1)^2+3$, definida en $\left[1,+\infty\right[$. ¿Cuál es su función inversa?",
  [r"$f^{-1}(x)=-\sqrt{x-3}+1$", r"$f^{-1}(x)=\sqrt{x-3}-1$", r"$f^{-1}(x)=\sqrt{x-3}+1$", r"$f^{-1}(x)=\dfrac{x-3}{2}+1$"], 2,
  ["toma la raíz negativa", "se equivoca en el signo del $1$", "", "divide por $2$ en vez de sacar la raíz"], H3, ok=all((math.sqrt(x - 3) + 1 - 1) ** 2 + 3 - x < 1e-9 for x in range(3, 9)))
Q(IV, "04", "B", RP, r"Sea $f(x)=5x+4$, con inversa $f^{-1}(x)=\dfrac{x-4}{5}$. ¿Cuál es el valor de $f^{-1}(2)$?",
  [r"$-\dfrac{2}{5}$", r"$-\dfrac{1}{5}$", r"$\dfrac{2}{5}$", r"$\dfrac{1}{5}$"], 0, ["", "se equivoca al restar", "olvida el signo", "se equivoca al restar"], H3,
  v=["R(-2,5)", "R(-1,5)", "R(2,5)", "R(1,5)"], ans="R(2-4,5)")
Q(IV, "06", "M", RP, r"Sea $f(x)=(x+2)^2$, definida en $\left[0,+\infty\right[$, con inversa $f^{-1}(x)=\sqrt{x}-2$. ¿Cuál es el valor de $f^{-1}(9)$?",
  ["$1$", "$2$", "$-1$", "$-3$"], 0, ["", "se equivoca al operar", "se equivoca al restar", "resta en vez de sumar"], H3, v=["1", "2", "-1", "-3"], ans="3-2",
  nota="La clave marcada en la original (−3) era incorrecta; f⁻¹(9)=1.")
Q(IV, "06", "M", RP, r"Sea $f(x)=x^2+4x+3$, definida en $\left[-2,+\infty\right[$. ¿Cuál es su función inversa?",
  [r"$f^{-1}(x)=-2-\sqrt{x+1}$", r"$f^{-1}(x)=-2+\sqrt{x+1}$", r"$f^{-1}(x)=2+\sqrt{x+1}$", r"$f^{-1}(x)=2-\sqrt{x+1}$"], 1,
  ["toma la rama negativa", "", "se equivoca en el signo del $2$", "se equivoca en los dos signos"], H3, ok=all(abs((-2 + math.sqrt(x + 1)) ** 2 + 4 * (-2 + math.sqrt(x + 1)) + 3 - x) < 1e-9 for x in range(0, 6)))
Q(FC, "02", "B", RP, r"Sea $f(x)=(x-2)^2-5$. ¿En qué punto intersecta al eje $Y$?", ["$(0,-1)$", "$(0,-3)$", "$(0,-5)$", "$(0,1)$"], 0,
  ["", "calcula $(0-2)^2$ como $2$", "toma solo el $-5$", "se equivoca en el signo"], H3, ok=4 - 5 == -1)
Q(FC, "03", "M", RP, r"Sea $f(x)=(x-3)^2-9$. ¿Cuáles son sus intersecciones con el eje $X$?",
  ["$(-3,0)$ y $(3,0)$", "$(-6,0)$ y $(3,0)$", "$(0,0)$ y $(6,0)$", "Solo $(3,0)$"], 2, ["resuelve $x^2=9$", "se equivoca en los signos", "", "da solo el vértice"], H3,
  ok=(0 - 3) ** 2 - 9 == 0 == (6 - 3) ** 2 - 9, nota="La clave marcada en la original ((−3,0) y (3,0)) era incorrecta; son (0,0) y (6,0).")
Q(FC, "05", "B", RP, r"Sea $f(x)=x^2-6x+5$. ¿Cuál es el vértice de su parábola?", ["$(3,-4)$", "$(2,-5)$", "$(1,5)$", "$(-3,-4)$"], 0,
  ["", "se equivoca en la abscisa", "confunde con una intersección", "se equivoca en el signo"], H3, ok=9 - 18 + 5 == -4)
Q(IV, "06", "M", RP, r"Sea $f(x)=x^2+2x+1$, definida en $\left[0,+\infty\right[$. ¿Cuál es su función inversa?",
  [r"$f^{-1}(x)=-1+\sqrt{x}$", r"$f^{-1}(x)=1+\sqrt{x}$", r"$f^{-1}(x)=-1-\sqrt{x}$", r"$f^{-1}(x)=\sqrt{x}-2$"], 0,
  ["", "se equivoca en el signo", "toma la raíz negativa", "se equivoca al completar el cuadrado"], H3, ok=all(abs((-1 + math.sqrt(x) + 1) ** 2 - x) < 1e-9 for x in range(1, 6)))
Q(IV, "03", "M", RE, r"Sea $f(x)=(x-2)^2+1$, definida en $\left[2,+\infty\right[$. ¿Cuál de las siguientes gráficas corresponde a su función inversa?"
  + fig(IV, pan([[lambda x: -sq(x - 1) + 4 if sq(x - 1) is not None else None], [lambda x: sq(x - 1) + 2 if sq(x - 1) is not None else None],
                 [lambda x: -sq(x - 1) + 2 if sq(x - 1) is not None else None], [lambda x: sq(x - 1) - 1 if sq(x - 1) is not None else None]], (-1, 7), (-2, 7))),
  ROM4, 1, ["la raíz está reflejada", "", "la raíz está reflejada y desplazada", "está desplazada hacia abajo"], H3, fijo=True, manual=True)
Q(IV, "03", "B", RE, r"Sea $f(x)=x+3$. ¿Cuál de las siguientes gráficas corresponde a su función inversa?"
  + fig(IV, pan([[lambda x: x + 3], [lambda x: -x + 3], [lambda x: x - 3], [lambda x: 3]], (-6, 6), (-6, 6))),
  ROM4, 2, ["es la misma función", "cambia la pendiente", "", "es una constante"], H3, fijo=True, manual=True)
Q(IV, "01", "M", AR, r"¿Bajo qué condición una función $f$ tiene función inversa $f^{-1}$?",
  ["Cuando es continua en todo su dominio.", "Cuando es creciente o decreciente en un intervalo cualquiera.",
   "Cuando es biyectiva (inyectiva y sobreyectiva).", "Cuando es simétrica respecto del eje $Y$."], 2,
  ["la continuidad no basta", "debe serlo en todo el dominio y ser sobreyectiva", "", "una función par no es inyectiva"], H3, manual=True)
Q(IV, "03", "B", RE, r"¿Qué relación geométrica hay entre la gráfica de una función $f$ y la de su inversa $f^{-1}$?",
  ["Son simétricas respecto del eje $X$.", "Son simétricas respecto del eje $Y$.", "Son simétricas respecto de la recta $y=x$.", "Son paralelas."], 2,
  ["confunde con $-f(x)$", "confunde con $f(-x)$", "", "no son rectas en general"], H3, manual=True)

# ------------------------------------------------------------------------------------- funciones (4° medio)
Q(IV, "06", "M", RP, r"¿Cuál es el dominio de la función $f(x)=\sqrt{2x-5}$?",
  [r"$\left[\dfrac{5}{2},+\infty\right[$", r"$\left]-\infty,\dfrac{5}{2}\right]$", r"$\left]-\infty,\dfrac{2}{5}\right]$", r"$\left]\dfrac{2}{5},+\infty\right[$"], 0,
  ["", "invierte el sentido", "invierte la fracción y el sentido", "invierte la fracción"], H4, manual=True)
Q(LG, "06", "B", RP, r"¿Cuál es el dominio de la función $g(x)=\log(3x-6)$?",
  [r"$\left]-\infty,\dfrac{1}{2}\right[$", r"$\left[2,+\infty\right[$", r"$\left]2,+\infty\right[$", r"$\left]-\infty,2\right]$"], 2,
  ["divide al revés", "incluye el $2$", "", "invierte el sentido"], H4, manual=True)
Q(FX, "02", "B", RP, r"¿Cuál es el recorrido de la función $f(x)=2^{x+5}-3$?",
  [r"$\left]-\infty,-3\right]$", r"$\left]-3,+\infty\right[$", r"$\mathbb{R}$", r"$\left]5,+\infty\right[$"], 1,
  ["invierte el sentido", "", "olvida la asíntota", "usa el desplazamiento horizontal"], H4, manual=True)
Q(AF, "01", "B", RE, r"¿Cuál es el recorrido de la función $g(x)=3x-5$?",
  [r"$\left[-5,+\infty\right[$", r"$\left]-\infty,-5\right]$", r"$\mathbb{R}$", r"$\left]-\infty,3\right]$"], 2,
  ["confunde con un intervalo acotado", "confunde con un intervalo acotado", "", "confunde con un intervalo acotado"], H4, manual=True)
Q(IV, "06", "B", RP, r"¿En qué punto intersecta al eje $Y$ la función $f(x)=\sqrt{3x+1}-2$?", ["$(0,1)$", "$(0,2)$", "$(0,-2)$", "$(0,-1)$"], 3,
  ["olvida restar $2$", "cambia el signo", "olvida la raíz de $1$", ""], H4, ok=math.sqrt(1) - 2 == -1)
Q(LG, "06", "B", RP, r"¿En qué punto intersecta al eje $X$ la función $f(x)=\log(x-2)$?", ["$(2,0)$", "$(1,0)$", "$(0,0)$", "$(3,0)$"], 3,
  ["$\\log 0$ no existe", "resta en vez de sumar", "cree que pasa por el origen", ""], H4, ok=math.log10(3 - 2) == 0)
Q(FX, "01", "B", RP, r"¿Cuál es la imagen de $2$ en la función $f(x)=5\cdot 2^{x+1}-3$?", ["$17$", "$37$", "$23$", "$29$"], 1,
  ["usa $2^2$", "", "se equivoca al multiplicar", "se equivoca al multiplicar"], H4, v=["17", "37", "23", "29"], ans="5*2**3-3")
Q(FX, "03", "M", RP, r"Dada la función $f(x)=3\cdot 2^{x+1}-m$, ¿cuál es el valor de $m$ si $f(2)=19$?", ["$5$", "$7$", "$8$", "$12$"], 0,
  ["", "se equivoca al operar", "se equivoca al restar", "usa $2^2$"], H4, v=["5", "7", "8", "12"], ans="24-19")
Q(FX, "03", "M", RE, r"La curva continua es $f(x)=2^x$ y la punteada es una transformación de ella. ¿Qué desplazamiento se aplicó?"
  + fig(FX, graf([lambda x: 2 ** x, lambda x: 2 ** (x + 2) - 3], (-4, 4), (-4, 4))),
  ["$2$ unidades a la derecha y $3$ hacia arriba", "$3$ unidades a la izquierda y $2$ hacia abajo", "$3$ unidades a la derecha y $2$ hacia arriba",
   "$2$ unidades a la izquierda y $3$ hacia abajo"], 3,
  ["invierte los sentidos", "intercambia los valores", "intercambia y cambia los sentidos", ""], H4, fijo=True, manual=True)
Q(IV, "06", "B", RP, r"¿Cuál es la imagen de $4$ en la función $f(x)=3\sqrt{x+5}-2$?", ["$4$", "$7$", "$10$", "$13$"], 1,
  ["se equivoca al multiplicar", "", "se equivoca al operar", "se equivoca al operar"], H4, v=["4", "7", "10", "13"], ans="3*3-2")
Q(IV, "06", "M", RP, r"Dada la función $f(x)=2\sqrt{x+1}+m$, ¿cuál es el valor de $m$ si $f(8)=10$?", ["$2$", "$4$", "$6$", "$8$"], 1,
  ["se equivoca al despejar", "", "olvida multiplicar por $2$", "se equivoca al despejar"], H4, v=["2", "4", "6", "8"], ans="10-6")
Q(IV, "06", "M", RE, r"La curva continua es $f(x)=\sqrt{x}$ y la punteada es una transformación de ella. ¿Qué desplazamiento se aplicó?"
  + fig(IV, graf([lambda x: sq(x), lambda x: sq(x - 2) + 3 if sq(x - 2) is not None else None], (-2, 9), (-2, 6))),
  ["$2$ unidades a la derecha y $3$ hacia arriba", "$2$ unidades a la izquierda y $3$ hacia abajo", "$3$ unidades a la derecha y $2$ hacia abajo",
   "$3$ unidades a la izquierda y $2$ hacia arriba"], 0,
  ["", "invierte los sentidos", "intercambia los valores", "intercambia los valores y el sentido"], H4, fijo=True, manual=True)
Q(LG, "05", "A", RE, r"¿Cuál de las siguientes gráficas representa la función $f(x)=-\log_2(-x)$?"
  + fig(LG, pan([[lambda x: -lg2(-x) if lg2(-x) is not None else None], [lambda x: -lg2(x) if lg2(x) is not None else None],
                 [lambda x: lg2(-x) if lg2(-x) is not None else None], [lambda x: lg2(x) if lg2(x) is not None else None]], (-5, 5), (-4, 4))),
  ROM4, 0, ["", "es $-\\log_2(x)$", "es $\\log_2(-x)$", "es $\\log_2(x)$"], H4, fijo=True, manual=True)
Q(AF, "01", "B", RP, r"Si $y=f(x)$ y se cumple $3x-2y+4=0$, ¿cuál es la expresión de $f(x)$?",
  [r"$f(x)=\dfrac{3x}{2}+4$", r"$f(x)=\dfrac{3x-4}{2}$", r"$f(x)=\dfrac{3x+4}{2}$", "$f(x)=3x+4$"], 2,
  ["divide solo un término", "se equivoca en el signo", "", "no divide por $2$"], H4, v=["3*x/2+4", "(3*x-4)/2", "(3*x+4)/2", "3*x+4"], ans="(3*x+4)/2")
Q(AF, "04", "M", AR, r"Dada la función $f(x)=ax-b$, con $a<0$ y $b>0$, ¿cuál de los siguientes enunciados es verdadero?",
  ["La función es creciente.", "La función intersecta al eje $Y$ en $(0,b)$.", r"La función intersecta al eje $X$ en $\left(\dfrac{a}{b},0\right)$.", "La preimagen de $-b$ es $0$."], 3,
  ["la pendiente es negativa", "la intersección es $(0,-b)$", "la intersección es $\\left(\\frac ba,0\\right)$", ""], H4, ok=(-2) * 0 - 3 == -3)
Q(AF, "01", "A", AR, r"Sea $f(x)=\dfrac{ax+b}{c}$, con $a\cdot c<0$ y $b\cdot c>0$. ¿Cuál afirmación es verdadera?",
  ["La pendiente es negativa y la intersección con el eje $Y$ es negativa.", "La pendiente es positiva y la intersección con el eje $Y$ es positiva.",
   "La pendiente es negativa y la intersección con el eje $Y$ es positiva.", "La pendiente es positiva y la intersección con el eje $Y$ es negativa."], 2,
  ["$\\frac bc>0$", "$\\frac ac<0$", "", "invierte los dos signos"], H4, manual=True)
Q(AF, "04", "M", AR, r"Gaspar busca la preimagen de $4$ en $h(x)=\dfrac{2x+4}{3}$: Paso 1: $4=\dfrac{2x+4}{3}$; Paso 2: $12=2x+4$; Paso 3: $16=2x$; Paso 4: $x=8$. ¿En qué paso se equivoca?",
  ["Paso 1", "Paso 2", "Paso 3", "Paso 4"], 2, ["está bien planteado", "está bien", "", "el error viene del paso anterior"], H4, fijo=True, ok=Fr(2 * 4 + 4, 3) == 4)
Q(FC, "11", "M", AR, r"Un automóvil frena y su velocidad es $v(t)=-4t^2+16t+20$. Carlos y Gaspar concluyen que el vértice está en $t=2$; Carlos dice que la velocidad decrece para $t>2$ y Gaspar, para $t<2$. ¿Quién tiene razón?",
  ["Gaspar.", "Carlos.", "Ninguno.", "Ambos."], 1, ["antes del vértice crece", "", "Carlos razona bien", "solo uno puede tener razón"], H4, fijo=True, ok=16 / 8 == 2)
Q(FC, "01", "A", RP, r"En $f(x)=\left(\dfrac{1-k}{k}\right)x^2+3x+1$, ¿para qué valores de $k$ la parábola es cóncava hacia arriba?",
  ["$k>0$", "$k<1$", "$-1<k<0$", "$0<k<1$"], 3, ["si $k>1$ el coeficiente es negativo", "si $k<0$ el coeficiente es negativo", "el coeficiente es negativo", ""], H4,
  ok=all((1 - k) / k > 0 for k in (0.2, 0.5, 0.9)) and (1 - 2) / 2 < 0)
Q(LG, "06", "M", AR, r"Dada la función $f(x)=\log_2(x-1)$:" + afirm("Su dominio es $x>1$.", "Intersecta al eje $Y$.", "La preimagen de $3$ es $9$.")
  + r"\newline ¿Cuál(es) es (son) verdadera(s)?",
  ["Solo I", "Solo I y III", "Solo II y III", "I, II y III"], 1, ["III también", "", "$x=0$ no está en el dominio", "II es falsa"], H4, fijo=True, ok=math.log2(9 - 1) == 3)
Q(IV, "06", "M", AR, r"Dada la función $f(x)=\sqrt{x-4}+1$:" + afirm(r"Su dominio es $x\geq 4$.", "Intersecta al eje $X$ en $(5,0)$.", "La imagen de $5$ es $2$.")
  + r"\newline ¿Cuál(es) es (son) verdadera(s)?",
  ["Solo I", "Solo I y III", "Solo II y III", "I, II y III"], 1, ["III también", "", "$f(x)\\geq 1$: no corta al eje $X$", "II es falsa"], H4, fijo=True, ok=math.sqrt(1) + 1 == 2)
Q(FX, "02", "M", AR, r"Dada la función $f(x)=2^{x-1}+3$:" + afirm("Es creciente.", "Intersecta al eje $Y$ en $(0,4)$.", "La preimagen de $7$ es $3$.")
  + r"\newline ¿Cuál(es) es (son) verdadera(s)?",
  ["Solo I", "Solo I y II", "Solo I y III", "I, II y III"], 2, ["III también", "corta en $(0;3{,}5)$", "", "II es falsa"], H4, fijo=True, ok=2 ** (3 - 1) + 3 == 7)
Q(AF, "01", "B", RE, r"¿Cuál de las siguientes gráficas representa la función $f(x)=2x-1$?"
  + fig(AF, pan([[lambda x: 2 * x + 3], [lambda x: 2 * x - 1], [lambda x: -2 * x - 1], [lambda x: x - 1]], (-4, 4), (-4, 4))),
  ROM4, 1, ["coeficiente de posición distinto", "", "pendiente negativa", "pendiente $1$"], H4, fijo=True, manual=True,
  nota="En la original ninguna gráfica correspondía a 2x−1; se rehicieron las cuatro.")
Q(FC, "04", "B", RE, r"¿Cuál de las siguientes gráficas representa la función $f(x)=x^2-4$?"
  + fig(FC, pan([[lambda x: x * x - 4], [lambda x: x * x + 4], [lambda x: -x * x - 4], [lambda x: -x * x + 4]], (-4, 4), (-6, 6))),
  ROM4, 0, ["", "vértice $(0,4)$", "cóncava hacia abajo", "cóncava hacia abajo"], H4, fijo=True, manual=True)
Q(IV, "06", "M", RE, r"¿Qué función representa la gráfica?"
  + fig(IV, graf([lambda x: sq(x + 1) + 2 if sq(x + 1) is not None else None], (-2, 6), (-1, 6), [(-1, 2), (3, 4)])),
  [r"$g(x)=\sqrt{x+1}+2$", r"$g(x)=\sqrt{x-1}+2$", r"$g(x)=\sqrt{x+1}-2$", r"$g(x)=-\sqrt{x+1}+2$"], 0,
  ["", "se equivoca en el desplazamiento horizontal", "se equivoca en el desplazamiento vertical", "refleja la gráfica"], H4, manual=True)
Q(FX, "06", "M", MO, r"Una población de bacterias se triplica cada $3$ años. Si inicialmente hay $200$, ¿cuántas habrá después de $9$ años?",
  ["$600$", "$1{.}800$", "$5{.}400$", "$16{.}200$"], 2, ["triplica una vez", "triplica dos veces", "", "triplica cuatro veces"], H4,
  v=["600", "1800", "5400", "16200"], ans="200*3**3", nota="La clave marcada en la original (16.200) era incorrecta; el resultado es 5.400.")
Q(AF, "08", "B", MO, r"Un taxi cobra $\$\,1{.}500$ fijos más $\$\,800$ por kilómetro. ¿Cuánto cuesta un viaje de $5$ km?",
  [r"$\$\,3{.}500$", r"$\$\,4{.}000$", r"$\$\,5{.}500$", r"$\$\,6{.}500$"], 2, ["se equivoca al multiplicar", "olvida el cobro fijo", "", "se equivoca al sumar"], H4,
  v=["3500", "4000", "5500", "6500"], ans="1500+800*5")
