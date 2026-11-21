"""Teoría ampliada 4M-EST-NORM (Distribución normal)."""

CONTENIDO = "4M-EST-NORM"
CARPETA = "contenido/datos/4M/normal"

B = {}

B["4M-EST-NORM-01"] = dict(
    objetivo="Comprender las variables aleatorias continuas y la función de densidad.",
    explicacion=[
        r"Una variable \textbf{continua} puede tomar cualquier valor de un intervalo: estatura, tiempo, masa. No se pueden "
        r"listar sus valores uno por uno.",
        r"Se describe con una \textbf{función de densidad} $f(x)\ge0$: la probabilidad de un intervalo es el \textbf{área} "
        r"bajo la curva sobre ese intervalo, y el área total es $1$.",
        r"Como un punto no tiene ancho, la probabilidad de un valor exacto es $0$; por eso da lo mismo usar $<$ o $\le$.",
    ],
    definiciones=[dict(titulo="Densidad", contenido=r"P(a\le X\le b)=\text{área bajo }f\text{ entre }a\text{ y }b\qquad P(X=a)=0")],
    pasos=[
        r"Identifica la forma de la densidad.",
        r"Ubica el intervalo pedido.",
        r"Calcula el área correspondiente.",
    ],
    ejemplos=[
        dict(enunciado=r"$X$ es uniforme entre $0$ y $10$ (densidad constante $\dfrac1{10}$). Calcula $P(2\le X\le5)$.",
             pasos=[r"Rectángulo de base $3$ y altura $\dfrac1{10}$."],
             resultado=r"$\ro{0{,}3}$"),
        dict(enunciado=r"Con la misma variable, calcula $P(X=4)$.",
             pasos=[r"Un punto tiene área $0$."],
             resultado=r"$\ro{0}$"),
        dict(enunciado=r"¿Qué altura debe tener la densidad uniforme entre $0$ y $4$?",
             pasos=[r"El área total es $1$: $4\cdot h=1$."],
             resultado=r"$h=\ro{\dfrac14}$"),
    ],
    error_frecuente=r"Leer la altura de la curva como probabilidad: la probabilidad es el área.",
    consejo=r"En variables continuas, piensa siempre en áreas.",
)

B["4M-EST-NORM-02"] = dict(
    objetivo="Describir la distribución normal y el efecto de sus parámetros.",
    explicacion=[
        r"La \textbf{distribución normal} $N(\mu;\sigma)$ tiene forma de campana, es simétrica respecto de la media $\mu$ y "
        r"en ella coinciden media, mediana y moda. Modela muchas mediciones naturales: estaturas, errores de medición, "
        r"puntajes.",
        r"$\mu$ indica dónde está el centro. $\sigma$ indica el ancho: con mayor $\sigma$ la curva es más ancha y más baja "
        r"(el área total sigue siendo $1$).",
    ],
    definiciones=[dict(titulo="Normal", contenido=r"X\sim N(\mu;\sigma)")],
    pasos=[
        r"Identifica $\mu$ y $\sigma$.",
        r"Ubica el centro en $\mu$.",
        r"Usa $\sigma$ para describir el ancho.",
    ],
    ejemplos=[
        dict(enunciado=r"Las estaturas de un grupo siguen $N(165;\,8)$ cm. ¿Dónde está el centro de la curva?",
             pasos=[r"El centro es la media."],
             resultado=r"en $\ro{165}$ cm"),
        dict(enunciado=r"¿Qué le pasa a la curva normal si aumenta $\sigma$?",
             pasos=[r"Los datos se dispersan más; el área sigue siendo $1$."],
             resultado=r"se vuelve \ro{más ancha y baja}"),
        dict(enunciado=r"Las curvas $N(50;\,5)$ y $N(60;\,5)$, ¿en qué se diferencian?",
             pasos=[r"Igual $\sigma$, distinta $\mu$."],
             resultado=r"tienen la misma forma; la segunda está \ro{trasladada $10$ unidades a la derecha}"),
    ],
    error_frecuente=r"Pensar que una mayor $\sigma$ hace la curva más alta.",
    consejo=r"$\mu$ mueve la campana; $\sigma$ la ensancha.",
)

B["4M-EST-NORM-03"] = dict(
    objetivo="Aplicar la regla 68-95-99,7.",
    explicacion=[
        r"En toda distribución normal, aproximadamente el $68\%$ de los datos está a menos de $1\sigma$ de la media, el "
        r"$95\%$ a menos de $2\sigma$ y el $99{,}7\%$ a menos de $3\sigma$.",
        r"Por la simetría, lo que queda fuera de cada intervalo se reparte en partes iguales en las dos colas. Por ejemplo, "
        r"sobre $\mu+\sigma$ queda $\dfrac{100\%-68\%}{2}=16\%$.",
    ],
    definiciones=[dict(titulo="Regla empírica", contenido=r"\mu\pm\sigma:\ 68\%\qquad\mu\pm2\sigma:\ 95\%\qquad\mu\pm3\sigma:\ 99{,}7\%")],
    pasos=[
        r"Calcula a cuántas $\sigma$ de la media está el valor.",
        r"Usa el porcentaje del intervalo central.",
        r"Para colas, resta de $100\%$ y divide por $2$.",
    ],
    ejemplos=[
        dict(enunciado=r"Las estaturas siguen $N(165;\,8)$ cm. ¿Entre qué valores está el $95\%$ central?",
             pasos=[r"$165\pm2\cdot8$."],
             resultado=r"entre $\ro{149}$ y $\ro{181}$ cm"),
        dict(enunciado=r"Con la misma distribución, ¿qué porcentaje mide más de $173$ cm?",
             pasos=[r"$173=\mu+\sigma$.", r"$\dfrac{100\%-68\%}{2}$."],
             resultado=r"$\ro{16\%}$"),
        dict(enunciado=r"Con la misma distribución, ¿qué porcentaje mide entre $157$ y $181$ cm?",
             pasos=[r"De $\mu-\sigma$ a $\mu$: $34\%$.", r"De $\mu$ a $\mu+2\sigma$: $47{,}5\%$."],
             resultado=r"$\ro{81{,}5\%}$"),
    ],
    error_frecuente=r"Asignar el $68\%$ a un solo lado de la media: es el total de ambos lados.",
    consejo=r"Dibuja la campana y marca $\mu\pm\sigma$, $\mu\pm2\sigma$, $\mu\pm3\sigma$.",
)

B["4M-EST-NORM-04"] = dict(
    objetivo="Calcular probabilidades con la normal estándar y la tabla Z.",
    explicacion=[
        r"La \textbf{normal estándar} $Z\sim N(0;1)$ tiene media $0$ y desviación $1$. La tabla Z entrega el área a la "
        r"izquierda de $z$: $P(Z\le z)$.",
        r"Para otras áreas se usan el \textbf{complemento} (el área total es $1$) y la \textbf{simetría} respecto de $0$: el "
        r"área a la izquierda de $-z$ es igual al área a la derecha de $z$.",
    ],
    definiciones=[dict(titulo="Tabla Z", contenido=r"P(Z>z)=1-P(Z\le z)\qquad P(Z\le-z)=1-P(Z\le z)")],
    pasos=[
        r"Dibuja la campana y sombrea el área pedida.",
        r"Expresa esa área con valores $P(Z\le z)$ de la tabla.",
        r"Usa complemento y simetría.",
    ],
    ejemplos=[
        dict(enunciado=r"Si $P(Z\le1)=0{,}8413$, calcula $P(Z>1)$.",
             pasos=[r"$1-0{,}8413$."],
             resultado=r"$\ro{0{,}1587}$"),
        dict(enunciado=r"Con el mismo dato, calcula $P(-1\le Z\le1)$.",
             pasos=[r"$P(Z\le1)-P(Z\le-1)=0{,}8413-0{,}1587$."],
             resultado=r"$\ro{0{,}6826}$, que es el $68\%$ de la regla"),
        dict(enunciado=r"Con el mismo dato, calcula $P(Z\le-1)$.",
             pasos=[r"Por simetría, es igual a $P(Z>1)$."],
             resultado=r"$\ro{0{,}1587}$"),
    ],
    error_frecuente=r"Leer en la tabla el área a la derecha cuando entrega el área a la izquierda.",
    consejo=r"Siempre dibuja: el dibujo dice si el área debe ser mayor o menor que $0{,}5$.",
)

B["4M-EST-NORM-05"] = dict(
    objetivo="Estandarizar valores de una distribución normal.",
    explicacion=[
        r"Para calcular probabilidades en cualquier normal $N(\mu;\sigma)$ se transforma cada valor $x$ en su "
        r"\textbf{puntaje} $z$, que indica a cuántas desviaciones estándar está de la media. Un $z$ positivo está sobre la "
        r"media; uno negativo, bajo ella.",
        r"Después de estandarizar, se usa la tabla de la normal estándar. Los puntajes $z$ también permiten comparar datos "
        r"de distribuciones distintas.",
    ],
    definiciones=[dict(titulo="Estandarización", contenido=r"z=\dfrac{x-\mu}{\sigma}")],
    pasos=[
        r"Resta la media.",
        r"Divide por la desviación estándar.",
        r"Busca el $z$ en la tabla.",
    ],
    ejemplos=[
        dict(enunciado=r"Los puntajes de una prueba siguen $N(500;\,100)$. ¿Qué puntaje $z$ corresponde a $650$?",
             pasos=[r"$\dfrac{650-500}{100}$."],
             resultado=r"$z=\ro{1{,}5}$"),
        dict(enunciado=r"Con la misma prueba, calcula $P(X<650)$ si $P(Z\le1{,}5)=0{,}9332$.",
             pasos=[r"$P(X<650)=P(Z<1{,}5)$."],
             resultado=r"$\ro{0{,}9332}$"),
        dict(enunciado=r"Ana obtuvo $70$ en una prueba $N(60;\,5)$ y Luis $80$ en otra $N(70;\,10)$. ¿Quién tuvo mejor desempeño relativo?",
             pasos=[r"$z_A=\dfrac{10}{5}=2$; $z_L=\dfrac{10}{10}=1$."],
             resultado=r"\ro{Ana}"),
    ],
    error_frecuente=r"Dividir por la varianza en lugar de la desviación estándar.",
    consejo=r"El puntaje $z$ no tiene unidades: sirve para comparar.",
)

B["4M-EST-NORM-06"] = dict(
    objetivo="Aproximar la distribución binomial por la normal.",
    explicacion=[
        r"Si $n$ es grande, el gráfico de bastones de $B(n;p)$ toma forma de campana. Por eso se puede aproximar por una "
        r"normal con la misma media $np$ y la misma desviación $\sqrt{npq}$.",
        r"La aproximación es aceptable cuando $np\ge5$ y $nq\ge5$; si $p$ es muy pequeño o muy grande, la binomial es muy "
        r"asimétrica y la aproximación falla.",
    ],
    definiciones=[dict(titulo="Aproximación", contenido=r"B(n;p)\approx N\left(np;\ \sqrt{npq}\right)\qquad np\ge5,\ nq\ge5")],
    pasos=[
        r"Verifica $np\ge5$ y $nq\ge5$.",
        r"Calcula $\mu=np$ y $\sigma=\sqrt{npq}$.",
        r"Estandariza y usa la tabla.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Con qué normal se aproxima $B(100;\,0{,}5)$?",
             pasos=[r"$np=50$; $\sqrt{100\cdot0{,}25}=5$."],
             resultado=r"$N(\ro{50};\ \ro{5})$"),
        dict(enunciado=r"¿Es adecuado aproximar $B(10;\,0{,}1)$ por una normal?",
             pasos=[r"$np=1<5$."],
             resultado=r"\ro{no es adecuado}"),
        dict(enunciado=r"Se lanza una moneda $100$ veces. Usando la normal, ¿qué probabilidad aproximada hay de obtener más de $60$ caras?",
             pasos=[r"$N(50;\,5)$: $60=\mu+2\sigma$.", r"$\dfrac{100\%-95\%}{2}$."],
             resultado=r"$\approx\ro{2{,}5\%}$"),
    ],
    error_frecuente=r"Aplicar la aproximación sin verificar $np\ge5$ y $nq\ge5$.",
    consejo=r"Mientras más cerca de $0{,}5$ está $p$, mejor funciona la aproximación.",
)

B["4M-EST-NORM-07"] = dict(
    objetivo="Construir e interpretar intervalos de confianza para la media.",
    explicacion=[
        r"Con una muestra de tamaño $n$ y media $\bar x$, el \textbf{intervalo de confianza} estima entre qué valores está "
        r"la media poblacional $\mu$, con cierto nivel de confianza.",
        r"El margen de error es $E=z\cdot\dfrac{\sigma}{\sqrt n}$, donde $z$ depende del nivel: $1{,}64$ ($90\%$), $1{,}96$ "
        r"($95\%$), $2{,}58$ ($99\%$). A mayor confianza, intervalo más ancho; a mayor muestra, intervalo más angosto.",
    ],
    definiciones=[dict(titulo="Intervalo de confianza", contenido=r"\left[\bar x-z\cdot\dfrac{\sigma}{\sqrt n};\ \bar x+z\cdot\dfrac{\sigma}{\sqrt n}\right]")],
    pasos=[
        r"Elige $z$ según el nivel de confianza.",
        r"Calcula el margen de error $E$.",
        r"Escribe $[\bar x-E;\ \bar x+E]$ e interpreta.",
    ],
    ejemplos=[
        dict(enunciado=r"Una muestra de $100$ datos tiene $\bar x=52$; se sabe que $\sigma=10$. Construye el intervalo del $95\%$.",
             pasos=[r"$E=1{,}96\cdot\dfrac{10}{10}=1{,}96$."],
             resultado=r"$\ro{[50{,}04;\ 53{,}96]}$"),
        dict(enunciado=r"¿Qué pasa con el margen de error si el tamaño de la muestra se cuadruplica?",
             pasos=[r"$\sqrt{4n}=2\sqrt n$."],
             resultado=r"el error \ro{se reduce a la mitad}"),
        dict(enunciado=r"Con los mismos datos, ¿el intervalo del $99\%$ es más ancho o más angosto que el del $95\%$?",
             pasos=[r"$E=2{,}58$ en lugar de $1{,}96$."],
             resultado=r"\ro{más ancho}: $[49{,}42;\ 54{,}58]$"),
    ],
    error_frecuente=r"Decir que el $95\%$ de los datos está en el intervalo: el intervalo estima la media, no los datos.",
    consejo=r"Más confianza exige un intervalo más ancho; más datos lo angostan.",
)

B["4M-EST-NORM-08"] = dict(
    objetivo="Resolver problemas de aplicación con la distribución normal.",
    explicacion=[
        r"Para resolver un problema con la normal: identifica $\mu$ y $\sigma$, dibuja la curva y sombrea el área pedida, "
        r"estandariza, usa la tabla y responde en el contexto (porcentaje, cantidad esperada o valor límite).",
        r"Si se pide un valor límite (por ejemplo, el puntaje del $5\%$ superior), se hace el camino inverso: se busca el $z$ "
        r"en la tabla y se despeja $x=\mu+z\sigma$.",
    ],
    definiciones=[dict(titulo="Camino", contenido=r"x\ \to\ z\ \to\ \text{tabla}\ \to\ \text{respuesta}\qquad x=\mu+z\sigma")],
    pasos=[
        r"Identifica $\mu$, $\sigma$ y lo que se pide.",
        r"Estandariza o busca $z$ en la tabla.",
        r"Responde en el contexto.",
    ],
    ejemplos=[
        dict(enunciado=r"La duración de unas baterías sigue $N(40;\,4)$ horas. ¿Qué porcentaje dura menos de $36$ horas?",
             pasos=[r"$z=\dfrac{36-40}{4}=-1$.", r"$P(Z<-1)=0{,}1587$."],
             resultado=r"$\ro{15{,}87\%}$"),
        dict(enunciado=r"Los puntajes siguen $N(500;\,100)$. ¿Desde qué puntaje se está en el $5\%$ superior? ($P(Z\le1{,}64)\approx0{,}95$)",
             pasos=[r"$x=500+1{,}64\cdot100$."],
             resultado=r"sobre $\ro{664}$ puntos"),
        dict(enunciado=r"Con las baterías anteriores, en un lote de $500$, ¿cuántas se espera que duren menos de $36$ horas?",
             pasos=[r"$500\cdot0{,}1587\approx79$."],
             resultado=r"unas $\ro{79}$ baterías"),
    ],
    error_frecuente=r"Usar el $z$ sin interpretar el resultado en el contexto del problema.",
    consejo=r"Un dibujo de la campana evita errores de complemento.",
)
