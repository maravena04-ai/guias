from aplicar import S, V, T

CARPETA = "contenido/datos/1M/dos_variables"

ITEMS = [
    S("01", "M", "M", r"En una encuesta a $80$ estudiantes, $45$ usan transporte público; de ellos, $20$ son de 1° medio. ¿Cuántos usuarios de transporte público no son de 1° medio?", r"$25$", (r"$35$", "resta $45$ de $80$"), (r"$60$", "resta $20$ de $80$"), (r"$65$", "suma")),
    S("02", "M", "M", r"En el curso A, $12$ de $30$ leen a diario; en el curso B, $15$ de $45$. ¿Qué curso tiene mayor proporción de lectores?", r"el A, con $40\%$ frente a $33{,}3\%$", (r"el B, porque tiene más lectores", "compara cantidades"), (r"son iguales", "no calcula"), (r"el B, con $45\%$", "usa el total como porcentaje")),
    S("03", "M", "A", r"¿Qué representa cada punto en una nube de puntos de estatura y masa?", r"un estudiante con su estatura y su masa", (r"el promedio del curso", "confunde"), (r"una frecuencia", "confunde con histograma"), (r"una categoría", "confunde con barras")),
    S("04", "M", "A", r"Las ventas de paraguas y la cantidad de lluvia tienen una relación positiva fuerte. ¿Qué se puede afirmar?", r"cuando llueve más, tienden a venderse más paraguas", (r"vender paraguas hace que llueva", "confunde correlación con causalidad"), (r"no hay relación", "contradice"), (r"siempre que llueve se venden exactamente más paraguas", "confunde tendencia con regla exacta")),
    S("04", "A", "M", r"Una recta de tendencia entre horas de estudio ($x$) y nota ($y$) es $y=0{,}3x+4{,}2$. ¿Qué nota se estima para $5$ horas?", r"$5{,}7$", (r"$1{,}5$", "olvida sumar"), (r"$4{,}5$", "suma $0{,}3$"), (r"$21{,}3$", "multiplica mal")),
    S("05", "A", "A", r"En una nube de dos colores (curso A en azul y B en rojo), casi todos los puntos azules están sobre una recta y los rojos bajo ella. Esto indica que:", r"los cursos se diferencian claramente en esas variables", (r"los cursos son iguales", "contradice"), (r"hay un error en los datos", "sin razón"), (r"una variable causa la otra", "confunde")),
    V("01", "B", r"Una tabla de doble entrada cruza dos variables.", True, r"Cada celda corresponde a una combinación de categorías."),
    V("01", "M", r"En una tabla de doble entrada, el total general es la suma de los totales de fila.", True, r"Y también la suma de los totales de columna."),
    V("02", "M", r"El porcentaje por fila se calcula dividiendo cada celda por el total general.", False, r"Se divide por el total de su fila."),
    V("02", "A", r"Si el $50\%$ de los hombres y el $50\%$ de las mujeres prefieren un deporte, entonces el $50\%$ del curso lo prefiere.", True, r"Es un promedio ponderado de valores iguales."),
    V("03", "B", r"En una nube de puntos, cada eje representa una variable cuantitativa.", True, r"Así se ubica cada individuo."),
    V("03", "M", r"Si los puntos de una nube están muy dispersos, la relación entre las variables es débil.", True, r"No siguen una tendencia clara."),
    V("04", "B", r"Una relación negativa significa que cuando una variable aumenta, la otra tiende a disminuir.", True, r"Es la definición de relación negativa."),
    V("04", "M", r"La recta de tendencia pasa siempre por todos los puntos de la nube.", False, r"Solo resume la tendencia; los puntos se reparten a su alrededor."),
    V("05", "M", r"Una nube de dos colores permite comparar dos grupos en las mismas dos variables.", True, r"Cada color identifica un grupo."),
    V("06", "M", r"Que el $70\%$ de quienes desayunan aprueben y solo el $50\%$ de quienes no lo hacen sugiere una asociación entre desayunar y aprobar.", True, r"Los porcentajes por fila difieren."),
    T("01", "M", "Tabla: Hombres (sí $12$, no $8$); Mujeres (sí $15$, no $5$). Relaciona.", [("total de hombres", "$20$"), ("total de «sí»", "$27$"), ("total general", "$40$"), ("total de «no»", "$13$")], ["$23$"]),
    T("02", "M", "Con la tabla Hombres (sí $12$, no $8$) y Mujeres (sí $15$, no $5$), relaciona.", [("porcentaje de hombres que dice sí", r"$60\%$"), ("porcentaje de mujeres que dice sí", r"$75\%$"), ("porcentaje del total que dice sí", r"$67{,}5\%$")], [r"$27\%$"]),
    T("04", "B", "Relaciona cada par de variables con el tipo de relación esperado.", [("edad de un auto y su precio", "negativa"), ("estatura y número de calzado", "positiva"), ("número de teléfono y nota en Matemática", "sin relación")], ["perfecta"]),
    T("04", "M", r"Recta de tendencia $y=2x+10$. Relaciona cada $x$ con el valor estimado.", [("$x=0$", "$10$"), ("$x=5$", "$20$"), ("$x=12$", "$34$")], ["$24$"]),
    T("03", "M", "Relaciona cada forma de la nube con su descripción.", [("puntos que suben de izquierda a derecha", "relación positiva"), ("puntos que bajan de izquierda a derecha", "relación negativa"), ("puntos sin forma definida", "sin relación clara")], ["relación causal"]),
    T("06", "A", "Relaciona cada afirmación con su evaluación.", [("los países con más chocolate tienen más premios Nobel, así que el chocolate da inteligencia", "confunde correlación con causalidad"), ("estimar la nota de quien estudia $100$ horas con una recta hecha para $0$ a $10$ horas", "extrapola demasiado"), ("comparar dos cursos de distinto tamaño con porcentajes", "uso correcto")], ["muestra representativa"]),
    T("02", "B", "Relaciona cada pregunta con el total por el que se divide.", [("¿qué porcentaje de las mujeres usa lentes?", "total de mujeres"), ("¿qué porcentaje del curso usa lentes?", "total general"), ("¿qué porcentaje de quienes usan lentes son mujeres?", "total que usa lentes")], ["total de hombres"]),
    T("05", "M", "Relaciona cada elemento de una nube de dos colores con lo que representa.", [("color", "el grupo al que pertenece cada individuo"), ("eje horizontal", "la primera variable"), ("eje vertical", "la segunda variable")], ["la frecuencia"]),
]
