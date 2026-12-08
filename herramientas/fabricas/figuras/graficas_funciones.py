"""Arma graficas.json (Construcción de gráficas, ver herramientas/graficas.py) de los contenidos de funciones.

Cada tema lleva un ejemplo (tabla de valores + gráfica) y una práctica (tabla por completar + plano vacío).
Los valores de las tablas no se escriben: graficas.py los calcula desde la regla (expr), así no hay errores.

Uso (desde la raíz): python3 herramientas/fabricas/figuras/graficas_funciones.py
"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import json
import os
import sys

RAIZ = os.path.abspath(__file__).split(os.sep + "herramientas" + os.sep)[0]
sys.path.insert(0, os.path.join(RAIZ, "herramientas"))
import graficas as GR  # noqa: E402

X = r"(\x)"


def C(f, expr, xs, sust=None, **k):
    d = dict(f=f, expr=expr, xs=xs, **k)
    if sust:
        d["sust"] = sust
    return d


def E(enunciado, curvas, comentario=None, **k):
    d = dict(enunciado=enunciado, curvas=curvas, **k)
    if comentario:
        d["comentario"] = comentario
    return d


def graf(c):
    return f"Construye la gráfica de ${c['f']}$."


def V(x0, y0, y1, col="gris"):  # recta vertical punteada (asíntota, eje de simetría)
    return rf"\draw[{col},dashed,line width=0.8pt] ({x0},{y0})--({x0},{y1});"


def H(y, x0, x1, col="gris"):
    return rf"\draw[{col},dashed,line width=0.8pt] ({x0},{y})--({x1},{y});"


ID = r"\draw[gris,dashed,line width=0.7pt] (-10,-10)--(10,10);"  # recta y = x (función inversa)

DATOS = {}

# ------------------------------------------------------------------ 8B · Función afín, lineal y constante
f1 = C("f(x)=2x-1", f"2*{X}-1", [-1, 0, 1, 2], r"2\cdot{x}-1")
DATOS["8B-ALG-AFIN"] = {
    "01": (E(graf(f1), [f1], r"La gráfica es una \textbf{recta}. Corta al eje $Y$ en $(0,-1)$, porque $n=-1$, y cada vez "
             r"que $x$ aumenta en $1$, $f(x)$ sube $2$, porque $m=2$."),
           E(r"Construye la gráfica de $g(x)=-x+3$. ¿Dónde corta al eje $Y$?",
             [C("g(x)=-x+3", f"-{X}+3", [-1, 0, 2, 4])])),
    "02": (E(r"Construye la gráfica de $f(x)=-2x+4$ y marca sus intersecciones con los ejes.",
             [C("f(x)=-2x+4", f"-2*{X}+4", [0, 1, 2, 3], r"-2\cdot{x}+4")],
             r"Con $x=0$ se obtiene el corte con el eje $Y$, $(0,4)$. Donde $f(x)=0$, es decir $x=2$, está el corte con "
             r"el eje $X$, $(2,0)$. Con esos dos puntos ya se puede trazar la recta.",
             puntos=[[0, 4, r"$(0,4)$", "right"], [2, 0, r"$(2,0)$", "above right"]]),
           E(r"Construye la gráfica de $h(x)=x+2$ y marca sus intersecciones con los ejes.",
             [C("h(x)=x+2", f"{X}+2", [-2, -1, 0, 1])])),
    "03": (E(r"Construye en el mismo plano las gráficas de $f(x)=x+1$ y $g(x)=-x+1$ y compáralas.",
             [C("f(x)=x+1", f"{X}+1", [-1, 0, 1, 2]), C("g(x)=-x+1", f"-{X}+1", [-1, 0, 1, 2])],
             r"Leyendo de izquierda a derecha, $f$ sube: es \textbf{creciente} ($m=1>0$). En cambio $g$ baja: es "
             r"\textbf{decreciente} ($m=-1<0$)."),
           E(r"Construye la gráfica de $f(x)=3x-2$. ¿Es creciente o decreciente?",
             [C("f(x)=3x-2", f"3*{X}-2", [0, 1, 2])])),
    "04": (E(r"Construye la gráfica de $f(x)=3x-2$ y úsala para leer la imagen de $2$.",
             [C("f(x)=3x-2", f"3*{X}-2", [-1, 0, 1, 2], r"3\cdot{x}-2")],
             r"Desde $x=2$ se sube hasta la recta y se mira la altura: $f(2)=4$. Al revés, desde una altura del eje $Y$ "
             r"se va hasta la recta y se baja al eje $X$ para hallar la \textbf{preimagen}.",
             puntos=[[2, 4, r"$(2,4)$", "right"]], extra=V(2, 0, 4, "naranjo") + H(4, 0, 2, "naranjo")),
           E(r"Construye la gráfica de $f(x)=\tfrac{1}{2}x+1$ y úsala para encontrar la preimagen de $3$.",
             [C(r"f(x)=\tfrac{1}{2}x+1", f"0.5*{X}+1", [-2, 0, 2, 4])])),
    "05": (E(r"Construye en el mismo plano las gráficas de las funciones lineales $f(x)=2x$ y $g(x)=-\tfrac{1}{2}x$.",
             [C("f(x)=2x", f"2*{X}", [-1, 0, 1, 2]), C(r"g(x)=-\tfrac{1}{2}x", f"-0.5*{X}", [-2, 0, 2, 4])],
             r"Las dos rectas pasan por el \textbf{origen} $(0,0)$: en una función lineal $n=0$."),
           E(r"Construye la gráfica de $f(x)=3x$. ¿Pasa por el origen?", [C("f(x)=3x", f"3*{X}", [-1, 0, 1, 2])])),
    "06": (E(r"Construye la gráfica de la función constante $f(x)=3$.",
             [C("f(x)=3", "3", [-2, 0, 2, 4])],
             r"Todas las imágenes valen $3$: la gráfica es una recta \textbf{horizontal} que corta al eje $Y$ en $(0,3)$."),
           E(r"Construye la gráfica de $g(x)=-2$.", [C("g(x)=-2", "-2", [-3, -1, 1, 3])])),
    "07": (E(r"Ubica los puntos $A(1,3)$ y $B(3,7)$, traza la recta que pasa por ellos y verifica que es "
             r"$f(x)=2x+1$.",
             [C("f(x)=2x+1", f"2*{X}+1", [0, 1, 3], r"2\cdot{x}+1")],
             r"$m=\dfrac{7-3}{3-1}=2$ y, reemplazando $A$, $3=2\cdot1+n$, así que $n=1$. La tabla confirma que $A$ y "
             r"$B$ están en la recta.", puntos=[[1, 3, "$A$", "left"], [3, 7, "$B$", "left"]]),
           E(r"Ubica los puntos $(0,-2)$ y $(2,2)$ y traza la recta que pasa por ellos. Completa la tabla de "
             r"$f(x)=2x-2$ para comprobar.", [C("f(x)=2x-2", f"2*{X}-2", [0, 1, 2])])),
    "08": (E(r"Un estanque tiene $8$ litros y pierde $2$ litros por minuto: $V(t)=8-2t$. Construye su gráfica.",
             [C("V(t)=8-2t", f"8-2*{X}", [0, 1, 2, 3, 4], r"8-2\cdot{x}", dom=[0, 4], var="t")],
             r"Solo tiene sentido entre $t=0$ y $t=4$ (cuando se vacía): la gráfica es un \textbf{segmento}. El corte "
             r"con el eje $Y$, $(0,8)$, es la cantidad inicial."),
           E(r"Ana tiene \$2\,000 y ahorra \$1\,000 por semana: $A(s)=s+2$ (en miles de pesos). Construye la "
             r"gráfica para las primeras $4$ semanas.", [C("A(s)=s+2", f"{X}+2", [0, 1, 2, 3, 4], dom=[0, 4], var="s")])),
}

# ------------------------------------------------------------------ 8B · Relaciones y funciones
DATOS["8B-ALG-FUN"] = {
    "01": (E(r"Representa en el plano cartesiano la relación $R=\{(1,2),(2,4),(3,1),(4,3)\}$.", [],
             r"Cada par ordenado es un punto: el primer número se lee en el eje $X$ y el segundo en el eje $Y$.",
             pares=[[1, 2], [2, 4], [3, 1], [4, 3]]),
           E(r"Representa en el plano la relación $S=\{(0,1),(1,3),(2,0),(3,2)\}$.", [],
             pares=[[0, 1], [1, 3], [2, 0], [3, 2]])),
    "02": (E(r"Representa el producto cartesiano $A\times B$ con $A=\{1,2\}$ y $B=\{1,2,3\}$.", [],
             r"$A\times B$ tiene $2\cdot3=6$ pares: los puntos forman una cuadrícula.",
             pares=[[1, 1], [1, 2], [1, 3], [2, 1], [2, 2], [2, 3]]),
           E(r"Representa $A\times B$ con $A=\{0,1,2\}$ y $B=\{1,2\}$.", [],
             pares=[[0, 1], [0, 2], [1, 1], [1, 2], [2, 1], [2, 2]])),
    "03": (E(r"La función $f(x)=x+1$ está definida en $A=\{0,1,2,3\}$. Construye su gráfica.",
             [C("f(x)=x+1", f"{X}+1", [0, 1, 2, 3], r"{x}+1", trazo="puntos")],
             r"La imagen de $2$ es $3$: el punto $(2,3)$. Como el dominio solo tiene $4$ elementos, la gráfica son "
             r"$4$ puntos sueltos."),
           E(r"La función $f(x)=2x$ está definida en $A=\{0,1,2,3\}$. Construye su gráfica.",
             [C("f(x)=2x", f"2*{X}", [0, 1, 2, 3], trazo="puntos")])),
    "04": (E(r"Construye la gráfica de $f(x)=x^2$ en $\{-2,-1,0,1,2\}$ y explica por qué es función.",
             [C("f(x)=x^2", f"{X}^2", [-2, -1, 0, 1, 2], r"{x}^2", trazo="puntos")],
             r"Cada valor de $x$ tiene \textbf{una sola} imagen: una recta vertical toca la gráfica a lo más en un "
             r"punto. Que $-1$ y $1$ tengan la misma imagen sí está permitido."),
           E(r"La función $g(x)=x-2$ está definida en $\{0,1,2,3,4\}$. Construye su gráfica.",
             [C("g(x)=x-2", f"{X}-2", [0, 1, 2, 3, 4], trazo="puntos")])),
    "05": (E(r"Evalúa $f(x)=2x+3$ y construye su gráfica.",
             [C("f(x)=2x+3", f"2*{X}+3", [-2, -1, 0, 1], r"2\cdot{x}+3")],
             r"$f(-2)=-1$ significa que el punto $(-2,-1)$ está en la gráfica."),
           E(r"Evalúa $f(x)=4-x$ y construye su gráfica.", [C("f(x)=4-x", f"4-{X}", [-1, 0, 2, 4])])),
    "06": (E(r"Completa la tabla de $f(x)=x^2$ y construye su gráfica.",
             [C("f(x)=x^2", f"{X}^2", [-2, -1, 0, 1, 2], r"{x}^2", trazo="curva")],
             r"Los puntos no están alineados: se unen con una \textbf{curva suave} (una parábola), no con trazos rectos."),
           E(r"Completa la tabla de $g(x)=x^2-2$ y construye su gráfica.",
             [C("g(x)=x^2-2", f"{X}^2-2", [-2, -1, 0, 1, 2], trazo="curva")])),
}

# ------------------------------------------------------------------ 1M · Ecuación de la recta
DATOS["1M-ALG-RECTA"] = {
    "01": (E(r"Ubica en el plano los puntos $A(2,3)$, $B(-3,1)$, $C(-2,-2)$ y $D(4,-1)$.", [],
             r"El signo de cada coordenada dice el cuadrante: $A$ en el I, $B$ en el II, $C$ en el III y $D$ en el IV.",
             pares=[[2, 3], [-3, 1], [-2, -2], [4, -1]],
             puntos=[[2, 3, "$A$"], [-3, 1, "$B$"], [-2, -2, "$C$"], [4, -1, "$D$"]]),
           E(r"Ubica en el plano los puntos $P(1,-3)$, $Q(-4,2)$, $R(0,3)$ y $S(-2,0)$.", [],
             pares=[[1, -3], [-4, 2], [0, 3], [-2, 0]])),
    "02": (E(r"Ubica $A(1,1)$ y $B(4,5)$, dibuja el segmento $AB$ y calcula su largo.", [],
             r"El segmento es la hipotenusa de un triángulo rectángulo de catetos $3$ y $4$: "
             r"$d=\sqrt{3^2+4^2}=5$.", pares=[[1, 1], [4, 5]], unir=True,
             puntos=[[1, 1, "$A$", "left"], [4, 5, "$B$", "left"]],
             extra=r"\draw[naranjo,dashed] (1,1)--(4,1)--(4,5);"),
           E(r"Ubica $P(-2,1)$ y $Q(4,9)$, dibuja el segmento $PQ$ y calcula su largo.", [],
             pares=[[-2, 1], [4, 9]], unir=True)),
    "03": (E(r"Grafica la recta que pasa por $(0,1)$ y $(2,5)$ y muestra su pendiente.",
             [C("y=2x+1", f"2*{X}+1", [0, 1, 2])],
             r"De $(0,1)$ a $(2,5)$ se avanza $2$ y se sube $4$: $m=\dfrac{4}{2}=2$.",
             extra=r"\draw[naranjo,line width=1pt,-latex] (0,1)--(2,1) node[midway,below]{\tiny avanza 2};"
                   r"\draw[naranjo,line width=1pt,-latex] (2,1)--(2,5) node[midway,right]{\tiny sube 4};"),
           E(r"Grafica la recta que pasa por $(-2,4)$ y $(2,2)$. ¿Su pendiente es positiva o negativa?",
             [C(r"y=-\tfrac{1}{2}x+3", f"-0.5*{X}+3", [-2, 0, 2, 4])])),
    "04": (E(r"Grafica la recta $y=3x-2$.", [C("y=3x-2", f"3*{X}-2", [-1, 0, 1, 2], r"3\cdot{x}-2")],
             r"En la forma explícita se lee todo: corta al eje $Y$ en $(0,-2)$ y sube $3$ por cada unidad."),
           E(r"Grafica la recta $y=-2x+1$.", [C("y=-2x+1", f"-2*{X}+1", [-1, 0, 1, 2])])),
    "05": (E(r"Grafica la recta $y-1=2(x-1)$.",
             [C("y-1=2(x-1)", f"2*{X}-1", [0, 1, 2, 3], r"2\left({x}-1\right)+1", col="y")],
             r"Pasa por el punto $(1,1)$ y tiene pendiente $2$. Despejando, $y=2x-1$.",
             puntos=[[1, 1, "$(1,1)$", "right"]]),
           E(r"Grafica la recta $y+2=-(x-1)$.", [C("y+2=-(x-1)", f"-{X}-1", [-2, 0, 1, 2], col="y")])),
    "06": (E(r"Grafica la recta que pasa por $A(-1,-1)$ y $B(2,5)$.",
             [C("y=2x+1", f"2*{X}+1", [-1, 0, 2], r"2\cdot{x}+1")],
             r"$m=\dfrac{5-(-1)}{2-(-1)}=2$ y con $A$: $y+1=2(x+1)$, o sea $y=2x+1$.",
             puntos=[[-1, -1, "$A$", "left"], [2, 5, "$B$", "left"]]),
           E(r"Grafica la recta que pasa por $(0,3)$ y $(3,0)$ y escribe su ecuación.",
             [C("y=-x+3", f"-{X}+3", [0, 1, 2, 3])])),
    "07": (E(r"Grafica la recta $2x+y-4=0$.", [C("2x+y-4=0", f"-2*{X}+4", [0, 1, 2, 3], r"4-2\cdot{x}", col="y")],
             r"Despejando $y$ queda $y=-2x+4$: corta a los ejes en $(0,4)$ y $(2,0)$."),
           E(r"Grafica la recta $x-2y+2=0$.", [C("x-2y+2=0", f"0.5*{X}+1", [-2, 0, 2, 4], col="y")])),
    "08": (E(r"Grafica las rectas $y=2$ y $x=-3$.", [C("y=2", "2", [-2, 0, 2])],
             r"$y=2$ es \textbf{horizontal} (pendiente $0$); $x=-3$ es \textbf{vertical}: todos sus puntos tienen "
             r"abscisa $-3$ y no es función.", xr=[-5, 4], yr=[-3, 4],
             extra=r"\draw[naranjo,line width=1.1pt] (-3,-3)--(-3,4) node[below right,pos=0.9]{\scriptsize$x=-3$};"),
           E(r"Grafica las rectas $y=-1$ y $x=2$.", [C("y=-1", "-1", [-2, 0, 2])], xr=[-4, 4], yr=[-3, 3],
             extra=r"\draw[naranjo,line width=1.1pt] (2,-3)--(2,3) node[below right,pos=0.9]{\scriptsize$x=2$};")),
    "09": (E(r"Grafica $y=\tfrac{2}{3}x-1$ usando la pendiente.",
             [C(r"y=\tfrac{2}{3}x-1", f"2/3*{X}-1", [-3, 0, 3])],
             r"Desde $(0,-1)$ se avanza $3$ a la derecha y se sube $2$: se llega a $(3,1)$. Elegir $x$ múltiplos de $3$ "
             r"evita fracciones en la tabla.",
             extra=r"\draw[naranjo,line width=1pt,-latex] (0,-1)--(3,-1);\draw[naranjo,line width=1pt,-latex] (3,-1)--(3,1);"),
           E(r"Grafica $y=-\tfrac{3}{4}x+2$ usando la pendiente.",
             [C(r"y=-\tfrac{3}{4}x+2", f"-0.75*{X}+2", [-4, 0, 4])])),
}

# ------------------------------------------------------------------ 1M · Sistemas de ecuaciones
def SIS(e1, x1, e2, x2, xs1, xs2):
    return [C(e1[0], e1[1], xs1, col="y"), C(e2[0], e2[1], xs2, col="y")]


DATOS["1M-ALG-SIST"] = {
    "01": (E(r"Resuelve gráficamente $\begin{cases}x+y=5\\x-y=1\end{cases}$.",
             SIS(("x+y=5", f"5-{X}"), 0, ("x-y=1", f"{X}-1"), 0, [0, 2, 4], [0, 2, 4]),
             r"Despejando: $y=5-x$ e $y=x-1$. Las rectas se cortan en $(3,2)$: esa es la \textbf{solución}.",
             puntos=[[3, 2, "$(3,2)$", "right"]]),
           E(r"Resuelve gráficamente $\begin{cases}x+y=4\\2x-y=2\end{cases}$.",
             SIS(("x+y=4", f"4-{X}"), 0, ("2x-y=2", f"2*{X}-2"), 0, [0, 2, 4], [0, 1, 3]))),
    "02": (E(r"Grafica $\begin{cases}y=2x+1\\y=2x-2\end{cases}$ y clasifica el sistema.",
             SIS(("y=2x+1", f"2*{X}+1"), 0, ("y=2x-2", f"2*{X}-2"), 0, [-1, 0, 1], [0, 1, 2]),
             r"Igual pendiente y distinto coeficiente de posición: rectas \textbf{paralelas}, el sistema no tiene solución."),
           E(r"Grafica $\begin{cases}x-y=-1\\2x-2y=-2\end{cases}$ y clasifica el sistema.",
             SIS(("x-y=-1", f"{X}+1"), 0, ("2x-2y=-2", f"{X}+1"), 0, [-1, 0, 1], [1, 2, 3]))),
    "03": (E(r"En $\begin{cases}y=2x+1\\y=kx-3\end{cases}$, grafica el caso $k=2$. ¿Qué ocurre?",
             SIS(("y=2x+1", f"2*{X}+1"), 0, ("y=2x-3", f"2*{X}-3"), 0, [-1, 0, 1], [0, 1, 2]),
             r"Con $k=2$ las pendientes son iguales: las rectas son paralelas y no hay solución. Con cualquier otro "
             r"$k$ se cortan en un punto."),
           E(r"En $\begin{cases}y=-x+4\\y=kx\end{cases}$, grafica el caso $k=1$ y encuentra la solución.",
             SIS(("y=-x+4", f"-{X}+4"), 0, ("y=x", f"{X}"), 0, [0, 2, 4], [0, 2, 4]))),
    "04": (E(r"Resuelve $\begin{cases}y=2x-1\\x+y=5\end{cases}$ por sustitución y compruébalo en el gráfico.",
             SIS(("y=2x-1", f"2*{X}-1"), 0, ("x+y=5", f"5-{X}"), 0, [0, 1, 2, 3], [0, 2, 4]),
             r"Sustituyendo, $x+2x-1=5$, así que $x=2$ e $y=3$. Las rectas se cortan justo en $(2,3)$.",
             puntos=[[2, 3, "$(2,3)$", "right"]]),
           E(r"Resuelve $\begin{cases}y=x-2\\x+y=4\end{cases}$ y compruébalo graficando.",
             SIS(("y=x-2", f"{X}-2"), 0, ("x+y=4", f"4-{X}"), 0, [0, 2, 4], [0, 2, 4]))),
    "05": (E(r"Resuelve $\begin{cases}y=x+3\\y=-2x+6\end{cases}$ por igualación y compruébalo en el gráfico.",
             SIS(("y=x+3", f"{X}+3"), 0, ("y=-2x+6", f"-2*{X}+6"), 0, [-1, 0, 1, 2], [0, 1, 2, 3]),
             r"$x+3=-2x+6$ da $x=1$ e $y=4$: el punto de corte es $(1,4)$.", puntos=[[1, 4, "$(1,4)$", "right"]]),
           E(r"Resuelve $\begin{cases}y=2x-3\\y=-x+3\end{cases}$ y compruébalo graficando.",
             SIS(("y=2x-3", f"2*{X}-3"), 0, ("y=-x+3", f"-{X}+3"), 0, [0, 1, 2, 3], [0, 1, 2, 3]))),
    "06": (E(r"Resuelve $\begin{cases}x+y=6\\x-y=2\end{cases}$ por reducción y compruébalo en el gráfico.",
             SIS(("x+y=6", f"6-{X}"), 0, ("x-y=2", f"{X}-2"), 0, [0, 2, 4, 6], [0, 2, 4, 6]),
             r"Sumando, $2x=8$: $x=4$ e $y=2$. Las rectas se cortan en $(4,2)$.", puntos=[[4, 2, "$(4,2)$", "above right"]]),
           E(r"Resuelve $\begin{cases}2x+y=5\\x-y=1\end{cases}$ y compruébalo graficando.",
             SIS(("2x+y=5", f"5-2*{X}"), 0, ("x-y=1", f"{X}-1"), 0, [0, 1, 2, 3], [0, 1, 2, 3]))),
    "07": (E(r"El plan A cobra \$2\,000 fijos más \$1\,000 por hora y el plan B \$4\,000 más \$500 por hora. "
             r"Grafica los costos (en miles) y encuentra cuándo cuestan lo mismo.",
             [C("A(x)=x+2", f"{X}+2", [0, 2, 4, 6], dom=[0, 8], col="A"),
              C(r"B(x)=\tfrac{1}{2}x+4", f"0.5*{X}+4", [0, 2, 4, 6], dom=[0, 8], col="B")],
             r"Las rectas se cortan en $(4,6)$: con $4$ horas ambos planes cuestan \$6\,000. Antes conviene A; después, B.",
             puntos=[[4, 6, "$(4,6)$", "above left"]]),
           E(r"Una vela de $10$ cm baja $1$ cm por hora y otra de $6$ cm baja $\tfrac{1}{2}$ cm por hora. Grafica los "
             r"largos y encuentra cuándo miden lo mismo.",
             [C("L_1(t)=10-t", f"10-{X}", [0, 4, 8, 10], dom=[0, 10], var="t", col="L_1"),
              C(r"L_2(t)=6-\tfrac{1}{2}t", f"6-0.5*{X}", [0, 4, 8, 10], dom=[0, 10], var="t", col="L_2")])),
}

# ------------------------------------------------------------------ 2M · Cambio porcentual constante
DATOS["2M-ALG-EXP"] = {
    "01": (E(r"Una cantidad de $16$ aumenta un $50\%$ cada año: $f(t)=16\cdot1{,}5^t$. Construye su gráfica.",
             [C(r"f(t)=16\cdot1{,}5^t", f"16*1.5^{X}", [0, 1, 2, 3, 4], r"16\cdot1{,}5^{x}", dom=[0, 4.3], var="t",
                trazo="curva")],
             r"El factor de cambio es $1{,}5$: cada valor de la tabla es el anterior por $1{,}5$. Los puntos no están "
             r"alineados, la gráfica es una curva que sube cada vez más rápido."),
           E(r"Una cantidad de $64$ disminuye un $25\%$ cada año: $g(t)=64\cdot0{,}75^t$. Construye su gráfica.",
             [C(r"g(t)=64\cdot0{,}75^t", f"64*0.75^{X}", [0, 1, 2, 3], dom=[0, 4], var="t", trazo="curva")])),
    "02": (E(r"Un capital de \$1\,000 crece un $10\%$ cada mes: $f(t)=1000\cdot1{,}1^t$. Construye su gráfica.",
             [C(r"f(t)=1000\cdot1{,}1^t", f"1000*1.1^{X}", [0, 1, 2, 3, 4], dom=[0, 4], var="t", trazo="curva")],
             r"Cada mes se suma el $10\%$ del valor anterior, por eso los aumentos crecen: $100$, $110$, $121$\dots",
             escala_libre=True),
           E(r"Un precio de \$500 baja un $20\%$ cada semana. Construye la gráfica de $p(t)=500\cdot0{,}8^t$.",
             [C(r"p(t)=500\cdot0{,}8^t", f"500*0.8^{X}", [0, 1, 2, 3], dom=[0, 3], var="t", trazo="curva")],
             escala_libre=True)),
    "03": (E(r"Una sucesión cumple $f(0)=8$ y $f(t+1)=f(t)+0{,}5\cdot f(t)$. Construye su gráfica.",
             [C(r"f(t)=8\cdot1{,}5^t", f"8*1.5^{X}", [0, 1, 2, 3], var="t", trazo="puntos")],
             r"Sumar la mitad es multiplicar por $1{,}5$. Como $t$ toma valores enteros, la gráfica son puntos sueltos."),
           E(r"Una sucesión cumple $f(0)=25$ y $f(t+1)=f(t)-0{,}2\cdot f(t)$. Construye su gráfica.",
             [C(r"f(t)=25\cdot0{,}8^t", f"25*0.8^{X}", [0, 1, 2, 3], var="t", trazo="puntos")])),
    "04": (E(r"Se invierten \$100 mil al $20\%$ de interés compuesto anual: $M(t)=100\cdot1{,}2^t$. Construye su gráfica.",
             [C(r"M(t)=100\cdot1{,}2^t", f"100*1.2^{X}", [0, 1, 2, 3, 4], dom=[0, 4], var="t", trazo="curva")],
             r"El monto no crece lo mismo cada año: los intereses también ganan intereses.", escala_libre=True),
           E(r"Se invierten \$200 mil al $10\%$ de interés compuesto anual. Construye la gráfica de "
             r"$M(t)=200\cdot1{,}1^t$.", [C(r"M(t)=200\cdot1{,}1^t", f"200*1.1^{X}", [0, 1, 2, 3], dom=[0, 3], var="t",
                                         trazo="curva")], escala_libre=True)),
    "05": (E(r"Construye en el mismo plano $f(t)=2^t$ y $g(t)=8\cdot\left(\tfrac{1}{2}\right)^t$.",
             [C("f(t)=2^t", f"2^{X}", [0, 1, 2, 3], dom=[0, 3.2], var="t", trazo="curva"),
              C(r"g(t)=8\cdot\left(\tfrac{1}{2}\right)^t", f"8*0.5^{X}", [0, 1, 2, 3], dom=[0, 3.2], var="t",
                trazo="curva")],
             r"Con factor mayor que $1$ la curva \textbf{crece}; con factor entre $0$ y $1$ \textbf{decrece}."),
           E(r"Construye la gráfica de $h(t)=81\cdot\left(\tfrac{1}{3}\right)^t$. ¿Crece o decrece?",
             [C(r"h(t)=81\cdot\left(\tfrac{1}{3}\right)^t", f"81*(1/3)^{X}", [0, 1, 2, 3, 4], dom=[0, 4], var="t",
                trazo="curva")], escala_libre=True)),
    "06": (E(r"Un cultivo tiene $50$ bacterias y se duplica cada hora: $B(t)=50\cdot2^t$. Construye su gráfica.",
             [C(r"B(t)=50\cdot2^t", f"50*2^{X}", [0, 1, 2, 3, 4], dom=[0, 4], var="t", trazo="curva")],
             r"En $4$ horas hay $800$ bacterias: el crecimiento exponencial se acelera.", escala_libre=True),
           E(r"Un auto de \$10 millones pierde el $20\%$ de su valor cada año: $V(t)=10\cdot0{,}8^t$. Construye la "
             r"gráfica.", [C(r"V(t)=10\cdot0{,}8^t", f"10*0.8^{X}", [0, 1, 2, 3], dom=[0, 3], var="t", trazo="curva")])),
}

# ------------------------------------------------------------------ 2M · Función cuadrática
def Q(f, expr, xs, sust=None, **k):
    return C(f, expr, xs, sust, trazo="curva", **k)


DATOS["2M-ALG-FCUAD"] = {
    "01": (E(r"Construye la gráfica de $f(x)=x^2$.", [Q("f(x)=x^2", f"{X}^2", [-2, -1, 0, 1, 2], r"{x}^2")],
             r"Números opuestos tienen la misma imagen: la curva es simétrica y sus ramas se abren hacia arriba "
             r"($a=1>0$). Es una \textbf{parábola}."),
           E(r"Construye la gráfica de $g(x)=-x^2$. ¿Hacia dónde se abren sus ramas?",
             [Q("g(x)=-x^2", f"-{X}^2", [-2, -1, 0, 1, 2])])),
    "02": (E(r"Construye la gráfica de $f(x)=x^2-4x+3$ y marca dónde corta al eje $Y$.",
             [Q("f(x)=x^2-4x+3", f"{X}^2-4*{X}+3", [0, 1, 2, 3, 4], r"{x}^2-4\cdot{x}+3")],
             r"Con $x=0$ queda $f(0)=c=3$: corta al eje $Y$ en $(0,3)$.", puntos=[[0, 3, "$(0,3)$", "left"]]),
           E(r"Construye la gráfica de $g(x)=-x^2+4x-1$ y marca dónde corta al eje $Y$.",
             [Q("g(x)=-x^2+4x-1", f"-{X}^2+4*{X}-1", [0, 1, 2, 3, 4])])),
    "03": (E(r"Construye la gráfica de $f(x)=x^2-4$ y marca sus intersecciones con el eje $X$.",
             [Q("f(x)=x^2-4", f"{X}^2-4", [-2, -1, 0, 1, 2], r"{x}^2-4")],
             r"Las raíces de $x^2-4=0$ son $x=-2$ y $x=2$: la parábola corta al eje $X$ en $(-2,0)$ y $(2,0)$.",
             puntos=[[-2, 0, "$(-2,0)$", "above left"], [2, 0, "$(2,0)$", "above right"]]),
           E(r"Construye la gráfica de $f(x)=x^2-2x-3$ y marca sus intersecciones con el eje $X$.",
             [Q("f(x)=x^2-2x-3", f"{X}^2-2*{X}-3", [-1, 0, 1, 2, 3])])),
    "04": (E(r"Construye la gráfica de $f(x)=x^2-2x+1$ y relaciónala con su discriminante.",
             [Q("f(x)=x^2-2x+1", f"{X}^2-2*{X}+1", [-1, 0, 1, 2, 3], r"{x}^2-2\cdot{x}+1")],
             r"$\Delta=(-2)^2-4\cdot1\cdot1=0$: la parábola solo \textbf{toca} al eje $X$, en $(1,0)$."),
           E(r"Construye la gráfica de $h(x)=x^2-x-2$. ¿Cuántas veces corta al eje $X$? Compáralo con su discriminante.",
             [Q("h(x)=x^2-x-2", f"{X}^2-{X}-2", [-2, -1, 0, 1, 2, 3])])),
    "05": (E(r"Construye la gráfica de $f(x)=x^2-4x+5$ y marca su vértice.",
             [Q("f(x)=x^2-4x+5", f"{X}^2-4*{X}+5", [0, 1, 2, 3, 4], r"{x}^2-4\cdot{x}+5")],
             r"$x_V=\dfrac{-b}{2a}=\dfrac{4}{2}=2$ y $f(2)=1$: el vértice es $(2,1)$. Conviene poner el vértice al centro "
             r"de la tabla.", puntos=[[2, 1, "$V(2,1)$", "below"]]),
           E(r"Construye la gráfica de $g(x)=-x^2+2x+3$ y marca su vértice.",
             [Q("g(x)=-x^2+2x+3", f"-{X}^2+2*{X}+3", [-1, 0, 1, 2, 3])])),
    "06": (E(r"Construye la gráfica de $f(x)=x^2+2x-3$ y dibuja su eje de simetría.",
             [Q("f(x)=x^2+2x-3", f"{X}^2+2*{X}-3", [-3, -2, -1, 0, 1], r"{x}^2+2\cdot{x}-3")],
             r"El eje de simetría es la recta $x=-1$: puntos a igual distancia de ella tienen la misma imagen.",
             extra=V(-1, -5, 2, "naranjo")),
           E(r"Construye la gráfica de $f(x)=x^2-6x+8$ y dibuja su eje de simetría.",
             [Q("f(x)=x^2-6x+8", f"{X}^2-6*{X}+8", [1, 2, 3, 4, 5])])),
    "07": (E(r"Construye la gráfica de $f(x)=-x^2+4x$ y lee su valor máximo.",
             [Q("f(x)=-x^2+4x", f"-{X}^2+4*{X}", [0, 1, 2, 3, 4], r"-{x}^2+4\cdot{x}")],
             r"Como $a<0$, el vértice $(2,4)$ es el punto más alto: el \textbf{valor máximo} es $4$.",
             puntos=[[2, 4, "$(2,4)$", "above"]]),
           E(r"Construye la gráfica de $g(x)=x^2+2x$ y lee su valor mínimo.",
             [Q("g(x)=x^2+2x", f"{X}^2+2*{X}", [-3, -2, -1, 0, 1])])),
    "08": (E(r"Construye la gráfica de $f(x)=x^2-3$ y lee su recorrido.",
             [Q("f(x)=x^2-3", f"{X}^2-3", [-2, -1, 0, 1, 2], r"{x}^2-3")],
             r"La curva nunca baja de $y=-3$: $\mathrm{Rec}\,f=[-3,+\infty[$. El dominio son todos los reales.",
             extra=H(-3, -3, 3, "naranjo")),
           E(r"Construye la gráfica de $g(x)=-x^2+2$ y lee su recorrido.",
             [Q("g(x)=-x^2+2", f"-{X}^2+2", [-2, -1, 0, 1, 2])])),
    "09": (E(r"Construye en el mismo plano $f(x)=2x^2$ y $g(x)=\tfrac{1}{2}x^2$.",
             [Q("f(x)=2x^2", f"2*{X}^2", [-2, -1, 0, 1, 2], r"2\cdot{x}^2"),
              Q(r"g(x)=\tfrac{1}{2}x^2", f"0.5*{X}^2", [-2, -1, 0, 1, 2])],
             r"Con $|a|>1$ la parábola es más \textbf{cerrada}; con $0<|a|<1$, más \textbf{abierta}."),
           E(r"Construye la gráfica de $h(x)=-2x^2$. ¿Es más abierta o más cerrada que $y=-x^2$?",
             [Q("h(x)=-2x^2", f"-2*{X}^2", [-2, -1, 0, 1, 2])])),
    "10": (E(r"Construye la gráfica de $f(x)=(x-1)^2-2$.",
             [Q("f(x)=(x-1)^2-2", f"({X}-1)^2-2", [-1, 0, 1, 2, 3], r"\left({x}-1\right)^2-2")],
             r"En la forma canónica se lee el vértice: $(h,k)=(1,-2)$. La parábola es $y=x^2$ trasladada $1$ a la "
             r"derecha y $2$ hacia abajo.", puntos=[[1, -2, "$V(1,-2)$", "below"]]),
           E(r"Construye la gráfica de $g(x)=-(x+1)^2+3$.", [Q("g(x)=-(x+1)^2+3", f"-({X}+1)^2+3", [-3, -2, -1, 0, 1])])),
    "11": (E(r"Una pelota se lanza hacia arriba y su altura es $h(t)=-t^2+4t$ (metros, segundos). Construye su gráfica.",
             [Q("h(t)=-t^2+4t", f"-{X}^2+4*{X}", [0, 1, 2, 3, 4], r"-{x}^2+4\cdot{x}", dom=[0, 4], var="t")],
             r"La altura máxima es $4$ m a los $2$ s (el vértice) y la pelota vuelve al suelo a los $4$ s."),
           E(r"Un rectángulo de perímetro $12$ cm tiene área $A(x)=x(6-x)$. Construye la gráfica y lee el área máxima.",
             [Q("A(x)=x(6-x)", f"{X}*(6-{X})", [0, 1, 2, 3, 4, 5, 6], dom=[0, 6])])),
}

# ------------------------------------------------------------------ 2M · Función inversa
def INV(f, ef, xf, g, eg, xg, **k):
    return [C(f, ef, xf, **k), C(g, eg, xg, **k)]


DATOS["2M-ALG-INV"] = {
    "01": (E(r"Construye en el mismo plano $f(x)=2x+1$ y su inversa $f^{-1}(x)=\tfrac{x-1}{2}$.",
             INV("f(x)=2x+1", f"2*{X}+1", [-1, 0, 1, 2], r"f^{-1}(x)=\tfrac{x-1}{2}", f"({X}-1)/2", [-1, 1, 3, 5]),
             r"La máquina $f^{-1}$ deshace lo que hace $f$: los pares se \textbf{intercambian}. Las gráficas son "
             r"simétricas respecto de la recta $y=x$ (punteada).", extra=ID),
           E(r"Construye en el mismo plano $f(x)=x+3$ y su inversa $f^{-1}(x)=x-3$.",
             INV("f(x)=x+3", f"{X}+3", [-3, -1, 0, 1], r"f^{-1}(x)=x-3", f"{X}-3", [0, 2, 3, 4]), extra=ID)),
    "08": (E(r"Construye la gráfica de $f(x)=3x-1$ y lee la imagen de $1$ y la preimagen de $5$.",
             [C("f(x)=3x-1", f"3*{X}-1", [0, 1, 2], r"3\cdot{x}-1")],
             r"$f(1)=2$: subiendo desde $x=1$. La preimagen de $5$ es $x=2$, porque $(2,5)$ está en la recta.",
             puntos=[[1, 2, "$(1,2)$", "right"], [2, 5, "$(2,5)$", "right"]]),
           E(r"Construye la gráfica de $f(x)=\tfrac{1}{2}x+1$ y lee la preimagen de $3$.",
             [C(r"f(x)=\tfrac{1}{2}x+1", f"0.5*{X}+1", [-2, 0, 2, 4])])),
    "02": (E(r"Completa las tablas de $f(x)=x+2$ y de su inversa y grafica ambas.",
             INV("f(x)=x+2", f"{X}+2", [-2, 0, 1, 2], r"f^{-1}(x)=x-2", f"{X}-2", [0, 2, 3, 4]),
             r"Cada par $(a,b)$ de $f$ aparece como $(b,a)$ en $f^{-1}$: la tabla de la inversa es la de $f$ con las "
             r"columnas cambiadas.", extra=ID),
           E(r"Completa las tablas de $f(x)=2x$ y de su inversa $f^{-1}(x)=\tfrac{x}{2}$ y grafica ambas.",
             INV("f(x)=2x", f"2*{X}", [-1, 0, 1, 2], r"f^{-1}(x)=\tfrac{x}{2}", f"{X}/2", [-2, 0, 2, 4]), extra=ID)),
    "03": (E(r"Grafica $f(x)=2x-2$ y su inversa reflejando sobre la recta $y=x$.",
             INV("f(x)=2x-2", f"2*{X}-2", [0, 1, 2, 3], r"f^{-1}(x)=\tfrac{x+2}{2}", f"({X}+2)/2", [-2, 0, 2, 4]),
             r"Para reflejar, basta intercambiar las coordenadas de cada punto: $(3,4)$ pasa a $(4,3)$.", extra=ID),
           E(r"Grafica $f(x)=3x$ y su inversa $f^{-1}(x)=\tfrac{x}{3}$.",
             INV("f(x)=3x", f"3*{X}", [-1, 0, 1, 2], r"f^{-1}(x)=\tfrac{x}{3}", f"{X}/3", [-3, 0, 3, 6]), extra=ID)),
    "04": (E(r"Grafica $f(x)=3x-3$ y su inversa $f^{-1}(x)=\tfrac{x+3}{3}$.",
             INV("f(x)=3x-3", f"3*{X}-3", [0, 1, 2, 3], r"f^{-1}(x)=\tfrac{x+3}{3}", f"({X}+3)/3", [-3, 0, 3, 6]),
             r"Despejando $x$ en $y=3x-3$ se obtiene $x=\tfrac{y+3}{3}$. Las dos rectas se cortan sobre $y=x$, en "
             r"$\left(\tfrac{3}{2},\tfrac{3}{2}\right)$.", extra=ID),
           E(r"Grafica $f(x)=-2x+4$ y su inversa $f^{-1}(x)=\tfrac{4-x}{2}$.",
             INV("f(x)=-2x+4", f"-2*{X}+4", [0, 1, 2, 3], r"f^{-1}(x)=\tfrac{4-x}{2}", f"(4-{X})/2", [-2, 0, 2, 4]),
             extra=ID)),
    "05": (E(r"Grafica $f(x)=\tfrac{1}{2}x+1$ y $g(x)=2x-2$ y comprueba que son inversas.",
             INV(r"f(x)=\tfrac{1}{2}x+1", f"0.5*{X}+1", [-2, 0, 2, 4], "g(x)=2x-2", f"2*{X}-2", [0, 1, 2, 3]),
             r"$g(f(x))=2\left(\tfrac{1}{2}x+1\right)-2=x$. En el gráfico, las rectas son simétricas respecto de $y=x$.",
             extra=ID),
           E(r"Grafica $f(x)=x-4$ y $g(x)=x+4$. ¿Son inversas?",
             INV("f(x)=x-4", f"{X}-4", [0, 2, 4, 6], "g(x)=x+4", f"{X}+4", [-4, -2, 0, 2]), extra=ID)),
    "06": (E(r"Grafica $f(x)=x^2$ con $x\ge0$ y su inversa $f^{-1}(x)=\sqrt{x}$.",
             [C(r"f(x)=x^2,\ x\ge0", f"{X}^2", [0, 1, 2, 3], dom=[0, 3.2], trazo="curva", col="f(x)"),
              C(r"f^{-1}(x)=\sqrt{x}", f"sqrt({X})", [0, 1, 4, 9], dom=[0, 10], trazo="curva")],
             r"Se restringe el dominio a $x\ge0$ para que $f$ sea inyectiva. La raíz cuadrada es la mitad de la "
             r"parábola reflejada sobre $y=x$.", extra=ID),
           E(r"Grafica $f(x)=x^2+1$ con $x\ge0$ y su inversa $f^{-1}(x)=\sqrt{x-1}$.",
             [C(r"f(x)=x^2+1,\ x\ge0", f"{X}^2+1", [0, 1, 2], dom=[0, 2.3], trazo="curva", col="f(x)"),
              C(r"f^{-1}(x)=\sqrt{x-1}", f"sqrt({X}-1)", [1, 2, 5], dom=[1, 6], trazo="curva")], extra=ID)),
    "07": (E(r"Un taller cobra $P(n)=2n+1$ miles de pesos por $n$ horas. Grafica $P$ y su inversa, que da las horas "
             r"según el precio.",
             INV("P(n)=2n+1", f"2*{X}+1", [0, 1, 2, 3], r"P^{-1}(x)=\tfrac{x-1}{2}", f"({X}-1)/2", [1, 3, 5, 7], dom=[0, 8]),
             r"Con \$7\,000 se pagan $P^{-1}(7)=3$ horas: el punto $(7,3)$ de la inversa es el $(3,7)$ de $P$.", extra=ID),
           E(r"Un ciclista recorre $d(t)=3t$ km en $t$ horas. Grafica $d$ y su inversa $t(d)=\tfrac{d}{3}$.",
             INV("d(t)=3t", f"3*{X}", [0, 1, 2], r"d^{-1}(x)=\tfrac{x}{3}", f"{X}/3", [0, 3, 6], dom=[0, 7]), extra=ID)),
}

# ------------------------------------------------------------------ 3M · Función exponencial
DATOS["3M-ALG-FEXP"] = {
    "01": (E(r"Construye la gráfica de $f(x)=2^x$.", [Q("f(x)=2^x", f"2^{X}", [-2, -1, 0, 1, 2, 3], r"2^{{x}}")],
             r"Para $x$ negativos las imágenes son fracciones ($2^{-1}=\tfrac{1}{2}$), pero nunca $0$ ni negativas. "
             r"La curva pasa por $(0,1)$."),
           E(r"Construye la gráfica de $g(x)=3^x$.", [Q("g(x)=3^x", f"3^{X}", [-1, 0, 1, 2])])),
    "02": (E(r"Construye la gráfica de $f(x)=\left(\tfrac{1}{2}\right)^x$ y dibuja su asíntota.",
             [Q(r"f(x)=\left(\tfrac{1}{2}\right)^x", f"0.5^{X}", [-3, -2, -1, 0, 1, 2])],
             r"La curva \textbf{decrece} y se acerca cada vez más al eje $X$ sin tocarlo: la recta $y=0$ es su "
             r"\textbf{asíntota}."),
           E(r"Construye la gráfica de $g(x)=\left(\tfrac{1}{3}\right)^x$. ¿Es creciente o decreciente?",
             [Q(r"g(x)=\left(\tfrac{1}{3}\right)^x", f"(1/3)^{X}", [-2, -1, 0, 1])])),
    "03": (E(r"Construye la gráfica de $f(x)=2^x+1$ y compárala con $y=2^x$.",
             [Q("f(x)=2^x+1", f"2^{X}+1", [-2, -1, 0, 1, 2], r"2^{{x}}+1"),
              Q("y=2^x", f"2^{X}", [], tabla=False, color="gris")],
             r"Sumar $1$ sube toda la curva una unidad: ahora pasa por $(0,2)$ y su asíntota es $y=1$.",
             extra=H(1, -3, 3, "naranjo")),
           E(r"Construye la gráfica de $g(x)=2^{x-1}$. ¿Hacia dónde se trasladó respecto de $y=2^x$?",
             [Q("g(x)=2^{x-1}", f"2^({X}-1)", [-1, 0, 1, 2, 3])])),
    "04": (E(r"Resuelve gráficamente $2^x=8$.",
             [Q("y=2^x", f"2^{X}", [0, 1, 2, 3], r"2^{{x}}", col="y"), C("y=8", "8", [], tabla=False)],
             r"Las gráficas de $y=2^x$ e $y=8$ se cortan en $(3,8)$: la solución es $x=3$.",
             puntos=[[3, 8, "$(3,8)$", "left"]], escala_libre=True),
           E(r"Resuelve gráficamente $3^x=9$.",
             [Q("y=3^x", f"3^{X}", [-1, 0, 1, 2], col="y"), C("y=9", "9", [], tabla=False)], escala_libre=True)),
    "05": (E(r"Una función exponencial cumple $f(0)=3$ y $f(1)=6$. Reconstruye $f$ y grafícala.",
             [Q(r"f(x)=3\cdot2^x", f"3*2^{X}", [-1, 0, 1, 2], r"3\cdot2^{{x}}")],
             r"$C=f(0)=3$ y el factor es $\tfrac{6}{3}=2$: $f(x)=3\cdot2^x$.", escala_libre=True),
           E(r"Una función exponencial cumple $f(0)=4$ y $f(1)=2$. Reconstruye $f$ y grafícala.",
             [Q(r"f(x)=4\cdot\left(\tfrac{1}{2}\right)^x", f"4*0.5^{X}", [-1, 0, 1, 2])])),
    "06": (E(r"Una población de $100$ crece un $20\%$ anual: $Q(t)=100\cdot1{,}2^t$. Construye su gráfica.",
             [Q(r"Q(t)=100\cdot1{,}2^t", f"100*1.2^{X}", [0, 1, 2, 3], dom=[0, 3], var="t")],
             r"El factor $a=1{,}2$ es mayor que $1$: crecimiento.", escala_libre=True),
           E(r"Un medicamento de $200$ mg se elimina un $10\%$ por hora: $Q(t)=200\cdot0{,}9^t$. Construye la gráfica.",
             [Q(r"Q(t)=200\cdot0{,}9^t", f"200*0.9^{X}", [0, 1, 2, 3], dom=[0, 3], var="t")], escala_libre=True)),
    "07": (E(r"Construye la gráfica de $f(x)=e^x$ (con $e\approx2{,}72$).",
             [Q("f(x)=e^x", f"exp({X})", [-1, 0, 1, 2])],
             r"Los valores se aproximan con calculadora: $e^{-1}\approx0{,}37$ y $e^2\approx7{,}39$. La curva queda "
             r"entre las de $2^x$ y $3^x$.", escala_libre=True),
           E(r"Una sustancia de $80$ g tiene vida media de $2$ años: $Q(t)=80\cdot\left(\tfrac{1}{2}\right)^{t/2}$. "
             r"Construye la gráfica.",
             [Q(r"Q(t)=80\cdot\left(\tfrac{1}{2}\right)^{t/2}", f"80*0.5^({X}/2)", [0, 2, 4, 6], dom=[0, 6], var="t")],
             escala_libre=True)),
}

# ------------------------------------------------------------------ 3M · Función logarítmica
LOG2 = f"ln({X})/ln(2)"
DATOS["3M-ALG-LOG"] = {
    "01": (E(r"Construye la gráfica de $f(x)=\log_2x$.",
             [Q(r"f(x)=\log_2x", LOG2, ["1/4", "1/2", 1, 2, 4, 8], dom=[0.2, 9])],
             r"Conviene elegir potencias de $2$ para $x$: $\log_2 8=3$ porque $2^3=8$. Solo existen logaritmos de "
             r"números positivos, así que la curva vive a la derecha del eje $Y$."),
           E(r"Construye la gráfica de $g(x)=\log_3x$.",
             [Q(r"g(x)=\log_3x", f"ln({X})/ln(3)", ["1/3", 1, 3, 9], dom=[0.2, 10])])),
    "02": (E(r"Construye la gráfica de $f(x)=\log_{1/2}x$.",
             [Q(r"f(x)=\log_{1/2}x", f"-{LOG2}", ["1/4", "1/2", 1, 2, 4], dom=[0.15, 5])],
             r"Con base entre $0$ y $1$ la función es \textbf{decreciente}. Todas las funciones $\log_a x$ pasan por "
             r"$(1,0)$ y tienen asíntota $x=0$."),
           E(r"Construye la gráfica de $g(x)=\log_{10}x$.",
             [Q(r"g(x)=\log_{10}x", f"ln({X})/ln(10)", ["1/10", 1, 10], dom=[0.08, 11])], escala_libre=True)),
    "03": (E(r"Construye en el mismo plano $f(x)=\log_2x$ y $g(x)=\log_2(2x)$.",
             [Q(r"f(x)=\log_2x", LOG2, ["1/2", 1, 2, 4], dom=[0.2, 5]),
              Q(r"g(x)=\log_2(2x)", f"ln(2*{X})/ln(2)", ["1/2", 1, 2, 4], dom=[0.2, 5])],
             r"Por la propiedad del producto, $\log_2(2x)=1+\log_2x$: la curva de $g$ es la de $f$ una unidad más arriba."),
           E(r"Construye la gráfica de $h(x)=\log_2(x^2)$ para $x>0$ y compárala con $2\log_2x$.",
             [Q(r"h(x)=\log_2(x^2)", f"2*{LOG2}", ["1/2", 1, 2, 4], dom=[0.3, 5])])),
    "04": (E(r"Usa el cambio de base para construir la gráfica de $f(x)=\log_4x=\dfrac{\log_2x}{2}$.",
             [Q(r"f(x)=\log_4x", f"ln({X})/ln(4)", ["1/4", 1, 4, 16], dom=[0.15, 17])],
             r"$\log_4 16=\dfrac{\log_2 16}{\log_2 4}=\dfrac{4}{2}=2$.", escala_libre=True),
           E(r"Construye la gráfica de $g(x)=\ln x$ (usa calculadora y aproxima a dos decimales).",
             [Q(r"g(x)=\ln x", f"ln({X})", ["1/2", 1, 2, 4], dom=[0.2, 5])])),
    "05": (E(r"Construye la gráfica de $f(x)=\log_2(x+2)$ y dibuja su asíntota.",
             [Q(r"f(x)=\log_2(x+2)", f"ln({X}+2)/ln(2)", ["-3/2", -1, 0, 2], dom=[-1.85, 3])],
             r"Es $y=\log_2x$ trasladada $2$ unidades a la izquierda: su asíntota es $x=-2$.",
             extra=V(-2, -2, 3, "naranjo"), xr=[-3, 3]),
           E(r"Construye la gráfica de $g(x)=\log_2x+1$.", [Q(r"g(x)=\log_2x+1", f"{LOG2}+1", ["1/2", 1, 2, 4],
                                                                dom=[0.2, 5])])),
    "06": (E(r"Construye la gráfica de $f(x)=\log_2(x-1)$; marca su asíntota y su intersección con el eje $X$.",
             [Q(r"f(x)=\log_2(x-1)", f"ln({X}-1)/ln(2)", ["3/2", 2, 3, 5], dom=[1.15, 6])],
             r"$\mathrm{Dom}\,f=\left]1,+\infty\right[$ y la asíntota es $x=1$. Corta al eje $X$ en $(2,0)$.",
             extra=V(1, -2, 3, "naranjo"), puntos=[[2, 0, "$(2,0)$", "below right"]]),
           E(r"Construye la gráfica de $g(x)=\log_3(x+1)$ y marca su asíntota.",
             [Q(r"g(x)=\log_3(x+1)", f"ln({X}+1)/ln(3)", ["-2/3", 0, 2, 8], dom=[-0.85, 9])])),
    "07": (E(r"Resuelve gráficamente $\log_2x=3$.",
             [Q(r"y=\log_2x", LOG2, ["1/2", 1, 2, 4, 8], dom=[0.2, 9], col="y"), C("y=3", "3", [], tabla=False)],
             r"Las gráficas se cortan en $(8,3)$: $x=8$, porque $2^3=8$.", puntos=[[8, 3, "$(8,3)$", "below right"]]),
           E(r"Resuelve gráficamente $\log_3x=2$.",
             [Q(r"y=\log_3x", f"ln({X})/ln(3)", ["1/3", 1, 3, 9], dom=[0.2, 10], col="y"), C("y=2", "2", [], tabla=False)])),
    "08": (E(r"El nivel de sonido es $L(x)=10\log_{10}x$ (en decibeles, con $x$ veces la intensidad de referencia). "
             r"Construye su gráfica.",
             [Q(r"L(x)=10\log_{10}x", f"10*ln({X})/ln(10)", [1, 10, 100], dom=[0.5, 100])],
             r"Multiplicar la intensidad por $10$ solo suma $10$ dB: eso es una \textbf{escala logarítmica}.",
             escala_libre=True),
           E(r"La magnitud de un sismo crece con el logaritmo de su energía: $M(x)=\log_{10}x$. Construye la gráfica "
             r"para $x=1$, $10$, $100$ y $1000$.",
             [Q(r"M(x)=\log_{10}x", f"ln({X})/ln(10)", [1, 10, 100, 1000], dom=[0.5, 1000])], escala_libre=True)),
}

# ------------------------------------------------------------------ 4M · Funciones potencia
def P3(c):
    return f"({X})*({X})*({X})" if c == 3 else f"({X})*({X})*({X})*({X})"


DATOS["4M-ALG-POT"] = {
    "01": (E(r"Evalúa $f(x)=2x^2$ y construye su gráfica.", [Q("f(x)=2x^2", f"2*{X}^2", [-2, -1, 0, 1, 2], r"2\cdot{x}^2")],
             r"$f(-2)=2\cdot4=8$: el exponente se aplica antes de multiplicar por $a$."),
           E(r"Evalúa $g(x)=\tfrac{1}{2}x^3$ y construye su gráfica.",
             [Q(r"g(x)=\tfrac{1}{2}x^3", f"0.5*{P3(3)}", [-2, -1, 0, 1, 2])])),
    "02": (E(r"Construye la gráfica de $f(x)=x^4$.", [Q("f(x)=x^4", P3(4), [-2, -1, 0, 1, 2], r"{x}^4")],
             r"Con exponente par, $f(-x)=f(x)$: la curva es simétrica respecto del eje $Y$ y nunca baja de $0$.",
             escala_libre=True),
           E(r"Construye la gráfica de $g(x)=-x^2$.", [Q("g(x)=-x^2", f"-{X}^2", [-2, -1, 0, 1, 2])])),
    "03": (E(r"Construye la gráfica de $f(x)=-x^3$.", [Q("f(x)=-x^3", f"-{P3(3)}", [-2, -1, 0, 1, 2], r"-{x}^3")],
             r"Con exponente impar, $f(-x)=-f(x)$: la curva es simétrica respecto del origen. Con $a<0$ decrece.",
             escala_libre=True),
           E(r"Construye la gráfica de $g(x)=x^3$.", [Q("g(x)=x^3", P3(3), [-2, -1, 0, 1, 2])], escala_libre=True)),
    "04": (E(r"Construye la gráfica de $f(x)=x^{-1}=\tfrac{1}{x}$.",
             [Q(r"f(x)=\tfrac{1}{x}", f"1/{X}", [-2, -1, "-1/2", "1/2", 1, 2], r"\dfrac{1}{{x}}", dom=[-4, -0.25]),
              Q(r"f(x)=\tfrac{1}{x}", f"1/{X}", [], dom=[0.25, 4], tabla=False, ley=False)],
             r"$x=0$ no tiene imagen: la gráfica tiene dos ramas y se acerca a los ejes sin tocarlos "
             r"(asíntotas $x=0$ e $y=0$).", xr=[-4, 4], yr=[-4, 4]),
           E(r"Construye la gráfica de $g(x)=x^{-2}=\tfrac{1}{x^2}$.",
             [Q(r"g(x)=\tfrac{1}{x^2}", f"1/{X}^2", [-2, -1, "-1/2", "1/2", 1, 2], dom=[-4, -0.45]),
              Q(r"g(x)=\tfrac{1}{x^2}", f"1/{X}^2", [], dom=[0.45, 4], tabla=False, ley=False)], xr=[-4, 4], yr=[-1, 5])),
    "05": (E(r"Construye la gráfica de $f(x)=2x^3$ y compárala con $y=x^3$.",
             [Q("f(x)=2x^3", f"2*{P3(3)}", ["-3/2", -1, 0, 1, "3/2"], r"2\cdot{x}^3"),
              Q("y=x^3", P3(3), [], tabla=False, color="gris")],
             r"Multiplicar por $a=2$ \textbf{estira} la curva verticalmente: cada imagen se duplica.", escala_libre=True),
           E(r"Construye la gráfica de $g(x)=-\tfrac{1}{2}x^4$.",
             [Q(r"g(x)=-\tfrac{1}{2}x^4", f"-0.5*{P3(4)}", [-2, -1, 0, 1, 2])], escala_libre=True)),
    "06": (E(r"Construye en el mismo plano $f(x)=x^2$ y $g(x)=x^3$ y compara sus simetrías.",
             [Q("f(x)=x^2", f"{X}^2", [-2, -1, 0, 1, 2]), Q("g(x)=x^3", P3(3), [-2, -1, 0, 1, 2])],
             r"$f$ es \textbf{par} (simétrica respecto del eje $Y$) y $g$ es \textbf{impar} (simétrica respecto del "
             r"origen). Ambas pasan por $(0,0)$ y $(1,1)$.", escala_libre=True),
           E(r"Construye la gráfica de $h(x)=-2x^2$ e indica si es par o impar.",
             [Q("h(x)=-2x^2", f"-2*{X}^2", [-2, -1, 0, 1, 2])])),
    "07": (E(r"Construye la gráfica de $f(x)=(x-1)^3+2$.",
             [Q("f(x)=(x-1)^3+2", f"({X}-1)*({X}-1)*({X}-1)+2", [-1, 0, 1, 2, 3], r"\left({x}-1\right)^3+2")],
             r"Es $y=x^3$ trasladada $1$ a la derecha y $2$ hacia arriba: el centro de simetría pasa de $(0,0)$ a $(1,2)$.",
             puntos=[[1, 2, "$(1,2)$", "right"]], escala_libre=True),
           E(r"Construye la gráfica de $g(x)=(x+1)^2-3$.", [Q("g(x)=(x+1)^2-3", f"({X}+1)^2-3", [-3, -2, -1, 0, 1])])),
    "08": (E(r"El área de un cuadrado de lado $\ell$ es $A(\ell)=\ell^2$. Construye su gráfica.",
             [Q(r"A(\ell)=\ell^2", f"{X}^2", [0, 1, 2, 3, 4], r"{x}^2", dom=[0, 4], var=r"\ell")],
             r"Solo tiene sentido para $\ell\ge0$. Al duplicar el lado, el área se multiplica por $2^2=4$.",
             escala_libre=True),
           E(r"El volumen de un cubo de arista $a$ es $V(a)=a^3$. Construye su gráfica.",
             [Q("V(a)=a^3", P3(3), [0, 1, 2, 3], dom=[0, 3], var="a")], escala_libre=True)),
}


def carpeta(cod):
    for eje in ("algebra",):
        for c in json.load(open(os.path.join(RAIZ, "curriculo", f"{eje}.json"), encoding="utf-8"))["contenidos"]:
            if c["id"] == cod:
                return c["carpeta"]
    raise KeyError(cod)


RESPUESTAS = {  # respuesta escrita de cada práctica que pide calcular o responder (solucionario; pedido del docente, 08-12-2026)
    '1M-ALG-RECTA-03': r'negativa: $m=\dfrac{2-4}{2-(-2)}=-\dfrac12$',
    '2M-ALG-EXP-05': r'decrece (la base $\tfrac13$ es menor que $1$)',
    '2M-ALG-FCUAD-01': r'hacia abajo ($a=-1<0$)',
    '2M-ALG-FCUAD-09': r'más cerrada ($|-2|>|-1|$)',
    '2M-ALG-INV-05': r'sí: $g(f(x))=(x-4)+4=x$; son simétricas respecto de $y=x$',
    '3M-ALG-FEXP-02': r'decreciente (la base $\tfrac13$ es menor que $1$)',
    '3M-ALG-FEXP-03': r'una unidad hacia la derecha',
    '8B-ALG-AFIN-01': r'en $(0,3)$',
    '8B-ALG-AFIN-03': r'creciente ($m=3>0$)',
    '8B-ALG-AFIN-05': r'sí: $f(0)=0$',
    '1M-ALG-RECTA-02': r'$\overline{PQ}=\sqrt{6^2+8^2}=10$',
    '2M-ALG-FCUAD-04': r'corta $2$ veces el eje $X$ (en $x=-1$ y $x=2$); $\Delta=1+8=9>0$',
}


def main():
    total = 0
    for cod, temas in DATOS.items():
        bloques = []
        for n, (ej, pr) in sorted(temas.items()):
            if f"{cod}-{n}" in RESPUESTAS:
                pr = dict(pr, comentario=r"\par\smallskip\textbf{Respuesta:} " + RESPUESTAS[f"{cod}-{n}"] + ".")
            b = {"subtema": f"{cod}-{n}", "ejemplo": ej, "practica": pr}
            errs = GR.revisar(b)
            assert not errs, (cod, n, errs)
            bloques.append(b)
        ruta = os.path.join(RAIZ, carpeta(cod), "graficas.json")
        json.dump({"contenido": cod, "nota": "Construcción de gráficas (herramientas/graficas.py). Generado por "
                   "herramientas/fabricas/figuras/graficas_funciones.py: editar allí.", "bloques": bloques},
                  open(ruta, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        total += len(bloques)
        print(f"{cod}: {len(bloques)} temas -> {os.path.relpath(ruta, RAIZ)}")
    print(f"{total} temas con construcción de gráficas")


if __name__ == "__main__":
    main()
