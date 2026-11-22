from aplicar import S, V, T

CARPETA = "contenido/datos/7B/tablas"

ITEMS = [
    V("02", "M", r"Para estimar la comida favorita de un colegio basta encuestar a los estudiantes de un solo curso.", False, r"La muestra no sería representativa del colegio completo."),
    V("04", "B", r"La frecuencia acumulada de un valor suma su frecuencia con las de los valores anteriores.", True, r"Es la definición de frecuencia acumulada."),
    V("05", "B", r"En un gráfico de barras, la altura de cada barra representa la frecuencia.", True, r"Así se lee el gráfico de barras."),
    V("06", "M", r"En un gráfico circular, un sector de $90^\circ$ representa el $25\%$ de los datos.", True, r"$\dfrac{90}{360}=\dfrac14=25\%$."),
    V("06", "A", r"Un gráfico circular es adecuado para mostrar la temperatura de cada día de un mes.", False, r"Para variaciones en el tiempo conviene un gráfico de líneas."),
    V("08", "M", r"En un gráfico de líneas, una línea que sube indica que la variable aumentó.", True, r"La pendiente positiva indica aumento."),
    T("03", "B", "Una encuesta a $20$ personas. Relaciona cada frecuencia absoluta con su frecuencia relativa.", [("$5$", "$0{,}25$"), ("$8$", "$0{,}4$"), ("$2$", "$0{,}1$"), ("$10$", "$0{,}5$")], ["$0{,}8$"]),
    T("06", "M", "Relaciona cada porcentaje con el ángulo de su sector circular.", [(r"$50\%$", r"$180^\circ$"), (r"$25\%$", r"$90^\circ$"), (r"$10\%$", r"$36^\circ$"), (r"$20\%$", r"$72^\circ$")], [r"$100^\circ$"]),
    T("01", "M", "Relaciona cada término con su ejemplo en un estudio sobre los estudiantes de un colegio.", [("población", "todos los estudiantes del colegio"), ("muestra", "$60$ estudiantes elegidos al azar"), ("variable", "horas de sueño"), ("dato", "$8$ horas")], ["el director"]),
    T("04", "M", r"Frecuencias absolutas $4$, $6$, $7$, $3$ (total $20$). Relaciona cada valor con su frecuencia acumulada.", [("primer valor", "$4$"), ("segundo valor", "$10$"), ("tercer valor", "$17$"), ("cuarto valor", "$20$")], ["$13$"]),
    T("05", "B", "Relaciona cada elemento de un gráfico de barras con lo que muestra.", [("eje horizontal", "las categorías"), ("eje vertical", "las frecuencias"), ("título", "el tema del gráfico")], ["la media"]),
    T("07", "M", "Relaciona cada gráfico con su característica.", [("histograma", "rectángulos juntos sobre intervalos"), ("gráfico de barras", "barras separadas por categoría"), ("polígono de frecuencias", "une los puntos medios de los rectángulos")], ["sectores de un círculo"]),
    T("08", "A", "Relaciona cada situación con el gráfico más adecuado.", [("evolución del precio del pan en $12$ meses", "gráfico de líneas"), ("distribución del presupuesto familiar", "gráfico circular"), ("estaturas agrupadas en intervalos", "histograma"), ("deporte favorito por curso", "gráfico de barras")], ["tabla de doble entrada"]),
    T("02", "A", "Relaciona cada forma de elegir la muestra con su característica.", [("sorteo entre todos", "al azar y representativa"), ("solo los amigos del encuestador", "sesgada por cercanía"), ("solo quienes responden en redes sociales", "sesgada por autoselección")], ["censo completo"]),
]
