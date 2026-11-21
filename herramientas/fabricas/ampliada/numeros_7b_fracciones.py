"""Teoría ampliada 7B-NUM-FRAC (Fracciones y decimales)."""

CONTENIDO = "7B-NUM-FRAC"
CARPETA = "contenido/numeros/7B/fracciones"

B = {}

B["7B-NUM-FRAC-01"] = dict(
    objetivo="Representar una fracción como parte de una figura, de una colección o de una medida.",
    explicacion=[
        r"Una \textbf{fracción} $\dfrac{a}{b}$ expresa una parte de un entero: el \textbf{denominador} $b$ indica en "
        r"cuántas partes \textbf{iguales} se divide el entero, y el \textbf{numerador} $a$ cuántas de esas partes se toman.",
        r"El «entero» puede ser una figura (una pizza, un rectángulo), una colección (un curso de $30$ estudiantes) o una "
        r"medida (una hora, un metro). En una colección, la fracción compara la cantidad de la parte con el total; en una "
        r"medida, compara usando la misma unidad.",
        r"La condición esencial es que las partes sean iguales: una figura dividida en partes de distinto tamaño no "
        r"representa una fracción, aunque se pinte una de ellas.",
    ],
    definiciones=[dict(titulo="Fracción",
                       contenido=r"\dfrac{a}{b}:\ \text{el entero se divide en }b\text{ partes iguales y se toman }a")],
    pasos=[
        r"Identifica cuál es el entero (la figura, el total de la colección o la unidad de medida).",
        r"Cuenta en cuántas partes iguales está dividido: ese es el denominador.",
        r"Cuenta cuántas partes se toman: ese es el numerador. Simplifica si es posible.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Qué fracción representa cada figura? \quad [[fig:7B-NUM-FRAC-F001]] \qquad [[fig:7B-NUM-FRAC-F002]]",
             pasos=[r"La primera está dividida en $6$ partes iguales y hay $5$ pintadas: $\dfrac{5}{6}$.",
                    r"La segunda está dividida en $8$ partes iguales y hay $3$ pintadas: $\dfrac{3}{8}$."],
             resultado=r"\ro{$\dfrac{5}{6}$} y \ro{$\dfrac{3}{8}$}"),
        dict(enunciado=r"De $24$ lápices, $9$ son rojos. ¿Qué fracción del total son rojos?",
             pasos=[r"El entero es la colección de $24$ lápices; la parte son los $9$ rojos: $\dfrac{9}{24}$.",
                    r"Simplificando por $3$: $\dfrac{9}{24}=\dfrac{3}{8}$."],
             resultado=r"\ro{$\dfrac{3}{8}$} de los lápices son rojos"),
        dict(enunciado=r"¿Qué fracción de una hora son $45$ minutos?",
             pasos=[r"Hay que usar la misma unidad: una hora tiene $60$ minutos.",
                    r"$\dfrac{45}{60}$, y simplificando por $15$: $\dfrac{3}{4}$."],
             resultado=r"\ro{$\dfrac{3}{4}$} de hora"),
    ],
    error_frecuente=r"Escribir la parte sobre «lo que no se toma». Si de $24$ lápices $9$ son rojos, la fracción de rojos "
                    r"es $\dfrac{9}{24}$ y no $\dfrac{9}{15}$: el denominador siempre es el total.",
    consejo=r"Antes de escribir la fracción, pregúntate «¿parte de qué?». La respuesta te dice cuál es el denominador.",
)

B["7B-NUM-FRAC-02"] = dict(
    objetivo="Amplificar fracciones para obtener fracciones equivalentes con el denominador que se necesite.",
    explicacion=[
        r"\textbf{Amplificar} una fracción es multiplicar su numerador y su denominador por un mismo número distinto de "
        r"cero. El resultado es una \textbf{fracción equivalente}: representa la misma cantidad, pero con partes más pequeñas.",
        r"Por ejemplo, $\dfrac{2}{5}$ y $\dfrac{6}{15}$ son equivalentes: si cada quinto se divide en $3$ partes iguales, "
        r"las $2$ partes tomadas pasan a ser $6$ partes de un total de $15$. La cantidad pintada no cambia.",
        r"Amplificar es especialmente útil para escribir dos fracciones con el \textbf{mismo denominador} y así "
        r"compararlas, sumarlas o restarlas.",
    ],
    definiciones=[dict(titulo="Amplificación",
                       contenido=r"\dfrac{a}{b}=\dfrac{a}{b}\cdot\ro{\dfrac{c}{c}}=\dfrac{a\cdot c}{b\cdot c},\quad c\neq0")],
    pasos=[
        r"Decide por qué número amplificar (si te dan el denominador final, divide ese denominador por el actual).",
        r"Multiplica numerador y denominador por ese número.",
        r"Comprueba que la nueva fracción es equivalente: al simplificarla debes volver a la original.",
    ],
    ejemplos=[
        dict(enunciado=r"Amplifica $\dfrac{2}{5}$ por $3$ y explica por qué representa la misma cantidad.",
             pasos=[r"$\dfrac{2}{5}\cdot\az{\dfrac{3}{3}}=\dfrac{6}{15}$.",
                    r"Multiplicar por $\dfrac{3}{3}$ es multiplicar por $1$: el valor no cambia, solo cada parte se "
                    r"divide en $3$."],
             resultado=r"$\dfrac{2}{5}=\ro{\dfrac{6}{15}}$"),
        dict(enunciado=r"Escribe $\dfrac{3}{8}$ como fracción equivalente de denominador $40$.",
             pasos=[r"$40:8=5$: hay que amplificar por $5$.",
                    r"$\dfrac{3\cdot5}{8\cdot5}=\dfrac{15}{40}$."],
             resultado=r"$\dfrac{3}{8}=\ro{\dfrac{15}{40}}$"),
        dict(enunciado=r"Escribe $\dfrac{3}{4}$ y $\dfrac{5}{6}$ con el mismo denominador.",
             pasos=[r"Un denominador común es el m.c.m. de $4$ y $6$, que es $12$.",
                    r"$\dfrac{3}{4}=\dfrac{9}{12}$ (amplificando por $3$) y $\dfrac{5}{6}=\dfrac{10}{12}$ (por $2$)."],
             resultado=r"\ro{$\dfrac{9}{12}$} y \ro{$\dfrac{10}{12}$}"),
    ],
    error_frecuente=r"Amplificar solo el denominador o sumar el mismo número arriba y abajo: $\dfrac{2}{5}\neq\dfrac{2+3}{5+3}"
                    r"=\dfrac{5}{8}$. Solo multiplicar (o dividir) ambos términos por el mismo número conserva el valor.",
    consejo=r"Para igualar denominadores usa el m.c.m.: así trabajas con los números más pequeños posibles.",
)

B["7B-NUM-FRAC-03"] = dict(
    objetivo="Simplificar fracciones hasta obtener la fracción irreductible.",
    explicacion=[
        r"\textbf{Simplificar} una fracción es dividir su numerador y su denominador por un mismo número (un divisor "
        r"común). Se obtiene una fracción equivalente con números más pequeños.",
        r"Se puede simplificar en varios pasos, dividiendo por divisores comunes pequeños ($2$, $3$, $5$, …), o en un solo "
        r"paso dividiendo por el \textbf{MCD} del numerador y el denominador.",
        r"Cuando el numerador y el denominador ya no tienen divisores comunes (son primos entre sí), la fracción es "
        r"\textbf{irreductible} (F.I.) y no se puede simplificar más.",
    ],
    definiciones=[dict(titulo="Simplificación",
                       contenido=r"\dfrac{a}{b}=\dfrac{a:c}{b:c},\quad c\text{ divisor común};\qquad "
                                 r"\text{con }c=\mathrm{MCD}(a,b)\text{ se obtiene la F.I.}")],
    pasos=[
        r"Busca un divisor común del numerador y el denominador (usa los criterios de divisibilidad o el MCD).",
        r"Divide ambos términos por ese número.",
        r"Repite hasta que no tengan divisores comunes: esa es la fracción irreductible.",
    ],
    ejemplos=[
        dict(enunciado=r"Simplifica $\dfrac{36}{45}$ hasta la fracción irreductible.",
             pasos=[r"Ambos son divisibles por $3$ (sus cifras suman $9$): $\dfrac{36}{45}=\dfrac{12}{15}$.",
                    r"Otra vez por $3$: $\dfrac{12}{15}=\dfrac{4}{5}$.",
                    r"$4$ y $5$ no tienen divisores comunes: es irreductible."],
             resultado=r"$\dfrac{36}{45}=\ro{\dfrac{4}{5}}$"),
        dict(enunciado=r"Simplifica $\dfrac{100}{150}$ en un solo paso.",
             pasos=[r"$\mathrm{MCD}(100,150)=50$.", r"$\dfrac{100:50}{150:50}=\dfrac{2}{3}$."],
             resultado=r"$\dfrac{100}{150}=\ro{\dfrac{2}{3}}$"),
        dict(enunciado=r"¿Es irreductible $\dfrac{14}{27}$? Justifica.",
             pasos=[r"$14=2\cdot7$ y $27=3^3$.",
                    r"No comparten ningún factor primo: su MCD es $1$."],
             resultado=r"\ro{sí}, es irreductible"),
    ],
    error_frecuente=r"Simplificar «tachando cifras»: en $\dfrac{16}{64}$ tachar los $6$ da $\dfrac{1}{4}$ por casualidad, "
                    r"pero en $\dfrac{12}{23}$ daría $\dfrac{1}{3}$, que es falso. Solo se dividen los números completos.",
    consejo=r"Si después de simplificar aún ves que ambos números son pares o que sus cifras suman múltiplo de $3$, "
            r"todavía no llegaste a la irreductible.",
)

B["7B-NUM-FRAC-04"] = dict(
    objetivo="Comparar y ordenar fracciones usando denominadores comunes o la multiplicación cruzada.",
    explicacion=[
        r"Con \textbf{igual denominador}, las partes son del mismo tamaño: es mayor la fracción que toma \textbf{más} "
        r"partes (mayor numerador). Con \textbf{igual numerador}, se toma la misma cantidad de partes: es mayor la que "
        r"tiene partes \textbf{más grandes}, es decir, el \textbf{menor} denominador.",
        r"Si los denominadores y los numeradores son distintos, se amplifican las fracciones para que tengan el mismo "
        r"denominador (usando el m.c.m.) y luego se comparan los numeradores.",
        r"Un atajo equivalente es la \textbf{multiplicación cruzada}: se comparan los productos $a\cdot d$ y $c\cdot b$, "
        r"que son los numeradores que se obtendrían con denominador común $b\cdot d$.",
    ],
    definiciones=[dict(titulo="Multiplicación cruzada",
                       contenido=r"\dfrac{a}{b}>\dfrac{c}{d}\quad\Longleftrightarrow\quad a\cdot d>c\cdot b"
                                 r"\qquad(b,d>0)")],
    pasos=[
        r"Revisa si tienen igual denominador o igual numerador: en ese caso compara directamente.",
        r"Si no, iguala denominadores con el m.c.m. (o usa la multiplicación cruzada).",
        r"Compara los numeradores y escribe la relación con las fracciones originales.",
    ],
    ejemplos=[
        dict(enunciado=r"Compara $\dfrac{5}{8}$ y $\dfrac{5}{6}$.",
             pasos=[r"Igual numerador: se toman $5$ partes en ambas.",
                    r"Un sexto es más grande que un octavo (el entero se divide en menos partes)."],
             resultado=r"\ro{$\dfrac{5}{8}<\dfrac{5}{6}$}"),
        dict(enunciado=r"Compara $\dfrac{5}{3}$ y $\dfrac{3}{2}$ igualando denominadores.",
             pasos=[r"$\mathrm{m.c.m.}(3,2)=6$: $\dfrac{5}{3}=\dfrac{10}{6}$ y $\dfrac{3}{2}=\dfrac{9}{6}$.",
                    r"$10>9$, entonces $\dfrac{10}{6}>\dfrac{9}{6}$."],
             resultado=r"\ro{$\dfrac{5}{3}>\dfrac{3}{2}$}"),
        dict(enunciado=r"Ordena de menor a mayor: $\dfrac{2}{3}$, $\dfrac{3}{4}$ y $\dfrac{7}{12}$.",
             pasos=[r"m.c.m. de $3$, $4$ y $12$ es $12$.",
                    r"$\dfrac{2}{3}=\dfrac{8}{12}$, $\dfrac{3}{4}=\dfrac{9}{12}$, $\dfrac{7}{12}$.",
                    r"Ordenando los numeradores: $7<8<9$."],
             resultado=r"\ro{$\dfrac{7}{12}<\dfrac{2}{3}<\dfrac{3}{4}$}"),
    ],
    error_frecuente=r"Pensar que $\dfrac{1}{8}>\dfrac{1}{6}$ porque $8>6$. Un denominador mayor significa partes "
                    r"\textbf{más pequeñas}: un octavo de pizza es menos que un sexto.",
    consejo=r"Compara también con $\dfrac{1}{2}$ o con $1$ como referencia: $\dfrac{3}{7}<\dfrac{1}{2}<\dfrac{5}{9}$, "
            r"sin necesidad de calcular.",
)

B["7B-NUM-FRAC-05"] = dict(
    objetivo="Transformar fracciones impropias en números mixtos y viceversa.",
    explicacion=[
        r"Una fracción es \textbf{propia} si su numerador es menor que su denominador: vale menos que $1$. Es "
        r"\textbf{impropia} si su numerador es mayor que su denominador: vale más que $1$, porque se toman más partes de "
        r"las que tiene un entero.",
        r"Toda fracción impropia se puede escribir como \textbf{número mixto}: una parte entera y una fracción propia. Por "
        r"ejemplo, $\dfrac{7}{3}$ son $7$ tercios; con $6$ de ellos se forman $2$ enteros y sobra $1$ tercio: "
        r"$\dfrac{7}{3}=2\dfrac{1}{3}$.",
        r"Para hacerlo se divide el numerador por el denominador: el cociente es la parte entera y el resto es el nuevo "
        r"numerador.",
    ],
    definiciones=[dict(titulo="Conversiones",
                       contenido=r"a:b=C\text{ resto }r\ \Rightarrow\ \dfrac{a}{b}=C\dfrac{r}{b}\qquad\qquad "
                                 r"C\dfrac{r}{b}=\dfrac{b\cdot C+r}{b}")],
    pasos=[
        r"De impropia a mixto: divide numerador por denominador; el cociente es el entero y el resto el numerador.",
        r"De mixto a impropia: multiplica el entero por el denominador, suma el numerador y conserva el denominador.",
        r"Comprueba transformando de vuelta.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe $\dfrac{25}{7}$ como número mixto.",
             pasos=[r"$25:7=\az{3}$ con resto $\ro{4}$ (porque $7\cdot3=21$ y $25-21=4$).",
                    r"Hay $3$ enteros y sobran $4$ séptimos."],
             resultado=r"$\dfrac{25}{7}=\ro{3\dfrac{4}{7}}$"),
        dict(enunciado=r"Escribe $4\dfrac{3}{5}$ como fracción impropia.",
             pasos=[r"Cada entero tiene $5$ quintos: $4$ enteros son $5\cdot4=20$ quintos.",
                    r"Más los $3$ quintos: $20+3=23$ quintos."],
             resultado=r"$4\dfrac{3}{5}=\ro{\dfrac{23}{5}}$"),
        dict(enunciado=r"Una receta usa $\dfrac{11}{4}$ tazas de harina. ¿Entre qué números enteros está esa cantidad?",
             pasos=[r"$11:4=2$ con resto $3$: $\dfrac{11}{4}=2\dfrac{3}{4}$.",
                    r"Son $2$ tazas completas y tres cuartos de otra."],
             resultado=r"entre \ro{$2$ y $3$} tazas"),
    ],
    error_frecuente=r"Al pasar de mixto a impropia, multiplicar también el numerador: $4\dfrac{3}{5}\neq\dfrac{4\cdot3}{5}$. "
                    r"El número mixto $4\dfrac{3}{5}$ significa $4+\dfrac{3}{5}$, una suma.",
    consejo=r"Para operar (multiplicar o dividir) conviene usar la fracción impropia; para interpretar una cantidad, "
            r"el número mixto es más claro.",
)

B["7B-NUM-FRAC-06"] = dict(
    objetivo="Ubicar fracciones en la recta numérica dividiendo cada unidad en partes iguales.",
    explicacion=[
        r"Para ubicar $\dfrac{a}{b}$ en la recta, el \textbf{denominador} indica en cuántas partes iguales se divide cada "
        r"unidad (cada tramo entre dos enteros consecutivos) y el \textbf{numerador} cuántas de esas partes se avanzan desde el $0$.",
        r"Si la fracción es impropia, conviene escribirla como número mixto: la parte entera indica entre qué enteros queda "
        r"y la fracción, cuántas partes más se avanza desde ese entero.",
        r"Las fracciones equivalentes quedan en el \textbf{mismo punto} de la recta, porque representan el mismo número.",
    ],
    definiciones=[dict(titulo="Ubicación en la recta",
                       contenido=r"\dfrac{a}{b}:\ \text{cada unidad se divide en }b\text{ partes iguales y se avanzan }a"
                                 r"\text{ partes desde el }0")],
    pasos=[
        r"Divide cada unidad de la recta en tantas partes iguales como indica el denominador.",
        r"Avanza desde el $0$ tantas partes como indica el numerador (o usa el número mixto).",
        r"Marca el punto y rotúlalo con la fracción.",
    ],
    ejemplos=[
        dict(enunciado=r"Ubica $\dfrac{7}{4}$ en la recta numérica.",
             pasos=[r"Cada unidad se divide en $4$ partes iguales.",
                    r"$\dfrac{7}{4}=1\dfrac{3}{4}$: se pasa el $1$ y se avanzan $3$ cuartos más."],
             resultado=r"queda \ro{entre $1$ y $2$}, a $3$ cuartos del $1$"),
        dict(enunciado=r"¿Qué fracción marca un punto que está $2$ partes antes del $1$, si cada unidad se dividió en $5$?",
             pasos=[r"El $1$ corresponde a $\dfrac{5}{5}$.", r"Retroceder $2$ quintos: $\dfrac{5-2}{5}=\dfrac{3}{5}$."],
             resultado=r"\ro{$\dfrac{3}{5}$}"),
        dict(enunciado=r"¿Quedan $\dfrac{2}{3}$ y $\dfrac{4}{6}$ en el mismo punto de la recta? Justifica.",
             pasos=[r"$\dfrac{4}{6}$ simplificado por $2$ es $\dfrac{2}{3}$: son equivalentes.",
                    r"Dividir la unidad en sextos es dividir cada tercio en $2$; $4$ sextos ocupan lo mismo que $2$ tercios."],
             resultado=r"\ro{sí}, quedan en el mismo punto"),
    ],
    error_frecuente=r"Dividir todo el tramo dibujado (por ejemplo, de $0$ a $3$) en $b$ partes en lugar de dividir "
                    r"\textbf{cada unidad}. El denominador se refiere siempre a la unidad.",
    consejo=r"Si la recta tiene marcas, cuenta cuántas partes hay entre $0$ y $1$ antes de leer cualquier punto: eso "
            r"te dice el denominador.",
)

B["7B-NUM-FRAC-07"] = dict(
    objetivo="Sumar y restar fracciones con igual y distinto denominador, incluidos números mixtos.",
    explicacion=[
        r"Con \textbf{igual denominador} las partes son del mismo tamaño, así que se suman o restan los numeradores y se "
        r"conserva el denominador: $\dfrac{2}{7}+\dfrac{3}{7}=\dfrac{5}{7}$.",
        r"Con \textbf{distinto denominador} no se pueden juntar directamente partes de distinto tamaño (tercios con "
        r"cuartos). Primero se amplifican las fracciones a un denominador común, de preferencia el \textbf{m.c.m.}, y "
        r"luego se opera.",
        r"Con números mixtos, lo más seguro es transformarlos en fracciones impropias antes de operar. El resultado se "
        r"simplifica y, si se pide, se escribe como número mixto.",
    ],
    definiciones=[dict(titulo="Adición y sustracción",
                       contenido=r"\dfrac{a}{b}\pm\dfrac{c}{b}=\dfrac{a\pm c}{b}\qquad\qquad"
                                 r"\dfrac{a}{b}\pm\dfrac{c}{d}=\dfrac{a\cdot d\pm c\cdot b}{b\cdot d}")],
    pasos=[
        r"Transforma los números mixtos en fracciones impropias.",
        r"Busca el m.c.m. de los denominadores y amplifica cada fracción.",
        r"Suma o resta los numeradores y conserva el denominador común.",
        r"Simplifica el resultado.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\dfrac{1}{5}+\dfrac{4}{15}-\dfrac{1}{6}$.",
             pasos=[r"m.c.m. de $5$, $15$ y $6$ es $30$.",
                    r"$\dfrac{6}{30}+\dfrac{8}{30}-\dfrac{5}{30}=\dfrac{6+8-5}{30}=\dfrac{9}{30}$.",
                    r"Simplificando por $3$: $\dfrac{3}{10}$."],
             resultado=r"\ro{$\dfrac{3}{10}$}"),
        dict(enunciado=r"Calcula $2\dfrac{1}{3}+1\dfrac{1}{2}$.",
             pasos=[r"$2\dfrac{1}{3}=\dfrac{7}{3}$ y $1\dfrac{1}{2}=\dfrac{3}{2}$.",
                    r"m.c.m. $6$: $\dfrac{14}{6}+\dfrac{9}{6}=\dfrac{23}{6}$.",
                    r"$23:6=3$ resto $5$."],
             resultado=r"\ro{$\dfrac{23}{6}=3\dfrac{5}{6}$}"),
        dict(enunciado=r"De una botella de $2$ litros se sirven $\dfrac{3}{4}$ L y luego $\dfrac{2}{3}$ L. ¿Cuánto queda?",
             pasos=[r"Se calcula $2-\dfrac{3}{4}-\dfrac{2}{3}$ con m.c.m. $12$.",
                    r"$\dfrac{24}{12}-\dfrac{9}{12}-\dfrac{8}{12}=\dfrac{7}{12}$."],
             resultado=r"quedan \ro{$\dfrac{7}{12}$ L}"),
    ],
    error_frecuente=r"Sumar numeradores con numeradores y denominadores con denominadores: "
                    r"$\dfrac{1}{2}+\dfrac{1}{3}\neq\dfrac{2}{5}$. Basta notar que $\dfrac{2}{5}$ es menor que "
                    r"$\dfrac{1}{2}$, ¡y se le sumó algo positivo!",
    consejo=r"Estima antes de calcular: $\dfrac{1}{2}+\dfrac{1}{3}$ debe ser un poco menos que $1$; si te da otra cosa, revisa.",
)

B["7B-NUM-FRAC-08"] = dict(
    objetivo="Multiplicar fracciones e interpretar la multiplicación como «fracción de una cantidad».",
    explicacion=[
        r"Para multiplicar fracciones se multiplican los numeradores entre sí y los denominadores entre sí. El "
        r"\textbf{modelo de área} lo explica: en un cuadrado unidad, un rectángulo de $\dfrac{2}{3}$ de ancho y "
        r"$\dfrac{3}{4}$ de alto cubre $2\cdot3=6$ de las $3\cdot4=12$ casillas, es decir, $\dfrac{6}{12}$.",
        r"Multiplicar por una fracción equivale a calcular \textbf{una fracción de una cantidad}: $\dfrac{3}{4}$ de "
        r"$24{.}000$ es $\dfrac{3}{4}\cdot24{.}000$. Por eso, multiplicar por una fracción propia da un resultado "
        r"\textbf{menor} que la cantidad original.",
        r"Antes de multiplicar conviene \textbf{simplificar en cruz} (un numerador con un denominador), para trabajar con "
        r"números más pequeños.",
    ],
    definiciones=[dict(titulo="Multiplicación", contenido=r"\dfrac{a}{b}\cdot\dfrac{c}{d}=\dfrac{a\cdot c}{b\cdot d}")],
    pasos=[
        r"Transforma números mixtos y enteros en fracciones.",
        r"Simplifica cualquier numerador con cualquier denominador que tengan divisores comunes.",
        r"Multiplica numeradores y denominadores, y simplifica si aún se puede.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\dfrac{12}{10}\cdot\dfrac{15}{20}$ simplificando antes.",
             pasos=[r"$12$ con $20$ (por $4$): $\dfrac{3}{10}\cdot\dfrac{15}{5}$.",
                    r"$15$ con $10$ (por $5$): $\dfrac{3}{2}\cdot\dfrac{3}{5}$.",
                    r"$\dfrac{3\cdot3}{2\cdot5}=\dfrac{9}{10}$."],
             resultado=r"\ro{$\dfrac{9}{10}$}"),
        dict(enunciado=r"Una polera cuesta $\$\,24{.}000$ y está a $\dfrac{3}{4}$ de su precio. ¿Cuánto cuesta?",
             pasos=[r"$\dfrac{3}{4}$ de $24{.}000$: primero $24{.}000:4=6{.}000$ (un cuarto).",
                    r"Tres cuartos: $3\cdot6{.}000=18{.}000$."],
             resultado=r"cuesta \ro{$\$\,18{.}000$}"),
        dict(enunciado=r"Calcula $1\dfrac{1}{2}\cdot2\dfrac{2}{3}$.",
             pasos=[r"$1\dfrac{1}{2}=\dfrac{3}{2}$ y $2\dfrac{2}{3}=\dfrac{8}{3}$.",
                    r"Simplificando $3$ con $3$ y $8$ con $2$: $\dfrac{1}{1}\cdot\dfrac{4}{1}=4$."],
             resultado=r"\ro{$4$}"),
    ],
    error_frecuente=r"Multiplicar números mixtos parte por parte: $1\dfrac{1}{2}\cdot2\dfrac{2}{3}\neq2\dfrac{2}{6}$. Hay "
                    r"que transformarlos en fracciones impropias antes de multiplicar.",
    consejo=r"La palabra «de» en «$\dfrac{3}{4}$ de $\$\,24{.}000$» indica multiplicación: divide por el denominador y "
            r"multiplica por el numerador.",
)

B["7B-NUM-FRAC-09"] = dict(
    objetivo="Dividir fracciones multiplicando por el inverso multiplicativo e interpretar la división.",
    explicacion=[
        r"El \textbf{inverso multiplicativo} de $\dfrac{c}{d}$ es $\dfrac{d}{c}$, porque su producto es $1$. Dividir por "
        r"una fracción es lo mismo que \textbf{multiplicar por su inverso}.",
        r"Una forma de entenderlo: $3:\dfrac{1}{4}$ pregunta \textbf{cuántos cuartos caben en $3$}. En cada entero caben "
        r"$4$ cuartos, así que en $3$ caben $3\cdot4=12$. Por eso, al dividir por una fracción menor que $1$, el resultado "
        r"es \textbf{mayor} que el dividendo.",
        r"En una cadena de divisiones se opera de izquierda a derecha; cada divisor se reemplaza por su inverso.",
    ],
    definiciones=[dict(titulo="División",
                       contenido=r"\dfrac{a}{b}:\dfrac{c}{d}=\dfrac{a}{b}\cdot\dfrac{d}{c}=\dfrac{a\cdot d}{b\cdot c}")],
    pasos=[
        r"Conserva la primera fracción.",
        r"Cambia la división por multiplicación e invierte la segunda fracción.",
        r"Simplifica en cruz y multiplica.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\dfrac{1}{3}:\dfrac{9}{5}$.",
             pasos=[r"$\dfrac{1}{3}\cdot\dfrac{5}{9}=\dfrac{1\cdot5}{3\cdot9}$.", r"$=\dfrac{5}{27}$."],
             resultado=r"\ro{$\dfrac{5}{27}$}"),
        dict(enunciado=r"Calcula $\dfrac{15}{8}:\dfrac{12}{20}$.",
             pasos=[r"$\dfrac{15}{8}\cdot\dfrac{20}{12}$.",
                    r"Simplificando $15$ con $12$ (por $3$) y $20$ con $8$ (por $4$): $\dfrac{5}{2}\cdot\dfrac{5}{4}$.",
                    r"$=\dfrac{25}{8}$."],
             resultado=r"\ro{$\dfrac{25}{8}=3\dfrac{1}{8}$}"),
        dict(enunciado=r"¿Cuántas botellas de $\dfrac{3}{4}$ L se llenan con $6$ L de jugo?",
             pasos=[r"Se pregunta cuántas veces cabe $\dfrac{3}{4}$ en $6$: $6:\dfrac{3}{4}$.",
                    r"$6\cdot\dfrac{4}{3}=\dfrac{24}{3}=8$.",
                    r"Comprobación: $8\cdot\dfrac{3}{4}=6$ \checkmark"],
             resultado=r"\ro{$8$ botellas}"),
    ],
    error_frecuente=r"Invertir la primera fracción en vez de la segunda, o invertir ambas. Solo se invierte el "
                    r"\textbf{divisor}: $\dfrac{1}{3}:\dfrac{9}{5}=\dfrac{1}{3}\cdot\dfrac{5}{9}$.",
    consejo=r"Comprueba una división multiplicando: el cociente por el divisor debe dar el dividendo.",
)

B["7B-NUM-FRAC-10"] = dict(
    objetivo="Transformar fracciones en decimales finitos y decimales finitos en fracciones.",
    explicacion=[
        r"Toda fracción es una división: $\dfrac{a}{b}=a:b$. Al dividir, si en algún momento el resto es $0$, se obtiene "
        r"un \textbf{decimal finito}.",
        r"Una fracción irreductible da un decimal finito si su denominador solo tiene factores $2$ y $5$; en ese caso "
        r"también se puede amplificar hasta un denominador $10$, $100$, $1{.}000$, … Por ejemplo, "
        r"$\dfrac{7}{20}=\dfrac{35}{100}=0{,}35$.",
        r"Al revés, un decimal finito se escribe como fracción con denominador $10$, $100$, $1{.}000$, … según la "
        r"cantidad de cifras decimales, y luego se simplifica.",
    ],
    definiciones=[dict(titulo="Conversiones",
                       contenido=r"\dfrac{7}{20}=\dfrac{35}{100}=0{,}35\qquad\qquad2{,}13=\dfrac{213}{100}")],
    pasos=[
        r"De fracción a decimal: divide el numerador por el denominador (o amplifica a $10$, $100$, …).",
        r"De decimal a fracción: escribe el número sin coma en el numerador y en el denominador un $1$ seguido de tantos "
        r"ceros como cifras decimales.",
        r"Simplifica la fracción obtenida.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe $\dfrac{3}{8}$ como decimal.",
             pasos=[r"$3:8$: $30:8=3$ resto $6$; $60:8=7$ resto $4$; $40:8=5$ resto $0$.",
                    r"La división termina: $0{,}375$."],
             resultado=r"$\dfrac{3}{8}=\ro{0{,}375}$"),
        dict(enunciado=r"Escribe $1{,}45$ como fracción irreductible.",
             pasos=[r"Dos cifras decimales: $1{,}45=\dfrac{145}{100}$.",
                    r"Simplificando por $5$: $\dfrac{29}{20}$."],
             resultado=r"$1{,}45=\ro{\dfrac{29}{20}}$"),
        dict(enunciado=r"Compara $\dfrac{3}{5}$ con $0{,}65$.",
             pasos=[r"$\dfrac{3}{5}=\dfrac{6}{10}=0{,}6=0{,}60$.", r"$0{,}60<0{,}65$."],
             resultado=r"\ro{$\dfrac{3}{5}<0{,}65$}"),
    ],
    error_frecuente=r"Escribir $\dfrac{3}{8}=0{,}38$ o $\dfrac{1}{4}=1{,}4$ juntando numerador y denominador. La fracción "
                    r"es una división: $1:4=0{,}25$.",
    consejo=r"Memoriza algunas equivalencias útiles: $\dfrac{1}{2}=0{,}5$, $\dfrac{1}{4}=0{,}25$, $\dfrac{3}{4}=0{,}75$, "
            r"$\dfrac{1}{5}=0{,}2$, $\dfrac{1}{8}=0{,}125$.",
)

B["7B-NUM-FRAC-11"] = dict(
    objetivo="Sumar, restar, multiplicar y dividir números decimales justificando la posición de la coma.",
    explicacion=[
        r"Para \textbf{sumar o restar} decimales se alinean las comas, para que se sumen décimas con décimas, centésimas con "
        r"centésimas, etc. Si un número tiene menos decimales, se completa con ceros: $1{,}8=1{,}80$.",
        r"Para \textbf{multiplicar} se opera como si no hubiera comas y el resultado lleva tantas cifras decimales como la "
        r"suma de las cifras decimales de los factores. Por ejemplo, $0{,}3\cdot0{,}2$ son $3$ décimas por $2$ décimas, "
        r"$6$ centésimas: $0{,}06$.",
        r"Para \textbf{dividir} se amplifican dividendo y divisor por $10$, $100$, … hasta que el divisor sea entero; el "
        r"cociente no cambia, igual que al amplificar una fracción.",
    ],
    pasos=[
        r"Suma y resta: alinea las comas, completa con ceros y opera.",
        r"Multiplicación: multiplica sin comas y ubica la coma contando las cifras decimales de los factores.",
        r"División: corre la coma de ambos números a la derecha las mismas posiciones hasta que el divisor sea entero.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $2{,}25+1{,}8$.",
             pasos=[r"Se completa: $1{,}8=1{,}80$.", r"$2{,}25+1{,}80=4{,}05$ (las comas alineadas)."],
             resultado=r"\ro{$4{,}05$}"),
        dict(enunciado=r"Calcula $2{,}4\cdot0{,}15$.",
             pasos=[r"Sin comas: $24\cdot15=360$.",
                    r"Cifras decimales: $1+2=3$. Se cuentan $3$ desde la derecha: $0{,}360$."],
             resultado=r"\ro{$0{,}36$}"),
        dict(enunciado=r"Calcula $3{,}6:0{,}12$.",
             pasos=[r"El divisor tiene $2$ decimales: se multiplican ambos por $100$.",
                    r"$360:12=30$."],
             resultado=r"\ro{$30$}"),
    ],
    error_frecuente=r"Alinear los números por la derecha en una suma: $2{,}25+1{,}8$ no es $2{,}43$. Lo que se alinea es "
                    r"la coma, no la última cifra.",
    consejo=r"Estima antes: $2{,}4\cdot0{,}15$ es algo menos que $2{,}4\cdot\dfrac{1}{6}=0{,}4$; un resultado como "
            r"$3{,}6$ o $36$ sería absurdo.",
)

B["7B-NUM-FRAC-12"] = dict(
    objetivo="Resolver operaciones combinadas con fracciones y decimales respetando la prioridad de las operaciones.",
    explicacion=[
        r"Cuando hay varias operaciones se respeta la \textbf{prioridad}: \textbf{1)} paréntesis, \textbf{2)} "
        r"multiplicaciones y divisiones de izquierda a derecha, \textbf{3)} adiciones y sustracciones de izquierda a derecha.",
        r"Las mismas reglas valen para números naturales, enteros, fracciones y decimales. Si en un ejercicio aparecen "
        r"fracciones y decimales juntos, conviene transformar todo a fracciones (o todo a decimales si las fracciones "
        r"tienen decimal finito).",
        r"Es útil escribir cada paso en una línea nueva, resolviendo una sola operación prioritaria a la vez.",
    ],
    pasos=[
        r"Resuelve lo que está dentro de los paréntesis.",
        r"Resuelve multiplicaciones y divisiones de izquierda a derecha.",
        r"Resuelve sumas y restas de izquierda a derecha y simplifica el resultado.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\dfrac{1}{2}+\dfrac{1}{3}\cdot\dfrac{3}{4}$.",
             pasos=[r"Primero la multiplicación: $\dfrac{1}{3}\cdot\dfrac{3}{4}=\dfrac{1}{4}$.",
                    r"Luego la suma: $\dfrac{1}{2}+\dfrac{1}{4}=\dfrac{2}{4}+\dfrac{1}{4}=\dfrac{3}{4}$."],
             resultado=r"\ro{$\dfrac{3}{4}$}"),
        dict(enunciado=r"Calcula $\dfrac{3}{4}:\left(\dfrac{1}{2}+\dfrac{1}{4}\right)$.",
             pasos=[r"Paréntesis: $\dfrac{1}{2}+\dfrac{1}{4}=\dfrac{3}{4}$.",
                    r"División: $\dfrac{3}{4}:\dfrac{3}{4}=1$."],
             resultado=r"\ro{$1$}"),
        dict(enunciado=r"Calcula $0{,}5\cdot\dfrac{2}{3}-\dfrac{1}{6}$.",
             pasos=[r"$0{,}5=\dfrac{1}{2}$: la multiplicación da $\dfrac{1}{2}\cdot\dfrac{2}{3}=\dfrac{1}{3}$.",
                    r"Resta: $\dfrac{1}{3}-\dfrac{1}{6}=\dfrac{2}{6}-\dfrac{1}{6}=\dfrac{1}{6}$."],
             resultado=r"\ro{$\dfrac{1}{6}$}"),
    ],
    error_frecuente=r"Operar de izquierda a derecha sin respetar la prioridad: en $\dfrac{1}{2}+\dfrac{1}{3}\cdot\dfrac{3}{4}$, "
                    r"sumar primero da $\dfrac{5}{6}\cdot\dfrac{3}{4}=\dfrac{5}{8}$, que es incorrecto.",
    consejo=r"Subraya la operación que corresponde resolver en cada paso antes de calcularla.",
)

B["7B-NUM-FRAC-13"] = dict(
    objetivo="Resolver problemas con fracciones y decimales distinguiendo «fracción del total» y «fracción de lo que queda».",
    explicacion=[
        r"Para resolver un problema conviene seguir cuatro pasos: \textbf{1)} identificar qué se pregunta, \textbf{2)} "
        r"identificar los datos útiles, \textbf{3)} pensar una estrategia y llevarla a cabo, y \textbf{4)} comprobar la "
        r"solución en el contexto.",
        r"En los problemas con fracciones es clave preguntarse \textbf{de qué cantidad} es cada fracción. «Gastó "
        r"$\dfrac{3}{4}$ de lo que le quedaba» no es lo mismo que «gastó $\dfrac{3}{4}$ del total»: la primera se "
        r"calcula sobre el resto, no sobre la cantidad inicial.",
    ],
    pasos=[
        r"Identifica la cantidad inicial y de qué cantidad es cada fracción.",
        r"Calcula cada parte en orden, actualizando lo que queda.",
        r"Responde exactamente lo que se pregunta.",
        r"Comprueba que las partes y lo que queda suman la cantidad inicial.",
    ],
    ejemplos=[
        dict(enunciado=r"Renata tiene $\$\,30{.}000$. El jueves gastó $\dfrac{2}{5}$ y el sábado $\dfrac{3}{4}$ de lo que le "
                       r"quedaba. ¿Cuánto dinero le queda?",
             pasos=[r"Jueves: $\dfrac{2}{5}$ de $30{.}000=12{.}000$. Le quedan $18{.}000$.",
                    r"Sábado: $\dfrac{3}{4}$ de lo que quedaba, $\dfrac{3}{4}\cdot18{.}000=13{.}500$.",
                    r"Queda $18{.}000-13{.}500=4{.}500$.",
                    r"Comprobación: $12{.}000+13{.}500+4{.}500=30{.}000$ \checkmark"],
             resultado=r"le quedan \ro{$\$\,4{.}500$}"),
        dict(enunciado=r"Un estanque de $120$ L está lleno hasta sus $\dfrac{3}{4}$. Se usan $\dfrac{2}{5}$ de lo que "
                       r"contiene. ¿Cuántos litros quedan?",
             pasos=[r"Contiene $\dfrac{3}{4}\cdot120=90$ L.",
                    r"Se usan $\dfrac{2}{5}\cdot90=36$ L (fracción de lo que contiene, no de la capacidad).",
                    r"Quedan $90-36=54$ L."],
             resultado=r"quedan \ro{$54$ L}"),
        dict(enunciado=r"Un trozo de cinta de $2{,}4$ m se corta en trozos de $0{,}3$ m. ¿Cuántos trozos se obtienen?",
             pasos=[r"Se pregunta cuántas veces cabe $0{,}3$ en $2{,}4$: $2{,}4:0{,}3$.",
                    r"Multiplicando ambos por $10$: $24:3=8$.",
                    r"Comprobación: $8\cdot0{,}3=2{,}4$ \checkmark"],
             resultado=r"\ro{$8$ trozos}"),
    ],
    error_frecuente=r"Calcular todas las fracciones sobre la cantidad inicial. En el problema de Renata, $\dfrac{3}{4}$ de "
                    r"$30{.}000$ son $22{.}500$, y sumado a los $12{.}000$ del jueves supera lo que tenía.",
    consejo=r"Haz un esquema (una barra dividida) que muestre de qué cantidad se toma cada fracción.",
)
