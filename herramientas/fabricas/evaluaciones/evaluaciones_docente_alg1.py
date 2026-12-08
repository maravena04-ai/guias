"""Preguntas de las evaluaciones del docente: productos notables, factorización, ecuación cuadrática y razones y
proporciones (formato y verificación en evaluaciones_docente_datos.py)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as Fr

from evaluaciones_docente_datos import AR, MO, Q, RE, RP, afirm, fig

PN, EX, FA, EC, PR = "1M-ALG-PNOT", "7B-ALG-EXPR", "1M-ALG-FACT", "2M-ALG-ECUAD", "7B-ALG-PROP"
F1 = "Evaluación N°1 Productos notables, 1° medio"
F2 = "Evaluación N°1 Factorización, 1° medio"
F3 = "Evaluación N°4 Ecuación cuadrática, 2° medio"
F4 = "Evaluación N°2 Razones y proporciones, 3° medio"
F5 = "Evaluación N°3 Razones y proporciones, 3° medio"
COMB = "¿Cuál(es) de las siguientes afirmaciones es (son) verdadera(s)?"

# ------------------------------------------------------------------------------------- productos notables
Q(EX, "04", "M", RP, r"¿Cuál es el valor de la expresión $9x^2-12xy+4y^2$ para $x=-2$ e $y=3$?",
  ["$0$", "$36$", "$72$", "$144$"], 3,
  [r"toma $xy=6$ en vez de $-6$", "calcula solo el primer término", r"omite el término $-12xy$", ""], F1,
  v=["0", "36", "72", "144"], ans="9*4-12*(-2)*3+4*9")
Q(EX, "04", "B", RP, r"¿Cuál es el valor de la expresión $3a^2+2ab-b^3$ para $a=-4$ y $b=1$?",
  ["$48$", "$41$", "$40$", "$39$"], 3,
  ["calcula solo el primer término", r"suma $b^3$ en vez de restarlo", r"omite el término $-b^3$", ""], F1,
  v=["48", "41", "40", "39"], ans="3*16+2*(-4)*1-1", nota="Se reescribió el enunciado, que venía mezclado con otra pregunta.")
Q(EX, "06", "M", RP, r"¿Cuál es la expresión reducida de $3\left(x^2-2xy+y^2\right)+2\left(x^2+xy-y^2\right)-4\left(xy-y^2\right)$?",
  ["$x^2-2xy+6y^2$", "$x^2-4xy+y^2$", "$5x^2-6xy+5y^2$", "$5x^2-8xy+5y^2$"], 3,
  ["distribuye solo en el primer paréntesis", "resta los paréntesis en vez de sumarlos", r"olvida restar $4xy$", ""], F1,
  v=["x**2-2*x*y+6*y**2", "x**2-4*x*y+y**2", "5*x**2-6*x*y+5*y**2", "5*x**2-8*x*y+5*y**2"],
  ans="3*(x**2-2*x*y+y**2)+2*(x**2+x*y-y**2)-4*(x*y-y**2)")
Q(EX, "06", "A", RP, r"¿Cuál es la expresión reducida de $\dfrac{1}{4}\left(8x^2-12xy+4y^2\right)-\dfrac{1}{2}\left(4x^2-6xy+2y^2\right)+\dfrac{1}{4}\left(2x^2+8xy-3y^2\right)$?",
  [r"$\dfrac{x^2}{2}+2xy-\dfrac{3y^2}{4}$", r"$\dfrac{x^2}{2}-2xy+\dfrac{3y^2}{4}$", r"$\dfrac{x^2}{2}+\dfrac{xy}{2}-\dfrac{y^2}{4}$",
   r"$x^2-\dfrac{xy}{2}+\dfrac{y^2}{4}$"], 0,
  ["", "cambia los signos del último paréntesis", "multiplica mal el último paréntesis", "no anula los dos primeros paréntesis"], F1,
  v=["x**2/2+2*x*y-3*y**2/4", "x**2/2-2*x*y+3*y**2/4", "x**2/2+x*y/2-y**2/4", "x**2-x*y/2+y**2/4"],
  ans="(8*x**2-12*x*y+4*y**2)/4-(4*x**2-6*x*y+2*y**2)/2+(2*x**2+8*x*y-3*y**2)/4")
Q(PN, "01", "B", RP, r"¿Cuál es el resultado de $4x^2y^2\cdot 2x^{-1}y^2$?",
  ["$6xy^4$", "$8x^3y^2$", "$6x^3y^4$", "$8xy^4$"], 3,
  ["suma los coeficientes", "multiplica los exponentes de $x$ y no suma los de $y$", "suma coeficientes e ignora el signo del exponente", ""], F1,
  v=["6*x*y**4", "8*x**3*y**2", "6*x**3*y**4", "8*x*y**4"], ans="4*x**2*y**2*2*x**-1*y**2")
Q(PN, "02", "M", RP, r"¿Cuál es el resultado de multiplicar $8a^3b^{-2}\cdot\left(3b^4-2a^{-4}\right)$?",
  ["$24a^3b^2-16a^{-1}b^{-2}$", "$11a^3b^6-10a^4b^2$", "$24a^3b^6-18a^{-7}b^{-2}$", "$11a^3b^2-10a^{-1}b^{-2}$"], 0,
  ["", "suma coeficientes y exponentes", "multiplica mal los exponentes", "suma los coeficientes"], F1,
  v=["24*a**3*b**2-16*a**-1*b**-2", "11*a**3*b**6-10*a**4*b**2", "24*a**3*b**6-18*a**-7*b**-2", "11*a**3*b**2-10*a**-1*b**-2"],
  ans="8*a**3*b**-2*(3*b**4-2*a**-4)")
Q(PN, "02", "A", RP, r"¿Cuál es el resultado de multiplicar $p^xq^3\cdot\left(3p+pq^n+1\right)$?",
  ["$3p^xq^3+p^xq^n+1$", "$3p^{x+1}q^3+3p^xq^n+p^xq^3$", "$3p^{x+1}q^3+p^{x+1}q^{n+3}+1$", "$3p^{x+1}q^3+p^{x+1}q^{n+3}+p^xq^3$"], 3,
  ["multiplica solo el primer término", "multiplica mal el segundo término", r"olvida multiplicar el $1$", ""], F1,
  v=["3*p**x*q**3+p**x*q**n+1", "3*p**(x+1)*q**3+3*p**x*q**n+p**x*q**3", "3*p**(x+1)*q**3+p**(x+1)*q**(n+3)+1",
     "3*p**(x+1)*q**3+p**(x+1)*q**(n+3)+p**x*q**3"], ans="p**x*q**3*(3*p+p*q**n+1)")
Q(PN, "04", "B", RP, r"¿Cuál es el desarrollo del cuadrado del binomio $(2x-7)$?",
  ["$2x^2-28x+49$", "$2x^2-14x-49$", "$4x^2-28x+49$", "$4x^2-14x-49$"], 2,
  ["no eleva el coeficiente $2$", "olvida el doble producto y el signo", "", "olvida duplicar el producto y cambia el signo"], F1,
  v=["2*x**2-28*x+49", "2*x**2-14*x-49", "4*x**2-28*x+49", "4*x**2-14*x-49"], ans="(2*x-7)**2")
Q(PN, "05", "B", RP, r"¿Cuál es el resultado de $\left(x^3-3y^2\right)\left(x^3+3y^2\right)$?",
  ["$x^3-6y^4$", "$x^6-9y^4$", "$x^3-12x^4y^2+9y^4$", "$x^6-12x^3y^2-9y^4$"], 1,
  ["no eleva los términos", "", "lo trata como cuadrado de binomio", "agrega un término central"], F1,
  v=["x**3-6*y**4", "x**6-9*y**4", "x**3-12*x**4*y**2+9*y**4", "x**6-12*x**3*y**2-9*y**4"], ans="(x**3-3*y**2)*(x**3+3*y**2)")
Q(PN, "06", "M", RP, r"¿Cuál es el resultado de $\left(2a^3-b^2\right)\left(2a^3+5b^2\right)$?",
  ["$4a^6-10a^3b^2-5b^2$", "$4a^6-8a^3b^2+5b^4$", "$4a^6+8a^3b^2-5b^4$", "$4a^6+10a^3b^2-5b^4$"], 2,
  ["no suma los términos centrales", "cambia los signos", "", "considera solo un término central"], F1,
  v=["4*a**6-10*a**3*b**2-5*b**2", "4*a**6-8*a**3*b**2+5*b**4", "4*a**6+8*a**3*b**2-5*b**4", "4*a**6+10*a**3*b**2-5*b**4"],
  ans="(2*a**3-b**2)*(2*a**3+5*b**2)")
Q(PN, "03", "M", RP, r"¿Cuál es el resultado de $(3p-q)(p+3q)$?",
  ["$3p^2+7pq-9q^2$", "$3p^2+8pq-3q^2$", "$3p^2+9pq-3q^2$", "$3p^2+6pq-9q^2$"], 1,
  ["multiplica mal los términos centrales", "", "olvida el término $-pq$", "multiplica $3q\\cdot q$ mal"], F1,
  v=["3*p**2+7*p*q-9*q**2", "3*p**2+8*p*q-3*q**2", "3*p**2+9*p*q-3*q**2", "3*p**2+6*p*q-9*q**2"], ans="(3*p-q)*(p+3*q)")
Q(EX, "07", "B", MO, r"Un cuadrado tiene lado $(5x-6y)$. ¿Cuál es su perímetro?",
  ["$20x-24y$", "$10x-12y$", "$20x+24y$", "$10x+12y$"], 0,
  ["", "suma solo dos lados", "cambia el signo", "suma dos lados y cambia el signo"], F1,
  v=["20*x-24*y", "10*x-12*y", "20*x+24*y", "10*x+12*y"], ans="4*(5*x-6*y)")
Q(PN, "04", "M", MO, r"¿Cuál es el área de un cuadrado de lado $\left(2x^2-\dfrac{1}{2}\right)$?",
  [r"$4x^4-2x^2+\dfrac{1}{4}$", "$4x^4-4x^2+1$", r"$4x^4-4x^2+\dfrac{1}{2}$", r"$4x^4-2x^2+\dfrac{1}{2}$"], 0,
  ["", "lo desarrolla como $(2x^2-1)^2$", r"duplica mal el producto y no eleva $\frac12$", r"no eleva $\frac12$ al cuadrado"], F1,
  v=["4*x**4-2*x**2+R(1,4)", "4*x**4-4*x**2+1", "4*x**4-4*x**2+R(1,2)", "4*x**4-2*x**2+R(1,2)"], ans="(2*x**2-R(1,2))**2")
Q(EX, "07", "B", MO, r"¿Cuál es el perímetro de un rectángulo cuyos lados miden $(5a-3b)$ y $(2a-b)$?",
  ["$7a-2b$", "$14a-4b$", "$14a-8b$", "$7a-8b$"], 2,
  ["suma solo dos lados y resta mal", "resta mal los términos en $b$", "", "duplica solo los términos en $b$"], F1,
  v=["7*a-2*b", "14*a-4*b", "14*a-8*b", "7*a-8*b"], ans="2*(5*a-3*b)+2*(2*a-b)")
Q(PN, "03", "A", MO, r"¿Cuál es el área de un rectángulo cuyos lados miden $\left(\dfrac{p}{3}-2q\right)$ y $\left(\dfrac{p}{2}+q\right)$?",
  [r"$\dfrac{p^2}{6}-2q^2$", r"$\dfrac{p^2}{6}+\dfrac{pq}{3}-2q^2$", r"$\dfrac{p^2}{6}+\dfrac{2pq}{3}-2q^2$", r"$\dfrac{p^2}{6}-\dfrac{2pq}{3}-2q^2$"], 3,
  ["olvida los términos centrales", "considera solo un término central", "cambia el signo del término central", ""], F1,
  v=["p**2/6-2*q**2", "p**2/6+p*q/3-2*q**2", "p**2/6+2*p*q/3-2*q**2", "p**2/6-2*p*q/3-2*q**2"], ans="(p/3-2*q)*(p/2+q)")
Q(PN, "01", "B", RP, r"¿Cuál es el resultado de $\dfrac{m^3n}{2}\cdot\dfrac{mn^4}{3}$?",
  [r"$\dfrac{m^7n^7}{6}$", r"$\dfrac{m^4n^5}{5}$", r"$\dfrac{m^7n^7}{5}$", r"$\dfrac{m^4n^5}{6}$"], 3,
  ["suma mal los exponentes", "suma los denominadores", "suma denominadores y exponentes mal", ""], F1,
  v=["m**7*n**7/6", "m**4*n**5/5", "m**7*n**7/5", "m**4*n**5/6"], ans="m**3*n/2*m*n**4/3")
Q(PN, "02", "A", RP, r"¿Cuál es el resultado de $\dfrac{x^{m+1}y^{n-1}}{3}\cdot\left(\dfrac{x^2}{5}-\dfrac{y^3}{4}\right)$?",
  [r"$\dfrac{x^{3m}y^{-n}}{15}-\dfrac{x^{m+1}y^{n-2}}{12}$", r"$\dfrac{x^{m+3}y^{n-1}}{15}-\dfrac{x^{m+1}y^{n+2}}{12}$",
   r"$\dfrac{x^{m+3}y^{n-1}}{8}-\dfrac{x^{m+1}y^{n-2}}{7}$", r"$\dfrac{x^{3m+3}y^{n-1}}{5}-\dfrac{x^{m}y^{2n}}{4}$"], 1,
  ["multiplica los exponentes", "", "suma los denominadores", "multiplica exponentes y no multiplica por $\\frac13$"], F1,
  v=["x**(3*m)*y**(-n)/15-x**(m+1)*y**(n-2)/12", "x**(m+3)*y**(n-1)/15-x**(m+1)*y**(n+2)/12",
     "x**(m+3)*y**(n-1)/8-x**(m+1)*y**(n-2)/7", "x**(3*m+3)*y**(n-1)/5-x**m*y**(2*n)/4"],
  ans="x**(m+1)*y**(n-1)/3*(x**2/5-y**3/4)")
Q(PN, "04", "M", RP, r"¿Cuál es el desarrollo de $\left(\dfrac{x}{5}-\dfrac{y}{3}\right)^2$?",
  [r"$\dfrac{x^2}{5}-\dfrac{2xy}{15}+\dfrac{y^2}{3}$", r"$\dfrac{x^2}{25}-\dfrac{xy}{15}+\dfrac{y^2}{9}$",
   r"$\dfrac{x^2}{25}-\dfrac{2xy}{15}+\dfrac{y^2}{9}$", r"$\dfrac{x^2}{25}-\dfrac{xy}{15}-\dfrac{y^2}{9}$"], 2,
  ["no eleva los denominadores", "olvida el factor $2$ del doble producto", "", "olvida el $2$ y cambia el último signo"], F1,
  v=["x**2/5-2*x*y/15+y**2/3", "x**2/25-x*y/15+y**2/9", "x**2/25-2*x*y/15+y**2/9", "x**2/25-x*y/15-y**2/9"], ans="(x/5-y/3)**2")
Q(PN, "05", "M", RP, r"¿Cuál es el resultado de $\left(\dfrac{3x^2}{2}-\dfrac{1}{2}\right)\left(\dfrac{3x^2}{2}+\dfrac{1}{2}\right)$?",
  [r"$\dfrac{9x^4}{4}-\dfrac{1}{4}$", r"$\dfrac{9x^4}{4}-\dfrac{3x^2}{2}-\dfrac{1}{4}$", r"$\dfrac{9x^4}{4}+\dfrac{3x^2}{2}-\dfrac{1}{4}$",
   r"$\dfrac{9x^4}{4}+\dfrac{1}{4}$"], 0,
  ["", "agrega un término central", "agrega un término central", "cambia el signo del último término"], F1,
  v=["9*x**4/4-R(1,4)", "9*x**4/4-3*x**2/2-R(1,4)", "9*x**4/4+3*x**2/2-R(1,4)", "9*x**4/4+R(1,4)"], ans="(3*x**2/2-R(1,2))*(3*x**2/2+R(1,2))")
Q(PN, "06", "A", RP, r"¿Cuál es el resultado de $\left(\dfrac{a^p}{2}-1\right)\left(\dfrac{a^p}{2}+3b\right)$?",
  [r"$\dfrac{a^{2p}}{4}+\dfrac{3a^pb}{2}-\dfrac{a^p}{2}-3b$", r"$\dfrac{a^{2p}}{4}+a^pb-3b$",
   r"$\dfrac{a^p}{4}+\dfrac{3a^pb}{4}-\dfrac{a^p}{2}-3b^2$", r"$\dfrac{a^{2p}}{4}+\dfrac{3a^pb}{2}+\dfrac{a^p}{2}+3b$"], 0,
  ["", "suma mal los términos centrales", "no eleva bien la potencia", "cambia los signos"], F1,
  v=["a**(2*p)/4+3*a**p*b/2-a**p/2-3*b", "a**(2*p)/4+a**p*b-3*b", "a**p/4+3*a**p*b/4-a**p/2-3*b**2", "a**(2*p)/4+3*a**p*b/2+a**p/2+3*b"],
  ans="(a**p/2-1)*(a**p/2+3*b)", nota="Se reemplazó la alternativa B, que venía mal escrita.")
Q(PN, "07", "M", RP, r"¿Cuál es el desarrollo de $(2a+3b)^3$?",
  ["$6a^3+36a^2b+54ab^2+9b^3$", "$8a^3+12a^2b+18ab^2+27b^3$", "$6a^3+18a^2b+18ab^2+27b^3$", "$8a^3+36a^2b+54ab^2+27b^3$"], 3,
  ["multiplica por $3$ en vez de elevar", "olvida el factor $3$ de los términos centrales", "mezcla errores de potencia", ""], F1,
  v=["6*a**3+36*a**2*b+54*a*b**2+9*b**3", "8*a**3+12*a**2*b+18*a*b**2+27*b**3", "6*a**3+18*a**2*b+18*a*b**2+27*b**3",
     "8*a**3+36*a**2*b+54*a*b**2+27*b**3"], ans="(2*a+3*b)**3")
Q(PN, "07", "A", RP, r"¿Cuál es el desarrollo de $\left(\dfrac{a^3}{2}-b^2\right)^3$?",
  [r"$\dfrac{a^9}{8}-\dfrac{3a^6b^2}{4}+\dfrac{3a^3b^4}{2}-b^6$", r"$\dfrac{a^6}{6}-\dfrac{3a^6b^2}{4}+\dfrac{3a^3b^4}{2}-b^6$",
   r"$\dfrac{a^9}{8}-\dfrac{a^6b^2}{4}+\dfrac{a^3b^4}{2}-b^6$", r"$\dfrac{a^9}{8}+\dfrac{3a^6b^2}{4}+\dfrac{3a^3b^4}{2}+b^6$"], 0,
  ["", "multiplica por $3$ en vez de elevar el primer término", "olvida el factor $3$", "ignora los signos del binomio"], F1,
  v=["a**9/8-3*a**6*b**2/4+3*a**3*b**4/2-b**6", "a**6/6-3*a**6*b**2/4+3*a**3*b**4/2-b**6", "a**9/8-a**6*b**2/4+a**3*b**4/2-b**6",
     "a**9/8+3*a**6*b**2/4+3*a**3*b**4/2+b**6"], ans="(a**3/2-b**2)**3")
Q(PN, "03", "A", RP, r"¿Cuál es el resultado de $\left(x^2-y^{m-1}\right)\left(x^3+y^{1-m}\right)$?",
  ["$x^5+x^2y^{1-m}-x^3y^{m-1}-1$", "$x^6+x^2y^{1-m}-x^3y^{m-1}-y$", "$x^5+xy^{1-m}-1$", "$x^5+2x^3y^{m-1}-y$"], 0,
  ["", r"multiplica los exponentes de $x$ y suma mal los de $y$", "reduce términos que no son semejantes", "suma términos no semejantes"], F1,
  v=["x**5+x**2*y**(1-m)-x**3*y**(m-1)-1", "x**6+x**2*y**(1-m)-x**3*y**(m-1)-y", "x**5+x*y**(1-m)-1", "x**5+2*x**3*y**(m-1)-y"],
  ans="(x**2-y**(m-1))*(x**3+y**(1-m))")
Q(PN, "06", "M", RP, r"¿Cuál es el resultado de $\left(3x^3-2y^2\right)\left(3x^3+y^2\right)$?",
  ["$3x^6-x^3y^2-2y^4$", "$3x^6-3x^3y^2-2y^4$", "$9x^6-2x^3y^2-y^4$", "$9x^6-3x^3y^2-2y^4$"], 3,
  ["no eleva el coeficiente $3$", "no eleva el coeficiente $3$", "multiplica mal los términos", ""], F1,
  v=["3*x**6-x**3*y**2-2*y**4", "3*x**6-3*x**3*y**2-2*y**4", "9*x**6-2*x**3*y**2-y**4", "9*x**6-3*x**3*y**2-2*y**4"],
  ans="(3*x**3-2*y**2)*(3*x**3+y**2)", nota="En la original ninguna alternativa era correcta; la respuesta es 9x⁶−3x³y²−2y⁴.")
Q(PN, "03", "M", RP, r"¿Cuál es el resultado de multiplicar y reducir $(x-y)\left(x^2+xy+y^2\right)$?",
  ["$x^3-y^3$", "$x^3+y^3$", "$x^3+3x^2y-y^3$", "$x^3-3xy^2+y^3$"], 0,
  ["", "se equivoca en el signo del último término", "no reduce los términos semejantes", "lo confunde con un cubo de binomio"], F1,
  v=["x**3-y**3", "x**3+y**3", "x**3+3*x**2*y-y**3", "x**3-3*x*y**2+y**3"], ans="(x-y)*(x**2+x*y+y**2)")

# ------------------------------------------------------------------------------------- factorización
Q(FA, "04", "B", RE, "¿Cuál de las siguientes expresiones es un trinomio cuadrado perfecto?",
  ["$9x^2-12xy-4y^2$", "$3x^2-12xy+2y^2$", "$16m^2+4mn+n^2$", "$25a^2-20ab^2+4b^4$"], 3,
  ["el último término debe ser positivo", "$3x^2$ y $2y^2$ no son cuadrados perfectos", "el término central debería ser $8mn$", ""], F2,
  manual=True)
Q(FA, "01", "B", RP, r"¿Cuál es el factor común que permite factorizar al máximo $3x^2y^3+9x^3y^6$?",
  ["$xy$", "$3xy$", "$3x^2y^3$", "$9x^2y^3$"], 2,
  ["no toma el máximo común", "no toma las potencias mínimas", "", r"toma el mayor coeficiente"], F2, manual=True)
Q(FA, "01", "M", AR, r"¿Cuál de las siguientes expresiones NO es una factorización de $5-10x$?",
  ["$-(10x-5)$", "$5(1-2x)$", "$-5(1-2x)$", "$-5(2x-1)$"], 2,
  ["es correcta", "es correcta", "", "es correcta"], F2,
  ok=all(-(10 * x - 5) == 5 * (1 - 2 * x) == -5 * (2 * x - 1) == 5 - 10 * x != -5 * (1 - 2 * x) for x in range(1, 4)),
  nota="En la original (10−5x) ninguna alternativa era factorización; se cambió la expresión a 5−10x.")
Q(FA, "06", "B", RP, r"¿Cuál es la factorización de $x^2-5x-14$?",
  ["$(x-2)(x-7)$", "$(x-14)(x+1)$", "$(x-2)(x+7)$", "$(x-7)(x+2)$"], 3,
  ["el producto daría $+14$", "la suma daría $-13$", "la suma daría $+5$", ""], F2,
  v=["(x-2)*(x-7)", "(x-14)*(x+1)", "(x-2)*(x+7)", "(x-7)*(x+2)"], ans="x**2-5*x-14")
Q(FA, "03", "M", RP, r"¿Cuál es la factorización al máximo de $3xy+6y-x-2$?",
  ["$x(3y-1)+2(3y+1)$", "$3y(x+2)$", "$(3y-1)(x+2)$", "$(3y-1)(x-2)$"], 2,
  ["agrupa mal y no termina de factorizar", "olvida los términos $-x-2$", "", "se equivoca en el signo"], F2,
  v=["x*(3*y-1)+2*(3*y+1)", "3*y*(x+2)", "(3*y-1)*(x+2)", "(3*y-1)*(x-2)"], ans="3*x*y+6*y-x-2")
Q(FA, "01", "M", AR, r"¿Cuál(es) de las siguientes expresiones es (son) equivalente(s) al binomio $a-b$?"
  + afirm("$-(a-b)$", "$-(b-a)$", "$-(-a+b)$"),
  ["Solo I", "Solo II", "Solo II y III", "I, II y III"], 2,
  ["$-(a-b)=b-a$", "III también es equivalente", "", "I vale $b-a$"], F2, fijo=True, manual=True,
  nota="Las alternativas de la original correspondían a otra pregunta; se escribieron las que corresponden.")
Q(FA, "01", "M", RP, r"¿Cuál es la factorización al máximo de $4a^4b^3-6a^2b+8a^3b^2$?",
  ["$2ab\\left(2ab-3a+4ab\\right)$", "$a^2b\\left(4a^2b^2-6ab+8ab\\right)$", "$2a^2b\\left(2a^2b^2-3ab+4ab^2\\right)$",
   "$2a^2b\\left(2a^2b^2-3+4ab\\right)$"], 3,
  ["divide mal cada término", "no extrae el máximo factor y divide mal", "deja factores de más dentro del paréntesis", ""], F2,
  v=["2*a*b*(2*a*b-3*a+4*a*b)", "a**2*b*(4*a**2*b**2-6*a*b+8*a*b)", "2*a**2*b*(2*a**2*b**2-3*a*b+4*a*b**2)", "2*a**2*b*(2*a**2*b**2-3+4*a*b)"],
  ans="4*a**4*b**3-6*a**2*b+8*a**3*b**2", nota="En la original ninguna alternativa era correcta; se corrigió la D.")
Q(FA, "02", "B", RP, r"¿Cuál es la factorización de $x^2(x-3)+y(x-3)-2(x-3)$?",
  ["$(x-3)\\left(x^2+2y\\right)$", "$(x-3)\\left(x^2+y+2\\right)$", "$(x-3)\\left(x^2-2y\\right)$", "$(x-3)\\left(x^2+y-2\\right)$"], 3,
  ["mezcla los términos", "cambia el signo de $2$", "mezcla los términos", ""], F2,
  v=["(x-3)*(x**2+2*y)", "(x-3)*(x**2+y+2)", "(x-3)*(x**2-2*y)", "(x-3)*(x**2+y-2)"], ans="x**2*(x-3)+y*(x-3)-2*(x-3)")
Q(FA, "04", "M", RP, r"¿Qué términos faltan en $9a^2-\square+\square$ para que sea el cuadrado de binomio $\left(3a-7b^2\right)^2$?",
  ["$21ab$ y $49b^2$", "$21ab^2$ y $49b^4$", "$42ab^2$ y $49b^2$", "$42ab^2$ y $49b^4$"], 3,
  ["no duplica el producto ni eleva bien", "no duplica el producto", "no eleva bien $b^2$", ""], F2, manual=True,
  nota="En la original decía 9x² y los signos estaban repetidos en las alternativas; se ajustó a 9a².")
Q(FA, "07", "A", RP, r"¿Cuál es la factorización de $27x^{12}+125y^3$?",
  ["No es posible factorizarla.", "$(3x+5y)\\left(9x^2+15xy+25y^2\\right)$", "$\\left(3x^3+5y\\right)\\left(9x^9-15x^4y+25y^2\\right)$",
   "$\\left(3x^4+5y\\right)\\left(9x^8-15x^4y+25y^2\\right)$"], 3,
  ["la suma de cubos sí se factoriza", "toma mal la raíz cúbica y el signo central", "toma mal la raíz cúbica de $x^{12}$", ""], F2,
  v=["0", "(3*x+5*y)*(9*x**2+15*x*y+25*y**2)", "(3*x**3+5*y)*(9*x**9-15*x**4*y+25*y**2)", "(3*x**4+5*y)*(9*x**8-15*x**4*y+25*y**2)"],
  ans="27*x**12+125*y**3")
Q(FA, "09", "M", RP, r"¿Cuál es la mejor factorización posible de $a^3-a$?",
  ["$a\\left(a^2-1\\right)$", "$a(a+1)(a-1)$", "$(a-1)\\left(a^2+a+1\\right)$", "$a(a-1)\\left(a^2+a+1\\right)$"], 1,
  ["no factoriza la diferencia de cuadrados", "", "la confunde con diferencia de cubos", "la confunde con diferencia de cubos"], F2,
  ok=all(a * (a + 1) * (a - 1) == a ** 3 - a for a in range(5)))
Q(FA, "06", "M", MO, r"El área de un rectángulo es $x^2+18x+32$ y su ancho mide $x+2$. ¿Cuánto mide su largo?",
  ["$x+16$", "$x+8$", "$x+4$", "$x+2$"], 0,
  ["", "busca un factor de $32$ sin verificar la suma", "busca un factor de $32$ sin verificar la suma", "repite el ancho"], F2,
  ok=all((x + 2) * (x + 16) == x * x + 18 * x + 32 for x in range(5)))
Q(FA, "08", "M", RP, r"¿Cuál es la factorización de $2x^2+3x+1$?",
  ["$(2x+1)(2x-1)$", "$(x+1)(2x+1)$", "$(x+2)(x+1)$", "$(x+2)(2x+1)$"], 1,
  ["la confunde con suma por diferencia", "", "ignora el coeficiente $2$", "el término central daría $5x$"], F2,
  v=["(2*x+1)*(2*x-1)", "(x+1)*(2*x+1)", "(x+2)*(x+1)", "(x+2)*(2*x+1)"], ans="2*x**2+3*x+1")
Q(FA, "08", "B", RE, r"¿A qué tipo de trinomio corresponde $4a^2+5a+1$ para factorizarlo?",
  ["Trinomio cuadrado perfecto.", "Trinomio de la forma $x^2+bx+c$.", "Trinomio de la forma $ax^2+bx+c$.", "Un trinomio que no es factorizable."], 2,
  ["el término central no es el doble producto", "el coeficiente principal no es $1$", "", "sí se factoriza: $(4a+1)(a+1)$"], F2, manual=True)
Q(FA, "01", "M", RP, r"En la expresión $x^{2n}+x^n$ uno de los factores es $x^n$. ¿Cuál es el otro factor?",
  ["$x^n+1$", "$x^2+1$", "$x$", "$x+x^2$"], 0,
  ["", "divide mal los exponentes", "divide mal los exponentes", "divide mal los exponentes"], F2,
  v=["x**n+1", "x**2+1", "x", "x+x**2"], ans="(x**(2*n)+x**n)/x**n")
Q(FA, "09", "A", RP, r"¿Cuál es la factorización al máximo de $a^5-2a^3+a$?",
  ["$a(a-1)^2(a+1)^2$", "$a(a-1)(a+1)$", "$a\\left(a^2+1\\right)^2$", "$(a-1)^2(a+1)^2$"], 0,
  ["", "no reconoce el cuadrado de binomio", "se equivoca en el signo", "olvida el factor común $a$"], F2,
  v=["a*(a-1)**2*(a+1)**2", "a*(a-1)*(a+1)", "a*(a**2+1)**2", "(a-1)**2*(a+1)**2"], ans="a**5-2*a**3+a",
  nota="Era el desafío de desarrollo; se convirtió en pregunta de alternativas.")

# ------------------------------------------------------------------------------------- ecuación cuadrática
Q(EC, "01", "B", RE, "¿Cuál de las siguientes ecuaciones es cuadrática?",
  ["$2x+5=0$", "$4x^2+3x-7=0$", "$x^3-6x=0$", r"$(2x-1)^2=4(x+3)^2$"], 1,
  ["es de primer grado", "", "es de tercer grado", "al desarrollar se cancelan los $x^2$: es de primer grado"], F3, manual=True)
Q(EC, "02", "B", RE, "¿Cuál de las siguientes ecuaciones es una ecuación cuadrática incompleta?",
  ["$x^2=4x+4$", "$2x^2+5x=-3$", "$x^3+2=7x$", "$3x^2=9$"], 3,
  ["tiene los tres términos", "tiene los tres términos", "es de tercer grado", ""], F3, manual=True)
Q(EC, "06", "B", RP, r"¿Cuántas soluciones reales tiene la ecuación $3x^2+2x+5=0$?",
  ["Ninguna", "Una única solución real", "Dos soluciones reales distintas", "Infinitas soluciones"], 0,
  ["", "el discriminante no es cero", "el discriminante es negativo", "una cuadrática tiene a lo más dos"], F3, ok=2**2 - 4 * 3 * 5 < 0)
Q(EC, "06", "B", RP, r"¿Cuál es el valor del discriminante de la ecuación $2x^2-3x+1=0$?",
  ["$1$", "$-1$", "$7$", "$13$"], 0,
  ["", "se equivoca en el signo de $b^2$", "calcula $9-2$", "suma $9+4$"], F3, v=["1", "-1", "7", "13"], ans="(-3)**2-4*2*1")
Q(EC, "06", "B", RP, "¿Cuál de las siguientes ecuaciones cuadráticas no tiene soluciones reales?",
  ["$x^2-6x+9=0$", "$x^2+4x+5=0$", "$x^2-2x-3=0$", "$2x^2+x=0$"], 1,
  ["tiene una solución", "", "tiene dos soluciones", "tiene dos soluciones"], F3, ok=[36 - 36, 16 - 20, 4 + 12, 1] == [0, -4, 16, 1])
Q(EC, "06", "B", RP, "¿Cuál de las siguientes ecuaciones cuadráticas tiene dos soluciones reales iguales?",
  ["$x^2-6x+8=0$", "$x^2+5x+6=0$", "$x^2-10x+25=0$", "$x^2+2x+5=0$"], 2,
  ["tiene dos soluciones distintas", "tiene dos soluciones distintas", "", "no tiene soluciones reales"], F3, ok=100 - 100 == 0)
Q(EC, "06", "B", RP, "¿Cuál de las siguientes ecuaciones cuadráticas tiene dos soluciones reales distintas?",
  ["$x^2+6x+9=0$", "$x^2+x+7=0$", "$x^2-7x+10=0$", "$x^2-2x+1=0$"], 2,
  ["tiene una solución", "no tiene soluciones reales", "", "tiene una solución"], F3, ok=49 - 40 > 0)
Q(EC, "01", "M", RP, r"Al escribir la ecuación $(x+4)^2+(x-1)(x+4)=0$ en la forma $ax^2+bx+c=0$, ¿cuál es el valor de $b$?",
  ["$3$", "$11$", "$14$", "$17$"], 1,
  ["considera solo el segundo producto", "", "se equivoca en un término", "suma $8+9$"], F3,
  v=["3", "11", "14", "17"], ans="8+3", nota="Se corrigió la redacción: no es el cuadrado de un binomio.")
Q(EC, "01", "M", RP, r"Al escribir la ecuación $(x+3)^2-2x(x+1)+4=0$ en la forma $ax^2+bx+c=0$, ¿cuál es el valor de $c$?",
  ["$9$", "$13$", "$15$", "$18$"], 1,
  ["olvida el $+4$", "", "se equivoca al sumar", "duplica el $9$"], F3, v=["9", "13", "15", "18"], ans="9+4")
Q(EC, "01", "M", RP, r"¿Cuáles son los coeficientes $a$, $b$ y $c$ de la ecuación $(x-2)x=3x(2x+1)$ escrita en la forma $ax^2+bx+c=0$?",
  ["$a=-5$, $b=-1$, $c=0$", "$a=5$, $b=1$, $c=0$", "$a=-1$, $b=-5$, $c=0$", "$a=-5$, $b=-5$, $c=0$"], 3,
  ["se equivoca al restar $3x$", "se equivoca al restar los términos en $x$", "intercambia $a$ y $b$", ""], F3, manual=True)
Q(EC, "06", "B", RP, r"¿Cuántas soluciones reales tiene la ecuación $4x^2-12x+9=0$?",
  ["Ninguna solución real", "Una única solución real", "Dos soluciones reales distintas", "Infinitas soluciones reales"], 1,
  ["el discriminante es cero, no negativo", "", "el discriminante es cero", "una cuadrática tiene a lo más dos"], F3, ok=144 - 144 == 0)
Q(EC, "02", "B", RP, r"¿Cuál es el conjunto solución de la ecuación $4x^2+16x=0$?",
  [r"$\{0,\ -4\}$", r"$\{-2,\ 2\}$", r"$\{-2,\ 0\}$", r"$\{-4,\ 2\}$"], 0,
  ["", "la trata como $x^2=4$", "divide mal por $4$", "se equivoca en el signo"], F3, ok=4 * 16 - 64 == 0)
Q(EC, "02", "B", RP, r"¿Cuáles son las soluciones de la ecuación $x^2-20=0$?",
  [r"Solo $x=\sqrt{20}$", r"$x=4\sqrt{5}$ y $x=-4\sqrt{5}$", r"$x=2\sqrt{5}$ y $x=-2\sqrt{5}$", r"Solo $x=-\sqrt{20}$"], 2,
  ["olvida la solución negativa", "simplifica mal la raíz", "", "olvida la solución positiva"], F3, ok=(2 * 5 ** 0.5) ** 2 - 20 < 1e-9)
Q(EC, "03", "B", RP, r"¿Cuáles son las soluciones de la ecuación $x^2-4x-5=0$?",
  ["$x=-5$ y $x=1$", "$x=5$ y $x=-1$", "$x=1$ y $x=4$", "$x=-4$ y $x=5$"], 1,
  ["se equivoca en los signos", "", "factoriza mal", "factoriza mal"], F3, ok=25 - 20 - 5 == 0 and 1 + 4 - 5 == 0)
Q(EC, "05", "M", RP, r"¿Cuáles son las soluciones de la ecuación $2x^2-9x-1=0$?",
  [r"$x=\dfrac{9\pm\sqrt{77}}{4}$", r"$x=\dfrac{9\pm\sqrt{89}}{4}$", r"$x=\dfrac{9\pm\sqrt{85}}{4}$", r"$x=\dfrac{-9\pm\sqrt{89}}{4}$"], 1,
  [r"resta $8$ en vez de sumarlo", "", "calcula mal el discriminante", r"usa $b$ en vez de $-b$"], F3, ok=81 + 8 == 89)
Q(EC, "09", "M", RP, r"En la ecuación $x^2-7x+c=0$, una solución es $x=2$. ¿Cuál es el valor de $c$?",
  ["$c=14$", "$c=10$", "$c=12$", "$c=6$"], 1,
  ["calcula $7\\cdot 2$", "", "se equivoca al sumar", "se equivoca en el signo"], F3, v=["14", "10", "12", "6"], ans="-(4-14)")
Q(EC, "09", "M", RP, r"En la ecuación $x^2+bx+20=0$, una solución es $x=-4$. ¿Cuál es el valor de $b$?",
  ["$b=2$", "$b=4$", "$b=9$", "$b=12$"], 2,
  ["se equivoca en el signo", "toma la solución como $b$", "", "se equivoca al sumar"], F3, v=["2", "4", "9", "12"], ans="(16+20)/4")
Q(EC, "09", "M", RP, r"¿Para qué valores de $k$ la ecuación $3x^2+6x+k=0$ tiene dos soluciones reales distintas?",
  ["$k<3$", "$k=3$", "$k>3$", "$k>9$"], 0,
  ["", "es la condición de soluciones iguales", "invierte la desigualdad", "olvida multiplicar por $4\\cdot 3$"], F3, ok=36 - 12 * 2 > 0 and 36 - 12 * 4 < 0)
Q(EC, "09", "M", RP, r"¿Para qué valor de $k$ la ecuación $2x^2-4x+k=0$ tiene dos soluciones reales iguales?",
  ["$k=4$", "$k=2$", "$k=1$", "$k=3$"], 1,
  ["olvida el $4a$", "", "divide por $4$ de más", "se equivoca al despejar"], F3, v=["4", "2", "1", "3"], ans="16/8")
Q(EC, "09", "M", RP, r"¿Para qué valores de $k$ la ecuación $x^2+8x+k=0$ no tiene soluciones reales?",
  ["$k=16$", "$k>16$", "$k<16$", r"$k\leq 16$"], 1,
  ["es la condición de soluciones iguales", "", "invierte la desigualdad", "invierte la desigualdad e incluye el $16$"], F3, ok=64 - 4 * 17 < 0)
Q(EC, "03", "B", RP, r"¿Cuáles son las soluciones de la ecuación $x^2-2x-15=0$?",
  ["$x=-3$ y $x=5$", "$x=3$ y $x=-5$", "$x=2$ y $x=8$", "$x=-2$ y $x=-7$"], 0,
  ["", "se equivoca en los signos", "factoriza mal", "factoriza mal"], F3, ok=9 + 6 - 15 == 0 and 25 - 10 - 15 == 0)
Q(EC, "08", "B", RP, r"¿Qué ecuación tiene como soluciones $x=3$ y $x=8$?",
  ["$x^2-11x+24=0$", "$x^2+11x+24=0$", "$x^2-5x-24=0$", "$x^2-6x+11=0$"], 0,
  ["", "se equivoca en el signo de la suma", "resta las soluciones", "mezcla suma y producto"], F3, ok=9 - 33 + 24 == 0 and 64 - 88 + 24 == 0)
Q(EC, "07", "M", RP, r"¿Cuál es la suma de las soluciones de la ecuación $3x^2-7x+2=0$?",
  [r"$-\dfrac{7}{3}$", r"$\dfrac{7}{3}$", r"$\dfrac{2}{3}$", "$3$"], 1,
  ["olvida el signo de $-\\frac ba$", "", "calcula el producto", "da el coeficiente $a$"], F3, v=["-R(7,3)", "R(7,3)", "R(2,3)", "3"], ans="R(7,3)")
Q(EC, "07", "M", RP, r"¿Cuál es el producto de las soluciones de la ecuación $2x^2+5x-3=0$?",
  [r"$-\dfrac{3}{2}$", r"$\dfrac{5}{2}$", r"$\dfrac{3}{2}$", r"$-\dfrac{5}{2}$"], 0,
  ["", "calcula la suma con signo cambiado", "olvida el signo", "calcula la suma"], F3, v=["-R(3,2)", "R(5,2)", "R(3,2)", "-R(5,2)"], ans="R(-3,2)")
Q(EC, "09", "A", RP, r"¿Para qué valores de $k$ la ecuación $2x^2+kx+5=0$ tiene dos soluciones reales distintas?",
  [r"$k<-2\sqrt{10}$ o $k>2\sqrt{10}$", r"Solo $k>2\sqrt{10}$", r"$-2\sqrt{10}<k<2\sqrt{10}$", "$k>40$"], 0,
  ["", "olvida los valores negativos de $k$", "invierte la desigualdad", "olvida sacar la raíz"], F3, ok=40 ** 0.5 == 2 * 10 ** 0.5,
  nota="Era el desafío de desarrollo; se convirtió en pregunta de alternativas.")

# ------------------------------------------------------------------------------------- razones y proporciones
Q(PR, "01", "B", RE, "En una bolsa hay $10$ pelotas azules, $5$ rojas, $3$ verdes y $2$ amarillas. ¿Cuál es la razón entre las azules y las rojas?",
  [r"$\dfrac{1}{2}$", r"$\dfrac{2}{1}$", r"$\dfrac{10}{3}$", r"$\dfrac{5}{3}$"], 1,
  ["invierte la razón", "", "usa las verdes", "compara rojas con verdes"], F4, v=["R(1,2)", "2", "R(10,3)", "R(5,3)"], ans="R(10,5)")
Q(PR, "03", "M", AR, r"Si $\dfrac{a}{b}=\dfrac{c}{d}$ es una proporción, ¿cuál de las siguientes igualdades NO es una propiedad de las proporciones?",
  [r"$\dfrac{b}{a}=\dfrac{d}{c}$", r"$\dfrac{a+b}{b}=\dfrac{c+d}{d}$", r"$\dfrac{d}{b}=\dfrac{c}{a}$", r"$\dfrac{a+b}{a}=\dfrac{c+d}{d}$"], 3,
  ["es la alternancia (invertir ambas razones)", "es la composición respecto del consecuente", "equivale a $ad=bc$", ""], F4, fijo=True, manual=True)
Q(PR, "01", "B", RP, r"A la razón $\dfrac{4}{7}$ se le suman $5$ unidades al antecedente y $3$ unidades al consecuente. ¿Cuál es la nueva razón?",
  [r"$\dfrac{4}{10}$", r"$\dfrac{9}{10}$", r"$\dfrac{10}{9}$", r"$\dfrac{7}{15}$"], 1,
  ["suma solo al consecuente", "", "invierte la razón", "suma al revés"], F4, v=["R(4,10)", "R(9,10)", "R(10,9)", "R(7,15)"], ans="R(9,10)")
Q(PR, "01", "B", RP, r"En una razón, el consecuente es $8$ y el valor de la razón es $0{,}375$. ¿Cuál es el antecedente?",
  ["$1$", "$2$", "$3$", r"$\dfrac{3}{4}$"], 2,
  ["redondea mal", "divide en vez de multiplicar", "", "toma el valor como fracción"], F4, v=["1", "2", "3", "R(3,4)"], ans="R(375,1000)*8")
Q(PR, "07", "B", MO, "La razón entre la edad de un padre y la de su hija es $10:4$. Si la hija tiene $16$ años, ¿qué edad tiene el padre?",
  ["$20$ años", "$26$ años", "$34$ años", "$40$ años"], 3,
  ["suma $4$ a la edad de la hija", "suma $10$ a la edad de la hija", "se equivoca al multiplicar", ""], F4,
  v=["20", "26", "34", "40"], ans="16*10/4")
Q(PR, "03", "A", AR, r"Considera la proporción $\dfrac{3}{5}=\dfrac{21}{35}$." + afirm(
    r"Por el teorema fundamental de las proporciones, $105=105$.",
    r"Por la composición respecto del antecedente, $\dfrac{8}{3}=\dfrac{56}{21}$.",
    r"Por la descomposición respecto del consecuente, $-\dfrac{2}{5}=-\dfrac{14}{35}$.") + r"\newline ¿Cuál(es) es (son) verdadera(s)?",
  ["Solo I", "Solo I y II", "Solo II y III", "I, II y III"], 3,
  ["II y III también son verdaderas", "III también es verdadera", "I también es verdadera", ""], F4, fijo=True,
  ok=3 * 35 == 5 * 21 and Fr(8, 3) == Fr(56, 21) and Fr(-2, 5) == Fr(-14, 35))
Q(PR, "07", "M", RP, "La suma de dos números es $200$ y la razón entre ellos es $12:13$. ¿Cuál es la diferencia entre el primero y el segundo?",
  ["$-4$", "$-8$", "$2$", "$8$"], 1,
  ["divide por $50$", "", "se equivoca al repartir", "resta en el orden inverso"], F4, v=["-4", "-8", "2", "8"], ans="200*12/25-200*13/25")
Q(PR, "07", "M", MO, "Los lados de un rectángulo están en razón $1:3$ y su perímetro es $40$. Si el largo es mayor que el ancho, ¿cuál es la diferencia entre el largo y el ancho?",
  ["$5$", "$10$", "$15$", "$20$"], 1,
  ["da el ancho", "", "da el largo", "reparte el perímetro como si fuera la suma de dos lados"], F4, v=["5", "10", "15", "20"], ans="15-5")
Q(PR, "04", "M", RP, r"Los ángulos interiores de un triángulo están en la razón $6:2:1$. ¿Cuánto suman los dos ángulos más pequeños?",
  [r"$20^\circ$", r"$40^\circ$", r"$60^\circ$", r"$120^\circ$"], 2,
  ["da solo el menor", "da solo el del medio", "", "da el mayor"], F4, v=["20", "40", "60", "120"], ans="180*3/9")
Q(PR, "04", "M", RP, "El perímetro de un triángulo es $51$ cm y sus lados están en la razón $5:4:8$. ¿Cuánto mide el doble del lado menor?",
  ["$12$ cm", "$15$ cm", "$24$ cm", "$30$ cm"], 2,
  ["da el lado menor sin duplicar", "toma el lado de razón $5$", "", "duplica el lado de razón $5$"], F4, v=["12", "15", "24", "30"], ans="2*4*51/17")
Q(PR, "04", "M", RP, r"En la serie de razones $x:y:z=4:7:10$ se cumple que $x+y-z=5$. ¿Cuáles son los valores de $x$, $y$ y $z$?",
  ["$x=10$, $y=5$, $z=20$", "$x=15$, $y=20$, $z=35$", "$x=40$, $y=70$, $z=100$", "$x=20$, $y=35$, $z=50$"], 3,
  ["no respeta la razón", "no respeta la razón", "usa la constante $10$", ""], F4, ok=(20 + 35 - 50 == 5) and (20 * 7 == 35 * 4))
Q(PR, "07", "B", RP, "La diferencia entre dos números es $50$ y están en la razón $3:1$. ¿Cuáles son los números?",
  ["$75$ y $25$", "$80$ y $30$", "$100$ y $50$", "$150$ y $100$"], 0,
  ["", "no respeta la razón", "no respeta la razón", "no respeta la razón"], F4, ok=75 - 25 == 50 and 75 == 3 * 25)
Q(PR, "05", "B", AR, "¿Cuál de las siguientes situaciones corresponde a una proporcionalidad directa?",
  ["Número de trabajadores y número de días que demora una obra.", "Costo de un estacionamiento (sin cobro fijo) y número de horas.",
   "Cantidad de animales y tiempo que dura el alimento.", "Número de camiones y viajes que debe hacer cada uno para trasladar una carga."], 1,
  ["es inversa", "", "es inversa", "es inversa"], F4, manual=True)
Q(PR, "05", "B", MO, "Una fábrica produce $240$ unidades en $8$ horas. Si la producción es directamente proporcional al tiempo, ¿cuántas unidades produce en $5$ horas?",
  ["$120$", "$150$", "$180$", "$200$"], 1,
  ["calcula la mitad", "", "se equivoca al calcular la constante", "resta $40$"], F4, v=["120", "150", "180", "200"], ans="240/8*5")
Q(PR, "06", "M", AR, r"¿Cuál(es) de las siguientes situaciones representa(n) una proporcionalidad inversa?" + afirm(
    "Número de trabajadores y número de días que tardan en terminar una obra.",
    "Velocidad de un vehículo y tiempo que tarda en un recorrido fijo.",
    "Cantidad de pintura y metros cuadrados por pintar."),
  ["Solo I", "Solo II", "Solo I y II", "I, II y III"], 2,
  ["II también es inversa", "I también es inversa", "", "III es directa"], F4, fijo=True, manual=True)
Q(PR, "06", "B", MO, r"Un automóvil tarda $6$ horas en recorrer una distancia a $60$ km/h. ¿Cuánto tardará a $90$ km/h?",
  ["$3$ horas", "$4$ horas", "$5$ horas", "$9$ horas"], 1,
  ["calcula la mitad", "", "resta una hora", "la trata como directa"], F4, v=["3", "4", "5", "9"], ans="6*60/90")

Q(PR, "01", "B", RE, r"En una actividad deportiva participaron $24$ estudiantes de séptimo y $18$ de octavo básico. ¿Cuál es la razón irreductible entre los de séptimo y los de octavo?",
  ["$4:3$", "$3:4$", "$3:2$", "$7:6$"], 0,
  ["", "invierte la razón", "simplifica mal", "suma $1$ a cada término"], F5, manual=True)
Q(PR, "01", "B", RP, r"En una razón, el antecedente es $15$ y el valor de la razón es $0{,}75$. ¿Cuál es el consecuente?",
  ["$11{,}25$", "$15$", "$20$", "$22{,}5$"], 2,
  ["multiplica en vez de dividir", "repite el antecedente", "", "se equivoca al dividir"], F5, v=["R(45,4)", "15", "20", "R(45,2)"], ans="15/R(3,4)")
Q(PR, "01", "B", RE, r"En una caja hay $12$ lápices azules, $8$ rojos y $4$ verdes. ¿Cuál es la razón entre los lápices rojos y el total?",
  ["$1:2$", "$1:3$", "$2:3$", "$2:5$"], 1,
  ["compara rojos con azules invertido", "", "compara rojos con azules", "olvida los verdes"], F5, manual=True)
Q(PR, "02", "B", RP, r"¿Cuál(es) de las siguientes parejas de razones forma(n) una proporción?" + afirm(
    r"$\dfrac{6}{8}$ y $\dfrac{9}{12}$", r"$\dfrac{10}{15}$ y $\dfrac{14}{21}$", r"$\dfrac{12}{18}$ y $\dfrac{20}{30}$"),
  ["Solo I", "Solo II", "Solo I y III", "I, II y III"], 3,
  ["II y III también", "I y III también", "II también", ""], F5, fijo=True,
  ok=Fr(6, 8) == Fr(9, 12) and Fr(10, 15) == Fr(14, 21) and Fr(12, 18) == Fr(20, 30))
Q(PR, "07", "B", RP, r"La suma de dos números es $98$ y están en la razón $2:5$. ¿Cuál es el mayor?",
  ["$28$", "$56$", "$70$", "$84$"], 2,
  ["da el menor", "duplica el menor", "", "se equivoca al repartir"], F5, v=["28", "56", "70", "84"], ans="98*5/7")
Q(PR, "07", "B", RP, r"La diferencia entre dos números es $36$ y están en la razón $1:4$. ¿Cuál es el menor?",
  ["$9$", "$12$", "$18$", "$24$"], 1,
  ["divide por $4$", "", "divide por $2$", "se equivoca al repartir"], F5, v=["9", "12", "18", "24"], ans="36/3")
Q(PR, "04", "M", MO, r"Una herencia de $\$\,7{.}200{.}000$ se reparte entre tres hijos en la razón $2:3:4$. ¿Cuánto recibe el que obtiene la mayor parte?",
  [r"$\$\,1{.}600{.}000$", r"$\$\,2{.}400{.}000$", r"$\$\,2{.}700{.}000$", r"$\$\,3{.}200{.}000$"], 3,
  ["da la menor parte", "da la parte del medio", "reparte en $8$ partes en vez de $9$", ""], F5,
  v=["1600000", "2400000", "2700000", "3200000"], ans="7200000*4/9")
Q(PR, "04", "M", RP, r"Si $x:y:z=3:5:4$ y $2x+4y-3z=28$, ¿cuál es el valor de $x+y+z$?",
  ["$18$", "$21$", "$24$", "$28$"], 2,
  ["se equivoca en la constante", "se equivoca en la constante", "", "da el valor de la condición"], F5,
  v=["18", "21", "24", "28"], ans="12*28/(6+20-12)", nota="La clave marcada en la original (21) era incorrecta; el resultado es 24.")
Q(PR, "02", "M", RP, r"¿Cuál es el valor de $x$ en la proporción $\dfrac{x+7}{2x-1}=\dfrac{3}{5}$?",
  ["$38$", "$41$", "$43$", "$45$"], 0,
  ["", "se equivoca en un signo", "se equivoca en un signo", "se equivoca al multiplicar"], F5, v=["38", "41", "43", "45"], ans="38",
  ok=Fr(38 + 7, 2 * 38 - 1) == Fr(3, 5))
Q(PR, "07", "B", MO, r"En una biblioteca, la razón entre libros de Matemática y de Ciencias es $3:5$. Si hay $45$ libros de Matemática, ¿cuántos hay de Ciencias?",
  ["$60$", "$75$", "$80$", "$90$"], 1,
  ["suma $15$", "", "se equivoca al calcular la constante", "duplica"], F5, v=["60", "75", "80", "90"], ans="45*5/3")
Q(PR, "07", "B", MO, r"La razón entre pinos y árboles nativos de un parque es $5:3$. Si hay $90$ pinos, ¿cuántos árboles nativos hay?",
  ["$45$", "$54$", "$60$", "$72$"], 1,
  ["calcula la mitad", "", "resta $30$", "se equivoca al calcular la constante"], F5, v=["45", "54", "60", "72"], ans="90*3/5")
Q(PR, "07", "B", MO, r"La razón entre mujeres y hombres inscritos en una competencia es $7:4$. Si se inscribieron $84$ mujeres, ¿cuántos hombres se inscribieron?",
  ["$48$", "$44$", "$42$", "$38$"], 0,
  ["", "resta $40$", "calcula la mitad", "se equivoca al calcular la constante"], F5, v=["48", "44", "42", "38"], ans="84*4/7")
Q(PR, "07", "M", MO, r"Una madre tiene $48$ años y su hija $24$. ¿Cuántos años deben pasar para que sus edades estén en la razón $5:3$?",
  ["$8$", "$10$", "$12$", "$15$"], 2,
  ["no verifica la razón", "no verifica la razón", "", "no verifica la razón"], F5, v=["8", "10", "12", "15"], ans="12",
  ok=Fr(48 + 12, 24 + 12) == Fr(5, 3))
Q(PR, "07", "M", MO, r"Un estanque grande tiene $84$ L y uno pequeño $36$ L. Si a ambos se les agrega la misma cantidad de agua, ¿cuántos litros hay que agregar a cada uno para que queden en la razón $5:3$?",
  ["$12$", "$18$", "$24$", "$36$"], 3,
  ["no verifica la razón", "no verifica la razón", "no verifica la razón", ""], F5, v=["12", "18", "24", "36"], ans="36",
  ok=Fr(84 + 36, 36 + 36) == Fr(5, 3))
Q(PR, "02", "M", AR, r"Si $\dfrac{3}{7}=\dfrac{x}{21}$ y $\dfrac{y}{9}=\dfrac{20}{12}$, ¿cuál(es) de las siguientes afirmaciones es (son) verdadera(s)?"
  + afirm("$x+y=21$", "$y-x=9$", r"$\dfrac{x}{3}=\dfrac{y}{5}$"),
  ["Solo I", "Solo III", "Solo II y III", "I, II y III"], 1,
  ["$x+y=24$", "", "$y-x=6$", "I y II son falsas"], F5, fijo=True, ok=(9 + 15 != 21) and (15 - 9 != 9) and Fr(9, 3) == Fr(15, 5))
Q(PR, "05", "B", AR, "¿Cuál de las siguientes situaciones corresponde a una proporcionalidad directa?",
  ["La velocidad de un automóvil y el tiempo en recorrer una distancia fija.", "La cantidad de trabajadores y los días necesarios para terminar una obra.",
   "La cantidad de personas que comparten una pizza y la porción de cada una.", "La cantidad de cuadernos comprados y el costo total, si todos valen lo mismo."], 3,
  ["es inversa", "es inversa", "es inversa", ""], F5, manual=True)


def _recta_directa():
    return (r"\begin{tikzpicture}[scale=0.7, font=\scriptsize]" "\n"
            r"\draw[->] (0,0)--(4,0) node[right]{$x$}; \draw[->] (0,0)--(0,5) node[above]{$y$};" "\n"
            r"\draw[azul, thick] (0,0)--(2.4,4.8);" "\n"
            r"\draw[dashed] (1,0)--(1,2)--(0,2); \draw[dashed] (2,0)--(2,4)--(0,4);" "\n"
            r"\fill (1,2) circle (2pt); \fill (2,4) circle (2pt);" "\n"
            r"\node[below] at (1,0){$m$}; \node[below] at (2,0){$m+1$}; \node[left] at (0,2){$2$}; \node[left] at (0,4){$4$};" "\n"
            r"\end{tikzpicture}")


def _hiperbola(xs, ys, etx, ety, k):
    pts = " -- ".join(f"({x / 10:.2f},{min(k / (x / 10), 7):.2f})" for x in range(int(10 * k / 7) + 1, 56))
    puntos = " ".join(f"\\draw[dashed] ({a},0)--({a},{b})--(0,{b}); \\fill ({a},{b}) circle (2pt);" for a, b in zip(xs, ys))
    rot = " ".join(f"\\node[below] at ({a},0){{${t}$}};" for a, t in zip(xs, etx)) + " " + \
        " ".join(f"\\node[left] at (0,{b}){{${t}$}};" for b, t in zip(ys, ety))
    return (r"\begin{tikzpicture}[xscale=0.95, yscale=0.6, font=\scriptsize]" "\n"
            r"\draw[->] (0,0)--(6,0) node[right]{$x$}; \draw[->] (0,0)--(0,7.3) node[above]{$y$};" "\n"
            f"\\draw[azul, thick] {pts};\n{puntos}\n{rot}\n\\end{{tikzpicture}}")


Q(PR, "05", "M", RP, r"En el gráfico, $x$ e $y$ son cantidades directamente proporcionales. ¿Cuál es el valor de $(m+3)$?" + fig(PR, _recta_directa()),
  ["$1$", "$4$", "$5$", "$7$"], 1,
  ["da el valor de $m$", "", "suma mal", "toma $m=4$"], F5, v=["1", "4", "5", "7"], ans="1+3", ok=Fr(2, 1) == Fr(4, 1 + 1))
Q(PR, "05", "B", RE, r"¿Cuál(es) de las siguientes tablas corresponde(n) a variables directamente proporcionales?" + afirm(
    r"$\begin{array}{c|cccc} x&2&4&6&8\\ \hline y&10&20&30&40\end{array}$",
    r"$\begin{array}{c|cccc} x&2&4&6&8\\ \hline y&7&11&15&19\end{array}$",
    r"$\begin{array}{c|cccc} x&3&5&7&9\\ \hline y&9&15&21&27\end{array}$"),
  ["Solo I", "Solo II", "Solo I y II", "Solo I y III"], 3,
  ["III también tiene cociente constante", "el cociente no es constante", "II no tiene cociente constante", ""], F5, fijo=True,
  ok=len({Fr(b, a) for a, b in [(2, 10), (4, 20), (6, 30), (8, 40)]}) == 1 and len({Fr(b, a) for a, b in [(2, 7), (4, 11)]}) == 2)
Q(PR, "05", "B", MO, r"Para preparar un jugo se usan $4$ cucharadas de concentrado por cada $10$ vasos de agua. ¿Cuántas cucharadas se necesitan para $25$ vasos?",
  ["$8$", "$10$", "$12$", "$15$"], 1,
  ["duplica las cucharadas", "", "se equivoca al calcular la constante", "resta $10$ a los vasos"], F5, v=["8", "10", "12", "15"], ans="4*25/10")
Q(PR, "05", "B", MO, r"Imprimir $15$ afiches cuesta $\$\,45{.}000$ y cada afiche tiene el mismo precio. ¿Cuánto cuesta imprimir $24$ afiches?",
  [r"$\$\,60{.}000$", r"$\$\,66{.}000$", r"$\$\,72{.}000$", r"$\$\,75{.}000$"], 2,
  ["se equivoca al calcular el precio unitario", "se equivoca al calcular el precio unitario", "", "se equivoca al calcular el precio unitario"], F5,
  v=["60000", "66000", "72000", "75000"], ans="45000/15*24")
Q(PR, "05", "M", AR, r"El gráfico representa dos variables directamente proporcionales." + afirm(
    "La constante de proporcionalidad es $3$.", "Si $x=3$, entonces $y=8$.", "Cuando $x$ aumenta en $1$, $y$ aumenta en $3$.")
  + r"\newline ¿Cuál(es) es (son) verdadera(s)?" + fig(PR, r"""\begin{tikzpicture}[scale=0.5, font=\scriptsize]
\draw[->] (0,0)--(3,0) node[right]{$x$}; \draw[->] (0,0)--(0,7) node[above]{$y$};
\draw[azul, thick] (0,0)--(2.2,6.6);
\draw[dashed] (1,0)--(1,3)--(0,3); \draw[dashed] (2,0)--(2,6)--(0,6);
\fill (1,3) circle (2pt); \fill (2,6) circle (2pt);
\node[below] at (1,0){$2$}; \node[below] at (2,0){$4$}; \node[left] at (0,3){$6$}; \node[left] at (0,6){$12$};
\end{tikzpicture}"""),
  ["Solo I y II", "Solo I y III", "Solo II y III", "I, II y III"], 1,
  ["II es falsa: $y=9$", "", "I es verdadera", "II es falsa: $y=9$"], F5, fijo=True, ok=6 / 2 == 12 / 4 == 3)
Q(PR, "06", "B", AR, "¿Cuál de las siguientes situaciones corresponde a una proporcionalidad inversa?",
  ["La cantidad de trabajadores y los días para terminar una obra, si todos trabajan al mismo ritmo.",
   "La cantidad de cuadernos comprados y el costo total, si todos valen lo mismo.",
   "Los litros de agua y las botellas necesarias para envasarla, si todas tienen igual capacidad.",
   "Los kilogramos de fruta comprados y el costo total, si el precio por kilo es fijo."], 0,
  ["", "es directa", "es directa", "es directa"], F5, manual=True)
Q(PR, "06", "M", RP, r"En el gráfico, $x$ e $y$ son cantidades inversamente proporcionales. ¿Cuál es el valor de $(m+2)$?"
  + fig(PR, _hiperbola([2, 3], [3, 2], ["m", "m+1"], ["3", "2"], 6)),
  ["$4$", "$5$", "$6$", "$8$"], 0,
  ["", "toma $m=3$", "suma mal", "la trata como directa"], F5, v=["4", "5", "6", "8"], ans="2+2", ok=3 * 2 == 2 * (2 + 1))
Q(PR, "06", "B", RE, r"¿Cuál(es) de las siguientes tablas corresponde(n) a variables inversamente proporcionales?" + afirm(
    r"$\begin{array}{c|cccc} x&2&3&4&6\\ \hline y&18&12&9&6\end{array}$",
    r"$\begin{array}{c|cccc} x&2&4&6&8\\ \hline y&5&10&15&20\end{array}$",
    r"$\begin{array}{c|cccc} x&1&2&3&4\\ \hline y&24&12&8&6\end{array}$"),
  ["Solo I", "Solo II", "Solo I y II", "Solo I y III"], 3,
  ["III también tiene producto constante", "es directa", "II es directa", ""], F5, fijo=True,
  ok=len({a * b for a, b in [(2, 18), (3, 12), (4, 9), (6, 6)]}) == 1 and len({a * b for a, b in [(1, 24), (2, 12), (3, 8), (4, 6)]}) == 1)
Q(PR, "06", "B", MO, r"Si $6$ trabajadores terminan una obra en $20$ días, ¿cuántos días demoran $10$ trabajadores al mismo ritmo?",
  ["$10$", "$12$", "$15$", "$18$"], 1,
  ["calcula la mitad", "", "resta $5$", "resta $2$"], F5, v=["10", "12", "15", "18"], ans="6*20/10")
Q(PR, "06", "B", MO, r"Un automóvil demora $8$ horas en recorrer cierta distancia a $60$ km/h. ¿Cuánto demora a $80$ km/h?",
  ["$4$ horas", "$5$ horas", "$6$ horas", "$7$ horas"], 2,
  ["calcula la mitad", "resta $3$", "", "resta $1$"], F5, v=["4", "5", "6", "7"], ans="8*60/80")
Q(PR, "06", "M", AR, r"El gráfico representa dos variables inversamente proporcionales." + afirm(
    "La constante de proporcionalidad es $24$.", "Si $x=3$, entonces $y=8$.", "Cuando $x$ aumenta, $y$ también aumenta.")
  + r"\newline ¿Cuál(es) es (son) verdadera(s)?" + fig(PR, _hiperbola([1, 2], [6, 3], ["2", "4"], ["12", "6"], 6)),
  ["Solo I", "Solo I y II", "Solo II y III", "I, II y III"], 1,
  ["II también es verdadera", "", "III es falsa", "III es falsa"], F5, fijo=True, ok=2 * 12 == 4 * 6 == 3 * 8 == 24)
Q(PR, "07", "B", RP, r"Si $x:y=2:7$ y $x+y=54$, ¿cuál es el mayor de los números?",
  ["$12$", "$24$", "$30$", "$42$"], 3,
  ["da el menor", "duplica el menor", "se equivoca al repartir", ""], F5, v=["12", "24", "30", "42"], ans="54*7/9")
