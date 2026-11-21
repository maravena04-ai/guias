"""Teoría ampliada 7B-GEO-ANG (Ángulos)."""

CONTENIDO = "7B-GEO-ANG"
CARPETA = "contenido/geometria/7B/ang"

B = {}

B["7B-GEO-ANG-01"] = dict(
    objetivo="Distinguir rectas, rayos y segmentos, y reconocer rectas paralelas, secantes y perpendiculares.",
    explicacion=[
        r"En geometría, el \textbf{punto}, la \textbf{recta} y el \textbf{plano} se aceptan sin definir. Una recta "
        r"$\overleftrightarrow{AB}$ se extiende sin fin en ambos sentidos.",
        r"Un \textbf{rayo} $\overrightarrow{OA}$ es la parte de una recta que comienza en un punto $O$, llamado "
        r"\textbf{origen}, y continúa sin fin en el sentido de $A$. Un \textbf{segmento} $\overline{AB}$ es la parte de "
        r"una recta comprendida entre dos puntos, sus \textbf{extremos}; por eso es el único de los tres que se puede medir.",
        r"Dos rectas de un plano pueden ser \textbf{paralelas} ($L_1\parallel L_2$, nunca se cortan) o \textbf{secantes} "
        r"(se cortan en un punto). Si las secantes forman ángulos rectos, son \textbf{perpendiculares} ($L_1\perp L_2$).",
    ],
    definiciones=[dict(titulo="Notación",
                       contenido=r"\overleftrightarrow{AB}:\ \text{recta}\qquad\overrightarrow{AB}:\ \text{rayo de origen }A"
                                 r"\qquad\overline{AB}:\ \text{segmento}")],
    pasos=[
        r"Mira si el objeto tiene extremos: dos (segmento), uno (rayo) o ninguno (recta).",
        r"En un rayo, la primera letra es siempre el origen.",
        r"Para dos rectas, decide si se cortan (secantes) y si forman ángulos rectos (perpendiculares).",
    ],
    ejemplos=[
        dict(enunciado=r"Sobre una recta están, en ese orden, los puntos $A$, $B$ y $C$. ¿Son iguales "
                       r"$\overrightarrow{AB}$ y $\overrightarrow{AC}$?",
             pasos=[r"Ambos rayos tienen origen $A$.",
                    r"$B$ y $C$ están hacia el mismo lado de $A$, así que los dos rayos apuntan en el mismo sentido y "
                    r"contienen los mismos puntos."],
             resultado=r"\ro{sí}, son el mismo rayo"),
        dict(enunciado=r"Con los mismos puntos, ¿son iguales $\overrightarrow{BA}$ y $\overrightarrow{BC}$?",
             pasos=[r"Ambos tienen origen $B$.", r"Uno va hacia $A$ y el otro hacia $C$: sentidos contrarios."],
             resultado=r"\ro{no}: son \textbf{rayos opuestos} y juntos forman la recta"),
        dict(enunciado=r"¿Son iguales $\overline{AB}$ y $\overline{BA}$? ¿Y $\overrightarrow{AB}$ y $\overrightarrow{BA}$?",
             pasos=[r"Un segmento solo depende de sus extremos: $\overline{AB}$ y $\overline{BA}$ son el mismo.",
                    r"En los rayos cambia el origen y el sentido: $\overrightarrow{AB}$ parte en $A$ y "
                    r"$\overrightarrow{BA}$ parte en $B$."],
             resultado=r"segmentos: \ro{sí}; rayos: \ro{no}"),
    ],
    error_frecuente=r"Pensar que $\overrightarrow{AB}$ y $\overrightarrow{BA}$ son lo mismo. En un rayo el orden de las "
                    r"letras importa: la primera indica el origen.",
    consejo=r"Dibuja siempre los puntos sobre una recta antes de responder: así ves hacia dónde apunta cada rayo.",
)

B["7B-GEO-ANG-02"] = dict(
    objetivo="Reconocer los elementos de un ángulo, nombrarlo y medirlo con el transportador.",
    explicacion=[
        r"Un \textbf{ángulo} es la figura formada por dos rayos con el mismo origen. Los rayos son sus \textbf{lados} y el "
        r"origen común es su \textbf{vértice}. Se nombra con tres letras, con el vértice al centro ($\angle AOB$), solo con "
        r"la letra del vértice ($\angle O$) o con una letra griega ($\alpha$, $\beta$, $\gamma$).",
        r"Los ángulos se miden en \textbf{grados}: una vuelta completa mide $360^\circ$. Para medir con el "
        r"\textbf{transportador} se pone su centro en el vértice y su línea de $0^\circ$ sobre uno de los lados; la medida "
        r"se lee donde pasa el otro lado, usando la escala que empieza en $0^\circ$.",
        r"La \textbf{bisectriz} de un ángulo es el rayo que lo divide en dos ángulos de igual medida.",
    ],
    definiciones=[dict(titulo="Unidad de medida", contenido=r"1\text{ vuelta}=360^\circ\qquad\tfrac12\text{ vuelta}=180^\circ"
                                                             r"\qquad\tfrac14\text{ vuelta}=90^\circ")],
    pasos=[
        r"Ubica el centro del transportador en el vértice.",
        r"Alinea la línea de $0^\circ$ con uno de los lados.",
        r"Lee la medida donde pasa el otro lado, en la escala que comienza en $0^\circ$ sobre el primer lado.",
    ],
    ejemplos=[
        dict(enunciado=r"$\overrightarrow{OC}$ es la bisectriz de $\angle AOB=70^\circ$. ¿Cuánto mide $\angle AOC$?",
             pasos=[r"La bisectriz divide el ángulo en dos partes iguales.", r"$70^\circ:2=35^\circ$."],
             resultado=r"$\angle AOC=\ro{35^\circ}$"),
        dict(enunciado=r"Un lado de un ángulo pasa por la marca de $20^\circ$ del transportador y el otro por la de "
                       r"$85^\circ$. ¿Cuánto mide el ángulo?",
             pasos=[r"El ángulo es la distancia entre ambas marcas en la misma escala.", r"$85^\circ-20^\circ=65^\circ$."],
             resultado=r"\ro{$65^\circ$}"),
        dict(enunciado=r"¿Cuántos grados recorre el minutero de un reloj en $15$ minutos?",
             pasos=[r"En $60$ minutos da una vuelta: $360^\circ$.", r"$15$ minutos son $\dfrac{1}{4}$ de vuelta: $360^\circ:4$."],
             resultado=r"\ro{$90^\circ$}"),
    ],
    error_frecuente=r"Leer la escala equivocada del transportador: un ángulo agudo no puede medir $115^\circ$. Antes de "
                    r"leer, estima si el ángulo es menor o mayor que un recto.",
    consejo=r"Al nombrar $\angle AOB$, la letra del medio siempre es el vértice; $\angle OAB$ sería otro ángulo.",
)

B["7B-GEO-ANG-03"] = dict(
    objetivo="Sumar, restar y multiplicar medidas de ángulos en el sistema sexagesimal, y convertirlas a grados decimales.",
    explicacion=[
        r"En el \textbf{sistema sexagesimal}, cada grado se divide en $60$ \textbf{minutos} ($1^\circ=60'$) y cada minuto en "
        r"$60$ \textbf{segundos} ($1'=60''$), igual que las horas del reloj.",
        r"Para \textbf{sumar} se suman grados con grados y minutos con minutos; si los minutos llegan a $60$ o más, se "
        r"canjean $60'$ por $1^\circ$. Para \textbf{restar}, si faltan minutos, se «pide prestado» $1^\circ$ y se convierte "
        r"en $60'$. Para \textbf{multiplicar} por un número, se multiplican grados y minutos por separado y luego se canjea.",
        r"Para pasar a \textbf{grados decimales}, los minutos se dividen por $60$: $30'=\left(\dfrac{30}{60}\right)^\circ=0{,}5^\circ$.",
    ],
    definiciones=[dict(titulo="Equivalencias", contenido=r"1^\circ=60'\qquad1'=60''")],
    pasos=[
        r"Opera por separado grados, minutos (y segundos).",
        r"Si los minutos (o segundos) llegan a $60$ o más, canjea $60$ por una unidad mayor.",
        r"En una resta, si no alcanza, convierte $1^\circ$ en $60'$ antes de restar.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $90^\circ-37^\circ24'$.",
             pasos=[r"$90^\circ$ no tiene minutos: se escribe $90^\circ=89^\circ60'$.",
                    r"$89^\circ60'-37^\circ24'$: grados $89-37=52$; minutos $60-24=36$."],
             resultado=r"\ro{$52^\circ36'$}"),
        dict(enunciado=r"Calcula $3\cdot(25^\circ40')$.",
             pasos=[r"$3\cdot25^\circ=75^\circ$ y $3\cdot40'=120'$.", r"$120'=2^\circ$: $75^\circ+2^\circ=77^\circ$."],
             resultado=r"\ro{$77^\circ$}"),
        dict(enunciado=r"Expresa $45^\circ30'$ en grados decimales.",
             pasos=[r"$30'=\left(\dfrac{30}{60}\right)^\circ=0{,}5^\circ$.", r"$45^\circ+0{,}5^\circ$."],
             resultado=r"\ro{$45{,}5^\circ$}"),
    ],
    error_frecuente=r"Tratar los minutos como decimales: $45^\circ30'$ no es $45{,}30^\circ$, porque un grado tiene $60$ "
                    r"minutos, no $100$. Lo correcto es $45{,}5^\circ$.",
    consejo=r"Piensa en horas y minutos: $2$ h $70$ min son $3$ h $10$ min. Con grados se canjea igual.",
)

B["7B-GEO-ANG-04"] = dict(
    objetivo="Clasificar ángulos según su medida.",
    explicacion=[
        r"Según su medida, un ángulo $\alpha$ es: \textbf{nulo} si mide $0^\circ$; \textbf{agudo} si mide más de $0^\circ$ "
        r"y menos de $90^\circ$; \textbf{recto} si mide $90^\circ$; \textbf{obtuso} si mide más de $90^\circ$ y menos de "
        r"$180^\circ$; \textbf{extendido} (o llano) si mide $180^\circ$; \textbf{cóncavo} (o reflejo) si mide más de "
        r"$180^\circ$ y menos de $360^\circ$; y \textbf{completo} si mide $360^\circ$.",
        r"Los ángulos de referencia son el recto ($90^\circ$, una esquina de una hoja) y el extendido ($180^\circ$, una "
        r"línea recta). Comparando con ellos se puede clasificar un ángulo incluso sin medirlo.",
    ],
    definiciones=[dict(titulo="Clasificación",
                       contenido=r"0^\circ<\text{agudo}<90^\circ<\text{obtuso}<180^\circ<\text{cóncavo}<360^\circ")],
    pasos=[
        r"Compara la medida con $90^\circ$.",
        r"Si es mayor, compárala con $180^\circ$.",
        r"Si es mayor que $180^\circ$, es cóncavo (salvo que mida $360^\circ$).",
    ],
    ejemplos=[
        dict(enunciado=r"Clasifica un ángulo de $95^\circ10'$.",
             pasos=[r"$95^\circ10'>90^\circ$ y $95^\circ10'<180^\circ$."],
             resultado=r"\ro{obtuso}"),
        dict(enunciado=r"Clasifica un ángulo de $305^\circ$.",
             pasos=[r"$305^\circ>180^\circ$ y $305^\circ<360^\circ$."],
             resultado=r"\ro{cóncavo}"),
        dict(enunciado=r"¿Qué tipo de ángulo forman las manecillas del reloj a las 3:00 y a las 6:00?",
             pasos=[r"Entre dos números consecutivos hay $360^\circ:12=30^\circ$.",
                    r"A las 3:00: $3\cdot30^\circ=90^\circ$. A las 6:00: $6\cdot30^\circ=180^\circ$."],
             resultado=r"3:00: \ro{recto}; 6:00: \ro{extendido}"),
    ],
    error_frecuente=r"Clasificar un ángulo por el largo de sus lados. Un ángulo dibujado con lados largos no es «más "
                    r"grande»: la medida depende solo de la abertura entre los lados.",
    consejo=r"Usa la esquina de una hoja como «medidor de ángulo recto» para clasificar rápidamente.",
)

B["7B-GEO-ANG-05"] = dict(
    objetivo="Reconocer ángulos consecutivos, adyacentes y opuestos por el vértice, y usar sus propiedades para calcular medidas.",
    explicacion=[
        r"Dos ángulos son \textbf{consecutivos} si tienen el mismo vértice y un lado en común, sin superponerse. Son "
        r"\textbf{adyacentes} si, además, sus lados no comunes forman una recta; por eso juntos forman un ángulo extendido "
        r"y \textbf{suman $180^\circ$}.",
        r"Dos ángulos son \textbf{opuestos por el vértice} si los lados de uno son las prolongaciones de los lados del "
        r"otro, como los que se forman al cruzarse dos rectas. Los ángulos opuestos por el vértice \textbf{tienen igual "
        r"medida}: cada uno es adyacente a un mismo ángulo, así que ambos son iguales a $180^\circ$ menos ese ángulo.",
        r"Cuando las medidas vienen dadas por expresiones con $x$, estas propiedades permiten plantear una ecuación.",
    ],
    definiciones=[dict(titulo="Propiedades",
                       contenido=r"\text{adyacentes: }\alpha+\beta=180^\circ\qquad\text{opuestos por el vértice: }\alpha=\alpha'")],
    pasos=[
        r"Identifica la relación entre los ángulos (adyacentes u opuestos por el vértice).",
        r"Plantea la ecuación: suma $180^\circ$ o medidas iguales.",
        r"Resuelve para $x$ y \textbf{reemplaza} para obtener cada ángulo.",
        r"Comprueba que se cumpla la propiedad.",
    ],
    ejemplos=[
        dict(enunciado=r"Dos ángulos adyacentes miden $2x+15^\circ$ y $4x-15^\circ$. ¿Cuánto mide cada uno?",
             pasos=[r"Adyacentes suman $180^\circ$: $(2x+15^\circ)+(4x-15^\circ)=180^\circ$.",
                    r"$6x=180^\circ$, así que $x=30^\circ$.",
                    r"$2\cdot30^\circ+15^\circ=75^\circ$ y $4\cdot30^\circ-15^\circ=105^\circ$.",
                    r"Comprobación: $75^\circ+105^\circ=180^\circ$ \checkmark"],
             resultado=r"\ro{$75^\circ$ y $105^\circ$}"),
        dict(enunciado=r"Dos ángulos opuestos por el vértice miden $5x-12^\circ$ y $2x+27^\circ$. ¿Cuánto mide cada uno?",
             pasos=[r"Opuestos por el vértice son iguales: $5x-12^\circ=2x+27^\circ$.",
                    r"$3x=39^\circ$, así que $x=13^\circ$.",
                    r"$5\cdot13^\circ-12^\circ=53^\circ$ y $2\cdot13^\circ+27^\circ=53^\circ$ \checkmark"],
             resultado=r"cada uno mide \ro{$53^\circ$}"),
        dict(enunciado=r"Dos rectas se cortan y uno de los ángulos mide $64^\circ$. ¿Cuánto miden los otros tres?",
             pasos=[r"El opuesto por el vértice mide lo mismo: $64^\circ$.",
                    r"Los dos adyacentes miden $180^\circ-64^\circ=116^\circ$ cada uno."],
             resultado=r"\ro{$64^\circ$, $116^\circ$ y $116^\circ$}"),
    ],
    error_frecuente=r"Responder solo el valor de $x$. La pregunta es por la medida de los ángulos: hay que reemplazar $x$ "
                    r"en cada expresión.",
    consejo=r"Al cruzarse dos rectas hay solo dos medidas distintas: los opuestos son iguales y los vecinos suman $180^\circ$.",
)

B["7B-GEO-ANG-06"] = dict(
    objetivo="Calcular complementos, suplementos y ángulos conjugados.",
    explicacion=[
        r"Dos ángulos son \textbf{complementarios} si sus medidas suman $90^\circ$, \textbf{suplementarios} si suman "
        r"$180^\circ$ y \textbf{conjugados} si suman $360^\circ$. No necesitan estar dibujados juntos: basta que sus medidas "
        r"cumplan la suma.",
        r"El \textbf{complemento} de $\alpha$ es lo que le falta para $90^\circ$: $C(\alpha)=90^\circ-\alpha$, y solo "
        r"existe si $\alpha<90^\circ$. El \textbf{suplemento} es lo que le falta para $180^\circ$: $S(\alpha)=180^\circ-\alpha$.",
        r"En expresiones como «el complemento del suplemento» se calcula de adentro hacia afuera: primero el suplemento "
        r"y luego su complemento.",
    ],
    definiciones=[dict(titulo="Complemento y suplemento",
                       contenido=r"C(\alpha)=90^\circ-\alpha\qquad S(\alpha)=180^\circ-\alpha")],
    pasos=[
        r"Identifica la suma correspondiente: $90^\circ$, $180^\circ$ o $360^\circ$.",
        r"Resta el ángulo conocido a esa suma (o plantea una ecuación si hay incógnitas).",
        r"En expresiones encadenadas, calcula de adentro hacia afuera.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el complemento del suplemento de $130^\circ$.",
             pasos=[r"Suplemento: $S(130^\circ)=180^\circ-130^\circ=50^\circ$.",
                    r"Complemento de ese resultado: $C(50^\circ)=90^\circ-50^\circ=40^\circ$."],
             resultado=r"\ro{$40^\circ$}"),
        dict(enunciado=r"Dos ángulos suplementarios están en la razón $2:7$. ¿Cuánto mide cada uno?",
             pasos=[r"Se escriben como $2k$ y $7k$: $2k+7k=180^\circ$.", r"$9k=180^\circ$, así que $k=20^\circ$.",
                    r"$2\cdot20^\circ=40^\circ$ y $7\cdot20^\circ=140^\circ$."],
             resultado=r"\ro{$40^\circ$ y $140^\circ$}"),
        dict(enunciado=r"Un ángulo mide el doble de su complemento. ¿Cuánto mide?",
             pasos=[r"Si el ángulo es $\alpha$, su complemento es $90^\circ-\alpha$.",
                    r"$\alpha=2(90^\circ-\alpha)\Rightarrow\alpha=180^\circ-2\alpha\Rightarrow3\alpha=180^\circ$.",
                    r"$\alpha=60^\circ$. Comprobación: su complemento es $30^\circ$ y $60^\circ=2\cdot30^\circ$ \checkmark"],
             resultado=r"\ro{$60^\circ$}"),
    ],
    error_frecuente=r"Confundir complemento con suplemento. El complemento completa un ángulo \textbf{recto} ($90^\circ$) "
                    r"y el suplemento completa un ángulo \textbf{extendido} ($180^\circ$).",
    consejo=r"Un ángulo obtuso no tiene complemento: si el resultado de $90^\circ-\alpha$ es negativo, revisa el planteamiento.",
)

B["7B-GEO-ANG-07"] = dict(
    objetivo="Identificar los pares de ángulos que forma una transversal con dos paralelas y usar sus propiedades.",
    explicacion=[
        r"Una \textbf{transversal} $T$ que corta a dos rectas forma ocho ángulos, cuatro en cada intersección. Se nombran "
        r"según su posición: son \textbf{correspondientes} los que ocupan la misma posición en cada intersección; "
        r"\textbf{alternos internos} los que están entre las rectas y a distinto lado de $T$; \textbf{alternos externos} "
        r"los que están fuera de las rectas y a distinto lado de $T$; y \textbf{colaterales} los que están al mismo lado de $T$.",
        r"Si las dos rectas son \textbf{paralelas}, los correspondientes, los alternos internos y los alternos externos son "
        r"\textbf{iguales}, y los colaterales (internos o externos) son \textbf{suplementarios}, es decir, suman $180^\circ$.",
        r"Esto se debe a que la transversal corta a ambas paralelas con la misma inclinación: cada intersección es una "
        r"«copia» de la otra.",
    ],
    definiciones=[dict(titulo="Con $L_1\\parallel L_2$",
                       contenido=r"\text{correspondientes y alternos: iguales}\qquad\text{colaterales: suman }180^\circ")],
    pasos=[
        r"Comprueba que las rectas sean paralelas.",
        r"Identifica el tipo de par de ángulos según su posición respecto de $T$ y de las rectas.",
        r"Plantea la igualdad (correspondientes, alternos) o la suma $180^\circ$ (colaterales) y resuelve.",
    ],
    ejemplos=[
        dict(enunciado=r"$L_1\parallel L_2$, $\angle2=3x+15^\circ$ y $\angle6=x+75^\circ$ son correspondientes. ¿Cuánto mide "
                       r"cada uno?",
             pasos=[r"Correspondientes entre paralelas son iguales: $3x+15^\circ=x+75^\circ$.",
                    r"$2x=60^\circ$, así que $x=30^\circ$.", r"$3\cdot30^\circ+15^\circ=105^\circ$."],
             resultado=r"cada uno mide \ro{$105^\circ$}"),
        dict(enunciado=r"$L_1\parallel L_2$ y dos ángulos colaterales internos miden $3x+15^\circ$ y $2x+15^\circ$. "
                       r"¿Cuánto mide cada uno?",
             pasos=[r"Colaterales suman $180^\circ$: $5x+30^\circ=180^\circ$.", r"$5x=150^\circ$, $x=30^\circ$.",
                    r"$105^\circ$ y $75^\circ$. Comprobación: $105^\circ+75^\circ=180^\circ$ \checkmark"],
             resultado=r"\ro{$105^\circ$ y $75^\circ$}"),
        dict(enunciado=r"$L_1\parallel L_2$ y un ángulo agudo formado por la transversal mide $48^\circ$. ¿Cuánto miden los "
                       r"ocho ángulos?",
             pasos=[r"En cada intersección hay dos medidas: $48^\circ$ y su suplemento $132^\circ$.",
                    r"Como las rectas son paralelas, la otra intersección repite las mismas medidas."],
             resultado=r"cuatro miden \ro{$48^\circ$} y cuatro miden \ro{$132^\circ$}"),
    ],
    error_frecuente=r"Aplicar estas igualdades cuando las rectas \textbf{no} son paralelas. Sin paralelismo, los ángulos "
                    r"correspondientes en general son distintos.",
    consejo=r"Con paralelas solo hay dos medidas posibles: los ángulos agudos son todos iguales entre sí, y los obtusos también.",
)

B["7B-GEO-ANG-08"] = dict(
    objetivo="Calcular la suma de ángulos interiores y exteriores de un polígono y el número de diagonales.",
    explicacion=[
        r"En cada vértice de un polígono, el \textbf{ángulo interior} lo forman dos lados y el \textbf{ángulo exterior}, un "
        r"lado y la prolongación del otro; por eso interior y exterior son adyacentes y suman $180^\circ$.",
        r"Desde un vértice, las diagonales dividen un polígono de $n$ lados en $n-2$ triángulos. Como los ángulos de cada "
        r"triángulo suman $180^\circ$, los ángulos interiores del polígono suman $S_i=180^\circ(n-2)$.",
        r"La suma de los ángulos exteriores (uno por vértice) es siempre $360^\circ$, sin importar cuántos lados tenga: es "
        r"como dar una vuelta completa al recorrer el borde. En un polígono \textbf{regular}, cada ángulo exterior mide "
        r"$\dfrac{360^\circ}{n}$.",
    ],
    definiciones=[dict(titulo="Fórmulas",
                       contenido=r"S_i=180^\circ(n-2)\qquad S_e=360^\circ\qquad\text{diagonales: }\dfrac{n(n-3)}{2}")],
    pasos=[
        r"Identifica el número de lados $n$.",
        r"Aplica la fórmula correspondiente.",
        r"En un polígono regular, divide la suma por $n$ para obtener cada ángulo.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula la suma de los ángulos interiores de un heptágono.",
             pasos=[r"Heptágono: $n=7$; se divide en $7-2=5$ triángulos.", r"$S_i=180^\circ\cdot5=900^\circ$."],
             resultado=r"\ro{$900^\circ$}"),
        dict(enunciado=r"El ángulo exterior de un polígono regular mide $24^\circ$. ¿Cuántos lados tiene?",
             pasos=[r"Los exteriores suman $360^\circ$ y son todos iguales.", r"$n=\dfrac{360^\circ}{24^\circ}=15$."],
             resultado=r"\ro{$15$ lados}"),
        dict(enunciado=r"¿Cuánto mide cada ángulo interior de un hexágono regular y cuántas diagonales tiene?",
             pasos=[r"$S_i=180^\circ\cdot(6-2)=720^\circ$; cada ángulo: $720^\circ:6=120^\circ$.",
                    r"Diagonales: $\dfrac{6\cdot(6-3)}{2}=\dfrac{18}{2}=9$."],
             resultado=r"\ro{$120^\circ$} cada ángulo y \ro{$9$ diagonales}"),
    ],
    error_frecuente=r"Usar $180^\circ\cdot n$ para la suma de los ángulos interiores. Un cuadrilátero se divide en "
                    r"$2$ triángulos, no en $4$: sus ángulos suman $360^\circ$, no $720^\circ$.",
    consejo=r"Comprueba con el cuadrado: $n=4$ da $S_i=360^\circ$ y cada ángulo $90^\circ$; si tu fórmula no da eso, revisa.",
)

B["7B-GEO-ANG-09"] = dict(
    objetivo="Resolver problemas que integran las relaciones entre ángulos.",
    explicacion=[
        r"Para resolver un problema con ángulos: \textbf{1)} identifica la relación entre los ángulos (¿suman $90^\circ$, "
        r"$180^\circ$ o $360^\circ$, o son iguales?); \textbf{2)} plantea la ecuación y resuélvela; \textbf{3)} calcula cada "
        r"ángulo, no basta con $x$; y \textbf{4)} comprueba que las medidas cumplan la relación.",
        r"Muchas situaciones cotidianas involucran ángulos: las manecillas de un reloj, una escalera apoyada en la pared, "
        r"las calles que se cruzan. El primer paso siempre es hacer un dibujo y marcar los ángulos conocidos.",
    ],
    definiciones=[dict(titulo="Sumas clave",
                       contenido=r"\text{complementarios: }90^\circ\qquad\text{suplementarios: }180^\circ\qquad"
                                 r"\text{alrededor de un punto: }360^\circ")],
    pasos=[
        r"Haz un dibujo y marca los ángulos conocidos y desconocidos.",
        r"Identifica la relación que los une.",
        r"Plantea y resuelve la ecuación; calcula cada ángulo.",
        r"Comprueba y responde con una oración.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Qué ángulo forman las manecillas de un reloj a las 4:00?",
             pasos=[r"La esfera tiene $12$ divisiones: cada una mide $360^\circ:12=30^\circ$.",
                    r"A las 4:00 hay $4$ divisiones entre las manecillas: $4\cdot30^\circ$."],
             resultado=r"\ro{$120^\circ$}"),
        dict(enunciado=r"Una escalera forma un ángulo de $68^\circ$ con el suelo. ¿Qué ángulo forma con la pared vertical?",
             pasos=[r"Suelo y pared forman un ángulo recto: la escalera, el suelo y la pared forman un triángulo rectángulo.",
                    r"Los otros dos ángulos son complementarios: $90^\circ-68^\circ=22^\circ$."],
             resultado=r"\ro{$22^\circ$}"),
        dict(enunciado=r"Alrededor de un punto hay tres ángulos que miden $x$, $2x$ y $3x$. ¿Cuánto mide cada uno?",
             pasos=[r"Alrededor de un punto suman $360^\circ$: $6x=360^\circ$, $x=60^\circ$.",
                    r"Los ángulos son $60^\circ$, $120^\circ$ y $180^\circ$."],
             resultado=r"\ro{$60^\circ$, $120^\circ$ y $180^\circ$}"),
    ],
    error_frecuente=r"Olvidar dibujar la situación y elegir mal la relación. En la escalera, el ángulo con la pared no es "
                    r"el suplemento ($112^\circ$), sino el complemento, porque suelo y pared son perpendiculares.",
    consejo=r"Comprueba si la respuesta es razonable mirando el dibujo: un ángulo que se ve agudo no puede medir más de $90^\circ$.",
)
