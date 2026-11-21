"""Teoría ampliada 4M-GEO-ANAL (Geometría analítica)."""

CONTENIDO = "4M-GEO-ANAL"
CARPETA = "contenido/geometria/4M/anal"

B = {}

B["4M-GEO-ANAL-01"] = dict(
    objetivo="Calcular la distancia entre dos puntos del plano.",
    explicacion=[
        r"La distancia entre $P(x_1,y_1)$ y $Q(x_2,y_2)$ es la hipotenusa de un triángulo rectángulo cuyos catetos son la "
        r"diferencia horizontal $|x_2-x_1|$ y la diferencia vertical $|y_2-y_1|$. Por el teorema de Pitágoras se obtiene la "
        r"fórmula.",
        r"Como las diferencias se elevan al cuadrado, el orden de resta no importa. Si los puntos están en una misma recta "
        r"horizontal o vertical, basta restar la coordenada que cambia.",
    ],
    definiciones=[dict(titulo="Distancia", contenido=r"d(P,Q)=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}")],
    pasos=[
        r"Resta las abscisas y las ordenadas.",
        r"Eleva al cuadrado y suma.",
        r"Saca la raíz y simplifica.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula la distancia entre $A(-1,-2)$ y $B(5,6)$.",
             pasos=[r"Diferencias: $6$ y $8$.", r"$\sqrt{36+64}=\sqrt{100}$."],
             resultado=r"$\ro{10}$"),
        dict(enunciado=r"Calcula la distancia entre $(2,-5)$ y $(2,4)$.",
             pasos=[r"Misma abscisa: segmento vertical.", r"$|4-(-5)|$."],
             resultado=r"$\ro{9}$"),
        dict(enunciado=r"¿Es isósceles el triángulo de vértices $A(0,0)$, $B(4,0)$ y $C(2,5)$?",
             pasos=[r"$AC=\sqrt{4+25}=\sqrt{29}$; $BC=\sqrt{4+25}=\sqrt{29}$."],
             resultado=r"\ro{sí}: $AC=BC$"),
    ],
    error_frecuente=r"Restar dentro de la raíz sin elevar al cuadrado, o sumar las coordenadas.",
    consejo=r"Dibuja el triángulo rectángulo: los catetos son las diferencias de coordenadas.",
)

B["4M-GEO-ANAL-02"] = dict(
    objetivo="Calcular el punto medio de un segmento y un extremo desconocido.",
    explicacion=[
        r"El punto medio de $\overline{AB}$ está a la misma distancia de ambos extremos, por lo que cada coordenada es el "
        r"\textbf{promedio} de las coordenadas de $A$ y $B$.",
        r"Si se conocen un extremo $A$ y el punto medio $M$, el otro extremo se obtiene «avanzando lo mismo» desde $M$: "
        r"$B=(2x_M-x_1,\ 2y_M-y_1)$.",
    ],
    definiciones=[dict(titulo="Punto medio", contenido=r"M=\left(\dfrac{x_1+x_2}{2},\ \dfrac{y_1+y_2}{2}\right)")],
    pasos=[
        r"Suma las abscisas y divide por $2$.",
        r"Suma las ordenadas y divide por $2$.",
        r"Para un extremo desconocido, despeja de la misma fórmula.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el punto medio entre $A(2,1)$ y $B(8,5)$.",
             pasos=[r"$\left(\dfrac{2+8}{2},\ \dfrac{1+5}{2}\right)$."],
             resultado=r"$M=\ro{(5,3)}$"),
        dict(enunciado=r"$M(3,-1)$ es el punto medio de $\overline{AB}$ y $A(1,4)$. Encuentra $B$.",
             pasos=[r"$x_B=2\cdot3-1$; $y_B=2\cdot(-1)-4$."],
             resultado=r"$B=\ro{(5,-6)}$"),
        dict(enunciado=r"Las diagonales de un paralelogramo $ABCD$ se cortan en su punto medio. Con $A(0,0)$ y $C(6,4)$, ¿dónde se cortan?",
             pasos=[r"Punto medio de $\overline{AC}$."],
             resultado=r"en $\ro{(3,2)}$"),
    ],
    error_frecuente=r"Restar las coordenadas en lugar de sumarlas.",
    consejo=r"Comprueba que $M$ quede entre $A$ y $B$ en el dibujo.",
)

B["4M-GEO-ANAL-03"] = dict(
    objetivo="Calcular perímetros y áreas de figuras en el plano cartesiano.",
    explicacion=[
        r"El perímetro de un polígono es la suma de las distancias entre vértices consecutivos.",
        r"Para el área conviene usar una base horizontal o vertical, cuya longitud y altura se leen directamente. Si no la "
        r"hay, se encierra la figura en un rectángulo y se restan los triángulos que sobran, o se usa la fórmula de Gauss con "
        r"las coordenadas de los vértices.",
    ],
    definiciones=[dict(titulo="Área de un triángulo (Gauss)", contenido=r"A=\dfrac12\left|x_1(y_2-y_3)+x_2(y_3-y_1)+x_3(y_1-y_2)\right|")],
    pasos=[
        r"Grafica los vértices.",
        r"Busca una base horizontal o vertical; si no hay, usa Gauss.",
        r"Calcula y escribe las unidades cuadradas.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el área del triángulo $A(1,1)$, $B(6,1)$, $C(3,5)$.",
             pasos=[r"Base horizontal $\overline{AB}=5$.", r"Altura: $5-1=4$; $\dfrac{5\cdot4}{2}$."],
             resultado=r"$\ro{10}$ u$^2$"),
        dict(enunciado=r"Calcula el área del triángulo de vértices $(1,2)$, $(5,4)$, $(2,7)$.",
             pasos=[r"$\dfrac12|1(4-7)+5(7-2)+2(2-4)|=\dfrac12|-3+25-4|$."],
             resultado=r"$\ro{9}$ u$^2$"),
        dict(enunciado=r"Calcula el perímetro del triángulo $A(0,0)$, $B(3,0)$, $C(3,4)$.",
             pasos=[r"$AB=3$, $BC=4$, $AC=\sqrt{9+16}=5$."],
             resultado=r"$\ro{12}$ u"),
    ],
    error_frecuente=r"Olvidar el valor absoluto en la fórmula de Gauss y obtener un área negativa.",
    consejo=r"Un dibujo rápido muestra si hay una base cómoda.",
)

B["4M-GEO-ANAL-04"] = dict(
    objetivo="Escribir e interpretar la ecuación de la circunferencia.",
    explicacion=[
        r"Un punto $(x,y)$ está en la circunferencia de centro $(h,k)$ y radio $r$ si su distancia al centro es $r$. Al "
        r"escribir esa distancia y elevar al cuadrado se obtiene la \textbf{ecuación ordinaria}.",
        r"Al desarrollarla queda la \textbf{forma general} $x^2+y^2+Dx+Ey+F=0$. Para volver a la ordinaria y leer centro y "
        r"radio, se completan cuadrados en $x$ y en $y$.",
    ],
    definiciones=[dict(titulo="Circunferencia", contenido=r"(x-h)^2+(y-k)^2=r^2")],
    pasos=[
        r"Identifica centro y radio (o completa cuadrados).",
        r"Escribe la ecuación con signos contrarios a las coordenadas del centro.",
        r"Eleva el radio al cuadrado.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe la ecuación de la circunferencia de centro $(2,1)$ y radio $4$.",
             pasos=[r"$h=2$, $k=1$, $r^2=16$."],
             resultado=r"$\ro{(x-2)^2+(y-1)^2=16}$"),
        dict(enunciado=r"Determina centro y radio de $x^2+y^2-6x+4y-12=0$.",
             pasos=[r"$(x^2-6x+9)+(y^2+4y+4)=12+9+4$.", r"$(x-3)^2+(y+2)^2=25$."],
             resultado=r"centro $\ro{(3,-2)}$, radio $\ro{5}$"),
        dict(enunciado=r"¿Pertenece el punto $(5,4)$ a la circunferencia $(x-2)^2+(y-1)^2=16$?",
             pasos=[r"$(5-2)^2+(4-1)^2=9+9=18\neq16$."],
             resultado=r"\ro{no}: está fuera, porque $18>16$"),
    ],
    error_frecuente=r"Escribir el radio sin elevarlo al cuadrado, o con el signo del centro sin cambiar.",
    consejo=r"Para comprobar, reemplaza un punto conocido.",
)

B["4M-GEO-ANAL-05"] = dict(
    objetivo="Resolver problemas de contexto con geometría analítica.",
    explicacion=[
        r"Mapas, antenas, aspersores, terrenos y recorridos se modelan en el plano cartesiano.",
        r"La \textbf{distancia} mide recorridos en línea recta; el \textbf{punto medio} da el lugar equidistante entre dos "
        r"puntos; y la \textbf{circunferencia} describe los puntos a una distancia fija de un centro. Un punto está dentro "
        r"de la zona de alcance si su distancia al centro es menor o igual que el radio.",
    ],
    definiciones=[dict(titulo="Zona de alcance", contenido=r"(x-h)^2+(y-k)^2\le r^2")],
    pasos=[
        r"Ubica los datos en el plano.",
        r"Elige la herramienta: distancia, punto medio o circunferencia.",
        r"Calcula e interpreta con unidades.",
    ],
    ejemplos=[
        dict(enunciado=r"En un mapa con cuadrícula de $1$ km, una casa está en $(2,1)$ y el colegio en $(5,5)$. ¿Qué distancia en línea recta los separa?",
             pasos=[r"$\sqrt{3^2+4^2}=5$."],
             resultado=r"$\ro{5}$ km"),
        dict(enunciado=r"Una antena en $(0,0)$ tiene alcance de $10$ km. ¿Recibe señal una casa en $(6,7)$?",
             pasos=[r"$6^2+7^2=85\le100$."],
             resultado=r"\ro{sí}"),
        dict(enunciado=r"Dos amigos viven en $(1,3)$ y $(7,9)$ y quieren juntarse en un punto a igual distancia de ambos, sobre la recta que los une. ¿Dónde?",
             pasos=[r"Punto medio: $\left(\dfrac{1+7}{2},\dfrac{3+9}{2}\right)$."],
             resultado=r"en $\ro{(4,6)}$"),
    ],
    error_frecuente=r"Comparar la suma de cuadrados con $r$ en lugar de $r^2$.",
    consejo=r"Dibuja la situación antes de calcular.",
)
