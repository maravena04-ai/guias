"""Teoría ampliada 8B-ALG-INEC (Inecuaciones de primer grado)."""

CONTENIDO = "8B-ALG-INEC"
CARPETA = "contenido/algebra/8B/inecuaciones"

B = {}

B["8B-ALG-INEC-01"] = dict(
    objetivo="Reconocer desigualdades y aplicar sus propiedades, en especial al multiplicar por un número negativo.",
    explicacion=[
        r"Una \textbf{desigualdad} compara dos expresiones que no necesariamente son iguales: $a<b$ ($a$ es menor que $b$), "
        r"$a>b$ (mayor), $a\leq b$ (menor o igual) o $a\geq b$ (mayor o igual). Las dos primeras son \textbf{estrictas}.",
        r"Si a ambos lados se \textbf{suma o resta} el mismo número, la desigualdad se mantiene. Si se \textbf{multiplica o "
        r"divide por un número positivo}, también se mantiene.",
        r"Pero si se \textbf{multiplica o divide por un número negativo}, la desigualdad \textbf{se invierte}: $3<7$, pero "
        r"$-6>-14$. Esto ocurre porque multiplicar por un negativo «refleja» los números en la recta: el que estaba más a la "
        r"derecha queda más a la izquierda.",
    ],
    definiciones=[dict(titulo="Propiedad clave", contenido=r"a<b\ \text{y}\ c<0\ \Rightarrow\ a\cdot c>b\cdot c")],
    pasos=[
        r"Identifica la operación que se aplica a ambos lados.",
        r"Si es suma, resta o multiplicación/división por positivo, mantén el signo.",
        r"Si es multiplicación o división por un negativo, invierte el signo.",
    ],
    ejemplos=[
        dict(enunciado=r"Multiplica por $-2$ ambos lados de $3<7$.",
             pasos=[r"$3\cdot(-2)=-6$ y $7\cdot(-2)=-14$.", r"En la recta, $-6$ está a la derecha de $-14$: $-6>-14$."],
             resultado=r"$-6>-14$: el signo \ro{se invierte}"),
        dict(enunciado=r"Si $x<5$, ¿qué se cumple para $-3x$?",
             pasos=[r"Se multiplica por $-3$ (negativo): se invierte el signo."],
             resultado=r"\ro{$-3x>-15$}"),
        dict(enunciado=r"Si $x\geq2$, ¿qué se cumple para $x+4$ y para $5x$?",
             pasos=[r"Sumar $4$ no cambia el signo: $x+4\geq6$.", r"Multiplicar por $5$ (positivo) no lo cambia: $5x\geq10$."],
             resultado=r"\ro{$x+4\geq6$} y \ro{$5x\geq10$}"),
    ],
    error_frecuente=r"Olvidar invertir el signo al dividir por un negativo. Comprueba con un número: si $x=4$ cumple "
                    r"$x<5$, entonces $-3\cdot4=-12$ debe cumplir la nueva desigualdad, y $-12>-15$ \checkmark",
    consejo=r"Cada vez que multipliques o dividas por un negativo, marca el signo con un círculo para no olvidar invertirlo.",
)

B["8B-ALG-INEC-02"] = dict(
    objetivo="Representar conjuntos de números con desigualdades, intervalos y en la recta numérica.",
    explicacion=[
        r"La solución de una inecuación no es un solo número, sino un \textbf{conjunto} de números. Se puede escribir de "
        r"tres formas: como \textbf{desigualdad}, como \textbf{intervalo} o como un tramo en la \textbf{recta numérica}.",
        r"En un intervalo, el corchete \textbf{hacia adentro} $[\ ]$ indica que el extremo se \textbf{incluye} (en la recta "
        r"se dibuja un círculo relleno); el corchete \textbf{hacia afuera} $]\ [$ indica que se \textbf{excluye} (círculo "
        r"vacío). Los signos $\leq$ y $\geq$ incluyen el extremo; $<$ y $>$ lo excluyen.",
        r"Si el conjunto no tiene fin, se usa $+\infty$ o $-\infty$, que siempre llevan corchete abierto, porque no son "
        r"números que se puedan alcanzar.",
    ],
    definiciones=[dict(titulo="Notación de intervalos",
                       contenido=r"x<a:\ \left]-\infty,a\right[\qquad x\geq a:\ \left[a,+\infty\right[\qquad"
                                 r"\ a\leq x<b:\ \left[a,b\right[")],
    pasos=[
        r"Identifica los extremos del conjunto.",
        r"Decide para cada extremo si se incluye ($\leq,\geq$) o no ($<,>$).",
        r"Escribe el intervalo y dibuja el tramo en la recta con círculos rellenos o vacíos.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe como intervalo $-1<x\leq4$.",
             pasos=[r"$-1$ no se incluye ($<$): corchete abierto.", r"$4$ se incluye ($\leq$): corchete cerrado."],
             resultado=r"\ro{$\left]-1,4\right]$}"),
        dict(enunciado=r"Escribe como intervalo el conjunto de los números mayores que $2$.",
             pasos=[r"$x>2$: el $2$ no se incluye.", r"No hay extremo superior: $+\infty$."],
             resultado=r"\ro{$\left]2,+\infty\right[$}"),
        dict(enunciado=r"Escribe como desigualdad el intervalo $\left[-3,0\right[$.",
             pasos=[r"$-3$ se incluye y $0$ no."],
             resultado=r"\ro{$-3\leq x<0$}"),
    ],
    error_frecuente=r"Poner corchete cerrado en $\infty$: $\left[2,+\infty\right]$ es incorrecto, porque el infinito no "
                    r"es un número que se incluya.",
    consejo=r"Asocia: «igual» ($\leq,\geq$) $\to$ círculo relleno y corchete cerrado.",
)

B["8B-ALG-INEC-03"] = dict(
    objetivo="Resolver inecuaciones de primer grado con coeficientes enteros.",
    explicacion=[
        r"Una \textbf{inecuación} es una desigualdad con una incógnita. Se resuelve con los mismos pasos que una ecuación: "
        r"se eliminan paréntesis, se reducen términos y se aísla la variable.",
        r"La única diferencia importante es que, \textbf{al multiplicar o dividir por un número negativo, se invierte el "
        r"signo} de la desigualdad.",
        r"La solución es un intervalo. Conviene comprobarla con un número que esté dentro del intervalo (debe cumplir la "
        r"inecuación) y con uno que esté fuera (no debe cumplirla).",
    ],
    definiciones=[dict(titulo="Despeje con coeficiente negativo", contenido=r"ax<b,\ a<0\ \Rightarrow\ x>\dfrac{b}{a}")],
    pasos=[
        r"Elimina paréntesis y reduce términos semejantes.",
        r"Agrupa los términos con $x$ en un lado y los números en el otro.",
        r"Divide por el coeficiente de $x$; si es negativo, invierte el signo.",
        r"Escribe la solución como intervalo y compruébala.",
    ],
    ejemplos=[
        dict(enunciado=r"Resuelve $2x+3<7$.",
             pasos=[r"$2x<4$.", r"Se divide por $2$ (positivo): $x<2$.",
                    r"Comprobación: $x=0$ cumple ($3<7$); $x=5$ no cumple ($13<7$ es falso)."],
             resultado=r"\ro{$\left]-\infty,2\right[$}"),
        dict(enunciado=r"Resuelve $5-(x-4)\leq x+3$.",
             pasos=[r"$5-x+4\leq x+3$, es decir, $9-x\leq x+3$.", r"$-2x\leq-6$.",
                    r"Se divide por $-2$ (negativo): se invierte, $x\geq3$."],
             resultado=r"\ro{$\left[3,+\infty\right[$}"),
        dict(enunciado=r"Resuelve $4-3x>10$.",
             pasos=[r"$-3x>6$.", r"Se divide por $-3$: $x<-2$.", r"Comprobación: $x=-3$ da $4+9=13>10$ \checkmark"],
             resultado=r"\ro{$\left]-\infty,-2\right[$}"),
    ],
    error_frecuente=r"Mantener el signo al dividir por $-2$: de $-2x\leq-6$ no se obtiene $x\leq3$. Prueba $x=0$: "
                    r"$9\leq3$ es falso, así que $0$ no puede ser solución.",
    consejo=r"Si quieres evitar dividir por negativos, agrupa las $x$ en el lado donde queden con coeficiente positivo.",
)

B["8B-ALG-INEC-04"] = dict(
    objetivo="Resolver inecuaciones de primer grado con coeficientes fraccionarios.",
    explicacion=[
        r"Para eliminar los denominadores se multiplica toda la inecuación por el m.c.m. de los denominadores. Como el "
        r"m.c.m. es un número \textbf{positivo}, el signo de la desigualdad \textbf{no cambia}.",
        r"Luego se resuelve como una inecuación con coeficientes enteros, recordando invertir el signo si al final se divide "
        r"por un número negativo.",
    ],
    pasos=[
        r"Calcula el m.c.m. de los denominadores y multiplica cada término.",
        r"Elimina paréntesis y reduce.",
        r"Despeja $x$ (invirtiendo el signo si divides por un negativo) y escribe el intervalo.",
    ],
    ejemplos=[
        dict(enunciado=r"Resuelve $\dfrac{2}{3}x+\dfrac{5}{2}\leq0$.",
             pasos=[r"Por $6$: $4x+15\leq0$.", r"$4x\leq-15\Rightarrow x\leq-\dfrac{15}{4}$."],
             resultado=r"\ro{$\left]-\infty,-\dfrac{15}{4}\right]$}"),
        dict(enunciado=r"Resuelve $\dfrac{x}{4}-1>\dfrac{x}{2}$.",
             pasos=[r"Por $4$: $x-4>2x$.", r"$-x>4$.", r"Se multiplica por $-1$: $x<-4$."],
             resultado=r"\ro{$\left]-\infty,-4\right[$}"),
        dict(enunciado=r"Resuelve $\dfrac{3(x-5)}{5}+\dfrac{2(1-x)}{2}>\dfrac{x-4}{3}$.",
             pasos=[r"Por $30$: $18(x-5)+30(1-x)>10(x-4)$, es decir, $-12x-60>10x-40$.",
                    r"$-22x>20$.", r"Se divide por $-22$: $x<-\dfrac{10}{11}$."],
             resultado=r"\ro{$\left]-\infty,-\dfrac{10}{11}\right[$}"),
    ],
    error_frecuente=r"Invertir el signo al multiplicar por el m.c.m. El m.c.m. es positivo: el signo solo se invierte al "
                    r"multiplicar o dividir por un negativo.",
    consejo=r"Comprueba con un valor sencillo del intervalo, como $x=-5$ en el segundo ejemplo: $-\dfrac{5}{4}-1>-\dfrac{5}{2}$ \checkmark",
)

B["8B-ALG-INEC-05"] = dict(
    objetivo="Resolver problemas que se modelan con inecuaciones e interpretar la solución en el contexto.",
    explicacion=[
        r"Muchas situaciones no piden un valor exacto sino un \textbf{límite}: «a lo más», «como máximo», «no más de» se "
        r"traducen con $\leq$; «al menos», «como mínimo», «no menos de» se traducen con $\geq$; «más de» y «menos de», con "
        r"$>$ y $<$.",
        r"Después de resolver la inecuación, hay que \textbf{interpretar} la solución en el contexto: si se trata de "
        r"cantidades de objetos, solo sirven los números naturales del intervalo.",
    ],
    pasos=[
        r"Define la incógnita.",
        r"Traduce las palabras clave al signo de desigualdad correcto.",
        r"Resuelve la inecuación.",
        r"Interpreta la solución en el contexto y responde.",
    ],
    ejemplos=[
        dict(enunciado=r"Cada cuaderno cuesta $\$\,2{.}500$ y Pedro tiene a lo más $\$\,20{.}000$. ¿Cuántos cuadernos puede comprar?",
             pasos=[r"Sea $x$ la cantidad de cuadernos: $2{.}500x\leq20{.}000$.", r"$x\leq8$.",
                    r"Como son cuadernos, $x$ es natural."],
             resultado=r"puede comprar \ro{a lo más $8$} cuadernos"),
        dict(enunciado=r"Un taxi cobra $\$\,800$ fijos más $\$\,500$ por km. Con $\$\,5{.}800$, ¿cuántos kilómetros se "
                       r"pueden recorrer como máximo?",
             pasos=[r"$800+500x\leq5{.}800$.", r"$500x\leq5{.}000\Rightarrow x\leq10$."],
             resultado=r"\ro{a lo más $10$ km}"),
        dict(enunciado=r"Para aprobar, el promedio de tres notas debe ser al menos $4{,}0$. Si Camila tiene $3{,}5$ y "
                       r"$4{,}2$, ¿qué nota necesita como mínimo en la tercera?",
             pasos=[r"$\dfrac{3{,}5+4{,}2+x}{3}\geq4{,}0$.", r"$7{,}7+x\geq12\Rightarrow x\geq4{,}3$."],
             resultado=r"necesita \ro{al menos un $4{,}3$}"),
    ],
    error_frecuente=r"Usar $\geq$ para «a lo más». «A lo más $\$\,20{.}000$» significa que no puede superar esa cantidad: "
                    r"$\leq$.",
    consejo=r"Prueba un valor límite en el enunciado: con $8$ cuadernos gasta exactamente $\$\,20{.}000$, y con $9$ ya no le alcanza.",
)
