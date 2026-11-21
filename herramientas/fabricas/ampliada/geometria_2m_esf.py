"""Teoría ampliada 2M-GEO-ESF (Esfera)."""

CONTENIDO = "2M-GEO-ESF"
CARPETA = "contenido/geometria/2M/esf"

B = {}

B["2M-GEO-ESF-01"] = dict(
    objetivo="Reconocer los elementos de la esfera y calcular secciones planas.",
    explicacion=[
        r"La \textbf{superficie esférica} de centro $O$ y radio $r$ es el conjunto de los puntos del espacio que están a "
        r"distancia $r$ de $O$. La \textbf{esfera} es el cuerpo que esa superficie encierra. Se genera al girar un "
        r"semicírculo en torno a su diámetro $d=2r$.",
        r"Todo plano que corta a la esfera determina un \textbf{círculo}. Si el plano pasa por el centro, se obtiene un "
        r"\textbf{círculo máximo}, de radio $r$. Si el plano está a distancia $a$ del centro, el radio $s$ de la sección "
        r"cumple el teorema de Pitágoras: $r^2=a^2+s^2$, porque el radio de la esfera, la distancia al plano y el radio de "
        r"la sección forman un triángulo rectángulo.",
    ],
    definiciones=[dict(titulo="Elementos", contenido=r"d=2r\qquad s=\sqrt{r^2-a^2}")],
    pasos=[
        r"Identifica el radio $r$ de la esfera.",
        r"Si hay un plano secante, identifica su distancia $a$ al centro.",
        r"Aplica $s=\sqrt{r^2-a^2}$.",
    ],
    ejemplos=[
        dict(enunciado=r"Una pelota tiene $14$ cm de diámetro. ¿Cuál es su radio?",
             pasos=[r"$r=\dfrac d2=\dfrac{14}{2}$."],
             resultado=r"$r=\ro{7}$ cm"),
        dict(enunciado=r"Una esfera de radio $10$ cm se corta con un plano a $6$ cm del centro. ¿Qué radio tiene la sección?",
             pasos=[r"$s=\sqrt{10^2-6^2}=\sqrt{64}$."],
             resultado=r"un círculo de radio $\ro{8}$ cm"),
        dict(enunciado=r"Una naranja de radio $5$ cm se corta y la cara del corte tiene radio $3$ cm. ¿A qué distancia del centro se cortó?",
             pasos=[r"$a=\sqrt{r^2-s^2}=\sqrt{25-9}=4$."],
             resultado=r"a $\ro{4}$ cm del centro"),
    ],
    error_frecuente=r"Confundir radio y diámetro, o sumar los cuadrados cuando corresponde restarlos.",
    consejo=r"Dibuja el corte de perfil: aparece el triángulo rectángulo con hipotenusa $r$.",
)

B["2M-GEO-ESF-02"] = dict(
    objetivo="Calcular el área de la superficie esférica.",
    explicacion=[
        r"El área de la esfera es igual a la de \textbf{cuatro círculos máximos}: $A=4\pi r^2$. Arquímedes mostró que también "
        r"es igual al área lateral del cilindro que la contiene ($2\pi r\cdot2r$).",
        r"La esfera no tiene red: no se puede desplegar en un plano sin deformarla. Una semiesfera tiene un casquete de área "
        r"$2\pi r^2$; si es maciza, se suma el círculo de la base y su área total es $3\pi r^2$.",
    ],
    definiciones=[dict(titulo="Área de la esfera", contenido=r"A=4\pi r^2")],
    pasos=[
        r"Identifica el radio.",
        r"Reemplaza en $A=4\pi r^2$.",
        r"Si es semiesfera, decide si incluye la base.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el área de una esfera de radio $3$ cm.",
             pasos=[r"$4\pi\cdot3^2=4\pi\cdot9$."],
             resultado=r"$A=\ro{36\pi}$ cm$^2$"),
        dict(enunciado=r"Una esfera tiene área $100\pi$ cm$^2$. ¿Cuál es su radio?",
             pasos=[r"$4\pi r^2=100\pi\Rightarrow r^2=25$."],
             resultado=r"$r=\ro{5}$ cm"),
        dict(enunciado=r"Se pinta por fuera una cúpula semiesférica de $6$ m de radio (sin el piso). ¿Qué superficie se pinta?",
             pasos=[r"Casquete: $2\pi r^2=2\pi\cdot36$."],
             resultado=r"$\ro{72\pi}\approx226$ m$^2$"),
    ],
    error_frecuente=r"Usar el diámetro en vez del radio en la fórmula.",
    consejo=r"Si el radio se duplica, el área se cuadruplica.",
)

B["2M-GEO-ESF-03"] = dict(
    objetivo="Calcular el volumen de la esfera y aplicar el teorema de Arquímedes.",
    explicacion=[
        r"Si una esfera de radio $r$ se inscribe en un cilindro de radio $r$ y altura $2r$, y en ese cilindro se inscribe un "
        r"cono, sus volúmenes están en la razón $1:2:3$ (cono, esfera, cilindro).",
        r"Por lo tanto, la esfera ocupa $\dfrac23$ del cilindro: $V=\dfrac23\cdot\pi r^2\cdot2r=\dfrac43\pi r^3$.",
    ],
    definiciones=[dict(titulo="Volumen de la esfera", contenido=r"V=\dfrac43\pi r^3\qquad V_{\text{cono}}:V_{\text{esfera}}:V_{\text{cilindro}}=1:2:3")],
    pasos=[
        r"Identifica el radio.",
        r"Calcula $r^3$.",
        r"Multiplica por $\dfrac43\pi$.",
    ],
    ejemplos=[
        dict(enunciado=r"Calcula el volumen de una esfera de radio $3$ cm.",
             pasos=[r"$\dfrac43\pi\cdot27=36\pi$."],
             resultado=r"$V=\ro{36\pi}$ cm$^3$"),
        dict(enunciado=r"Un cilindro de $90\pi$ cm$^3$ contiene exactamente una esfera. ¿Cuál es el volumen de la esfera?",
             pasos=[r"La esfera es $\dfrac23$ del cilindro: $\dfrac23\cdot90\pi$."],
             resultado=r"$\ro{60\pi}$ cm$^3$"),
        dict(enunciado=r"Una esfera tiene volumen $288\pi$ cm$^3$. ¿Cuál es su radio?",
             pasos=[r"$\dfrac43\pi r^3=288\pi\Rightarrow r^3=216$."],
             resultado=r"$r=\ro{6}$ cm"),
    ],
    error_frecuente=r"Elevar el radio al cuadrado: en el volumen va al cubo.",
    consejo=r"Área con $r^2$, volumen con $r^3$: las unidades lo confirman (cm$^2$ y cm$^3$).",
)

B["2M-GEO-ESF-04"] = dict(
    objetivo="Relacionar áreas y volúmenes de cuerpos semejantes.",
    explicacion=[
        r"Dos cuerpos son \textbf{semejantes} si uno es una ampliación o reducción del otro. Todas las esferas son semejantes "
        r"entre sí, y también todos los cubos.",
        r"Si la razón de semejanza (entre longitudes) es $k$, las áreas están en razón $k^2$, porque se multiplican dos "
        r"longitudes, y los volúmenes en razón $k^3$, porque se multiplican tres.",
    ],
    definiciones=[dict(titulo="Razones de semejanza", contenido=r"\dfrac{L_2}{L_1}=k\qquad\dfrac{A_2}{A_1}=k^2\qquad\dfrac{V_2}{V_1}=k^3")],
    pasos=[
        r"Calcula $k$ con dos longitudes correspondientes.",
        r"Usa $k^2$ para áreas y $k^3$ para volúmenes.",
        r"Multiplica el dato conocido.",
    ],
    ejemplos=[
        dict(enunciado=r"Dos esferas tienen radios $2$ y $6$ cm. ¿Cuántas veces mayores son el área y el volumen de la grande?",
             pasos=[r"$k=\dfrac62=3$."],
             resultado=r"área $\ro{9}$ veces y volumen $\ro{27}$ veces"),
        dict(enunciado=r"Dos conos semejantes tienen alturas $4$ y $12$ cm. El menor tiene volumen $12\pi$ cm$^3$. ¿Cuál es el volumen del mayor?",
             pasos=[r"$k=3$; $k^3=27$.", r"$12\pi\cdot27$."],
             resultado=r"$\ro{324\pi}$ cm$^3$"),
        dict(enunciado=r"Un globo esférico se infla hasta duplicar su radio. ¿Por cuánto se multiplica el aire que contiene?",
             pasos=[r"$k=2$; $k^3=8$."],
             resultado=r"por $\ro{8}$"),
    ],
    error_frecuente=r"Multiplicar el volumen por $k$: el volumen se multiplica por $k^3$.",
    consejo=r"Lineal $k$, cuadrado $k^2$, cúbico $k^3$.",
)

B["2M-GEO-ESF-05"] = dict(
    objetivo="Resolver problemas con cuerpos compuestos que incluyen esferas.",
    explicacion=[
        r"Cápsulas, silos, tanques de gas y conos de helado combinan esferas o semiesferas con cilindros y conos. El volumen "
        r"total es la suma de los volúmenes de las partes. Dos semiesferas iguales forman una esfera completa.",
        r"Si un cuerpo se funde y se moldea de nuevo, o se sumerge en un líquido, su \textbf{volumen se conserva}: se plantea "
        r"una ecuación igualando volúmenes.",
    ],
    definiciones=[dict(titulo="Cuerpos compuestos", contenido=r"V=V_1+V_2\qquad V_{\text{antes}}=V_{\text{después}}")],
    pasos=[
        r"Descompón el cuerpo en partes conocidas.",
        r"Calcula cada volumen.",
        r"Suma, o iguala volúmenes si hay fusión o desplazamiento.",
    ],
    ejemplos=[
        dict(enunciado=r"Una cápsula es un cilindro de largo $1$ cm y radio $0{,}3$ cm con una semiesfera en cada extremo. Calcula su volumen.",
             pasos=[r"Cilindro: $\pi\cdot0{,}09\cdot1=0{,}09\pi$.", r"Dos semiesferas forman una esfera: $\dfrac43\pi\cdot0{,}027=0{,}036\pi$."],
             resultado=r"$\ro{0{,}126\pi}$ cm$^3$"),
        dict(enunciado=r"Una esfera metálica de radio $6$ cm se funde y se moldea como cilindro de radio $6$ cm. ¿Qué altura tiene?",
             pasos=[r"$\dfrac43\pi\cdot216=288\pi$.", r"$\pi\cdot36\cdot h=288\pi\Rightarrow h=8$."],
             resultado=r"$h=\ro{8}$ cm"),
        dict(enunciado=r"Un vaso cilíndrico de radio $4$ cm tiene agua. Se sumerge una bolita de radio $3$ cm. ¿Cuánto sube el agua?",
             pasos=[r"Volumen desplazado: $\dfrac43\pi\cdot27=36\pi$.", r"$\pi\cdot16\cdot h=36\pi\Rightarrow h=2{,}25$."],
             resultado=r"sube $\ro{2{,}25}$ cm"),
    ],
    error_frecuente=r"Sumar dos semiesferas como dos esferas completas.",
    consejo=r"En fusiones, el volumen se mantiene aunque la forma cambie.",
)
