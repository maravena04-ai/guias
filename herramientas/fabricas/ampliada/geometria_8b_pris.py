"""Teoría ampliada 8B-GEO-PRIS (Prismas y cilindros)."""

CONTENIDO = "8B-GEO-PRIS"
CARPETA = "contenido/geometria/8B/pris"

B = {}

B["8B-GEO-PRIS-01"] = dict(
    objetivo="Clasificar cuerpos geométricos, reconocer sus elementos y aplicar la fórmula de Euler.",
    explicacion=[
        r"Un \textbf{cuerpo geométrico} tiene tres dimensiones: largo, ancho y alto. Un \textbf{poliedro} está limitado solo "
        r"por polígonos, llamados \textbf{caras}; los segmentos donde se juntan dos caras son las \textbf{aristas}, y los "
        r"puntos donde se juntan aristas son los \textbf{vértices}.",
        r"Un \textbf{cuerpo redondo} tiene al menos una superficie curva (cilindro, cono, esfera). Los cuerpos de revolución "
        r"se generan al girar una figura plana en torno a un eje.",
        r"En todo poliedro convexo se cumple la \textbf{fórmula de Euler}: caras más vértices es igual a aristas más dos. "
        r"Sirve para comprobar conteos o calcular un elemento desconocido.",
    ],
    definiciones=[dict(titulo="Fórmula de Euler", contenido=r"C+V=A+2")],
    pasos=[
        r"Cuenta caras, vértices y aristas (o usa las fórmulas del prisma de base $n$: $C=n+2$, $V=2n$, $A=3n$).",
        r"Reemplaza en $C+V=A+2$.",
        r"Despeja el elemento desconocido si es necesario.",
    ],
    ejemplos=[
        dict(enunciado=r"Verifica la fórmula de Euler en un prisma pentagonal.",
             pasos=[r"Caras: $2$ bases $+\ 5$ laterales $=7$.", r"Vértices: $5$ arriba $+\ 5$ abajo $=10$.",
                    r"Aristas: $5+5+5=15$.", r"$7+10=17=15+2$ \checkmark"],
             resultado=r"$7+10=\ro{15+2}$"),
        dict(enunciado=r"Un poliedro tiene $8$ caras y $12$ aristas. ¿Cuántos vértices tiene?",
             pasos=[r"$8+V=12+2\Rightarrow V=6$."],
             resultado=r"$V=\ro{6}$"),
        dict(enunciado=r"¿Es poliedro un cilindro?",
             pasos=[r"Tiene una superficie curva: no está limitado solo por polígonos."],
             resultado=r"\ro{no}, es un cuerpo redondo"),
    ],
    error_frecuente=r"Contar dos veces las aristas compartidas. Cada arista pertenece a dos caras, pero se cuenta una vez.",
    consejo=r"En un prisma de base $n$: $n+2$ caras, $2n$ vértices y $3n$ aristas.",
)

B["8B-GEO-PRIS-02"] = dict(
    objetivo="Construir redes de cuerpos y calcular su área total.",
    explicacion=[
        r"La \textbf{red} de un cuerpo es la figura plana que se obtiene al «desarmarlo» y extender todas sus caras sobre un "
        r"plano. Un mismo cuerpo puede tener varias redes distintas.",
        r"El \textbf{área total} es la suma de las áreas de todas las caras o superficies del cuerpo. Responde a la pregunta "
        r"«¿cuánto material se necesita para cubrirlo o envolverlo?» y se mide en unidades cuadradas.",
        r"Se separa en \textbf{área de las bases} y \textbf{área lateral}: $A_T=A_{\text{bases}}+A_L$.",
    ],
    definiciones=[dict(titulo="Área total", contenido=r"A_T=A_{\text{bases}}+A_L")],
    pasos=[
        r"Dibuja la red e identifica cada cara.",
        r"Calcula el área de cada cara.",
        r"Suma todas las áreas y escribe unidades cuadradas.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el área total de un cubo de arista $5$ cm.",
             pasos=[r"La red tiene $6$ cuadrados de $5\times5=25$ cm$^2$.", r"$6\cdot25=150$."],
             resultado=r"$A_T=\ro{150}$ cm$^2$"),
        dict(enunciado=r"Calcula el área total de una caja de $8\times5\times3$ cm.",
             pasos=[r"Caras de $8\times5$: $2\cdot40=80$.", r"Caras de $8\times3$: $2\cdot24=48$.", r"Caras de $5\times3$: $2\cdot15=30$.",
                    r"Total: $80+48+30=158$."],
             resultado=r"$A_T=\ro{158}$ cm$^2$"),
        dict(enunciado=r"¿Cuántos cuadrados forman la red de un cubo y cuántos rectángulos la de un prisma triangular?",
             pasos=[r"Cubo: $6$ caras cuadradas.", r"Prisma triangular: $2$ triángulos y $3$ rectángulos."],
             resultado=r"\ro{$6$ cuadrados} y \ro{$3$ rectángulos}"),
    ],
    error_frecuente=r"Sumar solo tres caras de la caja: cada cara tiene su pareja opuesta igual, por eso se multiplica por $2$.",
    consejo=r"Área: «cubrir» o «envolver». Volumen: «llenar» o «caber».",
)

B["8B-GEO-PRIS-03"] = dict(
    objetivo="Comprender el volumen como medida del espacio y convertir unidades de volumen y capacidad.",
    explicacion=[
        r"El \textbf{volumen} mide el espacio que ocupa un cuerpo: cuántos cubitos unitarios caben en él. Se mide en "
        r"unidades cúbicas (cm$^3$, m$^3$) y responde a «¿cuánto cabe dentro?».",
        r"Las unidades de volumen se relacionan con las de \textbf{capacidad}: $1$ cm$^3$ equivale a $1$ mL, $1$ dm$^3$ a "
        r"$1$ L y $1$ m$^3$ a $1{.}000$ L. Como cada unidad de longitud es $10$ veces la anterior, cada unidad cúbica es "
        r"$10^3=1{.}000$ veces la anterior.",
        r"Por el \textbf{principio de Cavalieri}, dos cuerpos de igual altura cuyos cortes paralelos a la base tienen igual "
        r"área a cualquier altura tienen el mismo volumen.",
    ],
    definiciones=[dict(titulo="Equivalencias", contenido=r"1\text{ cm}^3=1\text{ mL}\qquad1\text{ dm}^3=1\text{ L}\qquad1\text{ m}^3=1{.}000\text{ L}")],
    pasos=[
        r"Cuenta los cubitos por capa y multiplica por el número de capas.",
        r"Para convertir, usa las equivalencias con litros.",
        r"Escribe siempre unidades cúbicas o de capacidad.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Cuántos litros son $2{,}4$ m$^3$?",
             pasos=[r"$1$ m$^3=1{.}000$ L.", r"$2{,}4\cdot1{.}000=2{.}400$."],
             resultado=r"\ro{$2{.}400$ L}"),
        dict(enunciado=r"¿Cuántos cubitos de $1$ cm$^3$ caben en una caja de $3\times2\times2$ cm?",
             pasos=[r"Una capa: $3\cdot2=6$ cubitos.", r"Hay $2$ capas: $6\cdot2=12$."],
             resultado=r"\ro{$12$ cubitos}"),
        dict(enunciado=r"Una botella tiene $750$ cm$^3$. ¿Cuántos litros contiene?",
             pasos=[r"$750$ cm$^3=750$ mL.", r"$750$ mL $=0{,}75$ L."],
             resultado=r"\ro{$0{,}75$ L}"),
    ],
    error_frecuente=r"Convertir m$^3$ a dm$^3$ multiplicando por $10$. Como es unidad cúbica, el factor es $1{.}000$.",
    consejo=r"Recuerda: un cubo de $10$ cm de arista ($1$ dm$^3$) contiene exactamente $1$ litro.",
)

B["8B-GEO-PRIS-04"] = dict(
    objetivo="Calcular área total y volumen de cubos y paralelepípedos.",
    explicacion=[
        r"El \textbf{cubo} tiene seis caras cuadradas iguales de arista $a$: su área total es $6a^2$ y su volumen $a^3$.",
        r"El \textbf{paralelepípedo} (ortoedro o caja) tiene seis caras rectangulares, iguales de a pares, con aristas $a$, "
        r"$b$ y $c$. Su área total es $2(ab+ac+bc)$ y su volumen es $abc$ (largo por ancho por alto).",
        r"Si todas las aristas se multiplican por $k$, el área se multiplica por $k^2$ y el volumen por $k^3$: al duplicar las "
        r"aristas, el área se cuadruplica y el volumen se multiplica por $8$.",
    ],
    definiciones=[dict(titulo="Cubo y paralelepípedo",
                       contenido=r"\text{cubo: }A_T=6a^2,\ V=a^3\qquad\text{paralelepípedo: }A_T=2(ab+ac+bc),\ V=abc")],
    pasos=[
        r"Identifica las aristas.",
        r"Aplica la fórmula del área total o del volumen.",
        r"Escribe cm$^2$ para área y cm$^3$ para volumen.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el área total y el volumen de un cubo de arista $5$ cm.",
             pasos=[r"$A_T=6\cdot25=150$.", r"$V=5^3=125$."],
             resultado=r"$A_T=\ro{150}$ cm$^2$ y $V=\ro{125}$ cm$^3$"),
        dict(enunciado=r"Calcula el volumen de una caja de $8\times5\times3$ cm.",
             pasos=[r"$V=8\cdot5\cdot3=120$."],
             resultado=r"$V=\ro{120}$ cm$^3$"),
        dict(enunciado=r"Si se duplica la arista de un cubo de $2$ cm, ¿cuántas veces aumenta su volumen?",
             pasos=[r"$V_1=8$ cm$^3$ y $V_2=4^3=64$ cm$^3$.", r"$64:8=8$, que coincide con $2^3$."],
             resultado=r"\ro{$8$ veces}"),
    ],
    error_frecuente=r"Pensar que al duplicar la arista se duplica el volumen. En realidad se multiplica por $2^3=8$.",
    consejo=r"Área total: suma de caras ($2$ dimensiones). Volumen: producto de las $3$ aristas.",
)

B["8B-GEO-PRIS-05"] = dict(
    objetivo="Calcular área total y volumen de prismas rectos.",
    explicacion=[
        r"Un \textbf{prisma recto} tiene dos bases poligonales iguales y paralelas, y caras laterales rectangulares. Se "
        r"nombra según su base: triangular, cuadrangular, pentagonal, …",
        r"En la red, las caras laterales forman un gran rectángulo de base igual al \textbf{perímetro basal} $P_B$ y altura "
        r"$h$; por eso el área lateral es $P_B\cdot h$. El área total suma además las dos bases.",
        r"El volumen se obtiene apilando $h$ capas iguales a la base: $V=A_B\cdot h$. Esta fórmula sirve para cualquier "
        r"prisma, sin importar la forma de la base.",
    ],
    definiciones=[dict(titulo="Prisma recto", contenido=r"A_L=P_B\cdot h\qquad A_T=2A_B+P_B\cdot h\qquad V=A_B\cdot h")],
    pasos=[
        r"Calcula el área basal $A_B$ y el perímetro basal $P_B$.",
        r"Área total: $2A_B+P_B\cdot h$.",
        r"Volumen: $A_B\cdot h$.",
    ],
    ejemplos=[
        dict(enunciado=r"Un prisma recto tiene por base un triángulo rectángulo de catetos $3$ y $4$ cm (hipotenusa $5$ cm) y "
                       r"altura $10$ cm. Calcula su área total y su volumen.",
             pasos=[r"$A_B=\dfrac{3\cdot4}{2}=6$ y $P_B=3+4+5=12$.", r"$A_T=2\cdot6+12\cdot10=132$.", r"$V=6\cdot10=60$."],
             resultado=r"$A_T=\ro{132}$ cm$^2$ y $V=\ro{60}$ cm$^3$"),
        dict(enunciado=r"Un prisma tiene área basal $30$ cm$^2$ y altura $9$ cm. Calcula su volumen.",
             pasos=[r"$V=30\cdot9=270$."],
             resultado=r"$V=\ro{270}$ cm$^3$"),
        dict(enunciado=r"Un prisma de base cuadrada de lado $4$ cm tiene volumen $192$ cm$^3$. ¿Cuál es su altura?",
             pasos=[r"$A_B=16$.", r"$16\cdot h=192\Rightarrow h=12$."],
             resultado=r"$h=\ro{12}$ cm"),
    ],
    error_frecuente=r"Multiplicar las tres medidas del triángulo de la base por la altura. Lo correcto es área basal por altura.",
    consejo=r"El volumen de un prisma siempre es «área de la base por altura».",
)

B["8B-GEO-PRIS-06"] = dict(
    objetivo="Calcular área total y volumen de cilindros.",
    explicacion=[
        r"El \textbf{cilindro recto} se genera al girar un rectángulo en torno a uno de sus lados. Tiene dos bases circulares "
        r"de radio $r$ y una superficie lateral curva de altura $h$.",
        r"Al desenrollar la superficie lateral se obtiene un rectángulo cuya base es el perímetro de la circunferencia, "
        r"$2\pi r$, y cuya altura es $h$: por eso $A_L=2\pi rh$. Sumando las dos bases, $A_T=2\pi r^2+2\pi rh$.",
        r"Como en el prisma, el volumen es área basal por altura: $V=\pi r^2h$.",
    ],
    definiciones=[dict(titulo="Cilindro", contenido=r"A_L=2\pi rh\qquad A_T=2\pi r^2+2\pi rh\qquad V=\pi r^2h")],
    pasos=[
        r"Identifica el radio (si te dan el diámetro, divídelo por $2$) y la altura.",
        r"Calcula área basal $\pi r^2$ y área lateral $2\pi rh$.",
        r"Aplica la fórmula pedida; deja el resultado con $\pi$ o aproxima.",
    ],
    ejemplos=[
        dict(enunciado=r"Una lata tiene radio $3$ cm y altura $12$ cm. Calcula su área total y su volumen.",
             pasos=[r"Bases: $2\pi\cdot9=18\pi$. Lateral: $2\pi\cdot3\cdot12=72\pi$.", r"$A_T=90\pi$.", r"$V=\pi\cdot9\cdot12=108\pi$."],
             resultado=r"$A_T=\ro{90\pi}\approx282{,}7$ cm$^2$ y $V=\ro{108\pi}\approx339{,}3$ cm$^3$"),
        dict(enunciado=r"Un tubo tiene radio exterior $5$ cm, radio interior $4$ cm y largo $200$ cm. Calcula el volumen de material.",
             pasos=[r"Cilindro exterior menos interior: $\pi\cdot25\cdot200-\pi\cdot16\cdot200$.", r"$=\pi\cdot9\cdot200=1{.}800\pi$."],
             resultado=r"$V=\ro{1{.}800\pi}\approx5{.}655$ cm$^3$"),
        dict(enunciado=r"Un vaso cilíndrico tiene diámetro $8$ cm y altura $10$ cm. ¿Cuántos mL caben aproximadamente?",
             pasos=[r"$r=4$.", r"$V=\pi\cdot16\cdot10=160\pi\approx502{,}7$ cm$^3$."],
             resultado=r"\ro{unos $503$ mL}"),
    ],
    error_frecuente=r"Usar el diámetro como radio en $\pi r^2$: el área basal queda cuatro veces mayor.",
    consejo=r"Lateral del cilindro: «perímetro de la base por altura», igual que en el prisma.",
)

B["8B-GEO-PRIS-07"] = dict(
    objetivo="Calcular el volumen y el área de cuerpos compuestos.",
    explicacion=[
        r"Un \textbf{cuerpo compuesto} está formado por cuerpos conocidos. Su volumen se calcula \textbf{descomponiéndolo} "
        r"(sumando los volúmenes de las partes) o \textbf{completándolo} (calculando el cuerpo entero y restando lo que falta, "
        r"como un hueco).",
        r"Para el área exterior hay que tener cuidado: solo se suman las superficies que quedan \textbf{a la vista}. Las caras "
        r"que quedan pegadas entre dos partes no se cuentan.",
    ],
    definiciones=[dict(titulo="Volumen compuesto", contenido=r"V=V_1+V_2\qquad V=V_{\text{total}}-V_{\text{hueco}}")],
    pasos=[
        r"Identifica los cuerpos simples que forman la figura.",
        r"Calcula el volumen de cada uno.",
        r"Suma o resta según corresponda.",
    ],
    ejemplos=[
        dict(enunciado=r"Sobre un cubo de arista $6$ cm se pone un cilindro de radio $2$ cm y altura $6$ cm. Calcula el volumen total.",
             pasos=[r"Cubo: $6^3=216$.", r"Cilindro: $\pi\cdot4\cdot6=24\pi$.", r"Total: $216+24\pi$."],
             resultado=r"$V=216+\ro{24\pi}\approx291{,}4$ cm$^3$"),
        dict(enunciado=r"A un cubo de arista $10$ cm se le perfora un hueco cilíndrico de radio $2$ cm que lo atraviesa. Calcula el volumen que queda.",
             pasos=[r"Cubo: $1{.}000$.", r"Hueco: $\pi\cdot4\cdot10=40\pi$.", r"$1{.}000-40\pi$."],
             resultado=r"$V=1{.}000-\ro{40\pi}\approx874{,}3$ cm$^3$"),
        dict(enunciado=r"Una figura en L está formada por dos cajas: una de $4\times2\times3$ y otra de $2\times2\times3$ cm. Calcula su volumen.",
             pasos=[r"$24+12=36$."],
             resultado=r"\ro{$36$ cm$^3$}"),
    ],
    error_frecuente=r"Sumar las áreas totales de las partes para obtener el área del cuerpo compuesto: las caras pegadas no "
                    r"quedan a la vista.",
    consejo=r"Si la figura tiene un hueco, piensa «todo menos lo que falta».",
)

B["8B-GEO-PRIS-08"] = dict(
    objetivo="Resolver problemas de contexto con área y volumen de prismas y cilindros.",
    explicacion=[
        r"En los problemas de cuerpos, identifica primero qué cuerpo modela la situación y decide si se pide \textbf{área} "
        r"(pintar, forrar, cubrir) o \textbf{volumen} (llenar, contener, cuánto cabe).",
        r"Transforma las unidades al final: $1$ dm$^3=1$ L y $1$ m$^3=1{.}000$ L. En escalas, si la razón de longitudes es "
        r"$1:k$, la de volúmenes es $1:k^3$.",
    ],
    definiciones=[dict(titulo="Decisión", contenido=r"\text{cubrir}\to A_T\qquad\text{llenar}\to V")],
    pasos=[
        r"Identifica el cuerpo y sus medidas, en la misma unidad.",
        r"Decide si es área o volumen.",
        r"Calcula, convierte unidades y responde con una oración.",
    ],
    ejemplos=[
        dict(enunciado=r"Una piscina mide $10$ m de largo, $5$ m de ancho y $1{,}6$ m de profundidad. ¿Cuántos litros de agua caben?",
             pasos=[r"$V=10\cdot5\cdot1{,}6=80$ m$^3$.", r"$80\cdot1{.}000=80{.}000$ L."],
             resultado=r"\ro{$80{.}000$ L}"),
        dict(enunciado=r"Una maqueta a escala $1:100$ tiene un volumen de $1{.}500$ cm$^3$. ¿Cuál es el volumen real en m$^3$?",
             pasos=[r"Razón de volúmenes: $100^3=1{.}000{.}000$.", r"$1{.}500\cdot1{.}000{.}000=1{.}500{.}000{.}000$ cm$^3$.",
                    r"$1$ m$^3=1{.}000{.}000$ cm$^3$: son $1{.}500$ m$^3$."],
             resultado=r"\ro{$1{.}500$ m$^3$}"),
        dict(enunciado=r"Se quiere pintar el exterior (sin la base inferior) de un estanque cilíndrico de radio $1$ m y altura $2$ m. ¿Cuánta superficie se pinta?",
             pasos=[r"Lateral: $2\pi\cdot1\cdot2=4\pi$.", r"Tapa superior: $\pi\cdot1^2=\pi$.", r"Total: $5\pi\approx15{,}7$ m$^2$."],
             resultado=r"\ro{$5\pi\approx15{,}7$ m$^2$}"),
    ],
    error_frecuente=r"Mezclar unidades (por ejemplo, metros y centímetros) en el mismo cálculo.",
    consejo=r"Lee la pregunta y subraya el verbo: «pintar» pide área, «llenar» pide volumen.",
)
