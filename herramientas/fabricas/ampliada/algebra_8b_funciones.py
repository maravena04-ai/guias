"""Teoría ampliada 8B-ALG-FUN (Relaciones y funciones)."""

CONTENIDO = "8B-ALG-FUN"
CARPETA = "contenido/algebra/8B/relaciones_funciones"

B = {}

B["8B-ALG-FUN-01"] = dict(
    objetivo="Reconocer una relación entre dos conjuntos e identificar su dominio, codominio y recorrido.",
    explicacion=[
        r"Una \textbf{relación} $R$ de un conjunto $A$ en un conjunto $B$ es un conjunto de pares ordenados $(a,b)$ con "
        r"$a\in A$ y $b\in B$, que indica qué elementos de $A$ están asociados con qué elementos de $B$. Se puede dar como "
        r"lista de pares, con una regla o con un diagrama de flechas.",
        r"El \textbf{dominio} de $R$ son los elementos de $A$ que aparecen como primera componente de algún par. El "
        r"\textbf{codominio} es todo el conjunto de llegada $B$. El \textbf{recorrido} son los elementos de $B$ que "
        r"efectivamente aparecen como segunda componente.",
        r"El recorrido siempre está contenido en el codominio, pero puede ser más pequeño: pueden quedar elementos de $B$ "
        r"a los que no llega ninguna flecha.",
    ],
    definiciones=[dict(titulo="Dominio y recorrido",
                       contenido=r"\mathrm{Dom}(R)=\{a\in A\mid(a,b)\in R\}\qquad\mathrm{Rec}(R)=\{b\in B\mid(a,b)\in R\}")],
    pasos=[
        r"Escribe la relación como lista de pares (si viene dada por una regla, aplícala).",
        r"El dominio son las primeras componentes; el recorrido, las segundas.",
        r"El codominio es el conjunto de llegada completo.",
    ],
    ejemplos=[
        dict(enunciado=r"Sean $A=\{a,b,c,d,e\}$, $B=\{1,2,3\}$ y $R=\{(a,1),(c,3),(e,1)\}$. Determina dominio, codominio y recorrido.",
             pasos=[r"Primeras componentes: $a$, $c$, $e$.", r"Segundas componentes: $1$, $3$ (el $1$ se cuenta una vez).",
                    r"Codominio: el conjunto $B$ completo."],
             resultado=r"$\mathrm{Dom}=\ro{\{a,c,e\}}$, codominio $\ro{\{1,2,3\}}$, $\mathrm{Rec}=\ro{\{1,3\}}$"),
        dict(enunciado=r"Sean $A=\{1,2,3\}$, $B=\{4,5,6,7\}$ y $R=\{(a,b)\in A\times B\mid b=a+3\}$. Escribe $R$ y su recorrido.",
             pasos=[r"Se aplica la regla: $1\to4$, $2\to5$, $3\to6$.", r"$R=\{(1,4),(2,5),(3,6)\}$.",
                    r"El $7$ está en el codominio, pero no en el recorrido."],
             resultado=r"$\mathrm{Rec}(R)=\ro{\{4,5,6\}}$"),
        dict(enunciado=r"En la relación «$x$ es divisor de $y$» de $A=\{2,3\}$ en $B=\{4,6,9\}$, escribe los pares.",
             pasos=[r"$2$ divide a $4$ y a $6$.", r"$3$ divide a $6$ y a $9$."],
             resultado=r"\ro{$\{(2,4),(2,6),(3,6),(3,9)\}$}"),
    ],
    error_frecuente=r"Confundir codominio con recorrido. El codominio es todo el conjunto de llegada; el recorrido, solo "
                    r"los elementos a los que llega alguna flecha.",
    consejo=r"Dibuja un diagrama de flechas: el recorrido son los elementos de llegada con al menos una flecha.",
)

B["8B-ALG-FUN-02"] = dict(
    objetivo="Construir el producto cartesiano de dos conjuntos y contar sus elementos.",
    explicacion=[
        r"El \textbf{producto cartesiano} $A\times B$ es el conjunto de \textbf{todos} los pares ordenados posibles cuya "
        r"primera componente está en $A$ y la segunda en $B$.",
        r"Si $A$ tiene $m$ elementos y $B$ tiene $n$, cada elemento de $A$ forma un par con cada elemento de $B$: en total "
        r"hay $m\cdot n$ pares. Por el orden de los pares, en general $A\times B\neq B\times A$.",
        r"Toda relación de $A$ en $B$ es una parte (subconjunto) del producto cartesiano: elige algunos de esos pares.",
    ],
    definiciones=[dict(titulo="Producto cartesiano", contenido=r"A\times B=\{(a,b)\mid a\in A\ \text{y}\ b\in B\}\qquad|A\times B|=m\cdot n")],
    pasos=[
        r"Toma el primer elemento de $A$ y fórmalo en par con cada elemento de $B$.",
        r"Repite con cada elemento de $A$.",
        r"Comprueba que tienes $m\cdot n$ pares.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe $A\times B$ si $A=\{1,2\}$ y $B=\{x,y\}$.",
             pasos=[r"Con $1$: $(1,x)$, $(1,y)$. Con $2$: $(2,x)$, $(2,y)$.", r"$2\cdot2=4$ pares."],
             resultado=r"\ro{$\{(1,x),(1,y),(2,x),(2,y)\}$}"),
        dict(enunciado=r"Escribe $A\times B$ si $A=\{a,b,c\}$ y $B=\{0,1\}$.",
             pasos=[r"Cada letra forma dos pares.", r"$3\cdot2=6$ pares."],
             resultado=r"\ro{$\{(a,0),(a,1),(b,0),(b,1),(c,0),(c,1)\}$}"),
        dict(enunciado=r"Un menú tiene $4$ platos de fondo y $3$ postres. ¿Cuántas combinaciones de fondo y postre hay?",
             pasos=[r"Cada combinación es un par (fondo, postre): es el producto cartesiano.", r"$4\cdot3=12$."],
             resultado=r"\ro{$12$ combinaciones}"),
    ],
    error_frecuente=r"Olvidar pares o invertir el orden: $(x,1)$ no pertenece a $A\times B$ si $A=\{1,2\}$; pertenece a "
                    r"$B\times A$.",
    consejo=r"Organiza los pares en una tabla de doble entrada: filas para $A$ y columnas para $B$.",
)

B["8B-ALG-FUN-03"] = dict(
    objetivo="Identificar imágenes y preimágenes en una relación o función.",
    explicacion=[
        r"Si el par $(a,b)$ pertenece a la relación, se dice que $b$ es \textbf{imagen} de $a$ y que $a$ es "
        r"\textbf{preimagen} de $b$. Con flechas: la imagen es el elemento al que llega la flecha y la preimagen, el "
        r"elemento del que sale.",
        r"Un elemento puede tener \textbf{varias preimágenes}: si $(a,1)$ y $(e,1)$ están en la relación, $a$ y $e$ son "
        r"preimágenes de $1$. El conjunto de todas las imágenes es el recorrido; el de las preimágenes, el dominio.",
        r"En una función $f(x)$, la imagen de $a$ es $f(a)$, y las preimágenes de $k$ son las soluciones de $f(x)=k$.",
    ],
    definiciones=[dict(titulo="Imagen y preimagen",
                       contenido=r"(a,b)\in R:\quad b\ \text{es imagen de}\ a\quad\text{y}\quad a\ \text{es preimagen de}\ b")],
    pasos=[
        r"Para la imagen de $a$: busca los pares que empiezan en $a$ (o evalúa $f(a)$).",
        r"Para las preimágenes de $b$: busca todos los pares que terminan en $b$ (o resuelve $f(x)=b$).",
        r"Escribe todas las que encuentres.",
    ],
    ejemplos=[
        dict(enunciado=r"En $R=\{(a,1),(c,3),(e,1)\}$, ¿cuál es la imagen de $c$ y cuáles son las preimágenes de $1$?",
             pasos=[r"El par que empieza en $c$ es $(c,3)$.", r"Los pares que terminan en $1$ son $(a,1)$ y $(e,1)$."],
             resultado=r"imagen de $c$: \ro{$3$}; preimágenes de $1$: \ro{$a$ y $e$}"),
        dict(enunciado=r"Sea $f(x)=x^2$ con dominio $\{-2,-1,0,1,2\}$. Calcula la imagen de $-2$ y las preimágenes de $1$.",
             pasos=[r"$f(-2)=(-2)^2=4$.", r"$x^2=1$ se cumple para $x=-1$ y $x=1$."],
             resultado=r"imagen \ro{$4$}; preimágenes \ro{$-1$ y $1$}"),
        dict(enunciado=r"Con la misma $f$, ¿tiene preimagen el $3$?",
             pasos=[r"Se busca $x$ en el dominio con $x^2=3$.", r"Los cuadrados posibles son $0$, $1$ y $4$."],
             resultado=r"\ro{no}: el $3$ no está en el recorrido"),
    ],
    error_frecuente=r"Dar una sola preimagen cuando hay varias: en $f(x)=x^2$, tanto $1$ como $-1$ tienen imagen $1$.",
    consejo=r"Imagen: «¿a dónde va?». Preimagen: «¿de dónde viene?».",
)

B["8B-ALG-FUN-04"] = dict(
    objetivo="Distinguir cuándo una relación es una función.",
    explicacion=[
        r"Una \textbf{función} $f:A\to B$ es una relación especial en la que \textbf{a cada elemento de $A$ le corresponde "
        r"exactamente una imagen en $B$}. Se deben cumplir dos condiciones: todos los elementos de $A$ tienen imagen, y "
        r"ninguno tiene más de una.",
        r"En un diagrama de flechas: de \textbf{cada} elemento de $A$ sale \textbf{una y solo una} flecha. En cambio, a un "
        r"elemento de $B$ pueden llegar varias flechas o ninguna; eso no impide que sea función.",
        r"Toda función es una relación, pero no toda relación es función.",
    ],
    definiciones=[dict(titulo="Función", contenido=r"f:A\to B,\quad\text{cada }x\in A\text{ tiene exactamente una imagen }f(x)")],
    pasos=[
        r"Revisa que todos los elementos del conjunto de partida tengan imagen.",
        r"Revisa que ninguno tenga dos o más imágenes.",
        r"Si se cumplen ambas condiciones, es función.",
    ],
    ejemplos=[
        dict(enunciado=r"Sea $A=\{1,2,3\}$ y $R=\{(1,5),(2,5),(3,5)\}$. ¿Es función?",
             pasos=[r"Cada elemento de $A$ tiene una sola imagen.", r"Que todas lleguen al $5$ no importa."],
             resultado=r"\ro{sí es función}"),
        dict(enunciado=r"Sea $A=\{\alpha,\beta,\delta\}$ y $R=\{(\alpha,1),(\beta,2),(\delta,1),(\delta,3)\}$. ¿Es función?",
             pasos=[r"$\delta$ aparece en dos pares con imágenes distintas: $1$ y $3$."],
             resultado=r"\ro{no es función}"),
        dict(enunciado=r"Sea $A=\{1,2,3\}$ y $R=\{(1,4),(2,6)\}$. ¿Es función de $A$ en $B$?",
             pasos=[r"El $3$ no tiene imagen."],
             resultado=r"\ro{no es función} de $A$ en $B$"),
    ],
    error_frecuente=r"Pensar que no es función si dos elementos tienen la misma imagen. Eso está permitido; lo que no se "
                    r"permite es que un elemento tenga dos imágenes.",
    consejo=r"Fíjate en las flechas que \textbf{salen}: exactamente una desde cada elemento de partida.",
)

B["8B-ALG-FUN-05"] = dict(
    objetivo="Usar la notación $f(x)$ y evaluar funciones en distintos valores.",
    explicacion=[
        r"Una función se escribe con la notación $f(x)$, que se lee «$f$ de $x$»: $f$ es el nombre de la función y $x$ es la "
        r"\textbf{variable independiente}. La expresión que define $f(x)$ es la \textbf{regla}, por ejemplo $f(x)=3x-2$.",
        r"\textbf{Evaluar} la función en un número es reemplazar $x$ por ese número en la regla y calcular. El resultado es "
        r"la imagen de ese número: $f(4)=3\cdot4-2=10$.",
        r"Igual que al valorizar expresiones, conviene reemplazar entre paréntesis, sobre todo con números negativos.",
    ],
    definiciones=[dict(titulo="Evaluación", contenido=r"f(a)=\text{valor de la regla cuando }x=a")],
    pasos=[
        r"Escribe la regla con paréntesis en lugar de $x$.",
        r"Coloca el número dentro de los paréntesis.",
        r"Calcula respetando la prioridad de las operaciones.",
    ],
    ejemplos=[
        dict(enunciado=r"Si $f(x)=3x-2$, calcula $f(4)$ y $f(-1)$.",
             pasos=[r"$f(4)=3\cdot(4)-2=12-2=10$.", r"$f(-1)=3\cdot(-1)-2=-3-2=-5$."],
             resultado=r"$f(4)=\ro{10}$ y $f(-1)=\ro{-5}$"),
        dict(enunciado=r"Si $g(x)=x^2-2x$, calcula $g(3)$ y $g(-2)$.",
             pasos=[r"$g(3)=(3)^2-2\cdot(3)=9-6=3$.", r"$g(-2)=(-2)^2-2\cdot(-2)=4+4=8$."],
             resultado=r"$g(3)=\ro{3}$ y $g(-2)=\ro{8}$"),
        dict(enunciado=r"Si $h(x)=5-x$, calcula $h(0)+h(5)$.",
             pasos=[r"$h(0)=5$ y $h(5)=0$.", r"$5+0=5$."],
             resultado=r"\ro{$5$}"),
    ],
    error_frecuente=r"Interpretar $f(4)$ como $f\cdot4$. La notación $f(4)$ significa «la imagen de $4$», no una multiplicación.",
    consejo=r"Con negativos, escribe siempre el paréntesis: $(-2)^2=4$, mientras que $-2^2=-4$.",
)

B["8B-ALG-FUN-06"] = dict(
    objetivo="Representar funciones con tablas, pares ordenados y gráficos, y reconocer gráficos de funciones.",
    explicacion=[
        r"Una misma función se puede representar de varias formas: con su \textbf{regla} $f(x)$, con una \textbf{tabla de "
        r"valores}, como \textbf{pares ordenados} $(x,f(x))$ o con un \textbf{gráfico} en el plano cartesiano. Pasar de una "
        r"representación a otra ayuda a entender la función.",
        r"Para construir la tabla se eligen valores de $x$ y se evalúa la función. Cada fila de la tabla es un par ordenado "
        r"y cada par es un punto del gráfico.",
        r"Un gráfico representa una función si \textbf{cada recta vertical lo corta a lo más en un punto} (prueba de la "
        r"recta vertical): si una recta vertical lo cortara en dos puntos, un mismo $x$ tendría dos imágenes.",
    ],
    pasos=[
        r"Elige valores de $x$ y calcula $f(x)$ para armar la tabla.",
        r"Escribe los pares $(x,f(x))$ y ubícalos en el plano.",
        r"Si te dan la tabla, busca la regla que relaciona $x$ con $y$.",
    ],
    ejemplos=[
        dict(enunciado=r"Construye la tabla y los pares de $f(x)=2x+1$ para $x=0,1,2$.",
             pasos=[r"$f(0)=1$, $f(1)=3$, $f(2)=5$.", r"Los puntos quedan alineados en el gráfico."],
             resultado=r"pares \ro{$(0,1),(1,3),(2,5)$}"),
        dict(enunciado=r"Una tabla tiene $x=1,2,3,4$ e $y=3,6,9,12$. Escribe la regla.",
             pasos=[r"Cada $y$ es el triple de su $x$: $3=3\cdot1$, $6=3\cdot2$, …"],
             resultado=r"\ro{$f(x)=3x$}"),
        dict(enunciado=r"¿Representa una función una circunferencia dibujada en el plano?",
             pasos=[r"Una recta vertical que pasa por el interior la corta en dos puntos.",
                    r"Ese valor de $x$ tendría dos imágenes."],
             resultado=r"\ro{no}"),
    ],
    error_frecuente=r"Unir con líneas puntos de una tabla cuando la variable solo toma valores enteros (por ejemplo, "
                    r"cantidad de personas). En ese caso el gráfico son puntos aislados.",
    consejo=r"Para encontrar la regla en una tabla, calcula cuánto aumenta $y$ cuando $x$ aumenta en $1$.",
)
