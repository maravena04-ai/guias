from aplicar import S, V, T

CARPETA = "contenido/datos/7B/tendencia"

ITEMS = [
    V("01", "M", r"La media de $4$, $6$ y $11$ es $7$.", True, r"$\dfrac{21}{3}=7$."),
    V("01", "A", r"Si se agrega un dato igual a la media, la media no cambia.", True, r"La suma aumenta en la media y el número de datos en $1$."),
    V("02", "B", r"La mediana de $3$, $8$, $5$, $1$, $9$ es $5$.", True, r"Ordenados: $1$, $3$, $5$, $8$, $9$; el central es $5$."),
    V("02", "M", r"En un conjunto con número par de datos, la mediana es el promedio de los dos datos centrales.", True, r"Así se define cuando no hay un único dato central."),
    V("03", "M", r"La moda de $2$, $3$, $3$, $5$, $5$, $5$ es $3$.", False, r"La moda es $5$, que aparece tres veces."),
    V("04", "B", r"El rango de $12$, $4$, $9$, $20$ es $16$.", True, r"$20-4=16$."),
    V("04", "M", r"El rango mide qué tan dispersos están los datos entre el mayor y el menor.", True, r"Es la diferencia entre el máximo y el mínimo."),
    V("05", "M", r"En una tabla de frecuencias, la media se calcula multiplicando cada valor por su frecuencia y dividiendo por el total.", True, r"$\bar x=\dfrac{\sum x_i f_i}{n}$."),
    V("07", "M", r"Dos cursos con igual media pueden tener rangos muy distintos.", True, r"Por ejemplo, $5,5,5$ y $1,5,9$ tienen media $5$."),
    V("03", "A", r"Si ningún dato se repite, el conjunto no tiene moda.", True, r"La moda requiere un valor con mayor frecuencia."),
    T("01", "B", "Relaciona cada conjunto con su media.", [("$2$, $4$, $6$", "$4$"), ("$5$, $5$, $8$", "$6$"), ("$1$, $2$, $3$, $14$", "$5$"), ("$10$, $20$", "$15$")], ["$3$"]),
    T("02", "M", "Relaciona cada conjunto con su mediana.", [("$1$, $4$, $7$", "$4$"), ("$2$, $3$, $9$, $10$", "$6$"), ("$5$, $1$, $8$, $2$, $6$", "$5$")], ["$3$"]),
    T("03", "B", "Relaciona cada conjunto con su moda.", [("$1$, $2$, $2$, $3$", "$2$"), ("rojo, azul, rojo, verde", "rojo"), ("$7$, $8$, $8$, $9$, $9$, $9$", "$9$")], ["azul"]),
    T("04", "M", "Relaciona cada conjunto con su rango.", [("$3$, $7$, $12$", "$9$"), ("$-2$, $0$, $5$", "$7$"), ("$15$, $15$, $15$", "$0$")], ["$12$"]),
    T("05", "A", r"Tabla: valor $1$ con frecuencia $2$, valor $2$ con frecuencia $5$, valor $3$ con frecuencia $3$. Relaciona.", [("total de datos", "$10$"), ("moda", "$2$"), ("media", "$2{,}1$"), ("suma de los datos", "$21$")], ["$3$"]),
    T("06", "M", "Relaciona cada medida con cómo la afecta un dato atípico muy alto.", [("media", "aumenta bastante"), ("mediana", "casi no cambia"), ("rango", "aumenta")], ["se vuelve cero"]),
    T("07", "A", "Curso A: $4$, $5$, $6$. Curso B: $1$, $5$, $9$. Relaciona.", [("media de A", "$5$"), ("rango de A", "$2$"), ("rango de B", "$8$")], ["$4$"]),
    T("01", "M", "Relaciona cada situación con la operación que la resuelve.", [("promedio de notas", "sumar y dividir por la cantidad"), ("nota central del curso", "ordenar y tomar el centro"), ("nota más repetida", "contar frecuencias")], ["multiplicar las notas"]),
]
