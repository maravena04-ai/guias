"""Datos de evaluaciones_docente.py: las preguntas de alternativas de las evaluaciones de marcelo.

Q(cod, sub, dif, hab, enunciado, alternativas, k, errores, ...):
  k        índice (0 a 3) de la alternativa correcta; errores lleva "" en esa posición.
  v, ans   valor de cada alternativa y cálculo del enunciado (cálculo numérico), para comprobar la clave.
  ok       condición calculada aparte (para orden, afirmaciones I-II-III, etc.).
  fijo     no mover la clave (alternativas tipo «Solo I», «Solo I y II»… van en su orden).
  nota     corrección hecha a la pregunta original (queda en revision.obs).
"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as Fr
from math import isqrt, log10

PREGUNTAS = []
FIGS = {}  # figuras propias de estas preguntas: <contenido>-DOCnnn -> TikZ


def fig(cod, tikz):
    """Registra una figura y devuelve la marca para el enunciado (en una línea aparte, como en las fábricas)."""
    for k, v in FIGS.items():
        if v == tikz and k.startswith(cod + "-DOC"):
            return f"\\\\[[fig:{k}]]"
    n = sum(1 for k in FIGS if k.startswith(cod + "-DOC")) + 1
    k = f"{cod}-DOC{n:03d}"
    FIGS[k] = tikz
    return f"\\\\[[fig:{k}]]"

A = "Evaluación N°1 Números enteros, 7° básico"
B = "Evaluación N°1 Números enteros, 8° básico"
C = "Evaluación N°1 Números racionales, 1° medio"
D = "Evaluación N°1 Números reales, 4° medio"
E = "Evaluación N°1 Números reales, 3° medio"
L = "Evaluación N°3 Logaritmos, 2° medio"
G = "Evaluación sumativa Potencias y raíces, 2° medio"
H = "Evaluación N°2 Potencias, 1° medio"
F = "Ficha de trabajo N°2 Raíces, 4° medio"

RP, MO, RE, AR = "Resolver problemas", "Modelar", "Representar", "Argumentar"
COMB = "¿Cuál(es) de las siguientes afirmaciones es (son) verdadera(s)?"


def Q(cod, sub, dif, hab, en, alts, k, err, fuente, **kw):
    PREGUNTAS.append(dict(cod=cod, sub=sub, dif=dif, hab=hab, en=en, alts=alts, k=k, err=err, fuente=fuente, **kw))


def afirm(*lineas):
    return "".join(f"\\newline {r}) {t}" for r, t in zip(("I", "II", "III"), lineas))


def combo(verdad, alts):
    """Índice de la alternativa tipo «Solo I y III» que corresponde a las afirmaciones verdaderas."""
    rom = ["I", "II", "III"]
    sel = [rom[i] for i, x in enumerate(verdad) if x]
    for i, a in enumerate(alts):
        t = a.replace("Sólo", "Solo")
        if t == "I, II y III" and len(sel) == 3:
            return i
        if t.startswith("Solo ") and t[5:].replace(" y ", ",").split(",") == sel:
            return i
        if t.startswith("Ninguna") and not sel:
            return i
    raise ValueError(verdad)


# =====================================================================================================
# 7° básico, números enteros (adición y sustracción)
# =====================================================================================================
E7, E8 = "7B-NUM-ENT", "8B-NUM-ENT"

Q(E8, "07", "B", AR, "¿Cuál de las siguientes igualdades representa la propiedad del neutro multiplicativo en los "
  "números enteros?",
  ["$a+0=a$", "$a\\cdot 1=a$", "$a+(-a)=0$", "$a\\cdot 0=0$"], 1,
  ["confunde con el neutro aditivo", "", "confunde con el inverso aditivo",
   "confunde con la multiplicación por cero"], A, manual=True)

Q(E7, "05", "M", RP, "El antecesor de un número entero es $-12$. ¿Cuál es la suma entre ese número y su sucesor?",
  ["$23$", "$-21$", "$-25$", "$-23$"], 1,
  ["ignora los signos", "", "toma el número como $-12$ y su antecesor", "suma $-12$ con el número"], A,
  v=["23", "-21", "-25", "-23"], ans="(-12+1)+(-12+2)")

Q(E7, "02", "M", RP, "Sean $b=-6$ y $d=4$. Si $a=b-d$ y $c=b+d$, ¿cuál es el orden correcto, de menor a mayor, de "
  "$a$, $b$, $c$ y $d$?",
  ["$a<c<b<d$", "$a<b<c<d$", "$b<a<c<d$", "$a<b<d<c$"], 1,
  ["ordena $-2$ y $-6$ por su valor absoluto", "", "calcula $a=-6+4$", "calcula $c=6+4$"], A,
  ok=sorted([("a", -10), ("b", -6), ("c", -2), ("d", 4)], key=lambda t: t[1]) == [("a", -10), ("b", -6), ("c", -2), ("d", 4)])

Q(E7, "02", "B", RP, "¿Cuál de las siguientes comparaciones es verdadera?",
  ["$-8<-3$", "$0<-2$", "$-4<-9$", "$-1<-6$"], 0,
  ["", "cree que los negativos son mayores que $0$", "compara los valores absolutos",
   "compara los valores absolutos"], A, ok=(-8 < -3) and not (0 < -2) and not (-4 < -9) and not (-1 < -6))

Q(E8, "06", "M", RP, "Al dividir un número entero por $-4$ se obtiene $7$. Si al número buscado se le suma $10$, "
  "¿qué resultado se obtiene?",
  ["$38$", "$-38$", "$-18$", "$18$"], 2,
  ["toma el número como $28$", "resta $10$ a $-28$", "", "cambia el signo del resultado"], A,
  v=["38", "-38", "-18", "18"], ans="7*(-4)+10")

Q(E8, "04", "M", AR, "Un número entero $m$ es negativo y otro número entero $n$ es positivo. Si se calcula "
  "$m\\cdot n\\cdot(-5)$, ¿qué signo tendrá necesariamente el resultado?",
  ["No se puede determinar.", "Positivo, porque intervienen dos factores negativos.",
   "Negativo, porque hay un número negativo.", "Depende de cuál número tenga mayor valor absoluto."], 1,
  ["cree que faltan datos", "", "cree que basta un factor negativo",
   "confunde la regla de la adición con la de la multiplicación"], A, ok=(-2) * 3 * (-5) > 0)

Q(E8, "09", "M", AR, "Un estudiante resuelve $18:(-3)+2(5-8)$ así: Paso 1: $18:(-3)+2(-3)$; Paso 2: $-6+2(-3)$; "
  "Paso 3: $-6+6$; Paso 4: $0$. ¿En qué paso aparece el primer error?",
  ["En el paso 3, porque $2(-3)=-6$.", "En el paso 4, porque $-6+6=-12$.", "En el paso 2, porque $18:(-3)=6$.",
   "No hay error; el resultado es $0$."], 0,
  ["", "no detecta el error del paso 3", "aplica mal la regla de los signos en la división",
   "no revisa el signo de $2(-3)$"], A, ok=18 // -3 + 2 * (5 - 8) == -12)

Q(E8, "09", "M", RP, "¿Cuál es el resultado de $4-3(-2+5)+18:(-6)$?",
  ["$14$", "$2$", "$-8$", "$0$"], 2,
  ["cambia el signo de los dos términos", "olvida el signo de la división", "", "resta $4-3$ antes de multiplicar"],
  A, v=["14", "2", "-8", "0"], ans="4-3*(-2+5)+R(18,-6)")

Q(E8, "09", "M", RP, "¿Cuál es el resultado de $2\\left[7-3(-2)\\right]-24:(-4)$?",
  ["$32$", "$14$", "$20$", "$8$"], 0,
  ["", "resuelve el corchete como $7-6$ y resta $6$", "olvida el signo de $24:(-4)$",
   "calcula $-3(-2)=-6$"], A, v=["32", "14", "20", "8"], ans="2*(7-3*(-2))-R(24,-4)")

Q(E8, "09", "A", RP, "¿Cuál es el resultado de $5-2\\left[3-4(-2+5)\\right]+(-36):6$?",
  ["$29$", "$5$", "$17$", "$-19$"], 2,
  ["suma $6$ en vez de restarlo", "resuelve $3-4\\cdot 3$ como $-1\\cdot 3$", "",
   "multiplica $-2\\cdot(-9)$ como $-18$"], A, v=["29", "5", "17", "-19"], ans="5-2*(3-4*(-2+5))+R(-36,6)")

Q(E7, "13", "B", MO, "A las 6:00 la temperatura era de $-6\\,^\\circ$C. Durante la mañana aumentó $9\\,^\\circ$C y, "
  "por la tarde, disminuyó $4\\,^\\circ$C. ¿Cuál fue la temperatura final?",
  ["$1\\,^\\circ$C", "$-1\\,^\\circ$C", "$7\\,^\\circ$C", "$11\\,^\\circ$C"], 1,
  ["calcula $6-9+4$", "", "suma la baja en vez de restarla", "ignora el signo de $-6$"], A, v=["1", "-1", "7", "11"], ans="-6+9-4")

Q(E7, "13", "B", MO, "En un edificio el nivel de acceso es el piso $0$ y los subterráneos se numeran con enteros "
  "negativos. Un ascensor parte en el piso $-2$, sube $7$ pisos, baja $5$ y luego sube $3$. ¿En qué piso termina?",
  ["Piso $3$", "Piso $0$", "Piso $-3$", "Piso $7$"], 0,
  ["", "olvida la última subida", "invierte los sentidos de los movimientos", "parte desde el piso $2$"], A,
  v=["3", "0", "-3", "7"], ans="-2+7-5+3")

Q(E7, "13", "B", MO, "Un submarino está a $45$ m bajo el nivel del mar. Asciende $18$ m y luego desciende $12$ m. "
  "¿Cuál es su posición final respecto del nivel del mar?",
  ["$39$ m sobre el nivel del mar", "$51$ m bajo el nivel del mar", "$39$ m bajo el nivel del mar",
   "$75$ m bajo el nivel del mar"], 2,
  ["olvida el signo del resultado", "invierte el ascenso y el descenso", "", "trata el ascenso como descenso"], A,
  v=["39", "-51", "-39", "-75"], ans="-45+18-12")

Q(E8, "13", "M", MO, "En un videojuego, una persona comienza con $8$ puntos. Gana $3$ puntos por cada respuesta "
  "correcta y pierde $2$ por cada incorrecta. Si tiene $5$ correctas y $4$ incorrectas, ¿con cuántos puntos termina?",
  ["$31$", "$15$", "$9$", "$23$"], 1,
  ["suma los puntos perdidos", "", "multiplica $3$ por $4$ y $2$ por $5$", "olvida descontar los puntos perdidos"],
  A, v=["31", "15", "9", "23"], ans="8+3*5-2*4")

Q(E7, "09", "M", MO, "Un avión vuela a $1{.}250$ m sobre el nivel del mar y, en la misma vertical, un submarino está "
  "a $380$ m bajo el nivel del mar. ¿Qué distancia vertical los separa?",
  ["$1{.}630$ m", "$1{.}250$ m", "$870$ m", "$380$ m"], 0,
  ["", "considera solo la altura del avión", "resta las cantidades sin considerar los signos",
   "considera solo la profundidad"], A, v=["1630", "1250", "870", "380"], ans="1250-(-380)")

Q(E7, "13", "B", MO, "En una competencia, Gonzalo obtuvo $6$ puntos en la primera ronda, perdió $11$ en la segunda y "
  "ganó $3$ en la tercera. ¿Con cuántos puntos termina?",
  ["$2$ puntos", "$-8$ puntos", "$-2$ puntos", "$20$ puntos"], 2,
  ["olvida el signo del resultado", "resta los $3$ puntos ganados", "", "suma todos los valores"], A,
  v=["2", "-8", "-2", "20"], ans="6-11+3")

Q(E7, "04", "B", RE, "En una recta numérica, los puntos $A$ y $B$ representan a $-7$ y $2$, respectivamente. "
  "¿Cuál es la distancia entre ambos puntos?",
  ["$9$", "$14$", "$5$", "$-9$"], 0,
  ["", "multiplica los valores absolutos", "resta los valores absolutos", "da una distancia negativa"], A,
  v=["9", "14", "5", "-9"], ans="Abs(2-(-7))")

Q(E7, "08", "B", RP, "¿Cuál de las siguientes expresiones es equivalente a $12-(-5)$?",
  ["$-12+5$", "$12+5$", "$12-5$", "$-12-5$"], 1,
  ["cambia el signo del minuendo", "", "ignora el signo del sustraendo", "cambia el signo de los dos números"], A,
  v=["-12+5", "12+5", "12-5", "-12-5"], ans="12-(-5)")

Q(E7, "13", "B", MO, "Durante una excursión, un grupo está a $120$ m sobre el nivel del mar. Luego desciende $185$ m. "
  "¿Cuál es su nueva posición respecto del nivel del mar?",
  ["$65$ m bajo el nivel del mar", "$305$ m bajo el nivel del mar", "$65$ m sobre el nivel del mar",
   "$305$ m sobre el nivel del mar"], 0,
  ["", "suma las cantidades", "olvida el signo del resultado", "trata el descenso como ascenso"], A,
  v=["-65", "-305", "65", "305"], ans="120-185")

Q(E7, "02", "B", RE, "¿Cuál alternativa presenta los números $-3$, $7$, $-10$, $0$ y $5$ ordenados de manera "
  "decreciente?",
  ["$5,\\ 7,\\ 0,\\ -3,\\ -10$", "$-10,\\ -3,\\ 0,\\ 5,\\ 7$", "$7,\\ 5,\\ 0,\\ -3,\\ -10$",
   "$7,\\ 5,\\ 0,\\ -10,\\ -3$"], 2,
  ["se equivoca al ordenar los positivos", "ordena de forma creciente", "",
   "ordena los negativos por su valor absoluto"], A, ok=sorted([-3, 7, -10, 0, 5], reverse=True) == [7, 5, 0, -3, -10])

Q(E8, "07", "M", AR, "¿Cuál de las siguientes afirmaciones describe correctamente una propiedad de clausura en los "
  "números enteros?",
  ["La suma de dos enteros siempre es un número entero.",
   "Todo entero distinto de cero tiene inverso multiplicativo entero.",
   "El cociente de dos enteros siempre es un número entero.",
   "La diferencia de dos enteros siempre es un número natural."], 0,
  ["", "el inverso de $2$ es $\\dfrac{1}{2}$, que no es entero", "$1:2$ no es entero", "$2-5=-3$ no es natural"],
  A, manual=True)

Q(E7, "06", "B", RE, "Un punto parte desde $-3$ en la recta numérica y se desplaza $5$ unidades hacia la izquierda. "
  "¿En qué número termina?",
  ["$-2$", "$-8$", "$8$", "$2$"], 1,
  ["calcula $5-3$ y cambia el signo", "", "ignora el signo", "se desplaza hacia la derecha"], A,
  v=["-2", "-8", "8", "2"], ans="-3-5")

Q(E8, "09", "M", RP, "¿Cuál es el opuesto aditivo del resultado de $\\left|-8+3\\cdot 2\\right|$?",
  ["$14$", "$-2$", "$-14$", "$2$"], 1,
  ["suma $8+6$", "", "suma $8+6$ y cambia el signo", "da el resultado sin calcular el opuesto"], A,
  v=["14", "-2", "-14", "2"], ans="-Abs(-8+3*2)")

Q(E7, "03", "B", RE, "Sean $p=-4$ y $q=6$. ¿Cuál de las siguientes afirmaciones es correcta?",
  ["Ambos están a la misma distancia del cero.", "$p$ está más lejos del cero que $q$.",
   "$q$ está más lejos del cero que $p$.", "No se pueden comparar, porque tienen distinto signo."], 2,
  ["confunde distancia con signo", "cree que el negativo está más lejos", "",
   "cree que el signo impide comparar distancias"], A, ok=abs(6) > abs(-4))

Q(E7, "09", "M", MO, "Las temperaturas registradas durante cuatro días fueron $-5\\,^\\circ$C, $3\\,^\\circ$C, "
  "$-8\\,^\\circ$C y $1\\,^\\circ$C. ¿Cuál es la diferencia entre la mayor y la menor temperatura?",
  ["$10\\,^\\circ$C", "$8\\,^\\circ$C", "$11\\,^\\circ$C", "$5\\,^\\circ$C"], 2,
  ["toma $-5$ como la menor", "toma $-8$ y $0$", "", "resta los valores absolutos"], A,
  v=["10", "8", "11", "5"], ans="3-(-8)")

Q(E7, "13", "M", MO, "La suma de tres números enteros consecutivos es $-15$. ¿Cuál es el menor de ellos?",
  ["$-3$", "$-6$", "$-5$", "$-4$"], 1,
  ["divide $-15$ por $5$", "", "da el número del medio", "da el mayor"], A,
  v=["-3", "-6", "-5", "-4"], ans="(-15-3)/3")

Q(E7, "02", "B", AR, "Martina afirma que $-12>-7$ porque $12>7$. ¿Qué explicación corrige su razonamiento?",
  ["Entre dos negativos, el más cercano a cero es el mayor; por eso $-12<-7$.",
   "El valor absoluto determina directamente cuál entero es mayor.",
   "Los números negativos siempre son iguales entre sí.",
   "Su razonamiento es correcto, porque $12$ tiene más cifras que $7$."], 0,
  ["", "es justamente el error de Martina", "confunde la comparación", "valida el error"], A, ok=-12 < -7)

Q(E7, "13", "B", MO, "En una cámara de conservación la temperatura inicial es $-3\\,^\\circ$C. Luego disminuye "
  "$5\\,^\\circ$C y después aumenta $4\\,^\\circ$C. ¿Cuál es la temperatura final?",
  ["$6\\,^\\circ$C", "$4\\,^\\circ$C", "$-4\\,^\\circ$C", "$-12\\,^\\circ$C"], 2,
  ["ignora el signo de $-3$ e invierte los cambios", "olvida el signo del resultado", "",
   "trata el aumento como disminución"], A, v=["6", "4", "-4", "-12"], ans="-3-5+4")

Q(E7, "09", "M", MO, "En un torneo, un equipo tenía una diferencia de goles acumulada de $-7$. Después de una nueva "
  "ronda, su diferencia disminuyó en $5$. ¿Cuál es la nueva diferencia acumulada?",
  ["$12$", "$-12$", "$-2$", "$2$"], 1,
  ["olvida el signo", "", "suma $5$ en vez de restar", "suma $5$ e ignora el signo"], A,
  v=["12", "-12", "-2", "2"], ans="-7-5")

Q(E7, "01", "B", RE, "¿Cuál de las siguientes situaciones se representa con un número entero negativo?",
  ["Una deuda de $\\$\\,25{.}000$.", "Un ascenso de $12$ metros.", "Un depósito de $\\$\\,18{.}000$ en el banco.",
   "Una temperatura de $5\\,^\\circ$C sobre cero."], 0,
  ["", "un ascenso es positivo", "un depósito es positivo", "sobre cero es positivo"], A, manual=True)

# =====================================================================================================
# 8° básico, números enteros (evaluación de 5 alternativas, ajustada a 4)
# =====================================================================================================
Q(E8, "07", "B", RE, "¿Cuál de las siguientes alternativas corresponde a una propiedad de los números enteros?",
  ["Inverso multiplicativo", "Clausura", "Directamente proporcional", "Mínimo común múltiplo"], 1,
  ["no todo entero tiene inverso multiplicativo entero", "", "es una relación entre variables",
   "es un cálculo, no una propiedad"], B, manual=True)

Q(E8, "01", "M", RP, "El antecesor de $P$ es $-5$ y el sucesor de $P$ es $Q$. ¿Cuál es el valor de $P\\cdot Q$?",
  ["$-7$", "$-12$", "$12$", "$20$"], 2,
  ["suma en vez de multiplicar", "se equivoca en la regla de los signos", "", "toma $P=-5$"], B,
  v=["-7", "-12", "12", "20"], ans="(-4)*(-3)")

Q(E8, "05", "M", RP, "Sean $a=-6$, $b=-3$, $c=a:b$ y $d=a+c$. ¿Cuál es el orden de menor a mayor?",
  ["$a<b<d<c$", "$a<d<b<c$", "$a<b<c<d$", "$c<b<d<a$"], 1,
  ["ordena $-3$ y $-4$ por su valor absoluto", "", "calcula $d=-6-2$ con signo cambiado",
   "calcula $c=-2$"], B, ok=sorted({"a": -6, "b": -3, "c": 2, "d": -4}.items(), key=lambda t: t[1]) ==
  [("a", -6), ("d", -4), ("b", -3), ("c", 2)])

Q(E8, "09", "M", RP, "¿Cuál es el resultado de $15:(-3)+2\\cdot(5-9)$?",
  ["$-13$", "$-3$", "$3$", "$-5$"], 0,
  ["", "calcula $15:(-3)=5$", "calcula $2\\cdot(-4)=8$", "olvida el segundo término"], B,
  v=["-13", "-3", "3", "-5"], ans="R(15,-3)+2*(5-9)")

Q(E8, "09", "M", RP, "¿Cuál es el opuesto aditivo del resultado de $-10:5+3\\cdot 4-5$?",
  ["$-5$", "$-1$", "$-9$", "$5$"], 0,
  ["", "resuelve de izquierda a derecha y no calcula el opuesto", "calcula $-10:5=2$",
   "da el resultado sin calcular el opuesto"], B, v=["-5", "-1", "-9", "5"], ans="-(R(-10,5)+3*4-5)")

Q(E8, "07", "M", AR, COMB + afirm("Todo número natural es también un número entero.",
                                  "La división entre números enteros es siempre un número entero.",
                                  "Todo número entero multiplicado por cero es el mismo número."),
  ["Solo I", "Solo II", "Solo I y II", "I, II y III"], combo([1, 0, 0], ["Solo I", "Solo II", "Solo I y II",
                                                                     "I, II y III"]),
  ["", "$1:2$ no es entero", "$1:2$ no es entero", "todo número por cero da cero"], B, fijo=True, manual=True)

Q(E8, "09", "M", RP, "¿Cuál es el resultado de $2(5-8)+3(12-17)-8$?",
  ["$-29$", "$-21$", "$-13$", "$-17$"], 0,
  ["", "olvida el $-8$", "suma $8$ en vez de restarlo", "calcula $2(5-8)=6$"], B,
  v=["-29", "-21", "-13", "-17"], ans="2*(5-8)+3*(12-17)-8")

Q(E8, "09", "B", RP, "¿Cuál es el resultado de $\\left|6-9\\right|\\cdot 3$?",
  ["$3$", "$9$", "$-9$", "$45$"], 1,
  ["olvida multiplicar por $3$", "", "olvida el valor absoluto", "calcula $|6-9|=15$"], B,
  v=["3", "9", "-9", "45"], ans="Abs(6-9)*3")

Q(E7, "03", "B", RP, "¿Cuál es el resultado de sumar el inverso aditivo de $-8$ con el inverso aditivo de $-6$?",
  ["$-2$", "$-14$", "$2$", "$14$"], 3,
  ["calcula $-8+6$", "no cambia los signos", "calcula $8-6$", ""], B,
  v=["-2", "-14", "2", "14"], ans="8+6")

Q("7B-NUM-DIV", "09", "M", RP, "¿Cuáles son, respectivamente, el m.c.m. y el M.C.D. entre $6$, $12$ y $20$?",
  ["$60$ y $4$", "$30$ y $2$", "$60$ y $2$", "$60$ y $8$"], 2,
  ["toma el M.C.D. de $12$ y $20$", "olvida un factor $2$ en el m.c.m.", "",
   "multiplica los factores comunes"], B, ok=(60, 2) == (__import__("math").lcm(6, 12, 20), __import__("math").gcd(6, 12, 20)))

Q("7B-NUM-DIV", "05", "M", RP, "Al calcular cada expresión, ¿cuál(es) da(n) como resultado un número primo?"
  + afirm("$2\\cdot 3-1$", "$2^3-1$", "$(5-1)(5+1)$"),
  ["Solo I", "Solo I y II", "Solo I y III", "I, II y III"], 1,
  ["olvida que $7$ es primo", "", "$24$ no es primo", "$24$ no es primo"], B, fijo=True,
  ok=[all(n % d for d in range(2, isqrt(n) + 1)) for n in (5, 7, 24)] == [True, True, False])

Q(E8, "06", "B", RP, "¿Qué número dividido por $-4$ da como resultado $5$?",
  ["$-20$", "$20$", "$-10$", "$5$"], 0,
  ["", "olvida el signo", "suma en vez de multiplicar", "da el cociente"], B,
  v=["-20", "20", "-10", "5"], ans="5*(-4)")

Q(E7, "09", "M", MO, "Una persona nació el año $403$ a.C. y falleció el año $342$ a.C. ¿Qué edad tenía al fallecer?",
  ["$60$ años", "$61$ años", "$70$ años", "$745$ años"], 1,
  ["resta mal", "", "resta mal las decenas", "suma los años"], B, v=["60", "61", "70", "745"], ans="-342-(-403)")

Q(E7, "09", "B", MO, "A las 6:00 se registró una temperatura de $-5\\,^\\circ$C y a las 17:00, de $19\\,^\\circ$C. "
  "¿Cuánto varió la temperatura?",
  ["$14\\,^\\circ$C", "$24\\,^\\circ$C", "$-24\\,^\\circ$C", "$19\\,^\\circ$C"], 1,
  ["resta los números sin considerar el signo", "", "resta la temperatura final a la inicial",
   "considera solo la temperatura final"], B, v=["14", "24", "-24", "19"], ans="19-(-5)")

Q("7B-NUM-DIV", "02", "A", AR, "La suma de tres números pares consecutivos es siempre divisible por:"
  + afirm("$2$", "$3$", "$6$"),
  ["Solo I", "Solo I y II", "Solo I y III", "I, II y III"], 3,
  ["no considera que la suma es $6k$", "no considera la divisibilidad por $6$", "no considera la divisibilidad por $3$",
   ""], B, fijo=True, ok=all((2 * k + 2 * k + 2 + 2 * k + 4) % d == 0 for k in range(-20, 20) for d in (2, 3, 6)))

Q(E8, "13", "M", MO, "Se compraron $20$ poleras en $\\$\\,24{.}000$. ¿A qué precio, como mínimo, debe venderse cada "
  "polera para obtener una ganancia de al menos $\\$\\,12{.}000$?",
  ["$\\$\\,1{.}200$", "$\\$\\,1{.}500$", "$\\$\\,1{.}800$", "$\\$\\,600$"], 2,
  ["da el precio de compra por polera", "suma mal la ganancia", "", "reparte solo la ganancia"], B,
  v=["1200", "1500", "1800", "600"], ans="(24000+12000)/20")

Q(E7, "09", "M", MO, "Un avión cruza el océano a $2{.}361$ m de altura y, justo debajo, un submarino navega a $837$ m "
  "bajo el nivel del mar. ¿Qué distancia los separa en ese momento?",
  ["$1{.}524$ m", "$3{.}198$ m", "$2{.}361$ m", "$3{.}188$ m"], 1,
  ["resta las cantidades", "", "considera solo la altura del avión", "se equivoca en la reserva al sumar"], B,
  v=["1524", "3198", "2361", "3188"], ans="2361-(-837)")

Q(E7, "10", "B", RE, "¿Cuál es el resultado de «el doble de cinco, disminuido en siete»?",
  ["$3$", "$-4$", "$17$", "$10$"], 0,
  ["", "calcula $2(5-7)$", "suma $7$", "olvida restar $7$"], B, v=["3", "-4", "17", "10"], ans="2*5-7")

Q(E7, "05", "B", RP, "¿Cuál es la suma entre el antecesor de $-9$ y el sucesor de $-2$?",
  ["$-11$", "$-9$", "$-13$", "$-12$"], 0,
  ["", "toma el sucesor de $-9$", "toma el antecesor de $-2$", "suma $-10$ con $-2$"], B,
  v=["-11", "-9", "-13", "-12"], ans="(-9-1)+(-2+1)")

# =====================================================================================================
# Números racionales (evaluación de 1° medio)
# =====================================================================================================
R8, R1 = "8B-NUM-RAC", "1M-NUM-RAC"

Q(R8, "03", "B", AR, "¿Cuál de los siguientes enunciados es FALSO?",
  ["La suma de dos números racionales es siempre un número racional.",
   "La multiplicación de dos números racionales es siempre un número racional.",
   "El neutro multiplicativo es el $1$.", "Todo número racional se puede dividir por cero."], 3,
  ["es verdadero (clausura de la adición)", "es verdadero (clausura de la multiplicación)", "es verdadero", ""], C,
  manual=True)

Q(R8, "03", "B", RP, "¿Cuál es el inverso multiplicativo de $-\\dfrac{3}{5}$?",
  ["$\\dfrac{5}{3}$", "$-\\dfrac{5}{3}$", "$\\dfrac{3}{5}$", "$-0{,}6$"], 1,
  ["olvida el signo", "", "da el opuesto aditivo", "escribe el mismo número en decimal"], C,
  v=["5/3", "-5/3", "3/5", "-6/10"], ans="1/(-R(3,5))",
  nota="La original tenía dos alternativas iguales (5/3) y no incluía la respuesta correcta -5/3.")

Q(R8, "02", "M", RP, "Sean $a=\\dfrac{3}{4}$, $b=\\dfrac{9}{10}$, $c=\\dfrac{7}{8}$ y $d=\\dfrac{5}{6}$. ¿Cuál es el "
  "orden creciente de estos números?",
  ["$a<b<d<c$", "$a<d<c<b$", "$b<c<d<a$", "$c<d<a<b$"], 1,
  ["compara solo los denominadores", "", "ordena de forma decreciente", "compara solo los numeradores"], C,
  ok=[k for k, _ in sorted({"a": Fr(3, 4), "b": Fr(9, 10), "c": Fr(7, 8), "d": Fr(5, 6)}.items(),
                           key=lambda t: t[1])] == ["a", "d", "c", "b"])

Q(R1, "05", "B", RE, "¿Cuál es la fracción irreductible que representa al decimal $0{,}35$?",
  ["$\\dfrac{7}{20}$", "$\\dfrac{3}{5}$", "$\\dfrac{7}{100}$", "$\\dfrac{7}{2}$"], 0,
  ["", "lee las cifras $3$ y $5$ como fracción", "simplifica solo el numerador", "simplifica mal el denominador"], C,
  v=["7/20", "3/5", "7/100", "7/2"], ans="R(35,100)",
  nota="Se quitó la alternativa 35/100 porque vale lo mismo que la respuesta (solo no está simplificada).")

Q(R1, "05", "M", RE, "¿Cuál es la fracción irreductible que representa al decimal $3{,}\\overline{25}$?",
  ["$\\dfrac{325}{100}$", "$\\dfrac{325}{99}$", "$\\dfrac{300}{99}$", "$\\dfrac{322}{99}$"], 3,
  ["lo trata como decimal finito", "no resta la parte entera", "resta el período", ""], C,
  v=["325/100", "325/99", "300/99", "322/99"], ans="3+R(25,99)")

Q(R1, "05", "M", RE, "¿Cuál es la fracción irreductible que representa al decimal $1{,}2\\overline{8}$?",
  ["$\\dfrac{32}{25}$", "$\\dfrac{7}{5}$", "$\\dfrac{58}{45}$", "$\\dfrac{116}{99}$"], 2,
  ["lo trata como decimal finito ($1{,}28$)", "resta $2$ en vez de $12$ al numerador", "",
   "usa $99$ como denominador"], C, v=["32/25", "7/5", "58/45", "116/99"], ans="R(128-12,90)",
  nota="Se reemplazaron alternativas que valían lo mismo entre sí (128/100 = 32/25 y 126/90 = 7/5).")

Q(R1, "06", "M", RP, "¿Cuál es el resultado de $0{,}5\\overline{8}-1{,}\\overline{4}$?",
  ["$-\\dfrac{77}{90}$", "$-\\dfrac{53}{90}$", "$-\\dfrac{130}{90}$", "$\\dfrac{13}{9}$"], 0,
  ["", "convierte solo el primer número", "convierte solo el segundo número y cambia el signo",
   "convierte solo el segundo número"], C, v=["-77/90", "-53/90", "-130/90", "13/9"], ans="R(58-5,90)-R(13,9)")

Q("2M-NUM-REAL", "01", "B", AR, COMB + afirm("Todo número entero es un número racional.",
                                              "Todo número natural es un número racional.",
                                              "Todo número racional es un número entero."),
  ["Solo I", "Solo II", "Solo I y II", "I, II y III"], 2,
  ["olvida que $\\mathbb{N}\\subset\\mathbb{Q}$", "olvida que $\\mathbb{Z}\\subset\\mathbb{Q}$", "",
   "$\\dfrac{1}{2}$ es racional y no es entero"], C, fijo=True, manual=True)

Q("2M-NUM-REAL", "05", "B", RE, "¿Cuál es la aproximación por defecto (truncamiento) de $3{,}8712$ a la décima?",
  ["$3{,}8$", "$3{,}9$", "$3{,}87$", "$3{,}88$"], 0,
  ["", "redondea en vez de truncar", "aproxima a la centésima", "redondea a la centésima"], C,
  ok=int(38712 // 1000) == 38)

Q(R8, "04", "M", RP, "¿Cuál es el resultado de sumar el inverso aditivo de $\\dfrac{1}{3}$ con el inverso "
  "multiplicativo de $4$?",
  ["$-\\dfrac{1}{12}$", "$\\dfrac{7}{12}$", "$-\\dfrac{7}{12}$", "$\\dfrac{11}{3}$"], 0,
  ["", "no cambia el signo de $\\dfrac{1}{3}$", "cambia el signo de los dos números",
   "usa $4$ en vez de $\\dfrac{1}{4}$"], C, v=["-1/12", "7/12", "-7/12", "11/3"], ans="-R(1,3)+R(1,4)")

Q("2M-NUM-REAL", "05", "M", RE, "¿Cuál es la aproximación por exceso de $-4{,}876$ a la centésima, entendida como el "
  "número con dos decimales más cercano que es mayor o igual que $-4{,}876$?",
  ["$-4{,}88$", "$-4{,}87$", "$-4{,}89$", "$-4{,}9$"], 1,
  ["aumenta el valor absoluto (da un número menor)", "", "se equivoca en la cifra de las centésimas",
   "aproxima a la décima"], C, ok=-4.87 >= -4.876 > -4.88,
  nota="Confirmar el criterio: en negativos, «por exceso» puede entenderse como -4,87 (mayor) o -4,88. Se dejó -4,87 y se explicitó en el enunciado.")

Q(R8, "01", "M", RE, COMB + afirm("$2\\frac{1}{2}=\\dfrac{5}{2}$", "$-4\\frac{3}{5}=-\\dfrac{17}{5}$",
                                   "$\\dfrac{54}{7}=7\\frac{7}{5}$"),
  ["Solo I", "Solo I y II", "Solo I y III", "I, II y III"], 0,
  ["", "$-4\\frac{3}{5}=-\\dfrac{23}{5}$", "$\\dfrac{54}{7}=7\\frac{5}{7}$", "II y III son falsas"], C, fijo=True,
  ok=[Fr(5, 2) == 2 + Fr(1, 2), -(4 + Fr(3, 5)) == Fr(-17, 5), Fr(54, 7) == 7 + Fr(7, 5)] == [True, False, False])

Q(R8, "06", "B", RP, "¿Qué número dividido por $\\dfrac{3}{5}$ da como resultado $1$?",
  ["$\\dfrac{1}{5}$", "$\\dfrac{1}{3}$", "$\\dfrac{3}{5}$", "$\\dfrac{5}{3}$"], 2,
  ["toma solo el denominador", "toma solo el numerador", "", "da el inverso multiplicativo"], C,
  v=["1/5", "1/3", "3/5", "5/3"], ans="R(3,5)")

Q(R1, "06", "M", RP, "¿Cuál es la mitad del triple de $0{,}\\overline{3}$?",
  ["$\\dfrac{1}{6}$", "$\\dfrac{2}{3}$", "$\\dfrac{1}{9}$", "$\\dfrac{1}{2}$"], 3,
  ["olvida el triple", "calcula el doble en vez de la mitad", "divide por $3$ en vez de multiplicar", ""], C,
  v=["1/6", "2/3", "1/9", "1/2"], ans="3*R(1,3)/2")

Q(R8, "08", "B", RP, "¿Cuál es el doble de la cuarta parte de la tercera parte de $18$?",
  ["$3$", "$\\dfrac{3}{2}$", "$\\dfrac{3}{4}$", "$\\dfrac{1}{3}$"], 0,
  ["", "olvida el doble", "divide por $2$ en vez de multiplicar", "calcula la tercera parte de $1$"], C,
  v=["3", "3/2", "3/4", "1/3"], ans="2*(18/R(3)/4)")

Q("1M-NUM-POT", "10", "M", RE, COMB + afirm("El número mixto $-3\\frac{5}{6}$ equivale a la fracción $\\dfrac{23}{6}$.",
                                             "La notación científica de $0{,}0000004$ es $4\\cdot 10^{-7}$.",
                                             "El número $4{,}56\\cdot 10^5$ corresponde a $456{.}000$."),
  ["Solo II", "Solo I y II", "Solo II y III", "I, II y III"], 2,
  ["olvida comprobar III", "$-3\\frac{5}{6}=-\\dfrac{23}{6}$ (falta el signo)", "", "I es falsa por el signo"], C,
  fijo=True, ok=[-(3 + Fr(5, 6)) == Fr(23, 6), Fr(4, 10**7) == Fr(4, 10000000), Fr(456, 100) * 10**5 == 456000]
  == [False, True, True])

Q(R1, "07", "M", MO, "Una persona gastó $\\dfrac{2}{3}$ del dinero que tenía y le quedan $\\$\\,5{.}500$. ¿Cuánto "
  "dinero tenía inicialmente?",
  ["$\\$\\,11{.}000$", "$\\$\\,16{.}500$", "$\\$\\,8{.}250$", "$\\$\\,15{.}000$"], 1,
  ["cree que lo que queda es la mitad del gasto", "", "multiplica por $\\dfrac{3}{2}$",
   "redondea sin plantear la ecuación"], C, v=["11000", "16500", "8250", "15000"], ans="5500/(1-R(2,3))")

Q(R1, "07", "M", MO, "En un viaje de $690$ km se programan dos paradas: la primera al recorrer la sexta parte del "
  "trayecto y la segunda al recorrer los dos tercios. ¿En qué kilómetros se hacen las paradas?",
  ["En los km $95$ y $230$", "En los km $115$ y $560$", "En los km $115$ y $460$", "En los km $155$ y $460$"], 2,
  ["divide mal y calcula un tercio", "calcula mal los dos tercios", "", "calcula mal la sexta parte"], C,
  ok=(Fr(690, 6), Fr(690 * 2, 3)) == (115, 460))

# =====================================================================================================
# Números reales (evaluaciones de 4° y 3° medio): solo las que no repiten otra pregunta
# =====================================================================================================
RE2, RZ, P1, P2 = "2M-NUM-REAL", "2M-NUM-RAIZ", "1M-NUM-POT", "2M-NUM-POT"

Q(RE2, "01", "M", AR, "¿Cuál de las siguientes expresiones NO representa un número real?",
  ["$-2$", "$\\dfrac{1}{3-4}$", "$\\left(\\sqrt{9}-3\\right)^0$", "$\\sqrt[3]{-27}$"], 2,
  ["es un entero", "vale $-1$", "", "vale $-3$"], D, fijo=True, manual=True,
  nota="La respuesta depende de que $0^0$ no está definido.")

Q(E8, "09", "M", RP, "Al doble de $-4$ se le resta la suma entre el sucesor de $5$ y el antecesor de $-2$. ¿Cuál es "
  "el resultado?",
  ["$-12$", "$-11$", "$-10$", "$-9$"], 1,
  ["usa $-2$ en vez de su antecesor", "", "usa $5$ en vez de su sucesor", "usa el antecesor de $5$ en vez del sucesor"], D, fijo=True, v=["-12", "-11", "-10", "-9"], ans="2*(-4)-((5+1)+(-2-1))")

Q(E7, "05", "B", RP, "¿Cuál es la suma entre el sucesor de $-12$ y el antecesor de $-4$?",
  ["$-18$", "$-17$", "$-16$", "$-15$"], 2,
  ["toma el antecesor de $-12$ y el de $-4$", "toma el antecesor de $-12$", "", "toma el sucesor de $-4$"], D,
  fijo=True, v=["-18", "-17", "-16", "-15"], ans="(-12+1)+(-4-1)")

Q(E8, "09", "M", RP, "Sean $a=5$ y $b=-3$. Se definen $c=2(a+2b)$ y $d=a-b$. ¿Cuál es el orden correcto, de menor a "
  "mayor?",
  ["$b<c<a<d$", "$c<b<a<d$", "$b<a<c<d$", "$c<b<d<a$"], 0,
  ["", "ordena $-2$ y $-3$ por su valor absoluto", "calcula $c=2(5+6)$", "calcula $d=5-3$"], D,
  ok=[k for k, _ in sorted({"a": 5, "b": -3, "c": 2 * (5 - 6), "d": 8}.items(), key=lambda t: t[1])] == list("bcad"))

Q(E8, "09", "M", RP, "¿Cuál es el valor de $-24:(-6)\\cdot 2+4\\cdot(2-5)$?",
  ["$-10$", "$-8$", "$-6$", "$-4$"], 3,
  ["divide $-24$ por $(-6)\\cdot 2$", "olvida multiplicar por $2$", "calcula $4\\cdot 2-5$ sin el paréntesis", ""], D, fijo=True, v=["-10", "-8", "-6", "-4"], ans="R(-24,-6)*2+4*(2-5)")

Q(R8, "04", "M", RP, "¿Cuál es la suma entre el inverso multiplicativo de $-4$ y el inverso multiplicativo de $6$?",
  ["$-\\dfrac{1}{12}$", "$-\\dfrac{1}{6}$", "$\\dfrac{1}{12}$", "$\\dfrac{1}{6}$"], 0,
  ["", "suma los numeradores sobre $6$", "olvida el signo", "da solo el segundo inverso"], D,
  v=["-1/12", "-1/6", "1/12", "1/6"], ans="R(1,-4)+R(1,6)")

Q(RE2, "11", "M", AR, "Considera las siguientes afirmaciones sobre los números reales." + afirm(
    "La suma de un número irracional y un número racional es siempre un número irracional.",
    "El producto de un número irracional y un número racional distinto de cero es siempre un número irracional.",
    "Para todo número real $a$ distinto de cero, $a^0=1$.") + "\\newline ¿Cuál(es) es (son) verdadera(s)?",
  ["Solo I", "Solo I y III", "Solo II y III", "I, II y III"], 3,
  ["II y III también son verdaderas", "II también es verdadera", "I también es verdadera", ""], D, fijo=True, manual=True)

Q(RE2, "11", "A", AR, "Considera las siguientes afirmaciones sobre los números reales." + afirm(
    "El producto de un número irracional por un número racional es siempre un número irracional.",
    "La suma de un número irracional y un número racional es siempre un número irracional.",
    "Todo número distinto de cero elevado a cero es igual a $1$.") + "\\newline ¿Cuál(es) es (son) verdadera(s)?",
  ["Solo I", "Solo I y II", "Solo II y III", "I, II y III"], 2,
  ["I es falsa: $\\sqrt{2}\\cdot 0=0$", "I es falsa: $\\sqrt{2}\\cdot 0=0$", "", "I es falsa: $\\sqrt{2}\\cdot 0=0$"],
  E, fijo=True, manual=True)

Q(RZ, "07", "M", RP, "¿Cuál es el resultado de simplificar $3\\sqrt{2}-\\sqrt{18}-\\sqrt{8}$?",
  ["$-2\\sqrt{2}$", "$-\\sqrt{2}$", "$0$", "$\\sqrt{2}$"], 0,
  ["", "simplifica $\\sqrt{8}$ como $\\sqrt{2}$", "olvida restar $\\sqrt{8}$", "simplifica $\\sqrt{18}$ y $\\sqrt{8}$ como $\\sqrt{2}$"], D, fijo=True, v=["-2*sqrt(2)", "-sqrt(2)", "0", "sqrt(2)"],
  ans="3*sqrt(2)-sqrt(18)-sqrt(8)")

Q(RZ, "02", "A", AR, COMB + afirm("$\\left(\\dfrac{1}{3}\\right)^{-2}=6$", "$\\sqrt{5}+\\sqrt{20}=\\sqrt{25}$",
                                   "$\\sqrt{\\left(2-\\sqrt{5}\\right)^2}=\\sqrt{5}-2$"),
  ["Solo III", "Solo I y III", "Solo II y III", "I, II y III"], 0,
  ["", "$\\left(\\frac13\\right)^{-2}=9$", "$\\sqrt5+\\sqrt{20}=3\\sqrt5$", "I y II son falsas"], D, fijo=True,
  manual=True)

Q(P1, "05", "A", RP, "¿Cuál es el valor de $\\dfrac{2^{-2}\\cdot 4^{-1}+8^{-1}}{2^{-3}}$?",
  ["$\\dfrac{3}{4}$", "$1$", "$\\dfrac{3}{2}$", "$2$"], 2,
  ["divide por $2^{-2}$ en vez de $2^{-3}$", "olvida el primer término", "", "calcula $2^{-2}\\cdot 4^{-1}=\\dfrac{1}{8}$"], D, fijo=True,
  v=["3/4", "1", "3/2", "2"], ans="(R(1,4)*R(1,4)+R(1,8))/R(1,8)")

Q(RZ, "11", "M", RP, "Al racionalizar $\\dfrac{3}{\\sqrt{7}-2}$, ¿qué expresión se obtiene?",
  ["$\\sqrt{7}+2$", "$\\dfrac{3\\left(\\sqrt{7}+2\\right)}{5}$", "$\\sqrt{7}-2$", "$\\dfrac{\\sqrt{7}+2}{3}$"], 0,
  ["", "calcula el denominador como $7-2$", "no usa el conjugado", "divide en vez de simplificar"], D,
  v=["sqrt(7)+2", "3*(sqrt(7)+2)/5", "sqrt(7)-2", "(sqrt(7)+2)/3"], ans="3/(sqrt(7)-2)",
  nota="En la original, la alternativa 3(√7+2)/3 era correcta sin estar simplificada; se dejó √7+2.")

Q(RZ, "10", "A", RP, "Al racionalizar $\\dfrac{2a}{\\sqrt[3]{4a^2b}}$, con $a$ y $b$ positivos, ¿qué expresión se "
  "obtiene?",
  ["$\\dfrac{\\sqrt[3]{2ab^2}}{b}$", "$\\dfrac{2a\\sqrt[3]{4a^2b}}{4a^2b}$", "$\\dfrac{2\\sqrt[3]{2ab^2}}{b}$",
   "$\\dfrac{\\sqrt[3]{2ab^2}}{ab}$"], 0,
  ["", "amplifica por la misma raíz", "no simplifica el factor $2$", "simplifica también la $a$ del numerador"], D,
  v=["root(2*a*b**2,3)/b", "2*a*root(4*a**2*b,3)/(4*a**2*b)", "2*root(2*a*b**2,3)/b", "root(2*a*b**2,3)/(a*b)"],
  ans="2*a/root(4*a**2*b,3)",
  nota="En la original, la alternativa 2a∛(2ab²)/(2ab) también era correcta (sin simplificar); se reemplazó.")

Q(RZ, "11", "M", RP, "Al racionalizar $\\dfrac{2}{\\sqrt{5}-\\sqrt{2}}$, ¿qué expresión se obtiene?",
  ["$\\dfrac{2\\left(\\sqrt{5}+\\sqrt{2}\\right)}{3}$", "$\\dfrac{2\\left(\\sqrt{5}-\\sqrt{2}\\right)}{3}$",
   "$\\dfrac{\\sqrt{5}+\\sqrt{2}}{3}$", "$\\dfrac{\\sqrt{5}+\\sqrt{2}}{2}$"], 0,
  ["", "amplifica por la misma expresión", "olvida el $2$ del numerador", "simplifica el $2$ con el denominador"],
  D, v=["2*(sqrt(5)+sqrt(2))/3", "2*(sqrt(5)-sqrt(2))/3", "(sqrt(5)+sqrt(2))/3", "(sqrt(5)+sqrt(2))/2"],
  ans="2/(sqrt(5)-sqrt(2))")

Q(RZ, "06", "A", AR, "Con $x$, $y$ y $a$ positivos, ¿cuál(es) de las siguientes igualdades es (son) verdadera(s)?"
  + afirm("$2a\\cdot\\sqrt[3]{4a^2}=\\sqrt[3]{32a^5}$", "$\\sqrt{36x^4y^6}=6x^2y^3$",
          "$\\dfrac{2^4\\cdot 9}{4\\cdot 3^2\\cdot 2^2}=1$"),
  ["Solo I", "Solo II", "Solo I y III", "I, II y III"], 3,
  ["II y III también son verdaderas", "I y III también son verdaderas", "II también es verdadera", ""], D,
  fijo=True, ok=Fr(16 * 9, 4 * 9 * 4) == 1)

Q(RE2, "09", "M", AR, "Si $a<0$ y $b>0$, ¿cuál de las siguientes afirmaciones es siempre verdadera?",
  ["$a\\cdot b>0$", "$a+b>0$", "$a-b<0$", "$b-a<0$"], 2,
  ["el producto es negativo", "depende de los valores absolutos", "", "$b-a$ es positivo"], D,
  ok=all(a - b < 0 for a in (-5, -1) for b in (1, 7)))

Q(P1, "09", "M", RP, "¿Cuál es la expresión, como una sola potencia, de $\\dfrac{9^2\\cdot 81}{3^3\\cdot 27^3}$?",
  ["$3^{-2}$", "$3^{-4}$", "$3^{-6}$", "$3^{2}$"], 1,
  ["calcula $9^2=3^6$", "", "calcula $81=3^2$", "calcula $27^3=3^3$"], D,
  v=["3**-2", "3**-4", "3**-6", "3**2"], ans="R(9**2*81, 3**3*27**3)")

Q(P1, "09", "A", RP, "¿Cuál es la expresión, como una sola potencia, de $\\dfrac{4^{x}\\cdot 8^{x+1}}{2^{2x-1}\\cdot 16^{x}}$?",
  ["$2^{x+4}$", "$2^{4-2x}$", "$2^{2x-4}$", "$2^{4-x}$"], 3,
  ["se equivoca en el signo de $x$", "calcula $16^x=2^{5x}$", "invierte el cociente y calcula $16^x=2^{5x}$", ""], D, v=["2**(x+4)", "2**(4-2*x)", "2**(2*x-4)", "2**(4-x)"], ans="4**x*8**(x+1)/(2**(2*x-1)*16**x)")

Q(P1, "11", "M", RP, "En un laboratorio, una concentración se calcula con la expresión "
  "$\\dfrac{0{,}0000002\\cdot 0{,}004}{8\\cdot 10^2\\cdot 0{,}00000001}$. ¿Cuál es su valor en notación científica?",
  ["$1\\cdot 10^{-4}$", "$1\\cdot 10^{-3}$", "$1\\cdot 10^{-2}$", "$1\\cdot 10^{-1}$"], 0,
  ["", "cuenta mal los decimales de $0{,}004$", "olvida el $10^2$", "suma los exponentes en vez de restarlos"], D,
  fijo=True, v=["10**-4", "10**-3", "10**-2", "10**-1"], ans="R(2,10**7)*R(4,1000)/(800*R(1,10**8))")

Q(R1, "07", "A", MO, "De una piscina se extraen $\\dfrac{5}{8}$ del agua. Luego se agregan $3{.}000$ litros y "
  "después se extraen $\\dfrac{2}{3}$ del agua que hay en ese momento, quedando $5{.}000$ litros. ¿Cuántos litros "
  "tenía inicialmente?",
  ["$16{.}000$ L", "$24{.}000$ L", "$32{.}000$ L", "$36{.}000$ L"], 2,
  ["multiplica por $\\dfrac{4}{3}$ en vez de $\\dfrac{8}{3}$", "multiplica por $2$ en vez de $\\dfrac{8}{3}$", "", "multiplica por $3$ en vez de $\\dfrac{8}{3}$"], D, v=["16000", "24000", "32000", "36000"], ans="((5000*3)-3000)*R(8,3)")

Q(RZ, "13", "M", MO, "Una estructura tiene forma de triángulo equilátero y su altura mide $2\\sqrt{3}$ m. ¿Cuál es su "
  "perímetro?",
  ["$6$ m", "$8$ m", "$12$ m", "$18$ m"], 2,
  ["calcula el lado como la mitad de la altura sin $\\sqrt{3}$", "suma solo dos lados", "", "toma el lado igual a $6$"],
  D, fijo=True, v=["6", "8", "12", "18"], ans="3*(2*(2*sqrt(3))/sqrt(3))")

Q(RE2, "01", "B", RE, "¿Cuál de los siguientes números NO es un número real?",
  ["$0$", "$2^3$", "$\\sqrt{-4}$", "$\\sqrt[3]{-8}$"], 2,
  ["$0$ es real", "vale $8$", "", "vale $-2$"], E, fijo=True, manual=True)

Q(P1, "05", "M", RP, "¿Cuál es el resultado de $2^{-4}+4^{-1}-2^{-3}$?",
  ["$\\dfrac{3}{16}$", "$\\dfrac{1}{16}$", "$-\\dfrac{5}{16}$", "$-\\dfrac{3}{8}$"], 0,
  ["", "calcula $4^{-1}=\\dfrac18$", "cambia el signo de $4^{-1}$", "trata los exponentes negativos como negativos"],
  E, v=["3/16", "1/16", "-5/16", "-3/8"], ans="R(1,16)+R(1,4)-R(1,8)")

Q(RZ, "11", "B", RP, "Al racionalizar $\\dfrac{1}{\\sqrt{3}-1}$, ¿qué expresión se obtiene?",
  ["$\\dfrac{\\sqrt{3}}{2}$", "$\\dfrac{1}{3}$", "$\\dfrac{\\sqrt{3}+1}{2}$", "$-\\dfrac{\\sqrt{3}+1}{2}$"], 2,
  ["olvida el $1$ del conjugado", "eleva al cuadrado sin el conjugado", "", "calcula el denominador como $1-3$"], E,
  v=["sqrt(3)/2", "1/3", "(sqrt(3)+1)/2", "-(sqrt(3)+1)/2"], ans="1/(sqrt(3)-1)")

Q(RZ, "05", "A", AR, "Con todas las letras positivas, ¿cuál(es) de las siguientes igualdades es (son) verdadera(s)?"
  + afirm("$3a^2b\\cdot\\sqrt[3]{2ab}=\\sqrt[3]{54a^7b^3}$", "$\\sqrt{81p^5q^4r^7}=9p^2q^2r^3\\sqrt{pr}$",
          "$\\dfrac{32\\cdot 4}{64\\cdot 2}=0$"),
  ["Solo I", "Solo II", "Solo I y II", "I, II y III"], 1,
  ["I es falsa: queda $b^4$", "", "I es falsa: queda $b^4$", "III es falsa: vale $1$"], E, fijo=True,
  ok=Fr(32 * 4, 64 * 2) == 1)

# =====================================================================================================
# Logaritmos (evaluación de 2° medio)
# =====================================================================================================
LG = "2M-NUM-LOG"

Q(LG, "01", "B", RE, "¿Cuál de las siguientes afirmaciones representa correctamente la definición de logaritmo?",
  ["$\\log_b(a)=x$ si y solo si $a^b=x$", "$\\log_b(x)=a$ si y solo si $x=\\log_a(b)$",
   "$\\log_b(a)=x$ si y solo si $b^x=a$", "$\\log_a(b)=x$ si y solo si $b^x=a$"], 2,
  ["confunde base, argumento y resultado", "define el logaritmo con otro logaritmo", "", "intercambia base y argumento"],
  L, manual=True)

Q(LG, "01", "B", RE, "¿Cuál de las siguientes expresiones representa la igualdad $3^4=81$ en forma logarítmica?",
  ["$\\log_4(81)=3$", "$\\log_3(4)=81$", "$\\log_{81}(3)=4$", "$\\log_3(81)=4$"], 3,
  ["intercambia base y exponente", "intercambia argumento y resultado", "intercambia base y argumento", ""], L,
  ok=3**4 == 81)

Q(LG, "02", "B", RP, "¿Cuál es el valor de $\\log_2(32)$?",
  ["$4$", "$5$", "$6$", "$16$"], 1,
  ["cuenta un factor menos", "", "cuenta un factor más", "divide $32$ por $2$"], L,
  v=["4", "5", "6", "16"], ans="log(32,2)")

Q(LG, "11", "M", RP, "Si $\\log_{x}(64)=3$, ¿cuál es el valor de $x$?",
  ["$2$", "$4$", "$16$", "$192$"], 1,
  ["calcula $\\sqrt[6]{64}$", "", "calcula $64:4$", "multiplica $64\\cdot 3$"], L,
  v=["2", "4", "16", "192"], ans="root(64,3)")

Q(LG, "02", "M", RP, "¿Cuál es el valor de $\\log_2(32)+\\log_5(125)-\\log_3(81)$?",
  ["$2$", "$3$", "$4$", "$5$"], 2,
  ["calcula $\\log_3(81)=6$", "calcula $\\log_2(32)=4$", "", "calcula $\\log_3(81)=3$"], L, fijo=True,
  v=["2", "3", "4", "5"], ans="log(32,2)+log(125,5)-log(81,3)")

Q(LG, "11", "B", RP, "Si $\\log_3(x)=5$, ¿cuál es el valor de $x$?",
  ["$15$", "$81$", "$243$", "$125$"], 2,
  ["multiplica $3\\cdot 5$", "calcula $3^4$", "", "calcula $5^3$"], L,
  v=["15", "81", "243", "125"], ans="3**5")

Q(LG, "02", "M", RP, "¿Cuál es el valor de $2\\log_2(16)-3\\log_3(1)-2\\log_6(216)$?",
  ["$0$", "$-1$", "$2$", "$5$"], 2,
  ["calcula $\\log_6(216)=4$", "calcula $\\log_3(1)=1$", "", "calcula $\\log_3(1)=1$ y suma"], L,
  v=["0", "-1", "2", "5"], ans="2*log(16,2)-3*log(1,3)-2*log(216,6)")

Q(LG, "03", "A", RP, "¿Cuál es el valor de $\\log_{\\frac{1}{2}}(2)+\\log_{\\frac{1}{5}}(5)-\\log_{\\frac{1}{10}}(10)$?",
  ["$-3$", "$-2$", "$-1$", "$1$"], 2,
  ["suma el último término en vez de restarlo", "omite el último término",
   "", "toma cada logaritmo como $1$"], L, fijo=True,
  v=["-3", "-2", "-1", "1"], ans="log(2,R(1,2))+log(5,R(1,5))-log(10,R(1,10))")

Q(LG, "07", "B", AR, "¿En cuál de las siguientes igualdades se aplicó correctamente una propiedad de los logaritmos?",
  ["$\\log_5(8\\cdot 4)=\\log_5(8)+4$", "$\\log_3(9^2)=2\\log_3(9)+3$", "$\\log_7(5+4)=\\log_7(5)+\\log_7(4)$",
   "$\\log_2\\left(\\dfrac{9}{5}\\right)=\\log_2(9)-\\log_2(5)$"], 3,
  ["no aplica el logaritmo al $4$", "agrega un término", "aplica la propiedad del producto a una suma", ""], L,
  manual=True)

Q(LG, "10", "B", RE, "¿Cuál es una aplicación correcta del cambio de base para $\\log_2(7)$?",
  ["$\\dfrac{\\log(2)}{\\log(7)}$", "$\\dfrac{\\log_7(2)}{\\log(2)}$", "$\\dfrac{\\log(7)}{\\log(2)}$",
   "$\\log(7\\cdot 2)$"], 2,
  ["invierte el cociente", "mezcla bases", "", "multiplica argumento y base"], L,
  v=["log(2)/log(7)", "log(2,7)/log(2)", "log(7)/log(2)", "log(14)"], ans="log(7,2)")

Q(LG, "09", "M", RP, "¿Cuál es el desarrollo de $\\log_b\\left(\\dfrac{x^3y^2}{z^4}\\right)$ aplicando propiedades?",
  ["$3\\log_b(x)-2\\log_b(y)+4\\log_b(z)$", "$\\log_b(x)+\\log_b(y)-\\log_b(z)$",
   "$3\\log_b(x)+2\\log_b(y)-4\\log_b(z)$", "$\\log_b\\left(x^3+y^2-z^4\\right)$"], 2,
  ["cambia los signos de $y$ y $z$", "olvida los exponentes", "", "transforma productos en sumas dentro del logaritmo"],
  L, v=["3*log(x)-2*log(y)+4*log(z)", "log(x)+log(y)-log(z)", "3*log(x)+2*log(y)-4*log(z)", "log(Abs(x**3+y**2-z**4))"],
  ans="log(x**3*y**2/z**4)")

Q(LG, "09", "A", RP, "¿Cuál es el desarrollo de $\\log_b\\left(\\sqrt[3]{\\dfrac{x^2y^5}{z}}\\right)$ aplicando "
  "propiedades?",
  ["$\\dfrac{2}{3}\\log_b(x)+5\\log_b(y)-\\log_b(z)$",
   "$\\dfrac{2}{3}\\log_b(x)+\\dfrac{5}{3}\\log_b(y)-\\dfrac{1}{3}\\log_b(z)$",
   "$\\dfrac{3}{2}\\log_b(x)+\\dfrac{3}{5}\\log_b(y)-\\dfrac{1}{3}\\log_b(z)$",
   "$\\dfrac{2}{3}\\log_b(x)+\\dfrac{5}{3}\\log_b(y)-\\log_b(z)$"], 1,
  ["divide por $3$ solo el primer término", "", "invierte las fracciones", "olvida dividir por $3$ el último término"],
  L, v=["R(2,3)*log(x)+5*log(y)-log(z)", "R(2,3)*log(x)+R(5,3)*log(y)-R(1,3)*log(z)",
        "R(3,2)*log(x)+R(3,5)*log(y)-R(1,3)*log(z)", "R(2,3)*log(x)+R(5,3)*log(y)-log(z)"],
  ans="R(1,3)*log(x**2*y**5/z)",
  nota="En la original ninguna alternativa era correcta (la intencionada tenía -log z en vez de -(1/3) log z).")

Q(LG, "09", "M", RP, "¿Cuál de las siguientes expresiones es equivalente a $2\\log_a(x)-3\\log_a(y)-4\\log_a(z)$?",
  ["$\\log_a\\left(\\dfrac{x^2}{y^3z^4}\\right)$", "$\\log_a\\left(\\dfrac{x^2y^3}{z^4}\\right)$",
   "$\\log_a\\left(\\dfrac{x^2z^4}{y^3}\\right)$", "$\\log_a\\left(\\dfrac{x^2}{y^3+z^4}\\right)$"], 0,
  ["", "pone $y^3$ en el numerador", "pone $z^4$ en el numerador", "suma en el denominador"], L,
  v=["log(x**2/(y**3*z**4))", "log(x**2*y**3/z**4)", "log(x**2*z**4/y**3)", "log(x**2/(y**3+z**4))"],
  ans="2*log(x)-3*log(y)-4*log(z)")

Q(LG, "09", "A", RP, "¿Cuál de las siguientes expresiones es equivalente a "
  "$\\dfrac{1}{3}\\log_b(x)-\\dfrac{2}{3}\\log_b(y)+\\dfrac{1}{3}\\log_b(z)$?",
  ["$\\log_b\\left(\\dfrac{xz}{y^2}\\right)$", "$\\log_b\\left(\\dfrac{xz}{\\sqrt[3]{y^2}}\\right)$",
   "$\\log_b\\left(\\dfrac{\\sqrt[3]{xz}}{y^2}\\right)$", "$\\log_b\\left(\\sqrt[3]{\\dfrac{xz}{y^2}}\\right)$"], 3,
  ["olvida el factor $\\dfrac{1}{3}$", "aplica la raíz solo a $y^2$", "aplica la raíz solo al numerador", ""], L,
  v=["log(x*z/y**2)", "log(x*z/root(y**2,3))", "log(root(x*z,3)/y**2)", "log(root(x*z/y**2,3))"],
  ans="R(1,3)*log(x)-R(2,3)*log(y)+R(1,3)*log(z)")

Q(LG, "09", "A", RP, "¿Cuál es la expresión, con un solo logaritmo, equivalente a "
  "$\\dfrac{4}{3}\\log_a\\left(x^{3/2}\\right)-\\dfrac{5}{6}\\log_a\\left(xy^2\\right)-2\\log_a\\left(y^{1/3}\\right)$?",
  ["$\\log_a\\left(\\dfrac{x^2}{y^3}\\right)$", "$\\log_a\\left(\\dfrac{x^2}{\\sqrt[3]{y^4}}\\right)$",
   "$\\log_a\\left(\\dfrac{\\sqrt[3]{x^4}}{y^{11/9}}\\right)$", "$\\log_a\\left(\\dfrac{x^{7/6}}{y^{7/3}}\\right)$"], 3,
  ["olvida el segundo término en $x$", "olvida el segundo término", "multiplica mal los exponentes", ""], L,
  v=["log(x**2/y**3)", "log(x**2/root(y**4,3))", "log(root(x**4,3)/y**R(11,9))", "log(x**R(7,6)/y**R(7,3))"],
  ans="R(4,3)*log(x**R(3,2))-R(5,6)*log(x*y**2)-2*log(y**R(1,3))")

Q(LG, "03", "M", RP, "¿Cuál es el valor de $\\log_{\\frac{1}{3}}\\left(\\dfrac{27\\cdot 81}{3}\\right)$?",
  ["$-6$", "$-5$", "$6$", "$-7$"], 0,
  ["", "calcula $81=3^3$", "olvida que la base es menor que $1$", "olvida dividir por $3$"], L,
  v=["-6", "-5", "6", "-7"], ans="log(27*81/3,R(1,3))")

Q(LG, "09", "B", RP, "¿Cuál es la expresión $\\log 5+\\log 6-\\log 2$ escrita como el logaritmo de un solo número?",
  ["$\\log 15$", "$\\log 30$", "$\\log 3$", "$\\log 9$"], 0,
  ["", "olvida restar $\\log 2$", "multiplica $5$ por $6$ y divide por $10$", "suma y resta los argumentos"], L,
  v=["log(15)", "log(30)", "log(3)", "log(9)"], ans="log(5)+log(6)-log(2)")

Q(LG, "10", "B", RE, "¿De qué otra forma se puede expresar el cociente $\\dfrac{\\log 25}{\\log 15}$?",
  ["$\\log_{15}(25)$", "$\\dfrac{5}{3}$", "$\\log 10$", "$\\log_{25}(15)$"], 0,
  ["", "simplifica los argumentos", "resta los argumentos", "invierte base y argumento"], L,
  v=["log(25,15)", "5/3", "1", "log(15,25)"], ans="log(25)/log(15)")

Q(LG, "07", "A", RP, "¿Cuál es el valor de $3-\\log 8$, expresado como un solo logaritmo?",
  ["$\\log 2$", "$\\log\\left(\\dfrac{3}{8}\\right)$", "$\\log 5$", "$\\log 125$"], 3,
  ["calcula $3=\\log 10$", "escribe $3=\\log 3$", "resta $8-3$", ""], L,
  v=["log(2)", "log(R(3,8))", "log(5)", "log(125)"], ans="3-log(8,10)")

Q(LG, "03", "M", RP, "¿Cuál es el valor de $\\log_{16}(4)+\\log_{125}(25)$?",
  ["$\\dfrac{3}{2}$", "$\\dfrac{5}{4}$", "$\\dfrac{7}{6}$", "$\\dfrac{11}{6}$"], 2,
  ["calcula $\\log_{125}(25)=1$", "calcula $\\log_{16}(4)=\\dfrac14$ y $\\log_{125}(25)=1$", "",
   "calcula $\\log_{125}(25)=\\dfrac43$"], L, fijo=True,
  v=["3/2", "5/4", "7/6", "11/6"], ans="log(4,16)+log(25,125)")

Q(LG, "04", "B", AR, "¿Cuál de las siguientes afirmaciones sobre el argumento de un logaritmo es correcta?",
  ["El argumento puede ser cualquier número real.", "El argumento puede ser negativo si la base es mayor que $1$.",
   "El argumento puede ser cero si la base es $10$.", "El argumento debe ser siempre un número positivo."], 3,
  ["no hay potencia de base positiva igual a $0$ o negativa", "toda potencia de base positiva es positiva",
   "ninguna potencia de $10$ es $0$", ""], L, manual=True)

Q(LG, "04", "M", AR, "Respecto de la base de un logaritmo, ¿cuál de las siguientes afirmaciones es INCORRECTA?",
  ["La base debe ser un número real positivo distinto de $1$.", "La base no puede ser $0$.",
   "La base $1$ es válida si el argumento también es $1$.", "No se puede calcular un logaritmo de base negativa."], 2,
  ["es correcta", "es correcta", "", "es correcta"], L, manual=True)

Q(LG, "06", "M", AR, "¿Cuál(es) de las siguientes expresiones es (son) equivalente(s) a $\\log 27$?"
  + afirm("$\\log 9+\\log 3$", "$3\\log 3$", "$2\\log 3+\\log 3$"),
  ["Solo I", "Solo II", "Solo II y III", "I, II y III"], 3,
  ["II y III también lo son", "I y III también lo son", "I también lo es", ""], L, fijo=True, manual=True)

Q(LG, "04", "B", RP, "¿Cuál es el valor de $\\log_3(-9)$?",
  ["$-2$", "$2$", "$0$", "No está definido en los números reales."], 3,
  ["cree que el signo pasa al resultado", "ignora el signo del argumento", "cree que vale $0$", ""], L, fijo=True,
  manual=True)

Q(LG, "11", "B", RP, "Si $\\log_5(x)=1$, ¿cuál es el valor de $x$?",
  ["$-5$", "$0$", "$\\dfrac{1}{5}$", "$5$"], 3,
  ["agrega un signo", "confunde con $\\log_5(1)=0$", "invierte la base", ""], L, fijo=True,
  v=["-5", "0", "1/5", "5"], ans="5**1")

Q(LG, "11", "M", RP, "Si $\\log(x-1)=3$, ¿cuál es el valor de $x$?",
  ["$4$", "$29$", "$999$", "$1{.}001$"], 3,
  ["suma $3+1$", "calcula $3^3+2$", "resta $1$ en vez de sumarlo", ""], L, fijo=True,
  v=["4", "29", "999", "1001"], ans="10**3+1")

Q(LG, "04", "B", RP, "¿Cuál es el valor de $\\log_7(1)$?",
  ["$1$", "$0$", "$7$", "No está definido."], 1,
  ["confunde con $\\log_7(7)$", "", "da la base", "cree que el argumento $1$ no es válido"], L, fijo=True,
  manual=True)

Q(LG, "05", "B", RP, "¿Cuál es el valor de $\\log(100)$?",
  ["$0$", "$1$", "$2$", "$10$"], 2,
  ["confunde con $\\log 1$", "confunde con $\\log 10$", "", "calcula la raíz de $100$"], L, fijo=True,
  v=["0", "1", "2", "10"], ans="log(100,10)")

Q(LG, "06", "B", RP, "¿Cuál es el resultado de $\\log_5(2)+\\log_5(3)$ escrito como un solo logaritmo?",
  ["$\\log_5(6)$", "$\\log_5(5)$", "$\\log_5(1)$", "$\\log_5(9)$"], 0,
  ["", "suma los argumentos", "resta los argumentos", "eleva un argumento al otro"], L,
  v=["log(6,5)", "log(5,5)", "log(1,5)", "log(9,5)"], ans="log(2,5)+log(3,5)")

Q(LG, "12", "M", MO, "El nivel de intensidad sonora, en decibeles (dB), se calcula con "
  "$L=10\\cdot\\log\\left(\\dfrac{I}{I_0}\\right)$, donde $I$ es la intensidad del sonido e $I_0$ la intensidad mínima "
  "perceptible. Si un sonido tiene intensidad $I=1{.}000\\cdot I_0$, ¿cuál es su nivel de intensidad sonora?",
  ["$10$ dB", "$30$ dB", "$100$ dB", "$1{.}000$ dB"], 1,
  ["olvida el logaritmo de $1{.}000$", "", "multiplica $10\\cdot 10$", "no aplica el logaritmo"], L, fijo=True,
  v=["10", "30", "100", "1000"], ans="10*log(1000,10)")

Q(LG, "08", "A", RP, "Si $5\\log x-10=0$, ¿cuál es el valor de $\\log\\left(\\sqrt[5]{x^3}\\right)$?",
  ["$\\dfrac{6}{5}$", "$\\dfrac{3}{5}$", "$\\dfrac{10}{3}$", "$\\dfrac{3}{10}$"], 0,
  ["", "toma $\\log x=1$", "invierte la fracción del exponente", "divide por $\\log x$ en vez de multiplicar"], L,
  v=["6/5", "3/5", "10/3", "3/10"], ans="R(3,5)*2",
  nota="En la original (desafío) ninguna alternativa era correcta: el resultado es 6/5.")

# =====================================================================================================
# Potencias y raíces (evaluaciones de 2° medio y 1° medio)
# =====================================================================================================
P8 = "8B-NUM-POT"

Q(P1, "09", "B", AR, "¿Cuál de las siguientes igualdades es correcta según las propiedades de las potencias?",
  ["$a^3\\cdot a^2=a^6$", "$\\left(a^4\\right)^2=a^6$", "$\\dfrac{a^7}{a^3}=a^4$", "$a^5\\cdot a^{-2}=a^{-7}$"], 2,
  ["multiplica los exponentes", "suma los exponentes", "", "multiplica mal los signos de los exponentes"], G, manual=True)

Q(P1, "08", "B", AR, "¿En cuál de las siguientes igualdades se aplicó INCORRECTAMENTE una propiedad de las potencias?",
  ["$\\left(x^3\\right)^2=x^6$", "$x^4\\cdot x^2=x^6$", "$\\dfrac{x^7}{x^3}=x^4$", "$\\left(x^5\\cdot x^2\\right)^3=x^{10}$"],
  3, ["es correcta", "es correcta", "es correcta", ""], G, manual=True)

Q(P8, "01", "B", RE, "¿Cuál de las siguientes expresiones representa a la potencia $5^4$?",
  ["$5\\cdot 5\\cdot 5\\cdot 5$", "$4\\cdot 4\\cdot 4\\cdot 4\\cdot 4$", "$5\\cdot 4$", "$5+5+5+5$"], 0,
  ["", "intercambia base y exponente", "multiplica base por exponente", "confunde potencia con suma iterada"], G,
  ok=5 * 5 * 5 * 5 == 5**4)

Q(P8, "01", "B", RE, "¿Cómo se representa como potencia la multiplicación $7\\cdot 7\\cdot 7\\cdot 7\\cdot 7\\cdot 7$?",
  ["$7^7$", "$7^6$", "$6^7$", "$7\\cdot 6$"], 1,
  ["cuenta un factor de más", "", "intercambia base y exponente", "multiplica base por cantidad de factores"], G,
  ok=7**6 == 7 * 7 * 7 * 7 * 7 * 7)

Q(P1, "07", "B", RP, "¿Cuál es el resultado de simplificar $\\dfrac{a^6\\cdot a^2}{a^5}$?",
  ["$a^3$", "$a^2$", "$a^{\\frac{12}{5}}$", "$a^4$"], 0,
  ["", "resta solo $6-4$", "multiplica los exponentes del numerador", "suma mal los exponentes"], G,
  v=["a**3", "a**2", "a**R(12,5)", "a**4"], ans="a**6*a**2/a**5")

Q(P1, "08", "M", RE, "¿Cuál(es) de las siguientes expresiones es (son) igual(es) a $8^6$?"
  + afirm("$\\left(2^3\\right)^6$", "$2^{18}$", "$\\left(4^3\\right)^3$"),
  ["Solo I", "Solo I y II", "Solo II y III", "I, II y III"], 3,
  ["II y III también son iguales", "III también es igual: $4^9=2^{18}$", "I también es igual", ""], G, fijo=True,
  ok=(2**3)**6 == 2**18 == (4**3)**3 == 8**6)

Q(P1, "09", "A", RP, "¿Cuál es el resultado de $9^5+9^5+9^5$ escrito como una sola potencia en la base más pequeña "
  "posible?",
  ["$3^{10}$", "$3^{11}$", "$9^6$", "$27^5$"], 1,
  ["olvida el factor $3$", "", "suma $1$ al exponente de base $9$", "multiplica las bases $3\\cdot 9$"], G,
  v=["3**10", "3**11", "9**6", "27**5"], ans="3*9**5",
  nota="Se reemplazó la alternativa 3·9^5 (vale lo mismo que la respuesta) por 27^5.")

Q(P1, "05", "M", RP, "¿Cuál es el resultado de $2^{-1}+3^{-2}+5^{-1}$?",
  ["$\\dfrac{73}{90}$", "$\\dfrac{13}{15}$", "$-\\dfrac{73}{90}$", "$\\dfrac{3}{16}$"], 0,
  ["", "calcula $3^{-2}=\\dfrac{1}{6}$", "cree que el exponente negativo da un número negativo",
   "suma numeradores y denominadores"], G,
  v=["73/90", "13/15", "-73/90", "3/16"], ans="R(1,2)+R(1,9)+R(1,5)")

Q(P1, "09", "M", RP, "¿Cuál es el resultado de simplificar $\\dfrac{8^3\\cdot 4^2}{2^5}$?",
  ["$2^6$", "$2^8$", "$2^7$", "$2^9$"], 1,
  ["calcula $8^3=2^7$", "", "calcula $4^2=2^3$", "calcula $4^2=2^5$"], G, fijo=True,
  v=["2**6", "2**8", "2**7", "2**9"], ans="R(8**3*4**2,2**5)")

Q(P1, "07", "M", RP, "¿Cuál es la forma simplificada de $\\dfrac{2^{x+3}\\cdot 2^{2x+1}}{2^{x+1}}$?",
  ["$2^{2x+2}$", "$2^{2x+4}$", "$2^{2x+3}$", "$2^{3x+5}$"], 2,
  ["resta $1$ de más", "suma el exponente del denominador", "", "no divide"], G,
  v=["2**(2*x+2)", "2**(2*x+4)", "2**(2*x+3)", "2**(3*x+5)"], ans="2**(x+3)*2**(2*x+1)/2**(x+1)")

Q(P1, "10", "B", RE, "La masa de una bacteria es aproximadamente $0{,}00000032$ kg. ¿Cómo se expresa en notación "
  "científica?",
  ["$3{,}2\\cdot 10^{-6}$", "$3{,}2\\cdot 10^{-7}$", "$3{,}2\\cdot 10^{-8}$", "$3{,}2\\cdot 10^{-9}$"], 1,
  ["cuenta un lugar menos", "", "cuenta los ceros más uno", "cuenta todas las cifras decimales y una más"], G,
  fijo=True, v=["R(32,10)*10**-6", "R(32,10)*10**-7", "R(32,10)*10**-8", "R(32,10)*10**-9"], ans="R(32,10**8)")

Q(P1, "11", "M", RP, "¿Cuál es el resultado de $\\dfrac{0{,}00045\\cdot 120{.}000}{0{,}09}$ en notación científica?",
  ["$6\\cdot 10^{-1}$", "$6\\cdot 10^{0}$", "$6\\cdot 10^{1}$", "$6\\cdot 10^{2}$"], 3,
  ["cuenta mal los decimales", "divide por $9$ en vez de $0{,}09$", "divide por $0{,}9$ en vez de $0{,}09$", ""], G, fijo=True,
  v=["6*10**-1", "6", "60", "600"], ans="R(45,100000)*120000/R(9,100)")

Q(P1, "08", "A", RP, "¿Cuál es el valor de $\\left(\\dfrac{\\left(10^3\\right)^4\\cdot\\left(10^{-3}\\right)^3}"
  "{\\left(10^{-2}\\right)^4\\cdot\\left(10^{6}\\right)^2}\\right)^2$?",
  ["$\\dfrac{1}{10^2}$", "$\\dfrac{1}{10}$", "$10$", "$10^2$"], 0,
  ["", "olvida elevar al cuadrado", "invierte el cociente y olvida el cuadrado", "invierte el cociente"], G,
  fijo=True, v=["10**-2", "10**-1", "10", "100"], ans="((10**3)**4*(R(1,1000))**3/((R(1,100))**4*(10**6)**2))**2")

Q(P1, "12", "M", MO, "Una bacteria se divide en dos cada $3$ horas. Si se parte con una sola bacteria, ¿cuántas habrá "
  "después de $24$ horas?",
  ["$64$", "$128$", "$256$", "$48$"], 2,
  ["cuenta dos divisiones menos", "cuenta una división menos", "", "multiplica $24\\cdot 2$"], G,
  v=["64", "128", "256", "48"], ans="2**(24/3)")

Q(P1, "12", "M", MO, "Una sustancia radiactiva pierde la mitad de su masa cada $5$ años. Si inicialmente hay $640$ g, "
  "¿cuánta masa quedará después de $20$ años?",
  ["$40$ g", "$80$ g", "$160$ g", "$320$ g"], 0,
  ["", "cuenta una reducción menos", "divide por $4$ una sola vez", "divide por $2$ una sola vez"], G,
  v=["40", "80", "160", "320"], ans="640/2**(20/5)")

Q(P2, "05", "B", RE, "¿Cuál de las siguientes expresiones es equivalente a $\\sqrt[3]{x^5}$?",
  ["$x^{\\frac{3}{5}}$", "$x^{\\frac{5}{3}}$", "$x^{8}$", "$x^{15}$"], 1,
  ["invierte la fracción", "", "suma índice y exponente", "multiplica índice y exponente"], G,
  v=["x**R(3,5)", "x**R(5,3)", "x**8", "x**15"], ans="root(x**5,3)")

Q(P2, "06", "B", RE, "¿Cuál de las siguientes expresiones es equivalente a $x^{\\frac{3}{4}}$?",
  ["$\\sqrt[3]{x^4}$", "$\\sqrt[4]{x^3}$", "$\\sqrt{4x^3}$", "$\\left(\\sqrt{x}\\right)^4$"], 1,
  ["intercambia índice y exponente", "", "pone el índice como factor", "no considera el exponente $3$"], G,
  v=["root(x**4,3)", "root(x**3,4)", "sqrt(4*x**3)", "x**2"], ans="x**R(3,4)")

Q(RZ, "07", "B", RP, "¿Cuál es el resultado de simplificar $\\sqrt{50}+\\sqrt{8}$?",
  ["$9\\sqrt{2}$", "$7\\sqrt{2}$", "$5\\sqrt{2}+2\\sqrt{3}$", "$\\sqrt{58}$"], 1,
  ["simplifica $\\sqrt{8}=4\\sqrt{2}$", "", "simplifica mal $\\sqrt{8}$", "suma los radicandos"], G,
  v=["9*sqrt(2)", "7*sqrt(2)", "5*sqrt(2)+2*sqrt(3)", "sqrt(58)"], ans="sqrt(50)+sqrt(8)")

Q(RZ, "03", "M", RP, "Con $x>0$, ¿cuál es el resultado de simplificar $\\sqrt{2x}\\cdot\\sqrt{4x}\\cdot\\sqrt{8x}$?",
  ["$8x\\sqrt{2x}$", "$4x\\sqrt{2x}$", "$8x\\sqrt{x}$", "$64x^3$"], 2,
  ["deja un $2$ de más dentro de la raíz", "extrae mal el $64$", "", "olvida la raíz"], G,
  v=["8*x*sqrt(2*x)", "4*x*sqrt(2*x)", "8*x*sqrt(x)", "64*x**3"], ans="sqrt(2*x)*sqrt(4*x)*sqrt(8*x)")

Q(RZ, "04", "M", RP, "Con $a$ y $b$ positivos, ¿cuál es el resultado de simplificar "
  "$\\dfrac{\\sqrt{a^6b^3}}{\\sqrt{a^2b}}$?",
  ["$a^2\\sqrt{ab}$", "$a^3\\sqrt{b}$", "$a^2b$", "$a^2\\sqrt{b}$"], 2,
  ["resta mal los exponentes", "no divide las $a$", "", "olvida simplificar $\\sqrt{b^2}$"], G,
  v=["a**2*sqrt(a*b)", "a**3*sqrt(b)", "a**2*b", "a**2*sqrt(b)"], ans="sqrt(a**6*b**3)/sqrt(a**2*b)")

Q(RZ, "03", "M", AR, COMB + afirm("$\\sqrt{\\sqrt{16}}=2$", "$\\sqrt{5}\\cdot\\sqrt{20}=10$",
                                   "$\\sqrt{9}+\\sqrt{25}=\\sqrt{34}$"),
  ["Solo I", "Solo I y II", "Solo II y III", "I, II y III"], 1,
  ["II también es verdadera", "", "I es verdadera y III es falsa", "III es falsa: $3+5\\neq\\sqrt{34}$"], G,
  fijo=True, manual=True)

Q(RZ, "02", "M", RP, "¿Cuál es el valor de $\\sqrt{\\left(3-3\\sqrt{2}\\right)^2}$?",
  ["$3-3\\sqrt{2}$", "$9-6\\sqrt{2}$", "$3\\sqrt{2}-3$", "$1-\\sqrt{2}$"], 2,
  ["no considera que la raíz es positiva", "eleva solo el primer término", "", "simplifica el $3$ y olvida el valor absoluto"],
  G, v=["3-3*sqrt(2)", "9-6*sqrt(2)", "3*sqrt(2)-3", "1-sqrt(2)"], ans="Abs(3-3*sqrt(2))")

Q(RZ, "10", "B", RP, "¿Cuál es el resultado de racionalizar $\\dfrac{3}{\\sqrt{5}}$?",
  ["$\\dfrac{3\\sqrt{5}}{5}$", "$\\dfrac{5\\sqrt{3}}{3}$", "$\\dfrac{3\\sqrt{5}}{25}$", "$\\sqrt{15}$"], 0,
  ["", "intercambia los números", "calcula $\\sqrt{5}\\cdot\\sqrt{5}=25$", "multiplica numerador y denominador"], G,
  v=["3*sqrt(5)/5", "5*sqrt(3)/3", "3*sqrt(5)/25", "sqrt(15)"], ans="3/sqrt(5)")

Q(RZ, "10", "A", RP, "Con $a>0$, ¿cuál es el resultado de racionalizar $\\dfrac{6}{\\sqrt[4]{3a^2}}$?",
  ["$\\dfrac{6\\sqrt[4]{9a^2}}{3}$", "$\\dfrac{2\\sqrt[4]{27a^4}}{a}$", "$\\dfrac{6\\sqrt[4]{3a^2}}{3a}$",
   "$\\dfrac{2\\sqrt[4]{27a^2}}{a}$"], 3,
  ["completa mal los exponentes", "completa mal el exponente de $a$", "amplifica por la misma raíz", ""], G,
  v=["6*root(9*a**2,4)/3", "2*root(27*a**4,4)/a", "6*root(3*a**2,4)/(3*a)", "2*root(27*a**2,4)/a"],
  ans="6/root(3*a**2,4)")

Q(RZ, "11", "M", RP, "¿Cuál es el resultado de racionalizar $\\dfrac{5}{\\sqrt{3}-\\sqrt{2}}$?",
  ["$5\\left(\\sqrt{3}+\\sqrt{2}\\right)$", "$\\dfrac{5\\left(\\sqrt{3}+\\sqrt{2}\\right)}{\\sqrt{3}-\\sqrt{2}}$",
   "$5\\sqrt{3}+\\sqrt{2}$", "$\\sqrt{3}+5\\sqrt{2}$"], 0,
  ["", "no simplifica el denominador", "multiplica solo el primer término por $5$",
   "multiplica solo el segundo término por $5$"], G,
  v=["5*(sqrt(3)+sqrt(2))", "5*(sqrt(3)+sqrt(2))/(sqrt(3)-sqrt(2))", "5*sqrt(3)+sqrt(2)", "sqrt(3)+5*sqrt(2)"],
  ans="5/(sqrt(3)-sqrt(2))")

Q(RZ, "12", "M", RP, "¿Cuál es el orden creciente de los números $2\\sqrt{3}$, $3\\sqrt{2}$, $\\sqrt{19}$ y $6$?",
  ["$\\sqrt{19},\\ 2\\sqrt{3},\\ 3\\sqrt{2},\\ 6$", "$2\\sqrt{3},\\ 3\\sqrt{2},\\ \\sqrt{19},\\ 6$",
   "$3\\sqrt{2},\\ \\sqrt{19},\\ 2\\sqrt{3},\\ 6$", "$3\\sqrt{2},\\ 2\\sqrt{3},\\ \\sqrt{19},\\ 6$"], 1,
  ["compara solo los radicandos", "", "ordena sin introducir los factores", "compara solo los factores externos"], G,
  ok=sorted([12, 18, 19, 36]) == [12, 18, 19, 36])

Q(RZ, "06", "A", RP, "Con todas las letras positivas, ¿cuál es el resultado de introducir los factores en la raíz "
  "$\\dfrac{2x^2y^3}{a^2}\\cdot\\sqrt[3]{\\dfrac{2x}{y}}$?",
  ["$\\sqrt[3]{\\dfrac{4x^3y^4}{a^2}}$", "$\\sqrt[3]{\\dfrac{8x^5y^6}{a^4}}$", "$\\sqrt[3]{\\dfrac{16x^7y^8}{a^6}}$",
   "$\\sqrt[3]{\\dfrac{12x^6y^7}{a^5}}$"], 2,
  ["no eleva los factores al cubo", "eleva al cuadrado en vez de al cubo", "", "multiplica los exponentes por $3$ sin restar"],
  G, v=["root(4*x**3*y**4/a**2,3)", "root(8*x**5*y**6/a**4,3)", "root(16*x**7*y**8/a**6,3)", "root(12*x**6*y**7/a**5,3)"],
  ans="2*x**2*y**3/a**2*root(2*x/y,3)")

Q(RZ, "05", "M", RP, "Con $x>0$, ¿cuál es el resultado de descomponer (simplificar) $\\sqrt{72x^5}$?",
  ["$6x^2\\sqrt{2x}$", "$6x\\sqrt{2x}$", "$12x^2\\sqrt{2x}$", "$6x^2\\sqrt{2x^3}$"], 0,
  ["", "extrae solo una $x$", "extrae $\\sqrt{72}=12$", "extrae mal las $x$"], G,
  v=["6*x**2*sqrt(2*x)", "6*x*sqrt(2*x)", "12*x**2*sqrt(2*x)", "6*x**2*sqrt(2*x**3)"], ans="sqrt(72*x**5)",
  nota="La alternativa 6x√(2x²) valía lo mismo que la respuesta; se cambió por 6x√(2x).")

Q(RZ, "10", "M", RP, "Con $x>0$, ¿cuál es el resultado de racionalizar y simplificar $\\dfrac{3x}{\\sqrt{2x}}$?",
  ["$3\\sqrt{2x}$", "$\\dfrac{3\\sqrt{2x}}{2}$", "$\\sqrt{6x}$", "$\\dfrac{3x\\sqrt{2x}}{2}$"], 1,
  ["olvida el $2$ del denominador", "", "multiplica los números dentro de la raíz", "no simplifica la $x$"], G,
  v=["3*sqrt(2*x)", "3*sqrt(2*x)/2", "sqrt(6*x)", "3*x*sqrt(2*x)/2"], ans="3*x/sqrt(2*x)",
  nota="La alternativa 3√(x/2) también era correcta; se reemplazó por 3x√(2x)/2.")

Q(RZ, "11", "A", AR, "Con $a$ y $b$ positivos, ¿cuál(es) de las siguientes igualdades es (son) verdadera(s)?"
  + afirm("$\\dfrac{6a^2}{\\sqrt{ab}}=\\dfrac{6a\\sqrt{ab}}{b}$", "$\\dfrac{1}{\\sqrt{2}+\\sqrt{3}}=\\sqrt{3}-\\sqrt{2}$",
          "$\\dfrac{1}{\\sqrt[5]{a^2b^3}}=\\dfrac{\\sqrt[5]{a^3b^2}}{ab}$"),
  ["Solo II", "Solo I y II", "Solo I y III", "I, II y III"], 3,
  ["I y III también son verdaderas", "III también es verdadera", "II también es verdadera", ""], G, fijo=True,
  manual=True)

Q(RZ, "08", "A", RP, "¿Cuál es el valor de $\\dfrac{1}{\\sqrt{7+4\\sqrt{3}}\\cdot\\sqrt{7-4\\sqrt{3}}}$?",
  ["$1$", "$\\dfrac{1}{97}$", "$\\dfrac{1}{7}$", "$\\dfrac{1}{14}$"], 0,
  ["", "suma $49+48$ en vez de restar", "cree que el producto de las raíces es $7$", "suma las raíces"], G,
  v=["1", "1/97", "1/7", "1/14"], ans="1/(sqrt(7+4*sqrt(3))*sqrt(7-4*sqrt(3)))",
  nota="Era el desafío de desarrollo; se convirtió en pregunta de alternativas.")

# ---------------------------------------------------------------------- Potencias (evaluación de 1° medio)
Q(P1, "04", "M", AR, "¿Cuál de los siguientes enunciados es CORRECTO?",
  ["$x^2+x^2=x^4$", "$3^5:3^2=3^{7}$", "$\\left(2^3\\right)^4=2^{81}$", "$-\\left(5\\right)^0=-1$"], 3,
  ["suma exponentes en una adición", "suma exponentes en una división", "eleva exponente a exponente", ""], H,
  ok=-(5**0) == -1)

Q(P1, "06", "B", RP, "¿Cuál es el resultado de $a^5\\cdot a^{-4}\\cdot a^3$ expresado como una potencia?",
  ["$a^{-60}$", "$a^{4}$", "$a^{6}$", "$a^{12}$"], 1,
  ["multiplica los exponentes", "", "suma $4$ y resta $3$", "ignora el signo de $-4$"], H,
  v=["a**-60", "a**4", "a**6", "a**12"], ans="a**5*a**-4*a**3")

Q(P1, "09", "M", RP, "¿Cuál es el resultado de $4^3\\cdot 8^4$ expresado como una potencia?",
  ["$12^7$", "$32^7$", "$2^7$", "$2^{18}$"], 3,
  ["suma bases y exponentes", "multiplica bases y suma exponentes", "suma los exponentes sin cambiar de base", ""], H,
  v=["12**7", "32**7", "2**7", "2**18"], ans="4**3*8**4")

Q(P1, "05", "M", RE, "Considera la expresión $3^{-2}+2^{-2}-3^{-1}$. ¿Cuál(es) de las siguientes expresiones es (son) "
  "igual(es) a su resultado?" + afirm("$\\left(\\dfrac{1}{6}\\right)^2$", "$6^{-2}$", "$\\dfrac{1}{6^2}$"),
  ["Solo I", "Solo I y III", "Solo II y III", "I, II y III"], 3,
  ["II y III también lo son", "II también lo es", "I también lo es", ""], H, fijo=True,
  ok=Fr(1, 9) + Fr(1, 4) - Fr(1, 3) == Fr(1, 36))

Q(P1, "06", "M", AR, COMB + afirm("$\\left(\\dfrac{3}{4}\\right)^{-1}=\\dfrac{4}{3}$", "$2^3\\cdot 5^3=10^3$",
                                   "$\\dfrac{8^5}{2^5}=4^5$"),
  ["Solo I y II", "Solo I y III", "Solo II y III", "I, II y III"], 3,
  ["III también es verdadera", "II también es verdadera", "I también es verdadera", ""], H, fijo=True,
  ok=Fr(4, 3) == 1 / Fr(3, 4) and 2**3 * 5**3 == 10**3 and 8**5 // 2**5 == 4**5)

Q(P8, "01", "B", RP, "¿Qué número representa la potencia $5^4$?",
  ["$20$", "$25$", "$125$", "$625$"], 3,
  ["multiplica base por exponente", "calcula $5^2$", "calcula $5^3$", ""], H, fijo=True,
  v=["20", "25", "125", "625"], ans="5**4")

Q(P1, "07", "B", RP, "¿Cuál es el resultado de reducir $\\dfrac{4^6\\cdot 4^9}{4^6\\cdot 4^4}$?",
  ["$4^9$", "$4^7$", "$4^5$", "$4^3$"], 2,
  ["no divide por $4^4$", "resta mal los exponentes", "", "divide los exponentes"], H, fijo=True,
  v=["4**9", "4**7", "4**5", "4**3"], ans="R(4**15,4**10)")

Q(P1, "05", "M", RP, "¿Cuál es el resultado de $\\left(\\dfrac{1}{3}\\right)^{-2}-\\left(\\dfrac{1}{9}\\right)^{-1}$?",
  ["$-6$", "$0$", "$18$", "$6$"], 1,
  ["calcula $\\left(\\frac13\\right)^{-2}=3$", "", "cree que $\\left(\\frac19\\right)^{-1}=-9$",
   "calcula $\\left(\\frac19\\right)^{-1}=3$"], H, v=["-6", "0", "18", "6"], ans="R(1,3)**-2-R(1,9)**-1")

Q(P1, "08", "M", RP, "¿Cuál es el resultado de aplicar propiedades en $\\left(8a^3b^2\\right)^5$?",
  ["$8a^3b^{10}$", "$2^{15}a^{15}b^{10}$", "$8^5a^8b^{7}$", "$2^{15}a^{15}b^{7}$"], 1,
  ["eleva solo el último factor", "", "suma los exponentes", "suma el exponente de $b$"], H,
  v=["8*a**3*b**10", "2**15*a**15*b**10", "8**5*a**8*b**7", "2**15*a**15*b**7"], ans="(8*a**3*b**2)**5")

Q(P1, "09", "M", RP, "¿Cuál es el resultado de $4^5+4^5+4^5+4^5$ expresado como una potencia de base $2$?",
  ["$16^5$", "$2^5$", "$2^{10}$", "$2^{12}$"], 3,
  ["suma las bases", "suma mal y cambia de base", "olvida el factor $4$", ""], H, fijo=True,
  v=["16**5", "2**5", "2**10", "2**12"], ans="4*4**5",
  nota="Se reemplazó la alternativa 4^5 porque vale lo mismo que 2^10.")

Q(P1, "01", "M", AR, COMB + afirm("$5^3+5^3+5^3+5^3+5^3=5^4$",
                                   "Todo número distinto de cero elevado a cero es igual a $1$.",
                                   "$\\left(-3\\right)^2=9$"),
  ["Solo II", "Solo I y III", "Solo II y III", "I, II y III"], 3,
  ["I y III también son verdaderas", "II también es verdadera", "I también es verdadera", ""], H, fijo=True,
  ok=5 * 5**3 == 5**4 and (-3)**2 == 9)

Q(P1, "09", "M", RP, "¿Cuál es el resultado de $\\dfrac{27^3\\cdot 8^2}{4^3\\cdot 9^4}$?",
  ["$3^{-1}$", "$3^1$", "$3^3$", "$3^4$"], 1,
  ["invierte el cociente", "", "calcula $9^4=3^6$", "calcula $9^4=3^5$"], H, fijo=True,
  v=["R(1,3)", "3", "27", "81"], ans="R(27**3*8**2,4**3*9**4)")

Q(P1, "03", "M", RP, "¿Cuál es el resultado de $(0{,}6)^{-2}$?",
  ["$\\dfrac{10}{6}$", "$\\dfrac{25}{9}$", "$\\dfrac{25}{3}$", "$\\dfrac{10}{3}$"], 1,
  ["olvida elevar al cuadrado", "", "eleva solo el numerador", "multiplica por $2$ en vez de elevar"], H, fijo=True,
  v=["10/6", "25/9", "25/3", "10/3"], ans="R(6,10)**-2")

Q(P1, "01", "M", RP, "¿Cuál es el resultado de $-4^2\\cdot 5^2$?",
  ["$-400$", "$-80$", "$80$", "$400$"], 0,
  ["", "multiplica base por exponente", "multiplica base por exponente e ignora el signo",
   "eleva también el signo: $(-4)^2$"], H, fijo=True, v=["-400", "-80", "80", "400"], ans="-4**2*5**2")

Q(P8, "11", "M", MO, "En un cajón hay $9$ cajas, en cada caja hay $9$ bolsas y en cada bolsa hay $3$ tuercas. "
  "¿Cuántas tuercas hay en $3$ cajones iguales?",
  ["$3^5$", "$3^6$", "$3^7$", "$3^8$"], 1,
  ["olvida los $3$ cajones", "", "cuenta un factor $3$ de más", "escribe $9=3^3$"], H, fijo=True,
  v=["3**5", "3**6", "3**7", "3**8"], ans="3*9*9*3")

Q(P8, "10", "M", MO, "Una persona ahorra cada semana el quíntuple de lo que ahorró la semana anterior. Si la primera "
  "semana ahorró $\\$\\,5$, ¿cuánto ahorrará la cuarta semana?",
  ["$\\$\\,5^3$", "$\\$\\,5^4$", "$\\$\\,5^5$", "$\\$\\,5\\cdot 4$"], 1,
  ["cuenta una semana menos", "", "cuenta una semana más", "multiplica en vez de elevar"], H,
  v=["5**3", "5**4", "5**5", "20"], ans="5*5**3")

Q(P1, "10", "B", RE, "¿Cuál es la notación científica de $0{,}00000000000008$?",
  ["$8\\cdot 10^{-12}$", "$8\\cdot 10^{-13}$", "$8\\cdot 10^{-14}$", "$8\\cdot 10^{-15}$"], 2,
  ["cuenta dos ceros menos", "cuenta solo los ceros después de la coma", "", "cuenta un lugar de más"], H, fijo=True,
  v=["8*10**-12", "8*10**-13", "8*10**-14", "8*10**-15"], ans="R(8,10**14)",
  ok=len("00000000000008") == 14)

Q("7B-NUM-POT", "10", "B", RE, "¿Cuál es la notación científica del número $3{.}560{.}000{.}000{.}000{.}000$?",
  ["$3{,}56\\cdot 10^{13}$", "$3{,}56\\cdot 10^{14}$", "$3{,}56\\cdot 10^{15}$", "$3{,}56\\cdot 10^{16}$"], 2,
  ["cuenta solo los ceros", "cuenta un lugar menos", "", "cuenta todas las cifras"], H, fijo=True,
  v=["R(356,100)*10**13", "R(356,100)*10**14", "R(356,100)*10**15", "R(356,100)*10**16"], ans="3560000000000000")

Q(P1, "11", "M", RP, "¿Cuál es el resultado de $\\dfrac{0{,}0004\\cdot 0{,}00000001}{0{,}002\\cdot 0{,}000002}$?",
  ["$10^{-2}$", "$10^{-3}$", "$2\\cdot 10^{-2}$", "$2\\cdot 10^{-4}$"], 1,
  ["cuenta mal los decimales", "", "divide mal $4:4$", "divide $4:2$ y cuenta mal los decimales"], H, fijo=True,
  v=["10**-2", "10**-3", "2*10**-2", "2*10**-4"], ans="R(4,10**4)*R(1,10**8)/(R(2,1000)*R(2,10**6))")

Q(P1, "12", "M", MO, "Una población de bacterias se triplica cada $4$ horas. Si inicialmente hay $500$ bacterias, "
  "¿cuántas habrá después de $12$ horas?",
  ["$1{.}500$", "$4{.}500$", "$13{.}500$", "$27{.}000$"], 2,
  ["triplica una sola vez", "triplica dos veces", "", "multiplica por $3^3$ y por $2$"], H, fijo=True,
  v=["1500", "4500", "13500", "27000"], ans="500*3**3")

Q(P1, "12", "M", MO, "Un medicamento se elimina del cuerpo reduciendo su cantidad a la mitad cada $6$ horas. Si la dosis "
  "inicial es de $160$ mg, ¿cuánto queda después de $18$ horas?",
  ["$80$ mg", "$20$ mg", "$10$ mg", "$5$ mg"], 1,
  ["reduce una sola vez", "", "reduce cuatro veces", "reduce cinco veces"], H,
  v=["80", "20", "10", "5"], ans="160/2**3")

# =====================================================================================================
# Raíces (ficha de trabajo de 4° medio, 45 preguntas de 5 alternativas)
# =====================================================================================================
Q(P2, "05", "B", RE, "¿Cuál es la expresión de la raíz $\\sqrt[3]{5^2}$ como potencia?",
  ["$5^{\\frac{3}{2}}$", "$5^{-\\frac{3}{2}}$", "$5^{\\frac{2}{3}}$", "$5^{\\frac{2}{5}}$"], 2,
  ["invierte la fracción", "invierte la fracción y agrega un signo", "", "usa la base como denominador"], F,
  v=["5**R(3,2)", "5**R(-3,2)", "5**R(2,3)", "5**R(2,5)"], ans="root(25,3)")

Q(P2, "06", "M", RE, "¿Cuál es la expresión de la potencia $7^{-\\frac{3}{5}}$ como raíz?",
  ["$-\\sqrt[5]{7^3}$", "$\\dfrac{1}{\\sqrt[3]{7^5}}$", "$\\sqrt[5]{-7^3}$", "$\\dfrac{1}{\\sqrt[5]{7^3}}$"], 3,
  ["cree que el exponente negativo da un número negativo", "intercambia índice y exponente",
   "pone el signo dentro de la raíz", ""], F,
  v=["-root(7**3,5)", "1/root(7**5,3)", "-root(7**3,5)*2", "1/root(7**3,5)"], ans="7**R(-3,5)",
  nota="Para la comprobación, la alternativa C se trata como número negativo (distinto de la clave).")

Q(P2, "08", "B", RP, "¿Cuál es el resultado de $\\sqrt[3]{\\sqrt{2}}$?",
  ["$\\sqrt[6]{6}$", "$\\sqrt{2}$", "$\\sqrt[6]{2}$", "$2$"], 2,
  ["multiplica índices y los pone como radicando", "olvida la raíz cúbica", "", "cree que las raíces se anulan"], F,
  v=["root(6,6)", "sqrt(2)", "root(2,6)", "2"], ans="root(sqrt(2),3)")

Q(RZ, "11", "M", RP, "¿Cuál es el resultado de $\\dfrac{\\sqrt{2}}{1+\\sqrt{2}}$?",
  ["$2-\\sqrt{2}$", "$\\sqrt{2}-2$", "$\\dfrac{2-\\sqrt{2}}{3}$", "$\\dfrac{\\sqrt{2}-2}{3}$"], 0,
  ["", "calcula el denominador como $2-1$ con el orden invertido", "calcula el denominador como $1+2$",
   "invierte el orden y suma en el denominador"], F,
  v=["2-sqrt(2)", "sqrt(2)-2", "(2-sqrt(2))/3", "(sqrt(2)-2)/3"], ans="sqrt(2)/(1+sqrt(2))")

Q(RZ, "10", "B", RP, "¿Cuál es el resultado de racionalizar $\\dfrac{2}{\\sqrt{2}}$?",
  ["$\\sqrt{2}$", "$2\\sqrt{2}$", "$\\dfrac{\\sqrt{2}}{2}$", "$2$"], 0,
  ["", "no divide por $2$", "olvida el $2$ del numerador", "cree que $\\sqrt{2}\\cdot\\sqrt{2}$ se cancela con el $2$"], F,
  v=["sqrt(2)", "2*sqrt(2)", "sqrt(2)/2", "2"], ans="2/sqrt(2)",
  nota="En la original la respuesta correcta (√2) solo aparecía como «Ninguna de las anteriores».")

Q(RZ, "11", "A", RP, "¿Cuál es el resultado de $\\dfrac{1}{\\sqrt{5}-1}-\\dfrac{1}{\\sqrt{5}+1}$?",
  ["$0$", "$0{,}25$", "$0{,}5$", "$1$"], 2,
  ["cree que las fracciones se anulan", "olvida el factor $2$ del numerador", "", "calcula el denominador como $5-1-2$"], F,
  fijo=True, v=["0", "R(1,4)", "R(1,2)", "1"], ans="1/(sqrt(5)-1)-1/(sqrt(5)+1)")

Q(RZ, "09", "M", RP, "¿Cuál es el valor de $\\sqrt{3\\sqrt{2}}$?",
  ["$\\sqrt{6}$", "$\\sqrt{18}$", "$\\sqrt{\\sqrt{6}}$", "$\\sqrt[4]{18}$"], 3,
  ["multiplica $3\\cdot 2$ dentro de la raíz", "introduce el $3$ y olvida la raíz exterior", "multiplica $3\\cdot 2$", ""],
  F, v=["sqrt(6)", "sqrt(18)", "root(6,4)", "root(18,4)"], ans="sqrt(3*sqrt(2))")

Q(P2, "04", "M", RP, "¿Cuál es el valor de $4^{-\\frac{1}{4}}$?",
  ["$-16$", "$-\\sqrt{0{,}5}$", "$-\\dfrac{1}{16}$", "$\\sqrt{0{,}5}$"], 3,
  ["multiplica y agrega un signo", "cree que el exponente negativo da un número negativo",
   "eleva al cuadrado y agrega un signo", ""], F, fijo=True,
  v=["-16", "-sqrt(R(1,2))", "-R(1,16)", "sqrt(R(1,2))"], ans="4**R(-1,4)")

Q(P2, "01", "M", AR, "¿Cuál(es) de las siguientes afirmaciones es (son) verdadera(s)?"
  + afirm("$\\sqrt{-3}\\in\\mathbb{R}$", "$\\sqrt[5]{-5}\\in\\mathbb{R}$", "$(-24)^{-\\frac{1}{4}}\\in\\mathbb{R}$"),
  ["Solo I", "Solo II", "Solo III", "Solo I y II"], 1,
  ["raíz par de un negativo", "", "raíz cuarta de un negativo", "I es falsa"], F, fijo=True, manual=True)

Q(RZ, "12", "M", RP, "¿Entre qué números enteros consecutivos se encuentra $-\\sqrt[3]{42}$?",
  ["Entre $6$ y $7$", "Entre $-3$ y $-4$", "Entre $-4$ y $-5$", "Entre $-6$ y $-7$"], 1,
  ["calcula la raíz cuadrada e ignora el signo", "", "aproxima mal la raíz cúbica", "calcula la raíz cuadrada"], F,
  ok=-4 < -42 ** (1 / 3) < -3)

Q(RZ, "03", "B", RP, "¿A qué es igual el producto $\\sqrt{3}\\cdot\\sqrt{2}$?",
  ["$\\sqrt{24}$", "$\\sqrt{5}$", "$\\sqrt{6}$", "$\\sqrt{54}$"], 2,
  ["multiplica por $4$", "suma los radicandos", "", "multiplica por $9$"], F,
  v=["sqrt(24)", "sqrt(5)", "sqrt(6)", "sqrt(54)"], ans="sqrt(3)*sqrt(2)")

Q(RZ, "12", "A", AR, "¿Cuál(es) de las siguientes desigualdades es (son) FALSA(S)?"
  + afirm("$3\\sqrt{3}<\\sqrt{7}<6$", "$\\sqrt{2}<\\sqrt{13}<2\\sqrt{3}$", "$4\\sqrt{2}<\\sqrt{37}<7$"),
  ["Solo I", "Solo II", "Solo I y II", "Solo II y III"], 2,
  ["II también es falsa: $2\\sqrt3=\\sqrt{12}$", "I también es falsa: $3\\sqrt3=\\sqrt{27}$", "",
   "III es verdadera: $\\sqrt{32}<\\sqrt{37}<\\sqrt{49}$"], F, fijo=True,
  ok=[not (27 < 7 < 36), not (2 < 13 < 12), 32 < 37 < 49] == [True, True, True])

Q(RZ, "07", "M", RP, "¿Cuál es el resultado de $5\\sqrt{5}+3\\sqrt{20}-3\\sqrt{45}$?",
  ["$9\\sqrt{5}$", "$5\\sqrt{5}$", "$2\\sqrt{5}$", "$\\sqrt{5}$"], 2,
  ["suma el último término", "simplifica $\\sqrt{20}=\\sqrt{5}$ y $\\sqrt{45}=\\sqrt{5}$", "", "simplifica $3\\sqrt{20}=5\\sqrt{5}$"],
  F, v=["9*sqrt(5)", "5*sqrt(5)", "2*sqrt(5)", "sqrt(5)"], ans="5*sqrt(5)+3*sqrt(20)-3*sqrt(45)")

Q(RE2, "01", "M", AR, "¿Cuál(es) de los siguientes números representa(n) un número real?"
  + afirm("$\\sqrt{5}-\\sqrt{-19}$", "$\\sqrt[4]{-16}$", "$\\dfrac{5}{0}$"),
  ["Solo I", "Solo I y II", "Todos ellos", "Ninguno de ellos"], 3,
  ["$\\sqrt{-19}$ no es real", "ninguno es real", "ninguno es real", ""], F, fijo=True, manual=True)

Q(RZ, "11", "A", RP, "¿Cuál es el resultado de $\\dfrac{12}{2\\sqrt{3}-3\\sqrt{2}}$?",
  ["$24\\sqrt{3}+36\\sqrt{2}$", "$-4\\sqrt{3}-6\\sqrt{2}$", "$6\\sqrt{2}-4\\sqrt{3}$", "$4\\sqrt{3}+6\\sqrt{2}$"], 1,
  ["no divide por el denominador", "", "amplifica por la misma expresión", "calcula el denominador como $18-12$"], F,
  v=["24*sqrt(3)+36*sqrt(2)", "-4*sqrt(3)-6*sqrt(2)", "6*sqrt(2)-4*sqrt(3)", "4*sqrt(3)+6*sqrt(2)"],
  ans="12/(2*sqrt(3)-3*sqrt(2))")

Q("2M-NUM-RAIZ", "01", "A", RP, "¿Cuál es el valor de $\\dfrac{\\sqrt[3]{(-2)^3}-\\sqrt{(-5)^2}}{\\sqrt[5]{-5^5}}$?",
  ["$-\\dfrac{7}{5}$", "$-\\dfrac{3}{5}$", "$\\dfrac{7}{5}$", "$\\dfrac{3}{5}$"], 2,
  ["olvida el signo del denominador", "calcula $\\sqrt{(-5)^2}=-5$ y olvida un signo", "", "calcula $\\sqrt{(-5)^2}=-5$"],
  F, fijo=True, v=["-R(7,5)", "-R(3,5)", "R(7,5)", "R(3,5)"], ans="(-2-5)/(-5)")

Q(RZ, "10", "M", RP, "Con $a>0$, ¿cuál es el resultado de racionalizar $\\dfrac{1}{\\sqrt[6]{a^4}}$?",
  ["$\\dfrac{\\sqrt[3]{a}}{a}$", "$\\sqrt[3]{a^2}$", "$\\dfrac{a}{\\sqrt[3]{a^2}}$", "$\\sqrt[3]{a^4}$"], 0,
  ["", "olvida el denominador", "no racionaliza: invierte la expresión", "simplifica mal el índice"], F,
  v=["root(a,3)/a", "root(a**2,3)", "a/root(a**2,3)", "root(a**4,3)"], ans="1/root(a**4,6)",
  nota="En la original ninguna alternativa era correcta; la respuesta es ∛a/a.")

Q(RZ, "09", "A", RP, "Con $p>0$, ¿a qué es equivalente la expresión $\\sqrt{p^3}\\cdot\\sqrt[3]{p^2}\\cdot\\sqrt[4]{p}$?",
  ["$\\sqrt[12]{p^{29}}$", "$\\sqrt[9]{p^{6}}$", "$\\sqrt[24]{p^{6}}$", "$\\sqrt[12]{p^{6}}$"], 0,
  ["", "suma índices y exponentes", "multiplica los índices y suma los exponentes", "usa el m.c.m. y suma los exponentes sin amplificar"],
  F, v=["root(p**29,12)", "root(p**6,9)", "root(p**6,24)", "root(p**6,12)"], ans="sqrt(p**3)*root(p**2,3)*root(p,4)",
  nota="En la original ninguna alternativa era correcta; el resultado es la raíz 12 de p^29.")

Q(RZ, "04", "M", RP, "Con $x$ e $y$ positivos, ¿cuál es el valor de $\\dfrac{\\sqrt{75x^3y}}{\\sqrt{3xy}}$?",
  ["$25x^2$", "$5x^2y$", "$\\sqrt{5x^2y}$", "$5x$"], 3,
  ["no saca la raíz", "resta mal los exponentes", "divide mal dentro de la raíz", ""], F,
  v=["25*x**2", "5*x**2*y", "sqrt(5*x**2*y)", "5*x"], ans="sqrt(75*x**3*y)/sqrt(3*x*y)")

Q(RZ, "05", "A", AR, COMB + afirm("$\\sqrt{48}-\\sqrt{300}+\\sqrt{27}=-3\\sqrt{3}$",
                                   "$\\left(\\dfrac{1+\\sqrt{3}}{\\sqrt{3}}\\right)^{-2}=\\dfrac{3\\sqrt{3}}{2}-3$",
                                   "$\\sqrt[5]{x^5y^6z^7}=xyz\\sqrt[5]{yz^2}$, con $x$, $y$, $z$ positivos."),
  ["Solo I", "Solo III", "Solo I y III", "I, II y III"], 2,
  ["III también es verdadera", "I también es verdadera", "", "II es falsa: el resultado es $3-\\dfrac{3\\sqrt3}{2}$"], F,
  fijo=True, manual=True)

Q(RZ, "02", "M", RP, "¿Cuál es el valor de $\\sqrt{\\left(2-\\sqrt{5}\\right)^2}$?",
  ["$2-\\sqrt{5}$", "$\\sqrt{5}-2$", "$2+\\sqrt{5}$", "$\\sqrt{5}$"], 1,
  ["no considera que la raíz es positiva", "", "cambia el signo de un término", "cree que el $2$ se anula"], F,
  v=["2-sqrt(5)", "sqrt(5)-2", "2+sqrt(5)", "sqrt(5)"], ans="Abs(2-sqrt(5))")

Q(RZ, "03", "A", AR, "Si $a=\\sqrt{3}$, $b=\\sqrt{6}$ y $c=\\sqrt{5}$, ¿cuál(es) de las siguientes expresiones es (son) "
  "igual(es) a $\\sqrt{90}$?" + afirm("$\\dfrac{abc}{\\sqrt{a^2b^2c^2}}$", "$\\sqrt{a^2b^2c^2}$", "$\\sqrt{a^2bc}$"),
  ["Solo I", "Solo II", "Solo III", "Solo I y II"], 1,
  ["I vale $1$", "", "III vale $\\sqrt{3\\sqrt{30}}$", "I vale $1$"], F, fijo=True,
  ok=3 * 6 * 5 == 90)

Q(P2, "07", "A", RP, "¿Cuál es el resultado de $\\sqrt{(0{,}25)^{n-2}}$?",
  ["$\\dfrac{2}{2^n}$", "$\\dfrac{1}{2^n}$", "$\\dfrac{4}{2^n}$", "$2^n$"], 2,
  ["calcula $2^{-(n-1)}$", "olvida el $-2$ del exponente", "", "olvida que $0{,}25=2^{-2}$"], F, fijo=True,
  v=["2/2**n", "1/2**n", "4/2**n", "2**n"], ans="sqrt(R(1,4)**(n-2))")

Q(RZ, "09", "A", RP, "¿Cuál es el resultado de $\\dfrac{\\sqrt[6]{16}}{\\sqrt{2}\\cdot\\sqrt[3]{2}}$?",
  ["$\\dfrac{1}{\\sqrt[6]{2}}$", "$\\sqrt[6]{2}$", "$1$", "$\\sqrt[3]{2}$"], 0,
  ["", "resta los exponentes en orden inverso", "cree que $16=2^5$", "simplifica $\\sqrt[6]{16}=\\sqrt[3]{4}$ y divide mal"],
  F, v=["1/root(2,6)", "root(2,6)", "1", "root(2,3)"], ans="root(16,6)/(sqrt(2)*root(2,3))",
  nota="En la original ninguna alternativa era correcta; el resultado es 2^(-1/6).")

Q(RZ, "12", "A", RP, "¿Cuál es el orden decreciente de $a=\\dfrac{\\sqrt{5}}{2}$, $b=\\dfrac{10}{3\\sqrt{5}}$ y "
  "$c=\\dfrac{5}{\\sqrt{125}}$?",
  ["$b>c>a$", "$b>a>c$", "$a>c>b$", "$a>b>c$"], 1,
  ["calcula mal $c$", "", "ordena de forma creciente… parcialmente", "calcula mal $b$"], F, fijo=True,
  ok=__import__("math").sqrt(5) / 2 < 10 / (3 * __import__("math").sqrt(5)) and 5 / 125 ** 0.5 < __import__("math").sqrt(5) / 2)

Q(RE2, "11", "A", AR, "Si $a$ y $b$ son números racionales positivos, ¿cuál(es) de las siguientes afirmaciones es "
  "(son) siempre verdadera(s)?" + afirm("$(ab)^2+b^2$ es un número racional.", "$\\sqrt{ab}$ es un número racional.",
                                       "$(a+b)^{\\frac{1}{3}}$ es un número irracional."),
  ["Solo I", "Solo I y II", "Solo I y III", "I, II y III"], 0,
  ["", "con $a=1$, $b=2$, $\\sqrt{2}$ no es racional", "con $a=4$, $b=4$, $\\sqrt[3]{8}=2$", "II y III no siempre se cumplen"],
  F, fijo=True, manual=True)

Q(RZ, "10", "A", RP, "¿Cuál es el resultado de $\\dfrac{5}{\\sqrt[3]{-5}}$?",
  ["$-\\sqrt[3]{25}$", "$\\sqrt[3]{25}$", "$-\\sqrt[3]{5}$", "No está definido en los números reales."], 0,
  ["", "olvida el signo", "simplifica mal la potencia", "cree que la raíz cúbica de un negativo no existe"], F, fijo=True,
  ok=abs(5 / (-(5 ** (1 / 3))) - (-(25 ** (1 / 3)))) < 1e-12,
  nota="En la original ninguna alternativa era correcta; el resultado es -∛25.")

Q("8B-NUM-RAIZ", "08", "A", RP, "¿Cuál es el resultado de $\\sqrt{6+\\dfrac{1}{4}}-\\sqrt{5+\\dfrac{1}{16}}+"
  "\\sqrt{8-\\dfrac{4}{25}}$?",
  ["$\\dfrac{61}{20}$", "$\\dfrac{\\sqrt{7}}{2}-\\dfrac{\\sqrt{6}}{4}+\\dfrac{2}{5}$", "$\\dfrac{151}{20}$",
   "$\\sqrt{6}-\\sqrt{5}+\\sqrt{8}+\\dfrac{7}{20}$"], 0,
  ["", "calcula mal los radicandos", "suma el segundo término", "separa la raíz de una suma"], F, fijo=True,
  v=["R(61,20)", "sqrt(7)/2-sqrt(6)/4+R(2,5)", "R(151,20)", "sqrt(6)-sqrt(5)+sqrt(8)+R(7,20)"],
  ans="sqrt(6+R(1,4))-sqrt(5+R(1,16))+sqrt(8-R(4,25))")

Q(RZ, "03", "M", RP, "Con $a>0$, ¿cuál es el resultado de $\\sqrt[3]{a^{2x+2}}\\cdot\\sqrt[3]{a^{x+1}}$?",
  ["$a^{3x+3}$", "$a^x$", "$a^{x+3}$", "$a^{x+1}$"], 3,
  ["olvida la raíz", "olvida el $+1$", "suma mal", ""], F, fijo=True,
  v=["a**(3*x+3)", "a**x", "a**(x+3)", "a**(x+1)"], ans="root(a**(2*x+2),3)*root(a**(x+1),3)")

Q(RZ, "02", "M", AR, "¿Cuál(es) de las siguientes igualdades se cumple(n) para los tres valores $x=0$, $x=1$ y $x=-1$?"
  + afirm("$\\sqrt{x^2}=-x$", "$\\sqrt{x^2}=|x|$", "$\\sqrt{x^2}=x$"),
  ["Solo I", "Solo II", "Solo III", "Ninguna de ellas"], 1,
  ["falla con $x=1$", "", "falla con $x=-1$", "II se cumple siempre"], F, fijo=True,
  ok=[all((x * x) ** 0.5 == f(x) for x in (0, 1, -1)) for f in (lambda x: -x, abs, lambda x: x)] == [False, True, False])

Q(RZ, "08", "A", AR, "¿Qué tipo de número es $\\left(\\sqrt{2}-2\\right)^3\\left(\\sqrt{2}+2\\right)^4+"
  "\\left(\\sqrt{2}-2\\right)^4\\left(\\sqrt{2}+2\\right)^3$?",
  ["Racional positivo", "Racional negativo", "Irracional positivo", "Irracional negativo"], 3,
  ["no factoriza", "olvida el factor $2\\sqrt{2}$", "olvida que $(2-4)^3$ es negativo", ""], F, fijo=True,
  v=["1", "-1", "sqrt(2)", "-16*sqrt(2)"], ans="(sqrt(2)-2)**3*(sqrt(2)+2)**4+(sqrt(2)-2)**4*(sqrt(2)+2)**3",
  nota="Para la comprobación se usa un valor representativo de cada tipo; el resultado es -16√2.")

Q(RZ, "07", "M", RP, "¿Cuál es el resultado de $\\left(\\sqrt{50}+\\sqrt{512}-\\sqrt{242}\\right):\\sqrt{2}$?",
  ["$10$", "$10\\sqrt{2}$", "$32$", "$40$"], 0,
  ["", "no divide por $\\sqrt{2}$", "considera solo $\\sqrt{512}$", "suma $\\sqrt{242}$"], F,
  v=["10", "10*sqrt(2)", "32", "40"], ans="(sqrt(50)+sqrt(512)-sqrt(242))/sqrt(2)")

Q(P2, "07", "A", RP, "¿Cuál es el resultado de $\\dfrac{\\sqrt{5^5+5^5+5^5+5^5+5^5}}{\\sqrt[3]{5^5+5^5+5^5+5^5+5^5}}$?",
  ["$5$", "$5^{\\frac{5}{6}}$", "$5^{\\frac{2}{3}}$", "$5^2$"], 0,
  ["", "no suma los términos: usa $5^5$", "divide mal los exponentes", "multiplica en vez de dividir… los índices"], F,
  fijo=True, v=["5", "5**R(5,6)", "5**R(2,3)", "25"], ans="sqrt(5*5**5)/root(5*5**5,3)")

Q(RE2, "03", "M", AR, "¿Cuál(es) de los siguientes números es (son) irracional(es)?"
  + afirm("$\\sqrt{2}\\cdot\\sqrt{8}$", "$\\sqrt{3}+3\\sqrt{3}$", "$\\dfrac{\\sqrt{6}}{\\sqrt{24}}$"),
  ["Solo I", "Solo II", "Solo III", "Solo I y III"], 1,
  ["vale $4$", "", "vale $\\dfrac{1}{2}$", "ambos son racionales"], F, fijo=True, manual=True)

Q(RZ, "11", "A", RP, "¿Cuál es el resultado de $\\dfrac{6}{2+\\sqrt{2}}-\\dfrac{3}{2-\\sqrt{2}}$?",
  ["$0$", "$\\dfrac{6-9\\sqrt{2}}{2}$", "$6-9\\sqrt{2}$", "$6-3\\sqrt{2}$"], 1,
  ["cree que las fracciones se anulan", "", "olvida dividir por $2$", "racionaliza solo la primera fracción"], F,
  v=["0", "(6-9*sqrt(2))/2", "6-9*sqrt(2)", "6-3*sqrt(2)"], ans="6/(2+sqrt(2))-3/(2-sqrt(2))",
  nota="En la original ninguna alternativa era correcta; el resultado es (6-9√2)/2.")

Q(RE2, "09", "M", AR, "Si $0<x<1$, ¿cuál de las siguientes afirmaciones es verdadera?",
  ["$x>\\sqrt{x}$", "$\\dfrac{1}{x}<\\sqrt{x}$", "$\\dfrac{1}{x}>\\sqrt{x}$", "$x>1$"], 2,
  ["entre $0$ y $1$, $\\sqrt{x}>x$", "$\\dfrac1x>1>\\sqrt x$", "", "contradice el dato"], F,
  ok=all(1 / x > x ** 0.5 and not x > x ** 0.5 for x in (0.01, 0.3, 0.9)))

Q("8B-NUM-RAIZ", "05", "B", RP, "¿Entre qué números enteros consecutivos se encuentra $\\sqrt{55}$?",
  ["Entre $5$ y $6$", "Entre $6$ y $7$", "Entre $7$ y $8$", "Entre $27$ y $28$"], 2,
  ["confunde con $\\sqrt{30}$", "confunde con $\\sqrt{40}$", "", "divide por $2$"], F, fijo=True, ok=49 < 55 < 64)

Q(RZ, "09", "M", RP, "¿Cuál es el resultado de $\\sqrt[3]{\\sqrt{2\\sqrt{9}}}$?",
  ["$1$", "$\\sqrt[6]{6}$", "$\\sqrt{2}$", "$\\sqrt[3]{6}$"], 1,
  ["cree que las raíces se anulan", "", "calcula $\\sqrt{9}=2$", "olvida la raíz cuadrada"], F, fijo=True,
  v=["1", "root(6,6)", "sqrt(2)", "root(6,3)"], ans="root(sqrt(2*sqrt(9)),3)")
