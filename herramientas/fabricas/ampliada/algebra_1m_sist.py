"""Teoría ampliada 1M-ALG-SIST (Sistemas de ecuaciones lineales)."""

CONTENIDO = "1M-ALG-SIST"
CARPETA = "contenido/algebra/1M/sistemas_ecuaciones"

B = {}

B["1M-ALG-SIST-01"] = dict(
    objetivo="Comprender qué es un sistema de ecuaciones lineales y verificar si un par es solución.",
    explicacion=[
        r"Un \textbf{sistema de ecuaciones lineales} $2\times2$ está formado por dos ecuaciones de primer grado con las mismas "
        r"dos incógnitas. Resolverlo es encontrar los valores que cumplen \textbf{ambas ecuaciones a la vez}.",
        r"La \textbf{solución} es un par ordenado $(x,y)$. Para verificarlo, se reemplazan los valores en cada ecuación: debe "
        r"cumplir las dos. Si cumple solo una, no es solución del sistema.",
        r"Gráficamente, cada ecuación es una recta y la solución es el punto donde se cortan.",
    ],
    definiciones=[dict(titulo="Sistema $2\\times2$", contenido=r"\begin{cases}a_1x+b_1y=c_1\\a_2x+b_2y=c_2\end{cases}")],
    pasos=[
        r"Reemplaza $x$ e $y$ en la primera ecuación y verifica.",
        r"Repite con la segunda.",
        r"Es solución solo si cumple ambas.",
    ],
    ejemplos=[
        dict(enunciado=r"¿Es $(3,2)$ solución de $\begin{cases}x+y=5\\x-y=1\end{cases}$?",
             pasos=[r"Primera: $3+2=5$ \checkmark", r"Segunda: $3-2=1$ \checkmark"],
             resultado=r"\ro{sí}"),
        dict(enunciado=r"¿Es $(3,2)$ solución de $\begin{cases}2x-y=4\\x+y=6\end{cases}$?",
             pasos=[r"Primera: $2\cdot3-2=4$ \checkmark", r"Segunda: $3+2=5\neq6$."],
             resultado=r"\ro{no}: debe cumplir las dos"),
        dict(enunciado=r"Plantea un sistema: dos números suman $20$ y su diferencia es $6$.",
             pasos=[r"Sean $x$ e $y$ los números, con $x>y$."],
             resultado=r"$\ro{\begin{cases}x+y=20\\x-y=6\end{cases}}$"),
    ],
    error_frecuente=r"Dar por buena una solución que cumple solo una de las ecuaciones.",
    consejo=r"La verificación también sirve al final de cualquier método de resolución.",
)

B["1M-ALG-SIST-02"] = dict(
    objetivo="Clasificar sistemas según su número de soluciones.",
    explicacion=[
        r"Como cada ecuación es una recta, hay tres posibilidades. Si las rectas se cortan en un punto, el sistema es "
        r"\textbf{compatible determinado} (una solución). Si son la misma recta, es \textbf{compatible indeterminado} "
        r"(infinitas soluciones). Si son paralelas distintas, es \textbf{incompatible} (sin solución).",
        r"Se puede saber sin resolver, comparando las razones entre coeficientes. Si $\dfrac{a_1}{a_2}\neq\dfrac{b_1}{b_2}$, "
        r"las pendientes son distintas y hay una solución.",
        r"Si $\dfrac{a_1}{a_2}=\dfrac{b_1}{b_2}$, las rectas son paralelas o coinciden: si además la razón de los términos "
        r"libres $\dfrac{c_1}{c_2}$ es igual, coinciden (infinitas); si es distinta, son paralelas (ninguna).",
    ],
    definiciones=[dict(titulo="Criterio", contenido=r"\dfrac{a_1}{a_2}\ne\dfrac{b_1}{b_2}\ \text{(única)};\quad \dfrac{a_1}{a_2}=\dfrac{b_1}{b_2}=\dfrac{c_1}{c_2}\ \text{(infinitas)};\quad \dfrac{a_1}{a_2}=\dfrac{b_1}{b_2}\ne\dfrac{c_1}{c_2}\ \text{(ninguna)}")],
    pasos=[
        r"Calcula $\dfrac{a_1}{a_2}$ y $\dfrac{b_1}{b_2}$.",
        r"Si son distintas, hay una solución.",
        r"Si son iguales, compara con $\dfrac{c_1}{c_2}$.",
    ],
    ejemplos=[
        dict(enunciado=r"Clasifica $\begin{cases}2x+y=5\\x-y=1\end{cases}$.",
             pasos=[r"$\dfrac21=2$ y $\dfrac{1}{-1}=-1$: distintas."],
             resultado=r"\ro{compatible determinado}"),
        dict(enunciado=r"Clasifica $\begin{cases}2x+4y=6\\x+2y=3\end{cases}$.",
             pasos=[r"$\dfrac21=\dfrac42=\dfrac63=2$.", r"La primera ecuación es el doble de la segunda: es la misma recta."],
             resultado=r"\ro{compatible indeterminado}"),
        dict(enunciado=r"Clasifica $\begin{cases}2x-y=4\\4x-2y=10\end{cases}$.",
             pasos=[r"$\dfrac24=\dfrac{-1}{-2}=\dfrac12$, pero $\dfrac{4}{10}\neq\dfrac12$.", r"Misma pendiente, distinta posición."],
             resultado=r"\ro{incompatible}"),
    ],
    error_frecuente=r"Concluir «infinitas soluciones» solo porque las dos primeras razones son iguales: falta comparar los términos libres.",
    consejo=r"Si una ecuación es múltiplo exacto de la otra, son la misma recta.",
)

B["1M-ALG-SIST-03"] = dict(
    objetivo="Determinar el valor de un parámetro según el tipo de solución del sistema.",
    explicacion=[
        r"Cuando un coeficiente depende de un \textbf{parámetro} $k$, el tipo de sistema cambia según el valor de $k$.",
        r"Primero se iguala $\dfrac{a_1}{a_2}=\dfrac{b_1}{b_2}$ y se despeja $k$: ese es el único valor para el que las rectas "
        r"son paralelas o coincidentes. Luego se compara con $\dfrac{c_1}{c_2}$ para decidir cuál de los dos casos ocurre.",
        r"Para todos los demás valores de $k$, el sistema tiene solución única.",
    ],
    definiciones=[dict(titulo="Criterio con parámetro", contenido=r"\dfrac{a_1}{a_2}\ne\dfrac{b_1}{b_2}:\ \text{única}\qquad\dfrac{a_1}{a_2}=\dfrac{b_1}{b_2}\ne\dfrac{c_1}{c_2}:\ \text{ninguna}\qquad\dfrac{a_1}{a_2}=\dfrac{b_1}{b_2}=\dfrac{c_1}{c_2}:\ \text{infinitas}")],
    pasos=[
        r"Iguala las razones de los coeficientes de $x$ y de $y$, y despeja $k$.",
        r"Con ese $k$, compara con la razón de los términos libres.",
        r"Concluye para ese $k$ y para los demás valores.",
    ],
    ejemplos=[
        dict(enunciado=r"Analiza $\begin{cases}x+ky=4\\3x+6y=12\end{cases}$ según $k$.",
             pasos=[r"$\dfrac13=\dfrac k6\Rightarrow k=2$.", r"$\dfrac{4}{12}=\dfrac13$: también es igual."],
             resultado=r"infinitas soluciones si $\ro{k=2}$; única si $k\neq2$"),
        dict(enunciado=r"Analiza $\begin{cases}kx+2y=3\\6x+4y=5\end{cases}$ según $k$.",
             pasos=[r"$\dfrac k6=\dfrac24\Rightarrow k=3$.", r"$\dfrac35\neq\dfrac12$."],
             resultado=r"sin solución si $\ro{k=3}$; única si $k\neq3$"),
        dict(enunciado=r"¿Para qué valor de $k$ las rectas $y=kx+1$ e $y=4x-2$ no se cortan?",
             pasos=[r"Paralelas: igual pendiente, $k=4$.", r"Sus ordenadas al origen son distintas ($1\neq-2$)."],
             resultado=r"$k=\ro{4}$"),
    ],
    error_frecuente=r"Responder solo el valor de $k$ sin decir qué ocurre con los demás valores.",
    consejo=r"El valor especial de $k$ es único; para todos los otros hay una solución.",
)

B["1M-ALG-SIST-04"] = dict(
    objetivo="Resolver sistemas por el método de sustitución.",
    explicacion=[
        r"En el método de \textbf{sustitución} se despeja una incógnita en una de las ecuaciones y se reemplaza esa expresión "
        r"en la otra ecuación. Así se obtiene una ecuación con una sola incógnita, que se resuelve.",
        r"Con ese valor se calcula la otra incógnita usando la expresión despejada.",
        r"Es conveniente cuando alguna incógnita ya está despejada o tiene coeficiente $1$ o $-1$.",
    ],
    pasos=[
        r"Despeja una incógnita en una ecuación.",
        r"Reemplázala en la otra y resuelve.",
        r"Calcula la otra incógnita y verifica en ambas ecuaciones.",
    ],
    ejemplos=[
        dict(enunciado=r"Resuelve $\begin{cases}x+y=5\\x-y=1\end{cases}$ por sustitución.",
             pasos=[r"De la segunda: $x=y+1$.", r"$(y+1)+y=5\Rightarrow2y=4\Rightarrow y=2$.", r"$x=2+1=3$."],
             resultado=r"$\ro{(3,2)}$"),
        dict(enunciado=r"Resuelve $\begin{cases}y=2x-1\\3x+y=9\end{cases}$.",
             pasos=[r"$y$ ya está despejada: $3x+(2x-1)=9$.", r"$5x=10\Rightarrow x=2$.", r"$y=2\cdot2-1=3$."],
             resultado=r"$\ro{(2,3)}$"),
        dict(enunciado=r"Resuelve $\begin{cases}2x+3y=12\\x-2y=-1\end{cases}$.",
             pasos=[r"De la segunda: $x=2y-1$.", r"$2(2y-1)+3y=12\Rightarrow7y=14\Rightarrow y=2$.", r"$x=3$."],
             resultado=r"$\ro{(3,2)}$"),
    ],
    error_frecuente=r"Reemplazar la expresión despejada en la misma ecuación de la que se despejó: se obtiene $0=0$.",
    consejo=r"Usa paréntesis al reemplazar: $2(2y-1)$, no $2\cdot2y-1$.",
)

B["1M-ALG-SIST-05"] = dict(
    objetivo="Resolver sistemas por el método de igualación.",
    explicacion=[
        r"En el método de \textbf{igualación} se despeja la \textbf{misma} incógnita en ambas ecuaciones. Como las dos "
        r"expresiones son iguales a la misma incógnita, son iguales entre sí: se igualan y se resuelve la ecuación resultante.",
        r"Gráficamente, si se despeja $y$ en ambas, se están igualando las dos rectas para encontrar su punto común.",
    ],
    definiciones=[dict(titulo="Idea", contenido=r"y=f(x)\ \ \text{e}\ \ y=g(x)\ \Rightarrow\ f(x)=g(x)")],
    pasos=[
        r"Despeja la misma incógnita en las dos ecuaciones.",
        r"Iguala las expresiones y resuelve.",
        r"Reemplaza para obtener la otra incógnita y verifica.",
    ],
    ejemplos=[
        dict(enunciado=r"Resuelve $\begin{cases}x-2y=1\\x-y=4\end{cases}$ por igualación.",
             pasos=[r"$x=2y+1$ y $x=y+4$.", r"$2y+1=y+4\Rightarrow y=3$.", r"$x=3+4=7$."],
             resultado=r"$\ro{(7,3)}$"),
        dict(enunciado=r"Resuelve $\begin{cases}y=3x-2\\y=-x+6\end{cases}$.",
             pasos=[r"$3x-2=-x+6\Rightarrow4x=8\Rightarrow x=2$.", r"$y=3\cdot2-2=4$."],
             resultado=r"$\ro{(2,4)}$"),
        dict(enunciado=r"Una empresa A cobra $y=500x+2{.}000$ y otra B cobra $y=700x$. ¿Con cuántas unidades cobran lo mismo?",
             pasos=[r"$500x+2{.}000=700x\Rightarrow200x=2{.}000\Rightarrow x=10$.", r"Ambas cobran $7{.}000$."],
             resultado=r"con \ro{$10$ unidades}"),
    ],
    error_frecuente=r"Despejar incógnitas distintas en cada ecuación e igualarlas.",
    consejo=r"Es el método más cómodo cuando ambas ecuaciones ya tienen la misma incógnita despejada.",
)

B["1M-ALG-SIST-06"] = dict(
    objetivo="Resolver sistemas por el método de reducción.",
    explicacion=[
        r"En el método de \textbf{reducción} (o eliminación) se busca que una incógnita tenga coeficientes \textbf{opuestos} "
        r"en las dos ecuaciones. Al sumarlas, esa incógnita se elimina.",
        r"Si los coeficientes no son opuestos, se \textbf{amplifican} las ecuaciones (se multiplica cada una por un número) "
        r"usando el m.c.m. de los coeficientes de la incógnita a eliminar.",
        r"Al amplificar hay que multiplicar \textbf{todos} los términos de la ecuación, incluido el término libre.",
    ],
    pasos=[
        r"Elige la incógnita a eliminar y amplifica para que sus coeficientes sean opuestos.",
        r"Suma las ecuaciones y resuelve.",
        r"Reemplaza en una ecuación original y verifica.",
    ],
    ejemplos=[
        dict(enunciado=r"Resuelve $\begin{cases}x+y=10\\x-y=4\end{cases}$ por reducción.",
             pasos=[r"Los coeficientes de $y$ ya son opuestos: sumando, $2x=14\Rightarrow x=7$.", r"$7+y=10\Rightarrow y=3$."],
             resultado=r"$\ro{(7,3)}$"),
        dict(enunciado=r"Resuelve $\begin{cases}2x+3y=5\\3x-5y=-21\end{cases}$.",
             pasos=[r"Para eliminar $y$: primera por $5$ y segunda por $3$.", r"$10x+15y=25$ y $9x-15y=-63$.",
                    r"Sumando: $19x=-38\Rightarrow x=-2$.", r"$2(-2)+3y=5\Rightarrow y=3$."],
             resultado=r"$\ro{(-2,3)}$"),
        dict(enunciado=r"Resuelve $\begin{cases}4x+3y=18\\4x-y=2\end{cases}$.",
             pasos=[r"Restando la segunda a la primera: $4y=16\Rightarrow y=4$.", r"$4x-4=2\Rightarrow x=\dfrac32$."],
             resultado=r"$\ro{\left(\dfrac{3}{2},\,4\right)}$"),
    ],
    error_frecuente=r"Amplificar solo el lado izquierdo: el término libre también se multiplica.",
    consejo=r"Si los coeficientes son iguales (no opuestos), resta las ecuaciones en vez de sumarlas.",
)

B["1M-ALG-SIST-07"] = dict(
    objetivo="Resolver problemas de contexto mediante sistemas de ecuaciones.",
    explicacion=[
        r"Muchos problemas tienen dos cantidades desconocidas relacionadas por dos condiciones. Para resolverlos: "
        r"\textbf{1)} define las incógnitas con claridad; \textbf{2)} traduce cada condición a una ecuación; \textbf{3)} "
        r"resuelve con el método más conveniente; \textbf{4)} responde e interpreta en el contexto.",
        r"Comprueba siempre que la solución tenga sentido: cantidades de objetos o personas deben ser números naturales.",
    ],
    pasos=[
        r"Define las incógnitas.",
        r"Plantea dos ecuaciones.",
        r"Resuelve, verifica y responde con una oración.",
    ],
    ejemplos=[
        dict(enunciado=r"En una cafetería, $2$ cafés y $3$ pasteles cuestan $\$\,6{.}600$, y $3$ cafés y $2$ pasteles cuestan "
                       r"$\$\,6{.}900$. ¿Cuánto cuesta cada uno?",
             pasos=[r"$c$: café; $p$: pastel. $2c+3p=6{.}600$ y $3c+2p=6{.}900$.",
                    r"Sumando: $5c+5p=13{.}500\Rightarrow c+p=2{.}700$.", r"Restando (segunda menos primera): $c-p=300$.",
                    r"$2c=3{.}000\Rightarrow c=1{.}500$ y $p=1{.}200$."],
             resultado=r"café \ro{$\$\,1{.}500$} y pastel \ro{$\$\,1{.}200$}"),
        dict(enunciado=r"En un corral hay gallinas y conejos: en total $20$ cabezas y $56$ patas. ¿Cuántos hay de cada uno?",
             pasos=[r"$g+c=20$ y $2g+4c=56$.", r"Restando el doble de la primera: $2c=16\Rightarrow c=8$.", r"$g=12$."],
             resultado=r"\ro{$12$ gallinas} y \ro{$8$ conejos}"),
        dict(enunciado=r"La edad de un padre es el triple de la de su hijo, y en $12$ años será el doble. ¿Qué edades tienen?",
             pasos=[r"$p=3h$ y $p+12=2(h+12)$.", r"$3h+12=2h+24\Rightarrow h=12$.", r"$p=36$."],
             resultado=r"hijo \ro{$12$ años} y padre \ro{$36$ años}"),
    ],
    error_frecuente=r"No definir las incógnitas y terminar confundiendo cuál valor corresponde a cada cosa.",
    consejo=r"Escribe al inicio «$x$: …, $y$: …» con palabras.",
)
