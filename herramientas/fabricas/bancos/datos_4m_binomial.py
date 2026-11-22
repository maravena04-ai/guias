from aplicar import S, V, T

CARPETA = "contenido/datos/4M/binomial"

ITEMS = [
    S("01", "B", "P", r"¿Cuál de estos es un experimento de Bernoulli?", r"lanzar una moneda y observar si sale cara", (r"lanzar un dado y anotar el número", "tiene seis resultados"), (r"medir la estatura de una persona", "es continua"), (r"contar autos en una hora", "no tiene dos resultados")),
    S("03", "M", "M", r"Un jugador de básquetbol encesta el $70\%$ de sus tiros libres. Si lanza $3$, ¿cuál es la probabilidad de que enceste los $3$?", r"$0{,}343$", (r"$0{,}7$", "considera un tiro"), (r"$2{,}1$", "multiplica por $3$"), (r"$0{,}027$", "usa la probabilidad de fallar")),
    S("03", "A", "M", r"El $10\%$ de las ampolletas sale defectuosa. En una caja de $4$, ¿cuál es la probabilidad de que exactamente $1$ sea defectuosa?", r"$0{,}2916$", (r"$0{,}0729$", "olvida el coeficiente $4$"), (r"$0{,}1$", "considera una"), (r"$0{,}4$", r"multiplica $4\cdot0{,}1$")),
    S("05", "M", "M", r"Un examen tiene $20$ preguntas de $5$ alternativas. Si se responde todo al azar, ¿cuántas respuestas correctas se esperan?", r"$4$", (r"$5$", "divide $20$ por $4$"), (r"$10$", "supone $p=0{,}5$"), (r"$1$", "confunde")),
    S("06", "A", "A", r"Una moneda se lanza $100$ veces y sale cara $52$ veces. ¿Qué se puede concluir?", r"el resultado es compatible con una moneda equilibrada", (r"la moneda está cargada a cara", "sobreinterpreta"), (r"la moneda está cargada a sello", "invierte"), (r"el experimento está mal hecho", "sin razón")),
    V("01", "B", r"Un experimento de Bernoulli tiene solo dos resultados: éxito o fracaso.", True, r"Es su definición."),
    V("01", "M", r"En una binomial, la probabilidad de éxito debe ser la misma en cada intento.", True, r"Es una de sus condiciones."),
    V("02", "M", r"$\dbinom{5}{2}=10$.", True, r"$\dfrac{5\cdot4}{2}=10$."),
    V("02", "A", r"Cada número del triángulo de Pascal es la suma de los dos que tiene encima.", True, r"Es la regla de construcción del triángulo."),
    V("03", "M", r"Si $X\sim B(3;\,0{,}5)$, entonces $P(X=0)=0{,}125$.", True, r"$0{,}5^3=0{,}125$."),
    V("03", "A", r"En $B(n;p)$, $P(X=k)=\dbinom{n}{k}p^k(1-p)^{n-k}$.", True, r"Es la función de probabilidad binomial."),
    V("04", "M", r"$P(X\ge1)=1-P(X=0)$.", True, r"Son eventos complementarios."),
    V("04", "A", r"$P(X\le2)$ incluye el valor $X=2$.", True, r"El símbolo $\le$ incluye la igualdad."),
    V("05", "M", r"Si $X\sim B(100;\,0{,}2)$, la desviación estándar es $4$.", True, r"$\sqrt{100\cdot0{,}2\cdot0{,}8}=\sqrt{16}=4$."),
    V("06", "M", r"Si $p>0{,}5$, el gráfico de la binomial se concentra hacia los valores altos.", True, r"Los éxitos son más probables."),
    V("06", "A", r"El valor más probable de $B(10;\,0{,}5)$ es $5$.", True, r"Es el centro de una distribución simétrica."),
    T("02", "M", "Relaciona cada coeficiente binomial con su valor.", [(r"$\dbinom{4}{2}$", "$6$"), (r"$\dbinom{5}{1}$", "$5$"), (r"$\dbinom{6}{3}$", "$20$"), (r"$\dbinom{7}{0}$", "$1$")], ["$15$"]),
    T("03", "M", r"$X\sim B(2;\,0{,}3)$. Relaciona.", [(r"$P(X=0)$", r"$0{,}49$"), (r"$P(X=1)$", r"$0{,}42$"), (r"$P(X=2)$", r"$0{,}09$")], [r"$0{,}6$"]),
    T("05", "M", "Relaciona cada binomial con su valor esperado.", [(r"$B(10;\,0{,}5)$", "$5$"), (r"$B(20;\,0{,}1)$", "$2$"), (r"$B(50;\,0{,}4)$", "$20$")], ["$10$"]),
    T("05", "A", "Relaciona cada binomial con su varianza.", [(r"$B(10;\,0{,}5)$", r"$2{,}5$"), (r"$B(100;\,0{,}1)$", "$9$"), (r"$B(20;\,0{,}2)$", r"$3{,}2$")], ["$10$"]),
    T("01", "B", "Relaciona cada experimento con su probabilidad de éxito.", [("sacar $6$ en un dado", r"$\dfrac16$"), ("sacar cara en una moneda", r"$\dfrac12$"), ("acertar al azar una pregunta de $4$ alternativas", r"$\dfrac14$")], [r"$\dfrac13$"]),
    T("04", "A", r"$X\sim B(3;\,0{,}5)$. Relaciona.", [(r"$P(X\le1)$", r"$0{,}5$"), (r"$P(X\ge1)$", r"$0{,}875$"), (r"$P(X=3)$", r"$0{,}125$")], [r"$0{,}375$"]),
    T("06", "M", "Relaciona cada parámetro $p$ con la forma del gráfico de $B(n;p)$.", [(r"$p=0{,}5$", "simétrico"), (r"$p=0{,}1$", "concentrado en valores bajos"), (r"$p=0{,}9$", "concentrado en valores altos")], ["uniforme"]),
    T("02", "B", "Relaciona cada fila del triángulo de Pascal con su suma.", [("fila $2$", "$4$"), ("fila $3$", "$8$"), ("fila $5$", "$32$")], ["$10$"]),
]
