from aplicar import S, V, T

CARPETA = "contenido/algebra/2M/funcion_inversa"

ITEMS = [
    V("04", "M", r"La inversa de $f(x)=3x-6$ es $f^{-1}(x)=\dfrac x3+2$.", True, r"Se despeja $x$: $x=\dfrac{y+6}{3}$."),
    V("03", "B", r"La gráfica de $f^{-1}$ es simétrica a la de $f$ respecto de la recta $y=x$.", True, r"Se intercambian las coordenadas."),
    V("06", "M", r"La función $f(x)=x^2$ definida en todos los reales tiene inversa.", False, r"No es inyectiva: $f(2)=f(-2)$."),
    V("02", "B", r"Si $(2,7)$ pertenece a $f$, entonces $(7,2)$ pertenece a $f^{-1}$.", True, r"La inversa intercambia los pares."),
    V("05", "M", r"$f(x)=2x+1$ y $g(x)=\dfrac{x-1}{2}$ son inversas entre sí.", True, r"$f(g(x))=x$ y $g(f(x))=x$."),
    T("04", "M", "Relaciona cada función con su inversa.", [(r"$f(x)=x+5$", r"$x-5$"), (r"$f(x)=4x$", r"$\dfrac x4$"), (r"$f(x)=2x-3$", r"$\dfrac{x+3}{2}$")], [r"$\dfrac{x-3}{2}$"]),
    T("02", "B", "Relaciona cada par de $f$ con el par correspondiente de $f^{-1}$.", [("$(1,4)$", "$(4,1)$"), ("$(-2,0)$", "$(0,-2)$"), ("$(3,-5)$", "$(-5,3)$")], ["$(-1,4)$"]),
    T("08", "M", "Para $f(x)=2x+1$, relaciona cada pregunta con su respuesta.", [("imagen de $3$", "$7$"), ("preimagen de $3$", "$1$"), ("preimagen de $11$", "$5$")], ["$3$"]),
    T("06", "A", "Relaciona cada función con su inversa.", [(r"$f(x)=x^2,\ x\ge0$", r"$\sqrt x$"), (r"$f(x)=x^2+1,\ x\ge0$", r"$\sqrt{x-1}$"), (r"$f(x)=(x-2)^2,\ x\ge2$", r"$\sqrt x+2$")], [r"$\sqrt x-2$"]),
    T("01", "M", "Relaciona cada máquina con la máquina que la deshace.", [("multiplica por $3$ y suma $1$", "resta $1$ y divide por $3$"), ("suma $4$ y multiplica por $2$", "divide por $2$ y resta $4$"), ("eleva al cubo", "extrae raíz cúbica")], ["resta $4$ y divide por $2$"]),
    T("07", "A", "Relaciona cada fórmula con su fórmula inversa.", [(r"$F=1{,}8C+32$", r"$C=\dfrac{F-32}{1{,}8}$"), (r"$P=500n+2.000$", r"$n=\dfrac{P-2.000}{500}$"), (r"$d=60t$", r"$t=\dfrac d{60}$")], [r"$n=\dfrac{P-500}{2.000}$"]),
]
