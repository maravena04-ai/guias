"""Teoría ampliada 3M-NUM-COMP (Números complejos)."""

CONTENIDO = "3M-NUM-COMP"
CARPETA = "contenido/numeros/3M/complejos"

B = {}

B["3M-NUM-COMP-01"] = dict(
    objetivo="Comprender la unidad imaginaria y escribir raíces cuadradas de números negativos.",
    explicacion=[
        r"La ecuación $x^2+1=0$ no tiene solución real, porque el cuadrado de un número real nunca es negativo. Para "
        r"resolverla se amplía el sistema numérico definiendo la \textbf{unidad imaginaria} $i$, con $i^2=-1$.",
        r"Así, toda raíz cuadrada de un número negativo se escribe con $i$: $\sqrt{-a}=\sqrt a\cdot i$, para $a>0$.",
        r"Atención: la propiedad $\sqrt a\cdot\sqrt b=\sqrt{ab}$ \textbf{no} vale si ambos son negativos. Primero se escribe "
        r"cada raíz con $i$ y después se multiplica.",
    ],
    definiciones=[dict(titulo="Unidad imaginaria", contenido=r"i^2=-1\qquad\sqrt{-a}=\sqrt{a}\cdot i\quad(a>0)")],
    pasos=[
        r"Separa el signo: $\sqrt{-a}=\sqrt a\cdot\sqrt{-1}$.",
        r"Reemplaza $\sqrt{-1}$ por $i$.",
        r"Simplifica la raíz real.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe $\sqrt{-49}$ usando $i$.",
             pasos=[r"$\sqrt{49}\cdot i$."],
             resultado=r"$\ro{7i}$"),
        dict(enunciado=r"Escribe $\sqrt{-12}$ usando $i$.",
             pasos=[r"$\sqrt{4\cdot3}\,i=2\sqrt3\,i$."],
             resultado=r"$\ro{2\sqrt3\,i}$"),
        dict(enunciado=r"Calcula $\sqrt{-4}\cdot\sqrt{-9}$.",
             pasos=[r"$2i\cdot3i=6i^2=6\cdot(-1)$.", r"No se puede escribir $\sqrt{36}=6$: el signo sería incorrecto."],
             resultado=r"$\ro{-6}$"),
    ],
    error_frecuente=r"Multiplicar $\sqrt{-4}\cdot\sqrt{-9}=\sqrt{36}=6$: se pierde el signo.",
    consejo=r"Saca siempre la $i$ antes de operar.",
)

B["3M-NUM-COMP-02"] = dict(
    objetivo="Calcular potencias de la unidad imaginaria.",
    explicacion=[
        r"Las potencias de $i$ se repiten cada cuatro: $i^1=i$, $i^2=-1$, $i^3=i^2\cdot i=-i$ e $i^4=(i^2)^2=1$. Desde $i^5$ "
        r"el ciclo vuelve a empezar.",
        r"Por eso, para calcular $i^n$ se divide $n$ por $4$ y solo importa el \textbf{resto}: $i^n=i^r$. Para exponentes "
        r"negativos se usa $i^{-1}=\dfrac1i=-i$.",
    ],
    definiciones=[dict(titulo="Ciclo de potencias", contenido=r"i^1=i\qquad i^2=-1\qquad i^3=-i\qquad i^4=1\qquad i^n=i^{\,r},\ r=n\bmod4")],
    pasos=[
        r"Divide el exponente por $4$.",
        r"Toma el resto $r$.",
        r"Reemplaza por $i^r$ (si $r=0$, vale $1$).",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $i^{23}$.",
             pasos=[r"$23=4\cdot5+3$: resto $3$."],
             resultado=r"$i^{23}=i^3=\ro{-i}$"),
        dict(enunciado=r"Calcula $i^{100}$.",
             pasos=[r"$100=4\cdot25$: resto $0$; $(i^4)^{25}=1$."],
             resultado=r"$\ro{1}$"),
        dict(enunciado=r"Calcula $i^{-1}$ e $i^{10}+i^{11}$.",
             pasos=[r"$\dfrac1i=\dfrac{i}{i^2}=-i$.", r"$i^{10}=i^2=-1$; $i^{11}=i^3=-i$."],
             resultado=r"$\ro{-i}$ y $\ro{-1-i}$"),
    ],
    error_frecuente=r"Dividir el exponente por $2$ en lugar de por $4$.",
    consejo=r"Cuatro potencias seguidas de $i$ siempre suman $0$.",
)

B["3M-NUM-COMP-03"] = dict(
    objetivo="Reconocer la forma binomial de un complejo y aplicar la igualdad de complejos.",
    explicacion=[
        r"Un número complejo en \textbf{forma binomial} es $z=a+bi$, con $a,b$ reales: $a=\mathrm{Re}(z)$ es la parte real "
        r"y $b=\mathrm{Im}(z)$ es la parte imaginaria (el número que acompaña a $i$, sin la $i$).",
        r"Si $b=0$, $z$ es real; si $a=0$ y $b\neq0$, es \textbf{imaginario puro}.",
        r"Dos complejos son \textbf{iguales} solo si tienen igual parte real e igual parte imaginaria. Una igualdad entre "
        r"complejos da, por lo tanto, dos ecuaciones reales.",
    ],
    definiciones=[dict(titulo="Igualdad", contenido=r"a+bi=c+di\quad\Longleftrightarrow\quad a=c\ \text{ y }\ b=d")],
    pasos=[
        r"Ordena cada lado en la forma $a+bi$.",
        r"Iguala partes reales y partes imaginarias.",
        r"Resuelve las ecuaciones.",
    ],
    ejemplos=[
        dict(enunciado=r"Identifica las partes de $z=-2+5i$.",
             pasos=[r"La parte imaginaria es el coeficiente de $i$."],
             resultado=r"$\mathrm{Re}(z)=\ro{-2}$, $\mathrm{Im}(z)=\ro{5}$"),
        dict(enunciado=r"Encuentra $x$ e $y$ reales si $(x+2)+(y-1)i=5+3i$.",
             pasos=[r"$x+2=5$ y $y-1=3$."],
             resultado=r"$\ro{x=3,\ y=4}$"),
        dict(enunciado=r"¿Para qué valor de $k$ es imaginario puro $z=(k-4)+7i$?",
             pasos=[r"La parte real debe ser $0$: $k-4=0$."],
             resultado=r"$\ro{k=4}$"),
    ],
    error_frecuente=r"Decir que $\mathrm{Im}(-2+5i)=5i$: la parte imaginaria es el número real $5$.",
    consejo=r"Una igualdad de complejos equivale a dos ecuaciones.",
)

B["3M-NUM-COMP-04"] = dict(
    objetivo="Representar números complejos en el plano complejo.",
    explicacion=[
        r"El complejo $z=a+bi$ se representa como el punto $(a,b)$, o como el vector que va del origen a ese punto, en el "
        r"\textbf{plano complejo} (plano de Argand).",
        r"El eje horizontal es el \textbf{eje real} y el vertical el \textbf{eje imaginario}. Los números reales están sobre "
        r"el eje horizontal y los imaginarios puros sobre el vertical.",
    ],
    definiciones=[dict(titulo="Plano complejo", contenido=r"z=a+bi\ \Leftrightarrow\ (a,b)")],
    pasos=[
        r"Identifica $a$ y $b$.",
        r"Ubica $a$ en el eje real y $b$ en el imaginario.",
        r"Marca el punto o dibuja el vector.",
    ],
    ejemplos=[
        dict(enunciado=r"¿En qué cuadrante está $-2+5i$?",
             pasos=[r"Es el punto $(-2,5)$: $x<0$, $y>0$."],
             resultado=r"en el \ro{II cuadrante}"),
        dict(enunciado=r"¿Dónde se ubican $4i$ y $-3$?",
             pasos=[r"$4i=(0,4)$ y $-3=(-3,0)$."],
             resultado=r"$4i$ en el \ro{eje imaginario}; $-3$ en el \ro{eje real}"),
        dict(enunciado=r"¿Qué complejo representa el punto $(1,-6)$?",
             pasos=[r"Primera coordenada: parte real; segunda: parte imaginaria."],
             resultado=r"$\ro{1-6i}$"),
    ],
    error_frecuente=r"Ubicar la parte imaginaria en el eje horizontal.",
    consejo=r"Real a lo ancho, imaginario a lo alto.",
)

B["3M-NUM-COMP-05"] = dict(
    objetivo="Sumar y restar números complejos.",
    explicacion=[
        r"Para sumar o restar complejos se operan las partes reales entre sí y las imaginarias entre sí, como al reducir "
        r"términos semejantes en álgebra.",
        r"Gráficamente, la suma corresponde a la \textbf{regla del paralelogramo}, igual que la suma de vectores. Al restar, "
        r"el signo menos afecta a ambas partes del sustraendo.",
    ],
    definiciones=[dict(titulo="Adición y sustracción", contenido=r"(a+bi)\pm(c+di)=(a\pm c)+(b\pm d)i")],
    pasos=[
        r"Elimina paréntesis, cambiando signos si hay una resta.",
        r"Agrupa partes reales e imaginarias.",
        r"Reduce.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $(3+i)+(1+3i)$.",
             pasos=[r"$(3+1)+(1+3)i$."],
             resultado=r"$\ro{4+4i}$"),
        dict(enunciado=r"Calcula $(-4+7i)-(6-3i)$.",
             pasos=[r"$-4-6+(7+3)i$."],
             resultado=r"$\ro{-10+10i}$"),
        dict(enunciado=r"Calcula $(2+3i)+(1-i)-(4+5i)$.",
             pasos=[r"Reales: $2+1-4=-1$.", r"Imaginarias: $3-1-5=-3$."],
             resultado=r"$\ro{-1-3i}$"),
    ],
    error_frecuente=r"Cambiar el signo solo de la parte real del sustraendo.",
    consejo=r"Trata $i$ como una letra al sumar.",
)

B["3M-NUM-COMP-06"] = dict(
    objetivo="Multiplicar un complejo por un real y por $i$, e interpretar el efecto en el plano.",
    explicacion=[
        r"Multiplicar por un real $k$ multiplica ambas partes: el vector se \textbf{estira o encoge} por $|k|$, y si $k<0$ "
        r"además cambia de sentido.",
        r"Multiplicar por $i$ da $i(a+bi)=ai+bi^2=-b+ai$: el punto $(a,b)$ pasa a $(-b,a)$, lo que corresponde a una "
        r"\textbf{rotación de $90^\circ$} en sentido antihorario. Multiplicar por $i^2=-1$ rota $180^\circ$.",
    ],
    definiciones=[dict(titulo="Producto por real y por $i$", contenido=r"k(a+bi)=ka+kbi\qquad i(a+bi)=-b+ai")],
    pasos=[
        r"Distribuye el factor.",
        r"Reemplaza $i^2=-1$ si aparece.",
        r"Ordena en forma $a+bi$.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $3(1-2i)-2(4+i)$.",
             pasos=[r"$3-6i-8-2i$."],
             resultado=r"$\ro{-5-8i}$"),
        dict(enunciado=r"Calcula $i(2+i)$ e interpreta el resultado.",
             pasos=[r"$2i+i^2=-1+2i$.", r"$(2,1)$ pasó a $(-1,2)$."],
             resultado=r"$\ro{-1+2i}$: rotó $90^\circ$"),
        dict(enunciado=r"Calcula $-1\cdot(2+i)$ e interpreta.",
             pasos=[r"$(2,1)$ pasa a $(-2,-1)$."],
             resultado=r"$\ro{-2-i}$: rotó $180^\circ$, como multiplicar por $i^2$"),
    ],
    error_frecuente=r"Escribir $i(a+bi)=ai+bi$, olvidando que $i\cdot i=-1$.",
    consejo=r"Multiplicar por $i$: intercambia las partes y cambia el signo de la nueva parte real.",
)

B["3M-NUM-COMP-07"] = dict(
    objetivo="Multiplicar números complejos en forma binomial.",
    explicacion=[
        r"Para multiplicar complejos se aplica la propiedad distributiva, como en un producto de binomios, y luego se "
        r"reemplaza $i^2=-1$. El término $bd\,i^2$ pasa a ser real y negativo.",
        r"Los productos notables siguen valiendo: $(a+bi)^2=a^2-b^2+2abi$ y $(a+bi)(a-bi)=a^2+b^2$.",
    ],
    definiciones=[dict(titulo="Multiplicación", contenido=r"(a+bi)(c+di)=(ac-bd)+(ad+bc)i")],
    pasos=[
        r"Multiplica cada término por cada término.",
        r"Reemplaza $i^2$ por $-1$.",
        r"Agrupa partes reales e imaginarias.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $(2+3i)(1+4i)$.",
             pasos=[r"$2+8i+3i+12\az{i^2}$.", r"$2+11i\az{-12}$."],
             resultado=r"$\ro{-10+11i}$"),
        dict(enunciado=r"Calcula $(1+i)^2$.",
             pasos=[r"$1+2i+i^2=1+2i-1$."],
             resultado=r"$\ro{2i}$"),
        dict(enunciado=r"Calcula $(3+4i)(3-4i)$.",
             pasos=[r"Suma por diferencia: $9-16i^2=9+16$."],
             resultado=r"$\ro{25}$, un número real"),
    ],
    error_frecuente=r"Multiplicar parte real con real e imaginaria con imaginaria, como en la suma.",
    consejo=r"Al final, revisa que no quede ningún $i^2$.",
)

B["3M-NUM-COMP-08"] = dict(
    objetivo="Calcular el conjugado de un complejo y usar sus propiedades.",
    explicacion=[
        r"El \textbf{conjugado} de $z=a+bi$ es $\bar z=a-bi$: se cambia el signo de la parte imaginaria. En el plano es el "
        r"reflejo de $z$ respecto del eje real.",
        r"La suma y el producto de un complejo con su conjugado son reales: $z+\bar z=2a$ y $z\cdot\bar z=a^2+b^2$. Además, "
        r"el conjugado de un producto es el producto de los conjugados.",
    ],
    definiciones=[dict(titulo="Conjugado", contenido=r"\bar z=a-bi\qquad z+\bar z=2a\qquad z\cdot\bar z=a^2+b^2")],
    pasos=[
        r"Cambia el signo de la parte imaginaria.",
        r"Si se pide, suma o multiplica con $z$.",
        r"Verifica que el resultado sea real.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe el conjugado de $z=-5+2i$.",
             pasos=[r"Solo cambia el signo de la parte imaginaria."],
             resultado=r"$\bar z=\ro{-5-2i}$"),
        dict(enunciado=r"Si $z=2-3i$, calcula $z+\bar z$ y $z\cdot\bar z$.",
             pasos=[r"$z+\bar z=2\cdot2$.", r"$z\cdot\bar z=2^2+3^2$."],
             resultado=r"$\ro{4}$ y $\ro{13}$"),
        dict(enunciado=r"Calcula $\overline{(1+i)(2-i)}$ y compáralo con $(1-i)(2+i)$.",
             pasos=[r"$(1+i)(2-i)=2-i+2i-i^2=3+i$; su conjugado es $3-i$.", r"$(1-i)(2+i)=2+i-2i-i^2=3-i$."],
             resultado=r"ambos dan $\ro{3-i}$"),
    ],
    error_frecuente=r"Cambiar también el signo de la parte real.",
    consejo=r"$z\cdot\bar z$ es siempre real y no negativo: es el módulo al cuadrado.",
)

B["3M-NUM-COMP-09"] = dict(
    objetivo="Calcular el módulo de un complejo y la distancia entre dos complejos.",
    explicacion=[
        r"El \textbf{módulo} $|z|$ es la distancia de $z$ al origen del plano complejo. Como $a$ y $b$ son los catetos de un "
        r"triángulo rectángulo, se calcula con el teorema de Pitágoras.",
        r"La distancia entre dos complejos $z$ y $w$ es el módulo de su diferencia, $|z-w|$, igual que la distancia entre "
        r"dos puntos.",
    ],
    definiciones=[dict(titulo="Módulo", contenido=r"|z|=\sqrt{a^2+b^2}=\sqrt{z\cdot\bar z}\qquad d(z,w)=|z-w|")],
    pasos=[
        r"Identifica $a$ y $b$ (o resta los complejos para una distancia).",
        r"Calcula $a^2+b^2$.",
        r"Saca la raíz y simplifica.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el módulo de $z=3+4i$.",
             pasos=[r"$\sqrt{9+16}$."],
             resultado=r"$|z|=\ro{5}$"),
        dict(enunciado=r"Calcula $|-2+2i|$.",
             pasos=[r"$\sqrt{4+4}=\sqrt8$."],
             resultado=r"$\ro{2\sqrt2}$"),
        dict(enunciado=r"Calcula la distancia entre $1+2i$ y $4+6i$.",
             pasos=[r"$(4+6i)-(1+2i)=3+4i$.", r"$|3+4i|=5$."],
             resultado=r"$\ro{5}$"),
    ],
    error_frecuente=r"Incluir la $i$ al elevar: $|3+4i|\neq\sqrt{9+16i^2}$.",
    consejo=r"El módulo nunca es negativo.",
)

B["3M-NUM-COMP-10"] = dict(
    objetivo="Dividir números complejos.",
    explicacion=[
        r"Para dividir complejos se amplifica la fracción por el \textbf{conjugado del denominador}. Como "
        r"$(c+di)(c-di)=c^2+d^2$, el denominador se vuelve real y se puede separar el resultado en parte real e imaginaria.",
        r"Es la misma idea que racionalizar un denominador con raíces.",
    ],
    definiciones=[dict(titulo="División", contenido=r"\dfrac{a+bi}{c+di}=\dfrac{(a+bi)(c-di)}{c^2+d^2}")],
    pasos=[
        r"Multiplica numerador y denominador por el conjugado del denominador.",
        r"Calcula el denominador: $c^2+d^2$.",
        r"Desarrolla el numerador y separa en $a+bi$.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\dfrac{5}{1+2i}$.",
             pasos=[r"$\dfrac{5(1-2i)}{(1+2i)(1-2i)}=\dfrac{5-10i}{5}$."],
             resultado=r"$\ro{1-2i}$"),
        dict(enunciado=r"Calcula $\dfrac{3+4i}{1-i}$.",
             pasos=[r"$\dfrac{(3+4i)(1+i)}{2}=\dfrac{3+3i+4i-4}{2}=\dfrac{-1+7i}{2}$."],
             resultado=r"$\ro{-\dfrac12+\dfrac72i}$"),
        dict(enunciado=r"Calcula $\dfrac{2+3i}{i}$.",
             pasos=[r"Conjugado de $i$: $-i$.", r"$\dfrac{(2+3i)(-i)}{1}=-2i-3i^2=3-2i$."],
             resultado=r"$\ro{3-2i}$"),
    ],
    error_frecuente=r"Multiplicar solo el denominador por el conjugado.",
    consejo=r"Comprueba multiplicando el resultado por el denominador.",
)

B["3M-NUM-COMP-11"] = dict(
    objetivo="Calcular el inverso multiplicativo de un complejo.",
    explicacion=[
        r"Todo complejo distinto de $0$ tiene \textbf{inverso multiplicativo}: el número que multiplicado por él da $1$.",
        r"Como $z\cdot\bar z=|z|^2$, se cumple $z\cdot\dfrac{\bar z}{|z|^2}=1$. Por eso el inverso es el conjugado dividido "
        r"por el cuadrado del módulo.",
    ],
    definiciones=[dict(titulo="Inverso", contenido=r"z^{-1}=\dfrac{1}{z}=\dfrac{\bar z}{|z|^2}=\dfrac{a-bi}{a^2+b^2}")],
    pasos=[
        r"Escribe el conjugado.",
        r"Calcula $|z|^2=a^2+b^2$.",
        r"Divide y comprueba que $z\cdot z^{-1}=1$.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el inverso de $3+4i$.",
             pasos=[r"$|z|^2=25$; $\bar z=3-4i$."],
             resultado=r"$\ro{\dfrac{3}{25}-\dfrac{4}{25}i}$"),
        dict(enunciado=r"Calcula el inverso de $i$.",
             pasos=[r"$\bar z=-i$; $|i|^2=1$."],
             resultado=r"$i^{-1}=\ro{-i}$"),
        dict(enunciado=r"Calcula el inverso de $1-i$ y comprueba.",
             pasos=[r"$\dfrac{1+i}{2}$.", r"$(1-i)\cdot\dfrac{1+i}{2}=\dfrac22=1$ \checkmark"],
             resultado=r"$\ro{\dfrac12+\dfrac12i}$"),
    ],
    error_frecuente=r"Pensar que el inverso de $a+bi$ es $\dfrac1a+\dfrac1bi$.",
    consejo=r"El inverso apunta en la dirección del conjugado.",
)

B["3M-NUM-COMP-12"] = dict(
    objetivo="Resolver ecuaciones de primer grado con números complejos.",
    explicacion=[
        r"Las ecuaciones de primer grado se resuelven como en $\mathbb R$: se agrupan los términos con $z$, se factoriza y se "
        r"divide, usando la división de complejos.",
        r"Si aparece $\bar z$, conviene plantear $z=x+yi$, reemplazar e igualar partes reales e imaginarias: se obtiene un "
        r"sistema de ecuaciones reales.",
    ],
    definiciones=[dict(titulo="Estrategias", contenido=r"az=b\Rightarrow z=\dfrac ba\qquad z=x+yi\ \Rightarrow\ \text{igualar partes}")],
    pasos=[
        r"Agrupa los términos con $z$ y factoriza.",
        r"Despeja dividiendo por el complejo que acompaña a $z$.",
        r"Si aparece $\bar z$, usa $z=x+yi$.",
    ],
    ejemplos=[
        dict(enunciado=r"Resuelve $(2+i)z=5$.",
             pasos=[r"$z=\dfrac{5}{2+i}=\dfrac{5(2-i)}{5}$."],
             resultado=r"$\ro{z=2-i}$"),
        dict(enunciado=r"Resuelve $z+3i=2-iz$.",
             pasos=[r"$z+iz=2-3i\Rightarrow z(1+i)=2-3i$.", r"$z=\dfrac{(2-3i)(1-i)}{2}=\dfrac{-1-5i}{2}$."],
             resultado=r"$\ro{z=-\dfrac12-\dfrac52i}$"),
        dict(enunciado=r"Resuelve $z+2\bar z=6-i$.",
             pasos=[r"Con $z=x+yi$: $x+yi+2x-2yi=3x-yi$.", r"$3x=6$ y $-y=-1$."],
             resultado=r"$\ro{z=2+i}$"),
    ],
    error_frecuente=r"Dividir parte real por parte real e imaginaria por imaginaria.",
    consejo=r"Comprueba reemplazando $z$ en la ecuación original.",
)

B["3M-NUM-COMP-13"] = dict(
    objetivo="Resolver ecuaciones cuadráticas con soluciones complejas.",
    explicacion=[
        r"En los reales, una ecuación cuadrática con $\Delta=b^2-4ac<0$ no tiene solución. En los complejos sí: "
        r"$\sqrt\Delta=i\sqrt{|\Delta|}$, y la fórmula general entrega dos soluciones.",
        r"Esas soluciones son siempre \textbf{conjugadas}: $p+qi$ y $p-qi$. Así, toda ecuación cuadrática tiene dos "
        r"soluciones en $\mathbb C$ (contando repeticiones).",
    ],
    definiciones=[dict(titulo="Fórmula general con $\Delta<0$", contenido=r"x=\dfrac{-b\pm i\sqrt{|\Delta|}}{2a}")],
    pasos=[
        r"Calcula $\Delta$.",
        r"Si es negativo, escribe $\sqrt\Delta=i\sqrt{|\Delta|}$.",
        r"Aplica la fórmula y simplifica.",
    ],
    ejemplos=[
        dict(enunciado=r"Resuelve $x^2-2x+5=0$.",
             pasos=[r"$\Delta=4-20=-16$; $\sqrt\Delta=4i$.", r"$x=\dfrac{2\pm4i}{2}$."],
             resultado=r"$\ro{x=1\pm2i}$"),
        dict(enunciado=r"Resuelve $x^2+9=0$.",
             pasos=[r"$x^2=-9\Rightarrow x=\pm\sqrt{-9}$."],
             resultado=r"$\ro{x=\pm3i}$"),
        dict(enunciado=r"Comprueba que $1+2i$ es solución de $x^2-2x+5=0$.",
             pasos=[r"$(1+2i)^2=-3+4i$.", r"$-3+4i-2-4i+5=0$ \checkmark"],
             resultado=r"\ro{sí es solución}"),
    ],
    error_frecuente=r"Concluir «no tiene solución» cuando se trabaja en $\mathbb C$.",
    consejo=r"Si una solución es $p+qi$, la otra es su conjugado.",
)

B["3M-NUM-COMP-14"] = dict(
    objetivo="Resolver problemas usando números complejos.",
    explicacion=[
        r"Aplica los cuatro pasos: \textbf{1)} identificar qué se pregunta, \textbf{2)} identificar los datos útiles, "
        r"\textbf{3)} pensar una estrategia y llevarla a cabo, \textbf{4)} comprobar la solución.",
        r"Los complejos se usan en electricidad (impedancias, que se suman en serie), en física (fuerzas y desplazamientos "
        r"en el plano) y en geometría (rotaciones al multiplicar por $i$).",
    ],
    definiciones=[dict(titulo="Pasos", contenido=r"\text{1) Pregunta.}\ \ \text{2) Datos.}\ \ \text{3) Estrategia.}\ \ \text{4) Comprobación.}")],
    pasos=[
        r"Traduce los datos a números complejos.",
        r"Elige la operación (suma, producto, módulo).",
        r"Calcula, comprueba e interpreta.",
    ],
    ejemplos=[
        dict(enunciado=r"Dos impedancias de un circuito, $Z_1=3+4i$ y $Z_2=1-2i$ (en ohm), están en serie. ¿Cuál es la impedancia total y su módulo?",
             pasos=[r"En serie se suman: $Z=4+2i$.", r"$|Z|=\sqrt{16+4}=2\sqrt5\approx4{,}47$."],
             resultado=r"$\ro{4+2i}$, con módulo $\ro{2\sqrt5}\ \Omega$"),
        dict(enunciado=r"Dos fuerzas se representan con $z_1=2+3i$ y $z_2=4-i$. ¿Qué complejo representa la resultante y cuál es su módulo?",
             pasos=[r"$z=6+2i$.", r"$|z|=\sqrt{40}=2\sqrt{10}\approx6{,}32$."],
             resultado=r"$\ro{6+2i}$, con módulo $\ro{2\sqrt{10}}$"),
        dict(enunciado=r"Un robot está en $3+i$ y gira $90^\circ$ en sentido antihorario en torno al origen. ¿Dónde queda?",
             pasos=[r"Girar $90^\circ$ es multiplicar por $i$: $i(3+i)=3i+i^2$."],
             resultado=r"en $\ro{-1+3i}$"),
    ],
    error_frecuente=r"Sumar los módulos en lugar de los complejos.",
    consejo=r"Dibuja los complejos en el plano para verificar el resultado.",
)
