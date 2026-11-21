"""Teoría ampliada 3M-GEO-CIRC (Circunferencia)."""

CONTENIDO = "3M-GEO-CIRC"
CARPETA = "contenido/geometria/3M/circ"

B = {}

B["3M-GEO-CIRC-01"] = dict(
    objetivo="Reconocer los elementos de la circunferencia y aplicar sus propiedades básicas.",
    explicacion=[
        r"La \textbf{circunferencia} es el conjunto de puntos del plano que están a distancia $r$ del centro $O$. Una "
        r"\textbf{cuerda} une dos de sus puntos y el \textbf{diámetro} es la cuerda que pasa por el centro. Una "
        r"\textbf{secante} la corta en dos puntos y una \textbf{tangente} la toca en un solo punto.",
        r"Dos propiedades se usan constantemente. El radio trazado al punto de tangencia es \textbf{perpendicular} a la "
        r"tangente, y la perpendicular desde el centro a una cuerda la \textbf{dimidia}. En ambos casos aparece un triángulo "
        r"rectángulo donde se aplica Pitágoras.",
        r"Además, los dos segmentos tangentes trazados desde un punto exterior miden lo mismo.",
    ],
    definiciones=[dict(titulo="Propiedades", contenido=r"\overline{OT}\perp\text{tangente}\qquad\overline{PT_1}=\overline{PT_2}")],
    pasos=[
        r"Identifica el triángulo rectángulo (radio y tangente, o radio y media cuerda).",
        r"Ubica la hipotenusa.",
        r"Aplica el teorema de Pitágoras.",
    ],
    ejemplos=[
        dict(enunciado=r"Un punto $P$ está a $13$ cm del centro de una circunferencia de radio $5$ cm. ¿Cuánto mide el segmento tangente $\overline{PT}$?",
             pasos=[r"$\triangle OTP$ es rectángulo en $T$, con hipotenusa $OP=13$.", r"$PT=\sqrt{13^2-5^2}=\sqrt{144}$."],
             resultado=r"$\overline{PT}=\ro{12}$ cm"),
        dict(enunciado=r"Una cuerda de $16$ cm está a $6$ cm del centro. ¿Cuál es el radio?",
             pasos=[r"La perpendicular divide la cuerda en dos de $8$ cm.", r"$r=\sqrt{8^2+6^2}=\sqrt{100}$."],
             resultado=r"$r=\ro{10}$ cm"),
        dict(enunciado=r"Desde $P$ se trazan las tangentes $\overline{PA}$ y $\overline{PB}$. Si $PA=2x+3$ y $PB=x+8$, calcula $PA$.",
             pasos=[r"Los segmentos tangentes son iguales: $2x+3=x+8\Rightarrow x=5$."],
             resultado=r"$PA=\ro{13}$"),
    ],
    error_frecuente=r"Tomar como hipotenusa el radio cuando es la distancia del punto al centro.",
    consejo=r"Dibuja siempre el radio al punto de tangencia: aparece el ángulo recto.",
)

B["3M-GEO-CIRC-02"] = dict(
    objetivo="Relacionar el ángulo del centro y el ángulo inscrito.",
    explicacion=[
        r"El \textbf{ángulo del centro} tiene su vértice en $O$ y mide lo mismo que el arco que abarca.",
        r"El \textbf{ángulo inscrito} tiene su vértice sobre la circunferencia y sus lados son cuerdas. Mide la \textbf{mitad} "
        r"del ángulo del centro que abarca el mismo arco.",
        r"Consecuencias: todos los ángulos inscritos que abarcan el mismo arco son iguales, y todo ángulo inscrito en una "
        r"semicircunferencia mide $90^\circ$ (teorema de Thales).",
    ],
    definiciones=[dict(titulo="Ángulo inscrito", contenido=r"\beta=\dfrac{\alpha}{2}")],
    pasos=[
        r"Identifica el arco que abarca cada ángulo.",
        r"Relaciona: inscrito es la mitad del central.",
        r"Calcula.",
    ],
    ejemplos=[
        dict(enunciado=r"Un ángulo del centro mide $110^\circ$. ¿Cuánto mide un ángulo inscrito que abarca el mismo arco?",
             pasos=[r"$\dfrac{110^\circ}{2}$."],
             resultado=r"$\beta=\ro{55^\circ}$"),
        dict(enunciado=r"$\overline{AB}$ es un diámetro y $P$ es otro punto de la circunferencia. ¿Cuánto mide $\angle APB$?",
             pasos=[r"Abarca una semicircunferencia: $\dfrac{180^\circ}{2}$."],
             resultado=r"$\ro{90^\circ}$"),
        dict(enunciado=r"Dos ángulos inscritos abarcan el mismo arco; uno mide $3x+10^\circ$ y el otro $5x-20^\circ$. Calcula $x$.",
             pasos=[r"Son iguales: $3x+10=5x-20$."],
             resultado=r"$x=\ro{15^\circ}$; cada ángulo mide $55^\circ$"),
    ],
    error_frecuente=r"Duplicar el ángulo inscrito en lugar de dividir el central.",
    consejo=r"Si ves un diámetro, busca un ángulo recto.",
)

B["3M-GEO-CIRC-03"] = dict(
    objetivo="Calcular ángulos semiinscritos, interiores y exteriores.",
    explicacion=[
        r"El ángulo \textbf{semiinscrito} lo forman una cuerda y la tangente en uno de sus extremos: mide la mitad del arco "
        r"que abarca, igual que un inscrito.",
        r"El ángulo \textbf{interior} lo forman dos cuerdas que se cortan dentro del círculo: mide la \textbf{semisuma} de los "
        r"arcos que abarcan él y su opuesto por el vértice.",
        r"El ángulo \textbf{exterior} lo forman dos secantes (o tangentes) que se cortan fuera: mide la "
        r"\textbf{semidiferencia} entre el arco mayor y el menor que abarcan.",
    ],
    definiciones=[dict(titulo="Ángulos", contenido=r"x_{\text{semi}}=\dfrac{\text{arco}}{2}\qquad x_{\text{int}}=\dfrac{\text{arco}_1+\text{arco}_2}{2}\qquad x_{\text{ext}}=\dfrac{\text{arco}_1-\text{arco}_2}{2}")],
    pasos=[
        r"Ubica el vértice: sobre, dentro o fuera de la circunferencia.",
        r"Identifica los arcos que abarca.",
        r"Aplica la fórmula correspondiente.",
    ],
    ejemplos=[
        dict(enunciado=r"Dos cuerdas se cortan dentro de una circunferencia y abarcan arcos de $100^\circ$ y $90^\circ$. Calcula el ángulo.",
             pasos=[r"Interior: $\dfrac{100^\circ+90^\circ}{2}$."],
             resultado=r"$x=\ro{95^\circ}$"),
        dict(enunciado=r"Dos secantes se cortan fuera de la circunferencia y abarcan arcos de $130^\circ$ y $40^\circ$. Calcula el ángulo.",
             pasos=[r"Exterior: $\dfrac{130^\circ-40^\circ}{2}$."],
             resultado=r"$x=\ro{45^\circ}$"),
        dict(enunciado=r"Una tangente y una cuerda forman un ángulo que abarca un arco de $140^\circ$. ¿Cuánto mide?",
             pasos=[r"Semiinscrito: $\dfrac{140^\circ}{2}$."],
             resultado=r"$\ro{70^\circ}$"),
    ],
    error_frecuente=r"Sumar los arcos para un ángulo exterior: en el exterior se restan.",
    consejo=r"Dentro se suma, fuera se resta, sobre se toma la mitad.",
)

B["3M-GEO-CIRC-04"] = dict(
    objetivo="Aplicar la propiedad de los ángulos opuestos de un cuadrilátero inscrito.",
    explicacion=[
        r"Un cuadrilátero está \textbf{inscrito} si sus cuatro vértices están sobre una circunferencia. Dos ángulos opuestos "
        r"son inscritos y abarcan arcos que juntos completan los $360^\circ$; como cada uno mide la mitad de su arco, suman "
        r"$180^\circ$: son \textbf{suplementarios}.",
        r"Recíprocamente, si los ángulos opuestos de un cuadrilátero suman $180^\circ$, se puede inscribir en una "
        r"circunferencia. Por eso un rectángulo es inscriptible, pero un rombo que no es cuadrado no lo es.",
    ],
    definiciones=[dict(titulo="Cuadrilátero inscrito", contenido=r"\alpha+\gamma=180^\circ\qquad\beta+\delta=180^\circ")],
    pasos=[
        r"Identifica los pares de ángulos opuestos.",
        r"Plantea que suman $180^\circ$.",
        r"Resuelve.",
    ],
    ejemplos=[
        dict(enunciado=r"En un cuadrilátero inscrito, $\alpha=75^\circ$. ¿Cuánto mide su ángulo opuesto $\gamma$?",
             pasos=[r"$180^\circ-75^\circ$."],
             resultado=r"$\gamma=\ro{105^\circ}$"),
        dict(enunciado=r"¿Se puede inscribir en una circunferencia un rombo que no es cuadrado?",
             pasos=[r"Sus ángulos opuestos son iguales; suman $180^\circ$ solo si ambos miden $90^\circ$."],
             resultado=r"\ro{no}"),
        dict(enunciado=r"En un cuadrilátero inscrito $ABCD$, $\angle A=2x$ y $\angle C=x+30^\circ$. Calcula los ángulos.",
             pasos=[r"$2x+x+30=180\Rightarrow x=50$."],
             resultado=r"$\angle A=\ro{100^\circ}$ y $\angle C=\ro{80^\circ}$"),
    ],
    error_frecuente=r"Sumar ángulos consecutivos en lugar de opuestos.",
    consejo=r"Opuestos suplementarios: es la «prueba» para saber si es inscriptible.",
)

B["3M-GEO-CIRC-05"] = dict(
    objetivo="Aplicar las relaciones métricas entre cuerdas, secantes y tangentes.",
    explicacion=[
        r"Si dos cuerdas se cortan, el producto de los segmentos de una es igual al producto de los segmentos de la otra. Se "
        r"demuestra con triángulos semejantes formados por ángulos inscritos.",
        r"Si desde un punto exterior se trazan dos secantes, el producto de cada secante completa por su parte exterior es el "
        r"mismo. Si una de ellas es tangente, ese producto es el cuadrado de la tangente.",
    ],
    definiciones=[dict(titulo="Relaciones métricas", contenido=r"a\cdot b=c\cdot d\qquad a(a+b)=c(c+d)\qquad t^2=a(a+b)")],
    pasos=[
        r"Identifica si son cuerdas, secantes o tangente.",
        r"Escribe la relación correspondiente.",
        r"Despeja la incógnita.",
    ],
    ejemplos=[
        dict(enunciado=r"Dos cuerdas se cortan; una queda dividida en $a=4$ y $b=6$, y la otra tiene un segmento $c=3$. Calcula el otro segmento $d$.",
             pasos=[r"$4\cdot6=3d$."],
             resultado=r"$d=\ro{8}$"),
        dict(enunciado=r"Desde un punto exterior, una secante tiene parte exterior $4$ y parte interior $5$. Calcula la tangente desde el mismo punto.",
             pasos=[r"$t^2=4(4+5)=36$."],
             resultado=r"$t=\ro{6}$"),
        dict(enunciado=r"Dos secantes salen del mismo punto. La primera tiene parte exterior $3$ y total $12$; la segunda, parte exterior $4$. ¿Cuánto mide la segunda completa?",
             pasos=[r"$3\cdot12=4\cdot x$."],
             resultado=r"$x=\ro{9}$"),
    ],
    error_frecuente=r"Multiplicar la parte exterior por la parte interior en una secante: es exterior por total.",
    consejo=r"En las secantes, «lo de afuera por el total».",
)

B["3M-GEO-CIRC-06"] = dict(
    objetivo="Resolver problemas de contexto con propiedades de la circunferencia.",
    explicacion=[
        r"Ruedas, poleas, relojes, arcos de puentes y túneles se modelan con circunferencias. El radio perpendicular a la "
        r"tangente, el teorema de Thales y las relaciones métricas permiten calcular distancias que no se pueden medir "
        r"directamente.",
        r"En un arco, la \textbf{luz} $\ell$ es el ancho y la \textbf{flecha} $f$ es la altura. Como la luz es una cuerda y la "
        r"flecha está sobre un diámetro, la relación de cuerdas da $\left(\dfrac\ell2\right)^2=f(2r-f)$.",
    ],
    definiciones=[dict(titulo="Luz y flecha", contenido=r"\left(\dfrac{\ell}{2}\right)^2=f(2r-f)")],
    pasos=[
        r"Dibuja la situación e identifica la circunferencia.",
        r"Reconoce la propiedad que se aplica.",
        r"Calcula e interpreta.",
    ],
    ejemplos=[
        dict(enunciado=r"Un puente en arco tiene $24$ m de luz y $6$ m de flecha. ¿Cuál es el radio del arco?",
             pasos=[r"$12^2=6(2r-6)\Rightarrow144=12r-36$."],
             resultado=r"$r=\ro{15}$ m"),
        dict(enunciado=r"Una isla circular tiene radio $5$ km y un faro está a $13$ km de su centro. ¿Qué distancia hay del faro al punto de tangencia de la visual a la costa?",
             pasos=[r"$\sqrt{13^2-5^2}$."],
             resultado=r"$\ro{12}$ km"),
        dict(enunciado=r"Una correa rodea dos poleas; desde un punto $P$ salen dos tramos tangentes a una polea y uno mide $40$ cm. ¿Cuánto mide el otro?",
             pasos=[r"Los segmentos tangentes desde un punto son iguales."],
             resultado=r"$\ro{40}$ cm"),
    ],
    error_frecuente=r"Usar la luz completa en lugar de su mitad.",
    consejo=r"Un buen dibujo muestra qué triángulo rectángulo aparece.",
)
