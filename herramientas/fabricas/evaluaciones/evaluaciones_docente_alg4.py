"""Preguntas de las guías de alternativas del docente: función logarítmica, funciones y función exponencial
(formato y verificación en evaluaciones_docente_datos.py). Estas guías ya traían clave, habilidad y dificultad."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math

from evaluaciones_docente_alg2 import graf
from evaluaciones_docente_datos import AR, MO, Q, RE, RP, fig

LG, FU, FX = "3M-ALG-LOG", "8B-ALG-FUN", "3M-ALG-FEXP"
K1 = "Guía de alternativas Función logarítmica"
K2 = "Guía de alternativas Funciones"
K3 = "Guía de ejercitación Función exponencial"

# ------------------------------------------------------------------------------------- función logarítmica
Q(LG, "01", "B", RE, r"¿Cuál es la forma logarítmica equivalente a $2^5=32$?", [r"$\log_5 32=2$", r"$\log_2 32=5$", r"$\log_{32}2=5$", r"$\log_2 5=32$"], 1,
  ["intercambia base y exponente", "", "intercambia base y argumento", "intercambia argumento y resultado"], K1, ok=2 ** 5 == 32)
Q(LG, "01", "B", AR, r"¿Cuál de las siguientes expresiones NO está definida en los números reales?",
  [r"$\log_3 1$", r"$\log_{1/2}8$", r"$\log_{10}0{,}01$", r"$\log_4(-16)$"], 3, ["vale $0$", "vale $-3$", "vale $-2$", ""], K1, manual=True)
Q(LG, "01", "B", RP, r"¿Cuál es el valor de $\log_3 81$?", ["$4$", "$3$", "$27$", r"$\dfrac{1}{4}$"], 0,
  ["", "da la base", "divide $81$ por $3$", "invierte el resultado"], K1, v=["4", "3", "27", "R(1,4)"], ans="log(81,3)")
Q(LG, "01", "M", RP, r"¿Cuál es el valor de $\log_5\left(\dfrac{1}{125}\right)$?", ["$3$", "$-5$", "$-3$", r"$\dfrac{1}{3}$"], 2,
  ["olvida el signo del recíproco", "da la base con signo", "", "invierte el resultado"], K1, v=["3", "-5", "-3", "R(1,3)"], ans="log(R(1,125),5)")
Q(LG, "01", "B", AR, r"En la igualdad $\log_a b=c$, ¿cuál afirmación es correcta?",
  ["$a$ puede ser cualquier número real.", r"$a>0$, $a\neq 1$ y $b>0$.", "$b$ puede ser cero si $c$ es negativo.", "$c$ debe ser siempre positivo."], 1,
  ["la base debe ser positiva y distinta de $1$", "", "el argumento nunca es cero", "$c$ puede ser cualquier real"], K1, manual=True)
Q(LG, "03", "M", RP, r"¿Cuál es el valor de $\log_2 8+\log_2 4$?", ["$4$", "$6$", "$5$", "$12$"], 2,
  ["se equivoca en un logaritmo", "multiplica $3\\cdot 2$", "", "suma los argumentos"], K1, v=["4", "6", "5", "12"], ans="log(32,2)")
Q(LG, "03", "M", RE, r"¿Qué expresión es equivalente a $\log_3\left(\dfrac{x^2}{y}\right)$, con $x>0$ e $y>0$?",
  [r"$2\log_3x-\log_3y$", r"$2\log_3x+\log_3y$", r"$\log_3x-2\log_3y$", r"$\dfrac{2\log_3x}{\log_3y}$"], 0,
  ["", "suma en vez de restar", "pone el exponente en el término equivocado", "divide los logaritmos"], K1,
  v=["2*log(x)-log(y)", "2*log(x)+log(y)", "log(x)-2*log(y)", "2*log(x)/log(y)"], ans="log(x**2/y)")
Q(LG, "03", "M", AR, r"¿Cuál de las siguientes igualdades es incorrecta en general?",
  [r"$\log_a(MN)=\log_aM+\log_aN$", r"$\log_a\left(\dfrac{M}{N}\right)=\log_aM-\log_aN$", r"$\log_a\left(M^k\right)=k\log_aM$", r"$\log_a(M+N)=\log_aM+\log_aN$"], 3,
  ["es la propiedad del producto", "es la propiedad del cociente", "es la propiedad de la potencia", ""], K1, manual=True)
Q(LG, "03", "M", RE, r"¿Cuál es la forma condensada de $2\log_5x+\log_5y$?", [r"$\log_5(2xy)$", r"$\log_5\left(x^2y\right)$", r"$\log_5\left(xy^2\right)$", r"$2\log_5(xy)$"], 1,
  ["multiplica el $2$ en vez de elevar", "", "eleva la variable equivocada", "aplica el $2$ a los dos factores"], K1,
  v=["log(2*x*y)", "log(x**2*y)", "log(x*y**2)", "2*log(x*y)"], ans="2*log(x)+log(y)")
Q(LG, "04", "B", RP, r"¿Cuál es el valor de $\ln\left(e^{-4}\right)$?", [r"$e^{-4}$", "$4$", "$-4$", r"$-e^4$"], 2,
  ["no aplica el logaritmo", "olvida el signo", "", "mezcla exponencial y logaritmo"], K1, manual=True)
Q(LG, "06", "M", RE, r"¿Cuál es el dominio de $f(x)=\log_2(x-3)$?", [r"$\left]3,+\infty\right[$", r"$\left]-\infty,3\right[$", r"$\left[3,+\infty\right[$", r"$\mathbb{R}$"], 0,
  ["", "invierte el sentido", "incluye el $3$", "olvida la restricción"], K1, manual=True)
Q(LG, "06", "M", RE, r"¿Cuál es la asíntota vertical de la función $g(x)=\log_4(x+2)-1$?", ["$x=2$", "$y=-1$", "$x=1$", "$x=-2$"], 3,
  ["se equivoca en el signo", "confunde con el desplazamiento vertical", "suma los desplazamientos", ""], K1, manual=True)
Q(LG, "02", "M", AR, r"¿Qué afirmación describe correctamente la función $f(x)=\log_{1/3}x$?",
  ["Es creciente y pasa por $(0,1)$.", "Es creciente y tiene asíntota $y=0$.", "Es decreciente, su dominio es $x>0$ y pasa por $(1,0)$.", r"Es decreciente y su dominio es $\mathbb{R}$."], 2,
  ["confunde con la exponencial", "confunde con la exponencial", "", "el dominio es $x>0$"], K1, manual=True)
Q(LG, "06", "M", RP, r"¿Cuál es la intersección de $f(x)=\log_2(x-1)-3$ con el eje $X$?", ["$(8,0)$", "$(9,0)$", "$(7,0)$", "$(4,0)$"], 1,
  ["olvida sumar $1$", "", "resta $1$", "multiplica en vez de elevar"], K1, ok=math.log2(9 - 1) - 3 == 0)
Q(LG, "06", "M", RE, r"¿Cuál es el recorrido de $f(x)=-3\log_5(x+4)+7$?",
  [r"$\mathbb{R}$", r"$\left]-4,+\infty\right[$", r"$\left]-\infty,7\right]$", r"$\left[7,+\infty\right[$"], 0,
  ["", "da el dominio", "confunde con una cuadrática", "confunde con una cuadrática"], K1, manual=True)
Q(LG, "05", "M", RE, r"¿Qué transformación se aplica a $y=\log_2x$ para obtener $y=\log_2(x-4)$?",
  ["Traslación de $4$ unidades hacia arriba.", "Traslación de $4$ unidades hacia abajo.", "Traslación de $4$ unidades hacia la izquierda.", "Traslación de $4$ unidades hacia la derecha."], 3,
  ["confunde horizontal con vertical", "confunde horizontal con vertical", "lee el signo de forma directa", ""], K1, manual=True)
Q(LG, "05", "M", AR, r"¿Qué efecto produce el coeficiente $-2$ en $f(x)=-2\log_3x$?",
  ["Cambia la base del logaritmo a $-2$.", "Refleja la gráfica respecto del eje $X$ y la estira verticalmente al doble.",
   "Traslada la gráfica $2$ unidades hacia abajo.", "Comprime la gráfica horizontalmente a la mitad."], 1,
  ["la base no cambia", "", "multiplica, no suma", "afecta a la dirección vertical"], K1, manual=True)
Q(LG, "05", "M", RE, r"Para $f(x)=3\log_2(x+5)-4$, ¿cuál es la identificación correcta de los parámetros en la forma $A\log_b(x-h)+k$?",
  ["$A=3$, $b=2$, $h=5$, $k=-4$", "$A=2$, $b=3$, $h=-5$, $k=-4$", "$A=3$, $b=2$, $h=-5$, $k=-4$", "$A=3$, $b=5$, $h=-2$, $k=4$"], 2,
  ["toma $h=5$", "intercambia $A$ y $b$", "", "mezcla los parámetros"], K1, manual=True)
Q(LG, "05", "M", AR, r"Si $g(x)=-\log_{1/2}x$, ¿cómo es su monotonía?",
  ["Creciente, porque la reflexión invierte el decrecimiento de $\\log_{1/2}x$.", "Decreciente, porque toda base menor que $1$ obliga a decrecer.",
   "Constante, porque los dos signos se anulan.", "No puede determinarse sin conocer el dominio."], 0,
  ["", "ignora el signo externo", "los signos no se anulan", "el dominio es $x>0$"], K1, manual=True)
Q(LG, "05", "M", RE, r"¿Qué función tiene asíntota vertical $x=-3$, está reflejada respecto del eje $X$ y desplazada $2$ unidades hacia arriba?",
  [r"$f(x)=\log_2(x-3)+2$", r"$f(x)=-\log_2(x-3)-2$", r"$f(x)=\log_2(x+3)-2$", r"$f(x)=-\log_2(x+3)+2$"], 3,
  ["asíntota en $x=3$ y sin reflexión", "asíntota en $x=3$ y desplazada hacia abajo", "sin reflexión y hacia abajo", ""], K1, manual=True)
Q(LG, "07", "M", RP, r"¿Cuál es la solución de $\log_2(x-3)=4$?", ["$x=13$", "$x=16$", "$x=19$", "$x=7$"], 2,
  ["resta $3$", "olvida sumar $3$", "", "suma $4+3$"], K1, v=["13", "16", "19", "7"], ans="2**4+3")
Q(LG, "07", "A", RP, r"¿Cuál es la solución válida de $\log_3x+\log_3(x-2)=1$?", ["$x=-1$", "$x=3$", "$x=1$", "$x=4$"], 1,
  ["no verifica el dominio", "", "no cumple la ecuación", "no cumple la ecuación"], K1, ok=3 * (3 - 2) == 3)
Q(LG, "07", "A", RP, r"¿Cuál es la solución de $\log_2(x-1)=\log_2(5-x)$?", ["$x=1$", "$x=5$", "$x=4$", "$x=3$"], 3,
  ["anula un argumento", "anula un argumento", "no iguala bien", ""], K1, ok=3 - 1 == 5 - 3)
Q(LG, "07", "M", RP, r"¿Cuál es la solución de $\log_5(2x-3)=1$?", ["$x=4$", "$x=5$", "$x=1$", r"$x=\dfrac{5}{2}$"], 0,
  ["", "no despeja", "se equivoca al operar", "olvida sumar $3$"], K1, v=["4", "5", "1", "R(5,2)"], ans="(5+3)/2")
Q(LG, "07", "A", AR, r"¿Por qué es necesario verificar el dominio después de resolver una ecuación logarítmica?",
  ["Porque la base cambia durante la resolución.", "Porque todo logaritmo debe dar un resultado positivo.",
   "Porque una solución algebraica puede hacer cero o negativo algún argumento original.", "Porque las ecuaciones logarítmicas siempre tienen dos soluciones."], 2,
  ["la base no cambia", "el resultado puede ser negativo", "", "no siempre"], K1, manual=True)
Q(LG, "08", "M", MO, r"Si $\mathrm{pH}=-\log\left[H^+\right]$ y $\left[H^+\right]=10^{-5}$, ¿cuál es el pH de la solución?", ["$-5$", "$5$", "$10^5$", r"$\dfrac{1}{5}$"], 1,
  ["olvida el signo de la fórmula", "", "no aplica el logaritmo", "invierte el resultado"], K1, v=["-5", "5", "10**5", "R(1,5)"], ans="5")
Q(LG, "08", "M", MO, r"El nivel sonoro es $L=10\log\left(\dfrac{I}{I_0}\right)$. Si $I=1{.}000\,I_0$, ¿cuál es el nivel $L$?",
  [r"$30\text{ dB}$", r"$3\text{ dB}$", r"$100\text{ dB}$", r"$1{.}000\text{ dB}$"], 0, ["", "olvida el factor $10$", "multiplica mal", "no aplica el logaritmo"], K1,
  v=["30", "3", "100", "1000"], ans="10*log(1000,10)")
Q(LG, "08", "M", MO, r"Una población cumple $P(t)=500\cdot 2^t$. ¿En qué instante alcanza los $4{.}000$ individuos?", ["$t=2$", "$t=4$", "$t=8$", "$t=3$"], 3,
  ["se equivoca en la potencia", "se equivoca en la potencia", "no aplica el logaritmo", ""], K1, v=["2", "4", "8", "3"], ans="log(8,2)")
Q(LG, "08", "A", RP, r"Una inversión cumple $A(t)=1{.}000\cdot(1{,}05)^t$. ¿Qué expresión da exactamente el tiempo para duplicar el capital?",
  [r"$t=\dfrac{\log(1{,}05)}{\log 2}$", r"$t=\log(2\cdot 1{,}05)$", r"$t=\dfrac{\log 2}{\log(1{,}05)}$", r"$t=\dfrac{2}{1{,}05}$"], 2,
  ["invierte el cociente", "multiplica los argumentos", "", "no aplica logaritmos"], K1, v=["log(R(105,100))/log(2)", "log(2*R(105,100))", "log(2)/log(R(105,100))", "2/R(105,100)"],
  ans="log(2,R(105,100))")
Q(LG, "02", "A", AR, r"Sean $f(x)=\log_2(x-1)$ y $g(x)=2^x+1$. ¿Cuál afirmación es correcta?",
  ["Ambas tienen la misma asíntota.", "$f$ y $g$ son funciones inversas entre sí.", r"Ambas tienen dominio $\left]1,+\infty\right[$.", "Ambas cortan al eje $Y$ en $(0,1)$."], 1,
  ["una es vertical y la otra horizontal", "", "el dominio de $g$ es $\\mathbb{R}$", "$f$ no corta al eje $Y$"], K1, ok=all(abs(math.log2((2 ** x + 1) - 1) - x) < 1e-9 for x in range(4)))

# ------------------------------------------------------------------------------------- funciones
Q(FU, "04", "M", AR, "¿Cuál de las siguientes relaciones es una función de la entrada en la salida?",
  [r"$1\to 3$, $1\to 5$, $2\to 7$", r"$1\to 4$, $2\to 4$, $3\to 6$", r"$2\to 1$, $2\to 3$, $4\to 5$", r"$0\to 2$, $0\to 4$, $1\to 6$"], 1,
  ["el $1$ tiene dos salidas", "", "el $2$ tiene dos salidas", "el $0$ tiene dos salidas"], K2, manual=True)
Q(FU, "04", "M", AR, r"Una relación tiene los pares $\{(-2,1),(0,3),(4,5),(0,7)\}$. ¿Cuál afirmación es correcta?",
  ["Es función porque todos los pares son diferentes.", "Es función porque las salidas son positivas.", "No se puede decidir sin una fórmula.",
   "No es función porque la entrada $0$ tiene dos salidas distintas."], 3, ["no basta que los pares sean distintos", "el signo no importa", "basta revisar los pares", ""], K2, manual=True)
Q(FU, "04", "M", MO, "¿Cuál de las siguientes correspondencias es una función, si el primer elemento es la entrada?",
  ["Persona $\\to$ fecha de nacimiento.", "Estudiante $\\to$ asignaturas que cursa en el año.", "Número real $\\to$ sus dos raíces cuadradas reales.",
   "Ciudad $\\to$ todas sus calles."], 0, ["", "un estudiante tiene varias asignaturas", "asigna dos salidas", "una ciudad tiene muchas calles"], K2, manual=True)
Q(FU, "05", "M", MO, r"Una empresa cobra una tarifa base de $\$\,2{.}200$ más $\$\,750$ por kilómetro. El sistema registra la distancia $d$ y calcula el costo $C$. ¿Qué identificación es correcta?",
  ["$C$ es independiente y $d$ dependiente.", "La tarifa base es la variable independiente y $C$ la dependiente.", "$d$ es independiente y $C$ dependiente.",
   "$d$ y $C$ son independientes."], 2, ["invierte los papeles", "la tarifa base es constante", "", "$C$ depende de $d$"], K2, manual=True)
Q(FU, "04", "M", AR, r"Considera la relación $\{(1,5),(2,5),(3,7),(4,7)\}$. ¿Por qué es una función?",
  ["Porque todas las salidas son diferentes.", "Porque cada entrada tiene una única salida, aunque algunas salidas se repitan.",
   "Porque una función debe repetir alguna salida.", "Porque las entradas son naturales consecutivos."], 1,
  ["las salidas se repiten", "", "no es un requisito", "no es un requisito"], K2, manual=True)
Q(FU, "05", "M", RP, r"Sea $f(x)=2x^2-3x+1$. ¿Cuál es el valor de $f(-2)$?", ["$3$", "$7$", "$15$", "$-15$"], 2,
  ["calcula $(-2)^2=-4$", "se equivoca en el signo de $-3x$", "", "cambia el signo del resultado"], K2, v=["3", "7", "15", "-15"], ans="8+6+1")
Q(FU, "05", "M", RP, r"Sea $g(x)=5-2x$. ¿Cuál es el valor de $g(3)$?", ["$-1$", "$1$", "$6$", "$11$"], 0,
  ["", "se equivoca al restar", "multiplica mal", "cambia el signo de $-2x$"], K2, v=["-1", "1", "6", "11"], ans="5-6")
Q(FU, "05", "M", RE, r"Si $h(x)=3x-4$, ¿cuál es la expresión de $h(2x)$?", ["$3x-8$", "$6x-8$", "$5x-4$", "$6x-4$"], 3,
  ["multiplica el $-4$ por $2$", "multiplica todo por $2$", "suma en vez de multiplicar", ""], K2, v=["3*x-8", "6*x-8", "5*x-4", "6*x-4"], ans="3*(2*x)-4")
Q(FU, "05", "M", RE, r"Sea $p(x)=x^2+2x$. ¿Cuál es la expresión de $p(x+1)$?", ["$x^2+3x+1$", "$x^2+4x+3$", "$x^2+2x+1$", "$x^2+4x+1$"], 1,
  ["desarrolla mal", "", "solo reemplaza en el primer término", "olvida un término"], K2,
  v=["x**2+3*x+1", "x**2+4*x+3", "x**2+2*x+1", "x**2+4*x+1"], ans="(x+1)**2+2*(x+1)")
Q(FU, "03", "M", RP, r"Sea $f(x)=3x+1$. Si $f(a)=16$, ¿cuál es el valor de $a$?", ["$3$", "$4$", "$5$", "$6$"], 2,
  ["se equivoca al despejar", "se equivoca al despejar", "", "se equivoca al despejar"], K2, v=["3", "4", "5", "6"], ans="(16-1)/3")
Q(FU, "01", "M", RE, r"¿Cuál es el dominio de la relación $\{(-2,4),(0,1),(3,4),(5,-1)\}$?",
  [r"$\{-2,0,3,5\}$", r"$\{-1,1,4\}$", r"$\{-2,-1,0,1,3,4,5\}$", r"$\{4,1,4,-1\}$"], 0, ["", "da el recorrido", "mezcla entradas y salidas", "repite salidas"], K2, manual=True)
Q(FU, "01", "M", RE, r"¿Cuál es el recorrido de la relación $\{(-2,1),(0,1),(3,4),(5,-1)\}$?",
  [r"$\{-2,0,3,5\}$", r"$\{1,1,4,-1\}$", r"$\{-2,-1,0,1,3,4,5\}$", r"$\{-1,1,4\}$"], 3, ["da el dominio", "repite elementos", "mezcla entradas y salidas", ""], K2, manual=True)
Q(FU, "01", "M", MO, r"Una función $A(t)$ describe la edad de una persona desde que nace hasta cumplir $18$ años, con $t$ en años. ¿Cuál es el dominio más coherente?",
  ["$t<0$", "$t>18$", r"$0\leq t\leq 18$", "Todos los números reales"], 2, ["el tiempo no es negativo", "el modelo termina en $18$", "", "ignora el contexto"], K2, manual=True)
Q(FU, "01", "M", RP, r"Considera $r(x)=\dfrac{4}{x-3}$. ¿Qué valor debe excluirse de su dominio?", ["$x=-3$", "$x=3$", "$x=4$", "$x=0$"], 1,
  ["se equivoca en el signo", "", "usa el numerador", "no hay problema en $0$"], K2, manual=True)
Q(FU, "01", "M", MO, r"Una aplicación permite reservar entre $0$ y $6$ entradas completas. Si $n$ es la cantidad de entradas, ¿cuál es el dominio adecuado?",
  [r"$\{0,1,2,3,4,5,6\}$", r"$0\leq n\leq 6$ con $n$ real", r"$\{-6,-5,\ldots,0\}$", "Todos los números enteros"], 0,
  ["", "incluiría fracciones de entrada", "usa negativos", "ignora el límite"], K2, manual=True)
Q(FU, "06", "M", RE, r"Sea $f(x)=2x-1$ con entradas $x=-1,\ 0,\ 2$. ¿Qué tabla es correcta?",
  [r"$f(x)$: $-1,\ 1,\ 5$", r"$f(x)$: $-3,\ 0,\ 3$", r"$f(x)$: $1,\ -1,\ 3$", r"$f(x)$: $-3,\ -1,\ 3$"], 3,
  ["usa $2(x+1)-1$", "se equivoca en $f(0)$", "se equivoca en $f(-1)$", ""], K2, ok=[2 * x - 1 for x in (-1, 0, 2)] == [-3, -1, 3])
Q(FU, "06", "M", RE, r"Una tabla muestra $x$: $-1,\ 0,\ 1,\ 2$ e $y$: $4,\ 2,\ 0,\ -2$. ¿Qué regla reproduce todos los datos?",
  ["$f(x)=2x+2$", "$f(x)=-2x+2$", "$f(x)=-2x-2$", "$f(x)=x+3$"], 1, ["se equivoca en el signo de la pendiente", "", "se equivoca en el coeficiente de posición", "solo cumple un dato"], K2,
  ok=[-2 * x + 2 for x in (-1, 0, 1, 2)] == [4, 2, 0, -2])
Q(FU, "05", "M", RE, r"La descripción «a cada número se le asigna su triple aumentado en cuatro» corresponde a:",
  ["$f(x)=3(x+4)$", "$f(x)=x+12$", "$f(x)=3x+4$", "$f(x)=4x+3$"], 2, ["triplica también el $4$", "suma en vez de multiplicar", "", "intercambia los números"], K2, manual=True)
Q(FU, "06", "M", RE, r"Sea $f(x)=x^2-2$. ¿Qué punto de su gráfico corresponde a $x=-2$?", ["$(-2,2)$", "$(2,-2)$", "$(-2,-6)$", "$(2,2)$"], 0,
  ["", "invierte las coordenadas", "calcula $(-2)^2=-4$", "cambia el signo de la entrada"], K2, ok=(-2) ** 2 - 2 == 2)
Q(FU, "05", "M", MO, r"Un taxi cobra $\$\,1{.}800$ al iniciar y $\$\,700$ por kilómetro. Si $d$ es la distancia, ¿qué función da el costo?",
  ["$C(d)=1800d+700$", "$C(d)=700(d+1800)$", "$C(d)=1800-700d$", "$C(d)=1800+700d$"], 3, ["intercambia los valores", "multiplica el cobro fijo", "resta en vez de sumar", ""], K2, manual=True)


def _parabola_vertical():
    return graf([lambda x: 0.55 * x * x - 1.4], (-3, 3), (-2, 3))


def _circunferencia():
    return (r"\begin{tikzpicture}[scale=0.55, font=\scriptsize]" "\n"
            r"\draw[->] (-3.2,0)--(3.3,0) node[right]{$x$}; \draw[->] (0,-2.6)--(0,2.8) node[above]{$y$};" "\n"
            r"\draw[azul, line width=1.2pt] (0,0) circle (1.8cm); \draw[rojo, dashed] (0.8,-2.2)--(0.8,2.2);" "\n" r"\end{tikzpicture}")


def _parabola_horizontal():
    return (r"\begin{tikzpicture}[scale=0.55, font=\scriptsize]" "\n"
            r"\draw[->] (-1.2,0)--(4.2,0) node[right]{$x$}; \draw[->] (0,-3)--(0,3) node[above]{$y$};" "\n"
            r"\draw[azul, line width=1.2pt, domain=-2.4:2.4, samples=60] plot ({0.55*(\x)^2},\x); \draw[rojo, dashed] (1.5,-2.7)--(1.5,2.7);" "\n"
            r"\end{tikzpicture}")


Q(FU, "04", "M", AR, "La curva del gráfico es una parábola de eje vertical. ¿Cuál afirmación es correcta?" + fig(FU, _parabola_vertical()),
  ["No es función porque tiene dos ramas.", "No es función porque toma valores positivos y negativos.", "Sí es función porque cada recta vertical la corta a lo más una vez.",
   "Sí es función solo cuando $x>0$."], 2, ["dos ramas no implican dos salidas", "el signo no importa", "", "lo es en todo su dominio"], K2, manual=True)
Q(FU, "04", "M", AR, "¿Por qué la circunferencia del gráfico no representa a $y$ como función de $x$?" + fig(FU, _circunferencia()),
  ["Porque no pasa por el origen.", "Porque hay rectas verticales que la cortan en dos puntos.", "Porque tiene valores negativos de $x$.", "Porque su dominio es acotado."], 1,
  ["no es un requisito", "", "no es un requisito", "no es un requisito"], K2, manual=True)
Q(FU, "04", "M", AR, "La curva del gráfico es una parábola de eje horizontal. ¿Cuál conclusión es correcta?" + fig(FU, _parabola_horizontal()),
  ["Siempre es función porque es una parábola.", "Es función solo para $x<0$.", "Es función porque toda recta horizontal la corta una vez.",
   "No representa a $y$ como función de $x$, porque algunas rectas verticales la cortan dos veces."], 3,
  ["no toda parábola lo es", "no está definida para $x<0$", "el criterio es con rectas verticales", ""], K2, manual=True)
Q(FU, "06", "M", AR, r"Un gráfico discreto tiene los puntos $(-2,3)$, $(0,1)$, $(2,3)$ y $(4,1)$. ¿Cuál afirmación es correcta?",
  ["Representa una función porque cada valor de $x$ aparece una sola vez.", "No es función porque las salidas $1$ y $3$ se repiten.",
   "No es función porque los puntos no están unidos.", "Es función solo si los puntos se unen."], 0,
  ["", "las salidas pueden repetirse", "una función puede ser discreta", "no es necesario unirlos"], K2, manual=True)
Q(FU, "01", "A", RP, r"La función $f(x)=2x+1$ está definida solo para $-1\leq x\leq 3$. ¿Cuál es su recorrido?",
  [r"$-1\leq y\leq 3$", r"$1\leq y\leq 7$", r"$-1\leq y\leq 7$", "Todos los números reales"], 2, ["copia el dominio", "calcula mal $f(-1)$", "", "ignora la restricción"], K2,
  ok=(2 * -1 + 1, 2 * 3 + 1) == (-1, 7))
Q(FU, "05", "A", RP, r"Sea $f(x)=\begin{cases}x+4, & x<1\\ 2x-1, & x\geq 1\end{cases}$. ¿Cuáles son $f(-2)$ y $f(3)$, respectivamente?",
  ["$-6$ y $5$", "$2$ y $5$", "$2$ y $7$", "$-1$ y $6$"], 1, ["usa el otro tramo para $-2$", "", "usa el otro tramo para $3$", "usa los tramos al revés"], K2, ok=(-2 + 4, 2 * 3 - 1) == (2, 5))
Q(FU, "01", "A", RE, r"Sea $g(x)=\begin{cases}x^2, & x<0\\ x+1, & x\geq 0\end{cases}$. ¿Cuál es el dominio de $g$?",
  ["$x<0$", r"$x\geq 0$", r"$x\neq 0$", "Todos los números reales"], 3, ["solo considera un tramo", "solo considera un tramo", "el $0$ está en el segundo tramo", ""], K2, manual=True)
Q(FU, "01", "A", RP, r"Una función tiene dominio $\{-2,0,2\}$ y está dada por $f(x)=x^2+1$. ¿Cuál es su recorrido?",
  [r"$\{1,5\}$", r"$\{-2,0,2\}$", r"$\{5,1,5\}$", r"$\{-3,1,5\}$"], 0, ["", "da el dominio", "repite elementos", "calcula mal $f(-2)$"], K2,
  ok=sorted({x * x + 1 for x in (-2, 0, 2)}) == [1, 5])
Q(FU, "04", "A", AR, r"Considera $R=\{(-1,2),(0,4),(1,6),(1,8)\}$. ¿Qué análisis es correcto?",
  [r"Es función y su recorrido es $\{-1,0,1\}$.", "Es función porque ninguna salida se repite.", r"No es función: su dominio es $\{-1,0,1\}$ y la entrada $1$ tiene dos salidas.",
   "No es función porque tiene una entrada negativa."], 2, ["confunde dominio con recorrido", "revisa las salidas en vez de las entradas", "", "el signo no importa"], K2, manual=True)
Q(FU, "05", "A", MO, r"Un estacionamiento cobra $C(n)=1200+350n$, donde $n\in\{0,1,2,\ldots,8\}$ son las horas completas. ¿Qué afirmación es correcta?",
  [r"El dominio es $0\leq n\leq 8$ con $n$ real y $C(6)=3300$.", r"El dominio es $\{0,1,\ldots,8\}$ y $C(6)=3300$.",
   r"El dominio son todos los enteros y $C(6)=2100$.", r"El dominio es $\{1200,1550,\ldots\}$ y $C(6)=3300$."], 1,
  ["solo se permiten horas completas", "", "olvida el cobro fijo y el límite", "confunde dominio con recorrido"], K2, ok=1200 + 350 * 6 == 3300)

# ------------------------------------------------------------------------------------- función exponencial
Q(FX, "01", "B", RE, r"¿Cuál de las siguientes funciones es exponencial de la forma $f(x)=a^x$, con $a>0$ y $a\neq 1$?",
  ["$f(x)=x^3$", "$f(x)=3x+1$", "$f(x)=3^x$", r"$f(x)=\dfrac{1}{x}$"], 2, ["es una potencia", "es afín", "", "es de proporcionalidad inversa"], K3, manual=True)
Q(FX, "01", "B", RP, r"¿Cuál es el valor de $2^4$?", ["$16$", "$8$", "$6$", "$4$"], 0, ["", "multiplica base por exponente", "suma base y exponente", "da el exponente"], K3,
  v=["16", "8", "6", "4"], ans="2**4")
Q(FX, "01", "B", RP, r"¿Cuál es el valor de $5^0$?", ["$0$", "$5$", "$25$", "$1$"], 3, ["cree que da cero", "da la base", "eleva al cuadrado", ""], K3, v=["0", "5", "25", "1"], ans="5**0")
Q(FX, "01", "B", RP, r"¿Cuál es el valor de $2^{-3}$?", ["$-8$", r"$\dfrac{1}{8}$", r"$\dfrac{1}{6}$", "$8$"], 1,
  ["cree que el exponente negativo da un negativo", "", "multiplica base por exponente", "ignora el signo"], K3, v=["-8", "R(1,8)", "R(1,6)", "8"], ans="2**-3")
Q(FX, "01", "B", RP, r"Sea $f(x)=4^x$. ¿Cuál es el valor de $f\left(\dfrac{1}{2}\right)$?", [r"$\dfrac{1}{2}$", "$2$", "$4$", "$8$"], 1,
  ["da el exponente", "", "olvida el exponente", "multiplica por $2$"], K3, v=["R(1,2)", "2", "4", "8"], ans="4**R(1,2)")
Q(FX, "01", "B", RP, r"Sea $g(x)=9^x$. ¿Cuál es el valor de $g(0{,}5)$?", ["$9$", "$4{,}5$", "$3$", "$81$"], 2,
  ["olvida el exponente", "multiplica en vez de elevar", "", "eleva al cuadrado"], K3, v=["9", "R(9,2)", "3", "81"], ans="9**R(1,2)")
Q(FX, "02", "B", RE, r"¿Qué base produce una función exponencial decreciente $f(x)=a^x$?", [r"$a=\dfrac{1}{3}$", "$a=2$", "$a=5$", "$a=10$"], 0,
  ["", "la base es mayor que $1$", "la base es mayor que $1$", "la base es mayor que $1$"], K3, manual=True)
Q(FX, "01", "M", AR, r"¿Qué valor de $a$ debe excluirse para que $f(x)=a^x$ sea una función exponencial no constante?",
  ["$a=2$", r"$a=\dfrac{1}{2}$", "$a=e$", "$a=1$"], 3, ["es válida", "es válida", "es válida", ""], K3, manual=True)
Q(FX, "01", "B", RP, r"Si $f(x)=2^x$, ¿cuál es el valor de $f(-2)$?", ["$-4$", r"$\dfrac{1}{2}$", r"$\dfrac{1}{4}$", "$4$"], 2,
  ["cree que el exponente negativo da un negativo", "divide mal", "", "ignora el signo"], K3, v=["-4", "R(1,2)", "R(1,4)", "4"], ans="2**-2")
Q(FX, "02", "M", AR, r"Considera $h(x)=\left(\dfrac{1}{2}\right)^x$. ¿Qué afirmación describe su comportamiento?",
  ["Es creciente porque la base es positiva.", "Es decreciente porque la base está entre $0$ y $1$.", "Es constante porque la base es menor que $1$.", "Solo toma valores negativos."], 1,
  ["toda base de la exponencial es positiva", "", "solo es constante con base $1$", "siempre es positiva"], K3, manual=True)
Q(FX, "02", "M", RP, r"Sabiendo que $2<e<3$, ¿qué comparación es correcta al elevar las tres bases al cuadrado?",
  [r"$2^2<e^2<3^2$", r"$e^2<2^2<3^2$", r"$3^2<e^2<2^2$", r"$2^2<3^2<e^2$"], 0, ["", "desordena", "invierte el orden", "desordena"], K3, ok=4 < math.e ** 2 < 9)
Q(FX, "05", "M", RP, r"Una función es $f(x)=a^x$, con $a>0$. Si $f(3)=64$, ¿cuál es el valor de $a$?", ["$a=2$", "$a=3$", "$a=8$", "$a=4$"], 3,
  ["$2^3=8$", "$3^3=27$", "saca la raíz cuadrada", ""], K3, v=["2", "3", "8", "4"], ans="root(64,3)")
Q(FX, "02", "B", RE, r"¿Cuál es el dominio de la función $f(x)=5^x$?", ["Solo los números positivos.", "Solo los números enteros.", "Todos los números reales.", "Todos los reales excepto $0$."], 2,
  ["confunde con el recorrido", "el exponente puede ser cualquier real", "", "$5^0=1$ existe"], K3, manual=True)
Q(FX, "02", "B", RE, r"¿Cuál es el recorrido de la función $g(x)=3^x$?", [r"$\mathbb{R}$", r"$\left]0,+\infty\right[$", r"$\left[0,+\infty\right[$", r"$\left]-\infty,0\right[$"], 1,
  ["confunde con el dominio", "", "nunca vale $0$", "siempre es positiva"], K3, manual=True)
Q(FX, "02", "B", RE, r"¿En qué punto corta al eje $Y$ toda función $f(x)=a^x$, con $a>0$ y $a\neq 1$?", ["$(1,0)$", "$(1,1)$", "$(0,0)$", "$(0,1)$"], 3,
  ["confunde con el logaritmo", "no está sobre el eje $Y$", "nunca vale $0$", ""], K3, manual=True)
Q(FX, "02", "B", RE, r"¿Cuál es la asíntota horizontal de la función $f(x)=2^x$?", ["La recta $y=0$.", "La recta $x=0$.", "La recta $y=1$.", "La recta $x=1$."], 0,
  ["", "es vertical", "confunde con el corte en el eje $Y$", "es vertical"], K3, manual=True)
Q(FX, "02", "B", RE, r"El gráfico muestra una función exponencial que pasa por $(0,1)$ y $(1,2)$. ¿Qué función corresponde?"
  + fig(FX, graf([lambda x: 2 ** x], (-3, 3), (-1, 8), [(0, 1), (1, 2)])),
  [r"$f(x)=\left(\dfrac{1}{2}\right)^x$", "$f(x)=x^2$", "$f(x)=2^x$", "$f(x)=2x$"], 2, ["es decreciente", "no pasa por $(0,1)$", "", "no pasa por $(0,1)$"], K3, manual=True)
Q(FX, "02", "M", AR, r"Sea $p(x)=\left(\dfrac{1}{4}\right)^x$. ¿Qué ocurre con $p(x)$ cuando $x$ toma valores positivos cada vez mayores?",
  ["Crece sin límite.", "Se acerca a $0$ sin llegar a ser $0$.", "Se acerca a $1$.", "Se vuelve negativo."], 1,
  ["la base es menor que $1$", "", "solo vale $1$ en $x=0$", "siempre es positiva"], K3, manual=True)
Q(FX, "06", "M", MO, r"Una población de $500$ organismos aumenta un $20\%$ en cada período. Si $t$ es el número de períodos, ¿qué función la modela?",
  [r"$P(t)=500+0{,}20t$", r"$P(t)=500\cdot(0{,}20)^t$", r"$P(t)=500\cdot(0{,}80)^t$", r"$P(t)=500\cdot(1{,}20)^t$"], 3,
  ["es un modelo lineal", "usa solo el porcentaje", "es una disminución", ""], K3, manual=True)
Q(FX, "06", "M", MO, r"Un equipo vale $\$\,800{.}000$ y pierde un $15\%$ de su valor cada año. ¿Qué modelo da su valor $V(t)$ después de $t$ años?",
  [r"$V(t)=800\,000\cdot(0{,}85)^t$", r"$V(t)=800\,000\cdot(1{,}15)^t$", r"$V(t)=800\,000-0{,}15t$", r"$V(t)=800\,000\cdot(0{,}15)^t$"], 0,
  ["", "es un aumento", "es lineal", "usa solo el porcentaje perdido"], K3, manual=True)
Q(FX, "07", "M", MO, r"Un cultivo comienza con $60$ bacterias y duplica su cantidad cada hora. ¿Qué función da la cantidad $B(t)$ después de $t$ horas?",
  ["$B(t)=60+2t$", r"$B(t)=60\cdot 2^t$", r"$B(t)=2\cdot 60^t$", "$B(t)=60t^2$"], 1, ["es lineal", "", "intercambia base y coeficiente", "es cuadrática"], K3, manual=True)
Q(FX, "03", "M", RE, r"La función $g(x)=2^x+3$ es una traslación vertical de $f(x)=2^x$. ¿Cuál es la asíntota horizontal de $g$?", ["$y=0$", "$x=3$", "$y=3$", "$x=-3$"], 2,
  ["no considera la traslación", "la asíntota es horizontal", "", "la asíntota es horizontal"], K3, manual=True)
Q(FX, "03", "M", RE, r"¿Cómo se obtiene la gráfica de $h(x)=3^{x-2}$ a partir de la de $f(x)=3^x$?",
  ["Trasladándola $2$ unidades hacia arriba.", "Trasladándola $2$ unidades hacia abajo.", "Trasladándola $2$ unidades hacia la izquierda.", "Trasladándola $2$ unidades hacia la derecha."], 3,
  ["confunde horizontal con vertical", "confunde horizontal con vertical", "lee el signo de forma directa", ""], K3, manual=True)
Q(FX, "03", "M", AR, r"Compara $q(x)=2\left(\dfrac{1}{2}\right)^x$ con $f(x)=\left(\dfrac{1}{2}\right)^x$. ¿Qué efecto produce el coeficiente $2$?",
  ["Duplica todas las salidas (estiramiento vertical) y la función sigue siendo decreciente.", "Convierte la función en creciente.",
   "Desplaza la gráfica $2$ unidades hacia la derecha.", "Cambia la asíntota a $y=2$."], 0,
  ["", "la monotonía depende de la base", "no es un desplazamiento", "la asíntota sigue siendo $y=0$"], K3, manual=True)
Q(FX, "05", "M", RP, r"Sea $f(x)=a^x$, con $a>0$. Si $f(2)=\dfrac{1}{9}$, ¿cuál es el valor de $a$?", [r"$a=\dfrac{1}{9}$", r"$a=\dfrac{1}{3}$", "$a=3$", "$a=9$"], 1,
  ["olvida sacar la raíz", "", "invierte", "invierte y no saca la raíz"], K3, v=["R(1,9)", "R(1,3)", "3", "9"], ans="sqrt(R(1,9))")
Q(FX, "03", "M", AR, r"Sean $f(x)=2^x$ y $g(x)=2^{-x}$. ¿Qué relación hay entre sus gráficas?",
  ["La de $g$ es una traslación vertical de la de $f$.", "Son iguales.", "La de $g$ es la reflexión de la de $f$ respecto del eje $Y$.",
   "La de $g$ es la reflexión de la de $f$ respecto del eje $X$."], 2, ["no hay traslación", "son distintas", "", "eso sería $-2^x$"], K3, manual=True)
Q(FX, "03", "A", RE, r"¿Qué función tiene asíntota horizontal $y=-3$ y corta al eje $Y$ en $(0,-2)$?",
  ["$f(x)=2^x-3$", "$f(x)=2^x+3$", "$f(x)=2^{x-3}$", "$f(x)=-2^x-3$"], 0, ["", "asíntota $y=3$", "asíntota $y=0$", "corta en $(0,-4)$"], K3, ok=2 ** 0 - 3 == -2)
Q(FX, "06", "M", RP, r"Una cantidad se modela con $M(t)=1{.}200\cdot(1{,}05)^t$. ¿Cuál es su valor después de $2$ períodos?",
  ["$1{.}260$", "$1{.}300$", "$1{.}440$", "$1{.}323$"], 3, ["calcula un solo período", "se equivoca al operar", "eleva mal", ""], K3,
  v=["1260", "1300", "1440", "1323"], ans="1200*R(105,100)**2")
Q(FX, "04", "M", RP, r"Sea $f(x)=3^x$. Si $f(k)=\dfrac{1}{27}$, ¿cuál es el valor de $k$?", ["$k=3$", "$k=-3$", r"$k=-\dfrac{1}{3}$", "$k=27$"], 1,
  ["olvida el signo", "", "invierte el exponente", "da el denominador"], K3, v=["3", "-3", "R(-1,3)", "27"], ans="log(R(1,27),3)")
Q(FX, "03", "A", AR, r"Considera la función $q(x)=-2^{x-1}+3$. ¿Qué descripción reúne sus principales características?",
  [r"Asíntota $y=0$, recorrido $\left]0,+\infty\right[$ y creciente.", r"Asíntota $y=-3$, recorrido $\left]-3,+\infty\right[$ y decreciente.",
   r"Asíntota $y=3$, recorrido $\left]-\infty,3\right[$, desplazada una unidad a la derecha y decreciente.",
   r"Asíntota $x=3$, recorrido $\mathbb{R}$ y desplazada una unidad a la izquierda."], 2,
  ["ignora las transformaciones", "se equivoca en el signo de la asíntota", "", "la asíntota es horizontal"], K3, manual=True)
