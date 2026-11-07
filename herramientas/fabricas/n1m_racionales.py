"""1.º medio · Números racionales: operatoria simbólica y representación decimal · estándar v2."""
from fractions import Fraction as Q
from mp import E, a, F, M, D, P, C, FC, PER, NEG, fr, dec, tipo_decimal
from doc import Banco, calc
from ficha import Ficha

NIVEL = r"1.\textsuperscript{o} medio"


def LL(e):
    e = a(e)
    return E(f"\\left\\{{{e.l}\\right\\}}", e.v, 3)


def cf(e, d):
    return calc(e) + (d,)


b = Banco(NIVEL, "Números racionales (OA 1)", "Números racionales",
          "Operatoria simbólica, fracciones compuestas, decimales periódicos y densidad", "OA 1")

# 1 -------------------------------------------------------------------
it = [(r"Encuentra un racional entre $\dfrac{2}{5}$ y $\dfrac{3}{7}$.", r"Ej.: $\dfrac{29}{70}$", "M"),
      (r"Encuentra tres racionales entre $-\dfrac{1}{3}$ y $-\dfrac{1}{4}$.", r"Ej.: $-\dfrac{23}{72},\ -\dfrac{22}{72},\ -\dfrac{19}{72}$", "M"),
      (r"Calcula el promedio entre $-\dfrac{3}{4}$ y $\dfrac{5}{6}$. ¿Está entre ambos?", r"$\dfrac{1}{24}$; sí.", "B"),
      (r"¿Cuántos racionales hay entre $0{,}1$ y $0{,}2$? Justifica.", r"Infinitos: siempre se puede tomar el promedio de dos.", "M"),
      (r"¿Cuántos enteros hay entre $-\dfrac{17}{4}$ y $\dfrac{9}{2}$?", r"$9$: de $-4$ a $4$.", "M"),
      (r"¿Existe el ``racional siguiente'' de $\dfrac{1}{2}$? Explica.", r"No: entre $\dfrac{1}{2}$ y cualquier otro hay infinitos racionales.", "A"),
      (r"Escribe un racional entre $0{,}\overline{3}$ y $0{,}34$.", r"Ej.: $0{,}335$", "M"),
      (r"Si $\dfrac{a}{b}<\dfrac{c}{d}$ (positivos), muestra con un ejemplo que $\dfrac{a+c}{b+d}$ queda entre ambos.", r"Ej.: $\dfrac{1}{3}<\dfrac{2}{5}<\dfrac{1}{2}$", "A")]
b.seccion("El conjunto Q y su densidad", "", it, cols=1, cols_sol=2)

# 2 -------------------------------------------------------------------
ex = [(F(2, 3) - F(1, 2) * C(F(5, 6) - P(F(-1, 3))), "M"), (C(F(3, 4) - F(1, 6)) / P(F(-7, 9)) + F(1, 2), "M"),
      (F(-1, 2) * P(F(2, 5) - F(3, 4)) - F(3, 10) / P(-3), "M"), (4 - P(F(1, 3) - F(13, 12)) / F(1, 2), "M"),
      (2 * P(F(7, 3) - F(1, 6)) - P(F(5, 6) - F(10, 3)) * (-2), "M"), (C(2 - P(F(1, 3) / F(5, 12) - P(F(5, 6) - F(1, 4)))) / F(5, 6), "A"),
      (F(1, 2) / P(F(3, 5) - F(7, 15)) - F(3, 4) / P(F(1, 8) - F(7, 16)) - F(3, 8), "A"), (P(F(-2, 3)) * P(F(-2, 3)) - F(4, 9) * C(1 - P(F(-1, 2))), "M"),
      (M(1, 1, 2) - M(2, 3, 4) / P(M(1, 1, 4, -1)), "M"), (C(F(-3, 5) + F(1, 4)) * C(F(2, 7) - F(3, 7) / F(3, 2)), "M"),
      (F(5, 6) - LL(F(1, 2) - C(F(2, 3) - P(F(1, 4) + F(1, 6)))), "A"), (LL(C(F(3, 2) - 1) * 4 - F(1, 3)) / F(5, 6), "A"),
      (F(-1, 4) + F(3, 8) / C(F(1, 2) - P(F(-1, 4))), "M"), (C(F(7, 10) - F(1, 5)) / C(F(1, 4) - F(3, 4)) + 1, "M"),
      (F(2, 9) * C(F(3, 2) - F(3, 4) / P(F(-1, 2))), "M"), (NEG(C(F(1, 6) - F(2, 3))) * P(F(-4, 3)) + F(5, 6), "A"),
      (P(F(1, 2) + F(1, 3) + F(1, 6)) / P(F(1, 2) - F(1, 3) - F(1, 6) + 1), "M"), (F(3, 5) - F(2, 5) * LL(1 - C(F(1, 2) - P(F(-3, 2)))), "A"),
      (C(D("0,5") - F(3, 4)) * C(D("1,2") + F(4, 5)), "M"), (F(1, 3) / C(F(1, 3) / P(F(1, 3) / 3)), "A"),
      (F(-5, 4) * F(8, 15) - F(7, 12) / F(-7, 6), "M"), (C(F(2, 3) - F(5, 6)) / C(F(3, 4) - F(7, 12)) - F(1, 2) * P(-6), "A"),
      (1 - F(1, 2) * C(1 - F(1, 3) * P(1 - F(1, 4))), "A"), (P(M(2, 1, 3) - M(1, 1, 2)) * P(M(1, 1, 5) / F(3, 10)), "M")]
b.seccion("Operaciones combinadas con paréntesis, corchetes y llaves", "Resuelve desde los paréntesis más interiores. Expresa el resultado irreductible.",
          [cf(e, d) for e, d in ex], cols=2, cols_sol=5)

# 3 -------------------------------------------------------------------
ex = [(FC(1, 1 - F(1, 3)), "B"), (FC(F(2, 3) + F(1, 6), F(5, 4)), "B"), (FC(1, 1 - FC(1, 1 + F(1, 2))), "M"), (FC(F(3, 4) - 1, F(1, 2) + F(1, 8)), "M"),
      (2 + FC(1, 2 + FC(1, 2)), "M"), (FC(F(-1, 2) * F(4, 5), F(2, 3) - F(3, 2)), "M"), (FC(1 - FC(1, 3), 1 + FC(1, 3)), "B"), (1 - FC(1, 1 - FC(1, 1 - F(1, 2))), "A"),
      (FC(FC(2, 3), FC(4, 9)), "B"), (FC(1 + FC(1, 2), 1 - FC(1, 4)) - FC(2, 3), "M"), (1 + FC(1, 1 + FC(1, 1 + FC(1, 2))), "A"),
      (FC(F(1, 2) - F(1, 3), F(1, 2) + F(1, 3)) / FC(1, 5), "A")]
b.seccion("Fracciones compuestas", "Resuelve desde la fracción más interior.", [cf(e, d) for e, d in ex], cols=3, cols_sol=6)

# 4 -------------------------------------------------------------------
pares = [(4, 5), (8, 9), (11, 90), (15, 20), (5, 18), (19, 3), (231, 90), (7, 16), (2, 7), (-17, 12), (13, 40), (5, 66)]
it = [(rf"\mbox{{${fr(Q(n, d))}$}}", f"${dec(Q(n, d))}$, {tipo_decimal(Q(n, d))}", "B" if i < 6 else "M") for i, (n, d) in enumerate(pares)]
b.seccion("Representación decimal y clasificación", "Escribe cada fracción como decimal y clasifícalo en finito, periódico o semiperiódico.", it, cols=4, cols_sol=3)

# 5 -------------------------------------------------------------------
nums = [(D("0,4"), "B"), (D("2,15"), "B"), (D("-1,54"), "B"), (D("5,739"), "B"), (PER("3", "", "7"), "B"), (PER("3", "", "51"), "B"),
        (PER("1", "", "432"), "M"), (PER("0", "", "9"), "M"), (PER("0", "", "18"), "B"), (PER("2", "1", "8"), "M"), (PER("3", "14", "2"), "M"),
        (PER("0", "2", "68"), "M"), (PER("5", "", "83", -1), "M"), (PER("7", "4", "1", -1), "M"), (PER("6", "27", "8", -1), "A"),
        (PER("1", "2", "78", -1), "A"), (PER("0", "0", "45"), "A"), (PER("12", "", "3"), "M"), (PER("0", "", "142857"), "A"), (PER("4", "21", "1"), "A")]
b.seccion("Transformación de decimal a fracción", "Escribe cada decimal como fracción irreductible.",
          [(f"\\mbox{{${n.l}$}}", f"${fr(n.v)}$", d) for n, d in nums], cols=4, cols_sol=5)

# 6 -------------------------------------------------------------------
ex = [(PER("0", "", "3") + PER("0", "", "6"), "B"), (PER("1", "", "2") - PER("0", "", "4"), "B"), (PER("0", "", "6") * D("1,5"), "M"),
      (PER("0", "1", "6") / PER("0", "", "3"), "M"), (PER("2", "", "3") * 3 - PER("0", "", "9"), "M"), (PER("0", "", "27") + PER("0", "", "72"), "M"),
      (PER("1", "", "1") * PER("0", "", "9") + PER("0", "0", "5"), "A"), (PER("0", "", "4") / PER("0", "", "2"), "B"), (PER("0", "8", "3") - PER("0", "", "3"), "M"),
      (C(PER("0", "", "5") + D("0,5")) * F(9, 14), "A"), (PER("0", "1", "2") * 15 + PER("0", "", "81"), "A"), (FC(PER("0", "", "6"), PER("0", "1", "6")), "A")]
it = [cf(e, d) for e, d in ex]
it.append((r"¿Es cierto que $0{,}\overline{9}=1$? Justifica de dos maneras.", r"Sí: $\dfrac{9}{9}=1$; además $3\cdot0{,}\overline{3}=0{,}\overline{9}$ y $3\cdot\dfrac{1}{3}=1$.", "A"))
b.seccion("Operatoria con decimales periódicos y semiperiódicos", "Transforma a fracción y luego opera.", it, cols=3, cols_sol=4)

# 7 -------------------------------------------------------------------
it = [(r"Ordena de menor a mayor: $0{,}\overline{3}$, \ $0{,}33$, \ $\dfrac{3}{10}$, \ $0{,}3\overline{4}$, \ $\dfrac{17}{50}$.", r"$\dfrac{3}{10}<0{,}33<0{,}\overline3<\dfrac{17}{50}<0{,}3\overline4$", "M"),
      (r"Ordena de mayor a menor: $-1{,}\overline{2}$, \ $-1{,}2$, \ $-\dfrac{11}{9}$, \ $-1{,}2\overline{1}$.", r"$-1{,}2>-1{,}2\overline1>-1{,}\overline2=-\dfrac{11}{9}$", "A"),
      (r"Completa con $<$, $>$ o $=$: $0{,}\overline{45}\ \square\ \dfrac{5}{11}$", r"$=$", "M"), (r"Completa: $2{,}\overline{6}\ \square\ \dfrac{8}{3}$", r"$=$", "M"),
      (r"Completa: $0{,}1\overline{6}\ \square\ 0{,}\overline{16}$", r"$>$", "A"), (r"Completa: $-0{,}\overline{7}\ \square\ -0{,}78$", r"$>$", "A")]
b.seccion("Orden entre fracciones y decimales", "", it, cols=1, cols_sol=2)

# 8 -------------------------------------------------------------------
vals = [("a-b", lambda x, y, z: x - y), ("a\\cdot b-c", lambda x, y, z: x * y - z), ("\\dfrac{a+b}{c}", lambda x, y, z: (x + y) / z),
        ("a^2-b", lambda x, y, z: x * x - y), ("\\dfrac{a}{b}+\\dfrac{b}{a}", lambda x, y, z: x / y + y / x), ("(a-c)\\cdot(b+c)", lambda x, y, z: (x - z) * (y + z))]
it = []
for (ex_, fn), (x, y, z) in zip(vals * 2, [(Q(1, 2), Q(-2, 3), Q(3, 4))] * 6 + [(Q(-3, 5), Q(1, 4), Q(-1, 2))] * 6):
    it.append((f"Evalúa ${ex_}$ para $a={fr(x)}$, $b={fr(y)}$, $c={fr(z)}$.", f"${fr(fn(x, y, z))}$", "M"))
b.seccion("Valoración de expresiones", "Reemplaza y calcula.", it, cols=1, cols_sol=4)


# 8b ------------------------------------------------------------------
eqs = [(r"x+\dfrac{2}{3}=\dfrac{1}{4}", Q(1, 4) - Q(2, 3), "B"), (r"x-\dfrac{5}{6}=-\dfrac{1}{2}", Q(-1, 2) + Q(5, 6), "B"),
       (r"\dfrac{3}{4}x=\dfrac{9}{10}", Q(9, 10) / Q(3, 4), "B"), (r"-\dfrac{2}{5}x=\dfrac{8}{15}", Q(8, 15) / Q(-2, 5), "B"),
       (r"\dfrac{x}{6}+\dfrac{1}{3}=\dfrac{1}{2}", (Q(1, 2) - Q(1, 3)) * 6, "M"), (r"2x-\dfrac{1}{4}=\dfrac{3}{8}", (Q(3, 8) + Q(1, 4)) / 2, "M"),
       (r"\dfrac{2}{3}(x-1)=\dfrac{4}{9}", Q(4, 9) / Q(2, 3) + 1, "M"), (r"0{,}5x+1{,}2=0{,}7", (Q("0.7") - Q("1.2")) / Q("0.5"), "M"),
       (r"\dfrac{x}{2}-\dfrac{x}{3}=\dfrac{5}{6}", Q(5, 6) / (Q(1, 2) - Q(1, 3)), "A"), (r"0{,}\overline{3}\,x=\dfrac{5}{6}", Q(5, 6) / Q(1, 3), "A"),
       (r"\dfrac{3x+1}{4}=\dfrac{5}{2}", (Q(5, 2) * 4 - 1) / 3, "A"), (r"\dfrac{1}{2}-\dfrac{x}{5}=x+\dfrac{1}{10}", (Q(1, 2) - Q(1, 10)) / (1 + Q(1, 5)), "A")]
b.seccion("Ecuaciones con números racionales", "Resuelve cada ecuación.", [(f"${e}$", f"$x={fr(v)}$", d) for e, v, d in eqs], cols=3, cols_sol=4)
err = [(r"$\dfrac{1}{2}+\dfrac{1}{3}=\dfrac{2}{5}$", r"Error: se sumaron numeradores y denominadores. Correcto: $\dfrac{5}{6}$."),
       (r"$\dfrac{2}{3}\cdot\dfrac{3}{4}=\dfrac{8}{9}$", r"Error: se multiplicó en cruz. Correcto: $\dfrac{1}{2}$."),
       (r"$\dfrac{3}{5}:\dfrac{1}{2}=\dfrac{3}{10}$", r"Error: se multiplicó en vez de dividir. Correcto: $\dfrac{6}{5}$."),
       (r"$-\dfrac{1}{2}-\dfrac{1}{4}=-\dfrac{1}{4}$", r"Error de signo. Correcto: $-\dfrac{3}{4}$."),
       (r"$0{,}\overline{3}=\dfrac{3}{10}$", r"Error: es periódico. Correcto: $\dfrac{1}{3}$."),
       (r"$1{,}2\overline{3}=\dfrac{123-1}{90}$", r"Error: se resta lo anterior al período, $12$. Correcto: $\dfrac{111}{90}=\dfrac{37}{30}$."),
       (r"$\dfrac{1}{2}+\dfrac{1}{2}\cdot4=4$", r"Error de prioridad. Correcto: $\dfrac{1}{2}+2=\dfrac{5}{2}$."),
       (r"$\dfrac{6+3}{6}=3$", r"Error: se simplificó un sumando. Correcto: $\dfrac{9}{6}=\dfrac{3}{2}$.")]
b.seccion("Detecta y corrige el error", "Cada igualdad tiene un error. Explícalo y corrígelo.", [(e, s_, "M") for e, s_ in err], cols=2, cols_sol=1)

# 9 -------------------------------------------------------------------
it = [(r"Un estanque tiene $\dfrac{1}{6}$ de su capacidad; con $64$ L más llega a la mitad. ¿Capacidad?", r"$192$ L", "M"),
      (r"Se extrae $\dfrac{1}{4}$ del agua de un tanque lleno y luego $\dfrac{1}{3}$ de lo que queda. ¿Qué fracción queda?", r"$\dfrac{1}{2}$", "M"),
      (r"La suma de tres fracciones es $\dfrac{3}{5}$; dos son $\dfrac{3}{7}$ y $-\dfrac{1}{4}$. ¿La tercera?", r"$\dfrac{59}{140}$", "M"),
      (r"Un viaje de $750$ km tiene paradas en $\dfrac{5}{12}$ y $\dfrac{5}{6}$ de la ruta. ¿En qué km? ¿Distancia entre paradas?", r"Km $312{,}5$ y $625$; $312{,}5$ km.", "M"),
      (r"Andrea gasta $\dfrac{2}{5}$ del sueldo en arriendo, $\dfrac{1}{4}$ del resto en comida y le quedan $\$\,360{.}000$. ¿Sueldo?", r"$\$\,800{.}000$", "M"),
      (r"Una llave llena un estanque en $3$ h y otra en $6$ h. ¿Cuánto tardan juntas?", r"$2$ h", "M"),
      (r"Una llave llena en $4$ h y un desagüe vacía en $12$ h. Abiertos ambos, ¿cuánto tarda en llenarse?", r"$\dfrac{1}{4}-\dfrac{1}{12}=\dfrac{1}{6}$: $6$ h", "A"),
      (r"Un ciclista recorre $\dfrac{2}{7}$ de una ruta el lunes, $\dfrac{1}{3}$ del resto el martes y le quedan $40$ km. ¿Largo de la ruta?", r"Queda $\dfrac{5}{7}\cdot\dfrac{2}{3}=\dfrac{10}{21}$: $84$ km", "A"),
      (r"Un precio sube $\dfrac{1}{5}$ y luego baja $\dfrac{1}{6}$ del nuevo valor. ¿Cambió respecto del original?", r"$\dfrac{6}{5}\cdot\dfrac{5}{6}=1$: vuelve al original.", "A"),
      (r"Una herencia se reparte: $\dfrac{1}{3}$ al mayor, $\dfrac{2}{5}$ del resto al segundo y el resto, $\$\,4{.}000{.}000$, al menor. ¿Total?", r"Menor $=\dfrac{2}{3}\cdot\dfrac{3}{5}=\dfrac{2}{5}$: $\$\,10{.}000{.}000$", "A"),
      (r"Una pelota rebota $\dfrac{3}{5}$ de la altura desde la que cae. Si cae de $125$ cm, ¿qué altura alcanza en el tercer rebote?", r"$125\cdot\left(\dfrac{3}{5}\right)^3=27$ cm", "M"),
      (r"La edad de Ana es $\dfrac{3}{8}$ de la de su madre y la suma de ambas es $55$. ¿Edades?", r"Ana $15$, madre $40$.", "M")]
b.seccion("Problemas", "Plantea, resuelve y comprueba.", it, cols=1, cols_sol=1)

# 10 ------------------------------------------------------------------
it = [(r"\desafio Calcula $\dfrac{1}{1\cdot2}+\dfrac{1}{2\cdot3}+\dots+\dfrac{1}{9\cdot10}$. (Pista: $\dfrac{1}{n(n+1)}=\dfrac{1}{n}-\dfrac{1}{n+1}$.)", r"$\dfrac{9}{10}$", "A"),
      (r"\desafio Encuentra la fracción generatriz de $0{,}\overline{142857}$. ¿Qué observas?", r"$\dfrac{1}{7}$: período de $6$ cifras.", "A"),
      (r"\desafio Calcula $\left(1+\dfrac{1}{2}\right)\left(1+\dfrac{1}{3}\right)\cdots\left(1+\dfrac{1}{99}\right)$.", r"$\dfrac{100}{2}=50$", "A"),
      (r"¿Qué fracción de denominador $15$, distinta de $0{,}\overline{6}$, está más cerca de ella?", r"$\dfrac{11}{15}$ (y $\dfrac{9}{15}$ no es irreductible).", "A"),
      (r"\desafio Demuestra que el promedio de dos racionales distintos es un racional que está entre ellos.", r"$\dfrac{p+q}{2}\in\mathbb{Q}$ y $p<\dfrac{p+q}{2}<q$ si $p<q$.", "A"),
      (r"¿Por qué $\dfrac{1}{3}$ tiene decimal infinito y $\dfrac{1}{8}$ finito? Generaliza.", r"$8=2^3$; $3$ no es $2$ ni $5$. Finito si el denominador solo tiene factores $2$ y $5$.", "A"),
      (r"\desafio Escribe $\dfrac{7}{12}$ como suma de dos fracciones distintas de numerador $1$.", r"$\dfrac{1}{3}+\dfrac{1}{4}$", "A"),
      (r"Si $x=0{,}\overline{x}$ en notación de período ($x$ un dígito), ¿cuánto es $\dfrac{x}{9}$ comparado con $0{,}\overline{x}$?", r"Son iguales: $0{,}\overline{x}=\dfrac{x}{9}$.", "A")]
b.seccion("Desafíos", "", it, cols=1, cols_sol=1)
b.guardar("banco_1m_racionales")

# ============================================================ FICHA
f = Ficha(r"$1^\circ$ Medio", r"Números Racionales ($\mathbb{Q}$)", "1", r"Calcular operaciones con números racionales en forma simbólica.", r"$1^\circ$ medio",
          ["Reconocen la densidad de $\\mathbb{Q}$ y encuentran racionales entre dos dados.", "Resuelven operaciones combinadas con paréntesis, corchetes y llaves.",
           "Resuelven fracciones compuestas.", "Clasifican decimales en finitos, periódicos y semiperiódicos usando el denominador.",
           "Transforman decimales a fracción y operan con decimales periódicos.", "Resuelven problemas rutinarios y no rutinarios con racionales."],
          r"El conjunto de los \textbf{números racionales $(\mathbb{Q})$} está formado por los números que pueden escribirse de la forma $\dfrac{a}{b}$, con $a,b\in\mathbb{Z}$ y $b\neq0$.\[\mathbb{Q}=\left\{\dfrac{a}{b}\ \Big/\ a,b\in\mathbb{Z},\ b\neq0\right\}\]",
          r"$\dfrac{1}{2}$ \ ; \ $\dfrac{4}{1}$ \ ; \ $-\dfrac{4}{3}$ \ ; \ $1$ \ ; \ $0{,}\overline{2}$ \ ; \ $-2{,}\overline{5}$",
          oa_guia=r"Calcular operaciones combinadas con números racionales en forma simbólica, incluyendo fracciones compuestas y decimales periódicos y semiperiódicos.")
f.sub("Densidad de los racionales", r"Entre dos racionales distintos siempre hay otro racional, y por lo tanto infinitos. Una forma de encontrarlo es el \textbf{promedio}; otra, amplificar hasta que haya espacio entre los numeradores.",
      formula=r"p<q\quad\Longrightarrow\quad p<\dfrac{p+q}{2}<q",
      ejemplos=[r"Entre $\dfrac{2}{5}=\dfrac{28}{70}$ y $\dfrac{3}{7}=\dfrac{30}{70}$ está $\ro{\dfrac{29}{70}}$.", r"El promedio de $-\dfrac{3}{4}$ y $\dfrac{5}{6}$ es $\dfrac{1}{2}\left(-\dfrac{9}{12}+\dfrac{10}{12}\right)=\ro{\dfrac{1}{24}}$."],
      instr="Encontrar lo que se pide.", ejercicios=[r"Un racional entre $\dfrac{1}{3}$ y $\dfrac{1}{2}$", r"Tres racionales entre $-\dfrac{1}{2}$ y $-\dfrac{1}{3}$", r"El promedio de $\dfrac{2}{3}$ y $-\dfrac{1}{6}$",
                                                 r"Un racional entre $0{,}\overline{3}$ y $0{,}34$", r"Enteros entre $-\dfrac{17}{4}$ y $\dfrac{9}{2}$", r"Un racional entre $1{,}99$ y $2$"])
f.sub("Operaciones combinadas", r"Se resuelve primero lo más interior: paréntesis, luego corchetes y luego llaves. Dentro de cada agrupación se respeta la prioridad: multiplicaciones y divisiones antes que adiciones y sustracciones.",
      recuadro=("Prioridad:", r"(\ )\ \to\ [\ ]\ \to\ \{\ \}\ \to\ \cdot\ \text{y}\ :\ \to\ +\ \text{y}\ -"),
      ejemplos=[r"$\dfrac{2}{3}-\dfrac{1}{2}\cdot\left[\dfrac{5}{6}-\ro{\left(-\dfrac{1}{3}\right)}\right]=\dfrac{2}{3}-\dfrac{1}{2}\cdot\az{\dfrac{7}{6}}=\dfrac{8}{12}-\dfrac{7}{12}=\ro{\dfrac{1}{12}}$",
                r"$4-\left(\dfrac{1}{3}-\dfrac{13}{12}\right):\dfrac{1}{2}=4-\az{\left(-\dfrac{3}{4}\right)}:\dfrac{1}{2}=4+\dfrac{3}{2}=\ro{\dfrac{11}{2}}$",
                r"$\dfrac{5}{6}-\left\{\dfrac{1}{2}-\left[\dfrac{2}{3}-\left(\dfrac{1}{4}+\dfrac{1}{6}\right)\right]\right\}=\dfrac{5}{6}-\left\{\dfrac{1}{2}-\dfrac{1}{4}\right\}=\ro{\dfrac{7}{12}}$"],
      instr="Resolver.", ejercicios=[P(F(1, 2) - F(1, 4)) * 3, 2 * P(F(7, 3) - F(1, 6)) - P(F(5, 6) - F(10, 3)) * (-2), F(1, 2) / P(F(3, 5) - F(7, 15)) - F(3, 4) / P(F(1, 8) - F(7, 16)) - F(3, 8),
                                     C(2 - P(F(1, 3) / F(5, 12) - P(F(5, 6) - F(1, 4)))) / F(5, 6), F(-1, 2) * P(F(2, 5) - F(3, 4)) - F(3, 10) / P(-3),
                                     LL(C(F(3, 2) - 1) * 4 - F(1, 3)) / F(5, 6), 1 - F(1, 2) * C(1 - F(1, 3) * P(1 - F(1, 4))), P(M(2, 1, 3) - M(1, 1, 2)) * P(M(1, 1, 5) / F(3, 10))])
f.sub("Fracciones compuestas", r"Son fracciones con fracciones en el numerador o el denominador. Se resuelven \textbf{desde la más interior hacia afuera}, recordando que la raya de fracción es una división.",
      formula=r"\dfrac{\ \dfrac{a}{b}\ }{\ \dfrac{c}{d}\ }=\dfrac{a}{b}:\dfrac{c}{d}=\dfrac{a\cdot d}{b\cdot c}",
      ejemplos=[r"$\dfrac{1}{1-\az{\dfrac{1}{3}}}=\dfrac{1}{\az{\dfrac{2}{3}}}=\ro{\dfrac{3}{2}}$", r"$\dfrac{1}{1-\dfrac{1}{\az{1+\dfrac{1}{2}}}}=\dfrac{1}{1-\ci{\dfrac{2}{3}}}=\ro{3}$"],
      instr="Resolver.", ejercicios=[FC(F(2, 3) + F(1, 6), F(5, 4)), FC(F(3, 4) - 1, F(1, 2) + F(1, 8)), 2 + FC(1, 2 + FC(1, 2)), FC(1 - FC(1, 3), 1 + FC(1, 3)),
                                     1 + FC(1, 1 + FC(1, 1 + FC(1, 2))), FC(F(-1, 2) * F(4, 5), F(2, 3) - F(3, 2))])
f.sub("Representación decimal de una fracción", r"Al dividir numerador por denominador se obtiene un decimal \textbf{finito}, \textbf{periódico} (se repite un grupo de cifras desde la coma) o \textbf{semiperiódico} (hay cifras no periódicas, el \textbf{anteperíodo}, antes del período). Los decimales infinitos no periódicos son \textbf{irracionales}.",
      recuadro=("Criterio (fracción irreductible):", r"\text{denominador con solo factores }2\text{ y/o }5\to\text{finito}\\\text{sin factores }2\text{ ni }5\to\text{periódico}\qquad\text{con ambos tipos}\to\text{semiperiódico}"),
      ejemplos=[r"$\dfrac{7}{20}=0{,}35$ \ ($20=2^2\cdot5$, finito)", r"$\dfrac{8}{9}=0{,}\overline{8}$ \ ($9=3^2$, periódico)", r"$\dfrac{5}{18}=0{,}2\overline{7}$ \ ($18=2\cdot3^2$, semiperiódico)"],
      instr="Sin dividir, predecir el tipo; luego comprobar.", ejercicios=[r"$\dfrac{4}{5}$", r"$\dfrac{8}{9}$", r"$\dfrac{11}{90}$", r"$\dfrac{7}{16}$", r"$\dfrac{2}{7}$", r"$\dfrac{13}{40}$", r"$\dfrac{5}{66}$", r"$\dfrac{231}{90}$"])
f.sub("Transformación de decimal a fracción", r"Llamamos \textbf{cifra significativa} a la lectura del número sin la coma.",
      extra=r"""\begin{itemize}
\item \textbf{\textit{Finito:}} la cifra significativa sobre $10$, $100$, $1{.}000$, \dots \definicion{a{,}bc=\dfrac{abc}{100}}
\item \textbf{\textit{Periódico:}} cifra significativa \textbf{menos la parte entera}, sobre tantos $9$ como cifras tenga el período. \definicion{a{,}\overline{bc}=\dfrac{abc-a}{99}}
\item \textbf{\textit{Semiperiódico:}} cifra significativa \textbf{menos lo anterior al período}, sobre tantos $9$ como cifras del período seguidos de tantos $0$ como cifras del anteperíodo. \definicion{a{,}b\overline{c}=\dfrac{abc-ab}{90}}
\end{itemize}""",
      ejemplos=[r"$1{,}\overline{6}=\dfrac{\az{16}-\ro{1}}{9}=\dfrac{15}{9}=\ro{\dfrac{5}{3}}$", r"$1{,}3\overline{16}=\dfrac{\az{1.316}-\ro{13}}{990}=\ro{\dfrac{1.303}{990}}$",
                r"$-2{,}5\overline{7}=-\dfrac{\az{257}-\ro{25}}{90}=\ro{-\dfrac{116}{45}}$"],
      instr="Transformar a fracción irreductible.", ejercicios=[r"$2{,}15$", r"$3{,}\overline{7}$", r"$3{,}\overline{51}$", r"$2{,}1\overline{8}$", r"$3{,}14\overline{2}$", r"$0{,}2\overline{68}$",
                                                              r"$-5{,}\overline{83}$", r"$-7{,}4\overline{1}$", r"$0{,}0\overline{45}$", r"$12{,}\overline{3}$"])
f.sub("Operatoria con decimales periódicos", r"No se opera directamente con infinitas cifras: primero se transforma cada decimal a fracción.",
      ejemplos=[r"$0{,}\overline{3}+0{,}\overline{6}=\az{\dfrac{3}{9}}+\az{\dfrac{6}{9}}=\ro{1}$", r"$0{,}1\overline{6}:0{,}\overline{3}=\az{\dfrac{15}{90}}:\az{\dfrac{3}{9}}=\dfrac{1}{6}\cdot3=\ro{\dfrac{1}{2}}$"],
      instr="Resolver.", ejercicios=[PER("1", "", "2") - PER("0", "", "4"), PER("0", "", "6") * D("1,5"), PER("0", "", "27") + PER("0", "", "72"), PER("2", "", "3") * 3 - PER("0", "", "9"),
                                     PER("0", "8", "3") - PER("0", "", "3"), FC(PER("0", "", "6"), PER("0", "1", "6"))])
f.problemas(r"Un estanque contiene $\dfrac{1}{6}$ de su capacidad. Si se agregan $64$ litros llega a la mitad. ¿Cuál es su capacidad?",
            [r"Se pide la capacidad total.", r"Datos: tiene $\dfrac{1}{6}$; con $64$ L más llega a $\dfrac{1}{2}$.",
             r"Los $64$ L son $\dfrac{1}{2}-\dfrac{1}{6}=\dfrac{1}{3}$ del estanque: $64:\dfrac{1}{3}=192$ L.", r"$\dfrac{192}{6}+64=96=\dfrac{192}{2}$ \checkmark. Capacidad: \ro{$192$ L}."],
            [r"Una joven ahorra $\$\,12{.}000$ de su mesada y gasta lo restante, que es $\dfrac{2}{3}$ del total. ¿Cuánto recibe?",
             r"Andrea gasta $\dfrac{2}{5}$ de su sueldo en arriendo, $\dfrac{1}{4}$ del resto en comida y le quedan $\$\,360{.}000$. ¿Sueldo?",
             r"Una llave llena un estanque en $4$ h y un desagüe lo vacía en $12$ h. Abiertos ambos, ¿cuánto tarda en llenarse?",
             r"Un ciclista recorre $\dfrac{2}{7}$ de una ruta el lunes, $\dfrac{1}{3}$ del resto el martes y le quedan $40$ km. ¿Largo total?",
             r"Un precio sube $\dfrac{1}{5}$ y luego baja $\dfrac{1}{6}$ del nuevo valor. ¿Cambió respecto del original?",
             r"\desafio Calcula $\dfrac{1}{1\cdot2}+\dfrac{1}{2\cdot3}+\dfrac{1}{3\cdot4}+\dots+\dfrac{1}{9\cdot10}$."])
f.guardar("ficha_1m_racionales")

if __name__ == "__main__":
    assert Q(1, 3) < Q(2, 5) < Q(1, 2) and Q(2, 5) < Q(29, 70) < Q(3, 7)
    assert -Q(1, 3) < -Q(23, 72) < -Q(22, 72) < -Q(19, 72) < -Q(1, 4)
    assert 840 / 800 * 0 == 0 and 40 / (Q(5, 7) * Q(2, 3)) == 84 and 4000000 / (Q(2, 3) * Q(3, 5)) == 10000000
    assert 125 * Q(3, 5) ** 3 == 27 and 55 * Q(3, 11) == 15 and Q(1, 4) - Q(1, 12) == Q(1, 6)
    p = Q(1)
    for k in range(2, 100):
        p *= 1 + Q(1, k)
    assert p == 50 and Q(1, 3) + Q(1, 4) == Q(7, 12)
    assert -PER("1", "2", "1").v > -PER("1", "", "2").v == Q(-11, 9)
