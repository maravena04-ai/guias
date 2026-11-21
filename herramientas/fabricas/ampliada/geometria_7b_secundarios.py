"""Teoría ampliada 7B-GEO-SEC (Elementos secundarios del triángulo)."""

CONTENIDO = "7B-GEO-SEC"
CARPETA = "contenido/geometria/7B/sec"

B = {}

B["7B-GEO-SEC-01"] = dict(
    objetivo="Comprender punto medio, simetral, bisectriz y distancia de un punto a una recta, y usar sus propiedades.",
    explicacion=[
        r"El \textbf{punto medio} $M$ de un segmento $\overline{PQ}$ lo divide en dos partes iguales. La \textbf{distancia} "
        r"de un punto a una recta es la longitud del segmento \textbf{perpendicular} trazado desde el punto hasta la recta: "
        r"es el camino más corto.",
        r"La \textbf{simetral} de $\overline{PQ}$ es la recta perpendicular al segmento que pasa por su punto medio. Su "
        r"propiedad clave es que \textbf{todos sus puntos están a igual distancia de $P$ y de $Q$}.",
        r"La \textbf{bisectriz} de un ángulo es el rayo que lo divide en dos ángulos iguales. Su propiedad clave es que "
        r"\textbf{todos sus puntos están a igual distancia de los dos lados} del ángulo.",
    ],
    definiciones=[dict(titulo="Propiedades",
                       contenido=r"\overline{PM}=\overline{MQ}=\dfrac{\overline{PQ}}{2}\qquad X\in\text{simetral}"
                                 r"\Leftrightarrow\overline{XP}=\overline{XQ}")],
    pasos=[
        r"Identifica el elemento (punto medio, simetral o bisectriz).",
        r"Escribe la igualdad que garantiza su propiedad.",
        r"Plantea la ecuación, resuélvela y calcula lo pedido.",
    ],
    ejemplos=[
        dict(enunciado=r"$M$ es el punto medio de $\overline{AB}$, con $\overline{AM}=2x+3$ y $\overline{MB}=5x-9$. ¿Cuánto "
                       r"mide $\overline{AB}$?",
             pasos=[r"Por ser punto medio: $2x+3=5x-9$.", r"$12=3x$, así que $x=4$.",
                    r"$\overline{AM}=2\cdot4+3=11$; $\overline{AB}=2\cdot11=22$."],
             resultado=r"$\overline{AB}=\ro{22}$"),
        dict(enunciado=r"$P$ está en la simetral de $\overline{AB}$ y $\overline{PA}=6$ cm. ¿Cuánto mide $\overline{PB}$?",
             pasos=[r"Todo punto de la simetral equidista de los extremos del segmento."],
             resultado=r"$\overline{PB}=\ro{6}$ cm"),
        dict(enunciado=r"Un punto $X$ está en la bisectriz de $\angle AOB$ y su distancia al lado $\overrightarrow{OA}$ es "
                       r"$4$ cm. ¿Cuál es su distancia a $\overrightarrow{OB}$?",
             pasos=[r"Los puntos de la bisectriz equidistan de ambos lados del ángulo."],
             resultado=r"\ro{$4$ cm}"),
    ],
    error_frecuente=r"Confundir simetral con bisectriz. La simetral se traza en un \textbf{segmento} (equidista de dos "
                    r"puntos) y la bisectriz en un \textbf{ángulo} (equidista de dos lados).",
    consejo=r"Para medir la distancia a una recta, usa la escuadra: el segmento debe formar ángulo recto con la recta.",
)

B["7B-GEO-SEC-02"] = dict(
    objetivo="Construir simetrales, bisectrices, perpendiculares y ángulos notables con regla y compás.",
    explicacion=[
        r"Con regla (sin medir) y compás se pueden hacer construcciones exactas. \textbf{Simetral de $\overline{PQ}$}: con "
        r"centro en $P$ y abertura mayor que la mitad del segmento se trazan arcos a ambos lados; se repite con centro en "
        r"$Q$ y la misma abertura; la recta que une los dos cortes es la simetral (y corta al segmento en su punto medio).",
        r"\textbf{Bisectriz de $\angle AOB$}: con centro en $O$ se traza un arco que corta ambos lados en dos puntos; con "
        r"centro en cada uno de esos puntos y la misma abertura se trazan dos arcos que se cortan; el rayo desde $O$ hasta "
        r"ese corte es la bisectriz.",
        r"Combinando construcciones se obtienen ángulos notables: una perpendicular da $90^\circ$; un triángulo equilátero "
        r"da $60^\circ$; y sus bisectrices dan $45^\circ$ y $30^\circ$.",
    ],
    pasos=[
        r"Decide qué construcción básica necesitas (simetral, bisectriz, perpendicular o triángulo equilátero).",
        r"Trázala con compás, manteniendo la abertura cuando el procedimiento lo indique.",
        r"Combina construcciones para obtener el ángulo pedido.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Cómo se construye un ángulo de $45^\circ$ con regla y compás?",
             pasos=[r"Se construye un ángulo recto (por ejemplo, la simetral de un segmento es perpendicular a él).",
                    r"Se traza la bisectriz del ángulo recto: $90^\circ:2=45^\circ$."],
             resultado=r"perpendicular y luego su \ro{bisectriz}"),
        dict(enunciado=r"¿Cómo se construye un ángulo de $30^\circ$?",
             pasos=[r"Se construye un triángulo equilátero: con centro en cada extremo de un segmento y abertura igual al "
                    r"segmento se trazan arcos; su corte es el tercer vértice. Sus ángulos miden $60^\circ$.",
                    r"Se traza la bisectriz de uno de sus ángulos: $60^\circ:2=30^\circ$."],
             resultado=r"triángulo equilátero y la \ro{bisectriz} de un ángulo"),
        dict(enunciado=r"¿Cómo se encuentra el punto medio de un segmento sin medirlo?",
             pasos=[r"Se construye la simetral del segmento con compás.",
                    r"La simetral corta al segmento justo en su punto medio."],
             resultado=r"con la \ro{simetral}"),
    ],
    error_frecuente=r"Cambiar la abertura del compás entre los arcos de una misma construcción. Si los arcos desde $P$ y "
                    r"desde $Q$ tienen distinto radio, la recta obtenida no es la simetral.",
    consejo=r"Usa una abertura generosa (bastante más que la mitad del segmento): los cortes quedan más claros.",
)

B["7B-GEO-SEC-03"] = dict(
    objetivo="Trazar las alturas de un triángulo, ubicar el ortocentro y usar las alturas para calcular áreas.",
    explicacion=[
        r"Una \textbf{altura} de un triángulo es el segmento perpendicular trazado desde un vértice hasta la recta que "
        r"contiene el lado opuesto. Cada triángulo tiene tres alturas: $h_a$, $h_b$ y $h_c$ (la altura $h_a$ cae sobre el "
        r"lado $a$).",
        r"Las tres alturas (o sus prolongaciones) se cortan en un punto llamado \textbf{ortocentro} $H$. Su posición depende "
        r"del tipo de triángulo: está en el \textbf{interior} si es acutángulo, en el \textbf{vértice del ángulo recto} si "
        r"es rectángulo y en el \textbf{exterior} si es obtusángulo.",
        r"Cualquier lado sirve como base para calcular el área, siempre que se use su altura correspondiente. Por eso los "
        r"tres productos $a\cdot h_a$, $b\cdot h_b$ y $c\cdot h_c$ son iguales.",
    ],
    definiciones=[dict(titulo="Área con cualquier altura",
                       contenido=r"A=\dfrac{a\cdot h_a}{2}=\dfrac{b\cdot h_b}{2}=\dfrac{c\cdot h_c}{2}")],
    pasos=[
        r"Elige un lado como base y traza la perpendicular desde el vértice opuesto.",
        r"Si la perpendicular cae fuera del lado, prolonga el lado.",
        r"Usa el par base–altura correspondiente para calcular el área o una altura desconocida.",
    ],
    ejemplos=[
        dict(enunciado=r"Un triángulo tiene $a=10$ cm y $h_a=6$ cm. Calcula su área.",
             pasos=[r"$A=\dfrac{10\cdot6}{2}=30$."],
             resultado=r"$A=\ro{30}$ cm$^2$"),
        dict(enunciado=r"En el mismo triángulo, el lado $b$ mide $8$ cm. ¿Cuánto mide $h_b$?",
             pasos=[r"El área es la misma con cualquier base: $\dfrac{8\cdot h_b}{2}=30$.", r"$8h_b=60$, $h_b=7{,}5$."],
             resultado=r"$h_b=\ro{7{,}5}$ cm"),
        dict(enunciado=r"¿Dónde está el ortocentro de un triángulo rectángulo? Justifica.",
             pasos=[r"Los catetos son perpendiculares: cada cateto es la altura sobre el otro.",
                    r"Esas dos alturas se cortan en el vértice del ángulo recto."],
             resultado=r"en el \ro{vértice del ángulo recto}"),
    ],
    error_frecuente=r"Trazar la altura hasta el punto medio del lado. La altura debe ser perpendicular al lado; solo en "
                    r"casos especiales (como el isósceles) llega al punto medio.",
    consejo=r"El lado más corto tiene la altura más larga, y viceversa, porque todos los productos lado·altura son iguales.",
)

B["7B-GEO-SEC-04"] = dict(
    objetivo="Ubicar el circuncentro como intersección de las simetrales y relacionarlo con la circunferencia circunscrita.",
    explicacion=[
        r"Las \textbf{simetrales} de los tres lados de un triángulo se cortan en un punto llamado \textbf{circuncentro} $O$.",
        r"Como cada punto de una simetral equidista de los extremos de su lado, el circuncentro está a la misma distancia de "
        r"los \textbf{tres vértices}. Por eso es el centro de la \textbf{circunferencia circunscrita}, la que pasa por los "
        r"tres vértices; su radio es $R=\overline{OA}=\overline{OB}=\overline{OC}$.",
        r"El circuncentro está en el interior si el triángulo es acutángulo, en el \textbf{punto medio de la hipotenusa} si "
        r"es rectángulo y en el exterior si es obtusángulo. En el triángulo rectángulo, entonces, $R=\dfrac{c}{2}$ ($c$: hipotenusa).",
    ],
    definiciones=[dict(titulo="Circuncentro",
                       contenido=r"R=\overline{OA}=\overline{OB}=\overline{OC}\qquad\text{rectángulo: }R=\dfrac{c}{2}")],
    pasos=[
        r"Traza dos simetrales (la tercera pasa por el mismo punto).",
        r"Su intersección es el circuncentro.",
        r"Con centro en él y radio hasta un vértice, traza la circunferencia circunscrita.",
    ],
    ejemplos=[
        dict(enunciado=r"Una antena debe quedar a igual distancia de tres pueblos que no están alineados. ¿Dónde se ubica?",
             pasos=[r"Se busca un punto que equidiste de tres puntos (los vértices del triángulo que forman).",
                    r"Eso cumple la intersección de las simetrales."],
             resultado=r"en el \ro{circuncentro}"),
        dict(enunciado=r"En un triángulo rectángulo la hipotenusa mide $13$ cm. ¿Cuál es el radio de la circunferencia "
                       r"circunscrita?",
             pasos=[r"El circuncentro es el punto medio de la hipotenusa.", r"$R=13:2=6{,}5$."],
             resultado=r"$R=\ro{6{,}5}$ cm"),
        dict(enunciado=r"$O$ es el circuncentro de $\triangle ABC$ y $\overline{OA}=2x+1$, $\overline{OB}=x+5$. ¿Cuánto mide "
                       r"el radio?",
             pasos=[r"El circuncentro equidista de los vértices: $2x+1=x+5$.", r"$x=4$; $R=2\cdot4+1=9$."],
             resultado=r"$R=\ro{9}$"),
    ],
    error_frecuente=r"Pensar que el circuncentro siempre está dentro del triángulo. En un obtusángulo queda fuera.",
    consejo=r"Recuerda «\textbf{circun}centro: centro de la \textbf{circun}ferencia que rodea el triángulo».",
)

B["7B-GEO-SEC-05"] = dict(
    objetivo="Ubicar el incentro como intersección de las bisectrices y relacionarlo con la circunferencia inscrita.",
    explicacion=[
        r"Las \textbf{bisectrices} de los tres ángulos de un triángulo se cortan en un punto llamado \textbf{incentro} $I$, "
        r"que siempre está en el interior del triángulo.",
        r"Como cada punto de una bisectriz equidista de los lados del ángulo, el incentro está a la misma distancia de los "
        r"\textbf{tres lados}. Por eso es el centro de la \textbf{circunferencia inscrita}, la mayor circunferencia que cabe "
        r"dentro del triángulo y que toca sus tres lados. Su radio se calcula con $r=\dfrac{A}{s}$, donde $s$ es el "
        r"semiperímetro.",
        r"Además, el ángulo que forman dos bisectrices en el incentro cumple $\angle AIB=90^\circ+\dfrac{\gamma}{2}$, y la "
        r"bisectriz de un ángulo divide al lado opuesto en la razón de los lados adyacentes.",
    ],
    definiciones=[dict(titulo="Incentro",
                       contenido=r"\angle AIB=90^\circ+\dfrac{\gamma}{2}\qquad r=\dfrac{A}{s}\qquad"
                                 r"\dfrac{\overline{AF}}{\overline{FB}}=\dfrac{b}{a}")],
    pasos=[
        r"Traza dos bisectrices; su intersección es el incentro.",
        r"Traza la perpendicular del incentro a un lado: es el radio de la circunferencia inscrita.",
        r"Usa las fórmulas para calcular ángulos o el radio.",
    ],
    ejemplos=[
        dict(enunciado=r"En $\triangle ABC$, $\alpha=70^\circ$ y $\beta=50^\circ$. ¿Cuánto mide $\angle AIB$?",
             pasos=[r"$\gamma=180^\circ-70^\circ-50^\circ=60^\circ$.",
                    r"En $\triangle AIB$: $\angle IAB=35^\circ$ y $\angle IBA=25^\circ$ (mitades).",
                    r"$\angle AIB=180^\circ-35^\circ-25^\circ=120^\circ$ (coincide con $90^\circ+30^\circ$)."],
             resultado=r"$\angle AIB=\ro{120^\circ}$"),
        dict(enunciado=r"Un triángulo de lados $13$, $14$ y $15$ cm tiene área $84$ cm$^2$. Calcula el radio de su "
                       r"circunferencia inscrita.",
             pasos=[r"Semiperímetro: $s=\dfrac{13+14+15}{2}=21$.", r"$r=\dfrac{84}{21}=4$."],
             resultado=r"$r=\ro{4}$ cm"),
        dict(enunciado=r"Se quiere construir la fuente circular más grande posible dentro de un parque triangular. ¿Dónde "
                       r"va su centro?",
             pasos=[r"La mayor circunferencia dentro del triángulo es la inscrita.", r"Su centro es el incentro."],
             resultado=r"en el \ro{incentro}"),
    ],
    error_frecuente=r"Confundir incentro con circuncentro: el incentro equidista de los \textbf{lados} (circunferencia "
                    r"adentro) y el circuncentro de los \textbf{vértices} (circunferencia afuera).",
    consejo=r"Recuerda «\textbf{in}centro: centro de la circunferencia \textbf{in}scrita, que queda en el \textbf{in}terior».",
)

B["7B-GEO-SEC-06"] = dict(
    objetivo="Trazar transversales de gravedad, ubicar el baricentro y usar la razón $2:1$.",
    explicacion=[
        r"Una \textbf{transversal de gravedad} une un vértice con el punto medio del lado opuesto. Cada triángulo tiene "
        r"tres: $t_a$, $t_b$ y $t_c$.",
        r"Las tres se cortan en el \textbf{baricentro} $G$, que es el \textbf{punto de equilibrio} del triángulo: si se "
        r"recorta en cartón, se sostiene sobre la punta de un lápiz en ese punto.",
        r"El baricentro divide cada transversal en la razón $2:1$ desde el vértice: la parte que va del vértice a $G$ mide "
        r"el doble que la que va de $G$ al punto medio. Además, cada transversal divide al triángulo en dos triángulos de "
        r"igual área. En coordenadas, $G$ es el promedio de los vértices.",
    ],
    definiciones=[dict(titulo="Baricentro",
                       contenido=r"\overline{AG}=\dfrac23t_a\qquad\overline{GM_a}=\dfrac13t_a\qquad"
                                 r"\ G=\left(\dfrac{x_1+x_2+x_3}{3},\dfrac{y_1+y_2+y_3}{3}\right)")],
    pasos=[
        r"Ubica el punto medio de cada lado y únelo con el vértice opuesto.",
        r"El punto de corte es el baricentro.",
        r"Usa la razón $2:1$ (dos tercios desde el vértice) para calcular longitudes.",
    ],
    ejemplos=[
        dict(enunciado=r"En $\triangle ABC$, $G$ es el baricentro y $\overline{GM_b}=5$ cm. ¿Cuánto miden $\overline{BG}$ y $t_b$?",
             pasos=[r"$\overline{BG}$ es el doble de $\overline{GM_b}$: $2\cdot5=10$ cm.",
                    r"$t_b=\overline{BG}+\overline{GM_b}=10+5=15$ cm."],
             resultado=r"$\overline{BG}=\ro{10}$ cm y $t_b=\ro{15}$ cm"),
        dict(enunciado=r"Calcula el baricentro del triángulo de vértices $A(0,0)$, $B(6,0)$ y $C(3,6)$.",
             pasos=[r"$x_G=\dfrac{0+6+3}{3}=3$.", r"$y_G=\dfrac{0+0+6}{3}=2$."],
             resultado=r"$G=\ro{(3,2)}$"),
        dict(enunciado=r"Un triángulo tiene área $40$ cm$^2$. ¿Qué área tiene cada parte en que lo divide una transversal "
                       r"de gravedad?",
             pasos=[r"La transversal llega al punto medio: los dos triángulos tienen bases iguales y la misma altura.",
                    r"Por eso tienen igual área: $40:2=20$."],
             resultado=r"\ro{$20$ cm$^2$} cada una"),
    ],
    error_frecuente=r"Pensar que el baricentro divide la transversal por la mitad. Lo divide en razón $2:1$: el tramo "
                    r"largo está siempre del lado del vértice.",
    consejo=r"Para recordarlo: «del vértice al baricentro hay dos tercios del camino».",
)

B["7B-GEO-SEC-07"] = dict(
    objetivo="Reconocer las medianas (segmentos medios) del triángulo y usar sus propiedades.",
    explicacion=[
        r"Una \textbf{mediana} o \textbf{segmento medio} de un triángulo une los puntos medios de dos lados.",
        r"Toda mediana es \textbf{paralela al tercer lado} y mide \textbf{la mitad} de él. Por ejemplo, el segmento que une "
        r"los puntos medios de $\overline{BC}$ y $\overline{CA}$ es paralelo a $\overline{AB}$ y mide $\dfrac{c}{2}$.",
        r"Las tres medianas forman el \textbf{triángulo medial}, que divide al triángulo original en \textbf{cuatro "
        r"triángulos congruentes}. Por eso el triángulo medial tiene la mitad del perímetro y la cuarta parte del área.",
    ],
    definiciones=[dict(titulo="Mediana", contenido=r"\overline{M_aM_b}\parallel\overline{AB}\qquad\overline{M_aM_b}=\dfrac{c}{2}")],
    pasos=[
        r"Identifica qué lado es paralelo a la mediana (el que no toca).",
        r"La mediana mide la mitad de ese lado.",
        r"Para el triángulo medial: perímetro a la mitad y área a la cuarta parte.",
    ],
    ejemplos=[
        dict(enunciado=r"Un triángulo tiene lados de $8$, $12$ y $14$ cm. ¿Cuál es el perímetro de su triángulo medial?",
             pasos=[r"Cada lado del triángulo medial mide la mitad de un lado: $4$, $6$ y $7$ cm.", r"$4+6+7=17$."],
             resultado=r"\ro{$17$ cm}"),
        dict(enunciado=r"Un triángulo tiene área $48$ cm$^2$. ¿Qué área tiene su triángulo medial?",
             pasos=[r"El triángulo queda dividido en $4$ triángulos congruentes.", r"$48:4=12$."],
             resultado=r"\ro{$12$ cm$^2$}"),
        dict(enunciado=r"La mediana paralela a $\overline{AB}$ mide $2x+1$ y $\overline{AB}=10x-6$. ¿Cuánto mide $\overline{AB}$?",
             pasos=[r"La mediana es la mitad del lado: $2(2x+1)=10x-6$.", r"$4x+2=10x-6\Rightarrow8=6x\Rightarrow x=\dfrac{4}{3}$.",
                    r"$\overline{AB}=10\cdot\dfrac{4}{3}-6=\dfrac{40}{3}-\dfrac{18}{3}=\dfrac{22}{3}$."],
             resultado=r"$\overline{AB}=\ro{\dfrac{22}{3}}$"),
    ],
    error_frecuente=r"Confundir la mediana (une dos puntos medios) con la transversal de gravedad (une un vértice con un "
                    r"punto medio).",
    consejo=r"Si las áreas te confunden, dibuja el triángulo medial: verás los $4$ triángulos iguales.",
)

B["7B-GEO-SEC-08"] = dict(
    objetivo="Reconocer cuándo coinciden los elementos secundarios y aplicar la recta de Euler.",
    explicacion=[
        r"En un triángulo \textbf{isósceles}, la altura, la bisectriz, la simetral y la transversal de gravedad trazadas "
        r"hacia la base \textbf{coinciden}: es un único segmento que divide al triángulo en dos mitades simétricas. Por eso, "
        r"por ejemplo, la altura divide al ángulo del vértice en dos ángulos iguales.",
        r"En un triángulo \textbf{equilátero}, coinciden todos esos elementos para cualquier lado, y por eso los cuatro "
        r"puntos notables (ortocentro, baricentro, circuncentro e incentro) son el mismo punto.",
        r"En todo triángulo no equilátero, el ortocentro $H$, el baricentro $G$ y el circuncentro $O$ están alineados sobre "
        r"la \textbf{recta de Euler}, y $G$ está entre ellos con $\overline{HG}=2\cdot\overline{GO}$.",
    ],
    definiciones=[dict(titulo="Recta de Euler", contenido=r"\overline{HG}=2\cdot\overline{GO}\qquad\overline{HO}=3\cdot\overline{GO}")],
    pasos=[
        r"Identifica el tipo de triángulo (isósceles, equilátero u otro).",
        r"En el isósceles, usa que el segmento hacia la base cumple todas las propiedades a la vez.",
        r"En la recta de Euler, usa la razón $\overline{HG}:\overline{GO}=2:1$.",
    ],
    ejemplos=[
        dict(enunciado=r"En la recta de Euler de un triángulo, $\overline{GO}=3$ cm. ¿Cuánto miden $\overline{HG}$ y $\overline{HO}$?",
             pasos=[r"$\overline{HG}=2\cdot3=6$ cm.", r"$\overline{HO}=\overline{HG}+\overline{GO}=6+3=9$ cm."],
             resultado=r"$\overline{HG}=\ro{6}$ cm y $\overline{HO}=\ro{9}$ cm"),
        dict(enunciado=r"Un triángulo isósceles tiene un ángulo de $50^\circ$ en el vértice opuesto a la base. ¿En qué "
                       r"ángulos lo divide la altura hacia la base?",
             pasos=[r"En el isósceles, la altura hacia la base también es bisectriz.", r"$50^\circ:2=25^\circ$."],
             resultado=r"\ro{$25^\circ$ y $25^\circ$}"),
        dict(enunciado=r"La base de un triángulo isósceles mide $10$ cm. ¿A qué distancia de cada extremo de la base llega "
                       r"la altura?",
             pasos=[r"La altura hacia la base también es transversal de gravedad: llega al punto medio.", r"$10:2=5$."],
             resultado=r"a \ro{$5$ cm} de cada extremo"),
    ],
    error_frecuente=r"Aplicar las coincidencias del isósceles en cualquier triángulo. En un triángulo escaleno, la "
                    r"altura, la bisectriz y la transversal desde un mismo vértice son segmentos distintos.",
    consejo=r"En la recta de Euler, $G$ siempre está entre $H$ y $O$, más cerca de $O$.",
)

B["7B-GEO-SEC-09"] = dict(
    objetivo="Elegir el elemento secundario adecuado para resolver problemas de ubicación y medida.",
    explicacion=[
        r"Cada punto notable responde a una pregunta distinta. Un punto a \textbf{igual distancia de tres puntos} se busca "
        r"con las simetrales (circuncentro). Un punto a \textbf{igual distancia de tres rectas o lados} se busca con las "
        r"bisectrices (incentro). El \textbf{punto de equilibrio} se busca con las transversales de gravedad (baricentro). "
        r"Las \textbf{distancias perpendiculares} y las áreas se calculan con las alturas.",
        r"Para resolver, primero se traduce la situación a un triángulo (casas, caminos, bordes de un parque) y luego se "
        r"identifica qué propiedad se necesita.",
    ],
    definiciones=[dict(titulo="Elegir el punto",
                       contenido=r"\text{3 puntos}\to O\qquad\text{3 lados}\to I\qquad\text{equilibrio}\to G\qquad"
                                 r"\text{alturas}\to H")],
    pasos=[
        r"Identifica qué representa el triángulo en la situación.",
        r"Decide si se busca equidistancia a puntos, a lados, equilibrio o una distancia perpendicular.",
        r"Elige el elemento correspondiente y calcula o ubica lo pedido.",
    ],
    ejemplos=[
        dict(enunciado=r"Se quiere construir un pozo a igual distancia de tres casas. ¿Dónde se ubica?",
             pasos=[r"Las casas son tres puntos (vértices).", r"El punto que equidista de los tres vértices es el circuncentro."],
             resultado=r"en el \ro{circuncentro}"),
        dict(enunciado=r"Se quiere instalar una banca a la misma distancia de los tres caminos rectos que bordean una plaza "
                       r"triangular. ¿Dónde se ubica?",
             pasos=[r"Los caminos son los tres lados.", r"El punto que equidista de los tres lados es el incentro."],
             resultado=r"en el \ro{incentro}"),
        dict(enunciado=r"Se quiere colgar una placa triangular de un solo hilo para que quede horizontal. ¿Dónde se amarra?",
             pasos=[r"Se busca el punto de equilibrio de la placa.", r"Es el baricentro, intersección de las transversales."],
             resultado=r"en el \ro{baricentro}"),
    ],
    error_frecuente=r"Elegir el incentro cuando se pide igual distancia a tres \textbf{puntos}, o el circuncentro cuando "
                    r"se pide igual distancia a tres \textbf{lados}.",
    consejo=r"Pregúntate «¿equidista de qué?»: de puntos $\to$ simetrales; de rectas $\to$ bisectrices.",
)
