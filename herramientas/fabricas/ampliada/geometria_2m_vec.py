"""Teoría ampliada 2M-GEO-VEC (Vectores)."""

CONTENIDO = "2M-GEO-VEC"
CARPETA = "contenido/geometria/2M/vec"

B = {}

B["2M-GEO-VEC-01"] = dict(
    objetivo="Distinguir magnitudes escalares y vectoriales.",
    explicacion=[
        r"Una magnitud \textbf{escalar} queda determinada por un número y su unidad: temperatura, masa, tiempo, área, rapidez.",
        r"Una magnitud \textbf{vectorial} necesita además una \textbf{dirección} y un \textbf{sentido}: desplazamiento, "
        r"velocidad, fuerza. Se representa con una flecha cuya longitud indica el \textbf{módulo}.",
        r"Para decidir, pregúntate si tiene sentido preguntar «¿hacia dónde?».",
    ],
    definiciones=[dict(titulo="Magnitudes", contenido=r"\text{escalar: número y unidad}\qquad\text{vector: módulo, dirección y sentido}")],
    pasos=[
        r"Lee la magnitud.",
        r"Pregúntate si depende de hacia dónde.",
        r"Clasifícala.",
    ],
    ejemplos=[
        dict(enunciado=r"Clasifica: «camina $3$ cuadras».",
             pasos=[r"No dice hacia dónde."],
             resultado=r"\ro{escalar}"),
        dict(enunciado=r"Clasifica: «camina $3$ cuadras hacia el norte».",
             pasos=[r"Tiene módulo, dirección (norte-sur) y sentido (norte)."],
             resultado=r"\ro{vectorial}"),
        dict(enunciado=r"Clasifica: la masa de una mochila ($5$ kg) y su peso ($49$ N hacia abajo).",
             pasos=[r"La masa no tiene dirección; el peso es una fuerza."],
             resultado=r"masa \ro{escalar}, peso \ro{vectorial}"),
    ],
    error_frecuente=r"Confundir rapidez (escalar) con velocidad (vectorial).",
    consejo=r"Si cambiar «hacia dónde» cambia el efecto, es un vector.",
)

B["2M-GEO-VEC-02"] = dict(
    objetivo="Calcular las componentes y el módulo de un vector.",
    explicacion=[
        r"Un vector $\overrightarrow{AB}$ es un segmento dirigido de origen $A$ y extremo $B$. Tiene \textbf{módulo} (su "
        r"longitud), \textbf{dirección} (la recta que lo contiene) y \textbf{sentido} (de $A$ hacia $B$).",
        r"Sus componentes se calculan como \textbf{extremo menos origen}. El módulo se obtiene con el teorema de Pitágoras, "
        r"porque las componentes son los catetos de un triángulo rectángulo.",
    ],
    definiciones=[dict(titulo="Componentes y módulo", contenido=r"\overrightarrow{AB}=(x_B-x_A,\ y_B-y_A)\qquad |(a,b)|=\sqrt{a^2+b^2}")],
    pasos=[
        r"Resta las coordenadas: extremo menos origen.",
        r"Eleva al cuadrado cada componente y suma.",
        r"Calcula la raíz.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\overrightarrow{AB}$ y su módulo, con $A(1,2)$ y $B(4,6)$.",
             pasos=[r"$(4-1,\ 6-2)=(3,4)$.", r"$\sqrt{9+16}=5$."],
             resultado=r"$\overrightarrow{AB}=\ro{(3,4)}$, módulo $\ro{5}$"),
        dict(enunciado=r"Calcula el módulo de $\vec v=(-6,8)$.",
             pasos=[r"$\sqrt{36+64}=\sqrt{100}$."],
             resultado=r"$|\vec v|=\ro{10}$"),
        dict(enunciado=r"Si $\overrightarrow{AB}=(2,-5)$ y $A(3,1)$, ¿cuáles son las coordenadas de $B$?",
             pasos=[r"$B=A+\overrightarrow{AB}=(3+2,\ 1-5)$."],
             resultado=r"$B\ro{(5,-4)}$"),
    ],
    error_frecuente=r"Restar origen menos extremo: se obtiene el vector opuesto.",
    consejo=r"El módulo nunca es negativo, aunque las componentes lo sean.",
)

B["2M-GEO-VEC-03"] = dict(
    objetivo="Sumar vectores en forma gráfica y por componentes.",
    explicacion=[
        r"Para sumar dos vectores se suman sus componentes correspondientes.",
        r"Gráficamente, con la \textbf{regla del triángulo} se pone el origen del segundo vector en el extremo del primero; la "
        r"suma va del origen del primero al extremo del segundo. Con la \textbf{regla del paralelogramo}, ambos vectores "
        r"parten del mismo punto y la suma es la diagonal.",
        r"La adición es conmutativa y asociativa, y además $\overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{AC}$.",
    ],
    definiciones=[dict(titulo="Adición", contenido=r"(a,b)+(c,d)=(a+c,\ b+d)")],
    pasos=[
        r"Escribe ambos vectores en componentes.",
        r"Suma primeras con primeras y segundas con segundas.",
        r"Si se pide, calcula el módulo de la suma.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $(2,3)+(4,-1)$.",
             pasos=[r"$(2+4,\ 3-1)$."],
             resultado=r"$\ro{(6,2)}$"),
        dict(enunciado=r"Si $\overrightarrow{AB}=(2,5)$ y $\overrightarrow{BC}=(4,-1)$, calcula $\overrightarrow{AC}$.",
             pasos=[r"$\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{BC}$."],
             resultado=r"$\ro{(6,4)}$"),
        dict(enunciado=r"Una persona camina $3$ km al este y luego $4$ km al norte. ¿A qué distancia queda del punto de partida?",
             pasos=[r"$(3,0)+(0,4)=(3,4)$.", r"$|(3,4)|=5$."],
             resultado=r"a $\ro{5}$ km"),
    ],
    error_frecuente=r"Sumar los módulos: $|\vec u+\vec v|$ en general no es $|\vec u|+|\vec v|$.",
    consejo=r"Encadena flechas: punta con cola.",
)

B["2M-GEO-VEC-04"] = dict(
    objetivo="Restar vectores y usar la resta para calcular distancias.",
    explicacion=[
        r"Restar un vector es sumar su \textbf{opuesto}: $\vec u-\vec v=\vec u+(-\vec v)$, donde $-\vec v$ tiene el mismo "
        r"módulo y dirección que $\vec v$ pero sentido contrario.",
        r"Con vectores posición, $\overrightarrow{AB}=\vec b-\vec a$, y la distancia entre $A$ y $B$ es $|\vec b-\vec a|$. En "
        r"un paralelogramo de lados $\vec u$ y $\vec v$, las diagonales son $\vec u+\vec v$ y $\vec u-\vec v$.",
    ],
    definiciones=[dict(titulo="Sustracción", contenido=r"(a,b)-(c,d)=(a-c,\ b-d)\qquad\overrightarrow{AB}=\vec b-\vec a")],
    pasos=[
        r"Escribe los vectores en componentes.",
        r"Resta componente a componente.",
        r"Para distancias, calcula el módulo.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $(7,3)-(2,5)$.",
             pasos=[r"$(7-2,\ 3-5)$."],
             resultado=r"$\ro{(5,-2)}$"),
        dict(enunciado=r"Calcula la distancia entre $A(1,5)$ y $B(4,1)$.",
             pasos=[r"$\vec b-\vec a=(3,-4)$.", r"$\sqrt{9+16}=5$."],
             resultado=r"$\ro{5}$"),
        dict(enunciado=r"En un paralelogramo de lados $\vec u=(4,1)$ y $\vec v=(1,3)$, calcula sus diagonales.",
             pasos=[r"$\vec u+\vec v=(5,4)$ y $\vec u-\vec v=(3,-2)$."],
             resultado=r"$\ro{(5,4)}$ y $\ro{(3,-2)}$"),
    ],
    error_frecuente=r"Pensar que la resta es conmutativa: $\vec v-\vec u=-(\vec u-\vec v)$.",
    consejo=r"$\vec u-\vec v$ es el vector que va de la punta de $\vec v$ a la de $\vec u$.",
)

B["2M-GEO-VEC-05"] = dict(
    objetivo="Multiplicar un vector por un escalar y reconocer vectores paralelos.",
    explicacion=[
        r"Al multiplicar $\vec v$ por un número $k$, el módulo se multiplica por $|k|$, la dirección se mantiene y el sentido "
        r"se invierte si $k<0$.",
        r"Dos vectores no nulos son \textbf{paralelos} si uno es múltiplo del otro; en componentes, $(a,b)\parallel(c,d)$ si "
        r"$ad=bc$. Tres puntos están alineados si dos de los vectores que forman son paralelos.",
    ],
    definiciones=[dict(titulo="Producto por escalar", contenido=r"k(a,b)=(ka,\ kb)\qquad |k\vec v|=|k|\,|\vec v|\qquad (a,b)\parallel(c,d)\Leftrightarrow ad=bc")],
    pasos=[
        r"Multiplica cada componente por $k$.",
        r"Para el paralelismo, plantea $ad=bc$.",
        r"Resuelve o concluye.",
    ],
    ejemplos=[
        dict(enunciado=r"Si $\vec v=(-3,4)$, calcula $3\vec v$ y $-2\vec v$.",
             pasos=[r"$(3\cdot(-3),\ 3\cdot4)$ y $(-2\cdot(-3),\ -2\cdot4)$."],
             resultado=r"$3\vec v=\ro{(-9,12)}$ y $-2\vec v=\ro{(6,-8)}$"),
        dict(enunciado=r"Calcula $m$ para que $(m,4)$ sea paralelo a $(3,6)$.",
             pasos=[r"$6m=4\cdot3\Rightarrow m=2$."],
             resultado=r"$m=\ro{2}$"),
        dict(enunciado=r"¿Están alineados $A(1,1)$, $B(3,4)$ y $C(7,10)$?",
             pasos=[r"$\overrightarrow{AB}=(2,3)$ y $\overrightarrow{AC}=(6,9)=3(2,3)$."],
             resultado=r"\ro{sí}"),
    ],
    error_frecuente=r"Multiplicar solo una componente por el escalar.",
    consejo=r"Si las componentes son proporcionales, los vectores son paralelos.",
)

B["2M-GEO-VEC-06"] = dict(
    objetivo="Calcular el vector unitario en la dirección de un vector.",
    explicacion=[
        r"Dividir un vector por $k\neq0$ es multiplicarlo por $\dfrac1k$. Si se divide un vector no nulo por su módulo, se "
        r"obtiene el \textbf{vector unitario}: tiene módulo $1$ y la misma dirección y sentido.",
        r"Los vectores unitarios canónicos son $\vec e_1=(1,0)$ y $\vec e_2=(0,1)$. Para obtener un vector de módulo dado "
        r"$m$ en cierta dirección, se multiplica el unitario por $m$.",
    ],
    definiciones=[dict(titulo="Vector unitario", contenido=r"\vec e=\dfrac{\vec v}{|\vec v|}\qquad |\vec e|=1")],
    pasos=[
        r"Calcula $|\vec v|$.",
        r"Divide cada componente por el módulo.",
        r"Si se pide otro módulo, multiplica el unitario.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el vector unitario de $\vec v=(6,8)$.",
             pasos=[r"$|\vec v|=10$.", r"$\left(\dfrac6{10},\dfrac8{10}\right)$."],
             resultado=r"$\vec e=\ro{(0{,}6;\ 0{,}8)}$"),
        dict(enunciado=r"Encuentra un vector de módulo $15$ en la dirección de $(3,4)$.",
             pasos=[r"Unitario: $\left(\dfrac35,\dfrac45\right)$.", r"$15\cdot\left(\dfrac35,\dfrac45\right)$."],
             resultado=r"$\ro{(9,12)}$"),
        dict(enunciado=r"¿Es unitario $\vec u=\left(\dfrac12,\dfrac12\right)$?",
             pasos=[r"$|\vec u|=\sqrt{\dfrac14+\dfrac14}=\dfrac{\sqrt2}{2}\neq1$."],
             resultado=r"\ro{no}"),
    ],
    error_frecuente=r"Dividir por la suma de las componentes en lugar del módulo.",
    consejo=r"Comprueba que el unitario tenga módulo $1$.",
)

B["2M-GEO-VEC-07"] = dict(
    objetivo="Expresar un vector como combinación lineal de otros.",
    explicacion=[
        r"Un vector $\vec w$ es \textbf{combinación lineal} de $\vec u$ y $\vec v$ si existen números $k$ y $m$ tales que "
        r"$\vec w=k\vec u+m\vec v$.",
        r"Todo vector del plano es combinación lineal de $\vec e_1$ y $\vec e_2$: $(a,b)=a\vec e_1+b\vec e_2$. También lo es "
        r"de dos vectores cualesquiera que no sean paralelos; para hallar los coeficientes se resuelve un sistema.",
    ],
    definiciones=[dict(titulo="Combinación lineal", contenido=r"\vec w=k\vec u+m\vec v\qquad (a,b)=a\vec e_1+b\vec e_2")],
    pasos=[
        r"Plantea $\vec w=k\vec u+m\vec v$ en componentes.",
        r"Iguala componentes: se obtiene un sistema.",
        r"Resuelve y comprueba.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $2(2,-1)-3(-3,4)$.",
             pasos=[r"$(4,-2)+(9,-12)$."],
             resultado=r"$\ro{(13,-14)}$"),
        dict(enunciado=r"Escribe $(5,4)$ como combinación lineal de $(1,2)$ y $(2,1)$.",
             pasos=[r"$k+2m=5$ y $2k+m=4$.", r"$k=1$, $m=2$."],
             resultado=r"$(5,4)=\ro{1}\cdot(1,2)+\ro{2}\cdot(2,1)$"),
        dict(enunciado=r"Escribe $(-3,7)$ con los vectores canónicos.",
             pasos=[r"Las componentes son los coeficientes."],
             resultado=r"$\ro{-3\vec e_1+7\vec e_2}$"),
    ],
    error_frecuente=r"Intentar escribir un vector con dos vectores paralelos: solo se obtienen vectores de esa dirección.",
    consejo=r"Comprueba reemplazando los coeficientes.",
)

B["2M-GEO-VEC-08"] = dict(
    objetivo="Resolver problemas de desplazamientos, velocidades y fuerzas con vectores.",
    explicacion=[
        r"Desplazamientos, velocidades y fuerzas se suman como vectores. La \textbf{resultante} es la suma de todos. Un "
        r"cuerpo está en \textbf{equilibrio} si la resultante es el vector nulo; la fuerza que lo equilibra es la opuesta de "
        r"la resultante.",
        r"Una velocidad constante $\vec v$ durante un tiempo $t$ produce el desplazamiento $t\vec v$.",
    ],
    definiciones=[dict(titulo="Resultante", contenido=r"\vec F_R=\vec F_1+\vec F_2+\cdots\qquad\text{equilibrio: }\vec F_R=\vec 0")],
    pasos=[
        r"Escribe cada vector en componentes.",
        r"Suma para obtener la resultante.",
        r"Interpreta su módulo o su opuesto.",
    ],
    ejemplos=[
        dict(enunciado=r"Sobre un cuerpo actúan $\vec F_1=(5,2)$ y $\vec F_2=(-1,4)$ N. Calcula la resultante y la fuerza que lo equilibra.",
             pasos=[r"$\vec F_R=(4,6)$.", r"Equilibrio: el opuesto."],
             resultado=r"$\vec F_R=\ro{(4,6)}$; se equilibra con $\ro{(-4,-6)}$"),
        dict(enunciado=r"Un nadador avanza a $(0,3)$ m/s y la corriente lo arrastra a $(4,0)$ m/s. ¿Cuál es su rapidez real?",
             pasos=[r"$(0,3)+(4,0)=(4,3)$.", r"$\sqrt{16+9}=5$."],
             resultado=r"$\ro{5}$ m/s"),
        dict(enunciado=r"Un dron vuela con velocidad $(2,-1)$ km/min durante $5$ minutos desde $(1,3)$. ¿Dónde termina?",
             pasos=[r"Desplazamiento: $5(2,-1)=(10,-5)$.", r"$(1,3)+(10,-5)$."],
             resultado=r"en $\ro{(11,-2)}$"),
    ],
    error_frecuente=r"Sumar los módulos de las fuerzas para obtener la resultante.",
    consejo=r"Dibuja las flechas encadenadas para verificar el resultado.",
)
