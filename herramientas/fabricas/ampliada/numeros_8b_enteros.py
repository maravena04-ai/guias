"""Teoría ampliada 8B-NUM-ENT (Multiplicación y división de números enteros)."""

CONTENIDO = "8B-NUM-ENT"
CARPETA = "contenido/numeros/8B/enteros"

B = {}

B["8B-NUM-ENT-01"] = dict(
    objetivo="Multiplicar números enteros aplicando la regla de los signos.",
    explicacion=[
        r"Multiplicar un número natural por un entero es sumar varias veces ese entero. Por ejemplo, $3\cdot(-4)$ son $3$ "
        r"grupos de $4$ fichas negativas [[fig:8B-NUM-ENT-F001]]: en total hay $12$ fichas negativas, así que "
        r"$3\cdot(-4)=-12$.",
        r"Para cualquier par de enteros, el valor absoluto del producto es el producto de los valores absolutos, y el "
        r"signo se obtiene con la \textbf{regla de los signos}: si los factores tienen \textbf{igual signo}, el producto es "
        r"\textbf{positivo}; si tienen \textbf{distinto signo}, es \textbf{negativo}.",
        r"Con más de dos factores se multiplica de a dos, aplicando la regla en cada paso.",
    ],
    definiciones=[dict(titulo="Regla de los signos",
                       contenido=r"(+)\cdot(+)=+\qquad(-)\cdot(-)=+\qquad(+)\cdot(-)=-\qquad(-)\cdot(+)=-")],
    pasos=[
        r"Multiplica los valores absolutos.",
        r"Determina el signo: igual signo, positivo; distinto signo, negativo.",
        r"Con varios factores, repite de a dos.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $(-8)\cdot(-3)$.",
             pasos=[r"Valores absolutos: $8\cdot3=24$.", r"Igual signo (ambos negativos): positivo."],
             resultado=r"\ro{$24$}"),
        dict(enunciado=r"Calcula $12\cdot(-5)$.",
             pasos=[r"Valores absolutos: $12\cdot5=60$.", r"Distinto signo: negativo."],
             resultado=r"\ro{$-60$}"),
        dict(enunciado=r"Calcula $(-2)\cdot(-3)\cdot(-5)$.",
             pasos=[r"Primero $(-2)\cdot(-3)=6$ (igual signo).", r"Luego $6\cdot(-5)=-30$ (distinto signo)."],
             resultado=r"\ro{$-30$}"),
    ],
    error_frecuente=r"Aplicar la regla de los signos de la multiplicación a la suma: $(-3)+(-5)$ no es $8$, sino $-8$. "
                    r"«Menos por menos es más» vale solo para multiplicar y dividir.",
    consejo=r"Decide el signo antes de calcular y escríbelo primero: así no se te olvida.",
)

B["8B-NUM-ENT-02"] = dict(
    objetivo="Justificar por qué el producto de dos números negativos es positivo.",
    explicacion=[
        r"La regla «negativo por negativo da positivo» no es arbitraria: es la única que mantiene las regularidades de la "
        r"multiplicación. Una forma de verlo es con un \textbf{patrón}.",
        r"En la secuencia $2\cdot(-3)=-6$, $1\cdot(-3)=-3$, $0\cdot(-3)=0$, cada vez que el primer factor baja en $1$, el "
        r"producto \textbf{aumenta en $3$}. Si el patrón continúa, $(-1)\cdot(-3)=3$ y $(-2)\cdot(-3)=6$.",
        r"Otra forma usa la propiedad distributiva y los opuestos: como $5+(-5)=0$, se tiene $(-2)\cdot\bigl(5+(-5)\bigr)=0$. "
        r"Al distribuir queda $(-2)\cdot5+(-2)\cdot(-5)=0$, es decir, $-10+(-2)\cdot(-5)=0$. Para que la suma dé $0$, "
        r"$(-2)\cdot(-5)$ debe ser $10$.",
    ],
    pasos=[
        r"Escribe una secuencia de productos con el mismo segundo factor negativo.",
        r"Observa cuánto cambia el producto en cada paso.",
        r"Continúa el patrón hasta los primeros factores negativos.",
    ],
    ejemplos=[
        dict(enunciado=r"Usa un patrón para mostrar cuánto vale $(-2)\cdot(-3)$.",
             pasos=[r"$2\cdot(-3)=-6$, $1\cdot(-3)=-3$, $0\cdot(-3)=0$: el producto aumenta de $3$ en $3$.",
                    r"Continuando: $(-1)\cdot(-3)=3$ y $(-2)\cdot(-3)=6$."],
             resultado=r"$(-2)\cdot(-3)=\ro{6}$"),
        dict(enunciado=r"Usa la propiedad distributiva para mostrar que $(-2)\cdot(-5)=10$.",
             pasos=[r"$(-2)\cdot\bigl(5+(-5)\bigr)=(-2)\cdot0=0$.",
                    r"Distribuyendo: $(-2)\cdot5+(-2)\cdot(-5)=-10+(-2)\cdot(-5)$.",
                    r"Para que $-10+(-2)\cdot(-5)=0$, el producto debe ser el opuesto de $-10$."],
             resultado=r"$(-2)\cdot(-5)=\ro{10}$"),
        dict(enunciado=r"Un estanque pierde $4$ litros por hora. ¿Cuánta agua tenía hace $3$ horas respecto de ahora?",
             pasos=[r"Cambio por hora: $-4$ L. «Hace $3$ horas» es tiempo $-3$.",
                    r"$(-3)\cdot(-4)=12$: hace $3$ horas tenía $12$ L más que ahora."],
             resultado=r"\ro{$12$ litros más}"),
    ],
    error_frecuente=r"Creer que el resultado es negativo porque «hay negativos». El signo depende de cuántos factores "
                    r"negativos hay, no de que aparezcan.",
    consejo=r"Si dudas, arma la secuencia de productos: el patrón siempre te dará la respuesta.",
)

B["8B-NUM-ENT-03"] = dict(
    objetivo="Reconocer el efecto de multiplicar un entero por $0$, por $1$ y por $-1$.",
    explicacion=[
        r"Hay tres multiplicaciones especiales. Por $0$: cualquier número multiplicado por $0$ da $0$ (tomar $0$ veces algo "
        r"es no tener nada). Por $1$: el número no cambia; por eso el $1$ es el \textbf{elemento neutro} de la multiplicación.",
        r"Por $-1$: se obtiene el \textbf{opuesto} del número, es decir, el que está a la misma distancia del $0$ al otro "
        r"lado de la recta. Por eso el signo «$-$» delante de un número o de un paréntesis se puede interpretar como "
        r"multiplicar por $-1$.",
        r"Así, cada signo menos que se agrega cambia el signo del resultado: $-(-(-6))$ tiene tres cambios de signo.",
    ],
    definiciones=[dict(titulo="Productos especiales", contenido=r"a\cdot0=0\qquad\qquad a\cdot1=a\qquad\qquad a\cdot(-1)=-a")],
    pasos=[
        r"Si hay un factor $0$, el producto es $0$.",
        r"Los factores $1$ se pueden ignorar.",
        r"Cada factor $-1$ (o signo menos) cambia el signo del resultado.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $(-357)\cdot0$ y $0\cdot(-8)$.",
             pasos=[r"Cualquier número por $0$ da $0$, en cualquier orden."],
             resultado=r"\ro{$0$} y \ro{$0$}"),
        dict(enunciado=r"Calcula $(-1)\cdot(-23)$.",
             pasos=[r"Multiplicar por $-1$ da el opuesto.", r"El opuesto de $-23$ es $23$."],
             resultado=r"\ro{$23$}"),
        dict(enunciado=r"Calcula $-(-(-6))$.",
             pasos=[r"Hay tres signos menos: equivale a $(-1)\cdot(-1)\cdot(-1)\cdot6$.",
                    r"Tres factores negativos (cantidad impar): resultado negativo."],
             resultado=r"\ro{$-6$}"),
    ],
    error_frecuente=r"Pensar que $a\cdot0=a$, confundiendo la multiplicación por $0$ con la suma de $0$. Es la suma la "
                    r"que deja el número igual: $a+0=a$.",
    consejo=r"Cuenta los signos menos: si son pares, el resultado es positivo; si son impares, negativo.",
)

B["8B-NUM-ENT-04"] = dict(
    objetivo="Determinar el signo de un producto de varios factores contando los factores negativos.",
    explicacion=[
        r"Al multiplicar varios enteros, cada par de factores negativos da un producto positivo. Por eso, para saber el "
        r"signo basta \textbf{contar los factores negativos}: si la cantidad es \textbf{par}, se agrupan todos en parejas y "
        r"el producto es positivo; si es \textbf{impar}, sobra uno y el producto es negativo.",
        r"El valor absoluto del resultado es el producto de los valores absolutos. Y si algún factor es $0$, el producto es "
        r"$0$, sin importar los demás.",
    ],
    definiciones=[dict(titulo="Signo de un producto",
                       contenido=r"\text{cantidad par de factores negativos: }+\qquad\text{cantidad impar: }-")],
    pasos=[
        r"Revisa si hay un factor $0$: en ese caso el resultado es $0$.",
        r"Cuenta los factores negativos para decidir el signo.",
        r"Multiplica los valores absolutos y escribe el resultado con su signo.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $(-2)\cdot3\cdot(-1)\cdot(-5)$.",
             pasos=[r"Factores negativos: $-2$, $-1$ y $-5$; son tres (impar): negativo.",
                    r"Valores absolutos: $2\cdot3\cdot1\cdot5=30$."],
             resultado=r"\ro{$-30$}"),
        dict(enunciado=r"Calcula el producto de $20$ factores iguales a $-1$.",
             pasos=[r"$20$ factores negativos: cantidad par, positivo.", r"Valor absoluto: $1$."],
             resultado=r"\ro{$1$}"),
        dict(enunciado=r"Calcula $(-4)\cdot7\cdot0\cdot(-9)$.",
             pasos=[r"Hay un factor $0$."],
             resultado=r"\ro{$0$}"),
    ],
    error_frecuente=r"Contar todos los factores en lugar de solo los negativos: $(-2)\cdot3\cdot5$ tiene tres factores, "
                    r"pero un solo negativo, así que es negativo ($-30$).",
    consejo=r"Marca con un círculo los factores negativos antes de contar.",
)

B["8B-NUM-ENT-05"] = dict(
    objetivo="Dividir números enteros aplicando la regla de los signos y justificarla con la multiplicación.",
    explicacion=[
        r"La división es la operación inversa de la multiplicación: $a:b=c$ significa que $b\cdot c=a$. Por eso la "
        r"división de enteros cumple la \textbf{misma regla de los signos}: igual signo, cociente positivo; distinto signo, "
        r"cociente negativo.",
        r"Por ejemplo, $(-48):(-8)=6$ porque $(-8)\cdot6=-48$. Si el cociente fuera $-6$, se tendría $(-8)\cdot(-6)=48$, "
        r"que no es $-48$.",
        r"\textbf{No se puede dividir por cero}: no existe ningún número $c$ tal que $0\cdot c$ dé un número distinto de "
        r"$0$. En cambio, $0$ dividido por cualquier número distinto de cero es $0$.",
    ],
    definiciones=[dict(titulo="División", contenido=r"a:b=c\quad\Longleftrightarrow\quad b\cdot c=a,\qquad b\neq0")],
    pasos=[
        r"Divide los valores absolutos.",
        r"Aplica la regla de los signos.",
        r"Comprueba multiplicando el cociente por el divisor.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $(-48):(-8)$.",
             pasos=[r"$48:8=6$; igual signo: positivo.", r"Comprobación: $(-8)\cdot6=-48$ \checkmark"],
             resultado=r"\ro{$6$}"),
        dict(enunciado=r"Calcula $35:(-7)$.",
             pasos=[r"$35:7=5$; distinto signo: negativo.", r"Comprobación: $(-7)\cdot(-5)=35$ \checkmark"],
             resultado=r"\ro{$-5$}"),
        dict(enunciado=r"¿Cuánto es $0:(-9)$? ¿Y $(-9):0$?",
             pasos=[r"$0:(-9)=0$, porque $(-9)\cdot0=0$.",
                    r"$(-9):0$ no existe: ningún número multiplicado por $0$ da $-9$."],
             resultado=r"$0:(-9)=\ro{0}$; $(-9):0$ \ro{no está definida}"),
    ],
    error_frecuente=r"Decir que $(-9):0=0$ o que $(-9):0=-9$. La división por cero no está definida.",
    consejo=r"Comprueba siempre una división con la multiplicación: si no se cumple, revisa el signo.",
)

B["8B-NUM-ENT-06"] = dict(
    objetivo="Relacionar multiplicación y división de enteros para comprobar resultados y encontrar factores desconocidos.",
    explicacion=[
        r"Cada multiplicación entre enteros distintos de cero da origen a dos divisiones: si $a\cdot b=c$, entonces "
        r"$c:a=b$ y $c:b=a$. Esto se llama una \textbf{familia de operaciones}.",
        r"Esta relación sirve para dos cosas: \textbf{comprobar} una división (multiplicando el cociente por el divisor) y "
        r"encontrar un \textbf{término desconocido} en una igualdad, «deshaciendo» la operación con su inversa.",
    ],
    definiciones=[dict(titulo="Familia de operaciones",
                       contenido=r"a\cdot b=c\quad\Longleftrightarrow\quad c:a=b\quad\text{y}\quad c:b=a\qquad(a,b\neq0)")],
    pasos=[
        r"Identifica qué término falta.",
        r"Si falta un factor, divide el producto por el factor conocido.",
        r"Si falta el dividendo, multiplica el cociente por el divisor. Comprueba.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe las dos divisiones que se obtienen de $(-6)\cdot4=-24$.",
             pasos=[r"Se divide el producto por cada factor."],
             resultado=r"\ro{$(-24):(-6)=4$} y \ro{$(-24):4=-6$}"),
        dict(enunciado=r"Encuentra $\square$ en $(-9)\cdot\square=54$.",
             pasos=[r"Falta un factor: $\square=54:(-9)$.", r"$54:9=6$; distinto signo: $-6$.",
                    r"Comprobación: $(-9)\cdot(-6)=54$ \checkmark"],
             resultado=r"$\square=\ro{-6}$"),
        dict(enunciado=r"Encuentra $\square$ en $\square:(-3)=-12$.",
             pasos=[r"Falta el dividendo: $\square=(-12)\cdot(-3)$.", r"$=36$.",
                    r"Comprobación: $36:(-3)=-12$ \checkmark"],
             resultado=r"$\square=\ro{36}$"),
    ],
    error_frecuente=r"Usar la misma operación en vez de la inversa: en $(-9)\cdot\square=54$, multiplicar $54\cdot(-9)$ no "
                    r"da el factor, porque la operación inversa de multiplicar es dividir.",
    consejo=r"Reemplaza tu respuesta en la igualdad original: es la forma más segura de comprobar.",
)

B["8B-NUM-ENT-07"] = dict(
    objetivo="Aplicar las propiedades de la multiplicación de enteros para calcular de forma más simple.",
    explicacion=[
        r"La multiplicación de enteros cumple las mismas propiedades que la de naturales. \textbf{Conmutativa}: el orden de "
        r"los factores no altera el producto ($a\cdot b=b\cdot a$). \textbf{Asociativa}: se pueden agrupar los factores de "
        r"distintas formas ($(a\cdot b)\cdot c=a\cdot(b\cdot c)$).",
        r"\textbf{Distributiva} respecto de la suma: $a\cdot(b+c)=a\cdot b+a\cdot c$. Permite descomponer un factor "
        r"difícil, por ejemplo $102=100+2$.",
        r"Combinando estas propiedades se pueden reordenar y agrupar factores para formar productos fáciles, como "
        r"$4\cdot25=100$ o $2\cdot5=10$.",
    ],
    definiciones=[dict(titulo="Propiedades",
                       contenido=r"a\cdot b=b\cdot a\qquad(a\cdot b)\cdot c=a\cdot(b\cdot c)\qquad a\cdot(b+c)=a\cdot b+a\cdot c")],
    pasos=[
        r"Busca factores que formen productos sencillos ($10$, $100$, $1{.}000$).",
        r"Reordena y agrupa usando las propiedades conmutativa y asociativa.",
        r"Si un factor es cercano a un número redondo, descomponlo y usa la distributiva.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $(-5)\cdot102$ usando la propiedad distributiva.",
             pasos=[r"$102=100+2$: $(-5)\cdot(100+2)=(-5)\cdot100+(-5)\cdot2$.", r"$=-500-10=-510$."],
             resultado=r"\ro{$-510$}"),
        dict(enunciado=r"Calcula $(-4)\cdot(-8)\cdot(-25)$ de forma conveniente.",
             pasos=[r"Se agrupan $(-4)$ y $(-25)$: $[(-4)\cdot(-25)]\cdot(-8)$.", r"$=100\cdot(-8)=-800$."],
             resultado=r"\ro{$-800$}"),
        dict(enunciado=r"Calcula $(-7)\cdot99$.",
             pasos=[r"$99=100-1$: $(-7)\cdot100-(-7)\cdot1$.", r"$=-700+7=-693$."],
             resultado=r"\ro{$-693$}"),
    ],
    error_frecuente=r"Al distribuir, multiplicar solo el primer término: $(-5)\cdot(100+2)\neq-500+2$. El factor "
                    r"multiplica a cada término del paréntesis.",
    consejo=r"Antes de calcular, mira si hay un $25$ y un $4$, o un $5$ y un número par: agrúpalos primero.",
)

B["8B-NUM-ENT-08"] = dict(
    objetivo="Encontrar múltiplos y divisores de números enteros, incluidos los negativos.",
    explicacion=[
        r"En los enteros, $d$ divide a $a$ si existe un entero $k$ tal que $a=d\cdot k$. Como $a=d\cdot k$ también se "
        r"puede escribir $a=(-d)\cdot(-k)$, si $d$ es divisor de $a$, también lo es $-d$. Por eso los divisores aparecen "
        r"en \textbf{pares de opuestos}.",
        r"Los \textbf{múltiplos} de un entero se obtienen multiplicándolo por todos los enteros: $\ldots,-2,-1,0,1,2,\ldots$ "
        r"Por eso incluyen el $0$ y números negativos, y un número y su opuesto tienen los mismos múltiplos.",
    ],
    definiciones=[dict(titulo="Divisibilidad en $\\mathbb{Z}$",
                       contenido=r"d\text{ divide a }a\Leftrightarrow a=d\cdot k,\ k\in\mathbb{Z}")],
    pasos=[
        r"Encuentra los divisores positivos como en los naturales.",
        r"Agrega sus opuestos.",
        r"Para múltiplos, multiplica por enteros positivos, negativos y por $0$.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe todos los divisores de $-12$.",
             pasos=[r"Divisores positivos de $12$: $1, 2, 3, 4, 6, 12$.", r"Se agregan sus opuestos."],
             resultado=r"\ro{$\pm1,\ \pm2,\ \pm3,\ \pm4,\ \pm6,\ \pm12$}"),
        dict(enunciado=r"Escribe algunos múltiplos de $-5$.",
             pasos=[r"$(-5)\cdot k$ con $k=\ldots,-3,-2,-1,0,1,2,3,\ldots$"],
             resultado=r"\ro{$\ldots,\ -15,\ -10,\ -5,\ 0,\ 5,\ 10,\ 15,\ \ldots$} (los mismos que de $5$)"),
        dict(enunciado=r"¿Es $-36$ múltiplo de $-4$? Justifica.",
             pasos=[r"Se busca un entero $k$ con $(-4)\cdot k=-36$.", r"$k=(-36):(-4)=9$, que es entero."],
             resultado=r"\ro{sí}, porque $(-4)\cdot9=-36$"),
    ],
    error_frecuente=r"Olvidar los divisores negativos: $-12$ tiene $12$ divisores enteros, no $6$.",
    consejo=r"Los divisores de $a$ y de $-a$ son exactamente los mismos.",
)

B["8B-NUM-ENT-09"] = dict(
    objetivo="Resolver operaciones combinadas con números enteros respetando la prioridad.",
    explicacion=[
        r"Cuando hay varias operaciones se respeta la \textbf{prioridad}: \textbf{1)} paréntesis (de adentro hacia afuera), "
        r"\textbf{2)} multiplicaciones y divisiones de izquierda a derecha, \textbf{3)} adiciones y sustracciones de "
        r"izquierda a derecha.",
        r"Con enteros hay que aplicar en cada paso la regla correspondiente: la de los signos para multiplicar y dividir, y "
        r"las reglas de la adición para sumar y restar.",
    ],
    pasos=[
        r"Resuelve los paréntesis.",
        r"Resuelve multiplicaciones y divisiones de izquierda a derecha.",
        r"Resuelve sumas y restas de izquierda a derecha.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $20+(-5)\cdot3$.",
             pasos=[r"Primero la multiplicación: $(-5)\cdot3=-15$.", r"Luego la suma: $20+(-15)=5$."],
             resultado=r"\ro{$5$}"),
        dict(enunciado=r"Calcula $(-7+3)\cdot(-5)$.",
             pasos=[r"Paréntesis: $-7+3=-4$.", r"$(-4)\cdot(-5)=20$."],
             resultado=r"\ro{$20$}"),
        dict(enunciado=r"Calcula $-18:(-3)-4\cdot(-2)$.",
             pasos=[r"División: $-18:(-3)=6$. Multiplicación: $4\cdot(-2)=-8$.", r"$6-(-8)=6+8=14$."],
             resultado=r"\ro{$14$}"),
    ],
    error_frecuente=r"Sumar antes de multiplicar: en $20+(-5)\cdot3$, hacer $20+(-5)=15$ y luego $15\cdot3=45$ es incorrecto.",
    consejo=r"Subraya las multiplicaciones y divisiones antes de empezar: son lo primero que se resuelve fuera de los paréntesis.",
)

B["8B-NUM-ENT-10"] = dict(
    objetivo="Eliminar paréntesis precedidos de signo menos y de un factor.",
    explicacion=[
        r"Un signo $-$ delante de un paréntesis equivale a multiplicar por $-1$. Por eso, al eliminarlo, \textbf{cambia el "
        r"signo de cada término} del interior: $-(7-12)=-7+12$. Un signo $+$ delante deja los términos igual.",
        r"Si delante hay un factor, como $-2\cdot(4-9)$, se aplica la propiedad distributiva: se multiplica cada término "
        r"del paréntesis por $-2$, con su signo.",
        r"También se puede resolver primero el interior del paréntesis y luego operar; ambos caminos dan el mismo resultado "
        r"y sirven para comprobar.",
    ],
    definiciones=[dict(titulo="Signo menos delante de un paréntesis", contenido=r"-(a+b)=-a-b\qquad\qquad-(a-b)=-a+b")],
    pasos=[
        r"Identifica el signo o factor que precede al paréntesis.",
        r"Si es $-$, cambia el signo de todos los términos; si es un factor, multiplícalo por cada término.",
        r"Resuelve las sumas y restas que queden.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $-(7-12)$.",
             pasos=[r"Se cambian los signos: $-7+12$.", r"$=5$. (Comprobación: $7-12=-5$ y su opuesto es $5$.)"],
             resultado=r"\ro{$5$}"),
        dict(enunciado=r"Calcula $15-(-3+8-2)$.",
             pasos=[r"Se cambian los signos de los tres términos: $15+3-8+2$.", r"$=12$."],
             resultado=r"\ro{$12$}"),
        dict(enunciado=r"Calcula $-2\cdot(4-9)$ de dos maneras.",
             pasos=[r"Distribuyendo: $(-2)\cdot4+(-2)\cdot(-9)=-8+18=10$.",
                    r"Resolviendo primero el paréntesis: $-2\cdot(-5)=10$ \checkmark"],
             resultado=r"\ro{$10$}"),
    ],
    error_frecuente=r"Cambiar solo el signo del primer término: $15-(-3+8-2)\neq15+3+8-2$. Todos los términos cambian.",
    consejo=r"Cuenta los términos dentro del paréntesis y verifica que cambiaste el mismo número de signos.",
)

B["8B-NUM-ENT-11"] = dict(
    objetivo="Calcular e interpretar el promedio de números enteros.",
    explicacion=[
        r"El \textbf{promedio} (o media aritmética) de varios números es la suma de todos ellos dividida por la cantidad de "
        r"datos. Representa el valor que tendría cada dato si todos fueran iguales.",
        r"Con números enteros, la suma puede ser negativa y entonces el promedio también lo es. Por ejemplo, el promedio de "
        r"temperaturas bajo cero es una temperatura bajo cero. Si la división no es exacta, el promedio puede no ser entero.",
        r"Conociendo el promedio y la cantidad de datos se puede recuperar la suma: suma $=$ promedio $\cdot$ cantidad.",
    ],
    definiciones=[dict(titulo="Promedio", contenido=r"\bar{x}=\dfrac{a_1+a_2+\dots+a_n}{n}")],
    pasos=[
        r"Suma todos los datos con sus signos.",
        r"Cuenta cuántos datos hay.",
        r"Divide la suma por la cantidad, aplicando la regla de los signos.",
    ],
    ejemplos=[
        dict(enunciado=r"Las temperaturas mínimas de $5$ días fueron $-3$, $2$, $-6$, $-1$ y $-2$ °C. Calcula el promedio.",
             pasos=[r"Suma: $-3+2-6-1-2=-10$.", r"Promedio: $(-10):5=-2$."],
             resultado=r"\ro{$-2$ °C}"),
        dict(enunciado=r"El promedio de $4$ números es $-5$. ¿Cuánto suman?",
             pasos=[r"Suma $=$ promedio $\cdot$ cantidad: $4\cdot(-5)$."],
             resultado=r"\ro{$-20$}"),
        dict(enunciado=r"Tres números tienen promedio $-4$. Si dos de ellos son $-10$ y $3$, ¿cuál es el tercero?",
             pasos=[r"Suma total: $3\cdot(-4)=-12$.", r"Suma de los conocidos: $-10+3=-7$.", r"Tercero: $-12-(-7)=-5$."],
             resultado=r"\ro{$-5$}"),
    ],
    error_frecuente=r"Sumar los valores absolutos sin considerar los signos: con $-3, 2, -6, -1, -2$ eso daría $14$, y el "
                    r"promedio saldría positivo, aunque casi todos los días hizo bajo cero.",
    consejo=r"El promedio debe quedar entre el menor y el mayor de los datos: úsalo para revisar.",
)

B["8B-NUM-ENT-12"] = dict(
    objetivo="Identificar la regla de secuencias con números enteros y continuarlas.",
    explicacion=[
        r"En una \textbf{secuencia} cada término se obtiene del anterior aplicando una regla. Las más comunes son "
        r"\textbf{sumar un mismo entero} $d$ (que puede ser negativo, lo que hace que la secuencia disminuya) y "
        r"\textbf{multiplicar por un mismo entero} $r$.",
        r"Si se multiplica por un número negativo, como $-2$, los signos de los términos \textbf{se alternan}: positivo, "
        r"negativo, positivo, …",
        r"Para descubrir la regla se calculan las diferencias entre términos consecutivos; si no son constantes, se prueban "
        r"los cocientes.",
    ],
    definiciones=[dict(titulo="Secuencias",
                       contenido=r"\text{sumar }d:\ a,\ a+d,\ a+2d,\ \dots\qquad\text{multiplicar por }r:\ a,\ a\cdot r,\ "
                                 r"a\cdot r^2,\ \dots")],
    pasos=[
        r"Calcula la diferencia entre términos consecutivos.",
        r"Si no es constante, calcula el cociente.",
        r"Aplica la regla encontrada para obtener los términos siguientes.",
    ],
    ejemplos=[
        dict(enunciado=r"Encuentra los dos términos siguientes: $7,\ 4,\ 1,\ -2,\ -5,\ \ldots$",
             pasos=[r"Diferencias: $4-7=-3$, $1-4=-3$, …: se suma $-3$.", r"$-5+(-3)=-8$ y $-8+(-3)=-11$."],
             resultado=r"\ro{$-8$ y $-11$}"),
        dict(enunciado=r"Encuentra el término siguiente: $1,\ -2,\ 4,\ -8,\ 16,\ \ldots$",
             pasos=[r"Diferencias no constantes. Cocientes: $(-2):1=-2$, $4:(-2)=-2$, …: se multiplica por $-2$.",
                    r"$16\cdot(-2)=-32$."],
             resultado=r"\ro{$-32$}"),
        dict(enunciado=r"En la secuencia $-20,\ -16,\ -12,\ \ldots$, ¿qué término es el primero positivo?",
             pasos=[r"Se suma $4$: $-8,\ -4,\ 0,\ 4$.", r"El $0$ no es positivo; el siguiente es $4$."],
             resultado=r"\ro{$4$} (el séptimo término)"),
    ],
    error_frecuente=r"Calcular la diferencia al revés (anterior menos siguiente) y obtener el signo contrario: en "
                    r"$7, 4, 1$ la regla es sumar $-3$, no sumar $3$.",
    consejo=r"Si los signos se alternan, sospecha de una multiplicación por un número negativo.",
)

B["8B-NUM-ENT-13"] = dict(
    objetivo="Resolver problemas con multiplicación y división de enteros siguiendo cuatro pasos.",
    explicacion=[
        r"Para resolver un problema conviene seguir cuatro pasos: \textbf{1)} identificar qué se pregunta, \textbf{2)} "
        r"identificar los datos útiles, \textbf{3)} pensar una estrategia y llevarla a cabo, y \textbf{4)} comprobar la "
        r"solución.",
        r"En problemas con enteros conviene asignar \textbf{signos} a los datos: lo que sube, gana o suma es positivo; lo "
        r"que baja, pierde o resta es negativo. Una acción que se repite varias veces se representa con una multiplicación.",
    ],
    pasos=[
        r"Identifica qué se pregunta.",
        r"Asigna signo a cada dato y representa las repeticiones con multiplicaciones.",
        r"Escribe la operación combinada y resuélvela.",
        r"Comprueba con otro razonamiento y responde con una oración.",
    ],
    ejemplos=[
        dict(enunciado=r"En una prueba cada respuesta correcta suma $4$ puntos y cada incorrecta resta $1$. Sofía tuvo $12$ "
                       r"correctas y $8$ incorrectas. ¿Cuántos puntos obtuvo?",
             pasos=[r"Datos: correcta $+4$; incorrecta $-1$.", r"$12\cdot4+8\cdot(-1)=48-8=40$.",
                    r"Comprobación: con todas correctas tendría $80$; cada incorrecta le quita $5$ respecto de eso: "
                    r"$80-8\cdot5=40$ \checkmark"],
             resultado=r"\ro{$40$ puntos}"),
        dict(enunciado=r"Un submarino está a $120$ m bajo el nivel del mar. Desciende $3$ veces $25$ m y luego asciende "
                       r"$40$ m. ¿A qué profundidad queda?",
             pasos=[r"Parte en $-120$; baja $3\cdot(-25)$; sube $+40$.", r"$-120+3\cdot(-25)+40=-120-75+40=-155$.",
                    r"Comprobación: bajó $75$ y subió $40$, en total $-35$; $-120-35=-155$ \checkmark"],
             resultado=r"queda a \ro{$155$ m de profundidad}"),
        dict(enunciado=r"La temperatura bajó $18$ °C en $6$ horas, de forma pareja. ¿Cuánto cambió por hora?",
             pasos=[r"Cambio total: $-18$; horas: $6$.", r"$(-18):6=-3$."],
             resultado=r"bajó \ro{$3$ °C por hora} ($-3$ °C/h)"),
    ],
    error_frecuente=r"Olvidar el signo de un dato: si el submarino «está a $120$ m bajo el nivel del mar», su posición es "
                    r"$-120$, no $120$.",
    consejo=r"Escribe al lado de cada dato su signo antes de armar la operación.",
)
