from aplicar import S, V, T

CARPETA = "contenido/datos/4M/normal"

ITEMS = [
    S("03", "M", "M", r"Las estaturas de un grupo siguen una normal con $\mu=165$ cm y $\sigma=7$ cm. ¿Qué porcentaje mide entre $158$ y $172$ cm?", r"$\approx68\%$", (r"$\approx95\%$", r"usa $2\sigma$"), (r"$\approx34\%$", "toma un lado"), (r"$\approx50\%$", "confunde")),
    S("05", "M", "R", r"Con $\mu=500$ y $\sigma=100$, ¿cuál es el valor $z$ de un puntaje de $650$?", r"$1{,}5$", (r"$6{,}5$", "divide por $100$ sin restar"), (r"$150$", "no divide"), (r"$-1{,}5$", "error de signo")),
    S("08", "A", "M", r"La duración de unas baterías es normal con $\mu=40$ h y $\sigma=4$ h. ¿Qué porcentaje dura más de $48$ h?", r"$\approx2{,}5\%$", (r"$\approx5\%$", "no divide la cola"), (r"$\approx16\%$", r"usa $1\sigma$"), (r"$\approx95\%$", "da el centro")),
    S("07", "A", "M", r"Un intervalo de confianza del $95\%$ para la media es $[48;\,52]$. ¿Cuál es la media muestral?", r"$50$", (r"$4$", "da el ancho"), (r"$2$", "da el error"), (r"$95$", "confunde con el nivel")),
    V("01", "M", r"En una variable continua, la probabilidad se representa como área bajo la curva.", True, r"Es la interpretación de la función de densidad."),
    V("02", "B", r"En la normal, la media, la mediana y la moda coinciden.", True, r"Por su simetría y un único máximo."),
    V("02", "M", r"La distribución normal queda determinada por $\mu$ y $\sigma$.", True, r"Son sus dos parámetros."),
    V("03", "M", r"Cerca del $99{,}7\%$ de los datos está a menos de $3\sigma$ de la media.", True, r"Es la regla $68$-$95$-$99{,}7$."),
    V("04", "B", r"La normal estándar tiene $\mu=0$ y $\sigma=1$.", True, r"Es su definición."),
    V("04", "M", r"$P(Z\le0)=0{,}5$.", True, r"La curva es simétrica respecto de $0$."),
    V("04", "A", r"$P(Z\le-1)=1-P(Z\le1)$.", True, r"Por simetría de la normal estándar."),
    V("05", "M", r"Un valor con $z=-2$ está $2$ desviaciones estándar bajo la media.", True, r"$z$ mide la distancia a la media en desviaciones."),
    V("06", "A", r"La aproximación normal a $B(n;p)$ usa $\mu=np$ y $\sigma=\sqrt{np(1-p)}$.", True, r"Son la media y la desviación de la binomial."),
    V("07", "M", r"Un intervalo de confianza más ancho es más preciso.", False, r"Es menos preciso; gana confianza a costa de precisión."),
    V("08", "M", r"Si un puntaje tiene $z=2{,}5$, es un valor poco común.", True, r"Está fuera del $95\%$ central."),
    T("03", "M", r"Normal con $\mu=100$ y $\sigma=15$. Relaciona cada intervalo con su porcentaje aproximado.", [(r"$[85;\,115]$", r"$68\%$"), (r"$[70;\,130]$", r"$95\%$"), (r"$[55;\,145]$", r"$99{,}7\%$")], [r"$50\%$"]),
    T("05", "M", r"$\mu=60$, $\sigma=8$. Relaciona cada valor con su $z$.", [("$76$", "$2$"), ("$52$", "$-1$"), ("$60$", "$0$"), ("$72$", r"$1{,}5$")], ["$-2$"]),
    T("04", "A", r"Si $P(Z\le1{,}5)=0{,}9332$, relaciona.", [(r"$P(Z>1{,}5)$", r"$0{,}0668$"), (r"$P(Z\le0)$", r"$0{,}5$"), (r"$P(-1{,}5\le Z\le1{,}5)$", r"$0{,}8664$")], [r"$0{,}4332$"]),
    T("02", "B", "Relaciona cada cambio con su efecto en la curva normal.", [(r"aumentar $\mu$", "se desplaza a la derecha"), (r"aumentar $\sigma$", "se hace más baja y ancha"), (r"disminuir $\sigma$", "se hace más alta y angosta")], ["cambia de forma a asimétrica"]),
    T("06", "M", "Relaciona cada binomial con los parámetros de su aproximación normal.", [(r"$B(100;\,0{,}5)$", r"$\mu=50$, $\sigma=5$"), (r"$B(400;\,0{,}5)$", r"$\mu=200$, $\sigma=10$"), (r"$B(100;\,0{,}2)$", r"$\mu=20$, $\sigma=4$")], [r"$\mu=50$, $\sigma=25$"]),
    T("07", "M", "Relaciona cada nivel de confianza con su valor $z$.", [(r"$90\%$", r"$1{,}645$"), (r"$95\%$", r"$1{,}96$"), (r"$99\%$", r"$2{,}576$")], [r"$1{,}28$"]),
    T("08", "A", r"Puntajes con $\mu=500$ y $\sigma=100$. Relaciona.", [("porcentaje sobre $700$", r"$\approx2{,}5\%$"), ("porcentaje entre $400$ y $600$", r"$\approx68\%$"), ("porcentaje bajo $500$", r"$50\%$")], [r"$\approx84\%$"]),
    T("01", "M", "Relaciona cada variable con su tipo.", [("tiempo de espera en una fila", "continua"), ("número de clientes en una hora", "discreta"), ("color de ojos", "cualitativa")], ["binomial"]),
]
