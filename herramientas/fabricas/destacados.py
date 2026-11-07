"""Inserta recuadros ¡Importante! y Observación en las fichas (post-proceso de los .tex).
Clave: (archivo, título exacto del subtema). El recuadro se inserta antes del primer "Ejemplo" o "Ejercicios" del subtema."""
import re

I, O = "importante", "observacion"
N = {
 "ficha_7b_racionales": [
  ("Representaciones de una fracción", I, r"Las partes deben ser \textbf{iguales}. Una figura dividida en partes de distinto tamaño no representa una fracción."),
  ("Simplificación de fracciones", O, r"Simplificar no cambia el valor de la fracción: $\dfrac{36}{45}$ y $\dfrac{4}{5}$ representan la misma cantidad."),
  ("Comparación y orden de fracciones", I, r"Con igual numerador, es \textbf{mayor} la de \textbf{menor} denominador: $\dfrac{5}{6}>\dfrac{5}{8}$."),
  ("Adición y sustracción de fracciones", I, r"\textbf{Nunca} se suman numeradores con numeradores y denominadores con denominadores: $\dfrac12+\dfrac13\neq\dfrac25$."),
  ("Multiplicación de fracciones", O, r"Al multiplicar por una fracción menor que $1$ el resultado es \textbf{menor} que el otro factor: ``$\dfrac{3}{4}$ de'' significa multiplicar."),
  ("División de fracciones", I, r"Se invierte \textbf{solo el divisor} (la segunda fracción), nunca la primera."),
  ("Operaciones con decimales", O, r"En la multiplicación de decimales \textbf{no} se alinean las comas; se cuentan las cifras decimales de ambos factores."),
 ],
 "ficha_8b_racionales": [
  ("Orden en la recta numérica", I, r"Entre dos negativos es mayor el que está más cerca del cero: $-\dfrac{2}{3}>-\dfrac{3}{4}$."),
  ("Opuesto, inverso multiplicativo y valor absoluto", O, r"No confundir: el opuesto cambia el \textbf{signo}; el inverso \textbf{da vuelta} la fracción y conserva el signo."),
  ("Multiplicación de racionales", I, r"Cuenta los factores negativos: cantidad \textbf{par} $\Rightarrow$ positivo; \textbf{impar} $\Rightarrow$ negativo."),
  ("División de racionales", O, r"El inverso de un número negativo también es negativo: el inverso de $-\dfrac{3}{5}$ es $-\dfrac{5}{3}$."),
 ],
 "ficha_1m_racionales": [
  ("Operaciones combinadas", I, r"Un signo $-$ delante de un paréntesis cambia el signo de \textbf{todo} su resultado."),
  ("Transformación de decimal a fracción", I, r"En el semiperiódico se resta \textbf{todo lo que está antes del período}, no solo la parte entera: $2{,}3\overline{1}=\dfrac{231-23}{90}$."),
  ("Operatoria con decimales periódicos", O, r"$0{,}\overline{9}=1$: no es ``casi'' $1$, es exactamente $1$."),
 ],
 "ficha_7b_enteros": [
  ("Números enteros en la recta numérica", I, r"$-10<-3$ aunque $10>3$: en los negativos, mientras más lejos del cero, \textbf{menor} es el número."),
  ("Sustracción de números enteros", I, r"Restar un negativo es \textbf{sumar}: $9-(-5)=9+5$."),
  ("Operaciones combinadas con paréntesis", O, r"Un signo $-$ antes de un paréntesis equivale a multiplicar por $-1$: $-(6-11)=-(-5)=5$."),
  ("Los números enteros en contexto", O, r"El $0$ no siempre significa ``nada'': es el \textbf{punto de referencia}. $0\,^\circ$C es una temperatura y el nivel del mar es una altura."),
  ("Distancia entre dos enteros", I, r"La distancia \textbf{nunca es negativa}: entre $-4$ y $3$ hay $7$ unidades, no $-7$."),
  ("Propiedades de la adición", O, r"La sustracción \textbf{no} es conmutativa: $5-8=-3$, pero $8-5=3$."),
  ("La sustracción como variación o diferencia", I, r"Siempre \textbf{final menos inicial}. Si se resta al revés, la variación queda con el signo cambiado."),
 ],
 "ficha_7b_divisibilidad": [
  ("Números primos y descomposición en factores primos", I, r"El $1$ \textbf{no es primo}: tiene un solo divisor. El $2$ es el único primo par."),
  ("MCD y m.c.m. mediante tabla", O, r"El \textbf{MCD} sirve para \textbf{repartir} en partes iguales lo más grandes posible; el \textbf{m.c.m.} para encontrar cuándo \textbf{coinciden} eventos que se repiten."),
  ("Criterios de divisibilidad por 4, 6 y 8", I, r"Ser divisible por $2$ y por $4$ \textbf{no} asegura ser divisible por $8$: $12$ es divisible por $2$ y por $4$, pero no por $8$."),
  ("MCD y m.c.m. con descomposición en factores primos", I, r"MCD: primos \textbf{comunes} con el \textbf{menor} exponente. m.c.m.: \textbf{todos} los primos con el \textbf{mayor} exponente. No se deben intercambiar."),
  ("Números primos entre sí", O, r"Dos números pueden ser primos entre sí sin ser primos: $8$ y $9$ son compuestos y su MCD es $1$."),
 ],
 "ficha_8b_enteros": [
  ("Multiplicación de números enteros", I, r"La regla de los signos es para \textbf{multiplicar y dividir}. En la suma, $(-3)+(-5)=-8$ es negativo."),
  ("División de números enteros", I, r"La división por cero \textbf{no está definida}: ningún número multiplicado por $0$ da un número distinto de $0$."),
  ("Signo de un producto de varios factores", O, r"Se cuentan solo los factores \textbf{negativos}: los positivos no cambian el signo del producto."),
  ("El signo menos delante de un paréntesis", I, r"El signo $-$ cambia el signo de \textbf{todos} los términos del paréntesis, no solo del primero: $-(4-9)=-4+9$."),
  ("Promedio de números enteros", O, r"Los negativos se suman con su signo: el promedio de $-6$ y $4$ es $-1$, no $5$."),
 ],
 "ficha_7b_potencias10": [
  ("Términos de una potencia", I, r"$10^3$ \textbf{no} es $10\cdot3=30$: es $10\cdot10\cdot10=1{.}000$. El exponente cuenta factores, no multiplica."),
  ("El exponente cero", I, r"$10^0=1$, no $0$. Lo justifica el patrón: cada vez que el exponente baja en $1$, se divide por $10$."),
  ("Descomposición con potencias de 10", O, r"Las cifras $0$ no aportan término: en $40{.}206$ no aparecen $10^3$ ni $10^1$."),
  ("Multiplicación y división de potencias de base 10", O, r"Contar ceros explica las reglas: $10^3\cdot10^2$ tiene $3+2$ ceros y $10^7:10^4$ tiene $7-4$ ceros."),
  ("Notación científica", I, r"El número que acompaña a la potencia debe ser mayor o igual que $1$ y menor que $10$: $38\cdot10^3$ no está en notación científica."),
 ],
 "ficha_8b_potencias": [
  ("La potencia como multiplicación iterada", I, r"$5^2=5\cdot5=25$, \textbf{no} $5\cdot2=10$."),
  ("Comparación de potencias", O, r"Bases y exponentes distintos pueden dar el mismo valor: $2^4=4^2=16$."),
  ("Multiplicación de potencias de igual base", I, r"$2^3\cdot2^2=2^5$, \textbf{no} $4^5$: la base se conserva. Y $2^3+2^2$ \textbf{no} se puede reducir a una potencia."),
  ("División de potencias de igual base", O, r"Las propiedades sirven solo con \textbf{igual base} o \textbf{igual exponente}: $2^3:3^2$ no se simplifica."),
  ("Operaciones combinadas con potencias", I, r"$2\cdot5^2=50$ pero $(2\cdot5)^2=100$: el exponente afecta solo a lo que está inmediatamente antes, salvo que haya paréntesis."),
 ],
 "ficha_1m_potencias": [
  ("Potencias de base entera", I, r"$-3^2=-9$ pero $(-3)^2=9$: el paréntesis indica que el signo también se eleva."),
  ("Exponente negativo", I, r"Un exponente negativo \textbf{no} hace negativo el resultado: $2^{-3}=\dfrac18>0$."),
  ("Potencia de una potencia", O, r"$(2^3)^2=2^6$ pero $2^{3^2}=2^9$: el orden de los exponentes importa."),
  ("Reducción de expresiones con potencias", O, r"$(a+b)^2\neq a^2+b^2$: las potencias no se distribuyen sobre la suma."),
  ("Notación científica", I, r"Un exponente negativo en $10^{-n}$ indica un número \textbf{pequeño}, no negativo: $3\cdot10^{-4}=0{,}0003$."),
 ],
 "ficha_2m_potencias_racionales": [
  ("Raíz enésima", I, r"Con índice par y radicando negativo la raíz \textbf{no existe} en $\mathbb{R}$; con índice impar sí existe y es negativa."),
  ("Exponente racional", I, r"El denominador del exponente es el \textbf{índice} de la raíz: $a^{\frac{m}{n}}=\sqrt[n]{a^m}$. Conviene sacar la raíz primero para trabajar con números más pequeños."),
  ("Exponente racional negativo", O, r"$a^{-\frac{m}{n}}$ es positivo si $a>0$: el signo del exponente indica inverso, no cambia el signo."),
  ("Propiedades con exponente racional", O, r"Las bases deben ser positivas para usar estas propiedades sin restricciones."),
  ("Ecuaciones con potencias de exponente racional", I, r"Para despejar se eleva al \textbf{inverso} del exponente, no se divide: $x^{\frac23}=9\Rightarrow x=9^{\frac32}$."),
 ],
 "ficha_8b_raiz_cuadrada": [
  ("Cuadrados perfectos", O, r"La última cifra de un cuadrado perfecto solo puede ser $0,1,4,5,6$ o $9$."),
  ("La raíz cuadrada como operación inversa", I, r"$\sqrt{81}=9$ (no $\pm9$): la raíz cuadrada de un número es siempre \textbf{no negativa}."),
  ("Estimación de raíces no exactas", O, r"La raíz queda más cerca del natural cuyo cuadrado está más cerca: $\sqrt{99}\approx10$ porque $99$ está muy cerca de $100$."),
  ("Propiedades de la raíz cuadrada", I, r"$\sqrt{9+16}=5$, pero $\sqrt9+\sqrt{16}=7$: la raíz \textbf{no} se distribuye en la suma."),
 ],
 "ficha_2m_raices": [
  ("Raíz de una potencia", I, r"$\sqrt{x^2}=|x|$, no siempre $x$: $\sqrt{(-5)^2}=5$."),
  ("Descomposición (simplificación) de raíces", O, r"Conviene buscar el \textbf{mayor} factor que sea potencia del índice; si no, hay que simplificar de nuevo."),
  ("Adición y sustracción de raíces", I, r"Solo se suman raíces \textbf{semejantes}: $\sqrt2+\sqrt3\neq\sqrt5$. Simplifica antes de decidir."),
  ("Multiplicación de expresiones con raíces", I, r"$(\sqrt a+\sqrt b)^2\neq a+b$: falta el doble producto $2\sqrt{ab}$."),
  ("Racionalización con binomios", O, r"Para binomios se amplifica por el \textbf{conjugado}: $(a-b)(a+b)=a^2-b^2$ elimina la raíz."),
 ],
 "ficha_2m_reales": [
  ("Conjuntos numéricos", O, r"Un número puede pertenecer a varios conjuntos a la vez: $5\in\mathbb{N}\subset\mathbb{Z}\subset\mathbb{Q}\subset\mathbb{R}$. Pero ningún número es a la vez racional e irracional."),
  ("Números irracionales", I, r"No todo número con raíz es irracional: $\sqrt{16}=4$ y $\sqrt{0{,}25}=0{,}5$ son racionales."),
  ("Aproximación de irracionales", O, r"$3{,}14$ y $\dfrac{22}{7}$ son \textbf{aproximaciones} de $\pi$, no su valor exacto."),
  ("Operaciones y clausura", I, r"Racional $\times$ irracional (distinto de $0$) es irracional, pero irracional $\times$ irracional \textbf{puede} ser racional: $\sqrt2\cdot\sqrt2=2$."),
  ("Cálculos con aproximaciones y error", O, r"Al multiplicar una aproximación por un número grande, el error también se multiplica: redondea solo al final."),
 ],
 "ficha_2m_logaritmos": [
  ("Relación entre potencias y logaritmos", O, r"Un logaritmo \textbf{es un exponente}: $\log_b a$ responde ``¿a qué exponente elevo $b$ para obtener $a$?''."),
  ("Existencia y casos especiales", I, r"El logaritmo solo existe para argumentos \textbf{positivos} y base positiva distinta de $1$: $\log_2(-8)$ no existe en $\mathbb{R}$."),
  ("Logaritmo de un producto", I, r"$\log(x+y)\neq\log x+\log y$. La suma de logaritmos corresponde al logaritmo de un \textbf{producto}."),
  ("Logaritmo de una potencia y de una raíz", I, r"$\log x^2=2\log x$, pero $(\log x)^2\neq2\log x$."),
  ("Cambio de base", O, r"$\dfrac{\log a}{\log b}\neq\log\dfrac{a}{b}$: el cociente de logaritmos \textbf{no} es el logaritmo del cociente."),
 ],
 "ficha_7b_porcentajes": [
  ("Representación de porcentajes", O, r"El total siempre es el $100\%$: si se conoce lo pintado, lo que falta es $100\%$ menos ese porcentaje."),
  ("Cálculo mental de porcentajes", O, r"El $10\%$ se obtiene corriendo la coma un lugar a la izquierda; desde ahí se calculan mentalmente $5\%$, $20\%$, $30\%$\dots"),
  ("Cálculo del total", I, r"El porcentaje siempre se refiere a un \textbf{total}. Identifica primero cuál es el $100\%$."),
  ("Porcentajes mayores que $100\\%$ y menores que $1\\%$", I, r"$0{,}5\%$ \textbf{no} es la mitad del total: es la mitad del $1\%$."),
  ("Comparación de porcentajes", O, r"El $a\%$ de $b$ es igual al $b\%$ de $a$: $30\%$ de $50=50\%$ de $30$."),
 ],
 "ficha_8b_variacion_porcentual": [
  ("Disminuciones porcentuales", O, r"Un descuento de $15\%$ deja el $85\%$: multiplicar por $0{,}85$ ahorra un paso."),
  ("Variación porcentual entre dos valores", I, r"Se divide por el valor \textbf{inicial}: de $600$ a $800$ es $+33{,}3\%$, pero de $800$ a $600$ es $-25\%$."),
  ("Cálculo del valor inicial", I, r"Para volver al valor inicial se \textbf{divide} por el factor; restar el porcentaje al valor final da un resultado incorrecto."),
  ("IVA", O, r"Para obtener el neto se \textbf{divide} por $1{,}19$; restar el $19\%$ del total da un resultado incorrecto."),
  ("Variaciones sucesivas", I, r"Subir $10\%$ y luego bajar $10\%$ \textbf{no} deja el precio igual: $1{,}1\cdot0{,}9=0{,}99$."),
 ],
 "ficha_4m_financiera": [
  ("Interés simple y compuesto", I, r"En el compuesto se gana interés \textbf{sobre los intereses}; por eso crece de forma exponencial."),
  ("Tasas equivalentes y tasa efectiva anual", I, r"$1\%$ mensual \textbf{no} equivale a $12\%$ anual compuesto, sino a $12{,}68\%$: no se multiplica la tasa por $12$."),
  ("Valor presente", O, r"Un peso hoy vale más que un peso mañana: para comparar montos en fechas distintas se llevan a la misma fecha."),
  ("Créditos en cuotas fijas", I, r"Compara siempre el \textbf{costo total} ($n\cdot$cuota) y no solo el valor de la cuota."),
  ("Inflación, IPC y UF", O, r"Una ganancia nominal puede ser una pérdida \textbf{real} si la inflación es mayor que la tasa obtenida."),
 ],
 "ficha_3m_complejos": [
  ("La unidad imaginaria", I, r"$\sqrt{-4}\cdot\sqrt{-9}\neq\sqrt{36}$. Primero se escribe con $i$: $2i\cdot3i=6i^2=-6$."),
  ("Multiplicación por un real y por $i$", O, r"Multiplicar por $i$ rota $90^\circ$; por $i^2=-1$, $180^\circ$; por $i^4=1$, vuelve al inicio."),
  ("Multiplicación", I, r"$(a+bi)^2\neq a^2+b^2i^2$: hay que desarrollar el cuadrado de binomio completo."),
  ("Conjugado", O, r"$z\cdot\bar z$ siempre es un número \textbf{real} y no negativo: es $|z|^2$."),
  ("División", I, r"Se amplifica por el conjugado del \textbf{denominador}, no del numerador."),
 ],
}

total = 0
for archivo, notas in N.items():
    p = f"../../salida/fabricas/{archivo}.tex"
    s = open(p).read()
    s = re.sub(r"\\(importante|observacion)\{.*?\}\n(?=)", "", s) if False else s
    for titulo, tipo, texto in notas:
        key = f"\\item \\textbf{{{titulo}:}}"
        i = s.find(key)
        if i < 0:
            print("NO ENCONTRADO:", archivo, titulo); continue
        if f"%%DEST:{titulo}\n" in s:
            continue
        j = min([k for k in (s.find(r"\textbf{Ejemplo:}", i), s.find(r"\textbf{Ejercicios:}", i)) if k > 0])
        s = s[:j] + f"%%DEST:{titulo}\n\\{tipo}{{{texto}}}\n" + s[j:]
        total += 1
    open(p, "w").write(s)
print("recuadros insertados:", total)
