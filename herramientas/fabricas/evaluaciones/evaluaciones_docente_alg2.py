"""Preguntas de las evaluaciones del docente: función cuadrática, función afín, sistemas de ecuaciones y la recta en
el plano (formato y verificación en evaluaciones_docente_datos.py)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as Fr

from alg_graficos import Plano, paneles
from evaluaciones_docente_datos import AR, MO, Q, RE, RP, afirm, fig

FC, AF, FU, SI, RC, AN, IV = ("2M-ALG-FCUAD", "8B-ALG-AFIN", "8B-ALG-FUN", "1M-ALG-SIST", "1M-ALG-RECTA", "4M-GEO-ANAL",
                              "2M-ALG-INV")
G1 = "Evaluación N°6 Función cuadrática, 4° medio"
G2 = "Evaluación N°1 Función cuadrática, 3° medio"
G3 = "Evaluación N°2 Función afín, lineal y constante, 1° medio"
G4 = "Evaluación Sistemas de ecuaciones lineales"
G5 = "Evaluación Geometría (recta en el plano), 8° básico"
ROM4 = ["I", "II", "III", "IV"]


def graf(curvas, xr=(-5, 5), yr=(-5, 5), puntos=(), ancho=4.6):
    """Un plano con una o dos curvas (la segunda punteada) y puntos marcados."""
    p = Plano(xr, yr, ancho=ancho)
    for i, f in enumerate(curvas):
        p.curva(f, color="azul" if i == 0 else "rojo", punteada=i > 0)
    for pt in puntos:
        p.punto(*pt)
    return p.figura()


def pan(listas, xr=(-5, 5), yr=(-5, 5)):
    """Tres o cuatro planos pequeños (I a IV), cada uno con sus curvas."""
    planos = []
    for curvas in listas:
        p = Plano(xr, yr, ancho=2.9, marcas=(2, 2))
        for i, f in enumerate(curvas):
            p.curva(f, color="azul" if i == 0 else "rojo", punteada=i > 0)
        planos.append(p)
    return paneles(planos, titulos=tuple(ROM4[:len(planos)]))


# ------------------------------------------------------------------------------------- función cuadrática (4° medio)
Q(FC, "11", "B", RP, r"¿Cuál es el valor de $f(3)$ si $f(x)=2x^2-4x-6$?", ["$0$", "$6$", "$12$", "$18$"], 0,
  ["", "olvida restar $6$", "calcula $2\\cdot 3^2-6$", "calcula solo $2\\cdot 3^2$"], G1, v=["0", "6", "12", "18"], ans="2*9-12-6")
Q(FC, "11", "B", RP, r"¿Cuál es el valor de $f(-2)$ si $f(x)=-2x^2+4x-6$?", ["$-6$", "$-12$", "$-22$", "$6$"], 2,
  ["olvida los dos primeros términos", "se equivoca al operar", "", "cambia todos los signos"], G1,
  v=["-6", "-12", "-22", "6"], ans="-2*4+4*(-2)-6")
Q(FC, "02", "B", RP, r"¿Cuál es el punto de intersección de $f(x)=-x^2+2x-3$ con el eje $Y$?",
  ["$(0,-3)$", "$(0,0)$", "$(0,3)$", "$(0,-1)$"], 0, ["", "cree que pasa por el origen", "cambia el signo", "suma los coeficientes"], G1, manual=True)
Q(FC, "01", "M", AR, "¿Cuál de las siguientes funciones NO es una función cuadrática?",
  ["$f(x)=(x-2)^2+x^2-3x-4$", "$f(x)=(x+1)^2-(x+1)(x-1)-4x+5$", "$f(x)=(x-3)^2+(x-1)^2+2$", "$f(x)=(-x+2)^2+x^2+5x-6$"], 1,
  ["queda $2x^2-7x$", "", "queda $2x^2-8x+12$", "queda $2x^2+x-2$"], G1,
  ok=all((x + 1) ** 2 - (x + 1) * (x - 1) - 4 * x + 5 == -2 * x + 7 for x in range(5)))
Q(FC, "05", "B", RE, r"¿Cuál es el vértice de la función $f(x)=-2(x-3)^2+4$?", ["$(3,4)$", "$(-3,-4)$", "$(3,-2)$", "$(-3,-2)$"], 0,
  ["", "cambia los dos signos", "toma el coeficiente como ordenada", "cambia el signo y toma el coeficiente"], G1, manual=True)
Q(FC, "11", "M", RP, r"¿En qué intervalo crece la función $f(x)=-x^2+4x-1$?",
  [r"$\left]2,4\right[$", r"$\left]2,+\infty\right[$", r"$\left]-\infty,-2\right[$", r"$\left]-\infty,2\right[$"], 3,
  ["toma un intervalo acotado", "es donde decrece", "se equivoca en el signo del vértice", ""], G1, ok=-4 / (2 * -1) == 2)
Q(FC, "05", "M", RP, r"¿Cuál es el vértice de la función $f(x)=3x^2-12x+5$?", ["$(2,-7)$", "$(-2,7)$", "$(2,1)$", "$(-2,1)$"], 0,
  ["", "cambia los signos", "calcula mal la ordenada", "se equivoca en el signo de la abscisa"], G1, ok=3 * 4 - 24 + 5 == -7)
Q(FC, "03", "B", RP, r"¿Cuáles son las intersecciones de $f(x)=x^2-5x+6$ con el eje $X$?",
  ["$(1,0)$ y $(6,0)$", "$(-1,0)$ y $(-6,0)$", "$(2,0)$ y $(3,0)$", "$(-2,0)$ y $(-3,0)$"], 2,
  ["factoriza con el producto, no con la suma", "factoriza mal y cambia los signos", "", "cambia los signos"], G1, ok=4 - 10 + 6 == 0 == 9 - 15 + 6)
Q(FC, "08", "M", RP, r"¿Cuál es el recorrido de la función $f(x)=-x^2+4x-3$?",
  [r"$\left]-\infty,-1\right]$", r"$\left[-1,+\infty\right[$", r"$\left]-\infty,1\right]$", r"$\left[1,+\infty\right[$"], 2,
  ["calcula mal la ordenada del vértice", "calcula mal el vértice y la concavidad", "", "olvida que es cóncava hacia abajo"], G1,
  ok=-4 + 8 - 3 == 1)
Q(FC, "05", "M", RE, r"¿Cuál de las siguientes gráficas representa la función $y=-(x-2)^2+3$?"
  + fig(FC, pan([[lambda x: (x - 2) ** 2 + 1], [lambda x: -(x - 2) ** 2], [lambda x: -(x - 2) ** 2 + 3], [lambda x: -(x + 2) ** 2 + 2]])),
  ROM4, 2, ["abre hacia arriba", "vértice $(2,0)$", "", "vértice $(-2,2)$"], G1, fijo=True, manual=True)
Q(FC, "11", "M", AR, r"Respecto de la función $f(x)=3(x-2)^2-4$:" + afirm(
    "Su punto mínimo es $(2,-4)$.", "Es cóncava hacia arriba.", "Intersecta al eje $Y$ en $(0,-4)$.") + r"\newline ¿Cuál(es) es (son) verdadera(s)?",
  ["Solo II", "Solo I y II", "Solo II y III", "I, II y III"], 1, ["I también es verdadera", "", "III es falsa: corta en $(0,8)$", "III es falsa"], G1,
  fijo=True, ok=3 * 4 - 4 == 8)
Q(FC, "11", "A", AR, r"Respecto de la función $f(x)=2(x+1)(x-3)$:" + afirm(
    "Su vértice es $(1,-4)$.", r"Su recorrido es $\left]-\infty,-8\right]$.", "Intersecta al eje $X$ en $(-1,0)$ y $(3,0)$.")
  + r"\newline ¿Cuál(es) es (son) verdadera(s)?",
  ["Solo III", "Solo I y III", "Solo II y III", "I, II y III"], 0,
  ["", "el vértice es $(1,-8)$", "el recorrido es $[-8,+\\infty[$", "I y II son falsas"], G1, fijo=True, ok=2 * 2 * (-2) == -8,
  nota="En la original la afirmación III tenía los puntos mal escritos ((0,−1) y (0,3)) y ninguna era verdadera; se corrigió III.")
Q(FC, "11", "M", RP, r"Si $f(x)=x^2-x+3$, ¿cuál es el valor de $f(5)-f(-3)$?", ["$23$", "$15$", "$8$", "$6$"], 2,
  ["da solo $f(5)$", "da solo $f(-3)$", "", "se equivoca al operar"], G1, v=["23", "15", "8", "6"], ans="(25-5+3)-(9+3+3)")
Q(FC, "10", "M", RP, r"¿Cuál es la forma canónica de $f(x)=2x^2-8x+5$?",
  ["$f(x)=2(x-4)^2-11$", "$f(x)=2(x-2)^2-3$", "$f(x)=2(x+2)^2+3$", "$f(x)=2(x-2)^2+5$"], 1,
  ["no divide $b$ por $2a$", "", "cambia los signos", "olvida restar $2\\cdot 2^2$"], G1,
  v=["2*(x-4)**2-11", "2*(x-2)**2-3", "2*(x+2)**2+3", "2*(x-2)**2+5"], ans="2*x**2-8*x+5")
Q(FC, "03", "B", RP, r"¿Qué valores de $x$ cumplen $f(x)=0$ si $f(x)=3x^2-27$?",
  [r"$\{-3,\ 3\}$", r"$\{-9,\ 9\}$", r"$\{-2,\ 2\}$", r"$\{-\sqrt{18},\ \sqrt{18}\}$"], 0,
  ["", "olvida sacar la raíz", "divide mal", "resta en vez de dividir"], G1, ok=3 * 9 - 27 == 0)
Q(FC, "11", "M", RP, r"Sea $f(x)=5x^2+2x+c$. Si $f(-1)=0$, ¿cuál es el valor de $c$?", ["$-3$", "$-2$", "$0$", "$1$"], 0,
  ["", "olvida el término $2x$", "cree que $c$ es cero", "se equivoca en el signo"], G1, v=["-3", "-2", "0", "1"], ans="-(5-2)")
Q(FC, "11", "M", RP, r"Sea $h(t)=t^2-3t+c$. Si $h(2)=0$, ¿cuál es el valor de $h(4)$?", ["$-2$", "$2$", "$4$", "$6$"], 3,
  ["usa $c=-2$", "da el valor de $c$", "olvida sumar $c$", ""], G1, v=["-2", "2", "4", "6"], ans="16-12+2")
Q(FC, "06", "B", RP, r"¿Cuál es el eje de simetría de la función $f(x)=4x^2+12x+k$?",
  ["$x=-6$", "$x=-3$", r"$x=-\dfrac{3}{2}$", r"$x=\dfrac{5}{4}$"], 2,
  ["divide solo por $2$", "divide solo por $4$", "", "usa otros coeficientes"], G1, v=["-6", "-3", "R(-3,2)", "R(5,4)"], ans="R(-12,8)")
Q(FC, "05", "B", RP, r"¿Cuál es el vértice de la función $f(x)=2x^2-4x+1$?", ["$(1,-1)$", "$(2,-3)$", "$(1,-2)$", "$(-1,2)$"], 0,
  ["", "no divide por $2a$", "calcula mal la ordenada", "cambia los signos"], G1, ok=2 - 4 + 1 == -1)
Q(FC, "08", "B", RE, r"¿Cuál es el dominio de la función $f(x)=-3x^2+2x+7$?",
  [r"$\left[0,+\infty\right[$", r"$\left]-\infty,0\right]$", r"$\mathbb{R}$", r"$\left]-\infty,5\right]$"], 2,
  ["lo confunde con un recorrido", "lo confunde con un recorrido", "", "lo confunde con un recorrido"], G1, manual=True)
Q(FC, "11", "M", RP, r"¿En qué intervalo decrece la función $f(x)=x^2-6x+5$?",
  [r"$\left]-\infty,3\right[$", r"$\left]3,+\infty\right[$", r"$\left]-\infty,6\right[$", r"$\left]-5,+\infty\right[$"], 0,
  ["", "es donde crece", "no divide por $2a$", "usa el término libre"], G1, ok=6 / 2 == 3)
Q(FC, "07", "B", RP, r"¿Cuál es el valor mínimo de la función $f(x)=x^2+2x+3$?",
  ["$-1$", "$2$", r"$\dfrac{1}{2}$", r"$\dfrac{2}{3}$"], 1, ["da la abscisa del vértice", "", "divide mal", "divide mal"], G1,
  v=["-1", "2", "R(1,2)", "R(2,3)"], ans="1-2+3")
Q(FC, "07", "M", MO, r"La altura (en metros) de una pelota lanzada hacia arriba es $h(t)=-5t^2+20t$, con $t$ en segundos. ¿Cuál es la altura máxima?",
  ["$15$ m", "$20$ m", "$25$ m", "$40$ m"], 1, ["evalúa en $t=1$", "", "evalúa mal el vértice", "evalúa en $t=2$ sin el término negativo"], G1,
  v=["15", "20", "25", "40"], ans="-5*4+40")
Q(FC, "07", "M", MO, r"Una empresa calcula su ganancia (en miles de pesos) con $G(x)=-2x^2+8x+5$, donde $x$ es la cantidad de productos vendidos, en cientos. ¿Cuántos productos debe vender para obtener la ganancia máxima?",
  ["$100$", "$200$", "$300$", "$400$"], 1, ["se equivoca en el vértice", "", "se equivoca en el vértice", "no divide por $2a$"], G1,
  v=["100", "200", "300", "400"], ans="100*8/4")
Q(FC, "10", "M", RP, r"¿Cuál es la forma canónica de $f(x)=5x^2-40x+15$?",
  ["$f(x)=5(x-4)^2+15$", "$f(x)=5(x+4)^2-65$", "$f(x)=5(x-4)^2-65$", "$f(x)=5(x-2)^2-65$"], 2,
  ["olvida restar $5\\cdot 4^2$", "cambia el signo de $h$", "", "divide mal $b$"], G1,
  v=["5*(x-4)**2+15", "5*(x+4)**2-65", "5*(x-4)**2-65", "5*(x-2)**2-65"], ans="5*x**2-40*x+15")
Q(FC, "07", "M", MO, r"El costo diario (en miles de pesos) de operar una máquina $x$ horas es $C(x)=-2x^2+24x+10$. ¿Cuál es el costo máximo diario?",
  ["$82$", "$72$", "$62$", "$52$"], 0, ["", "olvida sumar $10$", "se equivoca al evaluar", "se equivoca al evaluar"], G1,
  v=["82", "72", "62", "52"], ans="-2*36+144+10")
Q(FC, "07", "M", MO, r"La altura (en metros) de una lámpara sobre el suelo es $h(x)=3x^2-12x+20$, donde $x$ es la distancia horizontal en metros. ¿Cuál es la altura mínima?",
  ["$8$ m", "$10$ m", "$12$ m", "$14$ m"], 0, ["", "se equivoca al evaluar", "se equivoca al operar", "se equivoca al evaluar"], G1,
  v=["8", "10", "12", "14"], ans="12-24+20")
Q(FC, "07", "M", MO, r"La ganancia diaria (en miles de pesos) es $G(x)=-x^2+10x+25$, con $x$ en decenas de productos. ¿Cuál es la ganancia máxima?",
  ["$45$", "$48$", "$50$", "$55$"], 2, ["se equivoca al evaluar", "se equivoca al evaluar", "", "se equivoca al evaluar"], G1,
  v=["45", "48", "50", "55"], ans="-25+50+25")
Q(FC, "07", "M", MO, r"La temperatura de un proceso industrial es $T(x)=2x^2-8x+14$, con $x$ en horas. ¿Cuál es la temperatura mínima?",
  ["$4$", "$6$", "$8$", "$10$"], 1, ["se equivoca al evaluar", "", "olvida un término", "se equivoca al evaluar"], G1,
  v=["4", "6", "8", "10"], ans="8-16+14")

# ------------------------------------------------------------------------------------- función cuadrática (3° medio)
Q(FC, "11", "B", RP, r"Sea $f(x)=x^2-4x+5$. ¿Cuánto vale $f(0)+f(4)$?", ["$5$", "$8$", "$10$", "$20$"], 2,
  ["da solo $f(0)$", "se equivoca al evaluar", "", "suma mal"], G2, v=["5", "8", "10", "20"], ans="5+(16-16+5)")
Q(FC, "11", "M", RP, r"Sean $p(x)=2x^2+x-3$ y $q(x)=x^2-4x+1$. ¿Cuál es el valor de $(p+q)(-1)$?", ["$-4$", "$2$", "$4$", "$8$"], 2,
  ["se equivoca en los signos", "da solo una de las funciones", "", "se equivoca al evaluar"], G2, v=["-4", "2", "4", "8"], ans="(2-1-3)+(1+4+1)")
Q(FC, "02", "B", RP, r"Una trayectoria se modela con $h(x)=4-2(x+1)^2$. ¿En qué punto corta su gráfica al eje $Y$?",
  ["$(0,2)$", "$(0,4)$", "$(0,-2)$", "$(2,0)$"], 0, ["", "olvida el término $-2(x+1)^2$", "se equivoca en el signo", "invierte las coordenadas"], G2,
  ok=4 - 2 * 1 == 2)
Q(FC, "05", "B", RP, r"¿Cuál es el vértice de $p(x)=-x^2+8x-10$?", ["$(4,6)$", "$(-4,6)$", "$(4,-6)$", "$(-4,-6)$"], 0,
  ["", "se equivoca en el signo de la abscisa", "se equivoca al evaluar", "se equivoca en los dos signos"], G2, ok=-16 + 32 - 10 == 6)
Q(FC, "04", "M", RE, r"¿Cuál de los siguientes gráficos puede representar una función cuadrática cóncava hacia abajo con dos intersecciones distintas con el eje $X$?"
  + fig(FC, pan([[lambda x: -0.5 * x * x - 1], [lambda x: -0.5 * x * x + 2], [lambda x: 0.5 * x * x - 1]], (-4, 4), (-4, 4))),
  ["Solo I", "Solo II", "Solo III", "Solo I y III"], 1, ["no corta al eje $X$", "", "es cóncava hacia arriba", "I no corta y III es cóncava hacia arriba"], G2,
  fijo=True, manual=True)
Q(FC, "03", "B", RP, r"La altura de una estructura se modela con $y=(x+4)(x-2)$. ¿Cuáles son sus intersecciones con el eje $X$?",
  ["$(-4,0)$ y $(2,0)$", "$(4,0)$ y $(-2,0)$", "$(0,-4)$ y $(0,2)$", "$(-4,2)$ y $(2,-4)$"], 0,
  ["", "cambia los signos", "invierte las coordenadas", "mezcla las coordenadas"], G2, manual=True)
Q(FC, "07", "B", RP, r"El nivel de una señal es $s(t)=-(t-3)^2+7$. ¿En qué instante alcanza su valor máximo?", ["$t=-3$", "$t=0$", "$t=3$", "$t=7$"], 2,
  ["cambia el signo", "evalúa en el inicio", "", "da el valor máximo"], G2, manual=True)
Q(FC, "04", "M", RP, r"¿Cuál(es) de las siguientes funciones no tiene(n) intersecciones con el eje $X$?"
  + afirm("$f(x)=x^2+2x+5$", "$g(x)=-x^2+6x-5$", "$h(x)=2x^2-4x+7$"),
  ["Solo I", "Solo II", "Solo I y III", "I, II y III"], 2, ["III tampoco las tiene", "II sí corta al eje", "", "II sí corta al eje"], G2, fijo=True,
  ok=(4 - 20 < 0) and (36 - 20 > 0) and (16 - 56 < 0))
Q(FC, "11", "M", RP, r"¿En qué intervalo decrece $f(x)=x^2-8x+11$?",
  [r"$\left]-\infty,4\right[$", r"$\left]4,+\infty\right[$", r"$\left]-\infty,-4\right[$", r"$\left]-4,+\infty\right[$"], 0,
  ["", "es donde crece", "cambia el signo del vértice", "cambia el signo del vértice"], G2, ok=8 / 2 == 4)
Q(FC, "11", "M", RP, r"¿En qué intervalo crece la función $g(x)=-3x^2-12x+2$?",
  [r"$\left]-\infty,-2\right[$", r"$\left]-2,+\infty\right[$", r"$\left]-\infty,2\right[$", r"$\left]2,+\infty\right[$"], 0,
  ["", "es donde decrece", "cambia el signo del vértice", "cambia el signo y la monotonía"], G2, ok=12 / (2 * -3) == -2)
Q(FC, "06", "B", RP, r"Una parábola corta al eje $X$ en $(-2,0)$ y $(6,0)$. ¿Cuál es su eje de simetría?", ["$x=-4$", "$x=-2$", "$x=2$", "$x=4$"], 2,
  ["resta en vez de promediar", "toma una de las raíces", "", "divide la suma de los valores absolutos"], G2, v=["-4", "-2", "2", "4"], ans="(-2+6)/2")
Q(FC, "07", "B", AR, "¿Cuál de las siguientes funciones tiene un valor máximo?",
  ["$f(x)=3x^2-5x+1$", "$g(x)=-2(x+1)^2+5$", "$h(x)=-\\left(-x^2+4x-2\\right)$", "$p(x)=x^2+6x+8$"], 1,
  ["es cóncava hacia arriba", "", "al distribuir el signo queda cóncava hacia arriba", "es cóncava hacia arriba"], G2, manual=True)
Q(FC, "07", "B", RP, r"¿Cuál es el valor mínimo de $r(x)=2(x+3)^2-7$?", ["$-7$", "$-3$", "$2$", "$7$"], 0,
  ["", "da la abscisa del vértice", "da el coeficiente", "cambia el signo"], G2, manual=True)
Q(FC, "08", "B", RE, r"¿Cuál es el dominio de la función real $m(x)=-5x^2+3x-9$?",
  [r"$\left[0,+\infty\right[$", r"$\mathbb{R}-\{0\}$", r"$\left]-\infty,0\right]$", r"$\mathbb{R}$"], 3,
  ["lo confunde con un recorrido", "no hay división por cero", "lo confunde con un recorrido", ""], G2, manual=True)
Q(FC, "08", "B", RP, r"Una parábola tiene vértice $(2,6)$ y es cóncava hacia abajo. ¿Cuál es su recorrido?",
  [r"$\left]-\infty,6\right]$", r"$\left[6,+\infty\right[$", r"$\left]-\infty,2\right]$", r"$\left[2,+\infty\right[$"], 0,
  ["", "invierte la concavidad", "usa la abscisa", "usa la abscisa e invierte"], G2, manual=True)
Q(FC, "04", "M", RE, r"¿Qué gráfico corresponde a una parábola cóncava hacia arriba que corta al eje $X$ en $-1$ y $3$, y al eje $Y$ en $-3$?"
  + fig(FC, pan([[lambda x: 0.35 * (x + 3) * (x - 1)], [lambda x: (x + 1) * (x - 3)], [lambda x: -0.35 * (x + 1) * (x - 3)],
                 [lambda x: 0.7 * (x + 1) * (x - 3)]], (-4, 4), (-5, 4))),
  ROM4, 1, ["raíces $-3$ y $1$", "", "cóncava hacia abajo", "corta al eje $Y$ en $-2{,}1$"], G2, fijo=True, manual=True)
Q(FC, "06", "M", RP, r"La parábola $f(x)=3x^2+bx+2$ tiene eje de simetría $x=-2$. ¿Cuál es el valor de $b$?", ["$-12$", "$-6$", "$6$", "$12$"], 3,
  ["se equivoca en el signo", "divide en vez de multiplicar y cambia el signo", "se equivoca al operar", ""], G2,
  v=["-12", "-6", "6", "12"], ans="2*3*2")
Q(FC, "11", "M", RP, r"Sea $q(x)=x^2+px+1$. Si $q(3)=-5$, ¿cuánto vale $q(-1)$?", ["$3$", "$5$", "$7$", "$9$"], 2,
  ["se equivoca en el signo de $p$", "se equivoca al evaluar", "", "se equivoca al evaluar"], G2, v=["3", "5", "7", "9"], ans="1+5+1")
Q(FC, "04", "M", RP, r"¿Qué valor debe tener $k$ para que la gráfica de $y=x^2-10x+k$ toque el eje $X$ en un solo punto?", ["$15$", "$20$", "$25$", "$30$"], 2,
  ["se equivoca al despejar", "se equivoca al despejar", "", "se equivoca al despejar"], G2, v=["15", "20", "25", "30"], ans="100/4")
Q(FC, "05", "M", RP, r"¿Cuál es el vértice de $h(x)=\dfrac{3}{4}x^2-3x+4$?", ["$(2,1)$", "$(2,4)$", "$(-2,1)$", "$(-2,4)$"], 0,
  ["", "toma el término libre como ordenada", "cambia el signo de la abscisa", "cambia el signo y toma el término libre"], G2,
  ok=Fr(3, 4) * 4 - 6 + 4 == 1)
Q(FC, "03", "B", RP, r"¿Qué valores de $x$ cumplen $2x^2+6x=0$?",
  [r"$\{-3,\ 0\}$", r"$\{-6,\ 2\}$", r"$\{0,\ 3\}$", r"$\{-2,\ 3\}$"], 0, ["", "no factoriza bien", "cambia el signo", "no factoriza bien"], G2,
  ok=2 * 9 - 18 == 0)
Q(FC, "06", "M", RP, r"Los puntos $(-1,8)$ y $(7,8)$ pertenecen a una misma parábola. ¿Cuál es su eje de simetría?",
  ["$x=2$", "$x=3$", "$x=4$", "$x=8$"], 1, ["se equivoca al promediar", "", "divide $8$ por $2$", "usa la ordenada"], G2, v=["2", "3", "4", "8"], ans="(-1+7)/2")
Q(FC, "11", "M", MO, r"Para cercar un huerto rectangular se dispone de $24$ m de malla. ¿Cuál es la mayor área posible?",
  [r"$24\text{ m}^2$", r"$30\text{ m}^2$", r"$36\text{ m}^2$", r"$48\text{ m}^2$"], 2,
  ["confunde área con perímetro", "se equivoca al operar", "", "usa la mitad del perímetro como lado"], G2,
  ok=max(x * (12 - x) for x in range(13)) == 36)
Q(FC, "11", "A", MO, r"La altura de una pelota es $h(t)=-4t^2+16t+5$, con $t$ en segundos y $h$ en metros. ¿En qué instante alcanza los $17$ m por segunda vez?",
  ["$1$ segundo", "$2$ segundos", "$3$ segundos", "$4$ segundos"], 2, ["es la primera vez", "es el instante del máximo", "", "se equivoca al resolver"], G2,
  ok=-4 * 9 + 48 + 5 == 17 and -4 + 16 + 5 == 17)
Q(FC, "07", "M", MO, r"El ingreso (en miles de pesos) por vender $n$ entradas es $R(n)=-2n^2+120n+500$. ¿Cuántas entradas deben venderse para el ingreso máximo?",
  ["$20$", "$25$", "$30$", "$60$"], 2, ["se equivoca al dividir", "se equivoca al dividir", "", "no divide por $2a$"], G2, v=["20", "25", "30", "60"], ans="120/4")
Q(FC, "11", "A", MO, r"Un arco parabólico tiene sus extremos en $(0,0)$ y $(12,0)$, y su punto más alto en $(6,9)$. ¿Qué función modela su altura?",
  [r"$y=\dfrac{1}{4}x(x-12)$", r"$y=-\dfrac{1}{4}x(x-12)$", r"$y=-\dfrac{1}{4}(x-6)^2$", "$y=-(x-6)^2+9$"], 1,
  ["es cóncava hacia arriba", "", "no pasa por $(6,9)$", "no pasa por $(0,0)$"], G2, ok=-Fr(1, 4) * 6 * (6 - 12) == 9)

# ------------------------------------------------------------------------------------- función afín (1° medio)
Q(FU, "02", "B", RE, r"Sean $A=\{a,b\}$ y $B=\{1,2,3\}$. ¿Cuál es el conjunto $A\times B$?",
  [r"$\{(a,1),(a,2),(a,3),(b,1),(b,2),(b,3)\}$", r"$\{(1,a),(2,a),(3,a),(1,b),(2,b),(3,b)\}$", r"$\{(a,1),(b,1),(a,2),(b,2)\}$",
   r"$\{(a,a),(b,b),(1,1),(2,2),(3,3)\}$"], 0, ["", "invierte el orden de los pares", "le faltan pares", "no son pares de $A\\times B$"], G3, manual=True)
Q(FU, "01", "B", RE, r"Sea la relación $R=\{(1,a),(1,b),(3,a),(4,c),(3,b),(7,c),(7,a)\}$. ¿Cuál es el dominio de $R$?",
  [r"$\{a,b,c\}$", r"$\{1,2,3,4,5,6,7\}$", r"$\{1,3,4,7\}$", r"$\{2,4,5,6\}$"], 2,
  ["da el recorrido", "completa los números intermedios", "", "da los que faltan"], G3, manual=True,
  nota="La clave marcada en la original ({1,…,7}) era incorrecta; el dominio es {1,3,4,7}.")
Q(FU, "01", "M", RP, r"Sean $A=\{1,3,5,7,9\}$ y $B=\{3,8,11\}$, y la relación $R=\{(x,y)\in A\times B\mid 2x+y<15\}$. ¿Cuáles son los pares de $R$?",
  [r"$\{(1,3),(1,8),(1,11),(3,3),(3,8),(5,3)\}$", r"$\{(1,3),(1,8),(3,3),(3,8),(5,3),(7,3)\}$", r"$\{(1,3),(1,8),(1,11),(3,3),(5,8)\}$",
   r"$\{(1,3),(3,3),(5,3),(7,3),(9,3)\}$"], 0, ["", "incluye $(7,3)$: $17>15$", "incluye $(5,8)$: $18>15$", "solo usa $y=3$"], G3,
  ok=sorted((x, y) for x in (1, 3, 5, 7, 9) for y in (3, 8, 11) if 2 * x + y < 15) == [(1, 3), (1, 8), (1, 11), (3, 3), (3, 8), (5, 3)])
Q(AF, "01", "B", RE, "¿Cuál de las siguientes funciones es una función afín (no lineal)?",
  ["$f(x)=x+8$", "$f(x)=9$", "$f(x)=-6x$", r"$f(x)=\dfrac{x}{2}$"], 0, ["", "es constante", "es lineal", "es lineal"], G3, manual=True)
Q(AF, "02", "B", RP, r"¿En qué punto intersecta al eje $Y$ la función $g(x)=\dfrac{3x-10}{5}$?",
  ["$(0,2)$", r"$\left(0,\dfrac{1}{2}\right)$", r"$\left(0,-\dfrac{1}{2}\right)$", "$(0,-2)$"], 3,
  ["olvida el signo", "divide mal", "divide mal", ""], G3, v=["2", "R(1,2)", "R(-1,2)", "-2"], ans="R(-10,5)")
Q(AF, "02", "B", RP, r"¿En qué punto intersecta al eje $X$ la función $f(x)=3x-9$?", ["$(-3,0)$", "$(-2,0)$", "$(3,0)$", "$(1,0)$"], 2,
  ["se equivoca en el signo", "se equivoca al despejar", "", "se equivoca al despejar"], G3, ok=3 * 3 - 9 == 0,
  nota="En la original la función decía h(a)=3x−9 y la respuesta correcta (3,0) no estaba; se corrigió.")
Q(AF, "04", "B", RP, r"En la función $f(x)=2x-3$, ¿cuál es la imagen de $-4$?", ["$-17$", "$-15$", "$-11$", "$-5$"], 2,
  ["se equivoca al multiplicar", "se equivoca al restar", "", "suma $3$"], G3, v=["-17", "-15", "-11", "-5"], ans="2*(-4)-3")
Q(AF, "04", "B", RP, r"En la función $h(x)=1-3x$, ¿cuál es la preimagen de $4$?", ["$3$", "$1$", "$-1$", "Tiene infinitas preimágenes."], 2,
  ["se equivoca al despejar", "olvida el signo", "", "una función afín no constante tiene una sola"], G3, ok=1 - 3 * (-1) == 4)
Q(AF, "04", "M", RP, r"¿En cuál(es) de las siguientes funciones se cumple que $f(-1)=3$?" + afirm("$f(x)=-x+2$", "$g(x)=3x$", "$h(x)=4-x$"),
  ["Solo I", "Solo I y II", "Solo II y III", "I, II y III"], 0, ["", "$g(-1)=-3$", "$g(-1)=-3$ y $h(-1)=5$", "II y III no cumplen"], G3, fijo=True,
  ok=[1 + 2, 3 * -1, 4 + 1] == [3, -3, 5])
Q(AF, "03", "B", RE, "¿Cuál de las siguientes funciones es creciente?",
  [r"$a(x)=\dfrac{3-x}{5}$", r"$b(x)=\dfrac{-x+4}{3}$", r"$c(x)=x-\dfrac{5}{3}$", r"$d(x)=1-\dfrac{x}{5}$"], 2,
  ["pendiente negativa", "pendiente negativa", "", "pendiente negativa"], G3, manual=True)
Q(AF, "06", "M", RP, "¿Cuál de las siguientes funciones es constante?",
  [r"$f(x)=3x-\dfrac{-x+4}{3}$", r"$g(x)=x-\dfrac{5x}{3}$", r"$h(x)=\dfrac{3-x+(x-1)}{5}$", r"$m(x)=x-\dfrac{x-1}{5}$"], 2,
  ["queda $\\frac{10x-4}{3}$", "queda $-\\frac{2x}{3}$", "", "queda $\\frac{4x+1}{5}$"], G3, ok=all(Fr(3 - x + (x - 1), 5) == Fr(2, 5) for x in range(4)))
Q(AF, "01", "M", RP, r"¿Cuál es la pendiente de la función $f(x)=3-5x-2(x+1)$?", ["$m=-7$", "$m=-5$", "$m=-3$", "$m=2$"], 0,
  ["", "olvida el paréntesis", "resta mal", "toma un coeficiente aislado"], G3, v=["-7", "-5", "-3", "2"], ans="-5-2")
Q(AF, "01", "M", RP, r"¿Cuál es el coeficiente de posición de la función $f(x)=-3(x-5)+2$?", ["$n=-17$", "$n=-3$", "$n=3$", "$n=17$"], 3,
  ["se equivoca en el signo", "da la pendiente", "resta mal", ""], G3, v=["-17", "-3", "3", "17"], ans="15+2")
Q(AF, "04", "B", RP, r"Dada la función $f(x)=3x-7$, ¿cuál es la imagen de $x=5$?", ["$7$", "$8$", "$10$", "$15$"], 1,
  ["se equivoca al restar", "", "se equivoca al restar", "olvida restar $7$"], G3, v=["7", "8", "10", "15"], ans="15-7",
  nota="La clave marcada en la original (10) era incorrecta; la imagen es 8.")
Q(IV, "01", "M", RP, r"Sean $f(x)=2x+3$ y $g(x)=5x-1$. ¿Cuál es la expresión de $f(g(x))$?", ["$10x+1$", "$10x+14$", "$7x+2$", "$2x+2$"], 0,
  ["", "calcula $g(f(x))$", "suma las funciones", "resta mal"], G3, v=["10*x+1", "10*x+14", "7*x+2", "2*x+2"], ans="2*(5*x-1)+3",
  nota="La clave marcada en la original (7x+2) era incorrecta; f(g(x))=10x+1.")
Q(AF, "04", "B", RP, r"Sea $f(x)=3x-4$. ¿Cuál es la preimagen de $11$?", ["$5$", "$7$", "$3$", "$-5$"], 0,
  ["", "resta en vez de sumar", "se equivoca al despejar", "olvida el signo"], G3, ok=3 * 5 - 4 == 11)
Q(AF, "07", "M", RE, r"¿Cuál es la ecuación de la función afín representada en el gráfico?" + fig(AF, graf([lambda x: 2 * x + 1], (-3, 4), (-3, 6), [(0, 1), (1, 3)])),
  ["$y=2x-1$", "$y=3x+1$", "$y=2x+1$", "$y=-x+1$"], 2, ["se equivoca en el coeficiente de posición", "lee mal la pendiente", "", "lee mal la pendiente"], G3,
  manual=True, nota="La clave marcada en la original (3x+1) no correspondía al gráfico; la recta es y=2x+1.")
Q(AF, "07", "M", RE, r"¿Cuál es la ecuación de la función afín representada en el gráfico?" + fig(AF, graf([lambda x: 2 * x - 4], (-3, 4), (-5, 2), [(0, -4), (2, 0)])),
  ["$y=2x-4$", "$y=2x$", "$y=-2x+4$", r"$y=-\dfrac{1}{2}x-4$"], 0, ["", "olvida el coeficiente de posición", "cambia los signos", "invierte la pendiente"], G3,
  manual=True, nota="La original la llamaba «función lineal», pero no pasa por el origen; se cambió a «afín».")
Q(AF, "02", "B", RP, r"¿En qué punto corta al eje $Y$ la gráfica de $f(x)=\dfrac{x+3}{4}$?",
  ["$(0,-4)$", r"$\left(0,-\dfrac{4}{3}\right)$", r"$\left(0,\dfrac{3}{4}\right)$", "$(0,3)$"], 2, ["confunde los números", "invierte y cambia el signo", "", "olvida dividir por $4$"], G3,
  v=["-4", "R(-4,3)", "R(3,4)", "3"], ans="R(3,4)")
Q(AF, "02", "B", RP, r"¿En qué punto corta al eje $X$ la gráfica de $f(x)=2x-6$?", ["$(0,-6)$", "$(3,0)$", "$(-3,0)$", "$(0,3)$"], 1,
  ["da la intersección con el eje $Y$", "", "se equivoca en el signo", "invierte las coordenadas"], G3, ok=2 * 3 - 6 == 0)
Q(AF, "08", "M", MO, r"En una feria, la entrada a un puesto cuesta $\$\,500$ y cada kilo de fruta $\$\,1{.}200$. Si un cliente paga $\$\,5{.}300$, ¿cuántos kilos compró?",
  ["$3$", "$4$", "$5$", "$6$"], 1, ["se equivoca al dividir", "", "olvida restar la entrada", "se equivoca al dividir"], G3, v=["3", "4", "5", "6"], ans="(5300-500)/1200")
Q(AF, "08", "B", MO, r"Un estacionamiento cobra $\$\,1{.}000$ fijos más $\$\,500$ por hora. ¿Qué función da el costo total $f(x)$ por $x$ horas?",
  ["$f(x)=1000x+500$", "$f(x)=500x$", "$f(x)=500x+1000$", "$f(x)=x+1000$"], 2, ["intercambia los valores", "olvida el cobro fijo", "", "olvida el precio por hora"], G3, manual=True)
Q(FU, "05", "M", RP, r"Sean $f(x)=2x+5$ y $g(x)=-x+4$. ¿Cuál es el valor de $2f(2)-3g(3)$?", ["$9$", "$12$", "$15$", "$18$"], 2,
  ["se equivoca al evaluar $g$", "se equivoca al multiplicar", "", "suma en vez de restar"], G3, v=["9", "12", "15", "18"], ans="2*9-3*1")
Q(AF, "04", "B", RP, r"Sea $f(x)=2x-5$. ¿Cuál de los siguientes puntos pertenece a su gráfica?", ["$(1,-2)$", "$(2,0)$", "$(3,1)$", "$(4,5)$"], 2,
  ["$f(1)=-3$", "$f(2)=-1$", "", "$f(4)=3$"], G3, ok=2 * 3 - 5 == 1)
Q(AF, "04", "M", RP, r"Si $f(x)=(3k-2)x-5$ y $f(3)=7$, ¿cuál es el valor de $k$?", ["$2$", r"$\dfrac{13}{9}$", "$3$", r"$\dfrac{11}{6}$"], 0,
  ["", "se equivoca al despejar", "se equivoca al despejar", "se equivoca al despejar"], G3, v=["2", "R(13,9)", "3", "R(11,6)"], ans="((7+5)/3+2)/3")
Q(AF, "08", "B", MO, r"Un tren parte con $5$ pasajeros y en cada estación suben $3$ más. ¿Qué función da la cantidad de pasajeros después de $x$ estaciones?",
  ["$f(x)=5x+3$", "$f(x)=3x+5$", "$f(x)=x+5$", "$f(x)=5x-3$"], 1, ["intercambia los valores", "", "olvida que suben $3$", "intercambia y cambia el signo"], G3, manual=True)

# ------------------------------------------------------------------------------------- sistemas de ecuaciones
def S(a, b, c, d):
    return r"$\begin{cases}" + a + "=" + b + r"\\" + c + "=" + d + r"\end{cases}$"


Q(SI, "02", "B", RP, "¿Cuántas soluciones tiene el sistema " + S("4x-6y", "10", "2x-3y", "8") + "?",
  ["Ninguna solución.", "Una solución única.", "Infinitas soluciones.", "Exactamente dos soluciones."], 0,
  ["", "los coeficientes son proporcionales", "los términos libres no mantienen la proporción", "un sistema lineal no tiene dos soluciones"], G4, ok=4 * -3 == -6 * 2 and 10 * 2 != 4 * 8)
Q(SI, "06", "B", RP, "¿Cuál es la solución del sistema " + S("2x+y", "7", "x-y", "2") + "?", ["$(1,5)$", "$(2,3)$", "$(3,1)$", "$(4,-1)$"], 2,
  ["solo cumple la primera", "solo cumple la primera", "", "solo cumple la primera"], G4, ok=2 * 3 + 1 == 7 and 3 - 1 == 2)
Q(SI, "07", "M", MO, r"En una función escolar se vendieron $160$ entradas entre adultos y estudiantes. La de adulto costaba $\$\,5{.}000$, la de estudiante $\$\,3{.}000$ y se recaudaron $\$\,620{.}000$. Si $x$ son las entradas de adulto e $y$ las de estudiante, ¿qué sistema modela la situación?",
  [S("x-y", "160", "5000x+3000y", "620000"), S("x+y", "160", "5000x+3000y", "620000"), S("x+y", "620000", "5000x+3000y", "160"),
   S("5000x+3000y", "160", "x+y", "620000")], 1, ["resta las entradas", "", "intercambia los totales", "intercambia los totales"], G4, manual=True)
Q(SI, "01", "M", RP, r"¿Cuál de los siguientes sistemas tiene como solución el punto $(1,-4)$?",
  [S("x+y", "-2", "2x-y", "5"), S("x-y", "-5", "3x+y", "1"), S("2x+y", "-1", "x-2y", "7"), S("x+y", "-3", "2x-y", "6")], 3,
  ["$x+y=-3$", "$x-y=5$", "$2x+y=-2$", ""], G4, ok=1 - 4 == -3 and 2 + 4 == 6)
Q(SI, "02", "B", RP, "¿Cuántas soluciones tiene el sistema " + S("6x+9y", "15", "2x+3y", "5") + "?",
  ["Ninguna solución.", "Infinitas soluciones.", "Una solución única.", "No es posible determinarlo."], 1,
  ["los términos libres también son proporcionales", "", "las ecuaciones son equivalentes", "sí se puede determinar"], G4, ok=6 / 2 == 9 / 3 == 15 / 5)
Q(SI, "02", "B", RE, "¿Cómo se representan gráficamente las ecuaciones del sistema " + S("2x+4y", "12", "x+2y", "6") + "?",
  ["Dos rectas coincidentes.", "Dos rectas paralelas distintas.", "Dos rectas perpendiculares.", "Dos rectas que se cortan en un único punto."], 0,
  ["", "los términos libres también son proporcionales", "las pendientes son iguales", "las pendientes son iguales"], G4, ok=2 / 1 == 4 / 2 == 12 / 6)
Q(SI, "03", "A", RP, "El sistema " + S("5px+2y", "4", "-3x+qy", "-12") + r" tiene solución $(-2,3)$. ¿Cuáles son los valores de $p$ y $q$?",
  [r"$p=-\dfrac{1}{5}$ y $q=6$", r"$p=\dfrac{1}{5}$ y $q=6$", r"$p=-\dfrac{1}{5}$ y $q=-6$", r"$p=\dfrac{1}{5}$ y $q=-6$"], 3,
  ["se equivoca en los dos signos", "se equivoca en el signo de $q$", "se equivoca en el signo de $p$", ""], G4,
  ok=5 * Fr(1, 5) * -2 + 6 == 4 and 6 + (-6) * 3 == -12)
Q(SI, "06", "B", RP, "¿Cuál es la solución del sistema " + S("3x+2y", "13", "x-y", "1") + "?", ["$(1,5)$", "$(2,3)$", "$(3,2)$", "$(4,-1)$"], 2,
  ["solo cumple la primera", "solo cumple la primera", "", "no cumple ninguna"], G4, ok=9 + 4 == 13 and 3 - 2 == 1)
Q(SI, "07", "M", MO, r"En un estacionamiento hay automóviles y motos: $38$ vehículos y $124$ ruedas. Si $x$ son los automóviles e $y$ las motos, ¿qué sistema representa la situación?",
  [S("x+y", "124", "4x+2y", "38"), S("4x+y", "38", "x+2y", "124"), S("x+y", "38", "4x+2y", "124"), S("x-y", "38", "4x-2y", "124")], 2,
  ["intercambia los totales", "pone los coeficientes en otra ecuación", "", "resta en vez de sumar"], G4, manual=True)
Q(SI, "01", "M", RP, r"¿Cuál de los siguientes sistemas tiene como solución el punto $(0,-3)$?",
  [S("x+y", "3", "2x-y", "-3"), S("x+y", "-3", "2x-y", "3"), S("x-y", "-3", "2x+y", "3"), S("x+y", "0", "2x-y", "3")], 1,
  ["se equivoca en los signos", "", "$x-y=3$", "$x+y=-3$"], G4, ok=0 - 3 == -3 and 0 + 3 == 3)
Q(SI, "02", "B", RP, "¿Cuántas soluciones tiene el sistema " + S("3x-2y", "7", "5x+y", "4") + "?",
  ["Una solución única.", "Ninguna solución.", "Infinitas soluciones.", "Exactamente dos soluciones."], 0,
  ["", "los coeficientes no son proporcionales", "los coeficientes no son proporcionales", "un sistema lineal no tiene dos soluciones"], G4, ok=3 * 1 != -2 * 5)
Q(SI, "01", "M", RE, "¿Cuál de los siguientes gráficos representa el sistema " + S("x+y", "3", "2x-y", "0") + "?"
  + fig(SI, pan([[lambda x: x - 3, lambda x: -2 * x], [lambda x: 3 + x, lambda x: -2 * x], [lambda x: 3 - x, lambda x: 2 * x],
                 [lambda x: 3 - x, lambda x: -2 * x]], (-4, 4), (-4, 4))),
  ROM4, 2, ["dibuja $y=x-3$", "dibuja $y=x+3$", "", "dibuja $y=-2x$"], G4, fijo=True, manual=True,
  nota="En la original dos de las cuatro gráficas eran iguales; se rehicieron las cuatro.")
Q(SI, "07", "M", MO, r"Para preparar $20$ L de mezcla se combinan una solución al $30\%$ y otra al $60\%$, de modo que la mezcla tenga $9$ L de sustancia pura. Si $x$ e $y$ son los litros de cada solución, ¿qué sistema corresponde?",
  [S("x+y", "20", "0{,}3x+0{,}6y", "9"), S("x+y", "9", "0{,}3x+0{,}6y", "20"), S("x-y", "20", "0{,}3x-0{,}6y", "9"), S("0{,}3x+0{,}6y", "20", "x+y", "9")], 0,
  ["", "intercambia los totales", "resta en vez de sumar", "intercambia los totales"], G4, manual=True)
Q(SI, "06", "M", RP, "¿Cuál es la solución del sistema " + S("4x-y", "11", "2x+3y", "9") + "?", ["$(1,3)$", "$(2,-3)$", "$(3,1)$", "$(4,5)$"], 2,
  ["solo cumple la segunda", "solo cumple la primera", "", "solo cumple la primera"], G4, ok=12 - 1 == 11 and 6 + 3 == 9)
Q(SI, "01", "M", RE, r"¿Qué sistema representa las dos rectas del gráfico?" + fig(SI, graf([lambda x: 2 * x - 1, lambda x: -x + 5], (-5, 5), (-5, 5), [(2, 3)])),
  [S("2x+y", "1", "x-y", "5"), S("x-2y", "1", "x+y", "-5"), S("2x-y", "-1", "x-y", "5"), S("2x-y", "1", "x+y", "5")], 3,
  ["se equivoca en los signos", "se equivoca en los coeficientes", "se equivoca en los signos", ""], G4, ok=2 * 2 - 3 == 1 and 2 + 3 == 5)
Q(SI, "01", "B", AR, "Un estudiante afirma que $(2,1)$ es solución del sistema " + S("3x+y", "7", "x-2y", "0") + ". ¿Qué procedimiento permite verificarlo?",
  ["Reemplazar solo $x=2$ en ambas ecuaciones.", "Sustituir $x=2$ e $y=1$ en ambas ecuaciones y comprobar que se cumplen las dos.",
   "Resolver únicamente la primera ecuación.", "Graficar una sola recta y ver si pasa por $(2,1)$."], 1,
  ["falta reemplazar $y$", "", "falta la segunda ecuación", "falta la otra recta"], G4, manual=True)
Q(SI, "01", "M", AR, "¿Cuál de los siguientes sistemas es equivalente a " + S("x+y", "5", "2x-y", "1") + "?",
  [S("2x+2y", "5", "4x-2y", "1"), S("x+y", "10", "2x-y", "2"), S("2x+2y", "10", "2x-y", "2"), S("2x+2y", "10", "4x-2y", "2")], 3,
  ["no multiplica el término libre", "no multiplica el lado izquierdo", "multiplica solo una parte de la segunda", ""], G4, manual=True)
Q(SI, "06", "B", RP, "Al resolver por reducción el sistema " + S("x+y", "8", "x-y", "2") + r", se obtiene $2x=10$. ¿Cuál es la solución?",
  ["$(5,3)$", "$(3,5)$", "$(10,-2)$", "$(4,4)$"], 0, ["", "intercambia $x$ e $y$", "no divide por $2$", "solo cumple la primera"], G4, ok=5 + 3 == 8 and 5 - 3 == 2)
Q(SI, "01", "M", RE, r"¿Qué sistema representa las dos rectas del gráfico?" + fig(SI, graf([lambda x: -0.5 * x + 2, lambda x: x - 1], (-5, 5), (-5, 5), [(2, 1)])),
  [S("x-2y", "4", "x+y", "-1"), S("x+2y", "4", "x-y", "1"), S("2x+y", "4", "x+y", "1"), S("x+2y", "-4", "x-y", "-1")], 1,
  ["se equivoca en los signos", "", "se equivoca en los coeficientes", "cambia los signos de los términos libres"], G4, ok=2 + 2 == 4 and 2 - 1 == 1)
Q(SI, "01", "M", RE, "¿Cuál de los siguientes gráficos representa el sistema " + S("2x+y", "5", "x-y", "1") + "?"
  + fig(SI, pan([[lambda x: 2 * x - 5, lambda x: -x - 2], [lambda x: 5 - 2 * x, lambda x: x - 1], [lambda x: 5 - 2 * x, lambda x: 2 + x],
                 [lambda x: 2 * x - 5, lambda x: 1 - x]], (-4, 4), (-4, 4))),
  ROM4, 1, ["se equivoca en los signos", "", "dibuja $y=x+2$", "se equivoca en los signos"], G4, fijo=True, manual=True)
Q(SI, "02", "M", AR, "En un sistema de dos ecuaciones lineales, los coeficientes de $x$ e $y$ de una ecuación son proporcionales a los de la otra, pero los términos libres no. ¿Qué se concluye?",
  ["El sistema tiene una solución única.", "El sistema tiene infinitas soluciones.", "El sistema no tiene solución.", "El sistema tiene dos soluciones."], 2,
  ["eso ocurre si los coeficientes no son proporcionales", "eso ocurre si todo es proporcional", "", "un sistema lineal no tiene dos soluciones"], G4, manual=True)
Q(SI, "06", "M", RP, "¿Cuál es la solución del sistema " + S("5x+2y", "16", "3x-4y", "7") + "?", ["$(1,4)$", "$(4,-2)$", "$(-2,3)$", r"$\left(3,\dfrac{1}{2}\right)$"], 3,
  ["solo cumple la primera", "solo cumple la primera", "no cumple", ""], G4, ok=15 + 1 == 16 and 9 - 2 == 7)
Q(SI, "03", "M", RP, r"¿Para qué valor de $k$ el sistema " + S("2x+4y", "6", "kx+8y", "12") + " tiene infinitas soluciones?", ["$k=2$", "$k=4$", "$k=6$", "$k=8$"], 1,
  ["no mantiene la proporción", "", "no mantiene la proporción", "no mantiene la proporción"], G4, ok=4 / 2 == 8 / 4 == 12 / 6)
Q(SI, "07", "M", MO, r"En una cafetería, $2$ sándwiches y $3$ jugos cuestan $\$\,11{.}100$, y $3$ sándwiches y $2$ jugos cuestan $\$\,12{.}400$. ¿Cuál es el precio de un sándwich?",
  [r"$\$\,3{.}000$", r"$\$\,2{.}500$", r"$\$\,2{.}800$", r"$\$\,3{.}400$"], 0, ["", "no verifica las ecuaciones", "no verifica las ecuaciones", "no verifica las ecuaciones"], G4,
  ok=2 * 3000 + 3 * 1700 == 11100 and 3 * 3000 + 2 * 1700 == 12400)
Q(SI, "07", "M", MO, r"Una alcancía tiene monedas de $\$\,100$ y de $\$\,500$: $32$ monedas que suman $\$\,10{.}400$. ¿Cuántas monedas de $\$\,500$ hay?",
  ["$18$", "$14$", "$20$", "$22$"], 0, ["", "da las monedas de $\\$\\,100$", "no verifica el total", "no verifica el total"], G4, ok=18 * 500 + 14 * 100 == 10400)
Q(SI, "07", "M", MO, "La suma de las edades de una madre y su hija es $52$ años. Hace $8$ años, la madre tenía cinco veces la edad de la hija. ¿Qué edad tiene la hija?",
  ["$12$ años", "$14$ años", "$13$ años", "$15$ años"], 1, ["no verifica la condición", "", "no verifica la condición", "no verifica la condición"], G4,
  ok=(52 - 14 - 8) == 5 * (14 - 8))
Q(SI, "07", "M", MO, r"En una librería, $4$ cuadernos y $2$ lápices cuestan $\$\,9{.}000$, y $2$ cuadernos y $5$ lápices cuestan $\$\,9{.}300$. ¿Cuál es el precio de un lápiz?",
  [r"$\$\,900$", r"$\$\,1{.}000$", r"$\$\,1{.}200$", r"$\$\,1{.}500$"], 2, ["no verifica", "no verifica", "", "no verifica"], G4,
  ok=4 * 1650 + 2 * 1200 == 9000 and 2 * 1650 + 5 * 1200 == 9300)
Q(SI, "07", "M", MO, "En un criadero hay gallinas y conejos: $30$ animales y $84$ patas. ¿Cuántos conejos hay?", ["$8$", "$10$", "$14$", "$12$"], 3,
  ["no verifica las patas", "no verifica las patas", "no verifica las patas", ""], G4, ok=12 * 4 + 18 * 2 == 84)

# ------------------------------------------------------------------------------------- la recta en el plano
Q(RC, "02", "B", RP, r"¿Cuál es la distancia entre los puntos $A(1,4)$ y $B(5,7)$?", ["$2$", "$5$", r"$\sqrt{20}$", r"$\sqrt{26}$"], 1,
  ["resta mal", "", "suma mal los cuadrados", "suma mal los cuadrados"], G5, v=["2", "5", "sqrt(20)", "sqrt(26)"], ans="sqrt(16+9)")
Q(AN, "02", "B", RP, r"¿Cuál es el punto medio entre $A(-3,2)$ y $B(1,-8)$?", ["$(-2,-6)$", "$(-1,-3)$", "$(2,6)$", "$(1,3)$"], 1,
  ["no divide por $2$", "", "no divide y cambia signos", "cambia los signos"], G5, ok=((-3 + 1) / 2, (2 - 8) / 2) == (-1, -3))
Q(RC, "02", "M", RP, r"¿Cuál es la distancia entre $A\left(\dfrac{4}{5},\dfrac{9}{5}\right)$ y $B\left(\dfrac{1}{5},1\right)$?",
  ["$0$", "$1$", r"$\dfrac{\sqrt{2}}{5}$", r"$\dfrac{\sqrt{5}}{5}$"], 1, ["confunde los puntos", "", "resta mal", "resta mal"], G5,
  v=["0", "1", "sqrt(2)/5", "sqrt(5)/5"], ans="sqrt(R(9,25)+R(16,25))")
Q(AN, "02", "M", RP, r"¿Cuál es el punto medio entre $A\left(\dfrac{1}{4},\dfrac{1}{8}\right)$ y $B\left(\dfrac{3}{4},\dfrac{15}{8}\right)$?",
  [r"$\left(\dfrac{1}{2},1\right)$", "$(1,2)$", r"$\left(1,\dfrac{1}{2}\right)$", r"$\left(\dfrac{1}{2},\dfrac{1}{4}\right)$"], 0,
  ["", "no divide por $2$", "intercambia las coordenadas", "resta en vez de sumar"], G5,
  ok=((Fr(1, 4) + Fr(3, 4)) / 2, (Fr(1, 8) + Fr(15, 8)) / 2) == (Fr(1, 2), 1), nota="En la original la respuesta correcta (1/2, 1) no estaba; se corrigió la A.")
Q(RC, "03", "B", RP, r"¿Cuál es la pendiente de la recta que pasa por $A(1,1)$ y $B(3,-1)$?", ["$-1$", "$1$", r"$-\dfrac{2}{3}$", r"$-\dfrac{1}{2}$"], 0,
  ["", "se equivoca en el signo", "divide mal", "invierte el cociente"], G5, v=["-1", "1", "R(-2,3)", "R(-1,2)"], ans="(-1-1)/(3-1)")
Q(RC, "07", "B", RP, r"Una recta tiene pendiente $-2$ y coeficiente de posición $5$. ¿Cuál es su ecuación general?",
  ["$y-2x+5=0$", "$-2y+x-5=0$", "$y+2x-5=0$", "$2y+x-5=0$"], 2, ["se equivoca en los signos", "intercambia coeficientes", "", "intercambia coeficientes"], G5, manual=True)
Q(RC, "07", "M", RP, r"¿En qué puntos intersecta la recta $4x-5y+40=0$ al eje $X$ y al eje $Y$, respectivamente?",
  ["$(-10,0)$ y $(8,0)$", "$(-10,0)$ y $(0,8)$", "$(0,8)$ y $(-10,0)$", "$(-8,0)$ y $(10,0)$"], 1,
  ["escribe mal la intersección con $Y$", "", "invierte el orden pedido", "intercambia los valores"], G5, ok=4 * -10 + 40 == 0 and -5 * 8 + 40 == 0)
Q(RC, "03", "B", RP, r"¿Cuál es la pendiente de la recta que pasa por $A(3,1)$ y $B(-1,9)$?", ["$-2$", "$-1$", "$2$", "$4$"], 0,
  ["", "divide mal", "se equivoca en el signo", "divide mal"], G5, v=["-2", "-1", "2", "4"], ans="(9-1)/(-1-3)",
  nota="La original preguntaba por la ecuación, pero las alternativas eran pendientes; se cambió la pregunta.")
Q(RC, "06", "B", RP, r"¿Cuál es la ecuación principal de la recta que pasa por $(0,0)$ y $(1,5)$?",
  ["$y=5x$", r"$y=\dfrac{5}{2}x$", r"$y=\dfrac{5}{2}x+1$", r"$y=\dfrac{5}{2}x+5$"], 0, ["", "divide mal", "divide mal y agrega $1$", "divide mal y agrega $5$"], G5, manual=True,
  nota="En la original la respuesta correcta (y=5x) no estaba; se corrigió la A.")
Q(RC, "06", "M", RP, r"¿Cuál es la ecuación de la recta que pasa por $(1,4)$ y $(5,2)$?",
  [r"$y=\dfrac{-x+10}{2}$", r"$y=\dfrac{-x+9}{2}$", r"$y=\dfrac{-x-10}{2}$", r"$y=\dfrac{x+10}{2}$"], 1,
  ["calcula mal el coeficiente de posición", "", "se equivoca en el signo", "se equivoca en la pendiente"], G5,
  ok=Fr(-1 + 9, 2) == 4 and Fr(-5 + 9, 2) == 2)
Q(RC, "04", "M", RP, r"Las rectas $L_1$ y $L_2$ son paralelas y $L_1: 4x+2y-9=0$. ¿Cuál es la pendiente de $L_2$?", ["$-2$", r"$-\dfrac{1}{2}$", "$2$", "$4$"], 0,
  ["", "invierte el cociente", "se equivoca en el signo", "toma el coeficiente de $x$"], G5, v=["-2", "R(-1,2)", "2", "4"], ans="R(-4,2)")
Q(RC, "04", "M", RP, r"Si $L_1: y=\dfrac{2-3x}{4}$, ¿qué pendiente debe tener $L_2$ para que sea perpendicular a $L_1$?",
  [r"$-\dfrac{1}{2}$", r"$-\dfrac{4}{3}$", r"$\dfrac{1}{2}$", r"$\dfrac{4}{3}$"], 3, ["usa el coeficiente de posición", "olvida cambiar el signo", "usa el coeficiente de posición", ""], G5,
  v=["R(-1,2)", "R(-4,3)", "R(1,2)", "R(4,3)"], ans="-1/R(-3,4)")
Q(RC, "06", "M", MO, r"Un tren va en línea recta de una estación en $(2,3)$ a otra en $(6,5)$. ¿Qué ecuación describe su ruta?",
  [r"$y=\dfrac{x+1}{2}$", r"$y=\dfrac{x+4}{2}$", r"$y=\dfrac{x-1}{2}$", r"$y=\dfrac{-x+5}{2}$"], 1,
  ["calcula mal el coeficiente de posición", "", "calcula mal el coeficiente de posición", "se equivoca en el signo de la pendiente"], G5,
  ok=Fr(2 + 4, 2) == 3 and Fr(6 + 4, 2) == 5, nota="En la original ninguna alternativa era correcta; se corrigió la B.")
Q(RC, "05", "M", RP, r"¿Cuál es la ecuación de la recta paralela a $y=\dfrac{2x+5}{3}$ que pasa por $(3,1)$?",
  [r"$y=\dfrac{2x}{3}-1$", r"$y=\dfrac{2x}{3}+\dfrac{4}{3}$", r"$y=-\dfrac{2x}{3}+\dfrac{1}{3}$", r"$y=\dfrac{2x+1}{3}$"], 0,
  ["", "no pasa por $(3,1)$", "cambia la pendiente", "no pasa por $(3,1)$"], G5, ok=Fr(2 * 3, 3) - 1 == 1)
Q(RC, "05", "M", RP, r"¿Cuál es la ecuación de la recta perpendicular a $y=3x+1$ que pasa por $(2,4)$?",
  [r"$y=\dfrac{1}{3}x+\dfrac{10}{3}$", "$y=-3x+7$", r"$y=-\dfrac{1}{3}x+\dfrac{14}{3}$", r"$y=-\dfrac{1}{3}x+5$"], 2,
  ["olvida cambiar el signo", "no invierte la pendiente", "", "no pasa por $(2,4)$"], G5, ok=-Fr(2, 3) + Fr(14, 3) == 4)
Q(AN, "03", "M", RP, r"Dados $A(1,2)$, $B(5,2)$ y $C(5,7)$, ¿cuál es el perímetro del triángulo $ABC$?", [r"$9+\sqrt{41}$", r"$\sqrt{41}+6$", "$12$", "$16$"], 0,
  ["", "suma mal los catetos", "aproxima la hipotenusa por $3$", "aproxima la hipotenusa por $7$"], G5,
  v=["9+sqrt(41)", "sqrt(41)+6", "12", "16"], ans="4+5+sqrt(16+25)")
Q(RC, "05", "M", RP, r"¿Cuál es la ecuación de la recta de pendiente $2$ que pasa por el punto medio de $A(1,3)$ y $B(5,7)$?",
  ["$y=2x-5$", "$y=2x-1$", "$y=2x+1$", "$y=2x+3$"], 1, ["no pasa por $(3,5)$", "", "no pasa por $(3,5)$", "no pasa por $(3,5)$"], G5, ok=2 * 3 - 1 == 5)
Q(RC, "04", "B", RE, r"¿Cuál de las siguientes rectas pasa por el punto $(0,0)$?", ["$y=3x+1$", "$y=-2x$", r"$y=\dfrac{1}{2}x+4$", "$y=x-5$"], 1,
  ["el coeficiente de posición no es cero", "", "el coeficiente de posición no es cero", "el coeficiente de posición no es cero"], G5, manual=True)
