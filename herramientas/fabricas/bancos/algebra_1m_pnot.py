from aplicar import S, V, T

CARPETA = "contenido/algebra/1M/productos_notables"

ITEMS = [
    S("04", "M", "M", r"Un terreno cuadrado de lado $x$ se amplía $4$ m por cada lado (largo y ancho). ¿Cuánto aumenta su área?", r"$8x+16$", (r"$16$", "suma solo el cuadrado"), (r"$x^2+16$", "da el área nueva sin el doble producto"), (r"$4x+16$", "olvida el doble")),
    S("05", "M", "R", r"Usando suma por diferencia, ¿cuánto es $45\cdot35$?", r"$1.575$", (r"$1.600$", "calcula $40^2$"), (r"$1.625$", "suma $25$"), (r"$1.565$", "resta mal")),
    S("04", "M", "R", r"¿Cuánto es $51^2$ usando cuadrado de binomio?", r"$2.601$", (r"$2.501$", "olvida el doble producto"), (r"$2.551$", "usa mal el doble producto"), (r"$2.701$", "suma mal")),
    S("06", "A", "M", r"Un rectángulo mide $(x+3)$ por $(x+5)$ cm y otro mide $(x+4)^2$. ¿Cuánto más área tiene el cuadrado?", r"$1$ cm$^2$", (r"$0$ cm$^2$", "cree que son iguales"), (r"$x$ cm$^2$", "resta mal"), (r"$2$ cm$^2$", "calcula mal")),
    S("07", "A", "M", r"Un cubo de arista $x$ cm se agranda a arista $x+1$. ¿Cuánto aumenta su volumen?", r"$3x^2+3x+1$", (r"$1$", "suma solo $1^3$"), (r"$x^3+1$", "suma cubos"), (r"$3x+1$", "olvida el término cuadrático")),
    V("04", "M", r"$(x+y)^2-(x-y)^2=4xy$.", True, r"$(x^2+2xy+y^2)-(x^2-2xy+y^2)=4xy$."),
    V("05", "B", r"$(2x+1)(2x-1)=4x^2-1$.", True, r"Es una suma por diferencia."),
    V("06", "M", r"$(x+2)(x+5)=x^2+7x+10$.", True, r"Producto de binomios con término común."),
    V("07", "A", r"$(x-1)^3=x^3-1$.", False, r"$(x-1)^3=x^3-3x^2+3x-1$."),
    T("04", "M", "Relaciona cada cuadrado de binomio con su desarrollo.", [(r"$(x+5)^2$", r"$x^2+10x+25$"), (r"$(x-5)^2$", r"$x^2-10x+25$"), (r"$(2x+1)^2$", r"$4x^2+4x+1$"), (r"$(3-x)^2$", r"$9-6x+x^2$")], [r"$x^2+25$"]),
    T("01", "B", "Relaciona cada producto de monomios con su resultado.", [(r"$2a\cdot5a$", r"$10a^2$"), (r"$(-3x)(4x^2)$", r"$-12x^3$"), (r"$(ab)(a^2b)$", r"$a^3b^2$")], [r"$7a$"]),
    T("02", "M", "Relaciona cada producto con su desarrollo.", [(r"$3(x-2)$", r"$3x-6$"), (r"$-x(x+4)$", r"$-x^2-4x$"), (r"$2x(x^2-1)$", r"$2x^3-2x$")], [r"$3x-2$"]),
    T("07", "A", "Relaciona cada cubo con su desarrollo.", [(r"$(x+1)^3$", r"$x^3+3x^2+3x+1$"), (r"$(x-2)^3$", r"$x^3-6x^2+12x-8$"), (r"$(2x+1)^3$", r"$8x^3+12x^2+6x+1$")], [r"$x^3+1$"]),
    T("05", "M", "Relaciona cada cálculo mental con su resultado.", [(r"$21\cdot19$", "$399$"), (r"$32\cdot28$", "$896$"), (r"$103\cdot97$", "$9.991$")], ["$400$"]),
    T("08", "M", "Relaciona cada desarrollo con su número de términos.", [(r"$(a+b)^2$", "$3$"), (r"$(a+b)^5$", "$6$"), (r"$(a+b)^8$", "$9$")], ["$8$"]),
]
