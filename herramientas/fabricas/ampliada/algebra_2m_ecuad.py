"""Teoría ampliada 2M-ALG-ECUAD (Ecuación cuadrática)."""

CONTENIDO = "2M-ALG-ECUAD"
CARPETA = "contenido/algebra/2M/ecuacion_cuadratica"

B = {}

B["2M-ALG-ECUAD-01"] = dict(
    objetivo="Reconocer una ecuación cuadrática, llevarla a su forma general e identificar sus coeficientes.",
    explicacion=[
        r"Una \textbf{ecuación cuadrática} (o de segundo grado) es de la forma $ax^2+bx+c=0$, con $a$, $b$ y $c$ números "
        r"reales y $a\neq0$. Si $a$ fuera $0$, la ecuación sería lineal.",
        r"Tiene a lo más \textbf{dos} soluciones reales. Para resolverla, primero se escribe en \textbf{forma general}: se "
        r"desarrollan los productos y se reúnen todos los términos en un lado, dejando $0$ en el otro.",
        r"Los coeficientes se leen con su signo: $a$ acompaña a $x^2$, $b$ a $x$, y $c$ es el término libre.",
    ],
    definiciones=[dict(titulo="Forma general", contenido=r"ax^2+bx+c=0,\quad a\ne0")],
    pasos=[
        r"Desarrolla productos y paréntesis.",
        r"Pasa todos los términos a un lado.",
        r"Ordena y lee $a$, $b$ y $c$ con su signo.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe en forma general $3x^2=4x-1$ e identifica los coeficientes.",
             pasos=[r"$3x^2-4x+1=0$."],
             resultado=r"$a=\ro{3}$, $b=\ro{-4}$, $c=\ro{1}$"),
        dict(enunciado=r"Escribe en forma general $(x+2)(x-3)=2x$.",
             pasos=[r"$x^2-x-6=2x$.", r"$x^2-3x-6=0$."],
             resultado=r"$a=\ro{1}$, $b=\ro{-3}$, $c=\ro{-6}$"),
        dict(enunciado=r"¿Es cuadrática la ecuación $x(x+1)=x^2+5$?",
             pasos=[r"$x^2+x=x^2+5\Rightarrow x=5$.", r"Los términos $x^2$ se cancelan."],
             resultado=r"\ro{no}: es lineal"),
    ],
    error_frecuente=r"Leer los coeficientes sin igualar a cero: en $3x^2=4x-1$, $b$ no es $4$.",
    consejo=r"Antes de leer los coeficientes, asegúrate de tener «$\ldots=0$».",
)

B["2M-ALG-ECUAD-02"] = dict(
    objetivo="Resolver ecuaciones cuadráticas incompletas.",
    explicacion=[
        r"Una ecuación cuadrática es \textbf{incompleta} si le falta el término en $x$ ($b=0$) o el término libre ($c=0$).",
        r"Si $b=0$, queda $ax^2+c=0$: se despeja $x^2$ y se extrae raíz, recordando las dos soluciones $\pm$. Si $x^2$ resulta "
        r"negativo, no hay solución real.",
        r"Si $c=0$, queda $ax^2+bx=0$: se factoriza por $x$, $x(ax+b)=0$, y una de las soluciones siempre es $x=0$.",
    ],
    definiciones=[dict(titulo="Incompletas", contenido=r"ax^2+c=0:\ x^2=-\dfrac{c}{a}\qquad ax^2+bx=0:\ x=0\ \ \text{o}\ \ x=-\dfrac{b}{a}")],
    pasos=[
        r"Identifica qué término falta.",
        r"Si falta $bx$, despeja $x^2$ y saca raíz con $\pm$.",
        r"Si falta $c$, factoriza por $x$ e iguala cada factor a cero.",
    ],
    ejemplos=[
        dict(enunciado=r"Resuelve $2x^2-18=0$.",
             pasos=[r"$2x^2=18\Rightarrow x^2=9$.", r"$x=\pm3$."],
             resultado=r"$\ro{x=3}$ o $\ro{x=-3}$"),
        dict(enunciado=r"Resuelve $5x^2+20=0$.",
             pasos=[r"$x^2=-4$.", r"Ningún real al cuadrado es negativo."],
             resultado=r"\ro{no tiene solución real}"),
        dict(enunciado=r"Resuelve $x^2-7x=0$.",
             pasos=[r"$x(x-7)=0$."],
             resultado=r"$\ro{x=0}$ o $\ro{x=7}$"),
    ],
    error_frecuente=r"Dividir $x^2=7x$ por $x$ y perder la solución $x=0$.",
    consejo=r"Nunca dividas por $x$: factoriza.",
)

B["2M-ALG-ECUAD-03"] = dict(
    objetivo="Resolver ecuaciones cuadráticas por factorización.",
    explicacion=[
        r"Si el trinomio $ax^2+bx+c$ se puede factorizar, la ecuación se resuelve usando la propiedad del \textbf{producto "
        r"nulo}: si un producto es cero, al menos uno de los factores es cero.",
        r"Así, cada factor se iguala a cero y se obtiene una ecuación lineal por cada factor.",
        r"Es el método más rápido cuando las soluciones son números enteros o fracciones simples.",
    ],
    definiciones=[dict(titulo="Producto nulo", contenido=r"p\cdot q=0\ \Rightarrow\ p=0\ \ \text{o}\ \ q=0")],
    pasos=[
        r"Escribe la ecuación en forma general.",
        r"Factoriza el trinomio.",
        r"Iguala cada factor a cero y resuelve.",
    ],
    ejemplos=[
        dict(enunciado=r"Resuelve $x^2-5x+6=0$.",
             pasos=[r"Dos números con producto $6$ y suma $-5$: $-2$ y $-3$.", r"$(x-2)(x-3)=0$."],
             resultado=r"$\ro{x=2}$ o $\ro{x=3}$"),
        dict(enunciado=r"Resuelve $2x^2+7x+3=0$.",
             pasos=[r"$a\cdot c=6$; números $6$ y $1$: $2x^2+6x+x+3=(2x+1)(x+3)$."],
             resultado=r"$\ro{x=-\dfrac{1}{2}}$ o $\ro{x=-3}$"),
        dict(enunciado=r"Resuelve $x^2+2x=15$.",
             pasos=[r"$x^2+2x-15=0$.", r"$(x+5)(x-3)=0$."],
             resultado=r"$\ro{x=-5}$ o $\ro{x=3}$"),
    ],
    error_frecuente=r"Factorizar sin igualar a cero: en $x^2+2x=15$ no se puede usar el producto nulo directamente.",
    consejo=r"Comprueba reemplazando cada solución en la ecuación original.",
)

B["2M-ALG-ECUAD-04"] = dict(
    objetivo="Resolver ecuaciones cuadráticas completando cuadrados.",
    explicacion=[
        r"La \textbf{completación de cuadrados} transforma la ecuación para que aparezca un cuadrado de binomio. Se usa que "
        r"$x^2+px=\left(x+\dfrac p2\right)^2-\dfrac{p^2}{4}$: se suma y resta el cuadrado de la mitad del coeficiente de $x$.",
        r"Luego se despeja el cuadrado de binomio y se extrae raíz con $\pm$.",
        r"Este método funciona siempre, incluso cuando el trinomio no se factoriza fácilmente, y es la base de la fórmula general.",
    ],
    definiciones=[dict(titulo="Completar el cuadrado", contenido=r"x^2+px=\left(x+\dfrac{p}{2}\right)^2-\dfrac{p^2}{4}")],
    pasos=[
        r"Si $a\neq1$, divide toda la ecuación por $a$.",
        r"Reemplaza $x^2+px$ por $\left(x+\dfrac p2\right)^2-\dfrac{p^2}{4}$.",
        r"Despeja el cuadrado, saca raíz con $\pm$ y despeja $x$.",
    ],
    ejemplos=[
        dict(enunciado=r"Resuelve $x^2+6x+5=0$ completando cuadrados.",
             pasos=[r"$x^2+6x=(x+3)^2-9$.", r"$(x+3)^2-9+5=0\Rightarrow(x+3)^2=4$.", r"$x+3=\pm2$."],
             resultado=r"$\ro{x=-1}$ o $\ro{x=-5}$"),
        dict(enunciado=r"Resuelve $x^2-4x-12=0$ completando cuadrados.",
             pasos=[r"$(x-2)^2-4-12=0\Rightarrow(x-2)^2=16$.", r"$x-2=\pm4$."],
             resultado=r"$\ro{x=6}$ o $\ro{x=-2}$"),
        dict(enunciado=r"Resuelve $x^2+2x-1=0$.",
             pasos=[r"$(x+1)^2-1-1=0\Rightarrow(x+1)^2=2$.", r"$x+1=\pm\sqrt2$."],
             resultado=r"$\ro{x=-1\pm\sqrt{2}}$"),
    ],
    error_frecuente=r"Olvidar restar $\dfrac{p^2}{4}$ después de formar el cuadrado: se cambia la ecuación.",
    consejo=r"La mitad del coeficiente de $x$ es el número que va dentro del binomio.",
)

B["2M-ALG-ECUAD-05"] = dict(
    objetivo="Resolver ecuaciones cuadráticas con la fórmula general.",
    explicacion=[
        r"Completando el cuadrado en $ax^2+bx+c=0$ de forma general se obtiene la \textbf{fórmula general}, que resuelve "
        r"cualquier ecuación cuadrática: $x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}$.",
        r"El signo $\pm$ da las dos soluciones: una con $+$ y otra con $-$.",
        r"Hay que reemplazar los coeficientes con su signo y usar paréntesis: si $b=-4$, entonces $-b=4$ y $b^2=16$.",
    ],
    definiciones=[dict(titulo="Fórmula general", contenido=r"x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}")],
    pasos=[
        r"Escribe la ecuación en forma general e identifica $a$, $b$, $c$.",
        r"Calcula $b^2-4ac$.",
        r"Reemplaza en la fórmula y calcula las dos soluciones.",
    ],
    ejemplos=[
        dict(enunciado=r"Resuelve $2x^2-4x-6=0$ con la fórmula general.",
             pasos=[r"$a=2$, $b=-4$, $c=-6$.", r"$b^2-4ac=16+48=64$.", r"$x=\dfrac{4\pm8}{4}$."],
             resultado=r"$\ro{x=3}$ o $\ro{x=-1}$"),
        dict(enunciado=r"Resuelve $x^2-6x+9=0$.",
             pasos=[r"$b^2-4ac=36-36=0$.", r"$x=\dfrac{6\pm0}{2}=3$."],
             resultado=r"$\ro{x=3}$ (solución doble)"),
        dict(enunciado=r"Resuelve $x^2-2x-4=0$.",
             pasos=[r"$b^2-4ac=4+16=20$.", r"$x=\dfrac{2\pm\sqrt{20}}{2}=\dfrac{2\pm2\sqrt5}{2}$."],
             resultado=r"$\ro{x=1\pm\sqrt{5}}$"),
    ],
    error_frecuente=r"Dividir por $2a$ solo la raíz: la fracción abarca todo el numerador $-b\pm\sqrt{\ldots}$.",
    consejo=r"Calcula primero el discriminante por separado; reduce errores.",
)

B["2M-ALG-ECUAD-06"] = dict(
    objetivo="Usar el discriminante para determinar cuántas soluciones reales tiene una ecuación cuadrática.",
    explicacion=[
        r"En la fórmula general, la parte que está bajo la raíz, $\Delta=b^2-4ac$, se llama \textbf{discriminante}.",
        r"Si $\Delta>0$, la raíz es un número positivo y el $\pm$ da \textbf{dos soluciones reales distintas}. Si $\Delta=0$, "
        r"la raíz es $0$ y hay \textbf{una solución} (doble). Si $\Delta<0$, la raíz no existe en los reales: \textbf{no hay "
        r"soluciones reales}.",
        r"Así se puede saber cuántas soluciones tiene una ecuación sin resolverla.",
    ],
    definiciones=[dict(titulo="Discriminante", contenido=r"\Delta>0:\ \text{dos reales distintas};\quad \Delta=0:\ \text{una real (doble)};\quad \Delta<0:\ \text{ninguna real}")],
    pasos=[
        r"Identifica $a$, $b$ y $c$.",
        r"Calcula $\Delta=b^2-4ac$.",
        r"Compara con cero y concluye.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Cuántas soluciones reales tiene $x^2-6x+13=0$?",
             pasos=[r"$\Delta=36-52=-16<0$."],
             resultado=r"\ro{ninguna}"),
        dict(enunciado=r"¿Cuántas soluciones reales tiene $4x^2-12x+9=0$?",
             pasos=[r"$\Delta=144-144=0$.", r"$x=\dfrac{12}{8}=\dfrac32$."],
             resultado=r"\ro{una} (doble): $x=\dfrac32$"),
        dict(enunciado=r"¿Cuántas soluciones reales tiene $x^2+x-1=0$?",
             pasos=[r"$\Delta=1+4=5>0$."],
             resultado=r"\ro{dos distintas}"),
    ],
    error_frecuente=r"Calcular $b^2$ con signo negativo cuando $b<0$: $(-6)^2=36$, no $-36$.",
    consejo=r"Si $a$ y $c$ tienen signos opuestos, $\Delta$ siempre es positivo.",
)

B["2M-ALG-ECUAD-07"] = dict(
    objetivo="Calcular la suma y el producto de las soluciones a partir de los coeficientes.",
    explicacion=[
        r"Si $x_1$ y $x_2$ son las soluciones de $ax^2+bx+c=0$, sumando las dos expresiones de la fórmula general las raíces "
        r"se cancelan y queda $x_1+x_2=-\dfrac ba$. Multiplicándolas se obtiene $x_1\cdot x_2=\dfrac ca$.",
        r"Estas relaciones permiten conocer la suma y el producto de las soluciones sin calcularlas, y también comprobar "
        r"soluciones ya encontradas.",
    ],
    definiciones=[dict(titulo="Relaciones de las soluciones", contenido=r"x_1+x_2=-\dfrac{b}{a};\qquad x_1\cdot x_2=\dfrac{c}{a}")],
    pasos=[
        r"Identifica $a$, $b$ y $c$.",
        r"Suma: $-\dfrac ba$. Producto: $\dfrac ca$.",
        r"Si conoces las soluciones, comprueba.",
    ],
    ejemplos=[
        dict(enunciado=r"Sin resolver, calcula la suma y el producto de las soluciones de $2x^2+5x-3=0$.",
             pasos=[r"Suma: $-\dfrac52$.", r"Producto: $\dfrac{-3}{2}$."],
             resultado=r"$x_1+x_2=\ro{-\dfrac{5}{2}}$ y $x_1\cdot x_2=\ro{-\dfrac{3}{2}}$"),
        dict(enunciado=r"Calcula la suma y el producto de las soluciones de $x^2-7x+10=0$ y comprueba.",
             pasos=[r"Suma $7$ y producto $10$.", r"Las soluciones son $2$ y $5$: $2+5=7$ y $2\cdot5=10$ \checkmark"],
             resultado=r"$x_1+x_2=\ro{7}$ y $x_1\cdot x_2=\ro{10}$"),
        dict(enunciado=r"Una solución de $x^2-9x+14=0$ es $2$. Encuentra la otra sin resolver.",
             pasos=[r"Suma: $9$.", r"$9-2=7$."],
             resultado=r"$x_2=\ro{7}$"),
    ],
    error_frecuente=r"Olvidar el signo menos de la suma: $x_1+x_2=-\dfrac ba$.",
    consejo=r"Con $a=1$, la suma es el opuesto de $b$ y el producto es $c$.",
)

B["2M-ALG-ECUAD-08"] = dict(
    objetivo="Construir una ecuación cuadrática a partir de sus soluciones.",
    explicacion=[
        r"Si las soluciones son $x_1$ y $x_2$, la ecuación $(x-x_1)(x-x_2)=0$ las tiene, porque cada factor se anula en una "
        r"de ellas.",
        r"Desarrollando, $x^2-(x_1+x_2)x+x_1x_2=0$: el coeficiente de $x$ es el opuesto de la suma y el término libre es el "
        r"producto.",
        r"Multiplicando por cualquier número distinto de cero se obtienen otras ecuaciones con las mismas soluciones.",
    ],
    definiciones=[dict(titulo="Ecuación desde sus soluciones", contenido=r"x^2-(x_1+x_2)x+x_1x_2=0")],
    pasos=[
        r"Calcula la suma y el producto de las soluciones.",
        r"Escribe $x^2-(\text{suma})x+(\text{producto})=0$.",
        r"Si hay fracciones, multiplica para obtener coeficientes enteros.",
    ],
    ejemplos=[
        dict(enunciado=r"Escribe una ecuación cuyas soluciones sean $2$ y $5$.",
             pasos=[r"$(x-2)(x-5)=0$.", r"Suma $7$, producto $10$."],
             resultado=r"$\ro{x^2-7x+10=0}$"),
        dict(enunciado=r"Escribe una ecuación cuyas soluciones sean $-3$ y $4$.",
             pasos=[r"$(x+3)(x-4)=0$.", r"Suma $1$, producto $-12$."],
             resultado=r"$\ro{x^2-x-12=0}$"),
        dict(enunciado=r"Escribe una ecuación con coeficientes enteros cuyas soluciones sean $\dfrac12$ y $3$.",
             pasos=[r"Suma $\dfrac72$, producto $\dfrac32$: $x^2-\dfrac72x+\dfrac32=0$.", r"Multiplicando por $2$."],
             resultado=r"$\ro{2x^2-7x+3=0}$"),
    ],
    error_frecuente=r"Escribir $(x+2)(x+5)$ para las soluciones $2$ y $5$: los signos del binomio son opuestos a las soluciones.",
    consejo=r"Comprueba reemplazando cada solución.",
)

B["2M-ALG-ECUAD-09"] = dict(
    objetivo="Resolver ecuaciones cuadráticas con parámetro según una condición dada.",
    explicacion=[
        r"Cuando un coeficiente depende de un \textbf{parámetro} (como $b$ o $k$), se usa la condición del problema para "
        r"encontrarlo.",
        r"Si se conoce una solución, se reemplaza en la ecuación. Si se pide que tenga raíces iguales, distintas o ninguna, "
        r"se impone una condición al discriminante. Si se habla de la suma o el producto de las raíces, se usan "
        r"$-\dfrac ba$ y $\dfrac ca$.",
    ],
    pasos=[
        r"Identifica la condición: solución conocida, discriminante o suma/producto.",
        r"Plantea la ecuación correspondiente en el parámetro.",
        r"Resuelve y comprueba.",
    ],
    ejemplos=[
        dict(enunciado=r"En $x^2+bx+6=0$ una solución es $-3$. Calcula $b$.",
             pasos=[r"$(-3)^2+b(-3)+6=0\Rightarrow9-3b+6=0$.", r"$3b=15$."],
             resultado=r"$\ro{b=5}$"),
        dict(enunciado=r"¿Para qué valor de $k$ la ecuación $x^2-6x+k=0$ tiene raíces iguales?",
             pasos=[r"$\Delta=36-4k=0$."],
             resultado=r"$\ro{k=9}$"),
        dict(enunciado=r"¿Para qué valores de $k$ la ecuación $x^2+4x+k=0$ no tiene soluciones reales?",
             pasos=[r"$\Delta=16-4k<0\Rightarrow k>4$."],
             resultado=r"$\ro{k>4}$"),
    ],
    error_frecuente=r"Imponer $\Delta>0$ cuando se piden raíces iguales; la condición es $\Delta=0$.",
    consejo=r"Traduce la frase a una condición: «iguales» $\to\Delta=0$; «no reales» $\to\Delta<0$.",
)

B["2M-ALG-ECUAD-10"] = dict(
    objetivo="Resolver problemas de aplicación con ecuaciones cuadráticas.",
    explicacion=[
        r"Para resolver un problema: define la incógnita, plantea la ecuación, resuélvela y \textbf{verifica qué soluciones "
        r"tienen sentido} en el contexto.",
        r"Una ecuación cuadrática puede dar dos soluciones matemáticas, pero a veces una se descarta: una longitud o una "
        r"cantidad de personas no puede ser negativa.",
    ],
    pasos=[
        r"Define la incógnita.",
        r"Plantea y resuelve la ecuación.",
        r"Descarta soluciones sin sentido y responde con una oración.",
    ],
    ejemplos=[
        dict(enunciado=r"Un rectángulo tiene un largo $3$ cm mayor que su ancho y un área de $40$ cm$^2$. ¿Cuáles son sus dimensiones?",
             pasos=[r"Ancho $x$, largo $x+3$: $x(x+3)=40$.", r"$x^2+3x-40=0\Rightarrow(x+8)(x-5)=0$.", r"Se descarta $x=-8$."],
             resultado=r"\ro{$5$ cm} de ancho y \ro{$8$ cm} de largo"),
        dict(enunciado=r"El producto de dos números naturales consecutivos es $132$. ¿Cuáles son?",
             pasos=[r"$n(n+1)=132\Rightarrow n^2+n-132=0\Rightarrow(n+12)(n-11)=0$.", r"Como son naturales, $n=11$."],
             resultado=r"\ro{$11$ y $12$}"),
        dict(enunciado=r"Una pelota se lanza hacia arriba y su altura es $h=20t-5t^2$ metros. ¿En cuántos segundos vuelve al suelo?",
             pasos=[r"$20t-5t^2=0\Rightarrow5t(4-t)=0$.", r"$t=0$ es el lanzamiento."],
             resultado=r"a los \ro{$4$ segundos}"),
    ],
    error_frecuente=r"Dar como respuesta una solución negativa para una longitud o una cantidad.",
    consejo=r"Verifica la respuesta con los datos del enunciado.",
)
