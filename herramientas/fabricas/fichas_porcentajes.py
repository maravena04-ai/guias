"""Fichas ampliadas (v3) de la línea porcentajes: 7° porcentajes · 8° variaciones porcentuales · 4°M matemática financiera.
Cada ficha: 8 a 13 subtemas, 2 a 4 ejemplos resueltos y 8 a 10 ejercicios por subtema."""
from ficha import Ficha


def cuad(k):
    """Cuadrícula 10x10 con k cuadros pintados."""
    return (r"\tikz[scale=0.16,baseline=0.6ex]{\foreach \i in {0,...,9}\foreach \j in {0,...,9}{\pgfmathtruncatemacro\n{\j*10+\i}"
            rf"\ifnum\n<{k}\relax\filldraw[fill=mpazul!50,draw=gray] (\i,9-\j) rectangle +(1,1);\else\draw[gray] (\i,9-\j) rectangle +(1,1);\fi}}}}")


def barra_pct(p, etiqueta=""):
    """Barra de 100% con p% pintado (p múltiplo de 5)."""
    w = 8 * p / 100
    return (rf"\tikz[baseline=0.5ex]{{\draw[fill=mpazul!45] (0,0) rectangle ({w:.2f},0.4); \draw (0,0) rectangle (8,0.4);"
            rf"\foreach \x in {{0,0.8,...,8}} \draw[gray] (\x,0)--(\x,0.4); \node[right,font=\small] at (8.1,0.2) {{{etiqueta}}};}}")


CIRCULAR = (r"\begin{center}\begin{tikzpicture}[scale=1.1]\filldraw[fill=mpazul!40] (0,0)--(90:1) arc(90:-36:1)--cycle; \filldraw[fill=mprojo!35] (0,0)--(-36:1) arc(-36:-180:1)--cycle; \filldraw[fill=green!30] (0,0)--(180:1) arc(180:90:1)--cycle;"
            r"\node at (27:0.6) {\small $35\%$}; \node at (-108:0.6) {\small $40\%$}; \node at (135:0.6) {\small $25\%$};\end{tikzpicture}\end{center}")

REFERENCIA = r"""\begin{center}\begin{tikzpicture}[x=0.9cm]
\draw[fill=mpazul!8] (0,0) rectangle (10,0.5); \node at (5,0.25) {\small $100\%=C$};
\draw[fill=mpazul!25] (0,-0.7) rectangle (5,-0.2); \draw (5,-0.7) rectangle (10,-0.2); \node at (2.5,-0.45) {\small $50\%=\frac{C}{2}$};
\foreach \k in {0,...,3} \draw[fill=mpazul!40] (\k*2.5,-1.4) rectangle +(2.5,0.5); \node at (1.25,-1.15) {\small $25\%=\frac{C}{4}$};
\foreach \k in {0,...,9} \draw[fill=mpazul!55] (\k,-2.1) rectangle +(1,0.5); \node[font=\scriptsize,white] at (0.5,-1.85) {$10\%$};
\end{tikzpicture}\end{center}"""

AUMENTO = (r"\begin{center}\begin{tikzpicture}[scale=0.7]\draw[fill=mpazul!30] (0,0) rectangle (10,0.6); \node at (5,0.3) {\small $100\%$}; "
           r"\draw[fill=mprojo!35] (10,0) rectangle (12,0.6); \node at (11,0.3) {\small $20\%$}; \node[right] at (12.2,0.3) {\small $=120\%$ \ (factor $1{,}2$)};"
           r"\begin{scope}[yshift=-1cm]\draw[fill=mpazul!30] (0,0) rectangle (8.5,0.6); \node at (4.25,0.3) {\small $85\%$}; \draw[fill=mprojo!12] (8.5,0) rectangle (10,0.6); \node at (9.25,0.3) {\small $15\%$};"
           r"\node[right] at (10.2,0.3) {\small descuento: queda $85\%$ (factor $0{,}85$)};\end{scope}\end{tikzpicture}\end{center}")

TABLA_AHORRO = r"""\begin{center}\renewcommand{\arraystretch}{1.25}\begin{tabular}{|c|c|c|c|}\hline
Año & Capital al inicio & Interés ($5\%$) & Capital al final\\\hline
$1$ & $\$\,200{.}000$ & $\$\,10{.}000$ & $\$\,210{.}000$\\
$2$ & $\$\,210{.}000$ & $\$\,10{.}500$ & $\$\,220{.}500$\\
$3$ & $\$\,220{.}500$ & $\$\,11{.}025$ & $\$\,231{.}525$\\\hline
\end{tabular}\end{center}"""

GRAF_MATRICULA = r"""\begin{center}\begin{tikzpicture}[x=1.5cm,y=0.022cm]
\draw[->] (0.4,0)--(5.6,0); \draw[->] (0.4,0)--(0.4,180) node[above,font=\scriptsize]{estudiantes};
\foreach \a/\v [count=\k] in {2022/120,2023/150,2024/135,2025/162} {\draw[fill=mpazul!40] (\k-0.25,0) rectangle (\k+0.25,\v); \node[above,font=\scriptsize] at (\k,\v) {$\v$}; \node[below,font=\scriptsize] at (\k,0) {\a};}
\end{tikzpicture}\end{center}"""

SIMPLE_COMP = (r"\begin{center}\begin{tikzpicture}[scale=0.55]\draw[->] (0,0)--(10.5,0) node[right]{\small $t$}; \draw[->] (0,0)--(0,5.2) node[above]{\small $M$};"
               r"\draw[thick,mpazul] (0,1)--(10,3) node[right]{\small simple}; \draw[thick,mprojo,domain=0:10,smooth] plot (\x,{1.12^\x}) node[right]{\small compuesto};\end{tikzpicture}\end{center}")

LINEA_TIEMPO = r"""\begin{center}\begin{tikzpicture}[x=1.6cm]
\draw[->] (0,0)--(6.4,0) node[right,font=\small]{meses};
\foreach \k in {0,...,6} \draw (\k,0.08)--(\k,-0.08) node[below,font=\scriptsize]{$\k$};
\foreach \k in {1,...,6} \draw[->,mprojo,thick] (\k,0.15)--(\k,0.75);
\node[mprojo,font=\scriptsize,above] at (3.5,0.75) {depósitos o cuotas iguales al final de cada mes};
\draw[->,mpazul,thick] (0,-0.5)--(0,-1.1) node[below,font=\scriptsize]{valor presente $C$};
\draw[->,mpazul,thick] (6,-0.5)--(6,-1.1) node[below,font=\scriptsize]{valor futuro $M$};
\end{tikzpicture}\end{center}"""

# ======================================================================= 7° básico
f = Ficha(r"$7^\circ$ Básico", r"Porcentajes (\%)", "4",
          r"Mostrar que comprenden el concepto de porcentaje:\begin{itemize}\item representándolo de manera pictórica;\item calculando de varias maneras;\item aplicándolo a situaciones sencillas.\end{itemize}",
          r"$7^\circ$ básico",
          ["Representan porcentajes en cuadrículas de $100$, barras y gráficos circulares.",
           "Relacionan porcentajes con fracciones y decimales.",
           "Calculan el porcentaje de una cantidad de varias maneras (fracción, decimal, proporción y cálculo mental).",
           "Determinan qué porcentaje representa una parte y calculan el total.",
           "Interpretan porcentajes mayores que $100\\%$ y menores que $1\\%$, y comparan porcentajes.",
           "Resuelven problemas sencillos de aumentos, descuentos y situaciones cotidianas."],
          r"Un \textbf{porcentaje} es una razón con consecuente $100$: $p\%$ significa $p$ de cada $100$.\[p\%=\dfrac{p}{100}\]",
          cuad(35) + r"\ $=35\%=\dfrac{35}{100}=0{,}35$",
          oa_guia=r"Calcular y aplicar porcentajes de distintas maneras, relacionándolos con fracciones y decimales, en situaciones cotidianas.")
f.sub("Representación de porcentajes",
      r"Una cuadrícula de $10\times10$ tiene $100$ cuadrados: cada uno es el $1\%$. Una barra dividida en $10$ partes iguales tiene partes de $10\%$.",
      ejemplos=[cuad(42) + r"\ está pintado el \ro{$42\%$}.", barra_pct(30, r"$30\%$") + r" \ $3$ de $10$ partes: \ro{$30\%$}.",
                r"Si en una cuadrícula hay $13$ cuadros sin pintar, está pintado el $100\%-13\%=\ro{87\%}$."],
      instr="Escribir el porcentaje pintado (1 a 6) o dibujar en una cuadrícula (7 a 9).",
      ejercicios=[cuad(25), cuad(60), cuad(7), cuad(99), barra_pct(70), barra_pct(50), r"$18\%$", r"$75\%$", r"$4\%$"], cols=3)
f.sub("Porcentaje, fracción y decimal",
      r"Todo porcentaje se puede escribir como fracción (sobre $100$) y como decimal (dividiendo por $100$), y viceversa.",
      formula=r"25\%=\dfrac{25}{100}=\dfrac{1}{4}=0{,}25\qquad\dfrac{3}{5}=\dfrac{60}{100}=60\%",
      ejemplos=[r"$12\%=\dfrac{12}{100}=\ro{\dfrac{3}{25}}=\ro{0{,}12}$", r"$\dfrac{7}{20}=\dfrac{35}{100}=\ro{35\%}$", r"$0{,}045=\dfrac{4{,}5}{100}=\ro{4{,}5\%}$"],
      instr="Escribir como fracción irreductible y decimal (1 a 4) o como porcentaje (5 a 10).",
      ejercicios=[r"$40\%$", r"$5\%$", r"$64\%$", r"$8\%$", r"$\dfrac{3}{4}$", r"$\dfrac{1}{8}$", r"$\dfrac{9}{10}$", r"$0{,}07$", r"$0{,}9$", r"$0{,}375$"], cols=4)
f.sub("Porcentajes de referencia",
      r"Algunos porcentajes se calculan dividiendo: el $50\%$ es la mitad, el $25\%$ la cuarta parte, el $10\%$ la décima parte y el $1\%$ la centésima parte.",
      extra=REFERENCIA, formula=r"50\%=\dfrac12\qquad25\%=\dfrac14\qquad20\%=\dfrac15\qquad10\%=\dfrac{1}{10}\qquad1\%=\dfrac{1}{100}",
      ejemplos=[r"$50\%$ de $86=86:2=\ro{43}$", r"$25\%$ de $360=360:4=\ro{90}$", r"$1\%$ de $4{.}500=4{.}500:100=\ro{45}$"],
      instr="Calcular dividiendo.",
      ejercicios=[r"$50\%$ de $640$", r"$25\%$ de $84$", r"$10\%$ de $730$", r"$1\%$ de $9{.}000$", r"$20\%$ de $45$", r"$50\%$ de $3{.}250$", r"$25\%$ de $1{.}000$",
                  r"$10\%$ de $55$", r"$1\%$ de $250$", r"$20\%$ de $1{.}500$"], cols=3)
f.sub("Cálculo mental de porcentajes",
      r"Desde los porcentajes de referencia se obtienen otros: el $5\%$ es la mitad del $10\%$, el $30\%$ es el triple del $10\%$, el $75\%$ es $50\%+25\%$, el $15\%$ es $10\%+5\%$.",
      ejemplos=[r"$30\%$ de $240$: $10\%=24$, entonces $30\%=3\cdot24=\ro{72}$.", r"$15\%$ de $80$: $10\%=8$ y $5\%=4$, total $\ro{12}$.",
                r"$75\%$ de $120$: $50\%=60$ y $25\%=30$, total $\ro{90}$."],
      instr="Calcular mentalmente y explicar cómo.",
      ejercicios=[r"$5\%$ de $600$", r"$30\%$ de $90$", r"$15\%$ de $200$", r"$75\%$ de $48$", r"$40\%$ de $350$", r"$2\%$ de $1{.}500$", r"$90\%$ de $70$",
                  r"$35\%$ de $400$", r"$60\%$ de $25$", r"$11\%$ de $300$"], cols=3)
f.sub("Porcentaje de una cantidad",
      r"Se puede calcular multiplicando por la fracción o por el decimal. Los tres caminos dan el mismo resultado.",
      formula=r"p\%\text{ de }C=\dfrac{p}{100}\cdot C=0{,}0p\ldots\cdot C",
      ejemplos=[r"$30\%$ de $2{.}500$: \ $0{,}3\cdot2{.}500=\ro{750}$", r"$25\%$ de $80$: \ $\dfrac{1}{4}\cdot80=\ro{20}$", r"$12\%$ de $250$: \ $\dfrac{12}{100}\cdot250=\dfrac{3{.}000}{100}=\ro{30}$"],
      instr="Calcular.",
      ejercicios=[r"$10\%$ de $450$", r"$50\%$ de $3{.}400$", r"$20\%$ de $150$", r"$75\%$ de $120$", r"$5\%$ de $860$", r"$12\%$ de $250$", r"$8\%$ de $12{.}500$",
                  r"$35\%$ de $1{.}800$", r"$2{,}5\%$ de $400$", r"$64\%$ de $2{.}500$"], cols=3)
f.sub("Porcentajes y proporciones",
      r"Un porcentaje es una proporción entre la parte y el total: se puede resolver con una \textbf{tabla} o con la regla de tres.",
      formula=r"\dfrac{\text{parte}}{\text{total}}=\dfrac{p}{100}",
      ejemplos=[r"$18\%$ de $350$: \ $\dfrac{x}{350}=\dfrac{18}{100}\Rightarrow x=\dfrac{18\cdot350}{100}=\ro{63}$",
                r"\begin{tabular}{|c|c|c|c|}\hline $\%$ & $100$ & $10$ & $40$\\\hline cantidad & $65$ & $6{,}5$ & $\ro{26}$\\\hline\end{tabular} \ el $40\%$ de $65$ es $26$.",
                r"$\dfrac{27}{x}=\dfrac{45}{100}\Rightarrow x=\dfrac{27\cdot100}{45}=\ro{60}$: si el $45\%$ es $27$, el total es $60$."],
      instr="Resolver con una proporción o una tabla.",
      ejercicios=[r"$16\%$ de $75$", r"$45\%$ de $260$", r"$6\%$ de $350$", r"$85\%$ de $40$", r"$x$ es el $30\%$ de $95$", r"$22\%$ de $500$",
                  r"$24$ es el $40\%$ de $x$", r"$9$ es el $15\%$ de $x$"], cols=2)
f.sub("¿Qué porcentaje es?", r"Se divide la parte por el total y se multiplica por $100$. A veces conviene amplificar la fracción a denominador $100$.",
      formula=r"\%=\dfrac{\text{parte}}{\text{total}}\cdot100",
      ejemplos=[r"$15$ de $60$: \ $\dfrac{15}{60}\cdot100=\ro{25\%}$", r"$13$ de $20$: \ $\dfrac{13}{20}=\dfrac{65}{100}=\ro{65\%}$", r"$120$ de $80$: \ $\dfrac{120}{80}\cdot100=\ro{150\%}$"],
      instr="Calcular el porcentaje.",
      ejercicios=[r"$9$ de $36$", r"$45$ de $300$", r"$18$ de $24$", r"$3$ de $200$", r"$51$ de $85$", r"$630$ de $900$", r"$7$ de $28$", r"$2$ de $400$",
                  r"$27$ de $30$", r"$12$ de $50$"], cols=4)
f.sub("Cálculo del total", r"Si conocemos una parte y su porcentaje, el total se obtiene buscando primero el $1\%$ (o el $10\%$) y luego el $100\%$.",
      formula=r"\text{total}=\dfrac{\text{parte}}{p}\cdot100",
      ejemplos=[r"El $20\%$ es $13$: \ total $=\dfrac{13}{20}\cdot100=\ro{65}$", r"El $75\%$ es $600$: \ $25\%=200$, \ total $=4\cdot200=\ro{800}$",
                r"El $10\%$ es $35$: \ total $=10\cdot35=\ro{350}$"],
      instr="Encontrar el total.",
      ejercicios=[r"$10\%$ es $35$", r"$25\%$ es $18$", r"$40\%$ es $26$", r"$5\%$ es $4$", r"$60\%$ es $150$", r"$80\%$ es $72$", r"$50\%$ es $240$", r"$15\%$ es $9$",
                  r"$1\%$ es $7$", r"$120\%$ es $60$"], cols=3)
f.sub("Porcentajes mayores que $100\\%$ y menores que $1\\%$",
      r"Un porcentaje mayor que $100\%$ es más que el total (por ejemplo, el doble es $200\%$). Uno menor que $1\%$ es una parte muy pequeña.",
      ejemplos=[r"$150\%$ de $60=1{,}5\cdot60=\ro{90}$ \ (más que $60$)", r"$200\%$ de $35=2\cdot35=\ro{70}$", r"$0{,}5\%$ de $1{.}000=\dfrac{0{,}5}{100}\cdot1{.}000=\ro{5}$"],
      instr="Calcular.",
      ejercicios=[r"$120\%$ de $50$", r"$300\%$ de $14$", r"$250\%$ de $8$", r"$110\%$ de $900$", r"$0{,}1\%$ de $5{.}000$", r"$0{,}5\%$ de $600$", r"$0{,}2\%$ de $15{.}000$",
                  r"$175\%$ de $40$", r"$1{.}000\%$ de $3$", r"$0{,}25\%$ de $8{.}000$"], cols=3)
f.sub("Comparación de porcentajes",
      r"Para comparar se calculan las cantidades o se escriben todos los números en la misma forma (porcentaje, fracción o decimal).",
      ejemplos=[r"El $30\%$ de $50$ y el $50\%$ de $30$: ambos valen \ro{$15$}.", r"$\dfrac{2}{5}=40\%<\ro{45\%}$",
                r"Curso A: $18$ de $40$ ($45\%$); curso B: $15$ de $32$ ($\approx46{,}9\%$): mayor porcentaje en \ro{B}."],
      instr="Comparar con $<$, $>$ o $=$ (1 a 6) u ordenar de menor a mayor (7 y 8).",
      ejercicios=[r"$\dfrac{3}{4}\ \square\ 70\%$", r"$0{,}6\ \square\ 6\%$", r"$20\%$ de $90\ \square\ 25\%$ de $70$", r"$\dfrac{1}{3}\ \square\ 33\%$",
                  r"$10\%$ de $10\%\ \square\ 1\%$", r"$150\%\ \square\ 1{,}5$", r"$0{,}6;\ 55\%;\ \dfrac{5}{8};\ 0{,}58$", r"$\dfrac{1}{5};\ 0{,}25;\ 22\%;\ \dfrac{3}{20}$"], cols=2)
f.sub("Porcentajes en gráficos circulares", r"El círculo completo ($360^\circ$) representa el $100\%$; cada $1\%$ equivale a $3{,}6^\circ$.",
      extra=CIRCULAR, formula=r"\text{ángulo}=p\cdot3{,}6^\circ\qquad p=\dfrac{\text{ángulo}}{360^\circ}\cdot100",
      ejemplos=[r"$35\%$ corresponde a $35\cdot3{,}6=\ro{126^\circ}$.", r"Un sector de $90^\circ$ es $\dfrac{90}{360}=\ro{25\%}$.",
                r"De $200$ encuestados, $70$ eligen fútbol: $35\%$, es decir, $\ro{126^\circ}$."],
      instr="Calcular.",
      ejercicios=[r"Grados de $10\%$", r"Grados de $40\%$", r"Grados de $12{,}5\%$", r"Grados de $75\%$", r"\% de $72^\circ$", r"\% de $180^\circ$", r"\% de $54^\circ$",
                  r"\% de $36^\circ$", r"$30$ de $120$ personas: ¿grados?"], cols=3)
f.sub("Aumentos y descuentos sencillos",
      r"En un \textbf{descuento} se resta el porcentaje al precio; en un \textbf{aumento} se suma. También se puede calcular directo lo que queda.",
      ejemplos=[r"Polera de $\$\,12{.}000$ con $25\%$ de descuento: descuento $\$\,3{.}000$; se paga $\ro{\$\,9{.}000}$ (el $75\%$).",
                r"Un pasaje de $\$\,700$ sube $10\%$: aumento $\$\,70$; nuevo precio $\ro{\$\,770}$.",
                r"Una oferta de ``$2\times1$'' equivale a un $\ro{50\%}$ de descuento por unidad."],
      instr="Calcular el precio final.",
      ejercicios=[r"$\$\,8{.}000$ con $10\%$ de descuento", r"$\$\,15{.}000$ con $20\%$ de descuento", r"$\$\,4{.}500$ con $50\%$ de descuento", r"$\$\,36{.}000$ con $25\%$ de descuento",
                  r"$\$\,2{.}000$ con alza de $5\%$", r"$\$\,60{.}000$ con alza de $15\%$", r"$\$\,990$ con alza de $10\%$", r"$\$\,24{.}990$ con $30\%$ de descuento"], cols=2)
f.problemas(r"De $\$\,48{.}000$ de mesada, Sofía ahorra el $15\%$ y gasta el $40\%$ en transporte. ¿Cuánto le queda para otros gastos?",
            [r"Se pide el dinero restante.", r"Datos: $\$\,48{.}000$; ahorra $15\%$; transporte $40\%$.", r"Usa $15\%+40\%=55\%$; le queda el $45\%$: $0{,}45\cdot48{.}000=21{.}600$.",
             r"Ahorro $7{.}200$ + transporte $19{.}200$ + resto $21{.}600=48{.}000$ \checkmark. Le quedan \ro{$\$\,21{.}600$}."],
            [r"Un curso de $36$ estudiantes tiene un $25\%$ que usa lentes. ¿Cuántos son?", r"Tomás acertó $48$ de $60$ preguntas. ¿Qué porcentaje acertó?",
             r"El $30\%$ de los estudiantes de un colegio son $270$. ¿Cuántos estudiantes hay?", r"Un celular de $64$ GB tiene $48$ GB usados. ¿Qué porcentaje queda libre?",
             r"En una encuesta a $200$ personas, $70$ prefieren fútbol. ¿Cuántos grados tendría ese sector?",
             r"Un estanque de $2{.}500$ L está al $64\%$. ¿Cuántos litros faltan para llenarlo?",
             r"En Temuco llovió $1{.}100$ mm en un año y el $40\%$ cayó en invierno. ¿Cuántos mm llovieron fuera del invierno?",
             r"\desafio El $20\%$ de un número es $15$ más que su $10\%$. ¿Cuál es?"])
f.guardar("ficha_7b_porcentajes")

# ======================================================================= 8° básico
f = Ficha(r"$8^\circ$ Básico", "Variaciones porcentuales", "5",
          r"Resolver problemas que involucran variaciones porcentuales en contextos diversos, usando representaciones pictóricas y registrando el proceso de manera simbólica; por ejemplo: el interés anual del ahorro.",
          r"$8^\circ$ básico",
          ["Representan aumentos y disminuciones porcentuales con barras y los registran con el factor de variación.",
           "Calculan valores finales e iniciales a partir de una variación porcentual.",
           "Determinan la variación porcentual entre dos valores, también desde tablas y gráficos.",
           "Calculan precios con y sin IVA y analizan variaciones sucesivas.",
           "Calculan el interés simple y el interés anual de un ahorro año a año.",
           "Resuelven problemas en contextos diversos registrando el proceso de manera simbólica."],
          r"Una \textbf{variación porcentual} indica cuánto aumenta o disminuye una cantidad respecto de su valor inicial, expresado en porcentaje.",
          r"Un precio de $\$\,10{.}000$ que sube a $\$\,12{.}000$ tuvo una variación de $+20\%$.",
          oa_guia=r"Resolver problemas de aumentos, descuentos, IVA e interés del ahorro usando representaciones pictóricas y el factor de variación porcentual.")
f.sub("El porcentaje como factor",
      r"Calcular el $p\%$ de una cantidad es multiplicarla por el decimal $\dfrac{p}{100}$. Ese decimal es el \textbf{factor} del porcentaje.",
      formula=r"p\%\text{ de }C=\dfrac{p}{100}\cdot C",
      ejemplos=[r"$8\%$ de $\$\,35{.}000$: \ $0{,}08\cdot35{.}000=\ro{\$\,2{.}800}$", r"$112\%$ de $500$: \ $1{,}12\cdot500=\ro{560}$", r"$0{,}5\%$ de $\$\,200{.}000$: \ $0{,}005\cdot200{.}000=\ro{\$\,1{.}000}$"],
      instr="Escribir el factor y calcular.",
      ejercicios=[r"$6\%$ de $4{.}500$", r"$19\%$ de $30{.}000$", r"$35\%$ de $640$", r"$120\%$ de $85$", r"$2{,}5\%$ de $80{.}000$", r"$105\%$ de $2{.}000$",
                  r"$0{,}8\%$ de $50{.}000$", r"$90\%$ de $1{.}250$", r"$4{,}5\%$ de $600{.}000$", r"$250\%$ de $16$"], cols=3)
f.sub("Aumentos porcentuales",
      r"Si una cantidad aumenta en $p\%$, el valor final es el $(100+p)\%$ del inicial: se multiplica por el \textbf{factor de aumento} $1+\dfrac{p}{100}$.",
      extra=AUMENTO, formula=r"V_f=V_i\cdot\left(1+\dfrac{p}{100}\right)",
      ejemplos=[r"$\$\,4{.}500$ con alza de $20\%$: \ $4{.}500\cdot1{,}2=\ro{\$\,5{.}400}$", r"Sueldo de $\$\,650{.}000$ con reajuste de $4{,}5\%$: \ $650{.}000\cdot1{,}045=\ro{\$\,679{.}250}$",
                r"Una población de $12{.}000$ habitantes crece $3\%$: \ $12{.}000\cdot1{,}03=\ro{12{.}360}$"],
      instr="Calcular el valor final.",
      ejercicios=[r"$\$\,12{.}000$, $+10\%$", r"$\$\,25{.}000$, $+8\%$", r"$\$\,3{.}600$, $+25\%$", r"$\$\,7{.}200$, $+35\%$", r"$480$ estudiantes, $+5\%$", r"$\$\,1{.}500$, $+100\%$",
                  r"$\$\,820{.}000$, $+6\%$", r"$64$ kg, $+12{,}5\%$", r"$\$\,990$, $+20\%$"], cols=3)
f.sub("Disminuciones porcentuales",
      r"Si una cantidad disminuye en $p\%$, queda el $(100-p)\%$: se multiplica por el \textbf{factor de disminución} $1-\dfrac{p}{100}$.",
      formula=r"V_f=V_i\cdot\left(1-\dfrac{p}{100}\right)",
      ejemplos=[r"$\$\,80{.}000$ con $15\%$ de descuento: \ $80{.}000\cdot0{,}85=\ro{\$\,68{.}000}$", r"Un estanque de $2{.}000$ L pierde el $35\%$: quedan $2{.}000\cdot0{,}65=\ro{1{.}300}$ L.",
                r"Un descuento del $100\%$ deja el precio en $\ro{\$\,0}$."],
      instr="Calcular el valor final.",
      ejercicios=[r"$\$\,12{.}000$, $-10\%$", r"$\$\,25{.}000$, $-40\%$", r"$\$\,19{.}990$, $-30\%$", r"$\$\,150{.}000$, $-12\%$", r"$900$ L, $-25\%$", r"$\$\,45{.}000$, $-5\%$",
                  r"$\$\,1{.}200{.}000$, $-18\%$", r"$75$ kg, $-8\%$", r"$\$\,3{.}490$, $-50\%$", r"$360$ personas, $-2{,}5\%$"], cols=3)
f.sub("Del factor al porcentaje",
      r"Si se conoce el factor de variación, se puede saber el porcentaje: si es mayor que $1$ hay aumento; si es menor que $1$, disminución.",
      formula=r"k>1:\ \text{aumento de }(k-1)\cdot100\%\qquad k<1:\ \text{disminución de }(1-k)\cdot100\%",
      ejemplos=[r"Factor $1{,}07$: \ \ro{aumento de $7\%$}.", r"Factor $0{,}82$: \ \ro{disminución de $18\%$}.", r"Factor $2$: \ \ro{aumento de $100\%$} (se duplica)."],
      instr="Indicar la variación porcentual que representa cada factor (1 a 8) o escribir el factor (9 y 10).",
      ejercicios=[r"$1{,}15$", r"$0{,}9$", r"$1{,}025$", r"$0{,}6$", r"$1{,}19$", r"$0{,}995$", r"$3$", r"$0{,}5$", r"Alza de $12\%$", r"Rebaja de $3\%$"], cols=4)
f.sub("Variación porcentual entre dos valores", r"Se compara la diferencia con el valor \textbf{inicial}. El signo indica si fue aumento ($+$) o disminución ($-$).",
      formula=r"\text{Variación}=\dfrac{V_f-V_i}{V_i}\cdot100\%",
      ejemplos=[r"De $500$ a $600$: \ $\dfrac{100}{500}\cdot100=\ro{+20\%}$", r"De $800$ a $600$: \ $\dfrac{-200}{800}\cdot100=\ro{-25\%}$",
                r"De $600$ a $800$: \ $\dfrac{200}{600}\cdot100\approx\ro{+33{,}3\%}$ (no es $+25\%$: cambia el valor inicial)."],
      instr="Calcular la variación porcentual.",
      ejercicios=[r"De $1{.}200$ a $1{.}500$", r"De $2{.}500$ a $2{.}000$", r"De $40$ a $50$", r"De $320$ a $240$", r"De $19$ a $38$", r"De $90$ a $99$",
                  r"De $\$\,800$ a $\$\,880$", r"De $250$ a $50$", r"De $64$ a $80$", r"De $1{.}000$ a $1{.}035$"], cols=3)
f.sub("Cálculo del valor inicial",
      r"Si se conoce el valor final y la variación, el valor inicial se obtiene \textbf{dividiendo} por el factor (no restando el porcentaje al final).",
      formula=r"V_i=\dfrac{V_f}{1\pm\dfrac{p}{100}}",
      ejemplos=[r"Tras un alza de $25\%$ cuesta $\$\,5{.}000$: \ $V_i=5{.}000:1{,}25=\ro{\$\,4{.}000}$", r"Con $20\%$ de descuento pagué $\$\,9{.}600$: \ $V_i=9{.}600:0{,}8=\ro{\$\,12{.}000}$",
                r"Restar el $25\%$ a $5{.}000$ da $3{.}750$, que \ro{no} es el precio inicial: $3{.}750\cdot1{,}25\neq5{.}000$."],
      instr="Calcular el valor inicial.",
      ejercicios=[r"Final $\$\,2{.}200$, alza $10\%$", r"Final $\$\,6{.}300$, alza $5\%$", r"Final $\$\,7{.}500$, rebaja $25\%$", r"Final $\$\,34{.}000$, rebaja $15\%$",
                  r"Final $520$, alza $4\%$", r"Final $\$\,18{.}000$, rebaja $40\%$", r"Final $\$\,1{.}080$, alza $8\%$", r"Final $\$\,49{.}500$, rebaja $10\%$"], cols=2)
f.sub("IVA", r"El Impuesto al Valor Agregado en Chile es de $19\%$ sobre el \textbf{precio neto}. Es un aumento porcentual de factor $1{,}19$.",
      formula=r"\text{Total}=\text{Neto}\cdot1{,}19\qquad\text{Neto}=\dfrac{\text{Total}}{1{,}19}\qquad\text{IVA}=\text{Total}-\text{Neto}",
      ejemplos=[r"Neto $\$\,25{.}000$: total $25{.}000\cdot1{,}19=\ro{\$\,29{.}750}$", r"Total $\$\,59{.}500$: neto $59{.}500:1{,}19=\ro{\$\,50{.}000}$, IVA $\ro{\$\,9{.}500}$",
                r"El IVA es el $19\%$ del \textbf{neto}, que equivale a $\approx16\%$ del total: $9{.}500:59{.}500\approx\ro{0{,}16}$."],
      instr="Calcular.",
      ejercicios=[r"Total si neto $\$\,10{.}000$", r"Total si neto $\$\,4{.}200$", r"IVA si neto $\$\,80{.}000$", r"Neto si total $\$\,11{.}900$", r"Neto si total $\$\,476{.}000$",
                  r"IVA si total $\$\,238{.}000$", r"Total si neto $\$\,1{.}500$", r"Neto si total $\$\,5{.}950$"], cols=2)
f.sub("Variaciones sucesivas", r"Cuando hay dos o más variaciones, se \textbf{multiplican los factores}; no se suman los porcentajes.",
      formula=r"V_f=V_i\cdot\left(1\pm\dfrac{p_1}{100}\right)\cdot\left(1\pm\dfrac{p_2}{100}\right)",
      ejemplos=[r"Sube $10\%$ y baja $10\%$: \ $1{,}1\cdot0{,}9=0{,}99$, \ \ro{baja $1\%$}.", r"Descuentos de $25\%$ y $10\%$: \ $0{,}75\cdot0{,}9=0{,}675$: \ \ro{descuento total $32{,}5\%$}.",
                r"Dos alzas de $10\%$: \ $1{,}1\cdot1{,}1=1{,}21$: \ \ro{alza total $21\%$} (no $20\%$)."],
      instr="Calcular el factor total y la variación total.",
      ejercicios=[r"$+20\%$ y $-20\%$", r"$+10\%$ y $+10\%$", r"$-15\%$ y $-15\%$", r"$+50\%$ y $-50\%$", r"$-20\%$ y $+25\%$", r"$+5\%$, $+5\%$ y $+5\%$",
                  r"$-30\%$ y $-10\%$", r"$+19\%$ (IVA) y $-10\%$", r"$+100\%$ y $-50\%$", r"$-40\%$ y $-50\%$"], cols=2)
f.sub("Interés simple", r"En el \textbf{interés simple} el interés se calcula siempre sobre el capital inicial, por lo que es igual cada año.",
      formula=r"I=C\cdot\dfrac{r}{100}\cdot t\qquad\qquad M=C+I",
      ejemplos=[r"$\$\,500{.}000$ al $4\%$ anual por $3$ años: \ $I=500{.}000\cdot0{,}04\cdot3=\ro{\$\,60{.}000}$; monto $\ro{\$\,560{.}000}$.",
                r"Un préstamo de $\$\,200{.}000$ al $2\%$ mensual simple por $6$ meses: $I=200{.}000\cdot0{,}02\cdot6=\ro{\$\,24{.}000}$.",
                r"¿Qué tasa anual simple da $\$\,30{.}000$ de interés a $\$\,250{.}000$ en $2$ años? \ $r=\dfrac{30{.}000}{250{.}000\cdot2}=\ro{6\%}$."],
      instr="Calcular el interés y el monto (1 a 6) o el dato que falta (7 y 8).",
      ejercicios=[r"$\$\,200{.}000$, $5\%$, $1$ año", r"$\$\,1{.}000{.}000$, $6\%$, $2$ años", r"$\$\,150{.}000$, $10\%$, $4$ años", r"$\$\,80{.}000$, $3\%$, $5$ años",
                  r"$\$\,450{.}000$, $1\%$ mensual, $8$ meses", r"$\$\,2{.}400{.}000$, $4{,}5\%$, $3$ años", r"Tasa si $\$\,400{.}000$ ganan $\$\,48{.}000$ en $3$ años",
                  r"Años si $\$\,100{.}000$ al $5\%$ ganan $\$\,25{.}000$"], cols=2)
f.sub("Interés anual del ahorro",
      r"En una cuenta de ahorro, el interés de cada año se \textbf{suma} al capital y el año siguiente se gana interés sobre el total. Cada año se multiplica por el mismo factor.",
      extra=TABLA_AHORRO, formula=r"M=C\cdot\left(1+\dfrac{r}{100}\right)^{t}",
      ejemplos=[r"$\$\,200{.}000$ al $5\%$ anual: después de $3$ años $200{.}000\cdot1{,}05^3=\ro{\$\,231{.}525}$ (con interés simple serían $\$\,230{.}000$).",
                r"$\$\,100{.}000$ al $10\%$ anual: $100{.}000\to110{.}000\to121{.}000$; en $2$ años gana $\ro{\$\,21{.}000}$.",
                r"Al $2\%$ anual, $\$\,500{.}000$ en $2$ años: $500{.}000\cdot1{,}02^2=\ro{\$\,520{.}200}$."],
      instr="Completar la tabla año a año o calcular el monto.",
      ejercicios=[r"$\$\,100{.}000$, $10\%$, $3$ años", r"$\$\,300{.}000$, $5\%$, $2$ años", r"$\$\,50{.}000$, $20\%$, $2$ años", r"$\$\,1{.}000{.}000$, $3\%$, $2$ años",
                  r"$\$\,400{.}000$, $4\%$, $3$ años", r"$\$\,80{.}000$, $50\%$, $3$ años", r"Diferencia con interés simple: $\$\,100{.}000$, $10\%$, $3$ años", r"$\$\,250{.}000$, $2\%$, $2$ años"], cols=2)
f.sub("Variaciones en tablas y gráficos",
      r"En tablas y gráficos se calcula la variación de un período al siguiente siempre respecto del valor \textbf{anterior}.",
      extra=GRAF_MATRICULA,
      ejemplos=[r"De $2022$ a $2023$: $\dfrac{150-120}{120}=\ro{+25\%}$.", r"De $2023$ a $2024$: $\dfrac{135-150}{150}=\ro{-10\%}$.",
                r"De $2024$ a $2025$: $\dfrac{162-135}{135}=\ro{+20\%}$; de $2022$ a $2025$: $\dfrac{162-120}{120}=\ro{+35\%}$."],
      instr="Usar el gráfico de matrícula o los datos dados.",
      ejercicios=[r"¿En qué año la matrícula fue máxima?", r"Variación de $2022$ a $2024$", r"Si en $2026$ sube $10\%$, ¿cuántos estudiantes habrá?", r"Variación de $2025$ a $2023$",
                  r"Un pan subió de $\$\,1{.}600$ a $\$\,1{.}800$ el kilo: variación", r"La bencina bajó de $\$\,1{.}300$ a $\$\,1{.}235$ el litro: variación",
                  r"Ventas: $40$, $50$, $45$ (miles). Variaciones sucesivas", r"¿Es lo mismo $+25\%$ y luego $-10\%$ que $+15\%$?"], cols=2)
f.problemas(r"Una polera de $\$\,15{.}990$ tiene $20\%$ de descuento y además se paga con un cupón de $10\%$ adicional. ¿Cuánto se paga?",
            [r"Se pide el precio final.", r"Datos: $\$\,15{.}990$; descuentos sucesivos $20\%$ y $10\%$.", r"$15{.}990\cdot0{,}8\cdot0{,}9=11{.}512{,}8\approx11{.}513$.",
             r"Descuento total $28\%$: $15{.}990\cdot0{,}72=11{.}512{,}8$ \checkmark. Se pagan \ro{$\$\,11{.}513$}."],
            [r"El sueldo de Ana era $\$\,650{.}000$ y subió $4{,}5\%$. ¿Nuevo sueldo?", r"Un pasaje subió de $\$\,800$ a $\$\,880$. ¿En qué porcentaje?",
             r"Un notebook cuesta $\$\,476{.}000$ con IVA. ¿Precio neto?", r"Se depositan $\$\,250{.}000$ al $3\%$ anual simple. ¿Monto a los $4$ años?",
             r"Un precio baja $20\%$. ¿Cuánto debe subir para recuperar su valor?", r"Tras dos alzas iguales un precio aumentó $44\%$. ¿De cuánto fue cada alza?",
             r"Martina ahorra $\$\,300{.}000$ al $6\%$ anual y deja los intereses en la cuenta. ¿Cuánto tiene a los $2$ años? Haz la tabla.",
             r"Una tienda sube los precios $25\%$ y luego anuncia ``$20\%$ de descuento''. ¿Cambió el precio original? Explica."])
f.guardar("ficha_8b_variacion_porcentual")

# ======================================================================= 4° medio
f = Ficha(r"$4^\circ$ Medio", "Matemática financiera", "1",
          r"Fundamentar decisiones en el ámbito financiero y económico personal o comunitario, a partir de modelos que consideren porcentajes, tasas de interés e índices económicos.",
          r"$4^\circ$ medio",
          ["Usan factores de variación para modelar aumentos y disminuciones sucesivas.",
           "Calculan y comparan montos con interés simple y compuesto, con distintos períodos de capitalización.",
           "Determinan tasas equivalentes, valores presentes, tiempos y tasas usando logaritmos y raíces.",
           "Calculan el valor futuro de un ahorro periódico y la cuota de un crédito, con su costo total.",
           "Interpretan la inflación, el IPC, la UF y la rentabilidad real.",
           "Fundamentan decisiones financieras comparando alternativas."],
          r"La \textbf{matemática financiera} estudia cómo cambia el valor del dinero en el tiempo según tasas de interés e índices económicos.",
          r"$\$\,1{.}000{.}000$ al $5\%$ anual compuesto por $3$ años se convierten en $1{.}000{.}000\cdot1{,}05^3=\$\,1{.}157{.}625$.",
          oa_guia=r"Fundamentar decisiones financieras personales comparando modelos de interés simple y compuesto, ahorro, créditos e índices económicos.")
f.sub("Porcentajes y factores de variación",
      r"Toda variación porcentual se modela con un factor: $1+r$ si aumenta y $1-r$ si disminuye ($r$ en decimal). Las variaciones sucesivas multiplican sus factores.",
      formula=r"V_f=V_i\cdot(1+r_1)(1+r_2)\cdots(1+r_n)",
      ejemplos=[r"Un arriendo de $\$\,450{.}000$ sube $3{,}5\%$: $450{.}000\cdot1{,}035=\ro{\$\,465{.}750}$.", r"Alzas de $4\%$, $6\%$ y $3\%$: $1{,}04\cdot1{,}06\cdot1{,}03\approx1{,}1355$: \ro{$+13{,}55\%$}.",
                r"Para recuperar una baja de $20\%$ se necesita un alza de $\dfrac{1}{0{,}8}-1=\ro{25\%}$."],
      instr="Calcular.",
      ejercicios=[r"$\$\,820{.}000$ con alza de $5{,}2\%$", r"$\$\,1{.}350{.}000$ con baja de $12\%$", r"Factor total de $+8\%$ y $-8\%$", r"Variación total de $-10\%$, $-10\%$, $-10\%$",
                  r"Alza que compensa una baja de $40\%$", r"Valor inicial si tras $+15\%$ vale $\$\,92{.}000$", r"Variación de $\$\,38{.}500$ a $\$\,40{.}810$",
                  r"Factor de $3$ alzas de $2\%$"], cols=2)
f.sub("Interés simple",
      r"El interés se calcula siempre sobre el capital inicial: el monto crece de forma \textbf{lineal}.",
      formula=r"I=C\cdot r\cdot t\qquad M=C(1+r\cdot t)",
      ejemplos=[r"$\$\,800{.}000$ al $6\%$ anual simple, $3$ años: $M=800{.}000(1+0{,}18)=\ro{\$\,944{.}000}$.",
                r"$\$\,300{.}000$ al $1{,}5\%$ mensual simple, $8$ meses: $I=300{.}000\cdot0{,}015\cdot8=\ro{\$\,36{.}000}$.",
                r"¿En cuánto tiempo $\$\,500{.}000$ al $5\%$ anual simple ganan $\$\,100{.}000$? \ $t=\dfrac{100{.}000}{25{.}000}=\ro{4}$ años."],
      instr="Calcular el dato pedido.",
      ejercicios=[r"$M$: $\$\,200{.}000$, $4\%$, $5$ años", r"$I$: $\$\,1{.}500{.}000$, $0{,}8\%$ mensual, $10$ meses", r"$r$: $\$\,400{.}000$ ganan $\$\,60{.}000$ en $3$ años",
                  r"$t$: $\$\,250{.}000$ al $8\%$ ganan $\$\,50{.}000$", r"$C$: monto $\$\,575{.}000$ al $5\%$ en $3$ años", r"$M$: $\$\,90{.}000$, $12\%$, $6$ meses",
                  r"$I$: $\$\,3{.}000{.}000$, $2\%$, $7$ años", r"$r$: el capital se duplica en $20$ años"], cols=2)
f.sub("Interés compuesto",
      r"Los intereses de cada período se suman al capital y también generan intereses: el monto crece de forma \textbf{exponencial}.",
      formula=r"M=C(1+r)^{t}",
      ejemplos=[r"$\$\,400{.}000$ al $6\%$ anual compuesto, $3$ años: $400{.}000\cdot1{,}06^3=\ro{\$\,476{.}406}$.",
                r"$\$\,1{.}000{.}000$ al $10\%$, $2$ años: $1{.}000{.}000\cdot1{,}21=\ro{\$\,1{.}210{.}000}$.",
                r"Una deuda de $\$\,500{.}000$ al $3\%$ mensual compuesto, sin pagar $4$ meses: $500{.}000\cdot1{,}03^4\approx\ro{\$\,562{.}754}$."],
      instr="Calcular el monto.",
      ejercicios=[r"$\$\,500{.}000$, $8\%$, $2$ años", r"$\$\,2{.}000{.}000$, $3\%$, $5$ años", r"$\$\,750{.}000$, $6\%$, $4$ años", r"$\$\,300{.}000$, $10\%$, $3$ años",
                  r"$\$\,100{.}000$, $2\%$ mensual, $12$ meses", r"$\$\,5{.}000{.}000$, $4{,}5\%$, $10$ años", r"$\$\,60{.}000$, $50\%$ anual, $3$ años", r"$\$\,1{.}200{.}000$, $1\%$ mensual, $6$ meses"], cols=2)
f.sub("Interés simple y compuesto",
      r"En el \textbf{simple} el interés se calcula siempre sobre el capital inicial (crecimiento lineal). En el \textbf{compuesto} se calcula sobre el monto acumulado (crecimiento exponencial). Con más de un período, el compuesto siempre da más.",
      formula=r"M_s=C(1+r\cdot t)\qquad\qquad M_c=C(1+r)^t", extra=SIMPLE_COMP,
      ejemplos=[r"$\$\,1{.}000{.}000$, $5\%$, $3$ años: simple $\ro{\$\,1{.}150{.}000}$; compuesto $\ro{\$\,1{.}157{.}625}$.",
                r"$\$\,400{.}000$, $6\%$, $3$ años: simple $\$\,472{.}000$; compuesto $\$\,476{.}406$; diferencia $\ro{\$\,4{.}406}$.",
                r"En $1$ período ambos coinciden: $C(1+r)$."],
      instr="Calcular ambos montos y su diferencia.",
      ejercicios=[r"$\$\,500{.}000$, $8\%$, $2$ años", r"$\$\,2{.}000{.}000$, $3\%$, $5$ años", r"$\$\,750{.}000$, $6\%$, $4$ años", r"$\$\,300{.}000$, $10\%$, $3$ años",
                  r"$\$\,1{.}000{.}000$, $10\%$, $10$ años", r"$\$\,100{.}000$, $20\%$, $5$ años", r"¿Conviene $10\%$ simple o $9\%$ compuesto a $10$ años?", r"¿Conviene $10\%$ simple o $9\%$ compuesto a $3$ años?"], cols=2)
f.sub("Períodos de capitalización", r"Si la tasa anual $r$ se capitaliza $n$ veces al año, se usa la tasa del período $\dfrac{r}{n}$ durante $n\cdot t$ períodos.",
      formula=r"M=C\left(1+\dfrac{r}{n}\right)^{n\cdot t}",
      ejemplos=[r"$\$\,1{.}000{.}000$ al $12\%$ anual capitalizable mensualmente, $2$ años: \ $1{.}000{.}000\cdot1{,}01^{24}\approx\ro{\$\,1{.}269{.}735}$",
                r"$\$\,500{.}000$ al $6\%$ anual capitalizable semestralmente, $3$ años: $500{.}000\cdot1{,}03^{6}\approx\ro{\$\,597{.}026}$",
                r"$\$\,1{.}000{.}000$ al $8\%$ anual capitalizable trimestralmente, $1$ año: $1{.}000{.}000\cdot1{,}02^4\approx\ro{\$\,1{.}082{.}432}$"],
      instr="Calcular el monto.",
      ejercicios=[r"$\$\,500{.}000$, $6\%$ semestral, $3$ años", r"$\$\,2{.}000{.}000$, $4\%$ trimestral, $1$ año", r"$\$\,800{.}000$, $9\%$ anual, $5$ años",
                  r"$\$\,1{.}200{.}000$, $2{,}4\%$ mensual, $1$ año", r"$\$\,300{.}000$, $12\%$ trimestral, $2$ años", r"$\$\,1{.}000{.}000$, $6\%$ mensual, $1$ año",
                  r"$\$\,1{.}000{.}000$, $6\%$ diaria ($365$), $1$ año", r"Compara los dos anteriores con $6\%$ anual"], cols=2)
f.sub("Tasas equivalentes y tasa efectiva anual",
      r"Dos tasas son \textbf{equivalentes} si producen el mismo monto en el mismo tiempo. La \textbf{tasa efectiva anual} permite comparar ofertas con distintos períodos.",
      formula=r"1+r_{\text{anual}}=(1+i_{\text{mensual}})^{12}\qquad i_{\text{mensual}}=\sqrt[12]{1+r_{\text{anual}}}-1",
      ejemplos=[r"$1\%$ mensual equivale a $1{,}01^{12}-1\approx\ro{12{,}68\%}$ anual (no $12\%$).", r"$1{,}5\%$ mensual equivale a $1{,}015^{12}-1\approx\ro{19{,}56\%}$ anual.",
                r"$10\%$ anual equivale a $\sqrt[12]{1{,}1}-1\approx\ro{0{,}80\%}$ mensual."],
      instr="Calcular la tasa equivalente pedida.",
      ejercicios=[r"Anual de $2\%$ mensual", r"Anual de $0{,}5\%$ mensual", r"Anual de $3\%$ trimestral", r"Anual de $5\%$ semestral", r"Mensual de $12\%$ anual",
                  r"Mensual de $6\%$ anual", r"¿Rinde más $0{,}8\%$ mensual o $10\%$ anual?", r"¿Rinde más $4\%$ semestral u $8{,}1\%$ anual?"], cols=2)
f.sub("Tiempo y tasa con logaritmos", r"Para despejar el tiempo se aplican logaritmos; para la tasa, raíces.",
      formula=r"t=\dfrac{\log\left(\frac{M}{C}\right)}{\log(1+r)}\qquad r=\left(\dfrac{M}{C}\right)^{\frac{1}{t}}-1",
      ejemplos=[r"Duplicar al $6\%$: \ $t=\dfrac{\log2}{\log1{,}06}\approx\ro{11{,}9}$ años", r"Duplicar en $10$ años: \ $r=2^{\frac{1}{10}}-1\approx\ro{7{,}18\%}$",
                r"\textbf{Regla del 72}: el tiempo para duplicar es aproximadamente $\dfrac{72}{\text{tasa en }\%}$; al $6\%$, $\approx\ro{12}$ años."],
      instr="Resolver.",
      ejercicios=[r"Triplicar al $5\%$", r"Duplicar en $8$ años", r"Pasar de $\$\,1$ a $\$\,1{,}5$ millones al $4\%$", r"Regla del 72 al $9\%$", r"Cuadruplicar al $10\%$",
                  r"Tasa para pasar de $\$\,500{.}000$ a $\$\,800{.}000$ en $5$ años", r"Meses para duplicar al $2\%$ mensual", r"Compara la regla del 72 con el valor exacto al $3\%$"], cols=2)
f.sub("Valor presente",
      r"El \textbf{valor presente} es el capital que hoy, invertido a una tasa $r$, alcanza un monto $M$ en $t$ períodos. Permite comparar dineros recibidos en fechas distintas.",
      formula=r"C=\dfrac{M}{(1+r)^t}=M(1+r)^{-t}",
      ejemplos=[r"Para tener $\$\,1{.}000{.}000$ en $3$ años al $5\%$: $C=\dfrac{1{.}000{.}000}{1{,}05^3}\approx\ro{\$\,863{.}838}$.",
                r"$\$\,2{.}000{.}000$ en $4$ años al $6\%$ valen hoy $\approx\ro{\$\,1{.}584{.}187}$.",
                r"¿Qué conviene: $\$\,1{.}000{.}000$ hoy o $\$\,1{.}100{.}000$ en $2$ años, si la tasa es $6\%$? \ $1{.}100{.}000:1{,}06^2\approx978{.}996<1{.}000{.}000$: \ro{hoy}."],
      instr="Calcular el valor presente o decidir.",
      ejercicios=[r"$\$\,500{.}000$ en $2$ años al $4\%$", r"$\$\,3{.}000{.}000$ en $5$ años al $7\%$", r"$\$\,1{.}000{.}000$ en $12$ meses al $1\%$ mensual",
                  r"$\$\,10{.}000{.}000$ en $10$ años al $5\%$", r"¿$\$\,800{.}000$ hoy o $\$\,900{.}000$ en $3$ años al $5\%$?", r"¿$\$\,200{.}000$ hoy o $\$\,230{.}000$ en $2$ años al $8\%$?",
                  r"Depósito hoy para tener $\$\,5{.}000{.}000$ en $4$ años al $6\%$", r"Valor hoy de un premio de $\$\,50{.}000{.}000$ a pagar en $20$ años al $4\%$"], cols=2)
f.sub("Ahorro periódico",
      r"Si se deposita una cantidad fija $A$ al final de cada período a una tasa $i$, después de $n$ depósitos se acumula:",
      extra=LINEA_TIEMPO, formula=r"M=A\cdot\dfrac{(1+i)^n-1}{i}",
      ejemplos=[r"$\$\,50{.}000$ mensuales al $0{,}5\%$ mensual durante $12$ meses: $M=50{.}000\cdot\dfrac{1{,}005^{12}-1}{0{,}005}\approx\ro{\$\,616{.}778}$ (se depositaron $\$\,600{.}000$).",
                r"$\$\,100{.}000$ anuales al $4\%$ durante $5$ años: $M\approx\ro{\$\,541{.}632}$.",
                r"Para juntar $\$\,2{.}000{.}000$ en $24$ meses al $0{,}5\%$ mensual: $A=\dfrac{2{.}000{.}000\cdot0{,}005}{1{,}005^{24}-1}\approx\ro{\$\,78{.}641}$ al mes."],
      instr="Calcular el monto acumulado o el depósito necesario.",
      ejercicios=[r"$\$\,30{.}000$ mensuales, $0{,}4\%$, $24$ meses", r"$\$\,20{.}000$ mensuales, $1\%$, $12$ meses", r"$\$\,200{.}000$ anuales, $5\%$, $10$ años",
                  r"$\$\,10{.}000$ mensuales, $0{,}3\%$, $36$ meses", r"Depósito mensual para $\$\,1{.}000{.}000$ en $10$ meses al $1\%$", r"Depósito anual para $\$\,5{.}000{.}000$ en $5$ años al $6\%$",
                  r"Intereses ganados en el primer ejercicio", r"¿Qué conviene: ahorrar $\$\,600{.}000$ de una vez hoy o $\$\,50{.}000$ al mes por $12$ meses, al $0{,}5\%$?"], cols=2)
f.sub("Créditos en cuotas fijas", r"Un crédito de capital $C$ a una tasa $i$ por período, pagado en $n$ cuotas iguales, tiene cuota:",
      formula=r"\text{Cuota}=\dfrac{C\cdot i}{1-(1+i)^{-n}}\qquad\text{Costo total}=n\cdot\text{Cuota}\qquad\text{Intereses}=n\cdot\text{Cuota}-C",
      ejemplos=[r"$\$\,1{.}000{.}000$ al $2\%$ mensual en $12$ cuotas: cuota $\approx\ro{\$\,94{.}560}$; total $\approx\ro{\$\,1{.}134{.}715}$.",
                r"$\$\,3{.}000{.}000$ al $1{,}5\%$ mensual en $24$ cuotas: cuota $\approx\ro{\$\,149{.}772}$; intereses $\approx\ro{\$\,594{.}535}$.",
                r"$\$\,10{.}000{.}000$ al $0{,}9\%$ mensual en $48$ cuotas: cuota $\approx\ro{\$\,257{.}485}$."],
      instr="Calcular cuota, costo total e intereses.",
      ejercicios=[r"$\$\,3{.}000{.}000$, $1{,}5\%$, $24$ cuotas", r"$\$\,500{.}000$, $3\%$, $6$ cuotas", r"$\$\,5{.}000{.}000$, $1\%$, $36$ cuotas", r"$\$\,800{.}000$, $2{,}5\%$, $10$ cuotas",
                  r"$\$\,2{.}000{.}000$, $2\%$, $12$ cuotas", r"$\$\,2{.}000{.}000$, $2\%$, $24$ cuotas", r"Compara los dos anteriores: ¿qué cambia al duplicar el plazo?", r"$\$\,15{.}000{.}000$, $0{,}8\%$, $60$ cuotas"], cols=2)
f.sub("Costo total y comparación de créditos",
      r"Para comparar créditos no basta con la cuota: hay que comparar el \textbf{costo total} y la tasa efectiva anual. En Chile, la \textbf{CAE} (carga anual equivalente) resume en una tasa anual todos los costos del crédito, incluidos seguros y comisiones.",
      formula=r"\text{Costo total}=n\cdot\text{Cuota}+\text{gastos}\qquad\text{a menor CAE, crédito más barato}",
      ejemplos=[r"$\$\,1{.}000{.}000$ en $12$ cuotas de $\$\,95{.}000$ (total $\$\,1{.}140{.}000$) o $24$ de $\$\,52{.}000$ (total $\$\,1{.}248{.}000$): la primera tiene \ro{menor costo total}.",
                r"Crédito A con CAE $28\%$ y B con CAE $22\%$ por el mismo monto y plazo: conviene \ro{B}.",
                r"Un crédito con tasa $1{,}5\%$ mensual más un seguro de $\$\,3{.}000$ mensual tiene un costo efectivo \ro{mayor} que el que indica su tasa."],
      instr="Comparar y decidir, justificando con cálculos.",
      ejercicios=[r"$\$\,600{.}000$: $6$ cuotas de $\$\,108{.}000$ o $12$ de $\$\,57{.}000$", r"Televisor: $\$\,399{.}990$ contado o $10$ cuotas de $\$\,44{.}990$",
                  r"Costo total de $36$ cuotas de $\$\,172{.}000$ por un crédito de $\$\,5{.}000{.}000$", r"Intereses pagados en el ejercicio anterior",
                  r"CAE $19\%$ o tasa mensual $1{,}6\%$ sin gastos: ¿cuál es más cara?", r"¿Por qué una cuota más baja puede ser peor negocio?",
                  r"Crédito de $\$\,2{.}000{.}000$: $24$ cuotas de $\$\,105{.}740$ más seguro de $\$\,2{.}500$ mensual. Costo total", r"Calcula la tasa efectiva anual de $2\%$ mensual"], cols=1)
f.sub("Inflación, IPC y UF", r"La \textbf{inflación} es el alza sostenida de precios y se mide con el \textbf{IPC}. La \textbf{UF} es una unidad que se reajusta con la inflación, por eso mantiene su poder adquisitivo.",
      formula=r"\text{Rentabilidad real}=\dfrac{1+r_{\text{nominal}}}{1+\text{inflación}}-1",
      ejemplos=[r"Ahorro al $6\%$ con inflación $4\%$: \ $\dfrac{1{,}06}{1{,}04}-1\approx\ro{1{,}92\%}$ real.", r"$12$ UF con UF a $\$\,39{.}000$: \ $\ro{\$\,468{.}000}$",
                r"Un sueldo que sube $3\%$ con inflación de $5\%$ pierde poder adquisitivo: $\dfrac{1{,}03}{1{,}05}-1\approx\ro{-1{,}9\%}$."],
      instr="Calcular.",
      ejercicios=[r"Inflación acumulada: $4\%$, $6\%$ y $3\%$", r"Sueldo $+3\%$ con inflación $5\%$", r"$2{.}500$ UF a pesos (UF $\$\,39{.}000$)", r"$\$\,1{.}950{.}000$ a UF (UF $\$\,39{.}000$)",
                  r"Depósito al $7\%$ con inflación $3\%$: rentabilidad real", r"Precio de $\$\,20{.}000$ en $3$ años con inflación de $5\%$ anual",
                  r"Arriendo de $15$ UF si la UF sube de $\$\,38{.}000$ a $\$\,39{.}520$: variación en pesos", r"Tasa nominal necesaria para ganar $2\%$ real con inflación $4\%$"], cols=2)
f.sub("Índices económicos",
      r"Un \textbf{índice} compara un valor con un período base (que vale $100$). La variación del índice entre dos fechas es una variación porcentual.",
      formula=r"\text{Variación}=\dfrac{\text{Índice final}}{\text{Índice inicial}}-1\qquad\text{Valor real}=\dfrac{\text{Valor nominal}}{\text{Índice}}\cdot100",
      ejemplos=[r"Si el IPC pasó de $112{,}4$ a $117{,}5$, la inflación fue $\dfrac{117{,}5}{112{,}4}-1\approx\ro{4{,}54\%}$.",
                r"Un sueldo de $\$\,900{.}000$ con índice $120$ equivale a $\dfrac{900{.}000}{120}\cdot100=\ro{\$\,750{.}000}$ del año base.",
                r"Si el índice de precios de la vivienda subió de $100$ a $145$ en $5$ años, la variación total es $\ro{45\%}$ y la anual promedio $1{,}45^{\frac15}-1\approx\ro{7{,}7\%}$."],
      instr="Calcular e interpretar.",
      ejercicios=[r"IPC de $105$ a $109{,}2$: inflación", r"IPC de $120$ a $114$: variación", r"Sueldo $\$\,1{.}200{.}000$ con índice $125$: valor en pesos del año base",
                  r"Índice de $100$ a $130$ en $4$ años: variación anual promedio", r"Sueldo sube de $\$\,800{.}000$ a $\$\,880{.}000$ e IPC de $110$ a $118{,}8$: ¿ganó poder adquisitivo?",
                  r"Una canasta cuesta $\$\,50{.}000$ con índice $100$. ¿Cuánto cuesta con índice $112$?", r"Si el IPC sube $0{,}4\%$ cada mes, inflación anual",
                  r"Explica por qué los arriendos y créditos hipotecarios se pactan en UF"], cols=1)
f.problemas(r"Un televisor cuesta $\$\,400{.}000$ al contado o $12$ cuotas de $\$\,38{.}000$. ¿Qué conviene si tienes el dinero ahorrado al $0{,}5\%$ mensual?",
            [r"Se pide decidir entre contado y cuotas.", r"Datos: contado $\$\,400{.}000$; cuotas $12\times38{.}000=\$\,456{.}000$; ahorro al $0{,}5\%$ mensual.",
             r"El valor presente de las cuotas al $0{,}5\%$ es $38{.}000\cdot\dfrac{1-1{,}005^{-12}}{0{,}005}\approx441{.}519$, mayor que $400{.}000$.",
             r"Pagar en cuotas equivale hoy a pagar $\$\,441{.}519$ por algo que cuesta $\$\,400{.}000$. Conviene \ro{pagar al contado}."],
            [r"¿Conviene $10\%$ anual simple o $9\%$ anual compuesto a $10$ años?", r"Un crédito de $\$\,1{.}000{.}000$: ¿$12$ cuotas de $\$\,95{.}000$ o $24$ de $\$\,52{.}000$?",
             r"Banco X: $0{,}8\%$ mensual; Banco Y: $10\%$ anual. ¿Cuál rinde más en un año?", r"Un auto se deprecia $15\%$ anual. ¿En cuántos años vale menos de la mitad?",
             r"Con inflación de $5\%$ anual, ¿cuánto costará en $3$ años algo de $\$\,20{.}000$?",
             r"Una junta de vecinos quiere reunir $\$\,3{.}000{.}000$ en $18$ meses para una sede. ¿Cuánto deben depositar al mes al $0{,}6\%$ mensual?",
             r"Un estudiante evalúa estudiar con un crédito de $\$\,8{.}000{.}000$ a pagar en $10$ años al $2\%$ anual en UF. Calcula la cuota anual y comenta el efecto de la UF.",
             r"\desafio ¿Qué tasa anual compuesta triplica un capital en $15$ años?"])
f.guardar("ficha_4m_financiera")
