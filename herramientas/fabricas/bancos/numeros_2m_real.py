from aplicar import S, V, T

CARPETA = "contenido/numeros/2M/reales"

ITEMS = [
    S("01", "M", "A", r"¿A qué conjuntos pertenece $\sqrt{9}$?", r"$\mathbb{N}$, $\mathbb{Z}$, $\mathbb{Q}$ y $\mathbb{R}$", (r"solo a los irracionales", "ve la raíz y no la calcula"), (r"solo a $\mathbb{R}$", "incompleto"), (r"a $\mathbb{Q}$ pero no a $\mathbb{Z}$", "no calcula")),
    S("02", "M", "R", r"¿Qué tipo de número es $0{,}1\overline{36}$?", r"racional, porque es semiperiódico", (r"irracional, porque es infinito", "confunde infinito con no periódico"), (r"entero", "confunde"), (r"natural", "confunde")),
    S("03", "M", "A", r"¿Cuál de estos números es irracional?", r"$\sqrt{12}$", (r"$\sqrt{0{,}25}$", "es $0{,}5$"), (r"$\sqrt[3]{27}$", "es $3$"), (r"$\dfrac{\sqrt{8}}{\sqrt{2}}$", "es $2$")),
    S("05", "M", "R", r"Usando $\sqrt{2}\approx1{,}414$, ¿cuánto vale aproximadamente $5\sqrt2$?", r"$7{,}07$", (r"$6{,}414$", "suma"), (r"$2{,}236$", r"calcula $\sqrt5$"), (r"$70{,}7$", "error de posición")),
    S("06", "A", "R", r"¿Entre qué centésimas está $\sqrt{3}$?", r"$1{,}73$ y $1{,}74$", (r"$1{,}72$ y $1{,}73$", "redondea mal"), (r"$1{,}7$ y $1{,}8$", "da décimas"), (r"$1{,}74$ y $1{,}75$", "estima mal")),
    S("07", "M", "A", r"¿Cuál es el orden correcto en la recta numérica, de izquierda a derecha?", r"$-\sqrt{5}$, $-2$, $\sqrt{3}$, $2$", (r"$-2$, $-\sqrt5$, $\sqrt3$, $2$", "ordena mal los negativos"), (r"$-\sqrt5$, $-2$, $2$, $\sqrt3$", "ordena mal los positivos"), (r"$\sqrt3$, $2$, $-2$, $-\sqrt5$", "invierte")),
    S("09", "M", "R", r"¿Cuál de estos números es el menor: $\pi$, $\dfrac{22}{7}$, $3{,}15$ o $\sqrt{10}$?", r"$\pi$", (r"$\dfrac{22}{7}$", r"cree que es igual a $\pi$ y no compara"), (r"$3{,}15$", "compara mal"), (r"$\sqrt{10}$", "compara mal")),
    S("11", "M", "A", r"¿Cuál de estas operaciones da un número racional?", r"$\left(\sqrt{5}\right)^2$", (r"$\sqrt5+1$", "racional más irracional es irracional"), (r"$2\sqrt5$", "racional por irracional es irracional"), (r"$\sqrt5+\sqrt5$", r"es $2\sqrt5$")),
    S("13", "A", "M", r"Se cerca un terreno circular de radio $20$ m usando $\pi\approx3$. ¿Cuántos metros faltarán aproximadamente si se compra exactamente lo calculado?", r"$\approx5{,}7$ m", (r"$\approx0{,}14$ m", r"usa el error de $\pi$"), (r"$120$ m", "da lo calculado"), (r"$\approx125{,}7$ m", "da el perímetro real")),
    V("02", "M", r"Todo número racional tiene una expresión decimal finita o periódica.", True, r"Al dividir, los restos se repiten."),
    V("05", "M", r"$\pi\approx3{,}1416$ es una aproximación por exceso de $\pi$ a la diezmilésima.", True, r"$\pi=3{,}14159\ldots<3{,}1416$."),
    V("07", "A", r"Con regla y compás se puede ubicar $\sqrt{2}$ exactamente en la recta numérica.", True, r"Es la diagonal de un cuadrado de lado $1$."),
    V("11", "M", r"La suma de un racional y un irracional es siempre irracional.", True, r"Si fuera racional, el irracional sería resta de racionales."),
    T("03", "M", "Une cada número con su tipo.", [(r"$\sqrt{7}$", "irracional"), (r"$0{,}\overline{7}$", "racional no entero"), (r"$\sqrt{49}$", "natural"), (r"$-\sqrt{4}$", "entero negativo")], ["imaginario"]),
    T("06", "A", "Une cada raíz con el intervalo de décimas que la contiene.", [(r"$\sqrt{5}$", r"$[2{,}2;\,2{,}3]$"), (r"$\sqrt{8}$", r"$[2{,}8;\,2{,}9]$"), (r"$\sqrt{11}$", r"$[3{,}3;\,3{,}4]$")], [r"$[2{,}5;\,2{,}6]$"]),
    T("08", "M", "Une cada hipotenusa con los catetos que la construyen.", [(r"$\sqrt{2}$", "$1$ y $1$"), (r"$\sqrt{5}$", "$1$ y $2$"), (r"$\sqrt{10}$", "$1$ y $3$"), (r"$\sqrt{8}$", "$2$ y $2$")], ["$2$ y $4$"]),
    T("11", "M", "Une cada operación con el tipo de resultado.", [(r"$\sqrt2\cdot\sqrt2$", "entero"), (r"$\sqrt2+3$", "irracional"), (r"$\sqrt{2}:\sqrt{8}$", "racional no entero")], ["imaginario"]),
    T("12", "M", "Une cada aproximación con su error absoluto aproximado.", [(r"$\pi\approx3$", r"$0{,}14$"), (r"$\pi\approx3{,}14$", r"$0{,}0016$"), (r"$\sqrt2\approx1{,}4$", r"$0{,}014$")], [r"$0{,}4$"]),
    T("10", "B", "Une cada par con un número que esté entre ellos.", [("$1{,}4$ y $1{,}5$", r"$\sqrt2$"), ("$3$ y $4$", r"$\pi$"), ("$2{,}2$ y $2{,}3$", r"$\sqrt5$")], [r"$\sqrt{3}$"]),
]
