from aplicar import S, V, T

CARPETA = "contenido/numeros/2M/raices"

ITEMS = [
    S("03", "M", "R", r"¿Cuál es el valor de $\sqrt{6}\cdot\sqrt{15}\cdot\sqrt{10}$?", r"$30$", (r"$\sqrt{31}$", "suma los radicandos"), (r"$900$", "no saca raíz"), (r"$15\sqrt{2}$", "multiplica mal")),
    S("04", "M", "R", r"¿Cuál es el valor de $\dfrac{\sqrt{98}}{\sqrt{2}}$?", r"$7$", (r"$49$", "no saca raíz"), (r"$\sqrt{96}$", "resta"), (r"$7\sqrt2$", "simplifica mal")),
    S("05", "M", "R", r"¿Cuál es la forma simplificada de $\sqrt{180}$?", r"$6\sqrt{5}$", (r"$5\sqrt{6}$", "intercambia"), (r"$3\sqrt{10}$", "extrae mal el factor"), (r"$18\sqrt{10}$", "divide mal")),
    S("07", "M", "R", r"¿Cuál es el resultado de $\sqrt{45}-\sqrt{20}+\sqrt{5}$?", r"$2\sqrt{5}$", (r"$\sqrt{30}$", "opera radicandos"), (r"$6\sqrt5$", "suma todo"), (r"$0$", "simplifica mal")),
    S("10", "A", "R", r"¿Cuál es el resultado de racionalizar $\dfrac{4}{\sqrt{8}}$?", r"$\sqrt{2}$", (r"$\dfrac{\sqrt8}{8}$", "divide por $8$ en vez de multiplicar"), (r"$2\sqrt{2}$", "multiplica de más"), (r"$\dfrac12$", "divide mal")),
    S("12", "M", "A", r"¿Cuál de estos números es mayor: $3\sqrt{2}$ o $2\sqrt{3}$?", r"$3\sqrt2$, porque $\sqrt{18}>\sqrt{12}$", (r"$2\sqrt3$, porque $3>2$ dentro de la raíz", "compara solo radicandos"), (r"son iguales", "confunde"), (r"no se pueden comparar", "no introduce factores")),
    S("13", "M", "M", r"Un televisor de pantalla cuadrada tiene diagonal de $50\sqrt{2}$ cm. ¿Cuánto mide su lado?", r"$50$ cm", (r"$25$ cm", "divide por $2$"), (r"$100$ cm", r"multiplica por $\sqrt2$"), (r"$50\sqrt2$ cm", "copia")),
    V("04", "M", r"$\sqrt{\dfrac{9}{16}}=\dfrac34$.", True, r"$\dfrac{\sqrt9}{\sqrt{16}}=\dfrac34$."),
    V("06", "A", r"$3\sqrt{2}=\sqrt{18}$.", True, r"$3\sqrt2=\sqrt{9\cdot2}$."),
    V("08", "M", r"$\left(\sqrt{3}+1\right)^2=4$.", False, r"$3+2\sqrt3+1=4+2\sqrt3$."),
    V("12", "A", r"$\sqrt{50}\approx7{,}07$.", True, r"$5\sqrt2\approx5\cdot1{,}414=7{,}07$."),
    T("03", "M", "Une cada producto con su resultado.", [(r"$\sqrt3\cdot\sqrt{27}$", "$9$"), (r"$\sqrt5\cdot\sqrt{20}$", "$10$"), (r"$\sqrt[3]{2}\cdot\sqrt[3]{4}$", "$2$"), (r"$\sqrt{2}\cdot\sqrt{18}$", "$6$")], ["$3$"]),
    T("06", "M", "Une cada expresión con su forma de una sola raíz.", [(r"$2\sqrt{3}$", r"$\sqrt{12}$"), (r"$5\sqrt{2}$", r"$\sqrt{50}$"), (r"$2\sqrt[3]{5}$", r"$\sqrt[3]{40}$")], [r"$\sqrt{10}$"]),
    T("08", "A", "Une cada producto con su resultado.", [(r"$(\sqrt5+2)(\sqrt5-2)$", "$1$"), (r"$(\sqrt{11}-3)(\sqrt{11}+3)$", "$2$"), (r"$(\sqrt2+1)^2$", r"$3+2\sqrt2$")], ["$4$"]),
    T("11", "A", "Une cada expresión con el factor por el que se amplifica para racionalizar.", [(r"$\dfrac{1}{\sqrt3+1}$", r"$\sqrt3-1$"), (r"$\dfrac{2}{\sqrt5-\sqrt2}$", r"$\sqrt5+\sqrt2$"), (r"$\dfrac{3}{\sqrt7}$", r"$\sqrt7$")], [r"$\sqrt5-\sqrt2$"]),
    T("13", "M", "Une cada situación con su resultado.", [("lado de un cuadrado de $72$ cm$^2$", r"$6\sqrt2$ cm"), ("diagonal de un cuadrado de lado $4$ cm", r"$4\sqrt2$ cm"), ("arista de un cubo de $16$ cm$^3$", r"$2\sqrt[3]{2}$ cm")], [r"$8$ cm"]),
    T("02", "B", "Une cada raíz con su valor ($x\\ge0$).".replace("\\\\","\\"), [(r"$\sqrt{x^4}$", r"$x^2$"), (r"$\sqrt[3]{x^{15}}$", r"$x^5$"), (r"$\sqrt[4]{x^{12}}$", r"$x^3$")], [r"$x^8$"]),
]
