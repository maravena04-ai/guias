"""Teoría ampliada 2M-NUM-RAIZ (Raíces enésimas)."""

CONTENIDO = "2M-NUM-RAIZ"
CARPETA = "contenido/numeros/2M/raices"

B = {}

B["2M-NUM-RAIZ-01"] = dict(
    objetivo="Calcular raíces enésimas y determinar cuándo existen en los reales.",
    explicacion=[
        r"La \textbf{raíz enésima} de $a$, $\sqrt[n]a$, es el número que elevado a $n$ da $a$. El número $n$ es el "
        r"\textbf{índice} y $a$ el \textbf{radicando}: $\sqrt[n]a=b$ significa $b^n=a$.",
        r"Si el índice es \textbf{impar}, la raíz existe para cualquier radicando y conserva su signo: $\sqrt[3]{-8}=-2$. Si "
        r"el índice es \textbf{par}, la raíz de un número negativo \textbf{no existe} en los reales, porque ninguna potencia "
        r"par es negativa.",
        r"Para calcular raíces conviene conocer las potencias más usadas: $2^5=32$, $3^4=81$, $3^5=243$, $4^3=64$, …",
    ],
    definiciones=[dict(titulo="Raíz enésima", contenido=r"\sqrt[n]{a}=b\ \Longleftrightarrow\ b^n=a")],
    pasos=[
        r"Revisa el signo del radicando y la paridad del índice.",
        r"Busca el número que elevado al índice da el radicando.",
        r"Si es fracción, calcula la raíz del numerador y del denominador.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\sqrt[5]{243}$.",
             pasos=[r"$3^5=243$."],
             resultado=r"$\ro{3}$"),
        dict(enunciado=r"Calcula $\sqrt[3]{-\dfrac{27}{64}}$.",
             pasos=[r"Índice impar: el signo se conserva.", r"$\sqrt[3]{27}=3$ y $\sqrt[3]{64}=4$."],
             resultado=r"$\ro{-\dfrac{3}{4}}$"),
        dict(enunciado=r"¿Existe $\sqrt[4]{-1}$ en los reales?",
             pasos=[r"Ningún número real elevado a $4$ da un resultado negativo."],
             resultado=r"\ro{no existe} en $\mathbb{R}$"),
    ],
    error_frecuente=r"Responder $\sqrt[4]{-1}=-1$: $(-1)^4=1$, no $-1$.",
    consejo=r"Comprueba siempre elevando el resultado al índice.",
)

B["2M-NUM-RAIZ-02"] = dict(
    objetivo="Calcular la raíz de una potencia.",
    explicacion=[
        r"Una raíz se puede escribir como potencia de exponente fraccionario: $\sqrt[n]{a^m}=a^{\frac mn}$. Si el exponente "
        r"$m$ es múltiplo del índice $n$, la raíz es exacta: se divide el exponente por el índice.",
        r"Cuidado con índice par y base negativa: $\sqrt{(-7)^2}=\sqrt{49}=7$, no $-7$. En general, $\sqrt[n]{a^n}=|a|$ si $n$ "
        r"es par, y $\sqrt[n]{a^n}=a$ si $n$ es impar.",
    ],
    definiciones=[dict(titulo="Raíz de una potencia",
                       contenido=r"\sqrt[n]{a^{m}}=a^{\frac{m}{n}}\qquad\sqrt[n]{a^n}=\begin{cases}a & n\text{ impar}\\ |a| & n\text{ par}\end{cases}")],
    pasos=[
        r"Divide el exponente del radicando por el índice.",
        r"Si el índice es par y la base negativa, usa valor absoluto.",
        r"Calcula la potencia resultante.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\sqrt[3]{5^6}$.",
             pasos=[r"$6:3=2$: $5^2$."],
             resultado=r"$\ro{25}$"),
        dict(enunciado=r"Calcula $\sqrt{(-7)^2}$.",
             pasos=[r"$(-7)^2=49$ y $\sqrt{49}=7$.", r"Equivale a $|-7|$."],
             resultado=r"$\ro{7}$"),
        dict(enunciado=r"Simplifica $\sqrt[4]{x^{12}}$, con $x\ge0$.",
             pasos=[r"$12:4=3$."],
             resultado=r"$\ro{x^3}$"),
    ],
    error_frecuente=r"Simplificar $\sqrt{(-7)^2}=-7$: una raíz cuadrada nunca es negativa.",
    consejo=r"Piensa la raíz como «exponente dividido por índice».",
)

B["2M-NUM-RAIZ-03"] = dict(
    objetivo="Multiplicar raíces de igual índice.",
    explicacion=[
        r"Las raíces de \textbf{igual índice} se multiplican juntando los radicandos bajo una sola raíz: "
        r"$\sqrt[n]a\cdot\sqrt[n]b=\sqrt[n]{ab}$.",
        r"Si hay coeficientes, se multiplican aparte: $2\sqrt3\cdot5\sqrt6=10\sqrt{18}$. Al final se simplifica la raíz.",
        r"La propiedad también se usa al revés, para separar una raíz en un producto.",
    ],
    definiciones=[dict(titulo="Multiplicación", contenido=r"\sqrt[n]{a}\cdot\sqrt[n]{b}=\sqrt[n]{a\cdot b}")],
    pasos=[
        r"Verifica que las raíces tengan igual índice.",
        r"Multiplica coeficientes y radicandos por separado.",
        r"Simplifica la raíz resultante.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\sqrt{2}\cdot\sqrt{18}$.",
             pasos=[r"$\sqrt{2\cdot18}=\sqrt{36}$."],
             resultado=r"$\ro{6}$"),
        dict(enunciado=r"Calcula $\sqrt[3]{4}\cdot\sqrt[3]{16}$.",
             pasos=[r"$\sqrt[3]{64}$."],
             resultado=r"$\ro{4}$"),
        dict(enunciado=r"Calcula $2\sqrt{3}\cdot5\sqrt{6}$.",
             pasos=[r"Coeficientes: $10$. Radicandos: $\sqrt{18}$.", r"$\sqrt{18}=3\sqrt2$: $10\cdot3\sqrt2$."],
             resultado=r"$\ro{30\sqrt{2}}$"),
    ],
    error_frecuente=r"Multiplicar raíces de distinto índice juntando radicandos: $\sqrt2\cdot\sqrt[3]2\neq\sqrt[3]4$.",
    consejo=r"Antes de calcular, busca productos que den cuadrados o cubos perfectos.",
)

B["2M-NUM-RAIZ-04"] = dict(
    objetivo="Dividir raíces de igual índice.",
    explicacion=[
        r"Las raíces de igual índice se dividen juntando los radicandos en una fracción bajo una sola raíz: "
        r"$\dfrac{\sqrt[n]a}{\sqrt[n]b}=\sqrt[n]{\dfrac ab}$.",
        r"Al revés, la raíz de una fracción es la raíz del numerador dividida por la raíz del denominador. Esto es útil cuando "
        r"uno de los dos es potencia exacta.",
    ],
    definiciones=[dict(titulo="División", contenido=r"\dfrac{\sqrt[n]{a}}{\sqrt[n]{b}}=\sqrt[n]{\dfrac{a}{b}}\qquad(b\neq0)")],
    pasos=[
        r"Verifica que las raíces tengan igual índice.",
        r"Divide los radicandos bajo una sola raíz.",
        r"Calcula o simplifica.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\dfrac{\sqrt[3]{54}}{\sqrt[3]{2}}$.",
             pasos=[r"$\sqrt[3]{54:2}=\sqrt[3]{27}$."],
             resultado=r"$\ro{3}$"),
        dict(enunciado=r"Calcula $\dfrac{\sqrt{75}}{\sqrt{3}}$.",
             pasos=[r"$\sqrt{75:3}=\sqrt{25}$."],
             resultado=r"$\ro{5}$"),
        dict(enunciado=r"Simplifica $\sqrt{\dfrac{7}{25}}$.",
             pasos=[r"$\dfrac{\sqrt7}{\sqrt{25}}$; $\sqrt{25}=5$."],
             resultado=r"$\ro{\dfrac{\sqrt{7}}{5}}$"),
    ],
    error_frecuente=r"Dividir solo uno de los radicandos o mezclar índices distintos.",
    consejo=r"Si la división de radicandos es exacta, la raíz se simplifica mucho.",
)

B["2M-NUM-RAIZ-05"] = dict(
    objetivo="Simplificar raíces descomponiendo el radicando.",
    explicacion=[
        r"Para simplificar una raíz, se descompone el radicando en un producto donde un factor sea una \textbf{potencia del "
        r"índice} (un cuadrado perfecto para raíces cuadradas, un cubo para cúbicas). Ese factor se extrae de la raíz.",
        r"Conviene buscar el \textbf{mayor} factor posible: $\sqrt{72}=\sqrt{36\cdot2}=6\sqrt2$ en un paso, en lugar de "
        r"$\sqrt{4\cdot18}=2\sqrt{18}$, que todavía se puede simplificar.",
    ],
    definiciones=[dict(titulo="Extracción de factores", contenido=r"\sqrt[n]{a^n\cdot b}=a\sqrt[n]{b}")],
    pasos=[
        r"Descompón el radicando en factores primos o busca el mayor cuadrado (o cubo) que lo divida.",
        r"Separa la raíz en un producto.",
        r"Extrae la raíz exacta.",
    ],
    ejemplos=[
        dict(enunciado=r"Simplifica $\sqrt{50}$.",
             pasos=[r"$50=25\cdot2$.", r"$\sqrt{25}\cdot\sqrt2=5\sqrt2$."],
             resultado=r"$\ro{5\sqrt{2}}$"),
        dict(enunciado=r"Simplifica $\sqrt[3]{54}$.",
             pasos=[r"$54=27\cdot2$.", r"$\sqrt[3]{27}=3$."],
             resultado=r"$\ro{3\sqrt[3]{2}}$"),
        dict(enunciado=r"Simplifica $\sqrt{72}$.",
             pasos=[r"El mayor cuadrado que divide a $72$ es $36$.", r"$\sqrt{36\cdot2}=6\sqrt2$."],
             resultado=r"$\ro{6\sqrt{2}}$"),
    ],
    error_frecuente=r"Dejar la raíz a medio simplificar, como $2\sqrt{18}$.",
    consejo=r"Memoriza los cuadrados hasta $15^2=225$ y los cubos hasta $6^3=216$.",
)

B["2M-NUM-RAIZ-06"] = dict(
    objetivo="Introducir factores en una raíz y usarlo para comparar.",
    explicacion=[
        r"Un factor positivo que multiplica a una raíz se puede «entrar» en ella elevándolo al índice: "
        r"$a\sqrt[n]b=\sqrt[n]{a^n\cdot b}$. Es la operación inversa de extraer factores.",
        r"Es útil para \textbf{comparar} raíces con coeficientes: al dejar todo bajo una raíz del mismo índice, basta "
        r"comparar los radicandos.",
    ],
    definiciones=[dict(titulo="Introducción de factores", contenido=r"a\sqrt[n]{b}=\sqrt[n]{a^n\cdot b}\qquad(a\ge0)")],
    pasos=[
        r"Eleva el coeficiente al índice.",
        r"Multiplícalo por el radicando.",
        r"Escribe una sola raíz.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe $3\sqrt{2}$ como una sola raíz.",
             pasos=[r"$3^2\cdot2=18$."],
             resultado=r"$\ro{\sqrt{18}}$"),
        dict(enunciado=r"Escribe $2\sqrt[3]{5}$ como una sola raíz.",
             pasos=[r"$2^3\cdot5=40$."],
             resultado=r"$\ro{\sqrt[3]{40}}$"),
        dict(enunciado=r"¿Qué es mayor, $4\sqrt{3}$ o $5\sqrt{2}$?",
             pasos=[r"$4\sqrt3=\sqrt{48}$ y $5\sqrt2=\sqrt{50}$.", r"$48<50$."],
             resultado=r"$\ro{5\sqrt{2}>4\sqrt{3}}$"),
    ],
    error_frecuente=r"Entrar el coeficiente sin elevarlo al índice: $3\sqrt2\neq\sqrt6$.",
    consejo=r"Comprueba extrayendo de nuevo el factor.",
)

B["2M-NUM-RAIZ-07"] = dict(
    objetivo="Sumar y restar raíces semejantes.",
    explicacion=[
        r"Solo se pueden sumar o restar \textbf{raíces semejantes}: las que tienen igual índice e igual radicando. Se suman "
        r"o restan sus coeficientes y se conserva la raíz, igual que con términos semejantes: $3\sqrt5+4\sqrt5=7\sqrt5$.",
        r"Muchas veces las raíces no parecen semejantes hasta que se simplifican: $\sqrt{12}+\sqrt{27}=2\sqrt3+3\sqrt3$.",
        r"Las raíces no semejantes quedan indicadas: $\sqrt2+\sqrt3$ no se puede reducir.",
    ],
    definiciones=[dict(titulo="Raíces semejantes", contenido=r"p\sqrt[n]{a}+q\sqrt[n]{a}=(p+q)\sqrt[n]{a}")],
    pasos=[
        r"Simplifica cada raíz.",
        r"Agrupa las raíces semejantes.",
        r"Suma o resta sus coeficientes.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $3\sqrt{5}+4\sqrt{5}$.",
             pasos=[r"Son semejantes: $(3+4)\sqrt5$."],
             resultado=r"$\ro{7\sqrt{5}}$"),
        dict(enunciado=r"Calcula $\sqrt{12}+\sqrt{27}$.",
             pasos=[r"$\sqrt{12}=2\sqrt3$ y $\sqrt{27}=3\sqrt3$."],
             resultado=r"$\ro{5\sqrt{3}}$"),
        dict(enunciado=r"Reduce $\sqrt{8}+\sqrt{3}-\sqrt{2}$.",
             pasos=[r"$\sqrt8=2\sqrt2$.", r"$2\sqrt2-\sqrt2=\sqrt2$; $\sqrt3$ no es semejante."],
             resultado=r"$\ro{\sqrt{2}+\sqrt{3}}$"),
    ],
    error_frecuente=r"Sumar radicandos: $\sqrt2+\sqrt3\neq\sqrt5$.",
    consejo=r"Trata la raíz como una letra: $3x+4x=7x$, pero $x+y$ no se reduce.",
)

B["2M-NUM-RAIZ-08"] = dict(
    objetivo="Multiplicar expresiones con raíces usando la distributividad y los productos notables.",
    explicacion=[
        r"Para multiplicar expresiones con raíces se aplica la \textbf{propiedad distributiva} y los \textbf{productos "
        r"notables}, igual que con expresiones algebraicas.",
        r"Un caso muy útil es el producto de \textbf{conjugados}: $(\sqrt a+b)(\sqrt a-b)=a-b^2$. Las raíces cuadradas "
        r"desaparecen.",
        r"En el cuadrado de un binomio con raíces hay que recordar el término central: $(1+\sqrt3)^2=1+2\sqrt3+3$.",
    ],
    definiciones=[dict(titulo="Productos notables", contenido=r"(a+b)^2=a^2+2ab+b^2\qquad(a+b)(a-b)=a^2-b^2")],
    pasos=[
        r"Identifica si es distributividad o un producto notable.",
        r"Desarrolla.",
        r"Simplifica raíces y reduce términos semejantes.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\sqrt{2}\left(\sqrt{8}+3\right)$.",
             pasos=[r"$\sqrt2\cdot\sqrt8=\sqrt{16}=4$.", r"$\sqrt2\cdot3=3\sqrt2$."],
             resultado=r"$\ro{4+3\sqrt{2}}$"),
        dict(enunciado=r"Calcula $\left(\sqrt{5}+2\right)\left(\sqrt{5}-2\right)$.",
             pasos=[r"Son conjugados: $\left(\sqrt5\right)^2-2^2=5-4$."],
             resultado=r"$\ro{1}$"),
        dict(enunciado=r"Calcula $\left(1+\sqrt{3}\right)^2$.",
             pasos=[r"$1^2+2\cdot1\cdot\sqrt3+\left(\sqrt3\right)^2=1+2\sqrt3+3$."],
             resultado=r"$\ro{4+2\sqrt{3}}$"),
    ],
    error_frecuente=r"Olvidar el término central: $(1+\sqrt3)^2\neq1+3$.",
    consejo=r"El producto de conjugados es la herramienta clave para racionalizar.",
)

B["2M-NUM-RAIZ-09"] = dict(
    objetivo="Calcular raíces de raíces y operar raíces de distinto índice.",
    explicacion=[
        r"La \textbf{raíz de una raíz} es una sola raíz cuyo índice es el producto de los índices: "
        r"$\sqrt[m]{\sqrt[n]a}=\sqrt[mn]a$.",
        r"Para multiplicar o dividir raíces de \textbf{distinto índice}, primero se llevan a un \textbf{índice común} (el "
        r"m.c.m. de los índices). Para eso se amplifica cada raíz: se multiplica el índice y el exponente del radicando por "
        r"el mismo número, $\sqrt[n]{a^m}=\sqrt[nk]{a^{mk}}$.",
    ],
    definiciones=[dict(titulo="Propiedades", contenido=r"\sqrt[m]{\sqrt[n]{a}}=\sqrt[m\cdot n]{a}\qquad\sqrt[n]{a^m}=\sqrt[n\cdot k]{a^{m\cdot k}}")],
    pasos=[
        r"Calcula el m.c.m. de los índices.",
        r"Amplifica cada raíz a ese índice.",
        r"Opera como raíces de igual índice y simplifica.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\sqrt{\sqrt[3]{64}}$.",
             pasos=[r"$\sqrt[2\cdot3]{64}=\sqrt[6]{64}$.", r"$2^6=64$."],
             resultado=r"$\ro{2}$"),
        dict(enunciado=r"Escribe $\sqrt{2}\cdot\sqrt[3]{2}$ como una sola raíz.",
             pasos=[r"m.c.m.$(2,3)=6$.", r"$\sqrt2=\sqrt[6]{2^3}$ y $\sqrt[3]2=\sqrt[6]{2^2}$.", r"$\sqrt[6]{2^5}$."],
             resultado=r"$\ro{\sqrt[6]{32}}$"),
        dict(enunciado=r"Simplifica $\dfrac{\sqrt{3}}{\sqrt[4]{3}}$.",
             pasos=[r"$\sqrt3=\sqrt[4]{3^2}=\sqrt[4]9$.", r"$\sqrt[4]{9:3}$."],
             resultado=r"$\ro{\sqrt[4]{3}}$"),
    ],
    error_frecuente=r"Amplificar solo el índice sin elevar el radicando: $\sqrt2\neq\sqrt[6]2$.",
    consejo=r"Pasar a exponentes fraccionarios ayuda: $2^{\frac12}\cdot2^{\frac13}=2^{\frac56}$.",
)

B["2M-NUM-RAIZ-10"] = dict(
    objetivo="Racionalizar denominadores con un solo término.",
    explicacion=[
        r"\textbf{Racionalizar} es transformar una fracción para que su denominador no tenga raíces. Se amplifica la fracción "
        r"(se multiplica arriba y abajo) por una expresión que haga exacta la raíz del denominador.",
        r"Si el denominador es $\sqrt b$, se amplifica por $\sqrt b$, porque $\sqrt b\cdot\sqrt b=b$. Si es $\sqrt[n]{b^m}$, "
        r"se amplifica por $\sqrt[n]{b^{n-m}}$, para completar $\sqrt[n]{b^n}=b$.",
    ],
    definiciones=[dict(titulo="Racionalización", contenido=r"\dfrac{a}{\sqrt{b}}=\dfrac{a\sqrt{b}}{b}\qquad\dfrac{a}{\sqrt[n]{b^m}}=\dfrac{a\sqrt[n]{b^{n-m}}}{b}")],
    pasos=[
        r"Identifica qué falta para que la raíz del denominador sea exacta.",
        r"Amplifica numerador y denominador por esa raíz.",
        r"Simplifica.",
    ],
    ejemplos=[
        dict(enunciado=r"Racionaliza $\dfrac{6}{\sqrt{3}}$.",
             pasos=[r"Se amplifica por $\sqrt3$: $\dfrac{6\sqrt3}{3}$.", r"Se simplifica $6:3$."],
             resultado=r"$\ro{2\sqrt{3}}$"),
        dict(enunciado=r"Racionaliza $\dfrac{5}{2\sqrt{5}}$.",
             pasos=[r"$\dfrac{5\sqrt5}{2\cdot5}=\dfrac{\sqrt5}{2}$."],
             resultado=r"$\ro{\dfrac{\sqrt{5}}{2}}$"),
        dict(enunciado=r"Racionaliza $\dfrac{4}{\sqrt[3]{2}}$.",
             pasos=[r"Falta $2^2$ para completar $2^3$: se amplifica por $\sqrt[3]{4}$.", r"$\dfrac{4\sqrt[3]4}{2}$."],
             resultado=r"$\ro{2\sqrt[3]{4}}$"),
    ],
    error_frecuente=r"Multiplicar solo el denominador: eso cambia el valor de la fracción.",
    consejo=r"Amplificar por $\dfrac{\sqrt b}{\sqrt b}$ es multiplicar por $1$: el valor no cambia.",
)

B["2M-NUM-RAIZ-11"] = dict(
    objetivo="Racionalizar denominadores que son binomios con raíces cuadradas.",
    explicacion=[
        r"Si el denominador es un binomio con raíces cuadradas, como $\sqrt a+\sqrt b$ o $\sqrt a-2$, se amplifica por su "
        r"\textbf{conjugado}: el mismo binomio con el signo central cambiado.",
        r"Así, el denominador queda como suma por diferencia: $(\sqrt a+\sqrt b)(\sqrt a-\sqrt b)=a-b$, sin raíces.",
    ],
    definiciones=[dict(titulo="Conjugado", contenido=r"\dfrac{c}{\sqrt{a}+\sqrt{b}}\cdot\dfrac{\sqrt{a}-\sqrt{b}}{\sqrt{a}-\sqrt{b}}=\dfrac{c\left(\sqrt{a}-\sqrt{b}\right)}{a-b}")],
    pasos=[
        r"Escribe el conjugado del denominador.",
        r"Amplifica numerador y denominador por él.",
        r"Desarrolla el denominador como diferencia de cuadrados y simplifica.",
    ],
    ejemplos=[
        dict(enunciado=r"Racionaliza $\dfrac{1}{\sqrt{5}-2}$.",
             pasos=[r"Conjugado: $\sqrt5+2$.", r"Denominador: $5-4=1$."],
             resultado=r"$\ro{\sqrt5+2}$"),
        dict(enunciado=r"Racionaliza $\dfrac{2}{\sqrt{3}+1}$.",
             pasos=[r"Conjugado: $\sqrt3-1$.", r"$\dfrac{2(\sqrt3-1)}{3-1}=\dfrac{2(\sqrt3-1)}{2}$."],
             resultado=r"$\ro{\sqrt3-1}$"),
        dict(enunciado=r"Racionaliza $\dfrac{\sqrt2}{\sqrt3-\sqrt2}$.",
             pasos=[r"Conjugado: $\sqrt3+\sqrt2$.", r"Numerador: $\sqrt2\cdot\sqrt3+\sqrt2\cdot\sqrt2=\sqrt6+2$.", r"Denominador: $3-2=1$."],
             resultado=r"$\ro{\sqrt6+2}$"),
    ],
    error_frecuente=r"Amplificar por el mismo binomio en vez de su conjugado: el denominador seguiría con raíces.",
    consejo=r"El conjugado solo cambia el signo del medio.",
)

B["2M-NUM-RAIZ-12"] = dict(
    objetivo="Estimar el valor de expresiones con raíces.",
    explicacion=[
        r"Para estimar una expresión con raíces, primero se simplifica (extrayendo factores o racionalizando) y luego se "
        r"reemplazan las raíces por aproximaciones conocidas: $\sqrt2\approx1{,}414$, $\sqrt3\approx1{,}732$, "
        r"$\sqrt5\approx2{,}236$.",
        r"Simplificar antes reduce los cálculos y el error. La estimación también permite saber si una expresión es positiva "
        r"o negativa.",
    ],
    pasos=[
        r"Simplifica la expresión.",
        r"Reemplaza las raíces por sus aproximaciones.",
        r"Calcula y redondea razonablemente.",
    ],
    ejemplos=[
        dict(enunciado=r"Estima $\sqrt{50}+1$.",
             pasos=[r"$\sqrt{50}=5\sqrt2\approx5\cdot1{,}414=7{,}07$.", r"$7{,}07+1$."],
             resultado=r"$\approx\ro{8{,}07}$"),
        dict(enunciado=r"Estima $\dfrac{6}{\sqrt{3}}$.",
             pasos=[r"Racionalizando: $2\sqrt3\approx2\cdot1{,}732$."],
             resultado=r"$\approx\ro{3{,}46}$"),
        dict(enunciado=r"¿Es positivo $3-\sqrt{5}$?",
             pasos=[r"$\sqrt5\approx2{,}236<3$.", r"$3-2{,}236=0{,}764$."],
             resultado=r"\ro{sí}: $\approx0{,}76$"),
    ],
    error_frecuente=r"Aproximar cada raíz con pocos decimales y luego multiplicar por números grandes, aumentando el error.",
    consejo=r"Usa al menos tres decimales en las raíces y redondea solo al final.",
)

B["2M-NUM-RAIZ-13"] = dict(
    objetivo="Resolver problemas que involucran raíces.",
    explicacion=[
        r"Aplica los cuatro pasos: \textbf{1)} identificar qué se pregunta, \textbf{2)} reconocer los datos útiles, "
        r"\textbf{3)} plantear una estrategia y llevarla a cabo, \textbf{4)} comprobar la solución.",
        r"Las raíces aparecen al despejar medidas en fórmulas con potencias: lado de un cuadrado conocida su área "
        r"($\sqrt A$), arista de un cubo conocido su volumen ($\sqrt[3]V$), diagonales e hipotenusas.",
    ],
    pasos=[
        r"Plantea la medida pedida con una raíz.",
        r"Simplifica la raíz.",
        r"Responde con el valor exacto y, si se pide, una aproximación.",
    ],
    ejemplos=[
        dict(enunciado=r"La diagonal de un cuadrado de lado $6$ cm mide $\sqrt{6^2+6^2}$. Exprésala en su forma más simple.",
             pasos=[r"$\sqrt{72}=\sqrt{36\cdot2}=6\sqrt2$."],
             resultado=r"$\ro{6\sqrt2}\approx8{,}49$ cm"),
        dict(enunciado=r"Un cubo tiene $54$ cm$^3$ de volumen. Expresa la medida de su arista en su forma más simple.",
             pasos=[r"$a=\sqrt[3]{54}=\sqrt[3]{27\cdot2}=3\sqrt[3]2$."],
             resultado=r"$\ro{3\sqrt[3]{2}}\approx3{,}78$ cm"),
        dict(enunciado=r"Un terreno cuadrado tiene $200$ m$^2$. ¿Cuánto mide su perímetro?",
             pasos=[r"Lado: $\sqrt{200}=10\sqrt2$.", r"Perímetro: $4\cdot10\sqrt2=40\sqrt2$."],
             resultado=r"$\ro{40\sqrt{2}}\approx56{,}6$ m"),
    ],
    error_frecuente=r"Dejar la raíz sin simplificar o aproximar antes de terminar.",
    consejo=r"Primero el valor exacto simplificado; al final, la aproximación.",
)
