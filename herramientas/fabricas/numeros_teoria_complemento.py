"""numeros_teoria_complemento.py · Completa la teoría de Números (regla 7 del validador).

Mismo criterio que algebra_teoria_complemento.py: cada subtema debe tener una definición (o recuadro) y al
menos dos ejemplos. Este post-procesador agrega lo que falta, sin tocar lo que venía de las fichas:
  - "definicion" o "recuadro" si el bloque no tenía ninguno de los dos;
  - ejemplos nuevos, marcados con "origen": "complemento". En Números el ejemplo trae la respuesta en el
    mismo enunciado (resolución vacía); en los bloques de problemas trae los cuatro pasos.
Cada bloque guarda en "complemento" la lista de campos agregados, para poder deshacerlo: si se vuelve a
ejecutar, primero quita lo que agregó (es idempotente). Va después de las fábricas de Números.

Uso (desde la raíz):  python3 herramientas/fabricas/numeros_teoria_complemento.py"""
import json
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ORIGEN = "complemento"
PASOS = ("Pasos para resolver un problema:",
         r"\text{1) Identificar qué se pregunta.}\\\text{2) Identificar los datos útiles.}\\"
         r"\text{3) Pensar una estrategia y llevarla a cabo.}\\\text{4) Comprobar la solución y responder.}")
PRIORIDAD = ("Prioridad de las operaciones:",
             r"\text{1) paréntesis}\\\text{2) multiplicaciones y divisiones, de izquierda a derecha}\\"
             r"\text{3) adiciones y sustracciones}")


def P(enunciado, *pasos):
    """Ejemplo de un bloque de problemas: enunciado y los cuatro pasos."""
    assert len(pasos) == 4
    return {"enunciado": enunciado, "pasos": list(pasos)}


# subtema -> qué agregar. defin: definición (modo matemático); rec: (título, contenido) del recuadro;
# ej: ejemplos nuevos (texto con la respuesta incluida, o P(...) en los bloques de problemas).
C = {
    # ---------------- 7° básico · Enteros: adición y sustracción
    "7B-NUM-ENT-01": dict(rec=("Sentidos opuestos:",
                               r"\text{sobre cero, sobre el nivel del mar, ganancia, subir, depósito: }+\\"
                               r"\text{bajo cero, bajo el nivel del mar, pérdida, bajar, cargo: }-\\"
                               r"\text{punto de referencia: }0")),
    "7B-NUM-ENT-06": dict(defin=r"a+b:\ \text{desde }a\text{ se avanzan }|b|\text{ unidades}\\"
                                r"\text{a la derecha si }b>0\text{, a la izquierda si }b<0"),
    "7B-NUM-ENT-10": dict(rec=("Varios términos:", r"a-b=a+(-b)\\\text{suma de los positivos}+\text{suma de los negativos}")),
    "7B-NUM-ENT-11": dict(defin=r"-(a-b)=-a+b\qquad-(-a)=a\qquad+(a-b)=a-b"),
    "7B-NUM-ENT-13": dict(rec=PASOS, ej=[P(
        r"A las 6:00 en Calama la temperatura era $-4\,^\circ$C. Al mediodía había subido $15\,^\circ$C y a las 22:00 "
        r"había bajado $9\,^\circ$C respecto del mediodía. ¿Qué temperatura marcaba a las 22:00?",
        r"Se pide la temperatura a las 22:00.",
        r"Datos: parte en $-4$; sube $15$ ($+15$); baja $9$ ($-9$).",
        r"$-4+15-9=11-9=2$.",
        r"En total subió $15-9=6$ grados: $-4+6=2$ \checkmark. Marcaba \ro{$2\,^\circ$C}.")]),
    # ---------------- 7° básico · Divisibilidad
    "7B-NUM-DIV-02": dict(defin=r"\text{par: }2k\qquad\text{impar: }2k+1\qquad(k\text{ natural o }0)"),
    "7B-NUM-DIV-03": dict(defin=r"a\text{ es divisible por }b\Leftrightarrow a=b\cdot k\text{ con }k\text{ natural (la división }a:b\text{ es exacta)}",
                          ej=[r"$1{.}245$: termina en $5$, es divisible por \ro{$5$}; $1+2+4+5=12$, es divisible por \ro{$3$} "
                              r"pero no por $9$; es impar, no es divisible por $2$."]),
    "7B-NUM-DIV-04": dict(defin=r"\text{divisible por }b\text{ y por }c\text{, sin divisores comunes salvo el }1"
                                r"\ \Rightarrow\ \text{divisible por }b\cdot c\\"
                                r"6=2\cdot3\ \text{sirve};\qquad8=2\cdot4\ \text{no sirve (}2\text{ y }4\text{ comparten el }2\text{)}"),
    "7B-NUM-DIV-05": dict(defin=r"\text{primo: exactamente dos divisores, }1\text{ y él mismo}\\"
                                r"\text{compuesto: más de dos divisores; se escribe como producto de primos}"),
    "7B-NUM-DIV-06": dict(rec=("Criba hasta n:", r"\text{basta tachar los múltiplos de los primos }p\text{ con }p\cdot p\le n")),
    "7B-NUM-DIV-07": dict(defin=r"\mathrm{MCD}(a,b)=\text{mayor divisor común}\\"
                                r"\mathrm{m.c.m.}(a,b)=\text{menor múltiplo común distinto de }0"),
    "7B-NUM-DIV-08": dict(ej=[
        r"$12$ y $18$: por $\az{2}$ (ambos) $\to6,\ 9$; por $\az{3}$ (ambos) $\to2,\ 3$; por $2\to1,\ 3$; por $3\to1,\ 1$. "
        r"\ $\mathrm{MCD}=\az{2}\cdot\az{3}=\ro{6}$; \ $\mathrm{m.c.m.}=2\cdot3\cdot2\cdot3=\ro{36}$.",
        r"$8$, $12$ y $20$: por $\az{2}$ (todos) $\to4,\ 6,\ 10$; por $\az{2}$ (todos) $\to2,\ 3,\ 5$; por $2\to1,\ 3,\ 5$; "
        r"por $3\to1,\ 1,\ 5$; por $5\to1,\ 1,\ 1$. \ $\mathrm{MCD}=\az{2}\cdot\az{2}=\ro{4}$; "
        r"\ $\mathrm{m.c.m.}=2^3\cdot3\cdot5=\ro{120}$."]),
    "7B-NUM-DIV-09": dict(defin=r"\mathrm{MCD}:\ \text{primos comunes, con el menor exponente}\\"
                                r"\mathrm{m.c.m.}:\ \text{todos los primos, con el mayor exponente}"),
    "7B-NUM-DIV-10": dict(defin=r"a\text{ y }b\text{ primos entre sí}\Leftrightarrow\mathrm{MCD}(a,b)=1\ \Rightarrow\ \mathrm{m.c.m.}(a,b)=a\cdot b"),
    "7B-NUM-DIV-11": dict(rec=("¿MCD o m.c.m.?",
                               r"\text{repartir en partes iguales, lo más grandes posible: MCD}\\"
                               r"\text{volver a coincidir, o la menor cantidad común: m.c.m.}")),
    "7B-NUM-DIV-12": dict(rec=PASOS, ej=[P(
        r"Se quieren cortar dos cintas de $48$ cm y $72$ cm en trozos iguales, lo más largos posible, sin que sobre. "
        r"¿Cuánto mide cada trozo y cuántos trozos salen?",
        r"Se pide el largo de cada trozo y la cantidad de trozos.",
        r"Datos: $48$ cm y $72$ cm; se reparte en partes iguales lo más grandes posible: se usa el \textbf{MCD}.",
        r"$48=2^4\cdot3$ y $72=2^3\cdot3^2$: $\mathrm{MCD}=2^3\cdot3=24$. Trozos: $48:24+72:24=2+3=5$.",
        r"$5\cdot24=120=48+72$ \checkmark. Cada trozo mide \ro{$24$ cm} y salen \ro{$5$ trozos}.")]),
    # ---------------- 7° básico · Fracciones y decimales
    "7B-NUM-FRAC-01": dict(defin=r"\dfrac{a}{b}:\ \text{el entero se divide en }b\text{ partes iguales y se toman }a"),
    "7B-NUM-FRAC-06": dict(defin=r"\dfrac{a}{b}:\ \text{cada unidad se divide en }b\text{ partes iguales y se avanzan }a\text{ partes desde el }0",
                           ej=[r"$\dfrac{7}{4}=1\dfrac{3}{4}$: cada unidad se divide en $4$ partes y se avanzan $7$; queda "
                               r"\ro{entre $1$ y $2$}, $3$ partes después del $1$.",
                               r"$\dfrac{2}{3}$ y $\dfrac{4}{6}$ quedan en el \ro{mismo punto} de la recta: son fracciones equivalentes."]),
    "7B-NUM-FRAC-11": dict(rec=("Operaciones con decimales:",
                                r"+\ \text{y}\ -:\ \text{se alinean las comas}\\"
                                r"\cdot:\ \text{decimales del producto}=\text{suma de los decimales de los factores}\\"
                                r":\ \text{se amplifica hasta que el divisor sea entero}")),
    "7B-NUM-FRAC-12": dict(rec=PRIORIDAD),
    "7B-NUM-FRAC-13": dict(rec=PASOS, ej=[P(
        r"Un estanque de $120$ litros está lleno hasta sus $\dfrac{3}{4}$. Se usan $\dfrac{2}{5}$ de lo que contiene. "
        r"¿Cuántos litros quedan?",
        r"Se piden los litros que quedan en el estanque.",
        r"Datos: capacidad $120$ L; contiene $\dfrac{3}{4}$; se usan $\dfrac{2}{5}$ de lo que contiene.",
        r"Contiene $\dfrac{3}{4}\cdot120=90$ L; se usan $\dfrac{2}{5}\cdot90=36$ L; quedan $90-36=54$ L.",
        r"Quedan $\dfrac{3}{5}$ de $90$: $\dfrac{3}{5}\cdot90=54$ \checkmark. Quedan \ro{$54$ litros}.")]),
    # ---------------- 7° básico · Porcentajes
    "7B-NUM-PORC-01": dict(defin=r"p\%=\dfrac{p}{100}\qquad100\%=\text{el total}"),
    "7B-NUM-PORC-04": dict(rec=("Porcentajes de referencia:",
                                r"50\%=\dfrac{1}{2}\qquad25\%=\dfrac{1}{4}\qquad10\%=\dfrac{1}{10}\qquad1\%=\dfrac{1}{100}")),
    "7B-NUM-PORC-09": dict(defin=r"p\%\text{ de }C=\dfrac{p}{100}\cdot C\\"
                                 r"p>100:\ \text{más que }C\qquad p<1:\ \text{menos que el }1\%\text{ de }C"),
    "7B-NUM-PORC-10": dict(rec=("Para comparar:", r"\text{se escribe todo como porcentaje: }\dfrac{a}{b}=\dfrac{a}{b}\cdot100\%")),
    "7B-NUM-PORC-12": dict(defin=r"\text{descuento de }p\%:\ C\cdot\dfrac{100-p}{100}\qquad\text{aumento de }p\%:\ C\cdot\dfrac{100+p}{100}"),
    "7B-NUM-PORC-13": dict(rec=PASOS, ej=[P(
        r"Un curso de $40$ estudiantes votó por el paseo de fin de año: el $45\%$ eligió la playa, el $35\%$ la montaña "
        r"y el resto un parque. ¿Cuántos eligieron el parque?",
        r"Se pide cuántos estudiantes eligieron el parque.",
        r"Datos: $40$ estudiantes; playa $45\%$; montaña $35\%$.",
        r"Parque: $100\%-45\%-35\%=20\%$; \ $20\%$ de $40=\dfrac{20}{100}\cdot40=8$.",
        r"Playa $18$, montaña $14$, parque $8$: $18+14+8=40$ \checkmark. Eligieron el parque \ro{$8$ estudiantes}.")]),
    # ---------------- 7° básico · Potencias de base 10
    "7B-NUM-POT-04": dict(defin=r"\text{valor de una cifra}=\text{cifra}\cdot10^{\,n}\qquad"
                                r"(n=0\text{ unidades},\ n=1\text{ decenas},\ n=2\text{ centenas},\ \dots)"),
    "7B-NUM-POT-06": dict(rec=("Componer un número:", r"\text{se calcula cada término }a\cdot10^n\text{ y se suman}\\"
                                                      r"\text{las posiciones que faltan se completan con }0")),
    "7B-NUM-POT-11": dict(defin=r"\text{notación científica: }a\cdot10^n,\quad1\le a<10"),
    "7B-NUM-POT-12": dict(rec=PASOS, ej=[P(
        r"La distancia de la Tierra al Sol es aproximadamente $150{.}000{.}000$ km. Escríbela en notación científica y "
        r"como descomposición en potencias de $10$.",
        r"Se pide escribir la distancia de dos formas.",
        r"Dato: $150{.}000{.}000$ km.",
        r"Notación científica: la coma se mueve $8$ lugares: $1{,}5\cdot10^8$. Descomposición: $1\cdot10^8+5\cdot10^7$.",
        r"$1{,}5\cdot100{.}000{.}000=150{.}000{.}000$ \checkmark. Es \ro{$1{,}5\cdot10^8$ km}, o \ro{$1\cdot10^8+5\cdot10^7$ km}.")]),
    # ---------------- 8° básico · Enteros: multiplicación y división
    "8B-NUM-ENT-02": dict(rec=("Regla de los signos:", r"(+)\cdot(+)=+\qquad(-)\cdot(-)=+\qquad(+)\cdot(-)=-\qquad(-)\cdot(+)=-"),
                          ej=[r"Con $(-3)$: $2\cdot(-3)=-6$, $1\cdot(-3)=-3$, $0\cdot(-3)=0$; el producto aumenta de $3$ en $3$, "
                              r"entonces $(-1)\cdot(-3)=\ro{3}$ y $(-2)\cdot(-3)=\ro{6}$.",
                              r"Con opuestos: $(-2)\cdot5+(-2)\cdot(-5)=(-2)\cdot\bigl(5+(-5)\bigr)=(-2)\cdot0=0$. Como "
                              r"$(-2)\cdot5=-10$, debe ser $(-2)\cdot(-5)=\ro{10}$."]),
    "8B-NUM-ENT-04": dict(defin=r"\text{cantidad par de factores negativos: }+\qquad\text{cantidad impar: }-"),
    "8B-NUM-ENT-08": dict(defin=r"d\text{ divide a }a\Leftrightarrow a=d\cdot k,\ k\in\mathbb{Z}\\\text{si }d\text{ divide a }a\text{, también }-d\text{ divide a }a"),
    "8B-NUM-ENT-09": dict(rec=PRIORIDAD),
    "8B-NUM-ENT-12": dict(defin=r"\text{sumar }d:\ a,\ a+d,\ a+2d,\ \dots\qquad\text{multiplicar por }r:\ a,\ a\cdot r,\ a\cdot r\cdot r,\ \dots"),
    "8B-NUM-ENT-13": dict(rec=PASOS, ej=[P(
        r"Un submarino está a $120$ m bajo el nivel del mar. Desciende $3$ veces $25$ m y luego asciende $40$ m. "
        r"¿A qué profundidad queda?",
        r"Se pide la posición final del submarino.",
        r"Datos: parte en $-120$ m; baja $3$ veces $25$ m: $3\cdot(-25)$; sube $40$ m: $+40$.",
        r"$-120+3\cdot(-25)+40=-120-75+40=-155$.",
        r"Bajó $75$ y subió $40$: en total $-35$; $-120-35=-155$ \checkmark. Queda a \ro{$155$ m de profundidad}.")]),
    # ---------------- 8° básico · Racionales
    "8B-NUM-RAC-02": dict(rec=("Orden en la recta:", r"\text{más a la derecha, mayor}\\\text{negativo}<0<\text{positivo}\\"
                                                     r"\text{entre negativos, es mayor el de menor valor absoluto}")),
    "8B-NUM-RAC-03": dict(ej=[r"$q=2{,}5=\dfrac{5}{2}$: opuesto $\ro{-\dfrac{5}{2}}$; inverso $\ro{\dfrac{2}{5}}$; "
                              r"valor absoluto $\ro{\dfrac{5}{2}}$."]),
    "8B-NUM-RAC-07": dict(rec=PRIORIDAD),
    "8B-NUM-RAC-08": dict(rec=PASOS, ej=[P(
        r"Una botella tiene $1{,}5$ L de jugo. Se sirven $4$ vasos de $\dfrac{1}{4}$ L cada uno. ¿Qué fracción de la "
        r"botella queda?",
        r"Se pide la fracción del jugo que queda.",
        r"Datos: $1{,}5=\dfrac{3}{2}$ L; se sirven $4\cdot\dfrac{1}{4}$ L.",
        r"Se sirve $4\cdot\dfrac{1}{4}=1$ L; quedan $\dfrac{3}{2}-1=\dfrac{1}{2}$ L; fracción: "
        r"$\dfrac{1}{2}:\dfrac{3}{2}=\dfrac{1}{2}\cdot\dfrac{2}{3}=\dfrac{1}{3}$.",
        r"$\dfrac{1}{3}$ de $\dfrac{3}{2}$ L es $\dfrac{1}{2}$ L \checkmark. Queda \ro{$\dfrac{1}{3}$ de la botella}.")]),
    # ---------------- 8° básico · Potencias
    "8B-NUM-POT-04": dict(defin=r"\text{igual exponente: }a<b\Rightarrow a^n<b^n\qquad\text{igual base }a>1:\ m<n\Rightarrow a^m<a^n"),
    "8B-NUM-POT-09": dict(rec=("Prioridad de las operaciones:",
                               r"\text{1) paréntesis}\\\text{2) potencias}\\"
                               r"\text{3) multiplicaciones y divisiones, de izquierda a derecha}\\\text{4) adiciones y sustracciones}")),
    "8B-NUM-POT-10": dict(defin=r"\text{se parte de }1\text{ y se multiplica por }a\text{ en cada etapa: en la etapa }n\text{ hay }a^n"),
    "8B-NUM-POT-11": dict(rec=PASOS, ej=[P(
        r"Un cubo grande está armado con cubitos iguales: $5$ cubitos en cada arista. ¿Cuántos cubitos tiene en total?",
        r"Se pide la cantidad total de cubitos.",
        r"Datos: $5$ cubitos por arista; el largo, el ancho y el alto son iguales.",
        r"$5\cdot5\cdot5=5^3=125$.",
        r"Cada capa tiene $5^2=25$ cubitos y hay $5$ capas: $25\cdot5=125$ \checkmark. Tiene \ro{$125$ cubitos}.")]),
    # ---------------- 8° básico · Raíz cuadrada
    "8B-NUM-RAIZ-02": dict(defin=r"\text{cuadrado de área }A:\quad\text{lado}=\sqrt{A}"),
    "8B-NUM-RAIZ-06": dict(rec=("Tanteo:", r"\text{1) se ubica }\sqrt{a}\text{ entre dos naturales}\\"
                                           r"\text{2) se elevan al cuadrado décimas hasta encerrar }a\\"
                                           r"\text{3) se elige la décima más cercana}")),
    "8B-NUM-RAIZ-07": dict(defin=r"n^2<a<(n+1)^2\ \Rightarrow\ n<\sqrt{a}<n+1"),
    "8B-NUM-RAIZ-10": dict(rec=("Prioridad de las operaciones:",
                                r"\text{1) paréntesis y lo que está bajo la raíz}\\\text{2) potencias y raíces}\\"
                                r"\text{3) multiplicaciones y divisiones}\\\text{4) adiciones y sustracciones}")),
    "8B-NUM-RAIZ-12": dict(rec=PASOS, ej=[P(
        r"Un patio cuadrado de $64$ m$^2$ se cubre con baldosas cuadradas de $50$ cm de lado. ¿Cuántas baldosas caben en "
        r"cada lado y cuántas se necesitan en total?",
        r"Se pide la cantidad de baldosas por lado y en total.",
        r"Datos: área $64$ m$^2$; baldosa de $0{,}5$ m de lado.",
        r"Lado del patio: $\sqrt{64}=8$ m. Por lado: $8:0{,}5=16$ baldosas. En total: $16^2=256$.",
        r"Cada baldosa cubre $0{,}25$ m$^2$: $256\cdot0{,}25=64$ m$^2$ \checkmark. Caben \ro{$16$ por lado} y se necesitan "
        r"\ro{$256$ baldosas}.")]),
    # ---------------- 8° básico · Variaciones porcentuales
    "8B-NUM-PORC-11": dict(defin=r"\text{variación porcentual}=\dfrac{V_{\text{final}}-V_{\text{inicial}}}{V_{\text{inicial}}}\cdot100\%"),
    "8B-NUM-PORC-12": dict(rec=PASOS, ej=[P(
        r"Un celular cuesta $\$\,200{.}000$. En diciembre sube un $10\%$ y en enero baja un $10\%$. ¿Cuánto cuesta en "
        r"enero? ¿Volvió a su precio original?",
        r"Se pide el precio en enero y compararlo con el original.",
        r"Datos: $\$\,200{.}000$; alza de $10\%$ (factor $1{,}1$); baja de $10\%$ (factor $0{,}9$).",
        r"$200{.}000\cdot1{,}1=220{.}000$; \ $220{.}000\cdot0{,}9=198{.}000$.",
        r"$200{.}000\cdot1{,}1\cdot0{,}9=200{.}000\cdot0{,}99=198{.}000$ \checkmark. Cuesta \ro{$\$\,198{.}000$}: \ro{no} "
        r"vuelve al original, queda $1\%$ más barato.")]),
    # ---------------- 1° medio · Racionales
    "1M-NUM-RAC-06": dict(rec=("Para operar:", r"\text{1) se transforma cada decimal a fracción}\\\text{2) se opera con fracciones}\\"
                                               r"\text{3) se simplifica el resultado}")),
    "1M-NUM-RAC-07": dict(rec=PASOS, ej=[P(
        r"Un ciclista recorre $\dfrac{2}{5}$ de una ruta el primer día y $\dfrac{1}{3}$ el segundo. Si le faltan $24$ km, "
        r"¿cuánto mide la ruta?",
        r"Se pide el largo total de la ruta.",
        r"Datos: recorre $\dfrac{2}{5}$ y $\dfrac{1}{3}$ de la ruta; faltan $24$ km.",
        r"Recorrió $\dfrac{2}{5}+\dfrac{1}{3}=\dfrac{11}{15}$; falta $\dfrac{4}{15}$, que son $24$ km: $\dfrac{1}{15}$ son "
        r"$6$ km y la ruta mide $15\cdot6=90$ km.",
        r"$\dfrac{2}{5}\cdot90=36$, $\dfrac{1}{3}\cdot90=30$ y $36+30+24=90$ \checkmark. La ruta mide \ro{$90$ km}.")]),
    # ---------------- 1° medio · Potencias
    "1M-NUM-POT-03": dict(defin=r"(0{,}a)^n=\left(\dfrac{a}{10}\right)^n=\dfrac{a^n}{10^n}"),
    "1M-NUM-POT-13": dict(rec=PASOS, ej=[P(
        r"Una hoja de $0{,}1$ mm de grosor se dobla por la mitad $5$ veces seguidas. ¿Qué grosor tiene el papel doblado?",
        r"Se pide el grosor final del papel.",
        r"Datos: grosor $0{,}1$ mm; cada doblez duplica el grosor; $5$ dobleces.",
        r"$0{,}1\cdot2^5=0{,}1\cdot32=3{,}2$ mm.",
        r"$0{,}1\to0{,}2\to0{,}4\to0{,}8\to1{,}6\to3{,}2$ \checkmark. Mide \ro{$3{,}2$ mm}.")]),
    # ---------------- 2° medio · Reales
    "2M-NUM-REAL-03": dict(defin=r"\mathbb{I}:\ \text{decimales infinitos no periódicos}\qquad\mathbb{R}=\mathbb{Q}\cup\mathbb{I}"),
    "2M-NUM-REAL-05": dict(rec=("Aproximar:", r"\text{truncamiento: se eliminan las cifras siguientes}\\"
                                              r"\text{redondeo: si la cifra siguiente es }5\text{ o más, se sube la anterior}")),
    "2M-NUM-REAL-06": dict(defin=r"a^2<n<b^2\ \Rightarrow\ a<\sqrt{n}<b\qquad(a,b\ge0)"),
    "2M-NUM-REAL-07": dict(defin=r"\sqrt{a^2+b^2}=\text{hipotenusa del triángulo rectángulo de catetos }a\text{ y }b"),
    "2M-NUM-REAL-08": dict(defin=r"\left(\sqrt{n}\right)^2+1^2=n+1\ \Rightarrow\ \text{nueva hipotenusa}=\sqrt{n+1}"),
    "2M-NUM-REAL-11": dict(rec=("Clausura:", r"\text{racional}+\text{irracional}=\text{irracional}\\"
                                             r"\text{racional}\ (\neq0)\cdot\text{irracional}=\text{irracional}\\"
                                             r"\text{irracional}+\text{irracional},\ \text{irracional}\cdot\text{irracional}:\ "
                                             r"\text{pueden ser racionales}")),
    "2M-NUM-REAL-13": dict(rec=PASOS, ej=[P(
        r"Un triángulo rectángulo tiene catetos de $1$ cm y $3$ cm. ¿Su hipotenusa mide un número racional o irracional? "
        r"Ubícala entre dos décimas.",
        r"Se pide clasificar la hipotenusa y aproximarla.",
        r"Datos: catetos $1$ cm y $3$ cm; teorema de Pitágoras.",
        r"$h=\sqrt{1^2+3^2}=\sqrt{10}$; $10$ no es cuadrado perfecto, es irracional. $3{,}1^2=9{,}61<10<10{,}24=3{,}2^2$.",
        r"$3^2=9<10<16=4^2$, coherente \checkmark. Mide \ro{$\sqrt{10}$ cm, irracional}, entre \ro{$3{,}1$ y $3{,}2$}.")]),
    # ---------------- 2° medio · Raíces enésimas
    "2M-NUM-RAIZ-13": dict(rec=PASOS, ej=[P(
        r"Un cubo tiene $54$ cm$^3$ de volumen. Expresa la medida de su arista en su forma más simple.",
        r"Se pide la arista del cubo en su forma más simple.",
        r"Datos: $V=54$ cm$^3$; $V=a^3$, entonces $a=\sqrt[3]{54}$.",
        r"$54=27\cdot2=3^3\cdot2$: $\sqrt[3]{54}=\sqrt[3]{3^3}\cdot\sqrt[3]{2}=3\sqrt[3]{2}$.",
        r"$\left(3\sqrt[3]{2}\right)^3=27\cdot2=54$ \checkmark. La arista mide \ro{$3\sqrt[3]{2}$ cm}.")]),
    # ---------------- 2° medio · Potencias de exponente racional
    "2M-NUM-POT-06": dict(defin=r"a^{\frac{m}{n}}=\sqrt[n]{a^m}\qquad a^{-\frac{m}{n}}=\dfrac{1}{\sqrt[n]{a^m}}"),
    "2M-NUM-POT-09": dict(rec=("Para comparar:", r"\text{1) se calcula o se aproxima cada potencia}\\"
                                                 r"\text{2) o se escriben con igual base o igual índice}\\"
                                                 r"\text{3) o se elevan ambas al m.c.m. de los índices}")),
    "2M-NUM-POT-11": dict(rec=PASOS, ej=[P(
        r"El volumen de un cubo es $V$ cm$^3$ y su arista mide $V^{\frac{1}{3}}$ cm. Si el volumen es $\dfrac{27}{8}$ cm$^3$, "
        r"¿cuánto mide la arista?",
        r"Se pide la arista del cubo.",
        r"Datos: $V=\dfrac{27}{8}$ cm$^3$; arista $=V^{\frac{1}{3}}$.",
        r"$\left(\dfrac{27}{8}\right)^{\frac{1}{3}}=\dfrac{\sqrt[3]{27}}{\sqrt[3]{8}}=\dfrac{3}{2}$.",
        r"$\left(\dfrac{3}{2}\right)^3=\dfrac{27}{8}$ \checkmark. La arista mide \ro{$\dfrac{3}{2}=1{,}5$ cm}.")]),
    # ---------------- 2° medio · Logaritmos
    "2M-NUM-LOG-02": dict(defin=r"\log_b a=c\Leftrightarrow b^c=a\qquad(b>0,\ b\neq1,\ a>0)"),
    "2M-NUM-LOG-03": dict(defin=r"\log_b\dfrac{1}{b^n}=-n\qquad\log_b\sqrt[n]{b^m}=\dfrac{m}{n}"),
    "2M-NUM-LOG-11": dict(defin=r"b^x=b^y\Leftrightarrow x=y\qquad b^x=a\Leftrightarrow x=\log_b a=\dfrac{\log a}{\log b}"),
    "2M-NUM-LOG-12": dict(rec=PASOS, ej=[P(
        r"Una población de aves crece un $10\%$ cada año. ¿En cuántos años se duplica?",
        r"Se pide cuántos años tarda la población en duplicarse.",
        r"Datos: crece $10\%$ al año, factor $1{,}1$; se busca $x$ tal que $1{,}1^x=2$.",
        r"$x=\log_{1{,}1}2=\dfrac{\log2}{\log1{,}1}\approx\dfrac{0{,}3010}{0{,}0414}\approx7{,}3$.",
        r"$1{,}1^7\approx1{,}95<2<2{,}14\approx1{,}1^8$ \checkmark. Se duplica en \ro{$7{,}3$ años}: al cumplir $8$ años ya "
        r"es más del doble.")]),
    # ---------------- 3° medio · Complejos
    "3M-NUM-COMP-04": dict(defin=r"z=a+bi\ \Leftrightarrow\ (a,b)\qquad\mathrm{Re}(z)=a\ (\text{eje real})\quad"
                                 r"\mathrm{Im}(z)=b\ (\text{eje imaginario})"),
    "3M-NUM-COMP-12": dict(rec=("Para despejar z:", r"a\,z=b\ \Rightarrow\ z=\dfrac{b}{a}=\dfrac{b\cdot\bar a}{a\cdot\bar a}\\"
                                                    r"\text{o bien }z=x+yi\text{ y se igualan las partes reales e imaginarias}")),
    "3M-NUM-COMP-14": dict(rec=PASOS, ej=[P(
        r"Dos fuerzas sobre un objeto se representan con $z_1=2+3i$ y $z_2=4-i$. La fuerza resultante es la suma. "
        r"¿Qué complejo la representa y cuál es su módulo?",
        r"Se pide la fuerza resultante y su módulo.",
        r"Datos: $z_1=2+3i$, $z_2=4-i$; resultante $z=z_1+z_2$; $|a+bi|=\sqrt{a^2+b^2}$.",
        r"$z=(2+4)+(3-1)i=6+2i$; \ $|z|=\sqrt{6^2+2^2}=\sqrt{40}=2\sqrt{10}\approx6{,}32$.",
        r"$(6+2i)-(4-i)=2+3i=z_1$ \checkmark. La resultante es \ro{$6+2i$} y su módulo \ro{$2\sqrt{10}\approx6{,}32$}.")]),
    # ---------------- 4° medio · Matemática financiera
    "4M-NUM-FIN-14": dict(rec=PASOS, ej=[P(
        r"Se depositan $\$\,1{.}000{.}000$ a interés compuesto del $0{,}5\%$ mensual. ¿Cuánto hay después de $12$ meses y "
        r"cuánto interés se ganó?",
        r"Se pide el capital final y el interés ganado.",
        r"Datos: $C_0=1{.}000{.}000$; $i=0{,}005$ mensual; $n=12$ meses.",
        r"$C_{12}=1{.}000{.}000\cdot1{,}005^{12}\approx1{.}000{.}000\cdot1{,}06168=1{.}061{.}678$. Interés: $61{.}678$.",
        r"Con interés simple serían $60{.}000$; el compuesto da un poco más \checkmark. Habrá \ro{$\$\,1{.}061{.}678$} y se "
        r"ganan \ro{$\$\,61{.}678$}.")]),
}


def deshacer(b):
    agregados = b.pop("complemento", [])
    for k in agregados:
        if k == "definicion":
            b["definicion"] = ""
        elif k == "recuadro":
            b["recuadro"] = None
    b["ejemplos"] = [e for e in b["ejemplos"] if e.get("origen") != ORIGEN]


def aplicar(b, c):
    agregados = []
    tiene_def = bool(b.get("definicion") or b.get("recuadro") or b.get("recordemos"))
    if not tiene_def and c.get("defin"):
        b["definicion"] = c["defin"]
        agregados.append("definicion")
    elif not tiene_def and c.get("rec"):
        b["recuadro"] = {"titulo": c["rec"][0], "contenido": c["rec"][1]}
        agregados.append("recuadro")
    for e in c.get("ej", []):
        e = dict(e) if isinstance(e, dict) else {"enunciado": e}
        e.setdefault("resolucion", "")
        e["origen"] = ORIGEN
        b["ejemplos"].append(e)
    if c.get("ej"):
        agregados.append("ejemplos")
    if agregados:
        b["complemento"] = agregados


def main():
    cat = json.load(open(os.path.join(RAIZ, "curriculo", "numeros.json"), encoding="utf-8"))
    usados, n = set(), {"definicion": 0, "recuadro": 0, "ejemplos": 0}
    for cont in cat["contenidos"]:
        ruta = os.path.join(RAIZ, cont["carpeta"], "teoria.json")
        teo = json.load(open(ruta, encoding="utf-8"))
        for b in teo["bloques"]:
            deshacer(b)
            c = C.get(b["subtema"])
            if not c:
                continue
            usados.add(b["subtema"])
            if b.get("tipo") == "problemas":
                assert all(isinstance(e, dict) for e in c.get("ej", [])), b["subtema"]
            aplicar(b, c)
            for k in b.get("complemento", []):
                n[k] += len(c["ej"]) if k == "ejemplos" else 1
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(teo, f, ensure_ascii=False, indent=1)
    sobran = set(C) - usados
    if sobran:
        sys.exit(f"subtemas del complemento que no existen: {sorted(sobran)}")
    print(f"bloques completados: {len(usados)} · definiciones {n['definicion']} · recuadros {n['recuadro']} · "
          f"ejemplos nuevos {n['ejemplos']}")


if __name__ == "__main__":
    main()
