"""Teoría ampliada 8B-ALG-ECU (Ecuaciones de primer grado)."""

CONTENIDO = "8B-ALG-ECU"
CARPETA = "contenido/algebra/8B/ecuaciones"

B = {}

B["8B-ALG-ECU-01"] = dict(
    objetivo="Resolver ecuaciones de primer grado con coeficientes enteros y comprobar la solución.",
    explicacion=[
        r"Una \textbf{ecuación} es una igualdad con una incógnita. Resolverla es encontrar el valor de la incógnita que hace "
        r"verdadera la igualdad. Una ecuación de \textbf{primer grado} (o lineal) se puede escribir como $ax+b=0$, con $a\neq0$.",
        r"Una ecuación funciona como una \textbf{balanza en equilibrio}: si se hace lo mismo en ambos lados (sumar, restar, "
        r"multiplicar o dividir por el mismo número distinto de cero), la igualdad se mantiene.",
        r"La estrategia es \textbf{agrupar} los términos con $x$ en un lado y los números en el otro, \textbf{reducir} y "
        r"finalmente \textbf{dividir} por el coeficiente de $x$. Al terminar, se \textbf{comprueba} reemplazando.",
    ],
    definiciones=[dict(titulo="Ecuación de primer grado",
                       contenido=r"ax+b=0\ \Rightarrow\ ax=-b\ \Rightarrow\ x=-\dfrac{b}{a}\qquad(a\neq0)")],
    pasos=[
        r"Agrupa los términos con $x$ en un lado y los números en el otro (sumando o restando en ambos lados).",
        r"Reduce términos semejantes.",
        r"Divide ambos lados por el coeficiente de $x$.",
        r"Comprueba reemplazando en la ecuación original.",
    ],
    ejemplos=[
        dict(enunciado=r"Resuelve $3x+6=0$.",
             pasos=[r"Se resta $6$ en ambos lados: $3x=-6$.", r"Se divide por $3$: $x=-2$.",
                    r"Comprobación: $3\cdot(-2)+6=0$ \checkmark"],
             resultado=r"$x=\ro{-2}$"),
        dict(enunciado=r"Resuelve $5x-9=3x-21$.",
             pasos=[r"Se resta $3x$ y se suma $9$ en ambos lados: $5x-3x=-21+9$.", r"$2x=-12$, así que $x=-6$.",
                    r"Comprobación: $5\cdot(-6)-9=-39$ y $3\cdot(-6)-21=-39$ \checkmark"],
             resultado=r"$x=\ro{-6}$"),
        dict(enunciado=r"Resuelve $7-2x=x+19$.",
             pasos=[r"Se suma $2x$ y se resta $19$: $7-19=x+2x$.", r"$-12=3x$, así que $x=-4$.",
                    r"Comprobación: $7-2\cdot(-4)=15$ y $-4+19=15$ \checkmark"],
             resultado=r"$x=\ro{-4}$"),
    ],
    error_frecuente=r"«Pasar» un número al otro lado sin cambiar la operación: en $3x+6=0$, el $6$ pasa restando "
                    r"($3x=-6$), no sumando. Y el $3$ pasa dividiendo, no restando.",
    consejo=r"Comprueba siempre: si al reemplazar los dos lados no dan lo mismo, hay un error.",
)

B["8B-ALG-ECU-02"] = dict(
    objetivo="Resolver ecuaciones de primer grado que contienen paréntesis.",
    explicacion=[
        r"Si la ecuación tiene paréntesis, primero hay que eliminarlos. Un número delante del paréntesis multiplica a "
        r"\textbf{cada} término de adentro (propiedad distributiva), cuidando la regla de los signos.",
        r"Un signo menos delante del paréntesis cambia el signo de todos los términos interiores: $-(b-c)=-b+c$.",
        r"Después de eliminar los paréntesis se reducen términos semejantes en cada lado y se resuelve como una ecuación "
        r"sin paréntesis.",
    ],
    definiciones=[dict(titulo="Eliminar paréntesis", contenido=r"a(b+c)=ab+ac\qquad-(b-c)=-b+c")],
    pasos=[
        r"Elimina los paréntesis con la propiedad distributiva y la regla de los signos.",
        r"Reduce términos semejantes en cada lado.",
        r"Agrupa, despeja y comprueba.",
    ],
    ejemplos=[
        dict(enunciado=r"Resuelve $-3(x-8)=2(x+7)$.",
             pasos=[r"Distributiva: $-3x+24=2x+14$.", r"$-3x-2x=14-24\Rightarrow-5x=-10$.", r"$x=2$.",
                    r"Comprobación: $-3(2-8)=18$ y $2(2+7)=18$ \checkmark"],
             resultado=r"$x=\ro{2}$"),
        dict(enunciado=r"Resuelve $4(2x-1)-3(x+2)=5$.",
             pasos=[r"$8x-4-3x-6=5$ (el $-3$ multiplica a $x$ y a $2$).", r"$5x-10=5\Rightarrow5x=15$.", r"$x=3$."],
             resultado=r"$x=\ro{3}$"),
        dict(enunciado=r"Resuelve $12-(x+5)=2(x-1)$.",
             pasos=[r"$12-x-5=2x-2$, es decir, $7-x=2x-2$.", r"$9=3x$, así que $x=3$.",
                    r"Comprobación: $12-8=4$ y $2\cdot2=4$ \checkmark"],
             resultado=r"$x=\ro{3}$"),
    ],
    error_frecuente=r"Multiplicar solo el primer término del paréntesis: $-3(x+2)\neq-3x+2$. Correcto: $-3x-6$.",
    consejo=r"Dibuja flechas desde el número de afuera hacia cada término de adentro antes de multiplicar.",
)

B["8B-ALG-ECU-03"] = dict(
    objetivo="Resolver ecuaciones con coeficientes fraccionarios eliminando denominadores.",
    explicacion=[
        r"Cuando una ecuación tiene fracciones, conviene \textbf{eliminar los denominadores}: se multiplica \textbf{toda} la "
        r"ecuación (cada término de ambos lados) por el m.c.m. de los denominadores. Así se obtiene una ecuación "
        r"equivalente con coeficientes enteros.",
        r"Si un numerador tiene varios términos, se escribe entre paréntesis al multiplicar, para no equivocarse con los "
        r"signos.",
    ],
    definiciones=[dict(titulo="Eliminar denominadores",
                       contenido=r"\text{se multiplica cada término por el m.c.m. de los denominadores}")],
    pasos=[
        r"Calcula el m.c.m. de todos los denominadores.",
        r"Multiplica cada término por el m.c.m. y simplifica cada fracción.",
        r"Resuelve la ecuación entera resultante y comprueba.",
    ],
    ejemplos=[
        dict(enunciado=r"Resuelve $\dfrac{2}{3}x+\dfrac{5}{2}=0$.",
             pasos=[r"m.c.m.$(3,2)=6$. Multiplicando: $6\cdot\dfrac{2}{3}x+6\cdot\dfrac{5}{2}=0$.",
                    r"$4x+15=0\Rightarrow x=-\dfrac{15}{4}$.",
                    r"Comprobación: $\dfrac{2}{3}\cdot\left(-\dfrac{15}{4}\right)=-\dfrac{5}{2}$ y $-\dfrac{5}{2}+\dfrac{5}{2}=0$ \checkmark"],
             resultado=r"$x=\ro{-\dfrac{15}{4}}$"),
        dict(enunciado=r"Resuelve $\dfrac{x}{2}-\dfrac{x}{3}=4$.",
             pasos=[r"m.c.m. $6$: $3x-2x=24$.", r"$x=24$.", r"Comprobación: $12-8=4$ \checkmark"],
             resultado=r"$x=\ro{24}$"),
        dict(enunciado=r"Resuelve $\dfrac{3(x-5)}{5}+\dfrac{2(1-x)}{2}=\dfrac{x-4}{3}$.",
             pasos=[r"m.c.m. $30$: $18(x-5)+30(1-x)=10(x-4)$.",
                    r"$18x-90+30-30x=10x-40$, es decir, $-12x-60=10x-40$.",
                    r"$-22x=20\Rightarrow x=-\dfrac{10}{11}$."],
             resultado=r"$x=\ro{-\dfrac{10}{11}}$"),
    ],
    error_frecuente=r"Multiplicar por el m.c.m. solo los términos con fracción y olvidar los enteros: en "
                    r"$\dfrac{x}{2}-\dfrac{x}{3}=4$, el $4$ también se multiplica por $6$.",
    consejo=r"Antes de multiplicar, escribe los numeradores compuestos entre paréntesis.",
)

B["8B-ALG-ECU-04"] = dict(
    objetivo="Despejar una variable en ecuaciones literales y fórmulas.",
    explicacion=[
        r"Una \textbf{ecuación literal} tiene, además de la incógnita, otras letras que representan cantidades conocidas "
        r"(constantes). Se resuelve igual que una ecuación numérica: se \textbf{despeja} la letra pedida tratando las demás "
        r"como si fueran números.",
        r"Así se despejan las fórmulas de las ciencias y la geometría: por ejemplo, en $F=m\cdot a$ se puede despejar $m$ "
        r"para calcular la masa conociendo la fuerza y la aceleración.",
        r"Al dividir por una letra hay que suponer que no vale $0$.",
    ],
    definiciones=[dict(titulo="Despeje", contenido=r"ax+b=c\ \Rightarrow\ x=\dfrac{c-b}{a},\quad a\neq0")],
    pasos=[
        r"Identifica la letra que debes despejar.",
        r"Deja en un lado solo los términos que la contienen.",
        r"Divide por lo que la acompaña (suponiendo que no es $0$).",
    ],
    ejemplos=[
        dict(enunciado=r"Despeja $x$ en $ax+b=0$.",
             pasos=[r"Se resta $b$: $ax=-b$.", r"Se divide por $a$ ($a\neq0$)."],
             resultado=r"$x=\ro{-\dfrac{b}{a}}$"),
        dict(enunciado=r"En la fórmula $F=m\cdot a$, despeja $m$.",
             pasos=[r"$m$ está multiplicada por $a$: se divide por $a$ en ambos lados."],
             resultado=r"$m=\ro{\dfrac{F}{a}}$"),
        dict(enunciado=r"El perímetro de un rectángulo es $P=2\ell+2a$. Despeja $a$ y calcúlalo si $P=30$ y $\ell=9$.",
             pasos=[r"$P-2\ell=2a\Rightarrow a=\dfrac{P-2\ell}{2}$.", r"$a=\dfrac{30-18}{2}=6$."],
             resultado=r"$a=\ro{\dfrac{P-2\ell}{2}}$; con esos datos, $a=\ro{6}$"),
    ],
    error_frecuente=r"Despejar «moviendo» letras sin respetar las operaciones: en $P=2\ell+2a$, $a$ no es $P-2\ell-2$. El "
                    r"$2$ multiplica a $a$, así que se divide.",
    consejo=r"Despeja paso a paso como con números; si dudas, prueba la fórmula con valores conocidos.",
)

B["8B-ALG-ECU-05"] = dict(
    objetivo="Resolver problemas planteando y resolviendo ecuaciones de primer grado.",
    explicacion=[
        r"Para resolver un problema con ecuaciones: \textbf{1)} identifica qué se pregunta y asigna una letra a la cantidad "
        r"desconocida; \textbf{2)} traduce el enunciado a una ecuación; \textbf{3)} resuelve la ecuación; y \textbf{4)} "
        r"comprueba la solución \textbf{en el enunciado} (no solo en la ecuación) y responde con una oración.",
        r"Si hay varias cantidades desconocidas relacionadas, se expresan todas con la misma letra: si un número es $x$, el "
        r"consecutivo es $x+1$ y el doble es $2x$.",
    ],
    pasos=[
        r"Define la incógnita: «sea $x$ …».",
        r"Escribe la ecuación que traduce el enunciado.",
        r"Resuélvela.",
        r"Comprueba en el enunciado y responde con una oración.",
    ],
    ejemplos=[
        dict(enunciado=r"El doble de un número aumentado en $5$ es igual a $35$. ¿Cuál es el número?",
             pasos=[r"Sea $x$ el número: $2x+5=35$.", r"$2x=30\Rightarrow x=15$.", r"Comprobación: $2\cdot15+5=35$ \checkmark"],
             resultado=r"el número es \ro{$15$}"),
        dict(enunciado=r"La suma de dos números consecutivos es $47$. ¿Cuáles son?",
             pasos=[r"Sean $x$ y $x+1$: $x+(x+1)=47$.", r"$2x+1=47\Rightarrow x=23$."],
             resultado=r"los números son \ro{$23$ y $24$}"),
        dict(enunciado=r"Ana tiene el triple de dinero que Luis. Entre los dos tienen $\$\,24{.}000$. ¿Cuánto tiene cada uno?",
             pasos=[r"Luis: $x$; Ana: $3x$. $x+3x=24{.}000$.", r"$4x=24{.}000\Rightarrow x=6{.}000$.",
                    r"Ana: $3\cdot6{.}000=18{.}000$. Comprobación: $6{.}000+18{.}000=24{.}000$ \checkmark"],
             resultado=r"Luis \ro{$\$\,6{.}000$} y Ana \ro{$\$\,18{.}000$}"),
    ],
    error_frecuente=r"Responder solo el valor de $x$ cuando se piden varias cantidades: en el último problema hay que dar "
                    r"lo que tiene Luis y lo que tiene Ana.",
    consejo=r"Escribe al inicio qué representa $x$; al final, relee la pregunta y responde exactamente eso.",
)
