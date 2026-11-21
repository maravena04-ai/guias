"""Teoría ampliada 7B-GEO-CIRC (Circunferencia y círculo)."""

CONTENIDO = "7B-GEO-CIRC"
CARPETA = "contenido/geometria/7B/circ"

B = {}

B["7B-GEO-CIRC-01"] = dict(
    objetivo="Distinguir circunferencia y círculo, y decidir si un punto es interior, exterior o está sobre la circunferencia.",
    explicacion=[
        r"La \textbf{circunferencia} de centro $O$ y radio $r$ es el conjunto de todos los puntos del plano que están "
        r"exactamente a la distancia $r$ de $O$. Es una \textbf{línea} curva cerrada, como el borde de una moneda.",
        r"El \textbf{círculo} es la \textbf{región} formada por la circunferencia y todos los puntos de su interior, como "
        r"la superficie de la moneda. Por eso de una circunferencia se mide su \textbf{longitud} y de un círculo su "
        r"\textbf{área}.",
        r"Comparando la distancia de un punto $P$ al centro con el radio se sabe dónde está: si $\overline{OP}<r$ es "
        r"interior, si $\overline{OP}=r$ está sobre la circunferencia y si $\overline{OP}>r$ es exterior.",
    ],
    definiciones=[dict(titulo="Definiciones",
                       contenido=r"\text{circunferencia}=\{P:\ \overline{OP}=r\}\qquad\text{círculo}=\{P:\ \overline{OP}\leq r\}")],
    pasos=[
        r"Mide o calcula la distancia del punto al centro.",
        r"Compárala con el radio.",
        r"Concluye: menor (interior), igual (sobre), mayor (exterior).",
    ],
    ejemplos=[
        dict(enunciado=r"Una circunferencia tiene radio $5$ cm. Los puntos $A$, $B$ y $C$ están a $3$ cm, $5$ cm y $7{,}2$ "
                       r"cm del centro. Ubica cada uno.",
             pasos=[r"$3<5$: $A$ es interior.", r"$5=5$: $B$ está sobre la circunferencia.", r"$7{,}2>5$: $C$ es exterior."],
             resultado=r"$A$ \ro{interior}, $B$ \ro{sobre} y $C$ \ro{exterior}"),
        dict(enunciado=r"¿Qué se mide de una circunferencia y qué de un círculo?",
             pasos=[r"La circunferencia es una línea: se mide su longitud (en cm, m).",
                    r"El círculo es una región: se mide su área (en cm$^2$, m$^2$)."],
             resultado=r"circunferencia: \ro{longitud}; círculo: \ro{área}"),
        dict(enunciado=r"Una cabra está atada a una estaca con una cuerda de $4$ m. ¿Qué figura forma la zona donde puede "
                       r"comer pasto?",
             pasos=[r"Puede llegar a todos los puntos a $4$ m o menos de la estaca.",
                    r"Ese conjunto incluye el borde y el interior."],
             resultado=r"un \ro{círculo} de radio $4$ m"),
    ],
    error_frecuente=r"Usar «circunferencia» y «círculo» como sinónimos. Una pista de atletismo circular es una "
                    r"circunferencia (se recorre); una pizza es un círculo (se come su superficie).",
    consejo=r"Piensa en un aro (circunferencia) y en un disco (círculo).",
)

B["7B-GEO-CIRC-02"] = dict(
    objetivo="Reconocer los elementos de la circunferencia y la posición de una recta respecto de ella.",
    explicacion=[
        r"\textbf{Radio}: segmento que une el centro con un punto de la circunferencia. \textbf{Cuerda}: segmento que une "
        r"dos puntos de la circunferencia. \textbf{Diámetro}: cuerda que pasa por el centro; mide dos radios y es la cuerda "
        r"más larga. \textbf{Arco}: parte de la circunferencia comprendida entre dos puntos. \textbf{Ángulo del centro}: "
        r"ángulo con vértice en el centro cuyos lados son dos radios.",
        r"Una recta puede ser \textbf{exterior} (no toca la circunferencia), \textbf{tangente} (la toca en un solo punto) o "
        r"\textbf{secante} (la corta en dos puntos). Se distinguen comparando la distancia $d$ del centro a la recta con el "
        r"radio: $d>r$ exterior, $d=r$ tangente, $d<r$ secante.",
        r"La recta tangente es siempre \textbf{perpendicular} al radio en el punto de tangencia.",
    ],
    definiciones=[dict(titulo="Relaciones", contenido=r"d=2r\qquad\text{tangente}\perp\text{radio}")],
    pasos=[
        r"Identifica el elemento por sus extremos: ¿pasa por el centro?, ¿une dos puntos de la circunferencia?",
        r"Para una recta, compara su distancia al centro con el radio.",
    ],
    ejemplos=[
        dict(enunciado=r"Una recta está a $3$ cm del centro de una circunferencia de radio $5$ cm. ¿Qué posición tiene?",
             pasos=[r"$d=3$ y $r=5$: $d<r$.", r"La recta pasa por el interior y corta la circunferencia en dos puntos."],
             resultado=r"\ro{secante}"),
        dict(enunciado=r"Una circunferencia tiene diámetro $15$ cm. ¿Cuánto mide su radio?",
             pasos=[r"El diámetro mide dos radios: $15=2r$.", r"$r=15:2=7{,}5$."],
             resultado=r"$r=\ro{7{,}5}$ cm"),
        dict(enunciado=r"¿Puede una cuerda de una circunferencia de radio $4$ cm medir $10$ cm?",
             pasos=[r"La cuerda más larga es el diámetro: $2\cdot4=8$ cm.", r"$10>8$."],
             resultado=r"\ro{no}, ninguna cuerda mide más de $8$ cm"),
    ],
    error_frecuente=r"Llamar diámetro a cualquier cuerda. El diámetro es la única cuerda que pasa por el centro.",
    consejo=r"Para recordar las posiciones: tangente «toca», secante «corta» (como «seccionar»).",
)

B["7B-GEO-CIRC-03"] = dict(
    objetivo="Comprender el número $\\pi$ y calcular la longitud de una circunferencia.",
    explicacion=[
        r"Si se mide la longitud $P$ de cualquier circunferencia y se divide por su diámetro $d$, siempre se obtiene el "
        r"mismo número, un poco mayor que $3$. Ese número constante se llama $\pi$ (pi): $\pi=3{,}14159\ldots$ Es un número "
        r"\textbf{irracional}: tiene infinitas cifras decimales que no se repiten periódicamente.",
        r"Como $\dfrac{P}{d}=\pi$, la longitud es $P=\pi\cdot d$, y como $d=2r$, también $P=2\pi r$. Es decir, la "
        r"circunferencia mide algo más de tres diámetros.",
        r"En los cálculos se puede dejar el resultado \textbf{en función de $\pi$} (exacto, por ejemplo $10\pi$ cm) o "
        r"aproximar con $\pi\approx3{,}14$ (por ejemplo $31{,}4$ cm).",
    ],
    definiciones=[dict(titulo="Longitud de la circunferencia", contenido=r"\pi=\dfrac{P}{d}\qquad P=\pi d=2\pi r")],
    pasos=[
        r"Identifica el radio (si te dan el diámetro, divídelo por $2$).",
        r"Calcula $P=2\pi r$ y déjalo en función de $\pi$.",
        r"Si se pide un valor aproximado, reemplaza $\pi\approx3{,}14$ al final.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula la longitud de una circunferencia de radio $5$ cm.",
             pasos=[r"$P=2\pi\cdot5=10\pi$ cm.", r"Aproximando: $10\cdot3{,}14=31{,}4$."],
             resultado=r"$P=10\pi\approx\ro{31{,}4}$ cm"),
        dict(enunciado=r"Una circunferencia mide $18\pi$ cm. ¿Cuánto mide su radio?",
             pasos=[r"$2\pi r=18\pi$.", r"Dividiendo por $2\pi$: $r=9$."],
             resultado=r"$r=\ro{9}$ cm"),
        dict(enunciado=r"Una rueda tiene $60$ cm de diámetro. ¿Cuánto avanza en una vuelta?",
             pasos=[r"En una vuelta avanza la longitud de su borde: $P=\pi\cdot60=60\pi$.",
                    r"$60\cdot3{,}14=188{,}4$."],
             resultado=r"$60\pi\approx\ro{188{,}4}$ cm"),
    ],
    error_frecuente=r"Usar el radio en la fórmula $P=\pi d$ o el diámetro en $P=2\pi r$. Con radio $5$, la longitud es "
                    r"$10\pi$, no $5\pi$.",
    consejo=r"Estima: la circunferencia mide un poco más de $3$ diámetros. Si tu resultado no cumple eso, revisa.",
)

B["7B-GEO-CIRC-04"] = dict(
    objetivo="Calcular el área de un círculo y justificar su fórmula.",
    explicacion=[
        r"Si un círculo se divide en muchos sectores iguales y se reordenan alternando su orientación, se forma una figura "
        r"casi igual a un \textbf{paralelogramo}: su base es media circunferencia ($\pi r$) y su altura es el radio $r$. Por "
        r"eso el área del círculo es $A=\pi r\cdot r=\pi r^2$.",
        r"Como el radio está al cuadrado, si el radio se multiplica por $k$, el área se multiplica por $k^2$: un círculo de "
        r"radio doble tiene cuatro veces el área.",
    ],
    definiciones=[dict(titulo="Área del círculo", contenido=r"A=\pi r^2")],
    pasos=[
        r"Identifica el radio (si te dan el diámetro, divídelo por $2$).",
        r"Eleva el radio al cuadrado y multiplica por $\pi$.",
        r"Deja el resultado en función de $\pi$ o aproxima al final, con unidades cuadradas.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el área de un círculo de radio $6$ cm.",
             pasos=[r"$r^2=36$.", r"$A=36\pi\approx36\cdot3{,}14=113{,}04$."],
             resultado=r"$A=36\pi\approx\ro{113{,}04}$ cm$^2$"),
        dict(enunciado=r"Calcula el área de un círculo de diámetro $10$ cm.",
             pasos=[r"El radio es $10:2=5$ cm.", r"$A=\pi\cdot5^2=25\pi$."],
             resultado=r"$A=\ro{25\pi}$ cm$^2$ (no $100\pi$)"),
        dict(enunciado=r"Una pizza mediana tiene $15$ cm de radio y una familiar $30$ cm. ¿Cuántas veces más grande es la familiar?",
             pasos=[r"El radio se duplica ($k=2$).", r"El área se multiplica por $2^2=4$: $225\pi$ frente a $900\pi$."],
             resultado=r"\ro{$4$ veces} más grande"),
    ],
    error_frecuente=r"Usar el diámetro en lugar del radio, o calcular $2\pi r$ (la longitud) cuando se pide el área.",
    consejo=r"El área se mide en unidades \textbf{cuadradas} y lleva $r^2$; la longitud se mide en unidades lineales y lleva $r$.",
)

B["7B-GEO-CIRC-05"] = dict(
    objetivo="Calcular la longitud de un arco y el área y perímetro de un sector circular.",
    explicacion=[
        r"Un \textbf{sector circular} es la región limitada por dos radios y el arco comprendido entre ellos, como una "
        r"porción de pizza. Su ángulo del centro $\alpha$ indica qué \textbf{fracción del círculo} es: "
        r"$\dfrac{\alpha}{360^\circ}$.",
        r"La longitud del arco y el área del sector son \textbf{directamente proporcionales} al ángulo: un sector de "
        r"$90^\circ$ es $\dfrac{1}{4}$ del círculo, así que su arco es $\dfrac{1}{4}$ de la circunferencia y su área "
        r"$\dfrac{1}{4}$ del área del círculo.",
        r"El \textbf{perímetro del sector} incluye los dos radios y el arco: $P_s=2r+\ell$.",
    ],
    definiciones=[dict(titulo="Arco y sector",
                       contenido=r"\ell=\dfrac{\alpha}{360^\circ}\cdot2\pi r\qquad A_s=\dfrac{\alpha}{360^\circ}\cdot\pi r^2"
                                 r"\qquad P_s=2r+\ell")],
    pasos=[
        r"Calcula la fracción $\dfrac{\alpha}{360^\circ}$ y simplifícala.",
        r"Multiplica esa fracción por la longitud ($2\pi r$) o por el área ($\pi r^2$) del círculo completo.",
        r"Para el perímetro del sector, suma los dos radios al arco.",
    ],
    ejemplos=[
        dict(enunciado=r"Un sector tiene radio $6$ cm y ángulo del centro $120^\circ$. Calcula la longitud del arco y el "
                       r"área del sector.",
             pasos=[r"Fracción: $\dfrac{120^\circ}{360^\circ}=\dfrac{1}{3}$.",
                    r"Arco: $\dfrac{1}{3}\cdot2\pi\cdot6=\dfrac{12\pi}{3}=4\pi$.",
                    r"Área: $\dfrac{1}{3}\cdot\pi\cdot36=12\pi$."],
             resultado=r"$\ell=\ro{4\pi}$ cm y $A_s=\ro{12\pi}$ cm$^2$"),
        dict(enunciado=r"En una circunferencia de radio $9$ cm, un arco mide $3\pi$ cm. ¿Cuál es su ángulo del centro?",
             pasos=[r"Circunferencia completa: $2\pi\cdot9=18\pi$.",
                    r"Fracción: $\dfrac{3\pi}{18\pi}=\dfrac{1}{6}$.", r"$\dfrac{1}{6}\cdot360^\circ=60^\circ$."],
             resultado=r"$\alpha=\ro{60^\circ}$"),
        dict(enunciado=r"Calcula el perímetro del sector del primer ejemplo.",
             pasos=[r"$P_s=2r+\ell=2\cdot6+4\pi$.", r"$=12+4\pi\approx12+12{,}56=24{,}56$."],
             resultado=r"$P_s=12+4\pi\approx\ro{24{,}56}$ cm"),
    ],
    error_frecuente=r"Olvidar los dos radios al calcular el perímetro de un sector. El borde de una porción de pizza "
                    r"incluye la orilla curva y los dos cortes rectos.",
    consejo=r"Usa fracciones conocidas: $90^\circ$ es un cuarto, $180^\circ$ la mitad, $60^\circ$ un sexto, $45^\circ$ un octavo.",
)

B["7B-GEO-CIRC-06"] = dict(
    objetivo="Calcular el área de segmentos circulares, coronas y trapecios circulares.",
    explicacion=[
        r"Un \textbf{segmento circular} es la región limitada por una cuerda y el arco correspondiente. Su área se obtiene "
        r"restando al sector el triángulo formado por los dos radios y la cuerda: $A_{\text{seg}}=A_{\text{sector}}-"
        r"A_{\triangle AOB}$.",
        r"Una \textbf{corona circular} es la región entre dos circunferencias concéntricas (de igual centro) de radios $R$ "
        r"y $r$, con $R>r$, como un anillo. Su área es la del círculo grande menos la del pequeño: $\pi R^2-\pi r^2="
        r"\pi(R^2-r^2)$.",
        r"Un \textbf{trapecio circular} es la parte de una corona comprendida entre dos radios: su área es la fracción "
        r"$\dfrac{\alpha}{360^\circ}$ del área de la corona.",
    ],
    definiciones=[dict(titulo="Áreas",
                       contenido=r"A_{\text{seg}}=A_{\text{sector}}-A_{\triangle AOB}\qquad A_{\text{corona}}=\pi(R^2-r^2)")],
    pasos=[
        r"Identifica qué figura completa conoces (sector o círculo grande).",
        r"Identifica qué parte hay que restar (triángulo o círculo pequeño).",
        r"Calcula ambas áreas y resta.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el área del segmento circular determinado por un ángulo del centro de $90^\circ$ en un "
                       r"círculo de radio $4$ cm.",
             pasos=[r"Sector: $\dfrac{1}{4}\cdot\pi\cdot16=4\pi$.",
                    r"Triángulo $AOB$: rectángulo de catetos $4$ y $4$, área $\dfrac{4\cdot4}{2}=8$.",
                    r"$4\pi-8\approx12{,}56-8=4{,}56$."],
             resultado=r"$4\pi-8\approx\ro{4{,}56}$ cm$^2$"),
        dict(enunciado=r"Calcula el área de la corona entre circunferencias concéntricas de radios $5$ cm y $3$ cm.",
             pasos=[r"$\pi(5^2-3^2)=\pi(25-9)$.", r"$=16\pi$."],
             resultado=r"\ro{$16\pi$} cm$^2$"),
        dict(enunciado=r"Calcula el área del trapecio circular de $90^\circ$ de esa misma corona.",
             pasos=[r"Fracción: $\dfrac{90^\circ}{360^\circ}=\dfrac{1}{4}$.", r"$\dfrac{1}{4}\cdot16\pi=4\pi$."],
             resultado=r"\ro{$4\pi$} cm$^2$"),
    ],
    error_frecuente=r"Calcular la corona como $\pi(R-r)^2$. Con radios $5$ y $3$ eso da $4\pi$, pero el área correcta es "
                    r"$\pi(25-9)=16\pi$: primero se elevan al cuadrado y luego se resta.",
    consejo=r"En todas estas figuras la estrategia es la misma: «figura grande menos lo que sobra».",
)

B["7B-GEO-CIRC-07"] = dict(
    objetivo="Calcular áreas y perímetros de regiones sombreadas formadas por círculos y polígonos.",
    explicacion=[
        r"Para calcular el área de una región sombreada se identifica qué \textbf{figuras conocidas} la forman y se "
        r"\textbf{suman} o \textbf{restan} sus áreas: muchas veces el área sombreada es «la figura completa menos lo que "
        r"no está sombreado».",
        r"Para el \textbf{perímetro} de la región se suman los tramos rectos y las longitudes de los arcos que forman su "
        r"contorno; los segmentos interiores no se cuentan.",
        r"Conviene trabajar en función de $\pi$ hasta el final y aproximar solo en la respuesta.",
    ],
    definiciones=[dict(titulo="Estrategia", contenido=r"A_{\text{sombreada}}=A_{\text{figura}}-A_{\text{lo que no se sombrea}}")],
    pasos=[
        r"Identifica la figura que contiene a la región sombreada.",
        r"Identifica las partes no sombreadas (círculos, sectores, triángulos).",
        r"Resta sus áreas y aproxima al final.",
    ],
    ejemplos=[
        dict(enunciado=r"Un cuadrado de lado $4$ cm tiene en cada esquina un cuarto de círculo de radio $2$ cm. Calcula el "
                       r"área de la región del cuadrado que queda fuera de los cuartos de círculo.",
             pasos=[r"Cuadrado: $4^2=16$ cm$^2$.",
                    r"Los cuatro cuartos de círculo forman un círculo completo de radio $2$: $\pi\cdot2^2=4\pi$.",
                    r"$16-4\pi\approx16-12{,}56=3{,}44$."],
             resultado=r"$16-4\pi\approx\ro{3{,}44}$ cm$^2$"),
        dict(enunciado=r"A un semicírculo de diámetro $12$ cm se le quitan dos semicírculos de diámetro $6$ cm apoyados "
                       r"en el diámetro mayor. Calcula el área que queda.",
             pasos=[r"Semicírculo grande ($r=6$): $\dfrac{\pi\cdot36}{2}=18\pi$.",
                    r"Cada semicírculo pequeño ($r=3$): $\dfrac{\pi\cdot9}{2}=4{,}5\pi$; los dos: $9\pi$.",
                    r"$18\pi-9\pi=9\pi$."],
             resultado=r"\ro{$9\pi$} cm$^2$"),
        dict(enunciado=r"Calcula el perímetro de la región del ejemplo anterior.",
             pasos=[r"Arco grande: $\dfrac{2\pi\cdot6}{2}=6\pi$.", r"Dos arcos pequeños: $2\cdot\dfrac{2\pi\cdot3}{2}=6\pi$.",
                    r"No hay tramos rectos en el borde: $6\pi+6\pi=12\pi$."],
             resultado=r"\ro{$12\pi$} cm $\approx37{,}68$ cm"),
    ],
    error_frecuente=r"Restar áreas que no están dentro de la figura, o contar dos veces una zona. Haz un dibujo marcando "
                    r"qué se resta.",
    consejo=r"Busca piezas que se completan entre sí: cuatro cuartos de círculo forman un círculo entero.",
)

B["7B-GEO-CIRC-08"] = dict(
    objetivo="Resolver problemas con circunferencias y círculos, distinguiendo longitud y área.",
    explicacion=[
        r"En los problemas con círculos hay que decidir si se pide una \textbf{longitud} (un borde, la distancia que avanza "
        r"una rueda, una cinta alrededor) o un \textbf{área} (una superficie para pintar, cubrir o sembrar).",
        r"Para longitudes se usa $2\pi r$ y para áreas $\pi r^2$. Conviene expresar el resultado en función de $\pi$ y "
        r"aproximar solo al final, cuidando las unidades (por ejemplo, pasar centímetros a metros).",
    ],
    definiciones=[dict(titulo="Clave", contenido=r"\text{borde}\to2\pi r\qquad\text{superficie}\to\pi r^2")],
    pasos=[
        r"Decide si se pide longitud o área.",
        r"Identifica el radio y las cantidades del problema (vueltas, anchos).",
        r"Calcula en función de $\pi$, aproxima al final y responde con unidades.",
    ],
    ejemplos=[
        dict(enunciado=r"Una rueda de radio $35$ cm da $100$ vueltas. ¿Cuántos metros recorre?",
             pasos=[r"Longitud: en una vuelta avanza $2\pi\cdot35=70\pi$ cm.",
                    r"En $100$ vueltas: $7{.}000\pi$ cm $\approx21{.}980$ cm.", r"$21{.}980$ cm $=219{,}8$ m."],
             resultado=r"\ro{$\approx219{,}8$ m}"),
        dict(enunciado=r"Una plaza circular de radio $20$ m está rodeada por un camino de $2$ m de ancho. ¿Cuál es el área "
                       r"del camino?",
             pasos=[r"El camino es una corona de radios $R=22$ y $r=20$.",
                    r"$\pi(22^2-20^2)=\pi(484-400)=84\pi$."],
             resultado=r"\ro{$84\pi$ m$^2$} $\approx263{,}76$ m$^2$"),
        dict(enunciado=r"Se quiere poner una cinta alrededor de una torta circular de $24$ cm de diámetro. ¿Cuánta cinta "
                       r"se necesita, como mínimo?",
             pasos=[r"Es un borde: $P=\pi\cdot24=24\pi$.", r"$24\cdot3{,}14=75{,}36$."],
             resultado=r"\ro{$\approx75{,}36$ cm} de cinta"),
    ],
    error_frecuente=r"Calcular el área del camino como el área de un círculo de radio $2$. El camino rodea la plaza: es "
                    r"una corona, y hay que restar el círculo interior al exterior.",
    consejo=r"Haz un dibujo con las medidas: te ayudará a ver si el radio exterior es $20+2$ y no $20$.",
)
