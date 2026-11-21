"""Teoría ampliada 8B-NUM-RAC (Números racionales)."""

CONTENIDO = "8B-NUM-RAC"
CARPETA = "contenido/numeros/8B/racionales"

B = {}

B["8B-NUM-RAC-01"] = dict(
    objetivo="Reconocer los números racionales y escribir de distintas formas un racional negativo.",
    explicacion=[
        r"Un número \textbf{racional} es todo número que se puede escribir como fracción $\dfrac{a}{b}$, con $a$ y $b$ "
        r"enteros y $b\neq0$. Incluye a los enteros ($-5=\dfrac{-5}{1}$), a las fracciones positivas y negativas, y a los "
        r"decimales finitos ($-0{,}75=-\dfrac{3}{4}$).",
        r"En un racional negativo, el signo puede escribirse delante de la fracción, en el numerador o en el denominador: "
        r"$-\dfrac{3}{4}=\dfrac{-3}{4}=\dfrac{3}{-4}$. Las tres escrituras representan el mismo número, porque al dividir "
        r"enteros de distinto signo el cociente es negativo.",
        r"Si numerador y denominador son ambos negativos, la fracción es positiva: $\dfrac{-6}{-9}=\dfrac{6}{9}=\dfrac{2}{3}$.",
    ],
    definiciones=[dict(titulo="Número racional",
                       contenido=r"\mathbb{Q}=\left\{\dfrac{a}{b}:\ a,b\in\mathbb{Z},\ b\neq0\right\}\qquad"
                                 r"-\dfrac{a}{b}=\dfrac{-a}{b}=\dfrac{a}{-b}")],
    pasos=[
        r"Determina el signo con la regla de los signos de la división.",
        r"Escribe el signo delante de la fracción.",
        r"Simplifica y, si se pide, escribe el decimal.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe $-\dfrac{3}{4}$ de otras tres formas.",
             pasos=[r"El signo puede ir en el numerador o en el denominador.", r"Como decimal: $3:4=0{,}75$, con signo negativo."],
             resultado=r"$\dfrac{-3}{4}=\dfrac{3}{-4}=\ro{-0{,}75}$"),
        dict(enunciado=r"Simplifica $\dfrac{-6}{-9}$.",
             pasos=[r"Numerador y denominador negativos: la fracción es positiva, $\dfrac{6}{9}$.", r"Simplificando por $3$: $\dfrac{2}{3}$."],
             resultado=r"\ro{$\dfrac{2}{3}$}"),
        dict(enunciado=r"Escribe $-2{,}4$ como fracción irreductible.",
             pasos=[r"$2{,}4=\dfrac{24}{10}=\dfrac{12}{5}$.", r"Con el signo: $-\dfrac{12}{5}$."],
             resultado=r"\ro{$-\dfrac{12}{5}$}"),
    ],
    error_frecuente=r"Poner el signo en el numerador y en el denominador a la vez para «hacerla negativa»: "
                    r"$\dfrac{-3}{-4}$ es positiva.",
    consejo=r"Escribe siempre el signo negativo delante de la fracción: es la forma más clara y evita errores.",
)

B["8B-NUM-RAC-02"] = dict(
    objetivo="Ubicar racionales en la recta numérica y compararlos, incluidos los negativos.",
    explicacion=[
        r"En la recta numérica los números negativos están a la izquierda del $0$ y los positivos a la derecha. Un número "
        r"es mayor que otro si está \textbf{más a la derecha}.",
        r"Todo positivo es mayor que todo negativo. Entre dos negativos, es mayor el que está más cerca del $0$, es decir, "
        r"el de \textbf{menor valor absoluto}: $-\dfrac{1}{2}>-\dfrac{5}{6}$, porque $-\dfrac{1}{2}$ está más cerca del $0$.",
        r"Para comparar fracciones de distinto denominador se igualan denominadores (o se pasan a decimal) y luego se "
        r"comparan como enteros, cuidando los signos.",
    ],
    pasos=[
        r"Separa negativos, cero y positivos.",
        r"Iguala denominadores o escribe los decimales.",
        r"Ordena: entre negativos, el de mayor valor absoluto es el menor.",
    ],
    ejemplos=[
        dict(enunciado=r"Compara $-\dfrac{2}{3}$ y $-\dfrac{3}{4}$.",
             pasos=[r"Denominador común $12$: $-\dfrac{8}{12}$ y $-\dfrac{9}{12}$.",
                    r"Como enteros: $-8>-9$ ($-8$ está más a la derecha)."],
             resultado=r"\ro{$-\dfrac{2}{3}>-\dfrac{3}{4}$}"),
        dict(enunciado=r"Ordena de menor a mayor: $-\dfrac{1}{2}$, $\dfrac{1}{3}$, $-\dfrac{5}{6}$, $0$.",
             pasos=[r"Negativos: $-\dfrac{1}{2}=-\dfrac{3}{6}$ y $-\dfrac{5}{6}$; el menor es $-\dfrac{5}{6}$.",
                    r"Luego el $0$ y el positivo $\dfrac{1}{3}$."],
             resultado=r"\ro{$-\dfrac{5}{6}<-\dfrac{1}{2}<0<\dfrac{1}{3}$}"),
        dict(enunciado=r"Encuentra un racional entre $-0{,}5$ y $-0{,}4$.",
             pasos=[r"Entre dos decimales se puede agregar una cifra: $-0{,}50$ y $-0{,}40$.",
                    r"Por ejemplo, $-0{,}45$ está entre ellos (es el promedio)."],
             resultado=r"\ro{$-0{,}45$} (hay infinitos)"),
    ],
    error_frecuente=r"Comparar negativos como si fueran positivos: $-\dfrac{3}{4}$ no es mayor que $-\dfrac{2}{3}$, aunque "
                    r"$\dfrac{3}{4}>\dfrac{2}{3}$. Con negativos el orden se invierte.",
    consejo=r"Piensa en temperaturas: $-9$ °C es más frío (menor) que $-8$ °C.",
)

B["8B-NUM-RAC-03"] = dict(
    objetivo="Calcular el opuesto, el inverso multiplicativo y el valor absoluto de un número racional.",
    explicacion=[
        r"El \textbf{opuesto} de $q$ es $-q$: el número que está a la misma distancia del $0$, al otro lado. Un número y su "
        r"opuesto \textbf{suman $0$}.",
        r"El \textbf{inverso multiplicativo} de $q\neq0$ es $\dfrac{1}{q}$: el número que multiplicado por $q$ da "
        r"\textbf{$1$}. Para una fracción se obtiene \textbf{invirtiendo} numerador y denominador, y \textbf{conserva el signo}. "
        r"El $0$ no tiene inverso.",
        r"El \textbf{valor absoluto} $|q|$ es la distancia de $q$ al $0$, por eso nunca es negativo.",
    ],
    definiciones=[dict(titulo="Opuesto, inverso y valor absoluto",
                       contenido=r"q+(-q)=0\qquad q\cdot\dfrac{1}{q}=1\qquad\left(\dfrac{a}{b}\right)^{-1}=\dfrac{b}{a}")],
    pasos=[
        r"Opuesto: cambia el signo.",
        r"Inverso: invierte la fracción y conserva el signo (escribe los decimales como fracción primero).",
        r"Valor absoluto: quita el signo.",
    ],
    ejemplos=[
        dict(enunciado=r"Para $q=-\dfrac{3}{7}$, calcula su opuesto, su inverso multiplicativo y su valor absoluto.",
             pasos=[r"Opuesto: $\dfrac{3}{7}$ (suma $0$ con $q$).",
                    r"Inverso: se invierte y conserva el signo: $-\dfrac{7}{3}$. Comprobación: $-\dfrac{3}{7}\cdot\left(-\dfrac{7}{3}\right)=1$.",
                    r"Valor absoluto: $\dfrac{3}{7}$."],
             resultado=r"\ro{$\dfrac{3}{7}$}, \ro{$-\dfrac{7}{3}$} y \ro{$\dfrac{3}{7}$}"),
        dict(enunciado=r"Para $q=2{,}5$, calcula su opuesto y su inverso multiplicativo.",
             pasos=[r"$2{,}5=\dfrac{5}{2}$.", r"Opuesto: $-\dfrac{5}{2}$. Inverso: $\dfrac{2}{5}=0{,}4$."],
             resultado=r"\ro{$-\dfrac{5}{2}$} y \ro{$\dfrac{2}{5}$}"),
        dict(enunciado=r"¿Qué número es igual a su propio inverso multiplicativo?",
             pasos=[r"Se busca $q$ con $q\cdot q=1$.", r"$1\cdot1=1$ y $(-1)\cdot(-1)=1$."],
             resultado=r"\ro{$1$ y $-1$}"),
    ],
    error_frecuente=r"Cambiar el signo al calcular el inverso: el inverso de $-\dfrac{3}{7}$ es $-\dfrac{7}{3}$, no "
                    r"$\dfrac{7}{3}$, porque el producto debe ser $+1$.",
    consejo=r"Comprueba: opuesto $\to$ la suma da $0$; inverso $\to$ el producto da $1$.",
)

B["8B-NUM-RAC-04"] = dict(
    objetivo="Sumar y restar números racionales positivos y negativos.",
    explicacion=[
        r"Para sumar o restar racionales en forma de fracción se igualan los denominadores, como con fracciones positivas, "
        r"y luego los numeradores se operan como \textbf{números enteros}, aplicando sus reglas de signos.",
        r"\textbf{Restar es sumar el opuesto}: $\dfrac{a}{b}-\left(-\dfrac{c}{d}\right)=\dfrac{a}{b}+\dfrac{c}{d}$.",
        r"Con decimales se opera igual que con enteros, alineando las comas: si los signos son distintos, se restan los "
        r"valores absolutos y se conserva el signo del de mayor valor absoluto.",
    ],
    definiciones=[dict(titulo="Restar es sumar el opuesto",
                       contenido=r"\dfrac{a}{b}-\left(-\dfrac{c}{d}\right)=\dfrac{a}{b}+\dfrac{c}{d}=\dfrac{a\cdot d+c\cdot b}{b\cdot d}")],
    pasos=[
        r"Transforma las restas en sumas del opuesto.",
        r"Iguala denominadores (m.c.m.).",
        r"Suma los numeradores como enteros y simplifica.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $-\dfrac{2}{3}+\dfrac{1}{4}$.",
             pasos=[r"m.c.m. $12$: $-\dfrac{8}{12}+\dfrac{3}{12}$.", r"$-8+3=-5$."],
             resultado=r"\ro{$-\dfrac{5}{12}$}"),
        dict(enunciado=r"Calcula $-\dfrac{1}{2}-\left(-\dfrac{3}{5}\right)$.",
             pasos=[r"Restar el opuesto es sumar: $-\dfrac{1}{2}+\dfrac{3}{5}$.",
                    r"m.c.m. $10$: $\dfrac{-5+6}{10}=\dfrac{1}{10}$."],
             resultado=r"\ro{$\dfrac{1}{10}$}"),
        dict(enunciado=r"Calcula $-2{,}5+1{,}75$.",
             pasos=[r"Signos distintos: se restan los valores absolutos, $2{,}50-1{,}75=0{,}75$.",
                    r"Se conserva el signo del de mayor valor absoluto ($-2{,}5$)."],
             resultado=r"\ro{$-0{,}75$}"),
    ],
    error_frecuente=r"Perder el signo del numerador al amplificar: $-\dfrac{2}{3}=-\dfrac{8}{12}$, no $\dfrac{8}{12}$.",
    consejo=r"Escribe el signo en el numerador ($\dfrac{-8}{12}$) antes de sumar: así operas directamente con enteros.",
)

B["8B-NUM-RAC-05"] = dict(
    objetivo="Multiplicar números racionales aplicando la regla de los signos.",
    explicacion=[
        r"Para multiplicar racionales se multiplican numeradores y denominadores, como en las fracciones positivas. El "
        r"\textbf{signo} se determina con la regla de los enteros: igual signo, positivo; distinto signo, negativo.",
        r"Con varios factores se cuentan los negativos: cantidad \textbf{par}, resultado positivo; \textbf{impar}, negativo.",
        r"Conviene simplificar en cruz antes de multiplicar. Con decimales, se puede multiplicar como enteros y ubicar la "
        r"coma después, o pasar a fracción.",
    ],
    definiciones=[dict(titulo="Producto", contenido=r"\dfrac{a}{b}\cdot\dfrac{c}{d}=\dfrac{a\cdot c}{b\cdot d}")],
    pasos=[
        r"Determina el signo del resultado.",
        r"Simplifica en cruz los valores absolutos.",
        r"Multiplica numeradores y denominadores.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $-\dfrac{2}{3}\cdot\dfrac{9}{4}$.",
             pasos=[r"Distinto signo: negativo.", r"Simplificando $2$ con $4$ y $9$ con $3$: $\dfrac{1}{1}\cdot\dfrac{3}{2}$."],
             resultado=r"\ro{$-\dfrac{3}{2}$}"),
        dict(enunciado=r"Calcula $\left(-\dfrac{5}{6}\right)\cdot\left(-\dfrac{3}{10}\right)$.",
             pasos=[r"Igual signo: positivo.", r"Simplificando $5$ con $10$ y $3$ con $6$: $\dfrac{1}{2}\cdot\dfrac{1}{2}=\dfrac{1}{4}$."],
             resultado=r"\ro{$\dfrac{1}{4}$}"),
        dict(enunciado=r"Calcula $(-0{,}4)\cdot2{,}5$.",
             pasos=[r"Distinto signo: negativo.", r"$0{,}4\cdot2{,}5=\dfrac{2}{5}\cdot\dfrac{5}{2}=1$."],
             resultado=r"\ro{$-1$}"),
    ],
    error_frecuente=r"Aplicar la regla de los signos a cada parte por separado (numerador y denominador) y perder el "
                    r"control. Decide el signo una sola vez para toda la fracción.",
    consejo=r"Escribe el signo del resultado al principio y luego trabaja solo con valores absolutos.",
)

B["8B-NUM-RAC-06"] = dict(
    objetivo="Dividir números racionales multiplicando por el inverso multiplicativo del divisor.",
    explicacion=[
        r"Dividir por un racional es \textbf{multiplicar por su inverso multiplicativo}: $\dfrac{a}{b}:\dfrac{c}{d}="
        r"\dfrac{a}{b}\cdot\dfrac{d}{c}$. Esto funciona porque multiplicar por $\dfrac{d}{c}$ «deshace» la multiplicación "
        r"por $\dfrac{c}{d}$.",
        r"El signo sigue la misma regla que en la multiplicación. Recuerda que el inverso conserva el signo: el inverso de "
        r"$-\dfrac{3}{5}$ es $-\dfrac{5}{3}$.",
        r"Con decimales, se amplifican dividendo y divisor por $10$, $100$, … hasta que el divisor sea entero.",
    ],
    definiciones=[dict(titulo="División", contenido=r"\dfrac{a}{b}:\dfrac{c}{d}=\dfrac{a}{b}\cdot\dfrac{d}{c}\qquad(c\neq0)")],
    pasos=[
        r"Determina el signo del resultado.",
        r"Reemplaza el divisor por su inverso y cambia la división por multiplicación.",
        r"Simplifica y multiplica.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $-\dfrac{4}{5}:\dfrac{2}{3}$.",
             pasos=[r"Distinto signo: negativo.", r"$\dfrac{4}{5}\cdot\dfrac{3}{2}$; simplificando $4$ con $2$: $\dfrac{2\cdot3}{5}=\dfrac{6}{5}$."],
             resultado=r"\ro{$-\dfrac{6}{5}$}"),
        dict(enunciado=r"Calcula $\dfrac{9}{10}:\left(-\dfrac{3}{5}\right)$.",
             pasos=[r"Distinto signo: negativo.", r"$\dfrac{9}{10}\cdot\dfrac{5}{3}$; simplificando: $\dfrac{3}{2}\cdot\dfrac{1}{1}$."],
             resultado=r"\ro{$-\dfrac{3}{2}$}"),
        dict(enunciado=r"Calcula $(-1{,}8):0{,}6$.",
             pasos=[r"Se multiplican ambos por $10$: $(-18):6$.", r"$=-3$."],
             resultado=r"\ro{$-3$}"),
    ],
    error_frecuente=r"Invertir el dividendo en vez del divisor. Solo se invierte la fracción que está \textbf{después} "
                    r"del signo de división.",
    consejo=r"Comprueba: el cociente multiplicado por el divisor debe dar el dividendo.",
)

B["8B-NUM-RAC-07"] = dict(
    objetivo="Resolver operaciones combinadas con números racionales.",
    explicacion=[
        r"En las operaciones combinadas con racionales se respeta la prioridad: \textbf{1)} paréntesis, \textbf{2)} "
        r"multiplicaciones y divisiones de izquierda a derecha, \textbf{3)} adiciones y sustracciones.",
        r"En cada paso se aplican las reglas de signos de los enteros. Si aparecen fracciones y decimales, conviene "
        r"transformar todo a fracciones antes de operar.",
    ],
    pasos=[
        r"Resuelve los paréntesis.",
        r"Resuelve multiplicaciones y divisiones.",
        r"Resuelve sumas y restas, y simplifica.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $-\dfrac{1}{2}+\dfrac{3}{4}\cdot\left(-\dfrac{2}{3}\right)$.",
             pasos=[r"Multiplicación: $\dfrac{3}{4}\cdot\left(-\dfrac{2}{3}\right)=-\dfrac{1}{2}$.",
                    r"Suma: $-\dfrac{1}{2}+\left(-\dfrac{1}{2}\right)=-1$."],
             resultado=r"\ro{$-1$}"),
        dict(enunciado=r"Calcula $\left(-\dfrac{2}{5}+\dfrac{1}{2}\right)\cdot(-10)$.",
             pasos=[r"Paréntesis: $\dfrac{-4+5}{10}=\dfrac{1}{10}$.", r"$\dfrac{1}{10}\cdot(-10)=-1$."],
             resultado=r"\ro{$-1$}"),
        dict(enunciado=r"Calcula $0{,}5-\dfrac{3}{4}:\left(-\dfrac{1}{2}\right)$.",
             pasos=[r"División: $\dfrac{3}{4}\cdot(-2)=-\dfrac{3}{2}$.",
                    r"$\dfrac{1}{2}-\left(-\dfrac{3}{2}\right)=\dfrac{1}{2}+\dfrac{3}{2}=2$."],
             resultado=r"\ro{$2$}"),
    ],
    error_frecuente=r"Restar sin cambiar el signo del resultado negativo: $\dfrac{1}{2}-\left(-\dfrac{3}{2}\right)$ es "
                    r"una suma, no una resta.",
    consejo=r"Encierra entre paréntesis cada resultado negativo que vayas obteniendo, para no perder su signo.",
)

B["8B-NUM-RAC-08"] = dict(
    objetivo="Resolver problemas con números racionales siguiendo cuatro pasos.",
    explicacion=[
        r"Para resolver un problema conviene seguir cuatro pasos: \textbf{1)} identificar qué se pregunta, \textbf{2)} "
        r"identificar los datos útiles, \textbf{3)} pensar una estrategia y llevarla a cabo, y \textbf{4)} comprobar la "
        r"solución.",
        r"Los racionales negativos aparecen en temperaturas, altitudes, saldos y variaciones. Conviene expresar todos los "
        r"datos en la misma forma (fracción o decimal) y asignarles el signo que corresponde según la situación.",
    ],
    pasos=[
        r"Identifica qué se pregunta.",
        r"Escribe los datos con su signo y en la misma forma.",
        r"Plantea y resuelve la operación.",
        r"Comprueba y responde con una oración.",
    ],
    ejemplos=[
        dict(enunciado=r"En Punta Arenas la temperatura a las 6:00 era $-3{,}2$ °C y subió $\dfrac{3}{4}$ de grado por hora "
                       r"hasta las 10:00. ¿Qué temperatura marcaba a esa hora?",
             pasos=[r"Datos: $-3{,}2$ °C; sube $0{,}75$ °C por hora durante $4$ h.",
                    r"$-3{,}2+4\cdot0{,}75=-3{,}2+3=-0{,}2$.",
                    r"Comprobación: de $-3{,}2$ a $-0{,}2$ hay $3$ grados, y $3:4=0{,}75$ \checkmark"],
             resultado=r"marcaba \ro{$-0{,}2$ °C}"),
        dict(enunciado=r"Una botella tiene $1{,}5$ L de jugo. Se sirven $4$ vasos de $\dfrac{1}{4}$ L. ¿Qué fracción de la "
                       r"botella queda?",
             pasos=[r"Se sirve $4\cdot\dfrac{1}{4}=1$ L; quedan $\dfrac{3}{2}-1=\dfrac{1}{2}$ L.",
                    r"Fracción de la botella: $\dfrac{1}{2}:\dfrac{3}{2}=\dfrac{1}{3}$.",
                    r"Comprobación: $\dfrac{1}{3}$ de $\dfrac{3}{2}$ L es $\dfrac{1}{2}$ L \checkmark"],
             resultado=r"queda \ro{$\dfrac{1}{3}$ de la botella}"),
        dict(enunciado=r"Un buzo está a $-12{,}5$ m. Sube $\dfrac{2}{5}$ de esa profundidad. ¿A qué profundidad queda?",
             pasos=[r"Sube $\dfrac{2}{5}\cdot12{,}5=5$ m.", r"$-12{,}5+5=-7{,}5$."],
             resultado=r"queda a \ro{$-7{,}5$ m}"),
    ],
    error_frecuente=r"Responder la cantidad de litros cuando se pide una fracción de la botella: $\dfrac{1}{2}$ L no es lo "
                    r"mismo que $\dfrac{1}{2}$ de la botella.",
    consejo=r"Relee la pregunta al final: ¿pide una cantidad, una fracción o una temperatura?",
)
