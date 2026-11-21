"""Teoría ampliada 2M-GEO-TRIG (Razones trigonométricas)."""

CONTENIDO = "2M-GEO-TRIG"
CARPETA = "contenido/geometria/2M/trig"

B = {}

B["2M-GEO-TRIG-01"] = dict(
    objetivo="Identificar catetos, hipotenusa y ángulos agudos en un triángulo rectángulo.",
    explicacion=[
        r"En un triángulo rectángulo, la \textbf{hipotenusa} es el lado opuesto al ángulo recto y es el lado mayor. Los otros "
        r"dos lados son los \textbf{catetos}.",
        r"Los nombres de los catetos dependen del ángulo agudo de referencia $\alpha$: el \textbf{cateto opuesto} está "
        r"enfrente de $\alpha$, y el \textbf{cateto adyacente} forma el ángulo $\alpha$ junto con la hipotenusa.",
        r"Como los ángulos interiores suman $180^\circ$ y uno mide $90^\circ$, los dos ángulos agudos son "
        r"\textbf{complementarios}. Además, triángulos rectángulos con un ángulo agudo igual son semejantes, así que sus "
        r"lados son proporcionales: esto permite definir las razones trigonométricas.",
    ],
    definiciones=[dict(titulo="Ángulos agudos", contenido=r"\alpha+\beta=90^\circ")],
    pasos=[
        r"Ubica el ángulo recto: el lado opuesto es la hipotenusa.",
        r"Ubica el ángulo de referencia.",
        r"Nombra el cateto opuesto y el adyacente.",
    ],
    ejemplos=[
        dict(enunciado=r"En el triángulo $ABC$, rectángulo en $C$, con lados $a=BC$, $b=CA$ y $c=AB$, nombra los lados respecto del ángulo $\alpha$ en $A$.",
             pasos=[r"$c$ está frente al ángulo recto.", r"$a$ está frente a $A$; $b$ forma el ángulo con $c$."],
             resultado=r"opuesto $\ro{a}$, adyacente $\ro{b}$, hipotenusa $\ro{c}$"),
        dict(enunciado=r"En un triángulo rectángulo, $\alpha=35^\circ$. ¿Cuánto mide el otro ángulo agudo?",
             pasos=[r"$\beta=90^\circ-35^\circ$."],
             resultado=r"$\beta=\ro{55^\circ}$"),
        dict(enunciado=r"En el mismo triángulo $ABC$, nombra los lados respecto del ángulo $\beta$ en $B$.",
             pasos=[r"Al cambiar de ángulo, los catetos intercambian sus nombres."],
             resultado=r"opuesto $\ro{b}$, adyacente $\ro{a}$"),
    ],
    error_frecuente=r"Llamar «opuesto» siempre al mismo cateto: depende del ángulo de referencia.",
    consejo=r"Marca el ángulo con un arco antes de nombrar los lados.",
)

B["2M-GEO-TRIG-02"] = dict(
    objetivo="Calcular seno, coseno y tangente de un ángulo agudo.",
    explicacion=[
        r"Las \textbf{razones trigonométricas} de un ángulo agudo son cocientes entre lados de un triángulo rectángulo que lo "
        r"contenga. No dependen del tamaño del triángulo, porque triángulos con el mismo ángulo son semejantes. En Chile el "
        r"seno se escribe «sen».",
        r"El seno y el coseno están entre $0$ y $1$, porque los catetos son menores que la hipotenusa. La tangente puede ser "
        r"cualquier número positivo.",
    ],
    definiciones=[dict(titulo="Razones trigonométricas", contenido=r"\operatorname{sen}\alpha=\dfrac{\text{opuesto}}{\text{hipotenusa}}\qquad\cos\alpha=\dfrac{\text{adyacente}}{\text{hipotenusa}}\qquad\tan\alpha=\dfrac{\text{opuesto}}{\text{adyacente}}")],
    pasos=[
        r"Nombra los lados respecto del ángulo.",
        r"Si falta un lado, calcúlalo con Pitágoras.",
        r"Escribe cada cociente y simplifica.",
    ],
    ejemplos=[
        dict(enunciado=r"En un triángulo rectángulo, el cateto opuesto a $\alpha$ mide $3$, el adyacente $4$ y la hipotenusa $5$. Calcula las tres razones.",
             pasos=[r"$\dfrac35$, $\dfrac45$ y $\dfrac34$."],
             resultado=r"$\operatorname{sen}\alpha=\ro{0{,}6}$, $\cos\alpha=\ro{0{,}8}$, $\tan\alpha=\ro{0{,}75}$"),
        dict(enunciado=r"Si $\operatorname{sen}\alpha=\dfrac45$, calcula $\cos\alpha$.",
             pasos=[r"Se toma opuesto $4$ e hipotenusa $5$.", r"Adyacente: $\sqrt{25-16}=3$."],
             resultado=r"$\cos\alpha=\ro{\dfrac35}$"),
        dict(enunciado=r"Los catetos de un triángulo rectángulo miden $5$ y $12$. Calcula $\operatorname{sen}\alpha$, si $\alpha$ es opuesto al cateto de $5$.",
             pasos=[r"Hipotenusa: $\sqrt{25+144}=13$."],
             resultado=r"$\operatorname{sen}\alpha=\ro{\dfrac{5}{13}}$"),
    ],
    error_frecuente=r"Obtener un seno mayor que $1$: indica que se dividió por un cateto en lugar de la hipotenusa.",
    consejo=r"Regla «SOH-CAH-TOA»: Seno = Opuesto/Hipotenusa, Coseno = Adyacente/Hipotenusa, Tangente = Opuesto/Adyacente.",
)

B["2M-GEO-TRIG-03"] = dict(
    objetivo="Deducir y usar las razones de los ángulos notables $30^\circ$, $45^\circ$ y $60^\circ$.",
    explicacion=[
        r"La altura divide un triángulo equilátero de lado $2$ en dos triángulos de ángulos $30^\circ$, $60^\circ$ y "
        r"$90^\circ$, con hipotenusa $2$ y catetos $1$ y $\sqrt3$ (por Pitágoras).",
        r"La diagonal divide un cuadrado de lado $1$ en dos triángulos isósceles de ángulos $45^\circ$, con catetos $1$ e "
        r"hipotenusa $\sqrt2$.",
        r"De estos dos triángulos se obtienen valores exactos, sin calculadora.",
    ],
    definiciones=[dict(titulo="Ángulos notables", contenido=r"\operatorname{sen}30^\circ=\cos60^\circ=\dfrac12\qquad \operatorname{sen}45^\circ=\cos45^\circ=\dfrac{\sqrt2}{2}\qquad \operatorname{sen}60^\circ=\cos30^\circ=\dfrac{\sqrt3}{2}")],
    pasos=[
        r"Dibuja el triángulo notable correspondiente.",
        r"Ubica el ángulo y nombra los lados.",
        r"Escribe la razón y racionaliza si es necesario.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula $\tan30^\circ$, $\tan45^\circ$ y $\tan60^\circ$.",
             pasos=[r"$\tan30^\circ=\dfrac{1}{\sqrt3}=\dfrac{\sqrt3}{3}$; $\tan45^\circ=\dfrac11$; $\tan60^\circ=\dfrac{\sqrt3}{1}$."],
             resultado=r"$\ro{\dfrac{\sqrt3}{3}}$, $\ro{1}$ y $\ro{\sqrt3}$"),
        dict(enunciado=r"Un triángulo rectángulo tiene hipotenusa $10$ y un ángulo de $30^\circ$. Calcula sus catetos.",
             pasos=[r"Opuesto: $10\operatorname{sen}30^\circ=5$.", r"Adyacente: $10\cos30^\circ=5\sqrt3$."],
             resultado=r"$\ro{5}$ y $\ro{5\sqrt3}$"),
        dict(enunciado=r"Calcula $\operatorname{sen}^2 60^\circ+\cos^2 45^\circ$.",
             pasos=[r"$\dfrac34+\dfrac24$."],
             resultado=r"$\ro{\dfrac54}$"),
    ],
    error_frecuente=r"Intercambiar los valores de $\operatorname{sen}30^\circ$ y $\operatorname{sen}60^\circ$.",
    consejo=r"El seno crece con el ángulo: $\dfrac{\sqrt1}{2}$, $\dfrac{\sqrt2}{2}$, $\dfrac{\sqrt3}{2}$ para $30^\circ$, $45^\circ$, $60^\circ$.",
)

B["2M-GEO-TRIG-04"] = dict(
    objetivo="Calcular lados de un triángulo rectángulo usando razones trigonométricas.",
    explicacion=[
        r"Si se conocen un ángulo agudo y un lado, se elige la razón que \textbf{relaciona el lado conocido con el buscado}, "
        r"y se despeja.",
        r"Con la hipotenusa $c$: el opuesto es $c\operatorname{sen}\alpha$ y el adyacente es $c\cos\alpha$. Con un cateto, se "
        r"usa la tangente, o se divide por el seno o el coseno para obtener la hipotenusa.",
    ],
    definiciones=[dict(titulo="Cálculo de lados", contenido=r"a=c\,\operatorname{sen}\alpha\qquad b=c\cos\alpha\qquad a=b\tan\alpha")],
    pasos=[
        r"Identifica el lado conocido y el buscado respecto del ángulo.",
        r"Elige la razón que los relaciona.",
        r"Despeja y calcula.",
    ],
    ejemplos=[
        dict(enunciado=r"La hipotenusa mide $20$ y $\alpha=30^\circ$. Calcula el cateto opuesto.",
             pasos=[r"$a=20\operatorname{sen}30^\circ=20\cdot\dfrac12$."],
             resultado=r"$a=\ro{10}$"),
        dict(enunciado=r"El cateto adyacente mide $15$ y $\alpha=40^\circ$ ($\tan40^\circ\approx0{,}84$). Calcula el cateto opuesto.",
             pasos=[r"$a=15\cdot0{,}84$."],
             resultado=r"$a\approx\ro{12{,}6}$"),
        dict(enunciado=r"El cateto opuesto a $\alpha=60^\circ$ mide $9$. Calcula la hipotenusa.",
             pasos=[r"$\operatorname{sen}60^\circ=\dfrac9c\Rightarrow c=\dfrac{9}{\sqrt3/2}=\dfrac{18}{\sqrt3}$.", r"$\dfrac{18\sqrt3}{3}=6\sqrt3$."],
             resultado=r"$c=\ro{6\sqrt3}\approx10{,}4$"),
    ],
    error_frecuente=r"Multiplicar cuando corresponde dividir: si el lado buscado está en el denominador, se divide.",
    consejo=r"Comprueba que la hipotenusa resulte el lado mayor.",
)

B["2M-GEO-TRIG-05"] = dict(
    objetivo="Calcular ángulos agudos a partir de dos lados.",
    explicacion=[
        r"Si se conocen dos lados, se calcula la razón que los relaciona y se busca el ángulo que tiene esa razón. Si es un "
        r"valor notable, se reconoce; si no, se usa la calculadora (teclas $\operatorname{sen}^{-1}$, $\cos^{-1}$, "
        r"$\tan^{-1}$) o una tabla.",
        r"En los ángulos agudos, el seno y la tangente crecen cuando el ángulo crece, y el coseno decrece. Por eso a cada valor "
        r"de la razón le corresponde un único ángulo.",
    ],
    definiciones=[dict(titulo="Ángulos a partir de razones", contenido=r"\operatorname{sen}\alpha=\dfrac12\Rightarrow\alpha=30^\circ\qquad \tan\alpha=1\Rightarrow\alpha=45^\circ\qquad\tan\alpha=\sqrt3\Rightarrow\alpha=60^\circ")],
    pasos=[
        r"Elige la razón según los lados conocidos.",
        r"Calcula su valor.",
        r"Identifica el ángulo.",
    ],
    ejemplos=[
        dict(enunciado=r"El cateto opuesto a $\alpha$ mide $5$ y la hipotenusa $10$. Calcula $\alpha$.",
             pasos=[r"$\operatorname{sen}\alpha=\dfrac{5}{10}=\dfrac12$."],
             resultado=r"$\alpha=\ro{30^\circ}$"),
        dict(enunciado=r"El cateto opuesto mide $6\sqrt3$ y el adyacente $6$. Calcula $\alpha$.",
             pasos=[r"$\tan\alpha=\dfrac{6\sqrt3}{6}=\sqrt3$."],
             resultado=r"$\alpha=\ro{60^\circ}$"),
        dict(enunciado=r"Una rampa sube $1$ m en un recorrido horizontal de $1$ m. ¿Qué ángulo forma con el suelo?",
             pasos=[r"$\tan\alpha=\dfrac11=1$."],
             resultado=r"$\alpha=\ro{45^\circ}$"),
    ],
    error_frecuente=r"Dar como ángulo el valor de la razón: $\operatorname{sen}\alpha=0{,}5$ no significa $\alpha=0{,}5^\circ$.",
    consejo=r"Revisa que la calculadora esté en grados (DEG).",
)

B["2M-GEO-TRIG-06"] = dict(
    objetivo="Aplicar las identidades trigonométricas básicas.",
    explicacion=[
        r"Al dividir el teorema de Pitágoras $a^2+b^2=c^2$ por $c^2$ se obtiene la \textbf{identidad fundamental} "
        r"$\operatorname{sen}^2\alpha+\cos^2\alpha=1$.",
        r"Además, $\tan\alpha=\dfrac{\operatorname{sen}\alpha}{\cos\alpha}$, porque $\dfrac{a/c}{b/c}=\dfrac ab$. Como los "
        r"ángulos agudos son complementarios, el cateto opuesto a uno es el adyacente al otro: "
        r"$\operatorname{sen}\alpha=\cos(90^\circ-\alpha)$.",
    ],
    definiciones=[dict(titulo="Identidades", contenido=r"\operatorname{sen}^2\alpha+\cos^2\alpha=1\qquad\tan\alpha=\dfrac{\operatorname{sen}\alpha}{\cos\alpha}\qquad \operatorname{sen}\alpha=\cos(90^\circ-\alpha)")],
    pasos=[
        r"Identifica qué razón conoces.",
        r"Usa la identidad fundamental para obtener la otra.",
        r"Calcula la tangente como cociente.",
    ],
    ejemplos=[
        dict(enunciado=r"Si $\operatorname{sen}\alpha=0{,}6$ y $\alpha$ es agudo, calcula $\cos\alpha$ y $\tan\alpha$.",
             pasos=[r"$\cos^2\alpha=1-0{,}36=0{,}64\Rightarrow\cos\alpha=0{,}8$.", r"$\tan\alpha=\dfrac{0{,}6}{0{,}8}$."],
             resultado=r"$\cos\alpha=\ro{0{,}8}$ y $\tan\alpha=\ro{0{,}75}$"),
        dict(enunciado=r"Calcula $\operatorname{sen}^2 25^\circ+\operatorname{sen}^2 65^\circ$.",
             pasos=[r"$\operatorname{sen}65^\circ=\cos25^\circ$.", r"$\operatorname{sen}^2 25^\circ+\cos^2 25^\circ=1$."],
             resultado=r"$\ro{1}$"),
        dict(enunciado=r"Si $\cos\alpha=\dfrac{5}{13}$, calcula $\operatorname{sen}\alpha$.",
             pasos=[r"$\operatorname{sen}^2\alpha=1-\dfrac{25}{169}=\dfrac{144}{169}$."],
             resultado=r"$\operatorname{sen}\alpha=\ro{\dfrac{12}{13}}$"),
    ],
    error_frecuente=r"Escribir $\operatorname{sen}\alpha+\cos\alpha=1$: la identidad es con los cuadrados.",
    consejo=r"Si ves ángulos complementarios, cambia seno por coseno.",
)

B["2M-GEO-TRIG-07"] = dict(
    objetivo="Resolver problemas de elevación, depresión y componentes de vectores.",
    explicacion=[
        r"El \textbf{ángulo de elevación} se forma entre la horizontal y la visual hacia un objeto más alto que el "
        r"observador; el de \textbf{depresión}, entre la horizontal y la visual hacia uno más bajo. Ambos son iguales por ser "
        r"alternos entre paralelas.",
        r"Si se conoce la distancia horizontal $d$ y el ángulo $\alpha$, la altura es $x=d\tan\alpha$.",
        r"Un vector de módulo $|\vec v|$ que forma un ángulo $\theta$ con la horizontal tiene componentes "
        r"$v_x=|\vec v|\cos\theta$ y $v_y=|\vec v|\operatorname{sen}\theta$.",
    ],
    definiciones=[dict(titulo="Problemas", contenido=r"x=d\tan\alpha\qquad v_x=|\vec v|\cos\theta\qquad v_y=|\vec v|\,\operatorname{sen}\theta")],
    pasos=[
        r"Dibuja la situación y marca la horizontal.",
        r"Identifica el triángulo rectángulo y el ángulo.",
        r"Elige la razón y calcula.",
    ],
    ejemplos=[
        dict(enunciado=r"Desde $30$ m de la base de un edificio se ve su parte alta con un ángulo de elevación de $45^\circ$. ¿Qué altura tiene?",
             pasos=[r"$x=30\tan45^\circ=30\cdot1$."],
             resultado=r"$\ro{30}$ m"),
        dict(enunciado=r"Una fuerza de $10$ N forma $30^\circ$ con la horizontal. Calcula sus componentes.",
             pasos=[r"$v_x=10\cos30^\circ=5\sqrt3$.", r"$v_y=10\operatorname{sen}30^\circ=5$."],
             resultado=r"$v_x=\ro{5\sqrt3}$ N y $v_y=\ro{5}$ N"),
        dict(enunciado=r"Desde un faro de $40$ m de altura se ve un bote con un ángulo de depresión de $30^\circ$. ¿A qué distancia horizontal está el bote?",
             pasos=[r"El ángulo en el bote también es $30^\circ$: $\tan30^\circ=\dfrac{40}{d}$.", r"$d=\dfrac{40}{\sqrt3/3}=40\sqrt3$."],
             resultado=r"$d=\ro{40\sqrt3}\approx69{,}3$ m"),
    ],
    error_frecuente=r"Medir el ángulo de depresión desde la vertical: siempre se mide desde la horizontal.",
    consejo=r"Traslada el ángulo de depresión al punto bajo: forma el ángulo de elevación.",
)
