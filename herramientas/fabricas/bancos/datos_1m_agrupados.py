from aplicar import S, V, T

CARPETA = "contenido/datos/1M/agrupados"

ITEMS = [
    S("01", "B", "R", r"Las estaturas de un curso van de $148$ a $177$ cm y se quieren agrupar en $6$ intervalos de igual amplitud. ¿Qué amplitud conviene?", r"$5$ cm", (r"$29$ cm", "usa el rango"), (r"$6$ cm", "usa el número de intervalos"), (r"$4{,}8$ cm", "divide sin redondear hacia arriba")),
    S("01", "M", "R", r"Un intervalo tiene marca de clase $32{,}5$ y amplitud $5$. ¿Cuál es el intervalo?", r"$[30,35)$", (r"$[32{,}5;37{,}5)$", "empieza en la marca"), (r"$[27{,}5;32{,}5)$", "termina en la marca"), (r"$[25,40)$", "usa amplitud $15$")),
    S("02", "M", "M", r"Los tiempos de traslado al colegio (en minutos) se agrupan: $[0,10)$: $8$; $[10,20)$: $14$; $[20,30)$: $6$; $[30,40)$: $2$. ¿Qué porcentaje tarda menos de $20$ minutos?", r"$\approx73\%$", (r"$\approx47\%$", "toma solo $[10,20)$"), (r"$22\%$", "usa la cantidad como porcentaje"), (r"$\approx27\%$", "calcula el complemento")),
    S("03", "M", "M", r"Una tienda agrupa el gasto de $50$ clientes: $[0,10)$ mil: $20$; $[10,20)$ mil: $25$; $[20,30)$ mil: $5$. ¿Cuál es el gasto medio aproximado?", r"$\$12.000$", (r"$\$15.000$", "promedia las marcas sin ponderar"), (r"$\$10.000$", "usa el intervalo más frecuente"), (r"$\$600.000$", "no divide por $n$")),
    S("04", "A", "A", r"¿Por qué la moda de datos agrupados es solo una estimación?", r"porque se desconocen los valores exactos dentro del intervalo modal", (r"porque la fórmula está mal", "sin razón"), (r"porque siempre hay dos modas", "confunde"), (r"porque depende de la media", "confunde")),
    S("05", "M", "A", r"En una tabla de puntajes, $P_{80}=620$. ¿Cómo se interpreta?", r"el $80\%$ de los estudiantes obtuvo menos de $620$ puntos", (r"$80$ estudiantes obtuvieron $620$", "confunde con frecuencia"), (r"el $80\%$ obtuvo más de $620$", "invierte"), (r"el puntaje máximo es $620$", "confunde")),
    S("06", "M", "A", r"En un histograma simétrico con un solo máximo, ¿qué relación hay entre media, mediana y moda?", r"son aproximadamente iguales", (r"la media es mucho mayor", "corresponde a asimetría positiva"), (r"la moda es mucho mayor", "corresponde a asimetría negativa"), (r"no se pueden comparar", "no razona")),
    S("06", "A", "A", r"Los sueldos de una empresa forman un histograma con cola larga a la derecha. ¿Qué medida representa mejor el sueldo típico?", r"la mediana", (r"la media", "es arrastrada por la cola"), (r"el máximo", "no es típico"), (r"el rango", "no es de tendencia central")),
    V("01", "B", r"La marca de clase es el punto medio del intervalo.", True, r"Se calcula como la semisuma de los extremos."),
    V("01", "M", r"Todos los intervalos de una tabla deben tener siempre la misma amplitud.", False, r"Es lo habitual, pero puede haber intervalos de distinta amplitud."),
    V("02", "B", r"La frecuencia relativa de un intervalo es su frecuencia absoluta dividida por el total.", True, r"$h_i=\dfrac{f_i}{n}$."),
    V("02", "M", r"Al agrupar datos en intervalos se pierde información sobre los valores individuales.", True, r"Solo se conoce cuántos datos caen en cada intervalo."),
    V("03", "M", r"Para calcular la media agrupada se multiplica cada marca de clase por su frecuencia.", True, r"$\bar x\approx\dfrac{\sum x_i f_i}{n}$."),
    V("04", "B", r"El intervalo modal es el de mayor frecuencia absoluta.", True, r"Es donde se concentran más datos (con amplitudes iguales)."),
    V("04", "M", r"El intervalo mediano es el primero cuya frecuencia acumulada alcanza la mitad de los datos.", True, r"Allí está el dato central."),
    V("05", "M", r"El decil $5$ coincide con la mediana.", True, r"Ambos dejan el $50\%$ de los datos bajo ellos."),
    V("05", "A", r"En datos agrupados, los cuartiles se estiman interpolando dentro del intervalo.", True, r"Se supone que los datos se reparten uniformemente en él."),
    V("06", "M", r"En un histograma con cola a la izquierda, la media suele ser menor que la mediana.", True, r"Los valores bajos extremos arrastran la media."),
    V("06", "A", r"La ojiva permite estimar gráficamente la mediana.", True, r"Se busca el valor cuya frecuencia acumulada es $\dfrac n2$."),
    T("01", "B", "Relaciona cada intervalo con su marca de clase.", [("$[10,20)$", "$15$"), ("$[0,4)$", "$2$"), ("$[150,155)$", "$152{,}5$"), ("$[40,60)$", "$50$")], ["$20$"]),
    T("02", "M", "Tabla con $n=40$: $f_1=6$, $f_2=10$, $f_3=14$, $f_4=10$. Relaciona.", [("$F_2$", "$16$"), ("$F_3$", "$30$"), ("$h_3$", "$0{,}35$"), ("$F_4$", "$40$")], ["$24$"]),
    T("03", "M", "Relaciona cada tabla (marcas de clase y frecuencias) con su media.", [("$5$, $15$ con $f=1$, $1$", "$10$"), ("$10$, $20$ con $f=3$, $1$", "$12{,}5$"), ("$2$, $6$, $10$ con $f=1$, $2$, $1$", "$6$")], ["$15$"]),
    T("06", "B", "Relaciona cada gráfico con lo que representa.", [("histograma", "frecuencias por intervalo"), ("ojiva", "frecuencias acumuladas"), ("polígono de frecuencias", "une las marcas de clase")], ["frecuencias por categoría"]),
    T("06", "M", "Relaciona cada forma del histograma con la relación entre media y mediana.", [("simétrico", "media y mediana parecidas"), ("cola a la derecha", "media mayor que la mediana"), ("cola a la izquierda", "media menor que la mediana")], ["media igual al rango"]),
    T("05", "M", r"Con $n=80$, relaciona cada medida con su posición.", [(r"$Q_1$", "$20$"), (r"$Q_3$", "$60$"), (r"$P_{90}$", "$72$"), (r"$D_3$", "$24$")], ["$80$"]),
    T("04", "A", "Relaciona cada medida con el intervalo de referencia.", [("moda", "intervalo de mayor frecuencia"), ("mediana", "intervalo donde $F_i$ alcanza $n/2$"), ("primer cuartil", "intervalo donde $F_i$ alcanza $n/4$")], ["el último intervalo"]),
    T("03", "A", "Relaciona cada situación con la medida más adecuada.", [("ingresos con algunos muy altos", "mediana"), ("talla de polera más vendida", "moda"), ("notas sin valores extremos", "media")], ["rango"]),
]
