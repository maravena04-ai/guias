"""Teoría ampliada 8B-GEO-PIT (Teorema de Pitágoras)."""

CONTENIDO = "8B-GEO-PIT"
CARPETA = "contenido/geometria/8B/pit"

B = {}

B["8B-GEO-PIT-01"] = dict(
    objetivo="Comprender el teorema de Pitágoras y verificarlo con áreas.",
    explicacion=[
        r"En un triángulo rectángulo, los lados que forman el ángulo recto se llaman \textbf{catetos} ($a$ y $b$) y el lado "
        r"opuesto al ángulo recto es la \textbf{hipotenusa} ($c$), que siempre es el lado más largo.",
        r"El \textbf{teorema de Pitágoras} dice que, en todo triángulo rectángulo, el cuadrado de la hipotenusa es igual a la "
        r"suma de los cuadrados de los catetos: $a^2+b^2=c^2$.",
        r"Visto con áreas: si se construye un cuadrado sobre cada lado, el área del cuadrado sobre la hipotenusa es igual a la "
        r"suma de las áreas de los cuadrados sobre los catetos. Se puede comprobar recortando y reacomodando piezas, o con "
        r"cuadrículas.",
    ],
    definiciones=[dict(titulo="Teorema de Pitágoras", contenido=r"a^2+b^2=c^2\qquad c:\ \text{hipotenusa}")],
    pasos=[
        r"Identifica la hipotenusa: el lado opuesto al ángulo recto.",
        r"Eleva al cuadrado cada lado (o calcula el área de cada cuadrado).",
        r"Verifica que la suma de los cuadrados de los catetos sea el cuadrado de la hipotenusa.",
    ],
    ejemplos=[
        dict(enunciado=r"Un triángulo rectángulo tiene catetos $3$ y $4$ e hipotenusa $5$. Verifica el teorema.",
             pasos=[r"Cuadrados de los catetos: $3^2=9$ y $4^2=16$.", r"Suma: $9+16=25$.", r"Cuadrado de la hipotenusa: $5^2=25$ \checkmark"],
             resultado=r"$9+16=25=\ro{5^2}$"),
        dict(enunciado=r"Sobre los catetos de un triángulo rectángulo se construyen cuadrados de áreas $36$ y $64$ cm$^2$. "
                       r"¿Cuál es el área del cuadrado sobre la hipotenusa y cuánto mide la hipotenusa?",
             pasos=[r"Área sobre la hipotenusa: $36+64=100$ cm$^2$.", r"Su lado es $\sqrt{100}=10$ cm."],
             resultado=r"área \ro{$100$ cm$^2$} e hipotenusa \ro{$10$ cm}"),
        dict(enunciado=r"En un triángulo rectángulo, el cuadrado sobre la hipotenusa tiene área $50$ y el de un cateto, $14$. "
                       r"¿Qué área tiene el cuadrado sobre el otro cateto?",
             pasos=[r"$50=14+x\Rightarrow x=36$."],
             resultado=r"\ro{$36$}"),
    ],
    error_frecuente=r"Sumar los lados en vez de sus cuadrados: $3+4\neq5$, pero $3^2+4^2=5^2$.",
    consejo=r"La hipotenusa está siempre frente al ángulo recto y es el lado más largo.",
)

B["8B-GEO-PIT-02"] = dict(
    objetivo="Calcular la hipotenusa conociendo los dos catetos.",
    explicacion=[
        r"Si se conocen los dos catetos, el teorema da directamente el cuadrado de la hipotenusa: $c^2=a^2+b^2$. Para "
        r"obtener $c$ se extrae la \textbf{raíz cuadrada}: $c=\sqrt{a^2+b^2}$.",
        r"Si la suma no es un cuadrado perfecto, el resultado se deja expresado como raíz (valor exacto) o se aproxima con "
        r"decimales, según lo que pida el problema.",
        r"Ojo: primero se elevan al cuadrado y se suman los catetos, y recién después se saca la raíz. "
        r"$\sqrt{a^2+b^2}$ \textbf{no} es igual a $a+b$.",
    ],
    definiciones=[dict(titulo="Hipotenusa", contenido=r"c=\sqrt{a^2+b^2}")],
    pasos=[
        r"Eleva cada cateto al cuadrado.",
        r"Suma los resultados.",
        r"Extrae la raíz cuadrada (exacta o aproximada).",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula la hipotenusa de un triángulo rectángulo de catetos $6$ y $8$ cm.",
             pasos=[r"$6^2+8^2=36+64=100$.", r"$c=\sqrt{100}=10$."],
             resultado=r"$c=\ro{10}$ cm"),
        dict(enunciado=r"Calcula la hipotenusa si los catetos miden $1$ y $2$.",
             pasos=[r"$1+4=5$, que no es cuadrado perfecto.", r"$c=\sqrt5\approx2{,}24$."],
             resultado=r"$c=\ro{\sqrt5}\approx2{,}24$"),
        dict(enunciado=r"Calcula la hipotenusa si los catetos miden $9$ y $12$ cm.",
             pasos=[r"$81+144=225$.", r"$\sqrt{225}=15$."],
             resultado=r"$c=\ro{15}$ cm"),
    ],
    error_frecuente=r"Olvidar sacar la raíz al final y responder $c=100$ en lugar de $c=10$.",
    consejo=r"La hipotenusa debe ser mayor que cada cateto, pero menor que su suma: úsalo para revisar.",
)

B["8B-GEO-PIT-03"] = dict(
    objetivo="Calcular un cateto conociendo la hipotenusa y el otro cateto.",
    explicacion=[
        r"Si se conocen la hipotenusa $c$ y un cateto $a$, se despeja el otro cateto del teorema: de $a^2+b^2=c^2$ se obtiene "
        r"$b^2=c^2-a^2$, y por lo tanto $b=\sqrt{c^2-a^2}$.",
        r"Aquí se \textbf{resta}: al cuadrado de la hipotenusa se le quita el cuadrado del cateto conocido. El resultado "
        r"siempre debe ser menor que la hipotenusa.",
    ],
    definiciones=[dict(titulo="Cateto", contenido=r"b=\sqrt{c^2-a^2}")],
    pasos=[
        r"Identifica cuál dato es la hipotenusa.",
        r"Resta: cuadrado de la hipotenusa menos cuadrado del cateto.",
        r"Extrae la raíz y verifica que el cateto sea menor que la hipotenusa.",
    ],
    ejemplos=[
        dict(enunciado=r"La hipotenusa mide $13$ cm y un cateto $5$ cm. Calcula el otro cateto.",
             pasos=[r"$13^2-5^2=169-25=144$.", r"$b=\sqrt{144}=12$."],
             resultado=r"$b=\ro{12}$ cm"),
        dict(enunciado=r"La hipotenusa mide $10$ y un cateto $6$. Calcula el otro cateto.",
             pasos=[r"$100-36=64$.", r"$b=\sqrt{64}=8$."],
             resultado=r"$b=\ro{8}$"),
        dict(enunciado=r"La hipotenusa mide $4$ y un cateto $2$. Calcula el otro cateto.",
             pasos=[r"$16-4=12$.", r"$b=\sqrt{12}=2\sqrt3\approx3{,}46$."],
             resultado=r"$b=\ro{2\sqrt3}\approx3{,}46$"),
    ],
    error_frecuente=r"Sumar los cuadrados cuando se busca un cateto: con $13$ y $5$ saldría $\sqrt{194}\approx13{,}9$, mayor "
                    r"que la hipotenusa, lo que es imposible.",
    consejo=r"¿Buscas la hipotenusa? Suma. ¿Buscas un cateto? Resta.",
)

B["8B-GEO-PIT-04"] = dict(
    objetivo="Usar el recíproco del teorema para clasificar triángulos y reconocer tríos pitagóricos.",
    explicacion=[
        r"El \textbf{recíproco} del teorema de Pitágoras permite decidir si un triángulo es rectángulo conociendo solo sus "
        r"lados. Si $c$ es el lado mayor y se cumple $a^2+b^2=c^2$, el triángulo es rectángulo.",
        r"Si no se cumple la igualdad, se compara: si $a^2+b^2>c^2$, el triángulo es \textbf{acutángulo}; si "
        r"$a^2+b^2<c^2$, es \textbf{obtusángulo} (el lado mayor es «demasiado largo» para un ángulo recto).",
        r"Un \textbf{trío pitagórico} son tres números naturales que cumplen el teorema, como $(3,4,5)$ o $(5,12,13)$. Sus "
        r"múltiplos también lo son: $(6,8,10)$, $(9,12,15)$, …",
    ],
    definiciones=[dict(titulo="Tríos pitagóricos básicos", contenido=r"(3,4,5)\quad(5,12,13)\quad(8,15,17)\quad(7,24,25)\quad(9,40,41)")],
    pasos=[
        r"Ordena los lados e identifica el mayor $c$.",
        r"Calcula $a^2+b^2$ y $c^2$.",
        r"Compara: igual (rectángulo), mayor (acutángulo) o menor (obtusángulo).",
    ],
    ejemplos=[
        dict(enunciado=r"¿Es rectángulo un triángulo de lados $9$, $40$ y $41$?",
             pasos=[r"$9^2+40^2=81+1{.}600=1{.}681$.", r"$41^2=1{.}681$: son iguales."],
             resultado=r"\ro{sí, es rectángulo}"),
        dict(enunciado=r"Clasifica según sus ángulos el triángulo de lados $7$, $8$ y $12$.",
             pasos=[r"$49+64=113$ y $12^2=144$.", r"$113<144$."],
             resultado=r"\ro{obtusángulo}"),
        dict(enunciado=r"¿Es $(15,20,25)$ un trío pitagórico?",
             pasos=[r"Es $(3,4,5)$ multiplicado por $5$.", r"Comprobación: $225+400=625=25^2$ \checkmark"],
             resultado=r"\ro{sí}"),
    ],
    error_frecuente=r"No usar el lado mayor como $c$. Con lados $7$, $8$ y $12$, la comparación debe hacerse con $12^2$.",
    consejo=r"Memoriza $(3,4,5)$ y $(5,12,13)$: aparecen muy seguido, a veces multiplicados.",
)

B["8B-GEO-PIT-05"] = dict(
    objetivo="Calcular la diagonal del cuadrado y la altura del triángulo equilátero.",
    explicacion=[
        r"La \textbf{diagonal de un cuadrado} de lado $a$ lo divide en dos triángulos rectángulos isósceles de catetos $a$. "
        r"Por Pitágoras, $d^2=a^2+a^2=2a^2$, así que $d=a\sqrt2$.",
        r"La \textbf{altura de un triángulo equilátero} de lado $a$ cae en el punto medio de la base y forma un triángulo "
        r"rectángulo de hipotenusa $a$ y cateto $\dfrac{a}{2}$. Entonces $h^2=a^2-\dfrac{a^2}{4}=\dfrac{3a^2}{4}$ y "
        r"$h=\dfrac{a\sqrt3}{2}$.",
        r"Con la altura se obtiene el área del triángulo equilátero: $A=\dfrac{a\cdot h}{2}=\dfrac{a^2\sqrt3}{4}$.",
    ],
    definiciones=[dict(titulo="Fórmulas notables", contenido=r"d=a\sqrt2\qquad h=\dfrac{a\sqrt3}{2}\qquad A_{\triangle}=\dfrac{a^2\sqrt3}{4}")],
    pasos=[
        r"Dibuja el triángulo rectángulo escondido en la figura.",
        r"Aplica Pitágoras o usa directamente la fórmula.",
        r"Deja el resultado exacto con raíz o aproxímalo si se pide.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula la altura de un triángulo equilátero de lado $6$ cm.",
             pasos=[r"Triángulo rectángulo de hipotenusa $6$ y cateto $3$.", r"$h=\sqrt{36-9}=\sqrt{27}=3\sqrt3$."],
             resultado=r"$h=\ro{3\sqrt3}\approx5{,}2$ cm"),
        dict(enunciado=r"Calcula la diagonal de un cuadrado de lado $5$ cm.",
             pasos=[r"$d=\sqrt{25+25}=\sqrt{50}=5\sqrt2$."],
             resultado=r"$d=\ro{5\sqrt2}\approx7{,}07$ cm"),
        dict(enunciado=r"La diagonal de un cuadrado mide $8\sqrt2$ cm. ¿Cuánto mide su lado y cuál es su área?",
             pasos=[r"$a\sqrt2=8\sqrt2\Rightarrow a=8$.", r"Área: $8^2=64$."],
             resultado=r"lado \ro{$8$ cm}, área \ro{$64$ cm$^2$}"),
    ],
    error_frecuente=r"Usar el lado completo como cateto al calcular la altura del equilátero: la base se divide por la mitad.",
    consejo=r"Diagonal del cuadrado: «lado por raíz de 2». Altura del equilátero: «mitad del lado por raíz de 3».",
)

B["8B-GEO-PIT-06"] = dict(
    objetivo="Aplicar el teorema de Pitágoras en figuras planas y en cuerpos geométricos.",
    explicacion=[
        r"Muchas figuras esconden triángulos rectángulos. En un \textbf{rectángulo}, la diagonal y dos lados forman uno. En "
        r"un \textbf{rombo}, las diagonales se cortan perpendicularmente en su punto medio: las semidiagonales son catetos y "
        r"el lado es la hipotenusa.",
        r"En un \textbf{trapecio isósceles}, al trazar las alturas desde la base menor se forman dos triángulos rectángulos "
        r"cuyo cateto horizontal es la mitad de la diferencia de las bases.",
        r"En un \textbf{paralelepípedo} de aristas $a$, $b$ y $c$, se aplica dos veces: primero la diagonal de la base "
        r"$\sqrt{a^2+b^2}$ y luego, con la altura, la diagonal del cuerpo $D=\sqrt{a^2+b^2+c^2}$.",
    ],
    definiciones=[dict(titulo="Diagonales", contenido=r"d_{\text{rectángulo}}=\sqrt{a^2+b^2}\qquad D_{\text{caja}}=\sqrt{a^2+b^2+c^2}")],
    pasos=[
        r"Dibuja la figura y marca el triángulo rectángulo.",
        r"Identifica qué segmentos son catetos y cuál es la hipotenusa.",
        r"Aplica Pitágoras (dos veces si es un cuerpo).",
    ],
    ejemplos=[
        dict(enunciado=r"Las diagonales de un rombo miden $12$ y $16$ cm. Calcula su lado.",
             pasos=[r"Semidiagonales: $6$ y $8$.", r"Lado $=\sqrt{36+64}=10$."],
             resultado=r"\ro{$10$ cm}"),
        dict(enunciado=r"Un trapecio isósceles tiene bases $16$ y $10$ cm y lados no paralelos de $5$ cm. Calcula su altura.",
             pasos=[r"Cateto horizontal: $\dfrac{16-10}{2}=3$.", r"$h=\sqrt{25-9}=4$."],
             resultado=r"$h=\ro{4}$ cm"),
        dict(enunciado=r"Calcula la diagonal de una caja de $3\times4\times12$ cm.",
             pasos=[r"Diagonal de la base: $\sqrt{9+16}=5$.", r"Diagonal del cuerpo: $\sqrt{25+144}=13$."],
             resultado=r"$D=\ro{13}$ cm"),
    ],
    error_frecuente=r"Usar las diagonales completas del rombo como catetos; los catetos son las mitades.",
    consejo=r"Si no ves el ángulo recto, busca alturas o diagonales perpendiculares: ahí está el triángulo.",
)

B["8B-GEO-PIT-07"] = dict(
    objetivo="Resolver problemas de contexto con el teorema de Pitágoras.",
    explicacion=[
        r"Escaleras apoyadas en muros, recorridos en direcciones perpendiculares, pantallas de televisor o rampas forman "
        r"triángulos rectángulos.",
        r"Para resolverlos: dibuja la situación, marca el ángulo recto, identifica la hipotenusa (opuesta al ángulo recto) y "
        r"decide si buscas la hipotenusa (se suma) o un cateto (se resta). Responde con unidades.",
    ],
    definiciones=[dict(titulo="Recordatorio", contenido=r"\text{hipotenusa}=\sqrt{\text{cateto}^2+\text{cateto}^2}")],
    pasos=[
        r"Dibuja y marca el ángulo recto.",
        r"Ubica los datos en los catetos o en la hipotenusa.",
        r"Aplica la fórmula adecuada y responde con unidades.",
    ],
    ejemplos=[
        dict(enunciado=r"Una escalera de $6{,}5$ m se apoya en un muro con su pie a $2{,}5$ m de la base. ¿A qué altura llega?",
             pasos=[r"La escalera es la hipotenusa; la distancia al muro, un cateto.",
                    r"$h=\sqrt{6{,}5^2-2{,}5^2}=\sqrt{42{,}25-6{,}25}=\sqrt{36}=6$."],
             resultado=r"\ro{$6$ m}"),
        dict(enunciado=r"Una persona camina $3$ km al norte y luego $4$ km al este. ¿A qué distancia en línea recta está del punto de partida?",
             pasos=[r"Norte y este son perpendiculares: los recorridos son catetos.", r"$\sqrt{9+16}=5$."],
             resultado=r"\ro{$5$ km}"),
        dict(enunciado=r"Un televisor de $40$ pulgadas (diagonal) tiene $24$ pulgadas de alto. ¿Cuánto mide de ancho?",
             pasos=[r"$\sqrt{1{.}600-576}=\sqrt{1{.}024}=32$."],
             resultado=r"\ro{$32$ pulgadas}"),
    ],
    error_frecuente=r"Tomar el largo de la escalera como cateto: la escalera une el suelo con el muro y está frente al "
                    r"ángulo recto, por lo que es la hipotenusa.",
    consejo=r"Antes de calcular, pregúntate cuál es el lado más largo: ese es la hipotenusa.",
)
