"""Teoría ampliada 1M-GEO-CONO (Pirámide y cono)."""

CONTENIDO = "1M-GEO-CONO"
CARPETA = "contenido/geometria/1M/cono"

B = {}

B["1M-GEO-CONO-01"] = dict(
    objetivo="Reconocer los elementos de una pirámide y relacionarlos con el teorema de Pitágoras.",
    explicacion=[
        r"Una \textbf{pirámide} tiene una base poligonal y caras laterales triangulares que se juntan en un punto llamado "
        r"\textbf{cúspide} (o vértice). Se nombra según su base: triangular, cuadrangular, pentagonal, …",
        r"La \textbf{altura} $h$ es la distancia perpendicular de la cúspide a la base. En una pirámide regular, la "
        r"\textbf{apotema} $ap$ es la altura de cada cara lateral, y la \textbf{apotema basal} $ap_B$ es la distancia del "
        r"centro de la base al punto medio de un lado.",
        r"La altura, la apotema basal y la apotema forman un triángulo rectángulo, donde la apotema es la hipotenusa: "
        r"$ap^2=h^2+ap_B^2$. Una pirámide de base con $n$ lados tiene $n+1$ caras, $n+1$ vértices y $2n$ aristas.",
    ],
    definiciones=[dict(titulo="Pirámide de base $n$", contenido=r"C=n+1\qquad V=n+1\qquad A=2n\qquad ap^2=h^2+ap_B^2")],
    pasos=[
        r"Identifica la base y cuenta sus lados.",
        r"Ubica el triángulo rectángulo formado por $h$, $ap_B$ y $ap$.",
        r"Aplica Pitágoras para el elemento que falta.",
    ],
    ejemplos=[
        dict(enunciado=r"Una pirámide de base cuadrada tiene lado basal $6$ cm y altura $4$ cm. Calcula su apotema.",
             pasos=[r"La apotema basal es la mitad del lado: $ap_B=3$.", r"$ap=\sqrt{4^2+3^2}=\sqrt{25}=5$."],
             resultado=r"$ap=\ro{5}$ cm"),
        dict(enunciado=r"Verifica la fórmula de Euler en una pirámide pentagonal.",
             pasos=[r"$C=5+1=6$, $V=5+1=6$, $A=2\cdot5=10$.", r"$6+6=12=10+2$ \checkmark"],
             resultado=r"$6+6=\ro{10+2}$"),
        dict(enunciado=r"Una pirámide cuadrangular tiene apotema $13$ cm y lado basal $10$ cm. Calcula su altura.",
             pasos=[r"$ap_B=5$.", r"$h=\sqrt{169-25}=\sqrt{144}=12$."],
             resultado=r"$h=\ro{12}$ cm"),
    ],
    error_frecuente=r"Confundir la altura de la pirámide con la apotema: la apotema está sobre una cara y es más larga.",
    consejo=r"Dibuja el triángulo rectángulo interior: altura vertical, apotema basal horizontal y apotema inclinada.",
)

B["1M-GEO-CONO-02"] = dict(
    objetivo="Calcular el área total y el volumen de una pirámide.",
    explicacion=[
        r"El \textbf{área lateral} de una pirámide regular es la suma de las áreas de sus caras triangulares, cada una de "
        r"base igual a un lado basal y altura $ap$. Sumándolas, $A_L=\dfrac{P_B\cdot ap}{2}$, donde $P_B$ es el perímetro "
        r"basal. El área total agrega la base.",
        r"El \textbf{volumen} de una pirámide es \textbf{un tercio} del volumen del prisma de igual base y altura: "
        r"$V=\dfrac{A_B\cdot h}{3}$. Se puede comprobar llenando con arena: se necesitan tres pirámides para llenar el prisma, "
        r"o descomponiendo un cubo en tres pirámides iguales.",
    ],
    definiciones=[dict(titulo="Pirámide", contenido=r"A_L=\dfrac{P_B\cdot ap}{2}\qquad A_T=A_B+A_L\qquad V=\dfrac{A_B\cdot h}{3}")],
    pasos=[
        r"Calcula el área basal y el perímetro basal.",
        r"Calcula la apotema si no la tienes (con Pitágoras).",
        r"Aplica las fórmulas de área total y volumen.",
    ],
    ejemplos=[
        dict(enunciado=r"Una pirámide de base cuadrada tiene lado $10$ cm y altura $12$ cm. Calcula su área total y su volumen.",
             pasos=[r"$ap=\sqrt{144+25}=13$.", r"$A_L=\dfrac{40\cdot13}{2}=260$ y $A_B=100$: $A_T=360$.",
                    r"$V=\dfrac{100\cdot12}{3}=400$."],
             resultado=r"$A_T=\ro{360}$ cm$^2$ y $V=\ro{400}$ cm$^3$"),
        dict(enunciado=r"Una pirámide tiene área basal $30$ cm$^2$ y altura $9$ cm. Calcula su volumen.",
             pasos=[r"$V=\dfrac{30\cdot9}{3}=90$."],
             resultado=r"$V=\ro{90}$ cm$^3$"),
        dict(enunciado=r"Un prisma y una pirámide tienen igual base e igual altura. Si el prisma tiene $150$ cm$^3$, ¿cuál es el volumen de la pirámide?",
             pasos=[r"La pirámide es un tercio del prisma: $150:3$."],
             resultado=r"\ro{$50$ cm$^3$}"),
    ],
    error_frecuente=r"Olvidar dividir por $3$ en el volumen, o usar la apotema en vez de la altura.",
    consejo=r"En el área se usa la apotema; en el volumen, la altura.",
)

B["1M-GEO-CONO-03"] = dict(
    objetivo="Reconocer los elementos del cono y su red.",
    explicacion=[
        r"El \textbf{cono recto} se genera al girar un triángulo rectángulo en torno a uno de sus catetos. Ese cateto es la "
        r"\textbf{altura} $h$; el otro cateto es el \textbf{radio} $r$ de la base; y la hipotenusa que gira es la "
        r"\textbf{generatriz} $g$. Por Pitágoras, $g^2=r^2+h^2$.",
        r"En la red, la superficie lateral es un \textbf{sector circular} de radio $g$. Su arco mide lo mismo que el "
        r"perímetro de la base, $2\pi r$.",
        r"El ángulo del sector es la fracción de la circunferencia completa de radio $g$ que ocupa ese arco: "
        r"$\theta=360^\circ\cdot\dfrac{r}{g}$.",
    ],
    definiciones=[dict(titulo="Cono", contenido=r"g^2=r^2+h^2\qquad\theta=360^\circ\cdot\dfrac{r}{g}")],
    pasos=[
        r"Identifica $r$, $h$ y $g$.",
        r"Calcula el elemento que falta con Pitágoras.",
        r"Para la red, calcula el ángulo del sector.",
    ],
    ejemplos=[
        dict(enunciado=r"Un cono tiene radio $3$ cm y altura $4$ cm. Calcula su generatriz.",
             pasos=[r"$g=\sqrt{9+16}=5$."],
             resultado=r"$g=\ro{5}$ cm"),
        dict(enunciado=r"Un cono tiene generatriz $10$ cm y radio $6$ cm. Calcula su altura y el ángulo del sector de su red.",
             pasos=[r"$h=\sqrt{100-36}=8$.", r"$\theta=360^\circ\cdot\dfrac{6}{10}=216^\circ$."],
             resultado=r"$h=\ro{8}$ cm y $\theta=\ro{216^\circ}$"),
        dict(enunciado=r"El sector de la red de un cono es un semicírculo de radio $12$ cm. ¿Cuál es el radio de la base?",
             pasos=[r"$\theta=180^\circ$: $180=360\cdot\dfrac{r}{12}\Rightarrow r=6$."],
             resultado=r"$r=\ro{6}$ cm"),
    ],
    error_frecuente=r"Usar la altura como radio del sector: el radio del sector es la generatriz.",
    consejo=r"La generatriz siempre es mayor que la altura y que el radio.",
)

B["1M-GEO-CONO-04"] = dict(
    objetivo="Calcular el área lateral y total del cono.",
    explicacion=[
        r"El área de un sector circular es $\dfrac{\text{arco}\cdot\text{radio}}{2}$, como un triángulo de base igual al arco "
        r"y altura igual al radio. En el cono, el arco es $2\pi r$ y el radio es $g$: $A_L=\dfrac{2\pi r\cdot g}{2}=\pi rg$.",
        r"El \textbf{área total} suma la base circular: $A_T=\pi r^2+\pi rg=\pi r(r+g)$.",
        r"Si no se conoce la generatriz, se calcula primero con Pitágoras.",
    ],
    definiciones=[dict(titulo="Área del cono", contenido=r"A_L=\pi rg\qquad A_T=\pi r^2+\pi rg=\pi r(r+g)")],
    pasos=[
        r"Calcula $g$ si no está dada.",
        r"Calcula $A_L=\pi rg$ y $A_B=\pi r^2$.",
        r"Suma para el área total; deja el resultado con $\pi$ o aproxima.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el área total de un cono de radio $3$ cm y generatriz $5$ cm.",
             pasos=[r"$A_B=9\pi$ y $A_L=\pi\cdot3\cdot5=15\pi$.", r"$9\pi+15\pi=24\pi$."],
             resultado=r"$A_T=\ro{24\pi}\approx75{,}4$ cm$^2$"),
        dict(enunciado=r"Calcula el área total de un cono de radio $6$ cm y altura $8$ cm.",
             pasos=[r"$g=10$.", r"$A_T=36\pi+60\pi=96\pi$."],
             resultado=r"$A_T=\ro{96\pi}$ cm$^2$"),
        dict(enunciado=r"¿Cuánto papel se necesita para un gorro de cumpleaños cónico de radio $5$ cm y generatriz $20$ cm (sin base)?",
             pasos=[r"Solo superficie lateral: $\pi\cdot5\cdot20=100\pi$."],
             resultado=r"\ro{$100\pi\approx314$ cm$^2$}"),
    ],
    error_frecuente=r"Usar la altura en lugar de la generatriz en $\pi rg$.",
    consejo=r"Pregúntate si el problema incluye la base: un gorro o un cucurucho no la tienen.",
)

B["1M-GEO-CONO-05"] = dict(
    objetivo="Calcular el volumen del cono.",
    explicacion=[
        r"Así como la pirámide es un tercio del prisma, el \textbf{cono} es un tercio del \textbf{cilindro} de igual base y "
        r"altura: $V=\dfrac{\pi r^2h}{3}$.",
        r"Para el volumen se usa la \textbf{altura}, no la generatriz. Si el dato es la generatriz, primero se calcula la "
        r"altura con Pitágoras.",
    ],
    definiciones=[dict(titulo="Volumen del cono", contenido=r"V=\dfrac{\pi r^2h}{3}")],
    pasos=[
        r"Obtén $r$ y $h$ (con Pitágoras si es necesario).",
        r"Calcula $\pi r^2h$.",
        r"Divide por $3$.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el volumen de un cono de radio $3$ cm y altura $4$ cm.",
             pasos=[r"$\dfrac{\pi\cdot9\cdot4}{3}=12\pi$."],
             resultado=r"$V=\ro{12\pi}\approx37{,}7$ cm$^3$"),
        dict(enunciado=r"Calcula el volumen de un cono de generatriz $10$ cm y radio $6$ cm.",
             pasos=[r"$h=\sqrt{100-36}=8$.", r"$V=\dfrac{\pi\cdot36\cdot8}{3}=96\pi$."],
             resultado=r"$V=\ro{96\pi}$ cm$^3$"),
        dict(enunciado=r"¿Cuántos conos de radio $2$ cm y altura $6$ cm se llenan con el agua de un cilindro de igual radio y altura?",
             pasos=[r"El cilindro tiene el triple del volumen del cono."],
             resultado=r"\ro{$3$ conos}"),
    ],
    error_frecuente=r"Calcular el volumen con la generatriz: con $g=10$ en vez de $h=8$ el resultado queda mayor.",
    consejo=r"Cono y pirámide: «base por altura, dividido por tres».",
)

B["1M-GEO-CONO-06"] = dict(
    objetivo="Calcular volumen y área de cuerpos compuestos con pirámides, conos y cilindros.",
    explicacion=[
        r"Silos, lápices, conos de helado y casas con techo son \textbf{cuerpos compuestos}: se descomponen en cuerpos "
        r"conocidos.",
        r"Los volúmenes de las partes se \textbf{suman}, o se \textbf{restan} si hay un hueco. Para el área exterior, solo se "
        r"suman las superficies que quedan a la vista: la cara donde se pegan dos partes no se cuenta.",
    ],
    definiciones=[dict(titulo="Cuerpos compuestos", contenido=r"V=V_1+V_2\qquad A_{\text{ext}}=\text{superficies a la vista}")],
    pasos=[
        r"Separa el cuerpo en partes conocidas.",
        r"Calcula el volumen (o área visible) de cada parte.",
        r"Suma o resta según corresponda.",
    ],
    ejemplos=[
        dict(enunciado=r"Un silo es un cilindro de radio $3$ m y altura $10$ m con un techo cónico de $4$ m de altura. Calcula su volumen.",
             pasos=[r"Cilindro: $\pi\cdot9\cdot10=90\pi$.", r"Cono: $\dfrac{\pi\cdot9\cdot4}{3}=12\pi$.", r"Total: $102\pi$."],
             resultado=r"$V=\ro{102\pi}\approx320{,}4$ m$^3$"),
        dict(enunciado=r"A un cilindro se le quita un cono de igual base y altura. ¿Qué fracción del cilindro queda?",
             pasos=[r"El cono es $\dfrac13$ del cilindro.", r"Queda $1-\dfrac13$."],
             resultado=r"queda $\ro{\dfrac{2}{3}}$ del cilindro"),
        dict(enunciado=r"Un helado es un cono de radio $3$ cm y altura $10$ cm con una semiesfera de radio $3$ cm encima. Calcula su volumen.",
             pasos=[r"Cono: $\dfrac{\pi\cdot9\cdot10}{3}=30\pi$.", r"Semiesfera: $\dfrac12\cdot\dfrac43\pi\cdot27=18\pi$.", r"Total: $48\pi$."],
             resultado=r"$V=\ro{48\pi}\approx150{,}8$ cm$^3$"),
    ],
    error_frecuente=r"Sumar las áreas totales de las partes: la base del cono pegada al cilindro no está a la vista.",
    consejo=r"Haz un dibujo y colorea solo lo que se ve desde afuera.",
)
