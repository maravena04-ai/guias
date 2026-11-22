from aplicar import S, V, T

CARPETA = "contenido/datos/8B/posicion"

ITEMS = [
    V("01", "B", r"El segundo cuartil coincide con la mediana.", True, r"Ambos dejan el $50\%$ de los datos bajo ellos."),
    V("01", "M", r"Para calcular cuartiles hay que ordenar los datos.", True, r"Las medidas de posición dependen del orden."),
    V("01", "A", r"El rango intercuartílico es $Q_3-Q_1$.", True, r"Mide la dispersión del $50\%$ central."),
    V("02", "M", r"Si un estudiante está en el percentil $80$, obtuvo el $80\%$ del puntaje máximo.", False, r"Significa que supera o iguala al $80\%$ de los estudiantes, no que obtuvo ese porcentaje del puntaje."),
    V("02", "B", r"El percentil $25$ es igual al primer cuartil.", True, r"Ambos dejan el $25\%$ de los datos bajo ellos."),
    V("03", "M", r"En una tabla de frecuencias, la frecuencia acumulada permite ubicar los cuartiles.", True, r"Se busca el valor donde la acumulada alcanza el $25\%$, $50\%$ o $75\%$ del total."),
    V("04", "M", r"Los bigotes de un diagrama de cajón llegan hasta el mínimo y el máximo cuando no hay datos atípicos.", True, r"Así se construye el diagrama básico."),
    V("04", "A", r"Si la caja de un diagrama es muy angosta, los datos centrales están muy concentrados.", True, r"Un rango intercuartílico pequeño indica poca dispersión central."),
    V("05", "M", r"Dos cursos con igual mediana pueden tener diagramas de cajón muy distintos.", True, r"Pueden diferir en cuartiles, mínimo y máximo."),
    V("06", "M", r"Usar íconos de distinto tamaño para representar cantidades puede engañar al lector.", True, r"El ojo compara áreas, no alturas."),
    T("01", "B", r"Datos ordenados: $2$, $4$, $5$, $7$, $8$, $10$, $12$. Relaciona.", [(r"$Q_1$", "$4$"), (r"$Q_2$", "$7$"), (r"$Q_3$", "$10$"), ("mínimo", "$2$")], ["$5$"]),
    T("02", "M", "Relaciona cada percentil con su significado.", [(r"$P_{10}$", r"deja el $10\%$ de los datos bajo él"), (r"$P_{50}$", "es la mediana"), (r"$P_{75}$", "es el tercer cuartil")], ["es la media"]),
    T("04", "M", "Diagrama de cajón: mínimo $3$, $Q_1=6$, mediana $8$, $Q_3=11$, máximo $15$. Relaciona.", [("rango", "$12$"), ("rango intercuartílico", "$5$"), ("porcentaje de datos entre $6$ y $11$", r"$50\%$"), ("porcentaje de datos sobre $11$", r"$25\%$")], [r"$75\%$"]),
    T("05", "A", "Relaciona cada comparación de diagramas de cajón con su conclusión.", [("una mediana más alta", "mejor rendimiento típico"), ("una caja más ancha", "datos centrales más dispersos"), ("un bigote derecho muy largo", "algunos valores altos alejados")], ["más datos en total"]),
    T("06", "M", "Relaciona cada manipulación gráfica con su efecto.", [("eje vertical que no parte en cero", "exagera diferencias"), ("escalas distintas en dos gráficos comparados", "dificulta comparar"), ("gráfico circular en $3$D inclinado", "agranda los sectores cercanos")], ["muestra datos exactos"]),
    T("03", "M", r"Notas de $20$ estudiantes. Frecuencias acumuladas: nota $4$: $3$; nota $5$: $9$; nota $6$: $16$; nota $7$: $20$. Relaciona.", [(r"$Q_1$ (dato $5$)", "$5$"), ("mediana (datos $10$ y $11$)", "$6$"), (r"estudiantes con nota $7$", "$4$")], ["$9$"]),
    T("01", "A", "Relaciona cada medida con lo que indica.", [("primer cuartil", r"el $25\%$ de los datos está bajo él"), ("mediana", r"divide los datos en dos mitades"), ("tercer cuartil", r"el $75\%$ de los datos está bajo él")], [r"el $100\%$ está bajo él"]),
    T("02", "A", "Puntajes de una prueba: $P_{20}=420$, $P_{50}=510$, $P_{90}=650$. Relaciona.", [("$650$ puntos", r"supera al $90\%$"), ("$510$ puntos", "está en la mediana"), ("$420$ puntos", r"supera al $20\%$")], [r"supera al $100\%$"]),
]
