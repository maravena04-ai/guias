"""Teoría ampliada 7B-ALG-EXPR (Expresiones algebraicas)."""

CONTENIDO = "7B-ALG-EXPR"
CARPETA = "contenido/algebra/7B/expresiones"

B = {}

B["7B-ALG-EXPR-01"] = dict(
    objetivo="Identificar coeficiente numérico, parte literal y grado de un término algebraico.",
    explicacion=[
        r"En álgebra se usan letras, llamadas \textbf{variables}, para representar números desconocidos o que pueden "
        r"cambiar. Un \textbf{término algebraico} es un producto entre un número y una o más variables, como "
        r"$-\dfrac{5}{6}a^3b^2$.",
        r"En cada término se distinguen dos partes: el \textbf{coeficiente numérico}, que es el número con su signo "
        r"($-\dfrac{5}{6}$), y la \textbf{parte literal}, formada por las variables con sus exponentes ($a^3b^2$). Cuando "
        r"no se escribe el coeficiente, este es $1$ (o $-1$ si hay un signo menos): $x^2=1\cdot x^2$.",
        r"El \textbf{grado} de un término es la suma de los exponentes de sus variables. Una variable sin exponente "
        r"escrito tiene exponente $1$.",
    ],
    definiciones=[dict(titulo="Partes de un término",
                       contenido=r"-\dfrac{5}{6}a^3b^2:\quad\text{coeficiente }-\dfrac{5}{6},\ \text{parte literal }a^3b^2,"
                                 r"\ \text{grado }3+2=5")],
    pasos=[
        r"Separa el número (con su signo) de las letras: ese número es el coeficiente.",
        r"Escribe las letras con sus exponentes: esa es la parte literal.",
        r"Suma los exponentes de todas las variables (los no escritos valen $1$): ese es el grado.",
    ],
    ejemplos=[
        dict(enunciado=r"Identifica el coeficiente, la parte literal y el grado de $a^3bc^2$.",
             pasos=[r"No hay número escrito: el coeficiente es $1$.",
                    r"Parte literal: $a^3bc^2$. La $b$ tiene exponente $1$.",
                    r"Grado: $3+1+2=6$."],
             resultado=r"coeficiente $1$, parte literal $a^3bc^2$, grado \ro{$6$}"),
        dict(enunciado=r"Identifica el coeficiente, la parte literal y el grado de $-x^3y^2z$.",
             pasos=[r"Solo aparece el signo menos: el coeficiente es $-1$.", r"Grado: $3+2+1=6$."],
             resultado=r"coeficiente \ro{$-1$}, parte literal $x^3y^2z$, grado \ro{$6$}"),
        dict(enunciado=r"Identifica el coeficiente, la parte literal y el grado de $\dfrac{2}{3}xy^2$.",
             pasos=[r"El coeficiente es la fracción $\dfrac{2}{3}$.", r"Grado: $1+2=3$."],
             resultado=r"coeficiente $\dfrac{2}{3}$, parte literal $xy^2$, grado \ro{$3$}"),
    ],
    error_frecuente=r"Olvidar el signo del coeficiente o decir que $x^2$ no tiene coeficiente. En $-x^3y^2z$ el coeficiente "
                    r"es $-1$, y en $x^2$ es $1$.",
    consejo=r"Para el grado, cuenta cuántos factores literales tiene el término: $a^3bc^2=a\cdot a\cdot a\cdot b\cdot c"
            r"\cdot c$ tiene $6$.",
)

B["7B-ALG-EXPR-02"] = dict(
    objetivo="Traducir enunciados del lenguaje común al lenguaje algebraico y viceversa.",
    explicacion=[
        r"El lenguaje algebraico permite escribir de forma breve y precisa relaciones entre cantidades. Para traducir, se "
        r"asigna una letra a cada cantidad desconocida y se reconocen las \textbf{palabras clave}: «doble» ($2x$), «triple» "
        r"($3x$), «mitad» ($\dfrac{x}{2}$), «tercera parte» ($\dfrac{x}{3}$), «cuadrado» ($x^2$), «aumentado en» ($+$), "
        r"«disminuido en» ($-$), «consecutivo» ($x+1$).",
        r"El \textbf{orden} de las palabras importa: «el doble de un número aumentado en $3$» puede significar $2x+3$, pero "
        r"«el doble de la suma de un número y $3$» es $2(x+3)$. Los paréntesis indican qué operación se hace primero.",
        r"Para traducir de lo algebraico a lo verbal, se lee la expresión siguiendo la última operación que se realiza.",
    ],
    pasos=[
        r"Asigna una letra a cada número desconocido.",
        r"Identifica las palabras clave y la operación que representan.",
        r"Escribe la expresión respetando el orden de las operaciones (usa paréntesis si es necesario).",
    ],
    ejemplos=[
        dict(enunciado=r"Traduce: «el doble de un número disminuido en la tercera parte de otro».",
             pasos=[r"Sean $x$ el primer número e $y$ el otro.",
                    r"«El doble de un número»: $2x$. «La tercera parte de otro»: $\dfrac{y}{3}$.",
                    r"«Disminuido en» indica resta."],
             resultado=r"\ro{$2x-\dfrac{y}{3}$}"),
        dict(enunciado=r"Escribe en lenguaje común: $3x^2$ y $(3x)^2$.",
             pasos=[r"En $3x^2$ primero se eleva al cuadrado y luego se multiplica por $3$.",
                    r"En $(3x)^2$ primero se triplica y luego se eleva al cuadrado."],
             resultado=r"$3x^2$: \ro{el triple del cuadrado de un número}; $(3x)^2$: \ro{el cuadrado del triple de un número}"),
        dict(enunciado=r"Traduce: «la suma de tres números consecutivos».",
             pasos=[r"Si el primero es $a$, los siguientes son $a+1$ y $a+2$.", r"Se suman los tres."],
             resultado=r"\ro{$a+(a+1)+(a+2)=3a+3$}"),
    ],
    error_frecuente=r"Traducir «la mitad de un número aumentado en $4$» siempre como $\dfrac{x}{2}+4$. Si lo que se "
                    r"divide es «el número aumentado en $4$», la expresión es $\dfrac{x+4}{2}$. Hay que leer con atención.",
    consejo=r"Comprueba la traducción con un número concreto: si $x=6$, «el doble de $x$ disminuido en $1$» es $11$; "
            r"tu expresión debe dar lo mismo.",
)

B["7B-ALG-EXPR-03"] = dict(
    objetivo="Clasificar expresiones algebraicas según su número de términos y determinar su grado.",
    explicacion=[
        r"Una \textbf{expresión algebraica} es uno o varios términos algebraicos unidos por sumas o restas. "
        r"Los términos se separan por los signos $+$ y $-$ que no están dentro de paréntesis.",
        r"Según su número de términos se llama \textbf{monomio} (un término), \textbf{binomio} (dos), \textbf{trinomio} "
        r"(tres) o, en general, \textbf{polinomio}.",
        r"El \textbf{grado} de una expresión es el \textbf{mayor} de los grados de sus términos (no la suma de todos). "
        r"Los números solos, como $-3$, son términos de grado $0$.",
    ],
    definiciones=[dict(titulo="Ejemplo", contenido=r"3x^2+4x^5-3:\quad\text{trinomio de grado }5")],
    pasos=[
        r"Cuenta los términos separados por $+$ o $-$ para clasificar la expresión.",
        r"Calcula el grado de cada término.",
        r"El grado de la expresión es el mayor de ellos.",
    ],
    ejemplos=[
        dict(enunciado=r"Clasifica $2x-5$ y determina su grado.",
             pasos=[r"Dos términos: $2x$ (grado $1$) y $-5$ (grado $0$).", r"El mayor grado es $1$."],
             resultado=r"binomio de grado \ro{$1$}"),
        dict(enunciado=r"Clasifica $2x^5+5y^2-1$ y determina su grado.",
             pasos=[r"Tres términos, de grados $5$, $2$ y $0$.", r"El mayor es $5$."],
             resultado=r"trinomio de grado \ro{$5$}"),
        dict(enunciado=r"Clasifica $9x^3y^6z^4$ y determina su grado.",
             pasos=[r"Es un solo término (no hay sumas ni restas).", r"Grado: $3+6+4=13$."],
             resultado=r"monomio de grado \ro{$13$}"),
    ],
    error_frecuente=r"Sumar los grados de todos los términos: el grado de $2x^5+5y^2-1$ no es $5+2+0=7$. Se elige el "
                    r"término de mayor grado.",
    consejo=r"Encierra cada término en un círculo junto con el signo que lo precede; así no confundirás términos con factores.",
)

B["7B-ALG-EXPR-04"] = dict(
    objetivo="Valorizar expresiones algebraicas reemplazando las variables por números, incluidos negativos.",
    explicacion=[
        r"\textbf{Valorizar} una expresión es reemplazar cada variable por un número dado y calcular el resultado. Así se "
        r"obtiene el valor numérico de la expresión para esos datos.",
        r"Al reemplazar conviene escribir cada número entre \textbf{paréntesis}, sobre todo si es negativo: "
        r"$-2y^2$ con $y=-2$ es $-2\cdot(-2)^2=-2\cdot4=-8$. Sin paréntesis es fácil equivocarse con los signos.",
        r"Luego se respeta la prioridad de las operaciones: potencias, después multiplicaciones y divisiones, y al final "
        r"sumas y restas.",
    ],
    pasos=[
        r"Reemplaza cada variable por su valor, entre paréntesis.",
        r"Calcula las potencias.",
        r"Resuelve multiplicaciones y divisiones, y luego sumas y restas.",
    ],
    ejemplos=[
        dict(enunciado=r"Valoriza $3x-2y^2+4z$ con $x=1$, $y=-2$ y $z=-3$.",
             pasos=[r"$3\cdot(1)-2\cdot(-2)^2+4\cdot(-3)$.", r"Potencia: $(-2)^2=4$. Queda $3-2\cdot4+4\cdot(-3)$.",
                    r"Productos: $3-8-12$.", r"Suma: $3-8-12=-17$."],
             resultado=r"\ro{$-17$}"),
        dict(enunciado=r"Valoriza $\dfrac{a^2-b}{2}+ab$ con $a=-3$ y $b=5$.",
             pasos=[r"$\dfrac{(-3)^2-5}{2}+(-3)\cdot5$.", r"$=\dfrac{9-5}{2}-15=\dfrac{4}{2}-15$.", r"$=2-15=-13$."],
             resultado=r"\ro{$-13$}"),
        dict(enunciado=r"El perímetro de un rectángulo de largo $\ell$ y ancho $a$ es $2\ell+2a$. Calcula el perímetro "
                       r"si $\ell=7{,}5$ cm y $a=4$ cm.",
             pasos=[r"$2\cdot(7{,}5)+2\cdot(4)$.", r"$=15+8=23$."],
             resultado=r"\ro{$23$ cm}"),
    ],
    error_frecuente=r"Calcular $-2^2$ como $4$. Sin paréntesis, $-2^2=-(2\cdot2)=-4$, mientras que $(-2)^2=4$. Por eso, al "
                    r"reemplazar un negativo, se escribe siempre entre paréntesis.",
    consejo=r"Escribe primero la expresión con los paréntesis vacíos y luego rellénalos con los valores: así no olvidas "
            r"ninguna variable.",
)

B["7B-ALG-EXPR-05"] = dict(
    objetivo="Reconocer términos semejantes y reducirlos sumando sus coeficientes.",
    explicacion=[
        r"Dos o más términos son \textbf{semejantes} si tienen \textbf{exactamente la misma parte literal}: las mismas "
        r"variables con los mismos exponentes. $3x^2$ y $-5x^2$ son semejantes; $3x^2$ y $3x$ no lo son.",
        r"\textbf{Reducir} términos semejantes es sumar (o restar) sus coeficientes y conservar la parte literal. Es como "
        r"contar objetos de la misma clase: $4$ manzanas más $7$ manzanas son $11$ manzanas, y $4x+7x=11x$.",
        r"Los términos que no son semejantes no se pueden juntar: $2x+3y$ queda igual. El orden de las letras no importa "
        r"($mn=nm$), porque la multiplicación es conmutativa.",
    ],
    definiciones=[dict(titulo="Reducción", contenido=r"a\,x^n+b\,x^n=(a+b)\,x^n")],
    pasos=[
        r"Identifica los grupos de términos semejantes (puedes marcarlos con colores o subrayados).",
        r"Suma los coeficientes de cada grupo, con sus signos.",
        r"Escribe el resultado con la parte literal de cada grupo; los términos sin semejantes se copian igual.",
    ],
    ejemplos=[
        dict(enunciado=r"Reduce $10mn-5nm+8mn-12mn$.",
             pasos=[r"Como $nm=mn$, los cuatro términos son semejantes.", r"Coeficientes: $10-5+8-12=1$."],
             resultado=r"\ro{$mn$}"),
        dict(enunciado=r"Reduce $2x^2+6y-5x^2-9y+z$.",
             pasos=[r"Términos en $x^2$: $2-5=-3$, da $-3x^2$.", r"Términos en $y$: $6-9=-3$, da $-3y$.",
                    r"$z$ no tiene semejantes: se copia."],
             resultado=r"\ro{$-3x^2-3y+z$}"),
        dict(enunciado=r"Reduce $\dfrac{2}{3}p^2-\dfrac{5}{4}p^2+\dfrac{4}{6}p^2$.",
             pasos=[r"Los tres son semejantes. Con denominador común $12$: $\dfrac{8}{12}-\dfrac{15}{12}+\dfrac{8}{12}$.",
                    r"$\dfrac{8-15+8}{12}=\dfrac{1}{12}$."],
             resultado=r"\ro{$\dfrac{1}{12}p^2$}"),
    ],
    error_frecuente=r"Juntar términos no semejantes, como $3x+2x^2=5x^3$. $x$ y $x^2$ son partes literales distintas: la "
                    r"expresión $3x+2x^2$ ya está reducida.",
    consejo=r"Al reducir, los exponentes \textbf{no cambian}: solo se suman los coeficientes.",
)

B["7B-ALG-EXPR-06"] = dict(
    objetivo="Reducir expresiones con paréntesis aplicando la regla de los signos y la propiedad distributiva.",
    explicacion=[
        r"Para reducir una expresión con paréntesis primero hay que eliminarlos. Un signo $+$ delante del paréntesis "
        r"\textbf{conserva} los signos de los términos de adentro; un signo $-$ los \textbf{cambia todos}, porque equivale "
        r"a multiplicar por $-1$.",
        r"Si delante del paréntesis hay un número (o un término), se multiplica por \textbf{cada} término de adentro "
        r"(propiedad distributiva): $3(x-2)=3x-6$.",
        r"Si hay paréntesis dentro de corchetes, se eliminan \textbf{de adentro hacia afuera}, reduciendo en cada paso "
        r"cuando sea posible.",
    ],
    definiciones=[dict(titulo="Eliminación de paréntesis",
                       contenido=r"+(a-b)=a-b\qquad-(a-b)=-a+b\qquad k(a+b)=ka+kb")],
    pasos=[
        r"Elimina el paréntesis más interior aplicando la regla del signo o la distributiva.",
        r"Reduce los términos semejantes que queden dentro del siguiente agrupador.",
        r"Repite hasta eliminar todos los paréntesis y reduce el resultado final.",
    ],
    ejemplos=[
        dict(enunciado=r"Reduce $5a^3-(2a^3+a^3)$.",
             pasos=[r"El $-$ cambia los signos de adentro: $5a^3-2a^3-a^3$.", r"Coeficientes: $5-2-1=2$."],
             resultado=r"\ro{$2a^3$}"),
        dict(enunciado=r"Reduce $7a-[2a-(a+3)]$.",
             pasos=[r"Paréntesis interior, con signo $-$: $2a-(a+3)=2a-a-3=a-3$.",
                    r"Queda $7a-[a-3]$; el $-$ cambia los signos: $7a-a+3$.", r"Reduciendo: $6a+3$."],
             resultado=r"\ro{$6a+3$}"),
        dict(enunciado=r"Reduce $3(x-2)-2(x-5)$.",
             pasos=[r"Distributiva: $3x-6$ y $-2x+10$ (el $-2$ multiplica a ambos términos).",
                    r"$3x-6-2x+10=x+4$."],
             resultado=r"\ro{$x+4$}"),
    ],
    error_frecuente=r"Cambiar solo el signo del primer término: $-(a+3)\neq-a+3$. El signo menos afecta a todos los "
                    r"términos: $-(a+3)=-a-3$.",
    consejo=r"Antes de eliminar un paréntesis con signo $-$, cuenta cuántos términos tiene: todos deben cambiar de signo.",
)

B["7B-ALG-EXPR-07"] = dict(
    objetivo="Modelar situaciones con expresiones algebraicas, reducirlas y valorizarlas.",
    explicacion=[
        r"Muchas situaciones se pueden describir con una expresión algebraica: el perímetro de una figura, la suma de "
        r"edades o el costo de una compra. Para hacerlo, se define qué representa cada letra, se traduce el enunciado y "
        r"se reduce la expresión.",
        r"Una vez obtenida la expresión, se puede \textbf{valorizar} para un caso concreto. Al final, la respuesta se "
        r"escribe con una oración en el contexto del problema, con sus unidades.",
    ],
    pasos=[
        r"Define qué representa cada letra.",
        r"Traduce cada dato del enunciado al lenguaje algebraico.",
        r"Escribe la expresión pedida y redúcela.",
        r"Si se pide un valor, valoriza y responde con una oración.",
    ],
    ejemplos=[
        dict(enunciado=r"Un rectángulo mide $3x$ de largo y $x+2$ de ancho. Escribe su perímetro reducido.",
             pasos=[r"Perímetro: dos largos más dos anchos, $2\cdot3x+2(x+2)$.",
                    r"$=6x+2x+4$.", r"$=8x+4$."],
             resultado=r"$P=\ro{8x+4}$"),
        dict(enunciado=r"Ana tiene $x$ años; su hermano tiene el doble de su edad más $3$ años, y su padre, el triple de "
                       r"la edad de Ana más $5$. Escribe la suma de las tres edades y calcúlala si Ana tiene $10$ años.",
             pasos=[r"Edades: Ana $x$; hermano $2x+3$; padre $3x+5$.",
                    r"Suma: $x+(2x+3)+(3x+5)=6x+8$.",
                    r"Con $x=10$: $6\cdot10+8=68$."],
             resultado=r"suma $\ro{6x+8}$; con $x=10$, \ro{$68$ años}"),
        dict(enunciado=r"Un cuaderno cuesta $c$ pesos y un lápiz $\ell$ pesos. Escribe el costo de $4$ cuadernos y $3$ "
                       r"lápices, y calcúlalo si $c=1{.}500$ y $\ell=400$.",
             pasos=[r"Costo: $4c+3\ell$ (no son términos semejantes, no se reducen).",
                    r"$4\cdot1{.}500+3\cdot400=6{.}000+1{.}200=7{.}200$."],
             resultado=r"$\ro{4c+3\ell}$; con esos precios, \ro{$\$\,7{.}200$}"),
    ],
    error_frecuente=r"Olvidar que en el perímetro cada lado se cuenta dos veces, o escribir $2\cdot x+2$ en lugar de "
                    r"$2(x+2)$: el paréntesis indica que se duplica todo el ancho.",
    consejo=r"Valoriza la expresión con un número sencillo y compara con un cálculo directo de la situación para "
            r"comprobar que la expresión es correcta.",
)
