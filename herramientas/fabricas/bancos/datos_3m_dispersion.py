from aplicar import S, V, T

CARPETA = "contenido/datos/3M/dispersion"

ITEMS = [
    S("04", "M", "M", r"Dos máquinas llenan botellas de $500$ mL. La A tiene desviación estándar $2$ mL y la B, $8$ mL, con igual media. ¿Cuál es más confiable?", r"la A, porque sus llenados varían menos", (r"la B, porque varía más", "invierte"), (r"son iguales, porque tienen igual media", "ignora la dispersión"), (r"no se puede saber", "no interpreta")),
    S("06", "A", "M", r"Un curso tiene estatura media $160$ cm ($\sigma=8$) y masa media $55$ kg ($\sigma=6$). ¿Qué variable es relativamente más dispersa?", r"la masa, con $CV\approx10{,}9\%$", (r"la estatura, porque $8>6$", r"compara $\sigma$ con distinta unidad"), (r"son iguales", "no calcula"), (r"la estatura, con $CV=20\%$", "calcula mal")),
    S("07", "A", "M", r"Dos inversiones tienen rentabilidad media $6\%$; la A con $\sigma=1\%$ y la B con $\sigma=5\%$. ¿Qué afirmación es correcta?", r"la B es más riesgosa", (r"la A es más riesgosa", "invierte"), (r"la B rinde más", "confunde dispersión con media"), (r"ambas tienen el mismo riesgo", r"ignora $\sigma$")),
    V("01", "B", r"El rango es la diferencia entre el dato mayor y el menor.", True, r"Es su definición."),
    V("01", "M", r"El rango es muy sensible a los datos atípicos.", True, r"Depende solo de los extremos."),
    V("02", "M", r"La desviación media es el promedio de las distancias de los datos a la media.", True, r"$DM=\dfrac{\sum|x_i-\bar x|}{n}$."),
    V("02", "A", r"La suma de las desviaciones $x_i-\bar x$, sin valor absoluto, siempre es $0$.", True, r"Las desviaciones positivas y negativas se compensan."),
    V("03", "M", r"La varianza de $2$, $4$, $6$ es $\dfrac83$.", True, r"Media $4$; $\dfrac{4+0+4}{3}=\dfrac83$."),
    V("03", "A", r"Si cada dato se multiplica por $3$, la varianza se multiplica por $3$.", False, r"Se multiplica por $9$."),
    V("04", "M", r"Si cada dato se multiplica por $3$, la desviación estándar se multiplica por $3$.", True, r"$\sigma(3X)=3\sigma(X)$."),
    V("05", "M", r"En una tabla de frecuencias, la varianza se calcula ponderando cada desviación al cuadrado por su frecuencia.", True, r"$\sigma^2=\dfrac{\sum f_i(x_i-\bar x)^2}{n}$."),
    V("06", "M", r"El coeficiente de variación no tiene unidad de medida.", True, r"Es el cociente entre $\sigma$ y $\bar x$, con la misma unidad."),
    V("06", "A", r"Un coeficiente de variación de $5\%$ indica datos más homogéneos que uno de $25\%$.", True, r"Menor $CV$ significa menor dispersión relativa."),
    V("07", "M", r"Para elegir entre dos proveedores con igual tiempo medio de entrega conviene el de menor desviación estándar.", True, r"Sus entregas son más predecibles."),
    V("07", "A", r"Dos conjuntos con la misma media y la misma desviación estándar tienen necesariamente los mismos datos.", False, r"Por ejemplo, $\{1,3\}$ y $\{1,1,3,3\}$ tienen media $2$ y desviación estándar $1$."),
    T("03", "M", "Relaciona cada conjunto con su varianza.", [("$5$, $5$, $5$", "$0$"), ("$1$, $3$", "$1$"), ("$2$, $4$, $6$", r"$\dfrac83$"), ("$0$, $4$", "$4$")], ["$2$"]),
    T("04", "M", "Relaciona cada varianza con su desviación estándar.", [("$9$", "$3$"), ("$16$", "$4$"), ("$2{,}25$", "$1{,}5$"), ("$0{,}04$", "$0{,}2$")], ["$81$"]),
    T("06", "A", "Relaciona cada caso con su coeficiente de variación.", [(r"$\bar x=50$, $\sigma=5$", r"$10\%$"), (r"$\bar x=20$, $\sigma=5$", r"$25\%$"), (r"$\bar x=80$, $\sigma=4$", r"$5\%$")], [r"$4\%$"]),
    T("01", "M", "Datos: $2$, $5$, $7$, $8$, $10$, $13$, $20$. Relaciona.", [("rango", "$18$"), (r"$Q_1$", "$5$"), (r"$Q_3$", "$13$"), ("rango intercuartílico", "$8$")], ["$10$"]),
    T("04", "B", "Relaciona cada transformación de los datos con su efecto en $\\sigma$.".replace("\\\\","\\"), [("sumar $10$ a cada dato", "no cambia"), ("multiplicar cada dato por $2$", "se duplica"), ("multiplicar cada dato por $-1$", "no cambia (valor absoluto)")], ["se hace negativa"]),
    T("07", "M", "Relaciona cada decisión con la medida que la apoya.", [("elegir el bus con horario más regular", "menor desviación estándar"), ("comparar dispersión de sueldos en pesos y en dólares", "coeficiente de variación"), ("resumir la dispersión con datos atípicos", "rango intercuartílico")], ["la moda"]),
    T("02", "M", "Datos $1$, $3$, $5$, $7$ (media $4$). Relaciona.", [("desviación media", "$2$"), ("varianza", "$5$"), ("rango", "$6$")], ["$4$"]),
    T("05", "A", r"Tabla: valor $1$ con $f=2$, valor $3$ con $f=6$, valor $5$ con $f=2$. Relaciona.", [("media", "$3$"), ("varianza", r"$1{,}6$"), (r"$n$", "$10$")], ["$2$"]),
]
