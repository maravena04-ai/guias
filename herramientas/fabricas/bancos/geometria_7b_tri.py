from aplicar import S, V, T

CARPETA = "contenido/geometria/7B/tri"

ITEMS = [
    # 01
    S("01", "B", "P", r"En el $\triangle ABC$, el ángulo $\beta$ está en el vértice:", r"$B$", (r"$A$", "confunde la notación"), (r"$C$", "confunde la notación"), (r"en el lado $b$", "confunde ángulo con lado")),
    S("01", "M", "R", r"Un triángulo escaleno tiene lados $a=7$, $b=a+3$ y $c=2a-5$. ¿Cuál es su perímetro?", r"$26$", (r"$17$", "suma solo $a$ y $b$"), (r"$19$", "olvida $a$"), (r"$24$", "calcula $c$ como $2a-7$")),
    S("01", "A", "A", r"¿Cuántos elementos primarios tiene un triángulo?", r"$6$: tres lados y tres ángulos", (r"$3$: tres lados", "olvida los ángulos"), (r"$3$: tres vértices", "confunde"), (r"$9$", "suma vértices")),
    # 02 clasificación
    S("02", "B", "R", r"Un triángulo con lados $5$, $5$ y $8$ cm es:", r"isósceles", (r"equilátero", "no compara los tres"), (r"escaleno", "no ve los iguales"), (r"rectángulo", "clasifica por ángulos sin datos")),
    S("02", "B", "R", r"Un triángulo con ángulos de $90^\circ$, $35^\circ$ y $55^\circ$ es:", r"rectángulo", (r"acutángulo", "mira los agudos"), (r"obtusángulo", "confunde"), (r"equiángulo", "confunde")),
    S("02", "M", "A", r"¿Puede un triángulo ser rectángulo e isósceles a la vez?", r"sí, con ángulos de $90^\circ$, $45^\circ$ y $45^\circ$", (r"no, porque el ángulo recto es único", "no lo imagina"), (r"solo si es equilátero", "contradice"), (r"no, porque sus lados serían iguales", "confunde")),
    S("02", "M", "A", r"Un triángulo equilátero también es:", r"acutángulo", (r"rectángulo", "confunde"), (r"obtusángulo", "confunde"), (r"escaleno", "contradice")),
    S("02", "A", "A", r"Un triángulo tiene un ángulo de $60^\circ$ y es isósceles. ¿Qué se puede concluir?", r"es equilátero", (r"es rectángulo", "sin razón"), (r"es obtusángulo", "sin razón"), (r"no se puede concluir nada", "no deduce")),
    # 03 ángulos
    S("03", "B", "R", r"Dos ángulos de un triángulo miden $35^\circ$ y $85^\circ$. ¿Cuánto mide el tercero?", r"$60^\circ$", (r"$120^\circ$", "suma"), (r"$50^\circ$", "resta los dados"), (r"$240^\circ$", r"resta de $360^\circ$")),
    S("03", "M", "R", r"Los ángulos de un triángulo miden $x$, $2x$ y $3x$. ¿Cuánto mide el mayor?", r"$90^\circ$", (r"$30^\circ$", "da $x$"), (r"$60^\circ$", "da $2x$"), (r"$180^\circ$", "da la suma")),
    S("03", "M", "R", r"Un ángulo exterior de un triángulo mide $110^\circ$ y uno de los interiores no adyacentes, $45^\circ$. ¿Cuánto mide el otro?", r"$65^\circ$", (r"$70^\circ$", "da el interior adyacente"), (r"$155^\circ$", "suma"), (r"$25^\circ$", r"resta de $180^\circ$ todo")),
    S("03", "M", "R", r"Los ángulos de un triángulo miden $x+10^\circ$, $2x$ y $3x-10^\circ$. ¿Cuánto vale $x$?", r"$30^\circ$", (r"$36^\circ$", r"ignora los $10^\circ$ y divide por $5$"), (r"$60^\circ$", "da un ángulo"), (r"$20^\circ$", "divide mal")),
    S("03", "A", "A", r"¿Por qué un triángulo no puede tener dos ángulos rectos?", r"porque sumarían $180^\circ$ y el tercero mediría $0^\circ$", (r"porque los lados serían iguales", "no es la razón"), (r"sí puede tenerlos", "desconoce la suma"), (r"porque la hipotenusa no existiría", "argumento incompleto")),
    S("03", "A", "R", r"Los ángulos exteriores de un triángulo miden $x$, $x+20^\circ$ y $x+40^\circ$. ¿Cuánto mide el menor?", r"$100^\circ$", (r"$40^\circ$", r"usa $180^\circ$"), (r"$120^\circ$", "da el del medio"), (r"$60^\circ$", "da el interior")),
    # 04 isósceles y equilátero
    S("04", "B", "R", r"En un triángulo isósceles, el ángulo del vértice mide $50^\circ$. ¿Cuánto mide cada ángulo basal?", r"$65^\circ$", (r"$130^\circ$", "no divide"), (r"$50^\circ$", "copia"), (r"$25^\circ$", "divide el dado")),
    S("04", "M", "R", r"Cada ángulo basal de un isósceles mide $72^\circ$. ¿Cuánto mide el ángulo del vértice?", r"$36^\circ$", (r"$108^\circ$", "resta solo uno"), (r"$72^\circ$", "copia"), (r"$144^\circ$", "suma")),
    S("04", "M", "R", r"Un triángulo equilátero tiene perímetro $27$ cm. ¿Cuánto mide cada lado?", r"$9$ cm", (r"$13{,}5$ cm", "divide por $2$"), (r"$81$ cm", "multiplica"), (r"$6{,}75$ cm", "divide por $4$")),
    S("04", "A", "A", r"En un triángulo isósceles, la altura desde el vértice:", r"es también bisectriz, transversal y simetral de la base", (r"es igual a los lados", "confunde"), (r"mide la mitad de la base", "confunde"), (r"no tiene propiedades especiales", "desconoce")),
    S("04", "A", "M", r"El techo de una casa es un triángulo isósceles cuyo ángulo superior mide $110^\circ$. ¿Qué inclinación tiene cada lado respecto de la horizontal?", r"$35^\circ$", (r"$70^\circ$", "no divide"), (r"$55^\circ$", r"divide $110^\circ$"), (r"$145^\circ$", "suma")),
    # 05 desigualdad
    S("05", "B", "A", r"¿Con cuál terna no se puede formar un triángulo?", r"$2$, $3$ y $6$", (r"$3$, $4$ y $5$", "no verifica"), (r"$4$, $4$ y $7$", "no verifica"), (r"$5$, $6$ y $10$", "no verifica")),
    S("05", "M", "R", r"Dos lados miden $4$ y $9$ cm. ¿Entre qué valores está el tercero?", r"entre $5$ y $13$ cm", (r"entre $4$ y $9$ cm", "usa los dados"), (r"entre $0$ y $13$ cm", "olvida la resta"), (r"entre $5$ y $9$ cm", "olvida la suma")),
    S("05", "M", "A", r"En el $\triangle ABC$, $a=5$, $b=8$ y $c=7$. ¿Cuál es el mayor ángulo?", r"$\beta$", (r"$\alpha$", "invierte la relación"), (r"$\gamma$", "confunde"), (r"son iguales", "no razona")),
    S("05", "A", "A", r"En un triángulo, $\alpha=70^\circ$ y $\beta=50^\circ$. ¿Cuál es el lado mayor?", r"$a$", (r"$b$", "confunde"), (r"$c$", r"no calcula $\gamma$"), (r"todos son iguales", "no razona")),
    S("05", "A", "M", r"Desde una casa hay $3$ km al colegio y $5$ km al mercado. ¿Cuál no puede ser la distancia entre el colegio y el mercado, si no están alineados con la casa?", r"$9$ km", (r"$3$ km", "no aplica la desigualdad"), (r"$5$ km", "no aplica la desigualdad"), (r"$7$ km", "no aplica la desigualdad")),
    # 06 congruencia
    S("06", "B", "P", r"Dos triángulos son congruentes cuando:", r"tienen la misma forma y el mismo tamaño", (r"solo la misma forma", "confunde con semejanza"), (r"solo el mismo perímetro", "insuficiente"), (r"solo la misma área", "insuficiente")),
    S("06", "M", "A", r"Dos triángulos tienen dos lados de $5$ y $7$ cm con un ángulo de $40^\circ$ entre ellos. ¿Por qué criterio son congruentes?", r"LAL", (r"ALA", "confunde"), (r"LLL", "falta un lado"), (r"no son congruentes", "desconoce el criterio")),
    S("06", "M", "A", r"¿Qué criterio permite asegurar que dos triángulos con un lado igual y los dos ángulos adyacentes iguales son congruentes?", r"ALA", (r"LAL", "confunde"), (r"LLL", "confunde"), (r"AAA", "no es criterio")),
    S("06", "A", "A", r"$\triangle PQR\cong\triangle XYZ$, $\overline{PQ}=6$ y $\angle R=50^\circ$. ¿Qué se sabe?", r"$\overline{XY}=6$ y $\angle Z=50^\circ$", (r"$\overline{YZ}=6$ y $\angle X=50^\circ$", "no respeta la correspondencia"), (r"$\overline{XZ}=6$ y $\angle Y=50^\circ$", "no respeta la correspondencia"), (r"nada", "desconoce")),
    S("06", "A", "A", r"¿Por qué un triángulo hecho con tres varillas fijas es rígido?", r"porque por LLL los tres lados determinan un único triángulo", (r"porque los ángulos suman $180^\circ$", "no explica la rigidez"), (r"porque es isósceles", "no necesariamente"), (r"no es rígido", "desconoce")),
    # 07 problemas
    S("07", "M", "M", r"Una escuadra tiene ángulos de $90^\circ$ y $30^\circ$. ¿Cuánto mide el tercero?", r"$60^\circ$", (r"$30^\circ$", "copia"), (r"$45^\circ$", "confunde escuadras"), (r"$120^\circ$", "suma")),
    S("07", "M", "M", r"Un cerco triangular tiene lados de $12$, $15$ y $20$ m. Si el metro de alambre cuesta $\$1.500$, ¿cuánto cuesta cercarlo con una vuelta?", r"$\$70.500$", (r"$\$47.000$", "multiplica mal"), (r"$\$40.500$", "suma dos lados"), (r"$\$30.000$", "usa un lado")),
    S("07", "A", "M", r"Un triángulo isósceles tiene perímetro $49$ cm y su base mide $8$ cm menos que cada lado igual. ¿Cuánto mide la base?", r"$11$ cm", (r"$19$ cm", "da el lado igual"), (r"$14$ cm", "divide mal"), (r"$8$ cm", "copia")),
    S("07", "A", "M", r"Un velero navega formando un triángulo: gira $120^\circ$ en el primer vértice y $130^\circ$ en el segundo (ángulos exteriores). ¿Cuánto gira en el tercero para volver al rumbo inicial?", r"$110^\circ$", (r"$70^\circ$", "da el interior"), (r"$250^\circ$", "suma"), (r"$50^\circ$", r"usa $180^\circ$")),
    # VF
    V("01", "M", r"En el $\triangle ABC$, el lado $c$ se opone al ángulo $\gamma$.", True, r"Cada lado se nombra con la letra del vértice opuesto."),
    V("02", "A", r"Un triángulo puede ser obtusángulo y equilátero.", False, r"El equilátero tiene sus tres ángulos de $60^\circ$."),
    V("04", "M", r"En un triángulo isósceles, los ángulos basales son iguales.", True, r"Se oponen a los lados iguales."),
    V("04", "A", r"Si un triángulo isósceles tiene un ángulo de $100^\circ$, ese es el ángulo del vértice.", True, r"Dos ángulos de $100^\circ$ sumarían más de $180^\circ$."),
    V("05", "A", r"Las medidas $5$, $7$ y $12$ forman un triángulo.", False, r"$5+7=12$, no es mayor que $12$."),
    V("06", "B", r"Si dos triángulos son congruentes, sus ángulos correspondientes son iguales.", True, r"La congruencia conserva todas las medidas."),
    V("06", "M", r"Dos triángulos con igual perímetro son congruentes.", False, r"Por ejemplo, $3$-$4$-$5$ y $4$-$4$-$4$."),
    V("07", "M", r"En un triángulo rectángulo isósceles, cada ángulo agudo mide $45^\circ$.", True, r"$\dfrac{90^\circ}{2}=45^\circ$."),
    # TP
    T("02", "M", "Relaciona cada terna de lados con la clasificación del triángulo.", [("$6$, $6$, $6$", "equilátero"), ("$5$, $5$, $7$", "isósceles"), ("$4$, $6$, $7$", "escaleno")], ["rectángulo isósceles"]),
    T("04", "B", "En un isósceles, relaciona el ángulo del vértice con cada ángulo basal.", [(r"$40^\circ$", r"$70^\circ$"), (r"$80^\circ$", r"$50^\circ$"), (r"$120^\circ$", r"$30^\circ$"), (r"$60^\circ$", r"$60^\circ$")], [r"$40^\circ$"]),
    T("05", "M", "Relaciona cada par de lados con el rango del tercero.", [("$3$ y $7$", "entre $4$ y $10$"), ("$5$ y $5$", "entre $0$ y $10$"), ("$6$ y $11$", "entre $5$ y $17$")], ["entre $3$ y $7$"]),
    T("06", "A", "Relaciona cada dato con el criterio de congruencia que lo usa.", [("tres lados iguales", "LLL"), ("dos lados y el ángulo comprendido", "LAL"), ("un lado y sus dos ángulos adyacentes", "ALA")], ["AAA"]),
    T("01", "B", "En el $\\triangle ABC$, relaciona cada ángulo con el lado opuesto.".replace("\\\\","\\"), [(r"$\alpha$", r"$a=\overline{BC}$"), (r"$\beta$", r"$b=\overline{AC}$"), (r"$\gamma$", r"$c=\overline{AB}$")], [r"$\overline{AA}$"]),
    T("07", "M", "Relaciona cada situación con la propiedad del triángulo que la resuelve.", [("estructura rígida de un puente", "congruencia LLL"), ("ángulo que falta en una escuadra", "suma de ángulos interiores"), ("distancia posible entre dos ciudades", "desigualdad triangular")], ["teorema de Tales"]),
    T("03", "A", "Relaciona cada ángulo interior con su ángulo exterior adyacente.", [(r"$35^\circ$", r"$145^\circ$"), (r"$90^\circ$", r"$90^\circ$"), (r"$110^\circ$", r"$70^\circ$")], [r"$55^\circ$"]),
]
