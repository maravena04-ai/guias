"""Teoría ampliada 1M-ALG-FACT (Factorización)."""

CONTENIDO = "1M-ALG-FACT"
CARPETA = "contenido/algebra/1M/factorizacion"

B = {}

B["1M-ALG-FACT-01"] = dict(
    objetivo="Factorizar extrayendo un factor común monomio.",
    explicacion=[
        r"\textbf{Factorizar} es escribir una expresión como un \textbf{producto}. Es el proceso inverso de multiplicar: si "
        r"$4x^2(x+2)=4x^3+8x^2$, factorizar $4x^3+8x^2$ es volver a $4x^2(x+2)$.",
        r"Si todos los términos tienen un factor en común, se extrae: se escribe delante y, entre paréntesis, queda cada "
        r"término dividido por él.",
        r"Para extraer el \textbf{máximo} factor común, se toma el m.c.d. de los coeficientes y cada letra que aparece en "
        r"todos los términos con su \textbf{menor} exponente.",
    ],
    definiciones=[dict(titulo="Factor común", contenido=r"ab+ac=a(b+c)")],
    pasos=[
        r"Calcula el m.c.d. de los coeficientes.",
        r"Toma las letras comunes con su menor exponente.",
        r"Divide cada término por el factor común y comprueba multiplicando.",
    ],
    ejemplos=[
        dict(enunciado=r"Factoriza $4x^3+8x^2$.",
             pasos=[r"m.c.d.$(4,8)=4$; letra común $x$ con menor exponente $2$.", r"$4x^3:4x^2=x$ y $8x^2:4x^2=2$."],
             resultado=r"$\ro{4x^2(x+2)}$"),
        dict(enunciado=r"Factoriza $6a^2b-9ab^2+3ab$.",
             pasos=[r"m.c.d.$(6,9,3)=3$; letras comunes $a$ y $b$.", r"$6a^2b:3ab=2a$; $-9ab^2:3ab=-3b$; $3ab:3ab=1$."],
             resultado=r"$\ro{3ab(2a-3b+1)}$"),
        dict(enunciado=r"Factoriza $10m^4-15m^3+5m^2$.",
             pasos=[r"Factor común $5m^2$.", r"Cocientes: $2m^2$, $-3m$, $1$."],
             resultado=r"$\ro{5m^2(2m^2-3m+1)}$"),
    ],
    error_frecuente=r"Olvidar el $1$ cuando un término es igual al factor común: $6a^2b-9ab^2+3ab\neq3ab(2a-3b)$.",
    consejo=r"Comprueba siempre multiplicando: debes volver a la expresión original.",
)

B["1M-ALG-FACT-02"] = dict(
    objetivo="Factorizar extrayendo un factor común polinomio.",
    explicacion=[
        r"A veces el factor común no es un monomio sino un \textbf{polinomio} entero, por ejemplo $(x-2)$. Se extrae igual "
        r"que un monomio: se escribe una vez delante y entre paréntesis queda lo que lo multiplicaba en cada término.",
        r"Si un término es solo el polinomio, como $-(m+1)$, se piensa como $-1\cdot(m+1)$, y el $-1$ queda dentro del "
        r"segundo paréntesis.",
    ],
    definiciones=[dict(titulo="Factor común polinomio", contenido=r"a(x+y)+b(x+y)=(x+y)(a+b)")],
    pasos=[
        r"Identifica el polinomio que se repite en todos los términos.",
        r"Escríbelo como primer factor.",
        r"Reúne en el segundo factor lo que lo acompañaba en cada término.",
    ],
    ejemplos=[
        dict(enunciado=r"Factoriza $3x(x-2)+2y(x-2)$.",
             pasos=[r"Factor común: $(x-2)$.", r"Lo acompañan $3x$ y $2y$."],
             resultado=r"$\ro{(x-2)(3x+2y)}$"),
        dict(enunciado=r"Factoriza $a(m+1)-(m+1)$.",
             pasos=[r"Se escribe $a(m+1)-1\cdot(m+1)$.", r"Lo acompañan $a$ y $-1$."],
             resultado=r"$\ro{(m+1)(a-1)}$"),
        dict(enunciado=r"Factoriza $x(a-b)+y(b-a)$.",
             pasos=[r"$(b-a)=-(a-b)$, así que $y(b-a)=-y(a-b)$.", r"Factor común $(a-b)$."],
             resultado=r"$\ro{(a-b)(x-y)}$"),
    ],
    error_frecuente=r"Perder el $-1$ en $a(m+1)-(m+1)$ y escribir $(m+1)a$.",
    consejo=r"Si dos paréntesis son opuestos, como $(a-b)$ y $(b-a)$, saca un signo menos para igualarlos.",
)

B["1M-ALG-FACT-03"] = dict(
    objetivo="Factorizar polinomios por agrupación de términos.",
    explicacion=[
        r"Cuando no hay un factor común a todos los términos, a veces se pueden \textbf{agrupar} de a dos de modo que cada "
        r"grupo tenga su propio factor común.",
        r"Al extraer el factor común de cada grupo debe aparecer el \textbf{mismo binomio} en ambos; ese binomio se extrae "
        r"al final como factor común polinomio.",
        r"Si el binomio no coincide, se prueba otra agrupación o se saca un signo menos.",
    ],
    definiciones=[dict(titulo="Agrupación", contenido=r"ax+ay+bx+by=a(x+y)+b(x+y)=(x+y)(a+b)")],
    pasos=[
        r"Agrupa los términos de a dos.",
        r"Extrae el factor común de cada grupo.",
        r"Extrae el binomio común que aparece.",
    ],
    ejemplos=[
        dict(enunciado=r"Factoriza $x^3+3x^2+2x+6$.",
             pasos=[r"$(x^3+3x^2)+(2x+6)$.", r"$x^2(x+3)+2(x+3)$."],
             resultado=r"$\ro{(x+3)(x^2+2)}$"),
        dict(enunciado=r"Factoriza $4x^3-2x^2+6x-3$.",
             pasos=[r"$2x^2(2x-1)+3(2x-1)$."],
             resultado=r"$\ro{(2x-1)(2x^2+3)}$"),
        dict(enunciado=r"Factoriza $ab-3a-2b+6$.",
             pasos=[r"$a(b-3)-2(b-3)$: del segundo grupo se extrae $-2$ para que quede $(b-3)$."],
             resultado=r"$\ro{(b-3)(a-2)}$"),
    ],
    error_frecuente=r"Extraer $+2$ en vez de $-2$ en $-2b+6$: quedaría $2(-b+3)$, que no coincide con $(b-3)$.",
    consejo=r"Si el segundo grupo empieza con signo menos, extrae un factor negativo.",
)

B["1M-ALG-FACT-04"] = dict(
    objetivo="Reconocer y factorizar trinomios cuadrados perfectos.",
    explicacion=[
        r"Un trinomio es \textbf{cuadrado perfecto} si dos de sus términos son cuadrados, $a^2$ y $b^2$, y el tercero es el "
        r"doble producto de sus raíces, $\pm2ab$. En ese caso es el desarrollo de un cuadrado de binomio.",
        r"Para factorizarlo se sacan las raíces de los términos cuadrados y se unen con el signo del término central: "
        r"$a^2\pm2ab+b^2=(a\pm b)^2$.",
        r"Siempre hay que \textbf{verificar} el término central: $x^2+5x+4$ tiene dos cuadrados, pero $2\cdot x\cdot2=4x\neq5x$.",
    ],
    definiciones=[dict(titulo="Trinomio cuadrado perfecto", contenido=r"a^2\pm2ab+b^2=(a\pm b)^2")],
    pasos=[
        r"Identifica los dos términos cuadrados y calcula sus raíces $a$ y $b$.",
        r"Verifica que el tercer término sea $2ab$.",
        r"Escribe $(a\pm b)^2$ con el signo del término central.",
    ],
    ejemplos=[
        dict(enunciado=r"Factoriza $4y^2-20y+25$.",
             pasos=[r"$4y^2=(2y)^2$ y $25=5^2$.", r"$2\cdot2y\cdot5=20y$ \checkmark", r"El término central es negativo."],
             resultado=r"$\ro{(2y-5)^2}$"),
        dict(enunciado=r"Factoriza $\dfrac{9x^2}{4}-\dfrac{21xy^2}{5}+\dfrac{49y^4}{25}$.",
             pasos=[r"Raíces: $\dfrac{3x}{2}$ y $\dfrac{7y^2}{5}$.", r"$2\cdot\dfrac{3x}{2}\cdot\dfrac{7y^2}{5}=\dfrac{21xy^2}{5}$ \checkmark"],
             resultado=r"$\ro{\left(\dfrac{3x}{2}-\dfrac{7y^2}{5}\right)^2}$"),
        dict(enunciado=r"¿Es $x^2+5x+4$ un trinomio cuadrado perfecto?",
             pasos=[r"Raíces: $x$ y $2$.", r"$2\cdot x\cdot2=4x\neq5x$."],
             resultado=r"\ro{no}"),
    ],
    error_frecuente=r"Factorizar como cuadrado perfecto sin verificar el término central.",
    consejo=r"Los términos cuadrados siempre son positivos; el signo del binomio lo da el término central.",
)

B["1M-ALG-FACT-05"] = dict(
    objetivo="Factorizar diferencias de cuadrados.",
    explicacion=[
        r"Una \textbf{diferencia de cuadrados} es una resta de dos términos que son cuadrados perfectos. Se factoriza como "
        r"la suma por la diferencia de sus raíces: $a^2-b^2=(a+b)(a-b)$. Es el producto notable «suma por diferencia» leído "
        r"al revés.",
        r"Para reconocerla: debe haber exactamente dos términos, separados por un signo menos, y ambos deben tener raíz "
        r"exacta (coeficiente cuadrado y exponentes pares).",
        r"Una \textbf{suma} de cuadrados, como $x^2+9$, no se puede factorizar con números reales.",
    ],
    definiciones=[dict(titulo="Diferencia de cuadrados", contenido=r"a^2-b^2=(a+b)(a-b)")],
    pasos=[
        r"Verifica que sea una resta de dos cuadrados.",
        r"Calcula las raíces $a$ y $b$.",
        r"Escribe $(a+b)(a-b)$ y revisa si algún factor se puede seguir factorizando.",
    ],
    ejemplos=[
        dict(enunciado=r"Factoriza $x^4-36$.",
             pasos=[r"Raíces: $x^2$ y $6$."],
             resultado=r"$\ro{(x^2+6)(x^2-6)}$"),
        dict(enunciado=r"Factoriza $4y^2-25$.",
             pasos=[r"Raíces: $2y$ y $5$."],
             resultado=r"$\ro{(2y+5)(2y-5)}$"),
        dict(enunciado=r"Factoriza completamente $x^4-16$.",
             pasos=[r"$(x^2+4)(x^2-4)$.", r"$x^2-4$ es otra diferencia de cuadrados: $(x+2)(x-2)$."],
             resultado=r"$\ro{(x^2+4)(x+2)(x-2)}$"),
    ],
    error_frecuente=r"Factorizar una suma de cuadrados como si fuera diferencia: $x^2+9\neq(x+3)(x-3)$.",
    consejo=r"Después de factorizar, revisa si el factor con resta es otra diferencia de cuadrados.",
)

B["1M-ALG-FACT-06"] = dict(
    objetivo="Factorizar trinomios de la forma $x^2+bx+c$.",
    explicacion=[
        r"Un trinomio $x^2+bx+c$ (con coeficiente $1$ en $x^2$) se factoriza como $(x+p)(x+q)$, donde $p$ y $q$ son dos "
        r"números cuyo \textbf{producto} es $c$ y cuya \textbf{suma} es $b$. Es el producto «binomios con término común» "
        r"leído al revés.",
        r"Los signos ayudan a buscar: si $c>0$, ambos números tienen el mismo signo, que es el de $b$. Si $c<0$, tienen "
        r"signos distintos, y el de mayor valor absoluto lleva el signo de $b$.",
        r"Se recomienda listar los pares de factores de $c$ y elegir el que suma $b$.",
    ],
    definiciones=[dict(titulo="Trinomio $x^2+bx+c$", contenido=r"x^2+bx+c=(x+p)(x+q),\quad p\cdot q=c,\ p+q=b")],
    pasos=[
        r"Determina los signos de $p$ y $q$ según $c$ y $b$.",
        r"Lista los pares de factores de $c$ y elige el que suma $b$.",
        r"Escribe $(x+p)(x+q)$ y comprueba.",
    ],
    ejemplos=[
        dict(enunciado=r"Factoriza $x^2+7x+12$.",
             pasos=[r"$c>0$ y $b>0$: ambos positivos.", r"Pares de $12$: $(1,12)$, $(2,6)$, $(3,4)$; suma $7$: $(3,4)$."],
             resultado=r"$\ro{(x+3)(x+4)}$"),
        dict(enunciado=r"Factoriza $x^2-2x-15$.",
             pasos=[r"$c<0$: signos distintos; el mayor es negativo.", r"$(-5)\cdot3=-15$ y $-5+3=-2$."],
             resultado=r"$\ro{(x-5)(x+3)}$"),
        dict(enunciado=r"Factoriza $x^2-9x+20$.",
             pasos=[r"$c>0$ y $b<0$: ambos negativos.", r"$(-4)(-5)=20$ y $-4-5=-9$."],
             resultado=r"$\ro{(x-4)(x-5)}$"),
    ],
    error_frecuente=r"Buscar números que sumen $c$ y multipliquen $b$; es al revés: producto $c$, suma $b$.",
    consejo=r"Comprueba con el producto de binomios con término común.",
)

B["1M-ALG-FACT-07"] = dict(
    objetivo="Factorizar sumas y diferencias de cubos.",
    explicacion=[
        r"Una suma o diferencia de dos cubos perfectos se factoriza como un binomio por un trinomio: "
        r"$a^3+b^3=(a+b)(a^2-ab+b^2)$ y $a^3-b^3=(a-b)(a^2+ab+b^2)$.",
        r"El binomio tiene el \textbf{mismo signo} que la expresión original. En el trinomio, el término central $ab$ lleva "
        r"el signo \textbf{contrario}, y el último término siempre es positivo.",
        r"Los cubos más usados son $1$, $8$, $27$, $64$, $125$ y las potencias $x^3$, $x^6$, …",
    ],
    definiciones=[dict(titulo="Suma y diferencia de cubos",
                       contenido=r"a^3+b^3=(a+b)(a^2-ab+b^2)\qquad a^3-b^3=(a-b)(a^2+ab+b^2)")],
    pasos=[
        r"Calcula las raíces cúbicas $a$ y $b$.",
        r"Escribe el binomio con el signo original.",
        r"Arma el trinomio $a^2\mp ab+b^2$.",
    ],
    ejemplos=[
        dict(enunciado=r"Factoriza $8y^3+1$.",
             pasos=[r"$a=2y$ y $b=1$.", r"$(2y+1)\left((2y)^2-2y\cdot1+1\right)$."],
             resultado=r"$\ro{(2y+1)(4y^2-2y+1)}$"),
        dict(enunciado=r"Factoriza $27x^3-8$.",
             pasos=[r"$a=3x$ y $b=2$.", r"Trinomio: $9x^2+6x+4$."],
             resultado=r"$\ro{(3x-2)(9x^2+6x+4)}$"),
        dict(enunciado=r"Factoriza $m^3-64$.",
             pasos=[r"$a=m$ y $b=4$."],
             resultado=r"$\ro{(m-4)(m^2+4m+16)}$"),
    ],
    error_frecuente=r"Poner $2ab$ en el trinomio (como en el cuadrado de binomio). En los cubos es solo $ab$.",
    consejo=r"Recuerda el patrón de signos: «mismo, opuesto, siempre positivo».",
)

B["1M-ALG-FACT-08"] = dict(
    objetivo=r"Factorizar trinomios de la forma $ax^2+bx+c$ con $a\neq1$.",
    explicacion=[
        r"Cuando el coeficiente de $x^2$ no es $1$, se buscan dos números $p$ y $q$ cuyo \textbf{producto} sea $a\cdot c$ y "
        r"cuya \textbf{suma} sea $b$.",
        r"Con ellos se separa el término central en dos: $bx=px+qx$. El polinomio queda con cuatro términos y se factoriza "
        r"por \textbf{agrupación}.",
        r"Antes de empezar, conviene revisar si hay un factor común numérico que extraer.",
    ],
    definiciones=[dict(titulo="Método", contenido=r"ax^2+bx+c=ax^2+px+qx+c,\quad p\cdot q=a\cdot c,\ p+q=b")],
    pasos=[
        r"Calcula $a\cdot c$ y busca $p$ y $q$ con producto $a\cdot c$ y suma $b$.",
        r"Reescribe $bx$ como $px+qx$.",
        r"Factoriza por agrupación.",
    ],
    ejemplos=[
        dict(enunciado=r"Factoriza $2x^2+7x+3$.",
             pasos=[r"$a\cdot c=6$; números $6$ y $1$ (suman $7$).", r"$2x^2+6x+x+3=2x(x+3)+1(x+3)$."],
             resultado=r"$\ro{(x+3)(2x+1)}$"),
        dict(enunciado=r"Factoriza $3x^2-5x-2$.",
             pasos=[r"$a\cdot c=-6$; números $-6$ y $1$ (suman $-5$).", r"$3x^2-6x+x-2=3x(x-2)+1(x-2)$."],
             resultado=r"$\ro{(x-2)(3x+1)}$"),
        dict(enunciado=r"Factoriza $6x^2-7x+2$.",
             pasos=[r"$a\cdot c=12$; números $-3$ y $-4$ (suman $-7$).", r"$6x^2-3x-4x+2=3x(2x-1)-2(2x-1)$."],
             resultado=r"$\ro{(2x-1)(3x-2)}$"),
    ],
    error_frecuente=r"Buscar números con producto $c$ (como en $x^2+bx+c$) en vez de $a\cdot c$.",
    consejo=r"Comprueba multiplicando los binomios: debes volver al trinomio original.",
)

B["1M-ALG-FACT-09"] = dict(
    objetivo="Factorizar completamente combinando varios métodos.",
    explicacion=[
        r"Factorizar \textbf{completamente} significa seguir hasta que ningún factor se pueda descomponer más.",
        r"Un orden recomendado es: \textbf{1)} extraer el factor común; \textbf{2)} identificar el caso según la cantidad de "
        r"términos: dos términos (diferencia de cuadrados, suma o diferencia de cubos), tres términos (trinomio cuadrado "
        r"perfecto, $x^2+bx+c$, $ax^2+bx+c$) o cuatro términos (agrupación); \textbf{3)} revisar si algún factor obtenido "
        r"se puede seguir factorizando.",
    ],
    pasos=[
        r"Extrae el factor común.",
        r"Cuenta los términos e identifica el caso.",
        r"Revisa cada factor obtenido.",
    ],
    ejemplos=[
        dict(enunciado=r"Factoriza completamente $2x^3-2x$.",
             pasos=[r"Factor común: $2x(x^2-1)$.", r"$x^2-1$ es diferencia de cuadrados: $(x+1)(x-1)$."],
             resultado=r"$\ro{2x(x+1)(x-1)}$"),
        dict(enunciado=r"Factoriza completamente $3x^3-12x^2+12x$.",
             pasos=[r"Factor común: $3x(x^2-4x+4)$.", r"$x^2-4x+4$ es trinomio cuadrado perfecto: $(x-2)^2$."],
             resultado=r"$\ro{3x(x-2)^2}$"),
        dict(enunciado=r"Factoriza completamente $x^3+2x^2-9x-18$.",
             pasos=[r"Agrupación: $x^2(x+2)-9(x+2)=(x+2)(x^2-9)$.", r"$x^2-9=(x+3)(x-3)$."],
             resultado=r"$\ro{(x+2)(x+3)(x-3)}$"),
    ],
    error_frecuente=r"Detenerse en $2x(x^2-1)$: el factor $x^2-1$ todavía se puede factorizar.",
    consejo=r"Empieza siempre por el factor común; simplifica mucho el resto.",
)
