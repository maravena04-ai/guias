from aplicar import S, V, T

CARPETA = "contenido/algebra/1M/factorizacion"

ITEMS = [
    S("01", "B", "R", r"¿Cuál es la factorización de $12x^3-18x^2$?", r"$6x^2(2x-3)$", (r"$6x(2x^2-3)$", "no extrae el máximo factor"), (r"$3x^2(4x-6)$", "no extrae el MCD numérico completo"), (r"$6x^2(2x-18)$", "no divide el segundo término")),
    S("01", "M", "M", r"El área de un rectángulo es $15a^2b+10ab^2$ cm$^2$ y uno de sus lados mide $5ab$ cm. ¿Cuánto mide el otro lado?", r"$(3a+2b)$ cm", (r"$(3a+10ab^2)$ cm", "divide solo un término"), (r"$(15a+10b)$ cm", "no divide los coeficientes"), (r"$(3a^2+2b^2)$ cm", "no divide las letras")),
    S("02", "M", "R", r"¿Cuál es la factorización de $x(a+3)-2(a+3)$?", r"$(a+3)(x-2)$", (r"$(a+3)(x+2)$", "error de signo"), (r"$x(a+3)-2$", "factoriza incompleto"), (r"$(a+3)^2(x-2)$", "repite el factor")),
    S("03", "M", "R", r"¿Cuál es la factorización de $ax+ay+3x+3y$?", r"$(x+y)(a+3)$", (r"$(x+3)(a+y)$", "agrupa mal"), (r"$a(x+y)+3$", "factoriza incompleto"), (r"$(x+y)(a+y)$", "repite un factor")),
    S("04", "M", "R", r"¿Qué valor de $k$ hace que $x^2+kx+49$ sea un trinomio cuadrado perfecto con $k>0$?", r"$14$", (r"$7$", "olvida el doble"), (r"$49$", "copia el término independiente"), (r"$24{,}5$", "divide $49$ por $2$")),
    S("04", "A", "M", r"Un jardín cuadrado tiene área $x^2-12x+36$ m$^2$. ¿Cuánto mide su lado?", r"$(x-6)$ m", (r"$(x+6)$ m", "error de signo"), (r"$(x-12)$ m", "usa el coeficiente lineal"), (r"$(x-36)$ m", "usa el término independiente")),
    S("05", "B", "R", r"¿Cuál es la factorización de $25y^2-81$?", r"$(5y-9)(5y+9)$", (r"$(5y-9)^2$", "lo confunde con un cuadrado de binomio"), (r"$(25y-81)(25y+81)$", "no saca raíz"), (r"$(5y-81)(5y+81)$", "saca raíz solo al primer término")),
    S("05", "M", "M", r"De una placa cuadrada de lado $a$ cm se recorta en una esquina un cuadrado de lado $3$ cm. El área restante se puede escribir como:", r"$(a-3)(a+3)$ cm$^2$", (r"$(a-3)^2$ cm$^2$", "confunde con cuadrado de binomio"), (r"$(a-9)(a+9)$ cm$^2$", "no saca raíz a $9$"), (r"$a^2-3$ cm$^2$", "no eleva $3$ al cuadrado")),
    S("06", "M", "R", r"¿Cuál es la factorización de $x^2-2x-35$?", r"$(x-7)(x+5)$", (r"$(x+7)(x-5)$", "signos intercambiados"), (r"$(x-7)(x-5)$", "producto positivo"), (r"$(x-35)(x+1)$", "busca solo el producto")),
    S("06", "A", "M", r"Una sala rectangular tiene área $x^2+9x+20$ m$^2$ y su ancho es $(x+4)$ m. ¿Cuánto más mide el largo que el ancho?", r"$1$ m", (r"$5$ m", "da el término del largo"), (r"$9$ m", "usa el coeficiente lineal"), (r"$4$ m", "da el término del ancho")),
    S("07", "M", "R", r"¿Cuál es la factorización de $x^3+27$?", r"$(x+3)(x^2-3x+9)$", (r"$(x+3)(x^2+3x+9)$", "signo del término central"), (r"$(x+3)^3$", "cree que es un cubo de binomio"), (r"$(x+3)(x^2+9)$", "olvida el término central")),
    S("08", "M", "R", r"¿Cuál es la factorización de $2x^2+7x+3$?", r"$(2x+1)(x+3)$", (r"$(2x+3)(x+1)$", "combina mal"), (r"$(2x+3)(x+3)$", "no verifica el término central"), (r"$2(x+1)(x+3)$", "saca un factor que no es común")),
    S("08", "A", "R", r"¿Cuál es la factorización de $3x^2-10x-8$?", r"$(3x+2)(x-4)$", (r"$(3x-2)(x+4)$", "signos intercambiados"), (r"$(3x-4)(x+2)$", "combina mal"), (r"$(3x+4)(x-2)$", "combina mal")),
    S("09", "A", "R", r"¿Cuál es la factorización completa de $2x^3-18x$?", r"$2x(x-3)(x+3)$", (r"$2x(x^2-9)$", "factoriza incompleto"), (r"$2x(x-3)^2$", "confunde con cuadrado de binomio"), (r"$2(x^3-9x)$", "factor común incompleto")),
    S("09", "A", "M", r"¿Qué fracción algebraica resulta de simplificar $\dfrac{x^2-16}{x^2+8x+16}$?", r"$\dfrac{x-4}{x+4}$", (r"$\dfrac{x+4}{x-4}$", "invierte"), (r"$-1$", "simplifica términos"), (r"$\dfrac{-16}{8x+16}$", "cancela $x^2$")),
    V("02", "M", r"$m(x-1)+n(x-1)=(x-1)(m+n)$.", True, r"Factor común $(x-1)$."),
    V("03", "M", r"$x^2+xy+2x+2y=(x+y)(x+2)$.", True, r"$x(x+y)+2(x+y)$."),
    V("08", "A", r"$6x^2+x-2=(3x+2)(2x-1)$.", True, r"$6x^2-3x+4x-2$."),
    V("04", "M", r"$x^2+6x+36$ es un trinomio cuadrado perfecto.", False, r"El doble producto debería ser $12x$."),
    V("07", "A", r"$8x^3-1=(2x-1)(4x^2+2x+1)$.", True, r"Diferencia de cubos."),
    T("01", "B", "Relaciona cada expresión con su factor común.", [(r"$9a^2-6a$", r"$3a(3a-2)$"), (r"$4x^2y+8xy^2$", r"$4xy(x+2y)$"), (r"$5m^3+10m^2-15m$", r"$5m(m^2+2m-3)$")], [r"$3a(3a-6)$"]),
    T("04", "M", "Relaciona cada trinomio con su factorización.", [(r"$x^2+10x+25$", r"$(x+5)^2$"), (r"$x^2-8x+16$", r"$(x-4)^2$"), (r"$4x^2+12x+9$", r"$(2x+3)^2$")], [r"$(x-5)^2$"]),
    T("05", "M", "Relaciona cada diferencia de cuadrados con su factorización.", [(r"$x^2-49$", r"$(x-7)(x+7)$"), (r"$9a^2-4$", r"$(3a-2)(3a+2)$"), (r"$1-16y^2$", r"$(1-4y)(1+4y)$")], [r"$(x-7)^2$"]),
    T("06", "M", "Relaciona cada trinomio con su factorización.", [(r"$x^2+5x+6$", r"$(x+2)(x+3)$"), (r"$x^2-x-6$", r"$(x-3)(x+2)$"), (r"$x^2+x-6$", r"$(x+3)(x-2)$"), (r"$x^2-5x+6$", r"$(x-2)(x-3)$")], [r"$(x+6)(x-1)$"]),
    T("02", "M", "Relaciona cada expresión con su factorización.", [(r"$a(b+2)+3(b+2)$", r"$(b+2)(a+3)$"), (r"$x(y-1)-(y-1)$", r"$(y-1)(x-1)$"), (r"$2m(n+4)+5(n+4)$", r"$(n+4)(2m+5)$")], [r"$(b+2)(a-3)$"]),
    T("07", "A", "Relaciona cada suma o diferencia de cubos con su factorización.", [(r"$x^3-8$", r"$(x-2)(x^2+2x+4)$"), (r"$x^3+1$", r"$(x+1)(x^2-x+1)$"), (r"$27a^3-1$", r"$(3a-1)(9a^2+3a+1)$")], [r"$(x-2)^3$"]),
]
