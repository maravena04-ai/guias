from aplicar import S, V, T

CARPETA = "contenido/numeros/3M/complejos"

ITEMS = [
    S("04", "M", "R", r"¿Qué número complejo se representa con el punto $(0,-5)$?", r"$-5i$", (r"$-5$", "confunde ejes"), (r"$5i$", "error de signo"), (r"$-5+i$", "suma $i$")),
    S("06", "M", "R", r"¿Cuál es el resultado de $3i\cdot(-2i)$?", r"$6$", (r"$-6$", "olvida que $i^2=-1$"), (r"$-6i$", "no multiplica las $i$"), (r"$6i^2$", "no simplifica")),
    S("09", "M", "R", r"¿Cuál es el módulo de $2+2i$?", r"$2\sqrt{2}$", (r"$4$", "suma"), (r"$8$", "no saca raíz"), (r"$2$", "toma una componente")),
    S("12", "A", "R", r"Si $2z-i=4+3i$, ¿cuál es $z$?", r"$2+2i$", (r"$4+4i$", "no divide por $2$"), (r"$2+i$", "olvida sumar $i$"), (r"$2+\dfrac32 i$", "no suma $i$ antes de dividir")),
    S("13", "M", "R", r"¿Cuáles son las soluciones de $x^2+16=0$?", r"$4i$ y $-4i$", (r"$4$ y $-4$", "olvida la unidad imaginaria"), (r"solo $4i$", "olvida la solución negativa"), (r"no tiene soluciones", "piensa solo en reales")),
    S("14", "A", "M", r"En un circuito, la corriente es $I=\dfrac{V}{Z}$. Si $V=10$ e $Z=3+4i$, ¿cuál es el módulo de $I$?", r"$2$", (r"$\dfrac{10}{7}$", "suma las componentes"), (r"$50$", "multiplica"), (r"$\dfrac{10}{3}$", "usa la parte real")),
    S("07", "A", "A", r"Si $z=a+bi$ con $b\neq0$, ¿cuándo es $z^2$ un número real?", r"cuando $a=0$", (r"cuando $b=0$", "contradice la hipótesis"), (r"siempre", "no calcula"), (r"nunca", "no calcula")),
    V("06", "B", r"Multiplicar un complejo por un número real multiplica sus dos partes por ese número.", True, r"$k(a+bi)=ka+kbi$."),
    V("07", "M", r"$(2+i)^2=3+4i$.", True, r"$4+4i+i^2=3+4i$."),
    V("11", "M", r"El inverso multiplicativo de $z\neq0$ es $\dfrac{\overline{z}}{|z|^2}$.", True, r"$z\cdot\overline z=|z|^2$."),
    V("12", "A", r"La ecuación $z^2=-1$ tiene exactamente una solución en $\mathbb{C}$.", False, r"Tiene dos: $i$ y $-i$."),
    T("04", "B", "Une cada número complejo con su ubicación.", [(r"$3$", "eje real"), (r"$-2i$", "eje imaginario"), (r"$1+i$", "primer cuadrante"), (r"$-1-i$", "tercer cuadrante")], ["segundo cuadrante"]),
    T("07", "M", "Une cada producto con su resultado.", [(r"$(1+i)(1-i)$", "$2$"), (r"$(2+i)(1+2i)$", "$5i$"), (r"$i(1+i)$", r"$-1+i$")], [r"$1+i$"]),
    T("10", "A", "Une cada cociente con su resultado.", [(r"$\dfrac{2}{1+i}$", r"$1-i$"), (r"$\dfrac{1+i}{1-i}$", r"$i$"), (r"$\dfrac{10}{3-i}$", r"$3+i$")], [r"$-i$"]),
    T("11", "M", "Une cada complejo con su inverso multiplicativo.", [(r"$i$", r"$-i$"), (r"$2$", r"$\dfrac12$"), (r"$1-i$", r"$\dfrac{1+i}{2}$")], [r"$1+i$"]),
    T("13", "A", "Une cada ecuación con sus soluciones.", [(r"$x^2+25=0$", r"$\pm5i$"), (r"$x^2-4x+5=0$", r"$2\pm i$"), (r"$x^2+2x+2=0$", r"$-1\pm i$")], [r"$1\pm2i$"]),
    T("03", "M", "Une cada complejo con su parte real y su parte imaginaria.", [(r"$4-7i$", r"$4$ y $-7$"), (r"$-i$", r"$0$ y $-1$"), (r"$\sqrt2$", r"$\sqrt2$ y $0$")], [r"$-7$ y $4$"]),
]
