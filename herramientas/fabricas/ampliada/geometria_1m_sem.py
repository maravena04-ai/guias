"""Teoría ampliada 1M-GEO-SEM (Semejanza)."""

CONTENIDO = "1M-GEO-SEM"
CARPETA = "contenido/geometria/1M/sem"

B = {}

B["1M-GEO-SEM-01"] = dict(
    objetivo="Reconocer figuras semejantes y calcular la razón de semejanza.",
    explicacion=[
        r"Dos polígonos son \textbf{semejantes} (se escribe $\sim$) si tienen la misma forma: sus ángulos correspondientes son "
        r"iguales y sus lados \textbf{homólogos} (correspondientes) son proporcionales.",
        r"La constante de proporcionalidad $k$ entre los lados es la \textbf{razón de semejanza}. Si $k>1$ la segunda figura "
        r"es una ampliación de la primera; si $k<1$, una reducción.",
        r"El orden de las letras indica la correspondencia: en $\triangle ABC\sim\triangle DEF$, $A$ corresponde a $D$, $B$ "
        r"a $E$ y $C$ a $F$; así, $\overline{AB}$ es homólogo de $\overline{DE}$.",
    ],
    definiciones=[dict(titulo="Semejanza", contenido=r"\triangle ABC\sim\triangle DEF\ \Leftrightarrow\ \dfrac{\overline{DE}}{\overline{AB}}=\dfrac{\overline{EF}}{\overline{BC}}=\dfrac{\overline{DF}}{\overline{AC}}=k")],
    pasos=[
        r"Identifica los lados homólogos (por el orden de las letras o por los ángulos).",
        r"Calcula los cocientes entre lados homólogos.",
        r"Si todos son iguales, la figura es semejante y ese valor es $k$.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Son semejantes un rectángulo de $4\times6$ y otro de $6\times9$?",
             pasos=[r"Ángulos: todos rectos.", r"$\dfrac64=1{,}5$ y $\dfrac96=1{,}5$."],
             resultado=r"\ro{sí}, con razón $1{,}5$"),
        dict(enunciado=r"Si $\triangle ABC\sim\triangle DEF$ con $\overline{AB}=6$, $\overline{DE}=9$ y $\overline{BC}=8$, calcula $\overline{EF}$.",
             pasos=[r"$k=\dfrac96=1{,}5$.", r"$\overline{EF}=1{,}5\cdot8=12$."],
             resultado=r"$\overline{EF}=\ro{12}$"),
        dict(enunciado=r"¿Son semejantes un rectángulo de $2\times3$ y otro de $4\times5$?",
             pasos=[r"$\dfrac42=2$ y $\dfrac53\approx1{,}67$: distintos."],
             resultado=r"\ro{no}"),
    ],
    error_frecuente=r"Pensar que dos rectángulos siempre son semejantes porque tienen ángulos iguales: además, los lados deben ser proporcionales.",
    consejo=r"Compara siempre el lado mayor con el mayor y el menor con el menor.",
)

B["1M-GEO-SEM-02"] = dict(
    objetivo="Relacionar la razón de semejanza con perímetros, áreas y volúmenes.",
    explicacion=[
        r"Si dos figuras son semejantes con razón $k$, \textbf{todos} sus elementos lineales (lados, perímetros, alturas, "
        r"radios, diagonales) están en razón $k$.",
        r"Las \textbf{áreas} están en razón $k^2$, porque cada área depende de dos longitudes. Si son cuerpos, los "
        r"\textbf{volúmenes} están en razón $k^3$, porque dependen de tres longitudes.",
        r"Por ejemplo, si se duplican todas las medidas de una caja, su superficie se multiplica por $4$ y su volumen por $8$.",
    ],
    definiciones=[dict(titulo="Razones", contenido=r"\dfrac{P'}{P}=k\qquad\dfrac{A'}{A}=k^2\qquad\dfrac{V'}{V}=k^3")],
    pasos=[
        r"Determina $k$ a partir de dos longitudes homólogas.",
        r"Elige la potencia según la magnitud: $k$, $k^2$ o $k^3$.",
        r"Multiplica o divide según corresponda.",
    ],
    ejemplos=[
        dict(enunciado=r"Dos figuras semejantes tienen razón $\dfrac{2}{5}$ (menor a mayor). Si el perímetro mayor es $60$ cm, ¿cuál es el menor?",
             pasos=[r"$P_{\text{menor}}=\dfrac25\cdot60=24$."],
             resultado=r"\ro{$24$ cm}"),
        dict(enunciado=r"Dos botellas semejantes miden $20$ y $30$ cm de alto. Si la menor contiene $400$ mL, ¿cuánto contiene la mayor?",
             pasos=[r"$k=\dfrac{30}{20}=1{,}5$.", r"Volumen: $1{,}5^3=3{,}375$.", r"$400\cdot3{,}375=1{.}350$."],
             resultado=r"\ro{$1{.}350$ mL}"),
        dict(enunciado=r"Dos triángulos semejantes tienen áreas $18$ y $50$ cm$^2$. ¿Cuál es la razón entre sus lados?",
             pasos=[r"$k^2=\dfrac{50}{18}=\dfrac{25}{9}$.", r"$k=\dfrac53$."],
             resultado=r"$k=\ro{\dfrac{5}{3}}$"),
    ],
    error_frecuente=r"Usar $k$ para áreas o volúmenes: con alturas $20$ y $30$, la botella mayor no contiene $600$ mL.",
    consejo=r"Dimensión de la magnitud = exponente de $k$: longitud $1$, área $2$, volumen $3$.",
)

B["1M-GEO-SEM-03"] = dict(
    objetivo="Aplicar los criterios de semejanza de triángulos.",
    explicacion=[
        r"Para probar que dos triángulos son semejantes no es necesario comprobar todos los ángulos y lados: basta con uno de "
        r"estos \textbf{criterios}.",
        r"\textbf{AA}: dos pares de ángulos iguales (el tercero es igual automáticamente, porque suman $180^\circ$). "
        r"\textbf{LAL}: dos pares de lados proporcionales y el ángulo comprendido entre ellos igual. \textbf{LLL}: los tres "
        r"pares de lados proporcionales.",
        r"Una vez probada la semejanza, se pueden calcular lados desconocidos con la razón $k$.",
    ],
    definiciones=[dict(titulo="Criterios", contenido=r"\text{AA}\qquad\text{LAL}\qquad\text{LLL}")],
    pasos=[
        r"Revisa qué datos tienes: ángulos, lados o ambos.",
        r"Elige el criterio que se puede verificar con esos datos.",
        r"Verifica y concluye.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Son semejantes los triángulos de lados $6$, $8$, $12$ y $9$, $12$, $18$?",
             pasos=[r"Ordenados: $\dfrac96=\dfrac{12}{8}=\dfrac{18}{12}=1{,}5$."],
             resultado=r"\ro{sí}, por \ro{LLL}"),
        dict(enunciado=r"Un triángulo tiene ángulos $40^\circ$ y $75^\circ$; otro tiene $65^\circ$ y $40^\circ$. ¿Son semejantes?",
             pasos=[r"Tercer ángulo del primero: $180-40-75=65^\circ$.", r"Ambos tienen $40^\circ$ y $65^\circ$."],
             resultado=r"\ro{sí}, por \ro{AA}"),
        dict(enunciado=r"Dos triángulos tienen un ángulo de $50^\circ$ comprendido entre lados $4$ y $6$ en uno, y $6$ y $9$ en el otro. ¿Son semejantes?",
             pasos=[r"$\dfrac64=\dfrac96=1{,}5$ y el ángulo comprendido es igual."],
             resultado=r"\ro{sí}, por \ro{LAL}"),
    ],
    error_frecuente=r"Usar LAL con un ángulo que no está entre los dos lados proporcionales.",
    consejo=r"Con ángulos, piensa en AA; con tres lados, LLL; con mezcla, LAL.",
)

B["1M-GEO-SEM-04"] = dict(
    objetivo="Aplicar situaciones de semejanza que se deducen del criterio AA.",
    explicacion=[
        r"Del criterio AA se deducen varios casos: dos triángulos equiláteros siempre son semejantes; dos triángulos "
        r"rectángulos con un ángulo agudo igual también; y dos isósceles con igual ángulo del vértice.",
        r"Una recta \textbf{paralela} a un lado de un triángulo determina un triángulo pequeño semejante al original, porque "
        r"los ángulos correspondientes entre paralelas son iguales.",
        r"Dos segmentos que se cortan entre dos paralelas forman dos triángulos semejantes opuestos por el vértice (figura "
        r"de «reloj de arena»).",
    ],
    definiciones=[dict(titulo="Paralela a un lado", contenido=r"\overline{DE}\parallel\overline{BC}\ \Rightarrow\ \dfrac{\overline{AD}}{\overline{AB}}=\dfrac{\overline{AE}}{\overline{AC}}=\dfrac{\overline{DE}}{\overline{BC}}")],
    pasos=[
        r"Identifica los dos triángulos semejantes y sus vértices correspondientes.",
        r"Plantea la proporción con lados homólogos.",
        r"Despeja el lado desconocido.",
    ],
    ejemplos=[
        dict(enunciado=r"En $\triangle ABC$, $\overline{DE}\parallel\overline{BC}$ con $D$ en $\overline{AB}$. Si $\overline{AD}=4$, $\overline{DB}=6$ y $\overline{BC}=15$, calcula $\overline{DE}$.",
             pasos=[r"$\overline{AB}=4+6=10$.", r"$\dfrac{\overline{DE}}{15}=\dfrac{4}{10}\Rightarrow\overline{DE}=6$."],
             resultado=r"$\overline{DE}=\ro{6}$"),
        dict(enunciado=r"En un «reloj de arena», $\overline{AB}\parallel\overline{CD}$ y los segmentos se cortan en $P$. Si $\overline{PA}=4$, $\overline{PC}=10$ y $\overline{AB}=6$, calcula $\overline{CD}$.",
             pasos=[r"$\triangle PAB\sim\triangle PCD$ con $k=\dfrac{10}{4}=2{,}5$.", r"$\overline{CD}=2{,}5\cdot6=15$."],
             resultado=r"$\overline{CD}=\ro{15}$"),
        dict(enunciado=r"¿Son semejantes dos triángulos rectángulos si uno tiene un ángulo de $35^\circ$ y el otro uno de $55^\circ$?",
             pasos=[r"El primero tiene ángulos $90^\circ$, $35^\circ$ y $55^\circ$.", r"Comparte $90^\circ$ y $55^\circ$ con el segundo."],
             resultado=r"\ro{sí}, por AA"),
    ],
    error_frecuente=r"Usar $\overline{DB}$ en lugar de $\overline{AB}$ en la proporción: hay que comparar el triángulo pequeño con el grande completo.",
    consejo=r"Dibuja los dos triángulos por separado, con sus vértices correspondientes en la misma posición.",
)

B["1M-GEO-SEM-05"] = dict(
    objetivo="Aplicar el teorema de Tales y dividir segmentos en una razón dada.",
    explicacion=[
        r"El \textbf{teorema de Tales} dice que si tres o más rectas paralelas son cortadas por dos transversales, los "
        r"segmentos que determinan en una transversal son proporcionales a los segmentos correspondientes en la otra.",
        r"El recíproco también es válido: si los segmentos son proporcionales, las rectas son paralelas.",
        r"Con Tales se puede dividir un segmento en partes proporcionales usando regla y compás: se traza una semirrecta "
        r"auxiliar, se marcan partes iguales y se trazan paralelas.",
    ],
    definiciones=[dict(titulo="Teorema de Tales", contenido=r"L_1\parallel L_2\parallel L_3\ \Rightarrow\ \dfrac{a}{b}=\dfrac{c}{d}")],
    pasos=[
        r"Identifica los segmentos correspondientes en cada transversal.",
        r"Plantea la proporción.",
        r"Despeja y comprueba.",
    ],
    ejemplos=[
        dict(enunciado=r"Tres paralelas cortan a dos transversales. En la primera se forman segmentos $a=3$ y $b=5$; en la segunda, $c=4{,}5$ y $d$. Calcula $d$.",
             pasos=[r"$\dfrac35=\dfrac{4{,}5}{d}$.", r"$3d=22{,}5\Rightarrow d=7{,}5$."],
             resultado=r"$d=\ro{7{,}5}$"),
        dict(enunciado=r"Divide un segmento de $12$ cm en la razón $1:2$.",
             pasos=[r"$3$ partes iguales de $4$ cm.", r"$1\cdot4$ y $2\cdot4$."],
             resultado=r"\ro{$4$ cm} y \ro{$8$ cm}"),
        dict(enunciado=r"En dos transversales se forman segmentos $6$ y $9$, y $8$ y $12$. ¿Son paralelas las rectas?",
             pasos=[r"$\dfrac69=\dfrac23$ y $\dfrac{8}{12}=\dfrac23$: son proporcionales."],
             resultado=r"\ro{sí}, por el recíproco de Tales"),
    ],
    error_frecuente=r"Mezclar segmentos de distintas transversales en la misma razón de forma desordenada.",
    consejo=r"Escribe la proporción como «arriba/abajo en una = arriba/abajo en la otra».",
)

B["1M-GEO-SEM-06"] = dict(
    objetivo="Aplicar el teorema de Euclides en triángulos rectángulos.",
    explicacion=[
        r"En un triángulo rectángulo, la altura $h$ trazada sobre la hipotenusa $c$ la divide en dos segmentos: $p$ y $q$, "
        r"las \textbf{proyecciones} de los catetos $a$ y $b$ sobre la hipotenusa.",
        r"Esa altura forma dos triángulos rectángulos más pequeños, semejantes entre sí y al original (por AA). De esas "
        r"semejanzas salen las relaciones del \textbf{teorema de Euclides}: la altura al cuadrado es el producto de las "
        r"proyecciones, $h^2=pq$; y cada cateto al cuadrado es la hipotenusa por su proyección, $a^2=cp$ y $b^2=cq$.",
        r"Además, comparando dos formas de calcular el área, $h=\dfrac{ab}{c}$.",
    ],
    definiciones=[dict(titulo="Teorema de Euclides", contenido=r"h^2=p\cdot q\qquad a^2=c\cdot p\qquad b^2=c\cdot q\qquad h=\dfrac{a\cdot b}{c}")],
    pasos=[
        r"Identifica la hipotenusa, la altura y las proyecciones.",
        r"Elige la relación que conecta los datos con la incógnita.",
        r"Calcula y verifica con Pitágoras.",
    ],
    ejemplos=[
        dict(enunciado=r"En un triángulo rectángulo, las proyecciones de los catetos miden $p=16$ y $q=9$. Calcula $h$, $a$ y $b$.",
             pasos=[r"$h^2=16\cdot9=144\Rightarrow h=12$.", r"$c=25$; $a^2=25\cdot16=400\Rightarrow a=20$.",
                    r"$b^2=25\cdot9=225\Rightarrow b=15$."],
             resultado=r"$h=\ro{12}$, $a=\ro{20}$, $b=\ro{15}$"),
        dict(enunciado=r"Un triángulo rectángulo tiene catetos $8$ y $6$ e hipotenusa $10$. Calcula la altura sobre la hipotenusa.",
             pasos=[r"$h=\dfrac{8\cdot6}{10}=4{,}8$."],
             resultado=r"$h=\ro{4{,}8}$"),
        dict(enunciado=r"La hipotenusa mide $13$ y la proyección de un cateto, $\dfrac{25}{13}$. Calcula ese cateto.",
             pasos=[r"$a^2=13\cdot\dfrac{25}{13}=25$."],
             resultado=r"$a=\ro{5}$"),
    ],
    error_frecuente=r"Asociar a cada cateto la proyección equivocada: la proyección de $a$ es el segmento adyacente a $a$.",
    consejo=r"Comprueba que $p+q=c$ y que $a^2+b^2=c^2$.",
)

B["1M-GEO-SEM-07"] = dict(
    objetivo="Resolver problemas de alturas inaccesibles con sombras, espejos y escalas.",
    explicacion=[
        r"Los rayos del sol llegan \textbf{paralelos}, así que, a la misma hora, un objeto vertical y su sombra forman un "
        r"triángulo rectángulo semejante al que forma otro objeto con su sombra. Así se puede medir la altura de un árbol o "
        r"un edificio sin subir a él.",
        r"En un \textbf{espejo} plano en el suelo, el ángulo de incidencia es igual al de reflexión; por eso la persona y el "
        r"objeto forman con el espejo dos triángulos semejantes.",
    ],
    definiciones=[dict(titulo="Sombras", contenido=r"\dfrac{\text{altura}_1}{\text{sombra}_1}=\dfrac{\text{altura}_2}{\text{sombra}_2}")],
    pasos=[
        r"Dibuja los dos triángulos rectángulos semejantes.",
        r"Plantea la proporción con alturas y distancias horizontales.",
        r"Despeja la altura desconocida.",
    ],
    ejemplos=[
        dict(enunciado=r"Una persona de $1{,}6$ m proyecta una sombra de $2$ m. A la misma hora, un árbol proyecta una sombra de $15$ m. ¿Cuánto mide el árbol?",
             pasos=[r"$\dfrac{1{,}6}{2}=\dfrac{x}{15}$.", r"$x=0{,}8\cdot15=12$."],
             resultado=r"\ro{$12$ m}"),
        dict(enunciado=r"Un espejo en el suelo está a $6$ m de un árbol. Una persona, a $1{,}5$ m del espejo, ve en él la copa del árbol. Sus ojos están a $1{,}6$ m del suelo. ¿Cuánto mide el árbol?",
             pasos=[r"$\dfrac{1{,}6}{1{,}5}=\dfrac{x}{6}$.", r"$x=\dfrac{1{,}6\cdot6}{1{,}5}=6{,}4$."],
             resultado=r"\ro{$6{,}4$ m}"),
        dict(enunciado=r"Un poste de $3$ m proyecta una sombra de $4$ m. ¿Cuál es la sombra de un edificio de $24$ m a la misma hora?",
             pasos=[r"$\dfrac34=\dfrac{24}{s}\Rightarrow s=32$."],
             resultado=r"\ro{$32$ m}"),
    ],
    error_frecuente=r"Mezclar en la proporción la altura de un objeto con la sombra del otro en el mismo lado.",
    consejo=r"Escribe la proporción «altura sobre sombra» para ambos objetos.",
)
