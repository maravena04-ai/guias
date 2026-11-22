from aplicar import S, V, T

CARPETA = "contenido/numeros/2M/potencias_racionales"

ITEMS = [
    S("02", "M", "R", r"¿Cuál es el valor de $(-8)^{\frac13}$?", r"$-2$", (r"$2$", "pierde el signo"), (r"no existe en $\mathbb{R}$", "confunde con índice par"), (r"$-\dfrac83$", "multiplica")),
    S("06", "M", "R", r"¿Cómo se escribe $7^{-\frac12}$ con raíces?", r"$\dfrac{1}{\sqrt7}$", (r"$-\sqrt7$", "confunde exponente negativo"), (r"$\sqrt{-7}$", "mete el signo"), (r"$\dfrac{\sqrt7}{2}$", "divide por $2$")),
    S("07", "A", "R", r"¿Cuál es el valor de $\dfrac{4^{\frac32}\cdot8^{\frac13}}{16^{\frac34}}$?", r"$2$", (r"$4$", r"calcula mal $16^{\frac34}$"), (r"$16$", "olvida dividir"), (r"$1$", "cancela todo")),
    S("11", "A", "M", r"Una inversión se multiplica por $1{,}21$ en $2$ años con crecimiento constante. ¿Por qué factor se multiplica cada año?", r"$1{,}1$", (r"$1{,}105$", "divide el aumento por $2$"), (r"$0{,}605$", "divide el factor por $2$"), (r"$1{,}21$", "copia")),
    S("11", "M", "M", r"La arista de un cubo es $V^{\frac13}$. Si $V=125$ cm$^3$, ¿cuál es el área total del cubo?", r"$150$ cm$^2$", (r"$25$ cm$^2$", "da una cara"), (r"$5$ cm$^2$", "da la arista"), (r"$750$ cm$^2$", "multiplica por $V$")),
    V("02", "M", r"$100^{\frac12}=50$.", False, r"$100^{\frac12}=\sqrt{100}=10$."),
    V("05", "B", r"$\sqrt[3]{x}=x^{\frac13}$.", True, r"Es la definición de exponente fraccionario."),
    V("09", "M", r"$2^{\frac12}>2^{\frac13}$.", True, r"Con base mayor que $1$, a mayor exponente, mayor potencia."),
    V("10", "A", r"Si $x^{\frac23}=4$ con $x>0$, entonces $x=8$.", True, r"$x=4^{\frac32}=8$."),
    T("02", "B", "Une cada potencia con su valor.", [(r"$25^{\frac12}$", "$5$"), (r"$1.000^{\frac13}$", "$10$"), (r"$16^{\frac14}$", "$2$"), (r"$49^{\frac12}$", "$7$")], ["$4$"]),
    T("06", "M", "Une cada potencia con su forma de raíz.", [(r"$a^{\frac35}$", r"$\sqrt[5]{a^3}$"), (r"$a^{\frac53}$", r"$\sqrt[3]{a^5}$"), (r"$a^{-\frac12}$", r"$\dfrac{1}{\sqrt a}$")], [r"$-\sqrt{a}$"]),
    T("07", "A", "Une cada expresión con su forma reducida ($a>0$).", [(r"$a^{\frac12}\cdot a^{\frac14}$", r"$a^{\frac34}$"), (r"$a^{\frac23}:a^{\frac16}$", r"$a^{\frac12}$"), (r"$\left(a^{\frac34}\right)^{4}$", r"$a^3$")], [r"$a^{\frac18}$"]),
    T("09", "M", "Une cada número con su valor aproximado.", [(r"$2^{\frac12}$", r"$1{,}41$"), (r"$3^{\frac12}$", r"$1{,}73$"), (r"$10^{\frac12}$", r"$3{,}16$")], [r"$1{,}5$"]),
    T("10", "M", "Une cada ecuación con su solución positiva.", [(r"$x^{\frac12}=9$", "$81$"), (r"$x^{\frac13}=2$", "$8$"), (r"$x^{\frac32}=27$", "$9$")], ["$3$"]),
    T("11", "A", "Une cada situación con su resultado.", [("arista de un cubo de $8$ L", "$2$ dm"), ("lado de un cuadrado de $2$ m$^2$", r"$\sqrt2$ m"), ("factor anual si en $3$ años se multiplica por $8$", "$2$")], ["$4$"]),
]
