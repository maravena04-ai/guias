"""Teoría ampliada 4M-ALG-POT (Función potencia)."""

CONTENIDO = "4M-ALG-POT"
CARPETA = "contenido/algebra/4M/funcion_potencia"

B = {}

B["4M-ALG-POT-01"] = dict(
    objetivo="Reconocer y evaluar funciones potencia.",
    explicacion=[
        r"Una \textbf{función potencia} tiene la forma $f(x)=ax^n$, con $a\neq0$ y $n$ entero. La variable está en la "
        r"\textbf{base} y el exponente es fijo: al revés de la función exponencial, donde la variable está en el exponente.",
        r"Si $n<0$, la potencia es una fracción: $ax^n=\dfrac{a}{x^{|n|}}$. Al evaluar, primero se calcula la potencia y "
        r"después se multiplica por $a$, cuidando los signos de las bases negativas.",
    ],
    definiciones=[dict(titulo="Función potencia", contenido=r"f(x)=ax^n,\quad a\ne0,\ n\in\mathbb{Z}")],
    pasos=[
        r"Reemplaza $x$ entre paréntesis.",
        r"Calcula la potencia.",
        r"Multiplica por $a$.",
    ],
    ejemplos=[
        dict(enunciado=r"Si $f(x)=2x^{-3}$, calcula $f\left(\dfrac12\right)$.",
             pasos=[r"$\left(\dfrac12\right)^{-3}=2^3=8$.", r"$2\cdot8$."],
             resultado=r"$\ro{16}$"),
        dict(enunciado=r"Si $g(x)=-3x^2$, calcula $g(-2)$.",
             pasos=[r"$(-2)^2=4$.", r"$-3\cdot4$."],
             resultado=r"$\ro{-12}$"),
        dict(enunciado=r"¿Cuáles son funciones potencia: $f(x)=5x^4$, $g(x)=4^x$, $h(x)=\dfrac{3}{x^2}$?",
             pasos=[r"$g$ tiene la variable en el exponente.", r"$h(x)=3x^{-2}$."],
             resultado=r"\ro{$f$ y $h$}"),
    ],
    error_frecuente=r"Calcular $-3\cdot(-2)^2$ como $(-3\cdot-2)^2=36$.",
    consejo=r"Potencia primero, coeficiente después.",
)

B["4M-ALG-POT-02"] = dict(
    objetivo="Analizar la función potencia con exponente natural par.",
    explicacion=[
        r"Si $n$ es par y positivo, $f(x)=x^n$ nunca es negativa, porque una potencia par de cualquier número es positiva o "
        r"cero. Su dominio es $\mathbb R$ y su recorrido $\left[0,+\infty\right[$.",
        r"Es una función \textbf{par}: $f(-x)=f(x)$, por eso es simétrica respecto del eje $Y$. Decrece en "
        r"$\left]-\infty,0\right]$, crece en $\left[0,+\infty\right[$ y pasa por $(-1,1)$, $(0,0)$ y $(1,1)$.",
        r"Mientras mayor es $n$, la gráfica es más plana cerca de $0$ y más empinada fuera de $[-1,1]$.",
    ],
    definiciones=[dict(titulo="Exponente par", contenido=r"\mathrm{Dom}=\mathbb{R},\ \ \mathrm{Rec}=\left[0,+\infty\right[,\ \ f(-x)=f(x)")],
    pasos=[
        r"Verifica que $n$ sea par.",
        r"Usa la simetría: $f(-x)=f(x)$.",
        r"Ubica el mínimo en $(0,0)$.",
    ],
    ejemplos=[
        dict(enunciado=r"Para $f(x)=x^4$, calcula $f(-2)$ y $f(2)$.",
             pasos=[r"$(-2)^4=16$ y $2^4=16$."],
             resultado=r"ambos valen $\ro{16}$; mínimo en $(0,0)$"),
        dict(enunciado=r"Compara $x^2$ y $x^4$ en $x=\dfrac12$ y en $x=2$.",
             pasos=[r"En $\dfrac12$: $\dfrac14$ y $\dfrac1{16}$.", r"En $2$: $4$ y $16$."],
             resultado=r"$x^4$ es \ro{más plana} cerca de $0$ y \ro{más empinada} lejos"),
        dict(enunciado=r"¿Tiene solución $x^6=-1$ en los reales?",
             pasos=[r"El recorrido de $x^6$ es $\left[0,+\infty\right[$."],
             resultado=r"\ro{no}"),
    ],
    error_frecuente=r"Calcular $(-2)^4$ como $-16$.",
    consejo=r"Exponente par: la gráfica tiene forma de «U».",
)

B["4M-ALG-POT-03"] = dict(
    objetivo="Analizar la función potencia con exponente natural impar.",
    explicacion=[
        r"Si $n$ es impar y positivo, $f(x)=x^n$ conserva el signo de $x$: es negativa para $x<0$ y positiva para $x>0$. Su "
        r"dominio y su recorrido son $\mathbb R$.",
        r"Es una función \textbf{impar}: $f(-x)=-f(x)$, por eso es simétrica respecto del origen. Es creciente en todo su "
        r"dominio y pasa por $(-1,-1)$, $(0,0)$ y $(1,1)$.",
    ],
    definiciones=[dict(titulo="Exponente impar", contenido=r"\mathrm{Dom}=\mathrm{Rec}=\mathbb{R},\ \ f(-x)=-f(x)")],
    pasos=[
        r"Verifica que $n$ sea impar.",
        r"Usa la simetría: $f(-x)=-f(x)$.",
        r"Describe: creciente, pasa por el origen.",
    ],
    ejemplos=[
        dict(enunciado=r"Para $f(x)=x^3$, calcula $f(-2)$ y $f(2)$.",
             pasos=[r"$(-2)^3=-8$ y $2^3=8$."],
             resultado=r"$f(-2)=\ro{-8}$ y $f(2)=\ro{8}$"),
        dict(enunciado=r"Demuestra que $f(x)=x^5$ es impar.",
             pasos=[r"$f(-x)=(-x)^5=-x^5=-f(x)$."],
             resultado=r"\ro{es impar}; $f(-1)=-1$ y $f(1)=1$"),
        dict(enunciado=r"Resuelve $x^3=-27$.",
             pasos=[r"El recorrido es $\mathbb R$ y la función es creciente: hay una única solución."],
             resultado=r"$\ro{x=-3}$"),
    ],
    error_frecuente=r"Confundir la simetría impar (respecto del origen) con la par (respecto del eje $Y$).",
    consejo=r"Exponente impar: la gráfica sube de izquierda a derecha.",
)

B["4M-ALG-POT-04"] = dict(
    objetivo="Analizar la función potencia con exponente entero negativo.",
    explicacion=[
        r"Si $n<0$, $f(x)=x^n=\dfrac{1}{x^{|n|}}$ no está definida en $0$: su dominio es $\mathbb R-\{0\}$.",
        r"Cerca de $0$ los valores crecen sin límite y lejos de $0$ se acercan a $0$: tiene \textbf{asíntotas} $x=0$ e "
        r"$y=0$.",
        r"Si $|n|$ es impar (como $\dfrac1x$), la función es impar y su recorrido es $\mathbb R-\{0\}$. Si $|n|$ es par (como "
        r"$\dfrac{1}{x^2}$), es par y su recorrido es $\left]0,+\infty\right[$.",
    ],
    definiciones=[dict(titulo="Exponente negativo", contenido=r"x^{-n}=\dfrac{1}{x^n},\ \ x\ne0\qquad\text{asíntotas }x=0\ \text{e}\ y=0")],
    pasos=[
        r"Escribe la función como fracción.",
        r"Excluye $x=0$ del dominio.",
        r"Según la paridad de $|n|$, determina simetría y recorrido.",
    ],
    ejemplos=[
        dict(enunciado=r"Describe $f(x)=\dfrac{1}{x^2}$.",
             pasos=[r"$|n|=2$ par; siempre positiva."],
             resultado=r"par; asíntotas $x=0$ e $y=0$; recorrido $\ro{\left]0,+\infty\right[}$"),
        dict(enunciado=r"Describe $f(x)=x^{-3}$ y calcula $f(-1)$ y $f(2)$.",
             pasos=[r"$f(x)=\dfrac{1}{x^3}$; $|n|=3$ impar."],
             resultado=r"impar; $f(-1)=-1$, $f(2)=\dfrac18$; recorrido $\ro{\mathbb{R}-\{0\}}$"),
        dict(enunciado=r"¿Qué pasa con $f(x)=\dfrac1x$ cuando $x$ toma los valores $0{,}1$; $0{,}01$; $0{,}001$?",
             pasos=[r"$f=10$; $100$; $1{.}000$."],
             resultado=r"crece \ro{sin límite}: asíntota $x=0$"),
    ],
    error_frecuente=r"Incluir $x=0$ en el dominio.",
    consejo=r"Una tabla con valores cercanos a $0$ y muy grandes muestra las asíntotas.",
)

B["4M-ALG-POT-05"] = dict(
    objetivo="Describir el efecto del coeficiente $a$ en la función potencia.",
    explicacion=[
        r"El coeficiente $a$ multiplica todas las imágenes de $x^n$. Si $|a|>1$, la gráfica se \textbf{estira} "
        r"verticalmente; si $0<|a|<1$, se \textbf{comprime}.",
        r"Si $a<0$, la gráfica se \textbf{refleja} respecto del eje $X$: cambian la monotonía y el recorrido (por ejemplo, "
        r"$\left[0,+\infty\right[$ pasa a $\left]-\infty,0\right]$).",
    ],
    definiciones=[dict(titulo="Efecto de $a$", contenido=r"|a|>1:\ \text{estira}\qquad0<|a|<1:\ \text{comprime}\qquad a<0:\ \text{refleja respecto del eje }X")],
    pasos=[
        r"Compara $|a|$ con $1$.",
        r"Mira el signo de $a$.",
        r"Ajusta el recorrido y la monotonía.",
    ],
    ejemplos=[
        dict(enunciado=r"Describe $f(x)=-2x^2$ respecto de $y=x^2$.",
             pasos=[r"$|a|=2$: estira; $a<0$: refleja."],
             resultado=r"recorrido $\ro{\left]-\infty,0\right]}$; máximo en $(0,0)$"),
        dict(enunciado=r"Describe $f(x)=\dfrac{1}{2}x^3$ respecto de $y=x^3$.",
             pasos=[r"$f(2)=4$ en vez de $8$."],
             resultado=r"\ro{compresión} vertical a la mitad; sigue creciente, recorrido $\mathbb R$"),
        dict(enunciado=r"Describe $f(x)=-\dfrac{1}{x}$.",
             pasos=[r"$a=-1$ refleja $\dfrac1x$."],
             resultado=r"queda en los cuadrantes \ro{II y IV}"),
    ],
    error_frecuente=r"Pensar que $a<0$ refleja respecto del eje $Y$.",
    consejo=r"Evalúa en $x=1$: la imagen es $a$.",
)

B["4M-ALG-POT-06"] = dict(
    objetivo="Resumir las características de la función potencia según $n$ y $a$.",
    explicacion=[
        r"Las características de $f(x)=ax^n$ dependen de tres datos: la \textbf{paridad} de $n$ (simetría), el \textbf{signo} "
        r"de $n$ (si hay asíntotas) y el \textbf{signo} de $a$ (reflexión).",
        r"Con $n$ par la función es par; con $n$ impar, impar. Con $n$ negativo se excluye el $0$ y aparecen asíntotas. Con "
        r"$a<0$ todo se refleja respecto del eje $X$.",
    ],
    definiciones=[dict(titulo="Paridad", contenido=r"f(-x)=f(x):\ \text{par}\qquad f(-x)=-f(x):\ \text{impar}")],
    pasos=[
        r"Clasifica $n$: par o impar, positivo o negativo.",
        r"Mira el signo de $a$.",
        r"Escribe dominio, recorrido, simetría y monotonía.",
    ],
    ejemplos=[
        dict(enunciado=r"Describe $f(x)=3x^4$.",
             pasos=[r"$n$ par positivo, $a>0$."],
             resultado=r"Dom $\mathbb R$; Rec $\ro{\left[0,+\infty\right[}$; par; mínimo en $(0,0)$"),
        dict(enunciado=r"Describe $f(x)=2x^{-2}$.",
             pasos=[r"$n$ par negativo, $a>0$."],
             resultado=r"Dom $\mathbb R-\{0\}$; Rec $\ro{\left]0,+\infty\right[}$; par; asíntotas $x=0$, $y=0$"),
        dict(enunciado=r"Describe $f(x)=-x^{-1}$.",
             pasos=[r"$n$ impar negativo, $a<0$."],
             resultado=r"Dom y Rec $\mathbb R-\{0\}$; impar; \ro{creciente} en cada intervalo"),
    ],
    error_frecuente=r"Decir que $\dfrac1x$ es decreciente en todo su dominio: lo es en cada intervalo por separado.",
    consejo=r"Arma una tabla con las cuatro combinaciones de $n$ y úsala como referencia.",
)

B["4M-ALG-POT-07"] = dict(
    objetivo="Aplicar traslaciones a la función potencia.",
    explicacion=[
        r"En $f(x)=a(x-h)^n+k$, la gráfica de $ax^n$ se traslada $h$ unidades horizontalmente y $k$ verticalmente. El punto "
        r"$(0,0)$ pasa a $(h,k)$.",
        r"Si $n<0$, las asíntotas también se trasladan: pasan a ser $x=h$ e $y=k$, y el dominio excluye $x=h$.",
    ],
    definiciones=[dict(titulo="Traslaciones", contenido=r"f(x)=a(x-h)^n+k\qquad(0,0)\to(h,k)")],
    pasos=[
        r"Identifica $h$ (signo contrario al del paréntesis) y $k$.",
        r"Traslada el punto clave o las asíntotas.",
        r"Ajusta dominio y recorrido.",
    ],
    ejemplos=[
        dict(enunciado=r"Determina las asíntotas de $f(x)=\dfrac{1}{x-2}+3$.",
             pasos=[r"$h=2$, $k=3$."],
             resultado=r"$\ro{x=2}$ e $\ro{y=3}$"),
        dict(enunciado=r"Analiza $f(x)=(x+1)^2-4$.",
             pasos=[r"$h=-1$, $k=-4$: $(0,0)$ pasa a $(-1,-4)$."],
             resultado=r"mínimo en $\ro{(-1,-4)}$; recorrido $\left[-4,+\infty\right[$"),
        dict(enunciado=r"Escribe la función que resulta de trasladar $y=x^3$ dos unidades a la derecha y una hacia arriba.",
             pasos=[r"$h=2$, $k=1$."],
             resultado=r"$\ro{f(x)=(x-2)^3+1}$"),
    ],
    error_frecuente=r"Trasladar a la derecha cuando el paréntesis dice $x+1$.",
    consejo=r"La asíntota vertical está donde se anula el denominador.",
)

B["4M-ALG-POT-08"] = dict(
    objetivo="Modelar situaciones con funciones potencia.",
    explicacion=[
        r"Muchas magnitudes son proporcionales a una potencia de otra: las áreas a $x^2$, los volúmenes a $x^3$, la "
        r"intensidad de la luz o la gravedad a $\dfrac{k}{d^2}$ (inverso del cuadrado) y la proporcionalidad inversa a "
        r"$\dfrac kx$.",
        r"Propiedad clave: si $x$ se multiplica por $c$, entonces $ax^n$ se multiplica por $c^n$.",
    ],
    definiciones=[dict(titulo="Escalamiento", contenido=r"f(x)=ax^n\ \Rightarrow\ f(cx)=c^n\cdot f(x)")],
    pasos=[
        r"Identifica el exponente del modelo.",
        r"Calcula el factor de cambio $c$.",
        r"Multiplica por $c^n$.",
    ],
    ejemplos=[
        dict(enunciado=r"La intensidad de la luz es $I(d)=\dfrac{k}{d^2}$. Si la distancia se triplica, ¿qué pasa con la intensidad?",
             pasos=[r"$I(3d)=\dfrac{k}{9d^2}$."],
             resultado=r"\ro{se reduce a la novena parte}"),
        dict(enunciado=r"El volumen de un cubo de arista $x$ es $V(x)=x^3$. ¿Qué pasa con el volumen si la arista se duplica?",
             pasos=[r"$(2x)^3=8x^3$."],
             resultado=r"\ro{se multiplica por $8$}"),
        dict(enunciado=r"El tiempo de un viaje es $T(v)=\dfrac{240}{v}$ horas. Si la rapidez se duplica, ¿qué pasa con el tiempo?",
             pasos=[r"$n=-1$: $2^{-1}=\dfrac12$."],
             resultado=r"\ro{se reduce a la mitad}"),
    ],
    error_frecuente=r"Pensar que al duplicar la arista el volumen se duplica.",
    consejo=r"El exponente del modelo indica cuánto se amplifica el cambio.",
)
