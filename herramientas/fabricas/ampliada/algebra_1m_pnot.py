"""Teoría ampliada 1M-ALG-PNOT (Productos notables)."""

CONTENIDO = "1M-ALG-PNOT"
CARPETA = "contenido/algebra/1M/productos_notables"

B = {}

B["1M-ALG-PNOT-01"] = dict(
    objetivo="Multiplicar monomios.",
    explicacion=[
        r"Un \textbf{monomio} es un término algebraico formado por un coeficiente numérico y una parte literal, como "
        r"$3x^4y^5$. Al multiplicar monomios, el resultado es otro monomio.",
        r"Se multiplican por separado los \textbf{coeficientes} (con la regla de los signos) y las \textbf{partes literales}. "
        r"En las letras, las potencias de igual base \textbf{suman} sus exponentes; las letras que aparecen en un solo factor "
        r"se copian igual.",
        r"Como la multiplicación es conmutativa, se pueden reordenar los factores como convenga.",
    ],
    definiciones=[dict(titulo="Multiplicación de potencias", contenido=r"a^m\cdot a^n=a^{m+n}")],
    pasos=[
        r"Multiplica los coeficientes, cuidando el signo.",
        r"Para cada letra, suma los exponentes.",
        r"Escribe el monomio resultante, con las letras en orden alfabético.",
    ],
    ejemplos=[
        dict(enunciado=r"Multiplica $3x^4y^5\cdot(-2xy^3z)$.",
             pasos=[r"Coeficientes: $3\cdot(-2)=-6$.", r"$x^{4+1}=x^5$, $y^{5+3}=y^8$, y $z$ se copia."],
             resultado=r"$\ro{-6x^5y^8z}$"),
        dict(enunciado=r"Multiplica $\dfrac{2}{5}xb\cdot\dfrac{7}{2}ab^2$.",
             pasos=[r"Coeficientes: $\dfrac25\cdot\dfrac72=\dfrac{7}{5}$.", r"Letras: $a$, $b^{1+2}=b^3$ y $x$."],
             resultado=r"$\ro{\dfrac{7}{5}ab^3x}$"),
        dict(enunciado=r"Multiplica $(-a^2b)\cdot(-4ab^3)\cdot(2a)$.",
             pasos=[r"Coeficientes: $(-1)(-4)(2)=8$.", r"$a^{2+1+1}=a^4$ y $b^{1+3}=b^4$."],
             resultado=r"$\ro{8a^4b^4}$"),
    ],
    error_frecuente=r"Multiplicar los exponentes: $x^4\cdot x=x^5$, no $x^4$.",
    consejo=r"Una letra sin exponente visible tiene exponente $1$.",
)

B["1M-ALG-PNOT-02"] = dict(
    objetivo="Multiplicar un monomio por un polinomio.",
    explicacion=[
        r"Para multiplicar un monomio por un polinomio se aplica la \textbf{propiedad distributiva}: el monomio multiplica a "
        r"\textbf{cada uno} de los términos del polinomio, y los productos se suman.",
        r"Cada producto es una multiplicación de monomios, así que hay que cuidar el signo de cada término: si el monomio es "
        r"negativo, todos los signos del polinomio cambian.",
        r"El resultado tiene tantos términos como el polinomio original.",
    ],
    definiciones=[dict(titulo="Propiedad distributiva", contenido=r"a(b+c)=ab+ac")],
    pasos=[
        r"Multiplica el monomio por el primer término.",
        r"Repite con cada término, respetando los signos.",
        r"Escribe todos los productos ordenados.",
    ],
    ejemplos=[
        dict(enunciado=r"Multiplica $-3x^2(x^2-2x+5)$.",
             pasos=[r"$-3x^2\cdot x^2=-3x^4$.", r"$-3x^2\cdot(-2x)=6x^3$.", r"$-3x^2\cdot5=-15x^2$."],
             resultado=r"$\ro{-3x^4+6x^3-15x^2}$"),
        dict(enunciado=r"Multiplica $2ab(3a-b+4)$.",
             pasos=[r"$2ab\cdot3a=6a^2b$; $2ab\cdot(-b)=-2ab^2$; $2ab\cdot4=8ab$."],
             resultado=r"$\ro{6a^2b-2ab^2+8ab}$"),
        dict(enunciado=r"Reduce $x(x+3)-2(x-1)$.",
             pasos=[r"$x^2+3x-2x+2$.", r"Términos semejantes: $3x-2x=x$."],
             resultado=r"$\ro{x^2+x+2}$"),
    ],
    error_frecuente=r"Multiplicar solo el primer término: $-3x^2(x^2-2x+5)\neq-3x^4-2x+5$.",
    consejo=r"Dibuja una flecha desde el monomio hacia cada término para no olvidar ninguno.",
)

B["1M-ALG-PNOT-03"] = dict(
    objetivo="Multiplicar binomios y reducir términos semejantes.",
    explicacion=[
        r"Para multiplicar dos binomios, cada término del primero multiplica a cada término del segundo: se obtienen "
        r"$2\cdot2=4$ productos. Luego se reducen los términos semejantes.",
        r"Geométricamente, $(a+b)(c+d)$ es el área de un rectángulo de lados $a+b$ y $c+d$, que se puede dividir en cuatro "
        r"rectángulos más pequeños de áreas $ac$, $ad$, $bc$ y $bd$.",
    ],
    definiciones=[dict(titulo="Producto de binomios", contenido=r"(a+b)(c+d)=ac+ad+bc+bd")],
    pasos=[
        r"Multiplica el primer término del primer binomio por ambos del segundo.",
        r"Multiplica el segundo término del primer binomio por ambos del segundo.",
        r"Reduce los términos semejantes.",
    ],
    ejemplos=[
        dict(enunciado=r"Multiplica $(2x+1)(x-4)$.",
             pasos=[r"$2x\cdot x=2x^2$ y $2x\cdot(-4)=-8x$.", r"$1\cdot x=x$ y $1\cdot(-4)=-4$.", r"$-8x+x=-7x$."],
             resultado=r"$\ro{2x^2-7x-4}$"),
        dict(enunciado=r"Multiplica $(3a-2b)(a+4b)$.",
             pasos=[r"$3a^2+12ab-2ab-8b^2$.", r"$12ab-2ab=10ab$."],
             resultado=r"$\ro{3a^2+10ab-8b^2}$"),
        dict(enunciado=r"Un rectángulo mide $(x+5)$ cm de largo y $(x+2)$ cm de ancho. Escribe su área.",
             pasos=[r"$(x+5)(x+2)=x^2+2x+5x+10$."],
             resultado=r"$\ro{x^2+7x+10}$ cm$^2$"),
    ],
    error_frecuente=r"Multiplicar solo «primeros con primeros y segundos con segundos»: $(2x+1)(x-4)\neq2x^2-4$.",
    consejo=r"Cuenta los productos: con dos binomios deben ser cuatro antes de reducir.",
)

B["1M-ALG-PNOT-04"] = dict(
    objetivo="Desarrollar el cuadrado de un binomio.",
    explicacion=[
        r"El \textbf{cuadrado de un binomio} es un producto notable: $(a+b)^2=(a+b)(a+b)=a^2+ab+ab+b^2=a^2+2ab+b^2$.",
        r"Se lee: «el cuadrado del primer término, más el doble del producto de ambos, más el cuadrado del segundo». Si el "
        r"binomio es una resta, el término central es negativo: $(a-b)^2=a^2-2ab+b^2$.",
        r"Geométricamente, un cuadrado de lado $a+b$ se divide en un cuadrado $a^2$, un cuadrado $b^2$ y dos rectángulos $ab$.",
    ],
    definiciones=[dict(titulo="Cuadrado de binomio", contenido=r"(a\pm b)^2=a^2\pm2ab+b^2")],
    pasos=[
        r"Identifica $a$ y $b$ (con sus coeficientes).",
        r"Calcula $a^2$, $2ab$ y $b^2$.",
        r"Escribe el resultado con el signo del binomio en el término central.",
    ],
    ejemplos=[
        dict(enunciado=r"Desarrolla $(2x+1)^2$.",
             pasos=[r"$a=2x$, $b=1$.", r"$a^2=4x^2$; $2ab=2\cdot2x\cdot1=4x$; $b^2=1$."],
             resultado=r"$\ro{4x^2+4x+1}$"),
        dict(enunciado=r"Desarrolla $(3a-2)^2$.",
             pasos=[r"$a^2=9a^2$; $2ab=2\cdot3a\cdot2=12a$ (con signo menos); $b^2=4$."],
             resultado=r"$\ro{9a^2-12a+4}$"),
        dict(enunciado=r"Calcula $31^2$ usando un cuadrado de binomio.",
             pasos=[r"$31^2=(30+1)^2=900+60+1$."],
             resultado=r"$\ro{961}$"),
    ],
    error_frecuente=r"Olvidar el término central: $(2x+1)^2\neq4x^2+1$.",
    consejo=r"El resultado siempre tiene tres términos; los extremos son siempre positivos.",
)

B["1M-ALG-PNOT-05"] = dict(
    objetivo="Desarrollar el producto de una suma por su diferencia.",
    explicacion=[
        r"Al multiplicar la suma de dos términos por su diferencia, los términos centrales se cancelan: "
        r"$(a+b)(a-b)=a^2-ab+ab-b^2=a^2-b^2$.",
        r"El resultado es la \textbf{diferencia de los cuadrados}: el cuadrado del término que tiene el mismo signo en ambos "
        r"factores menos el cuadrado del que cambia de signo.",
        r"Este producto también sirve para hacer cálculos mentales, como $102\cdot98$.",
    ],
    definiciones=[dict(titulo="Suma por diferencia", contenido=r"(a+b)(a-b)=a^2-b^2")],
    pasos=[
        r"Verifica que los dos factores tengan los mismos términos y difieran solo en un signo.",
        r"Eleva al cuadrado cada término.",
        r"Resta: primero menos segundo.",
    ],
    ejemplos=[
        dict(enunciado=r"Desarrolla $(3m+5)(3m-5)$.",
             pasos=[r"$(3m)^2=9m^2$ y $5^2=25$."],
             resultado=r"$\ro{9m^2-25}$"),
        dict(enunciado=r"Calcula $102\cdot98$ mentalmente.",
             pasos=[r"$(100+2)(100-2)=100^2-2^2=10{.}000-4$."],
             resultado=r"$\ro{9{.}996}$"),
        dict(enunciado=r"Desarrolla $(x^2-y)(x^2+y)$.",
             pasos=[r"$(x^2)^2-y^2$."],
             resultado=r"$\ro{x^4-y^2}$"),
    ],
    error_frecuente=r"Escribir $a^2+b^2$ o agregar un término $2ab$: los términos centrales se cancelan.",
    consejo=r"Solo funciona si los factores son «gemelos» salvo un signo.",
)

B["1M-ALG-PNOT-06"] = dict(
    objetivo="Desarrollar el producto de binomios con un término común.",
    explicacion=[
        r"Cuando dos binomios comparten un término, como $(x+a)(x+b)$, el producto es: el cuadrado del término común, más la "
        r"\textbf{suma} de los no comunes multiplicada por el término común, más el \textbf{producto} de los no comunes.",
        r"Se obtiene al reducir el producto de binomios: $x^2+bx+ax+ab=x^2+(a+b)x+ab$.",
        r"Los signos de $a$ y $b$ se incluyen en la suma y el producto: en $(x-2)(x+7)$, la suma es $5$ y el producto, $-14$.",
    ],
    definiciones=[dict(titulo="Binomios con término común", contenido=r"(x+a)(x+b)=x^2+(a+b)x+ab")],
    pasos=[
        r"Identifica el término común $x$ y los no comunes $a$ y $b$, con su signo.",
        r"Calcula $a+b$ y $a\cdot b$.",
        r"Escribe $x^2+(a+b)x+ab$.",
    ],
    ejemplos=[
        dict(enunciado=r"Desarrolla $(x-2)(x+7)$.",
             pasos=[r"$a=-2$ y $b=7$.", r"Suma: $5$; producto: $-14$."],
             resultado=r"$\ro{x^2+5x-14}$"),
        dict(enunciado=r"Desarrolla $(y+4)(y+5)$.",
             pasos=[r"Suma: $9$; producto: $20$."],
             resultado=r"$\ro{y^2+9y+20}$"),
        dict(enunciado=r"Desarrolla $(2m-3)(2m-1)$.",
             pasos=[r"Término común $2m$: $(2m)^2=4m^2$.", r"Suma: $-4$, por el común: $-8m$.", r"Producto: $3$."],
             resultado=r"$\ro{4m^2-8m+3}$"),
    ],
    error_frecuente=r"Olvidar el signo de los no comunes: en $(x-2)(x+7)$ la suma es $5$, no $9$.",
    consejo=r"Este producto es la base para factorizar trinomios $x^2+bx+c$.",
)

B["1M-ALG-PNOT-07"] = dict(
    objetivo="Desarrollar el cubo de un binomio.",
    explicacion=[
        r"El cubo de un binomio se obtiene multiplicando el cuadrado por el binomio una vez más: "
        r"$(a+b)^3=(a^2+2ab+b^2)(a+b)=a^3+3a^2b+3ab^2+b^3$.",
        r"El resultado tiene \textbf{cuatro términos} con coeficientes $1$, $3$, $3$, $1$. Los exponentes de $a$ bajan de "
        r"$3$ a $0$ y los de $b$ suben de $0$ a $3$.",
        r"Si el binomio es una resta, los signos se alternan: $(a-b)^3=a^3-3a^2b+3ab^2-b^3$.",
    ],
    definiciones=[dict(titulo="Cubo de binomio", contenido=r"(a\pm b)^3=a^3\pm3a^2b+3ab^2\pm b^3")],
    pasos=[
        r"Identifica $a$ y $b$.",
        r"Calcula $a^3$, $3a^2b$, $3ab^2$ y $b^3$.",
        r"Asigna los signos (alternados si es resta).",
    ],
    ejemplos=[
        dict(enunciado=r"Desarrolla $(2x-1)^3$.",
             pasos=[r"$a^3=8x^3$; $3a^2b=3\cdot4x^2\cdot1=12x^2$.", r"$3ab^2=3\cdot2x\cdot1=6x$; $b^3=1$.", r"Signos alternados."],
             resultado=r"$\ro{8x^3-12x^2+6x-1}$"),
        dict(enunciado=r"Desarrolla $(x+3)^3$.",
             pasos=[r"$x^3+3\cdot x^2\cdot3+3\cdot x\cdot9+27$."],
             resultado=r"$\ro{x^3+9x^2+27x+27}$"),
        dict(enunciado=r"Calcula $11^3$ con el cubo de binomio.",
             pasos=[r"$(10+1)^3=1{.}000+300+30+1$."],
             resultado=r"$\ro{1{.}331}$"),
    ],
    error_frecuente=r"Escribir $(a+b)^3=a^3+b^3$: faltan los dos términos centrales.",
    consejo=r"Recuerda los coeficientes $1$, $3$, $3$, $1$: es la fila $3$ del triángulo de Pascal.",
)

B["1M-ALG-PNOT-08"] = dict(
    objetivo="Usar el triángulo de Pascal para desarrollar potencias de binomios.",
    explicacion=[
        r"El \textbf{triángulo de Pascal} se construye empezando con $1$; cada fila comienza y termina con $1$, y cada número "
        r"interior es la suma de los dos que están sobre él. Las filas $0$ a $5$ son: $1$; $1\ 1$; $1\ 2\ 1$; "
        r"$1\ 3\ 3\ 1$; $1\ 4\ 6\ 4\ 1$; $1\ 5\ 10\ 10\ 5\ 1$.",
        r"Los números de la fila $n$ son los \textbf{coeficientes} del desarrollo de $(a+b)^n$. Los exponentes de $a$ bajan de "
        r"$n$ a $0$ y los de $b$ suben de $0$ a $n$; en cada término, los exponentes suman $n$.",
        r"Si el binomio es una resta, los signos se alternan empezando con $+$.",
    ],
    definiciones=[dict(titulo="Fila 4", contenido=r"(a+b)^4=a^4+4a^3b+6a^2b^2+4ab^3+b^4")],
    pasos=[
        r"Escribe la fila $n$ del triángulo.",
        r"Arma cada término: coeficiente, potencia de $a$ que baja y potencia de $b$ que sube.",
        r"Calcula los coeficientes finales si $a$ o $b$ tienen números.",
    ],
    ejemplos=[
        dict(enunciado=r"Desarrolla $(x-1)^4$.",
             pasos=[r"Fila $4$: $1,4,6,4,1$.", r"Como $b=-1$, los signos se alternan."],
             resultado=r"$\ro{x^4-4x^3+6x^2-4x+1}$"),
        dict(enunciado=r"Desarrolla $(x+1)^5$.",
             pasos=[r"Fila $5$: $1,5,10,10,5,1$."],
             resultado=r"$\ro{x^5+5x^4+10x^3+10x^2+5x+1}$"),
        dict(enunciado=r"¿Cuál es el coeficiente de $x^2$ en $(x+2)^4$?",
             pasos=[r"El término con $x^2$ es $6\cdot x^2\cdot2^2$.", r"$6\cdot4=24$."],
             resultado=r"\ro{$24$}"),
    ],
    error_frecuente=r"Olvidar elevar $b$ cuando tiene número: en $(x+2)^4$ el término central es $6x^2\cdot4$, no $6x^2\cdot2$.",
    consejo=r"La suma de los números de la fila $n$ es $2^n$: úsala para comprobar la fila.",
)
