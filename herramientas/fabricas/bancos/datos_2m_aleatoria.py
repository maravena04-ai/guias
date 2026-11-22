from aplicar import S, V, T

CARPETA = "contenido/datos/2M/aleatoria"

ITEMS = [
    S("01", "B", "R", r"Se lanzan $3$ monedas y $X$ cuenta las caras. ¿Cuál es el recorrido de $X$?", r"$\{0,1,2,3\}$", (r"$\{1,2,3\}$", "olvida el $0$"), (r"$\{0,1,2,3,4,5,6,7,8\}$", "cuenta resultados"), (r"$\{3\}$", "confunde")),
    S("02", "M", "R", r"$X$ toma los valores $0$, $1$ y $2$ con probabilidades $0{,}3$, $k$ y $0{,}2$. ¿Cuánto vale $k$?", r"$0{,}5$", (r"$0{,}1$", "resta mal"), (r"$1{,}5$", "suma"), (r"$0{,}25$", "divide")),
    S("04", "M", "M", r"Una rifa vende $100$ números a $\$1.000$ y entrega un premio de $\$50.000$. ¿Cuál es la ganancia esperada de quien compra un número?", r"$-\$500$", (r"$\$500$", "olvida el costo"), (r"$\$49.000$", "supone que gana"), (r"$-\$1.000$", "olvida el premio")),
    S("04", "A", "M", r"Un seguro cobra $\$20.000$ al año y paga $\$1.000.000$ si ocurre un siniestro, con probabilidad $0{,}01$. ¿Cuál es la ganancia esperada de la aseguradora por cliente?", r"$\$10.000$", (r"$\$20.000$", "olvida los pagos"), (r"$-\$980.000$", "supone que ocurre"), (r"$\$0$", "supone juego justo")),
    S("05", "A", "R", r"$X$ toma los valores $0$ y $2$ con probabilidad $\dfrac12$ cada uno. ¿Cuál es su varianza?", r"$1$", (r"$2$", "usa $E(X^2)$"), (r"$0$", "confunde"), (r"$0{,}5$", "divide de más por $2$")),
    V("01", "B", r"El número de hijos de una familia elegida al azar es una variable aleatoria discreta.", True, r"Toma valores enteros separados."),
    V("01", "M", r"La estatura exacta de una persona es una variable aleatoria discreta.", False, r"Es continua: puede tomar cualquier valor en un intervalo."),
    V("02", "M", r"Si $P(X=1)=0{,}4$ y $P(X=2)=0{,}7$, puede ser una función de probabilidad de $X$.", False, r"Las probabilidades suman más que $1$."),
    V("03", "M", r"$F(x)=P(X\le x)$.", True, r"Es la definición de función de distribución."),
    V("03", "A", r"La función de distribución alcanza el valor $1$ en el mayor valor del recorrido.", True, r"Ahí se acumula toda la probabilidad."),
    V("04", "M", r"El valor esperado de un dado es $3{,}5$.", True, r"$\dfrac{1+2+3+4+5+6}{6}=3{,}5$."),
    V("04", "A", r"Si a todos los valores de $X$ se les suma $10$, el valor esperado aumenta en $10$.", True, r"$E(X+10)=E(X)+10$."),
    V("05", "M", r"Si todos los valores de $X$ se multiplican por $2$, la varianza se duplica.", False, r"Se multiplica por $4$: $V(2X)=4V(X)$."),
    V("05", "A", r"Una mayor desviación estándar indica resultados más dispersos respecto del valor esperado.", True, r"Mide la dispersión en torno a la media."),
    V("06", "M", r"Un juego con ganancia esperada negativa conviene al jugador a largo plazo.", False, r"A largo plazo el jugador pierde en promedio."),
    T("02", "M", "Se lanzan dos monedas y $X$ cuenta las caras. Relaciona.", [(r"$P(X=0)$", r"$\dfrac14$"), (r"$P(X=1)$", r"$\dfrac12$"), (r"$P(X\le1)$", r"$\dfrac34$")], [r"$\dfrac13$"]),
    T("03", "M", r"$X$: valores $1$, $2$, $3$ con probabilidades $0{,}2$, $0{,}5$, $0{,}3$. Relaciona.", [(r"$F(1)$", "$0{,}2$"), (r"$F(2)$", "$0{,}7$"), (r"$F(3)$", "$1$"), (r"$P(X>1)$", "$0{,}8$")], ["$0{,}5$ acumulado"]),
    T("04", "M", r"Relaciona cada variable con su valor esperado.", [("valores $0$ y $1$ con probabilidad $\\dfrac12$".replace("\\\\","\\"), "$0{,}5$"), ("un dado común", "$3{,}5$"), ("valores $10$ y $20$ con probabilidades $0{,}8$ y $0{,}2$", "$12$")], ["$15$"]),
    T("06", "A", "Relaciona cada juego con su clasificación (ganancia esperada).", [("pagar $\\$1$ y ganar $\\$2$ con probabilidad $\\dfrac12$".replace("\\\\","\\"), "justo"), ("pagar $\\$1$ y ganar $\\$3$ con probabilidad $\\dfrac12$".replace("\\\\","\\"), "favorable al jugador"), ("pagar $\\$1$ y ganar $\\$1$ con probabilidad $\\dfrac12$".replace("\\\\","\\"), "desfavorable al jugador")], ["imposible"]),
    T("05", "B", "Relaciona cada concepto con su fórmula.", [("valor esperado", r"$\sum x_i p_i$"), ("varianza", r"$\sum (x_i-\mu)^2 p_i$"), ("desviación estándar", r"$\sqrt{V(X)}$")], [r"$\sum p_i$"]),
    T("01", "M", "Relaciona cada experimento con el recorrido de su variable.", [("número de seis al lanzar $2$ dados", r"$\{0,1,2\}$"), ("suma de $2$ dados", r"$\{2,\dots,12\}$"), ("número de caras en $4$ monedas", r"$\{0,1,2,3,4\}$")], [r"$\{1,\dots,6\}$"]),
    T("04", "A", "Ruleta: gana $\\$10$ con probabilidad $0{,}1$, gana $\\$2$ con $0{,}3$ y no gana con $0{,}6$. Relaciona.".replace("\\\\","\\"), [("ganancia esperada", "$\\$1{,}6$".replace("\\\\","\\")), ("valor más probable", "$\\$0$".replace("\\\\","\\")), ("probabilidad de ganar algo", "$0{,}4$")], ["$0{,}6$"]),
    T("06", "M", "Relaciona cada afirmación sobre decisiones con su evaluación.", [("elegir la opción de mayor valor esperado", "criterio racional a largo plazo"), ("jugar porque ganó la semana pasada", "falacia del jugador"), ("considerar también la dispersión", "evalúa el riesgo")], ["garantiza ganar"]),
]
