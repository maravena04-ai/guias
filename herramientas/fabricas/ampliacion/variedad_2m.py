"""variedad_2m.py · Plantillas de variedad para 2° medio (ver variedad.py)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as F

from completar_20_plantillas import d, n, par
from variedad_1m import poli
from variedad_7b import C, D, E, RO, nom
from variedad_8b import rq, sg


# ================================================================== 2M-NUM-REAL
def real01_e(r):
    a = r.choice([4, 9, 16, 25, 49])
    q = nom(r)
    return E("B", f"{q} dice que $\\sqrt{{{a}}}$ es irracional «porque tiene raíz».", f"$\\sqrt{{{a}}}={math.isqrt(a)}$ es entero: " + RO("es racional") + ".")


def real03_e(r):
    q = nom(r)
    return E("M", f"{q} dice que $3{{,}}14$ es irracional porque «es el número $\\pi$».",
             "$3{,}14=\\dfrac{314}{100}$ es racional; es solo una aproximación de $\\pi$, que " + RO("sí es irracional") + ".")


def real04_d(r):
    return D("A", "Si $\\sqrt{2}=\\dfrac{a}{b}$ con la fracción irreducible, entonces $a^2=2b^2$. ¿Qué se concluye sobre la paridad de $a$ y de $b$? ¿Por qué es una contradicción?",
             "$a^2$ es par, así que $a$ es par: $a=2k$. Entonces $4k^2=2b^2$, $b^2=2k^2$ y $b$ también es par. " + RO("Ambos pares contradice que la fracción sea irreducible") + ".")


def real05_e(r):
    a = r.choice([2, 3, 5, 7])
    q = nom(r)
    return E("M", f"{q} aproximó $\\sqrt{{{a}}}$ por truncamiento a la centésima como ${d(round(math.sqrt(a), 2), 2)}$." if round(math.sqrt(a), 2) != math.floor(math.sqrt(a) * 100) / 100 else None,
             f"Eso es redondeo. Truncar es cortar: $\\sqrt{{{a}}}\\approx" + RO(d(math.floor(math.sqrt(a) * 100) / 100, 2)) + "$.")


def real09_e(r):
    a, b = r.choice([(2, 3), (3, 2), (5, 2)])
    q = nom(r)
    x, y = a * math.sqrt(b), b * math.sqrt(a)
    return E("M", f"{q} dice que ${a}\\sqrt{{{b}}}<{b}\\sqrt{{{a}}}$ porque ${a}<{b}$." if a < b else f"{q} dice que ${a}\\sqrt{{{b}}}>{b}\\sqrt{{{a}}}$ porque ${a}>{b}$.",
             f"Hay que comparar los cuadrados: ${a * a * b}$ y ${b * b * a}$. Así " + RO(f"${a}\\sqrt{{{b}}}" + ("<" if x < y else ">") + f"{b}\\sqrt{{{a}}}$") + ".")


def real11_d(r):
    return D("A", "¿Es la suma de dos irracionales siempre irracional? Busca un ejemplo y un contraejemplo.",
             "No siempre: $\\sqrt{2}+\\sqrt{3}$ es irracional, pero $\\sqrt{2}+(-\\sqrt{2})=0$ es racional. " + RO("Los irracionales no son cerrados para la suma") + ".")


def real12_c(r):
    a = r.randint(3, 9)
    return C("M", f"La diagonal de un cuadrado de ${a}$ m mide ${a}\\sqrt{{2}}$ m. Si se usa $\\sqrt{{2}}\\approx1{{,}}4$, ¿cuál es el error cometido?",
             f"Valor real $\\approx{d(a * math.sqrt(2), 3)}$; aproximado ${d(a * 1.4, 1)}$; error $\\approx" + RO(d(a * math.sqrt(2) - a * 1.4, 3)) + "$ m.")


# ================================================================== 2M-NUM-RAIZ
def raiz02_e(r):
    a = r.randint(2, 6)
    q = nom(r)
    return E("M", f"{q} escribió $\\sqrt{{(-{a})^2}}=-{a}$.", f"$(-{a})^2={a * a}$ y $\\sqrt{{{a * a}}}=" + RO(str(a)) + "$.")


def raiz03_e(r):
    a, b = r.choice([(2, 8), (3, 12), (2, 18), (5, 20)])
    q = nom(r)
    return E("B", f"{q} calculó $\\sqrt{{{a}}}\\cdot\\sqrt{{{b}}}=\\sqrt{{{a + b}}}$.", f"Se multiplican las cantidades subradicales: $\\sqrt{{{a * b}}}=" + RO(str(math.isqrt(a * b))) + "$.")


def raiz05_e(r):
    a, b = r.choice([(4, 3), (9, 2), (4, 5), (16, 2), (9, 5)])
    q = nom(r)
    return E("M", f"{q} simplificó $\\sqrt{{{a * b}}}={a}\\sqrt{{{b}}}$.", f"Sale la raíz de ${a}$: " + RO(f"${math.isqrt(a)}\\sqrt{{{b}}}$") + ".")


def raiz07_e(r):
    a, b = r.randint(2, 5), r.randint(2, 5)
    k = r.choice([2, 3, 5])
    q = nom(r)
    return E("B", f"{q} sumó ${a}\\sqrt{{{k}}}+{b}\\sqrt{{{k}}}={a + b}\\sqrt{{{2 * k}}}$.", f"Son raíces semejantes: se suman los coeficientes: " + RO(f"${a + b}\\sqrt{{{k}}}$") + ".")


def raiz07_d(r):
    return D("A", "¿Es cierto que $\\sqrt{a}+\\sqrt{b}=\\sqrt{a+b}$ para todo $a,b\\ge0$? Busca un caso en que sí y uno en que no.",
             "Sí si $a=0$ o $b=0$. No con $a=9$, $b=16$: $3+4=7\\ne5$. " + RO("No es cierto en general") + ".")


def raiz10_e(r):
    a, b = r.randint(2, 9), r.choice([2, 3, 5, 7])
    q = nom(r)
    return E("M", f"{q} racionalizó $\\dfrac{{{a}}}{{\\sqrt{{{b}}}}}$ multiplicando arriba y abajo por ${b}$.",
             f"Se multiplica por $\\sqrt{{{b}}}$: " + RO(f"$\\dfrac{{{a}\\sqrt{{{b}}}}}{{{b}}}$") + ".")


def raiz11_e(r):
    a = r.choice([2, 3, 5])
    q = nom(r)
    return E("A", f"Para racionalizar $\\dfrac{{1}}{{1+\\sqrt{{{a}}}}}$, {q} multiplicó por $\\dfrac{{1+\\sqrt{{{a}}}}}{{1+\\sqrt{{{a}}}}}$.",
             f"Se usa el conjugado $1-\\sqrt{{{a}}}$: $\\dfrac{{1-\\sqrt{{{a}}}}}{{1-{a}}}=" + RO(f"\\dfrac{{\\sqrt{{{a}}}-1}}{{{a - 1}}}") + "$.")


def raiz13_c(r):
    A = r.choice([50, 72, 98, 128])
    return C("M", f"Un cuadrado tiene ${A}$ cm$^2$ de área. Expresa su lado como raíz simplificada.",
             f"$\\sqrt{{{A}}}=" + RO(f"{math.isqrt(A // 2)}\\sqrt{{2}}") + f"$ cm.")


# ================================================================== 2M-NUM-POT · exponente racional
def pot02_e(r):
    a = r.choice([8, 27, 64])
    q = nom(r)
    return E("B", f"{q} calculó ${a}^{{\\frac{{1}}{{3}}}}=\\dfrac{{{a}}}{{3}}$.", f"Es la raíz cúbica: $\\sqrt[3]{{{a}}}=" + RO(str(round(a ** (1 / 3)))) + "$.")


def pot03_e(r):
    a, m, k = r.choice([(8, 2, 3), (16, 3, 4), (27, 2, 3)])
    q = nom(r)
    rt = round(a ** (1 / k))
    return E("M", f"{q} calculó ${a}^{{\\frac{{{m}}}{{{k}}}}}=\\sqrt[{m}]{{{a}^{k}}}$.", f"El denominador es el índice: $\\sqrt[{k}]{{{a}^{m}}}={rt}^{m}=" + RO(str(rt ** m)) + "$.")


def pot04_e(r):
    a = r.choice([4, 9, 25])
    q = nom(r)
    return E("M", f"{q} calculó ${a}^{{-\\frac{{1}}{{2}}}}=-{math.isqrt(a)}$.", f"El signo negativo invierte: $\\dfrac{{1}}{{\\sqrt{{{a}}}}}=" + RO(f"\\dfrac{{1}}{{{math.isqrt(a)}}}") + "$.")


def pot07_e(r):
    q = nom(r)
    a, b = r.choice([(F(1, 2), F(1, 3)), (F(1, 4), F(1, 2)), (F(2, 3), F(1, 6))])
    fe = lambda t: f"\\frac{{{t.numerator}}}{{{t.denominator}}}"
    return E("M", f"{q} calculó $x^{{{fe(a)}}}\\cdot x^{{{fe(b)}}}=x^{{{fe(a * b)}}}$.", f"Se suman los exponentes: " + RO(f"$x^{{{fe(a + b)}}}$") + ".")


def pot09_d(r):
    return D("A", "Ordena de menor a mayor sin calculadora: $2^{\\frac12}$, $3^{\\frac13}$ y $6^{\\frac16}$. (Pista: elévalos a la sexta.)",
             "A la sexta: $8$, $9$ y $6$. Orden: " + RO("$6^{\\frac16}<2^{\\frac12}<3^{\\frac13}$") + ".")


def pot10_e(r):
    a = r.choice([2, 3])
    k = r.choice([2, 3])
    q = nom(r)
    return E("A", f"Para resolver $x^{{\\frac{{1}}{{{k}}}}}={a}$, {q} escribió $x=\\dfrac{{{a}}}{{{k}}}$.", f"Se eleva a ${k}$: $x={a}^{k}=" + RO(str(a ** k)) + "$.")


# ================================================================== 2M-NUM-LOG
def log01_e(r):
    b, e = r.choice([(2, 5), (3, 4), (5, 3), (10, 4)])
    q = nom(r)
    return E("B", f"{q} escribió que $\\log_{{{b}}}{n(b ** e)}={n(b ** e)}^{{{b}}}$.", f"El logaritmo es el exponente: $\\log_{{{b}}}{n(b ** e)}=" + RO(str(e)) + f"$ porque ${b}^{e}={n(b ** e)}$.")


def log04_e(r):
    a = r.randint(2, 9)
    q = nom(r)
    return E("M", f"{q} dice que $\\log(-{a * 10})$ es negativo «porque el número es negativo».", "El logaritmo de un número negativo " + RO("no está definido") + " en los reales.")


def log06_e(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    q = nom(r)
    return E("M", f"{q} escribió $\\log({a}+{b})=\\log{a}+\\log{b}$.", f"La propiedad es para el producto: $\\log({a}\\cdot{b})=\\log{a}+\\log{b}$. Aquí $\\log({a}+{b})=" + RO(f"\\log{a + b}") + "$.")


def log08_e(r):
    a, k = r.randint(2, 9), r.randint(2, 4)
    q = nom(r)
    return E("M", f"{q} escribió $\\log({a}^{k})=(\\log{a})^{k}$.", f"El exponente pasa multiplicando: " + RO(f"${k}\\log{a}$") + ".")


def log10_c(r):
    a, b = r.choice([(2, 30), (3, 50), (5, 80)])
    return C("M", f"Usando la calculadora y el cambio de base, calcula $\\log_{{{a}}}{b}$ con dos decimales.",
             f"$\\dfrac{{\\log{b}}}{{\\log{a}}}\\approx" + RO(d(math.log(b, a), 2)) + "$")


def log12_d(r):
    p = r.choice([10, 20])
    return D("A", f"Un capital crece un ${p}\\%$ anual. ¿En cuántos años se duplica? Plantea la ecuación con logaritmos.",
             f"${d(1 + p / 100, 1)}^t=2$: $t=\\dfrac{{\\log2}}{{\\log{d(1 + p / 100, 1)}}}\\approx" + RO(d(math.log(2) / math.log(1 + p / 100), 2)) + "$ años.", hab="Modelar")


# ================================================================== 2M-ALG-ECUAD
def ecuad02_e(r):
    a = r.randint(2, 9)
    q = nom(r)
    return E("B", f"{q} resolvió $x^2={a * a}$ y escribió solo $x={a}$.", f"Hay dos soluciones: " + RO(f"$x=\\pm{a}$") + ".")


def ecuad02_d(r):
    a = r.randint(2, 7)
    q = nom(r)
    return E("M", f"{q} resolvió $x^2-{a}x=0$ dividiendo por $x$ y obtuvo solo $x={a}$.", f"Al dividir por $x$ se pierde $x=0$. Factorizando $x(x-{a})=0$: " + RO(f"$x=0$ o $x={a}$") + ".")


def ecuad03_e(r):
    p, s = r.randint(1, 6), r.randint(1, 6)
    q = nom(r)
    return E("M", f"{q} resolvió $(x-{p})(x+{s})=0$ y dio como soluciones $x=-{p}$ y $x={s}$.", f"Cada factor se iguala a cero: " + RO(f"$x={p}$ o $x=-{s}$") + ".")


def ecuad03_e2(r):
    p, s = r.randint(1, 5), r.randint(1, 5)
    k = r.randint(2, 6)
    q = nom(r)
    return E("A", f"{q} resolvió $(x-{p})(x-{s})={k}$ igualando cada factor a ${k}$.",
             "Solo se iguala cada factor a cero cuando el producto es $0$: hay que " + RO(f"desarrollar y resolver $x^2-{p + s}x+{p * s - k}=0$") + ".")


def ecuad04_e(r):
    b = 2 * r.randint(1, 5)
    q = nom(r)
    return E("A", f"Para completar el cuadrado en $x^2+{b}x$, {q} sumó ${b * b}$.", f"Se suma el cuadrado de la mitad del coeficiente: " + RO(f"$\\left(\\dfrac{{{b}}}{{2}}\\right)^2={b * b // 4}$") + ".")


def ecuad05_e(r):
    x1, x2 = r.randint(1, 5), -r.randint(1, 5)
    b, c = -(x1 + x2), x1 * x2
    q = nom(r)
    return E("M", f"Para ${poli(1, b, c)}=0$, {q} usó la fórmula con $-b={b}$.",
             f"Como $b={b}$, $-b={-b}$: $x=\\dfrac{{{-b}\\pm\\sqrt{{{b * b - 4 * c}}}}}{{2}}$, " + RO(f"$x={x1}$ o $x={x2}$") + "." if b != 0 else None)


def ecuad06_d(r):
    return D("A", "¿Para qué valores de $k$ la ecuación $x^2+kx+9=0$ tiene una única solución real (doble)?",
             "Discriminante cero: $k^2-36=0$, " + RO("$k=6$ o $k=-6$") + ".")


def ecuad07_e(r):
    a, b, c = r.randint(2, 4), r.randint(1, 9), r.randint(1, 9)
    q = nom(r)
    return E("M", f"Para ${a}x^2+{b}x-{c}=0$, {q} dijo que la suma de las soluciones es ${b}$.", f"La suma es $-\\dfrac{{b}}{{a}}=" + RO(rq(F(-b, a))) + "$.")


def ecuad08_c(r):
    x1, x2 = r.randint(-5, 5), r.randint(-5, 5)
    return C("M", f"Escribe una ecuación cuadrática cuyas soluciones sean ${x1}$ y ${x2}$.",
             f"$(x{'-' if x1 >= 0 else '+'}{abs(x1)})(x{'-' if x2 >= 0 else '+'}{abs(x2)})=0$, es decir, " + RO(f"${poli(1, -(x1 + x2), x1 * x2)}=0$") + ".")


def ecuad10_c(r):
    a = r.randint(4, 12)
    return C("M", f"Un rectángulo tiene un largo que mide ${a // 2 + 2}$ cm más que el ancho, y su área es ${(a) * (a + a // 2 + 2)}$ cm$^2$. ¿Cuánto mide el ancho?",
             f"$x(x+{a // 2 + 2})={a * (a + a // 2 + 2)}$; la solución positiva es " + RO(f"$x={a}$") + " cm.", hab="Modelar")


# ================================================================== 2M-ALG-FCUAD
def fcuad01_e(r):
    a = -r.randint(1, 4)
    q = nom(r)
    return E("B", f"{q} dice que $f(x)={sg(a, 'x^2')}+5$ es cóncava hacia arriba porque «el $5$ es positivo».", f"Lo decide $a={a}<0$: " + RO("cóncava hacia abajo") + ".")


def fcuad03_e(r):
    p, s = r.randint(1, 5), r.randint(1, 5)
    q = nom(r)
    return E("M", f"{q} dice que $f(x)=(x-{p})(x+{s})$ corta al eje $X$ en $(-{p},0)$ y $({s},0)$.", f"Se iguala a cero: " + RO(f"$({p},0)$ y $(-{s},0)$") + ".")


def fcuad05_e(r):
    a, b = r.randint(1, 3), 2 * r.randint(1, 5)
    q = nom(r)
    return E("M", f"{q} calculó la abscisa del vértice de $f(x)={sg(a, 'x^2')}+{b}x+1$ como $x=\\dfrac{{{b}}}{{2\\cdot{a}}}$.", f"Es $x=-\\dfrac{{b}}{{2a}}=" + RO(rq(F(-b, 2 * a))) + "$.")


def fcuad07_c(r):
    v = r.randint(10, 30)
    return C("M", f"Una pelota se lanza hacia arriba y su altura es $h(t)=-5t^2+{2 * v}t$ metros. ¿Cuál es la altura máxima?",
             f"El máximo está en el vértice: $t=\\dfrac{{{2 * v}}}{{2\\cdot5}}={d(v / 5, 1)}$ s y $h\\left({d(v / 5, 1)}\\right)=" + RO(d(v * v / 5, 1)) + "$ m.", hab="Modelar")


def fcuad08_e(r):
    h, k = r.randint(-3, 3), r.randint(-5, 5)
    q = nom(r)
    return E("M", f"{q} dice que el recorrido de $f(x)=(x{'-' if h >= 0 else '+'}{abs(h)})^2{'+' if k >= 0 else ''}{k}$ es $\\mathbb{{R}}$.",
             f"Como $a>0$, el mínimo es ${k}$: recorrido " + RO(f"$[{k},+\\infty[$") + ".")


def fcuad10_e(r):
    h, k = r.randint(1, 5), r.randint(1, 5)
    q = nom(r)
    return E("M", f"{q} leyó el vértice de $f(x)=(x-{h})^2+{k}$ como $(-{h},{k})$.", f"En $(x-h)^2+k$ el vértice es " + RO(f"$({h},{k})$") + ".")


def fcuad11_d(r):
    P = r.choice([20, 40, 60])
    return D("A", f"Con ${P}$ m de malla se quiere cercar un corral rectangular. ¿Qué medidas dan la mayor área? Usa una función cuadrática.",
             f"$A(x)=x\\left({P // 2}-x\\right)$, máximo en $x={P // 4}$: " + RO(f"un cuadrado de ${P // 4}$ m") + f" (área ${(P // 4) ** 2}$ m$^2$).", hab="Modelar")


# ================================================================== 2M-ALG-INV
def inv01_e(r):
    a, b = r.randint(2, 5), r.randint(1, 9)
    q = nom(r)
    return E("M", f"{q} dice que la inversa de $f(x)={a}x+{b}$ es $f^{{-1}}(x)=\\dfrac{{1}}{{{a}x+{b}}}$.",
             f"$f^{{-1}}$ deshace $f$, no es el recíproco: " + RO(f"$f^{{-1}}(x)=\\dfrac{{x-{b}}}{{{a}}}$") + ".")


def inv03_e(r):
    q = nom(r)
    return E("M", f"{q} dice que el gráfico de $f^{{-1}}$ se obtiene reflejando el de $f$ respecto del eje $X$.", "Se refleja respecto de la " + RO("recta $y=x$") + ".")


def inv05_c(r):
    return C("M", "Para convertir grados Celsius a Fahrenheit se usa $F(C)=1{,}8C+32$. Encuentra la función inversa e interprétala.",
             RO("$C(F)=\\dfrac{F-32}{1{,}8}$") + ": convierte grados Fahrenheit en Celsius.", hab="Modelar")


def inv06_d(r):
    return D("A", "¿Por qué $f(x)=x^2$ no tiene inversa en todo $\\mathbb{R}$? ¿Cómo se puede restringir el dominio para que la tenga?",
             "Porque $f(2)=f(-2)$: no es inyectiva. " + RO("Restringiendo a $x\\ge0$") + " la inversa es $\\sqrt{x}$.")


# ================================================================== 2M-ALG-EXP
def exp01_e(r):
    p = r.choice([5, 8, 12])
    q = nom(r)
    return E("B", f"{q} dice que una disminución del ${p}\\%$ corresponde al factor de cambio ${d(p / 100, 2)}$.", f"Queda el ${100 - p}\\%$: " + RO(d(1 - p / 100, 2)) + ".")


def exp02_e(r):
    p, k = r.choice([10, 20]), r.randint(2, 4)
    q = nom(r)
    return E("M", f"Un precio sube un ${p}\\%$ durante ${k}$ años seguidos. {q} dice que en total sube un ${p * k}\\%$.",
             f"Factor ${d(1 + p / 100, 1)}^{k}\\approx{d((1 + p / 100) ** k, 3)}$: sube un " + RO(f"{d(((1 + p / 100) ** k - 1) * 100, 1)}\\%") + ".")


def exp04_c(r):
    c, i, t = r.randint(1, 9) * 100000, r.choice([3, 4, 5]), r.randint(2, 5)
    return C("M", f"Se invierten $\\${n(c)}$ a interés compuesto del ${i}\\%$ anual durante ${t}$ años. ¿Cuánto dinero hay al final?",
             f"${n(c)}\\cdot{d(1 + i / 100, 2)}^{t}\\approx" + RO(f"\\${n(round(c * (1 + i / 100) ** t))}") + "$")


def exp06_d(r):
    return D("A", "Una deuda de tarjeta de crédito crece un $3\\%$ mensual. ¿Crece más o menos que un $36\\%$ en un año? Justifica.",
             "$1{,}03^{12}\\approx1{,}426$: crece un $42{,}6\\%$, " + RO("más que un $36\\%$") + ".", hab="Resolver problemas")


# ================================================================== 2M-EST
def vad01_e(r):
    q = nom(r)
    return E("M", f"Al lanzar dos monedas y contar las caras, {q} dice que el recorrido de la variable es $\\{{CC,CS,SC,SS\\}}$.",
             "Esos son los resultados del experimento; la variable toma los valores " + RO("$\\{0,1,2\\}$") + ".")


def vad02_e(r):
    ps = [F(1, 5), F(3, 10), F(2, 5)]
    q = nom(r)
    return E("M", f"Una tabla de probabilidad tiene valores $\\dfrac{{1}}{{5}}$, $\\dfrac{{3}}{{10}}$ y $\\dfrac{{2}}{{5}}$. {q} dice que es una función de probabilidad válida.",
             f"Las probabilidades deben sumar $1$: suman ${rq(sum(ps))}$. " + RO("No es válida") + ".")


def vad04_c(r):
    pr, pz = r.choice([(50000, 100), (100000, 200), (20000, 50)])
    t = r.choice([1000, 2000])
    return C("M", f"Una rifa vende ${pz}$ números a $\\${n(t)}$ cada uno y entrega un premio de $\\${n(pr)}$. ¿Cuál es la ganancia esperada de quien compra un número?",
             f"$E=\\dfrac{{1}}{{{pz}}}\\cdot{n(pr)}-{n(t)}=" + RO(f"-\\${n(round(t - pr / pz))}") + "$ (en promedio se pierde dinero)." if pr / pz < t else None)


def vad05_e(r):
    k = r.choice([2, 3])
    q = nom(r)
    return E("A", f"Si a todos los valores de una variable se les multiplica por ${k}$, {q} dice que la varianza también se multiplica por ${k}$.", f"La varianza se multiplica por $k^2$: " + RO(f"por ${k * k}$") + ".")


def comb01_e(r):
    a = r.randint(5, 8)
    q = nom(r)
    return E("B", f"{q} calculó $\\dfrac{{{a}!}}{{{a - 1}!}}=\\dfrac{{{a}}}{{{a - 1}}}$.", f"$\\dfrac{{{a}!}}{{{a - 1}!}}=\\dfrac{{{a}\\cdot{a - 1}!}}{{{a - 1}!}}=" + RO(str(a)) + "$.")


def comb03_c(r):
    w = r.choice(["ARAUCANIA", "CHILLAN", "ANTOFAGASTA", "PARRAL", "COLLIPULLI"])
    from collections import Counter
    c = Counter(w)
    tot = math.factorial(len(w))
    for v in c.values():
        tot //= math.factorial(v)
    return C("M", f"¿Cuántas «palabras» distintas (con o sin sentido) se pueden formar con todas las letras de {w}?",
             f"${len(w)}!$ dividido por los factoriales de las letras repetidas: " + RO(n(tot)) + ".")


def comb05_e(r):
    m, k = r.randint(6, 10), r.randint(2, 3)
    q = nom(r)
    return E("M", f"Para elegir una comisión de ${k}$ personas entre ${m}$, {q} usó variaciones: ${n(math.perm(m, k))}$.",
             f"En una comisión no importa el orden: combinaciones $\\binom{{{m}}}{{{k}}}=" + RO(str(math.comb(m, k))) + "$.")


def comb06_d(r):
    m = r.randint(5, 8)
    return D("A", f"En un torneo de ${m}$ equipos todos juegan contra todos una vez. ¿Cuántos partidos hay? ¿Y si se juega ida y vuelta?",
             f"Una vez: $\\binom{{{m}}}{{2}}=" + RO(str(math.comb(m, 2))) + f"$; ida y vuelta: ${m}\\cdot{m - 1}=" + RO(str(m * (m - 1))) + "$.")


# ================================================================== 2M-GEO
def esf02_e(r):
    rr = r.randint(2, 9)
    q = nom(r)
    return E("M", f"{q} calculó el área de una esfera de radio ${rr}$ como $\\pi\\cdot{rr}^2$.", f"Es $4\\pi r^2=" + RO(f"{4 * rr * rr}\\pi") + "$.")


def esf03_e(r):
    rr = r.randint(2, 6)
    q = nom(r)
    return E("M", f"{q} calculó el volumen de una esfera de radio ${rr}$ como $\\dfrac{{4}}{{3}}\\pi\\cdot{rr}^2$.", f"El radio va al cubo: $\\dfrac{{4}}{{3}}\\pi\\cdot{rr ** 3}=" + RO(f"{rq(F(4 * rr ** 3, 3))}\\pi") + "$.")


def esf04_d(r):
    k = r.choice([2, 3])
    return D("A", f"Si el radio de una pelota se multiplica por ${k}$, ¿por cuánto se multiplican su área y su volumen?", f"Área por " + RO(f"${k * k}$") + " y volumen por " + RO(f"${k ** 3}$") + ".")


def trig02_e(r):
    a, b, c = r.choice([(3, 4, 5), (5, 12, 13), (8, 15, 17)])
    q = nom(r)
    return E("M", f"En un triángulo rectángulo de catetos ${a}$ (opuesto a $\\alpha$) y ${b}$, e hipotenusa ${c}$, {q} escribió $\\operatorname{{sen}}\\alpha=\\dfrac{{{b}}}{{{c}}}$.",
             f"El seno es opuesto sobre hipotenusa: " + RO(f"$\\operatorname{{sen}}\\alpha=\\dfrac{{{a}}}{{{c}}}$") + ".")


def trig03_e(r):
    q = nom(r)
    return E("M", f"{q} dice que $\\operatorname{{sen}}60^\\circ=\\dfrac{{1}}{{2}}$.", "$\\dfrac12$ es $\\operatorname{sen}30^\\circ$. " + RO("$\\operatorname{sen}60^\\circ=\\dfrac{\\sqrt3}{2}$") + ".")


def trig06_d(r):
    return D("A", "Demuestra con Pitágoras que $\\operatorname{sen}^2\\alpha+\\cos^2\\alpha=1$ en un triángulo rectángulo de catetos $a$, $b$ e hipotenusa $c$.",
             "$\\dfrac{a^2}{c^2}+\\dfrac{b^2}{c^2}=\\dfrac{a^2+b^2}{c^2}=\\dfrac{c^2}{c^2}=" + RO("1") + "$.")


def trig07_c(r):
    dist, ang = r.randint(20, 60), r.choice([30, 45, 60])
    t = {30: 1 / math.sqrt(3), 45: 1, 60: math.sqrt(3)}[ang]
    return C("M", f"Desde ${dist}$ m de la base de un edificio, se ve su punta con un ángulo de elevación de ${ang}^\\circ$. ¿Cuál es la altura del edificio?",
             f"$h={dist}\\cdot\\tan{ang}^\\circ" + ("=" if ang == 45 else "\\approx") + RO(d(dist * t, 2)) + "$ m.")


def vec02_e(r):
    a, b = r.choice([(3, 4), (6, 8), (5, 12)])
    q = nom(r)
    return E("B", f"{q} calculó el módulo de $\\vec v=({a},{b})$ como ${a}+{b}={a + b}$.", f"$|\\vec v|=\\sqrt{{{a}^2+{b}^2}}=" + RO(str(int(math.hypot(a, b)))) + "$.")


def vec04_e(r):
    a, b, c, e = [r.randint(-5, 5) for _ in range(4)]
    q = nom(r)
    return E("M", f"{q} calculó $({a},{b})-({c},{e})=({a + c},{b + e})$.", f"Se restan componente a componente: " + RO(f"$({a - c},{b - e})$") + "." if (c, e) != (0, 0) else None)


def vec06_e(r):
    a, b = r.choice([(3, 4), (6, 8), (5, 12)])
    m = int(math.hypot(a, b))
    q = nom(r)
    return E("A", f"{q} dice que el vector unitario de $({a},{b})$ es $(1,1)$.", f"Se divide por el módulo ${m}$: " + RO(f"$\\left({rq(F(a, m))},{rq(F(b, m))}\\right)$") + ".")


def vec08_c(r):
    a, b = r.randint(2, 8), r.randint(2, 8)
    return C("M", f"Un dron se mueve ${a}$ m al este y luego ${b}$ m al norte. Escribe su desplazamiento como vector y calcula a qué distancia quedó del punto de partida.",
             f"$\\vec d=({a},{b})$; distancia $\\sqrt{{{a * a + b * b}}}\\approx" + RO(d(math.hypot(a, b), 2)) + "$ m.")


PLANTILLAS = {
    "2M-NUM-REAL-01": [real01_e], "2M-NUM-REAL-03": [real03_e], "2M-NUM-REAL-04": [real04_d], "2M-NUM-REAL-05": [real05_e],
    "2M-NUM-REAL-09": [real09_e], "2M-NUM-REAL-11": [real11_d], "2M-NUM-REAL-12": [real12_c],
    "2M-NUM-RAIZ-02": [raiz02_e], "2M-NUM-RAIZ-03": [raiz03_e], "2M-NUM-RAIZ-05": [raiz05_e], "2M-NUM-RAIZ-07": [raiz07_e, raiz07_d],
    "2M-NUM-RAIZ-10": [raiz10_e], "2M-NUM-RAIZ-11": [raiz11_e], "2M-NUM-RAIZ-13": [raiz13_c],
    "2M-NUM-POT-02": [pot02_e], "2M-NUM-POT-03": [pot03_e], "2M-NUM-POT-04": [pot04_e], "2M-NUM-POT-07": [pot07_e],
    "2M-NUM-POT-09": [pot09_d], "2M-NUM-POT-10": [pot10_e],
    "2M-NUM-LOG-01": [log01_e], "2M-NUM-LOG-04": [log04_e], "2M-NUM-LOG-06": [log06_e], "2M-NUM-LOG-08": [log08_e],
    "2M-NUM-LOG-10": [log10_c], "2M-NUM-LOG-12": [log12_d],
    "2M-ALG-ECUAD-02": [ecuad02_e, ecuad02_d], "2M-ALG-ECUAD-03": [ecuad03_e, ecuad03_e2], "2M-ALG-ECUAD-04": [ecuad04_e],
    "2M-ALG-ECUAD-05": [ecuad05_e], "2M-ALG-ECUAD-06": [ecuad06_d], "2M-ALG-ECUAD-07": [ecuad07_e], "2M-ALG-ECUAD-08": [ecuad08_c],
    "2M-ALG-ECUAD-10": [ecuad10_c],
    "2M-ALG-FCUAD-01": [fcuad01_e], "2M-ALG-FCUAD-03": [fcuad03_e], "2M-ALG-FCUAD-05": [fcuad05_e], "2M-ALG-FCUAD-07": [fcuad07_c],
    "2M-ALG-FCUAD-08": [fcuad08_e], "2M-ALG-FCUAD-10": [fcuad10_e], "2M-ALG-FCUAD-11": [fcuad11_d],
    "2M-ALG-INV-01": [inv01_e], "2M-ALG-INV-03": [inv03_e], "2M-ALG-INV-05": [inv05_c], "2M-ALG-INV-06": [inv06_d],
    "2M-ALG-EXP-01": [exp01_e], "2M-ALG-EXP-02": [exp02_e], "2M-ALG-EXP-04": [exp04_c], "2M-ALG-EXP-06": [exp06_d],
    "2M-EST-VAD-01": [vad01_e], "2M-EST-VAD-02": [vad02_e], "2M-EST-VAD-04": [vad04_c], "2M-EST-VAD-05": [vad05_e],
    "2M-EST-COMB-01": [comb01_e], "2M-EST-COMB-03": [comb03_c], "2M-EST-COMB-05": [comb05_e], "2M-EST-COMB-06": [comb06_d],
    "2M-GEO-ESF-02": [esf02_e], "2M-GEO-ESF-03": [esf03_e], "2M-GEO-ESF-04": [esf04_d],
    "2M-GEO-TRIG-02": [trig02_e], "2M-GEO-TRIG-03": [trig03_e], "2M-GEO-TRIG-06": [trig06_d], "2M-GEO-TRIG-07": [trig07_c],
    "2M-GEO-VEC-02": [vec02_e], "2M-GEO-VEC-04": [vec04_e], "2M-GEO-VEC-06": [vec06_e], "2M-GEO-VEC-08": [vec08_c],
}
