"""errores_distractores.py · Etapa 5, segunda tanda: errores repetidos en los distractores (06-12-2026).

En ~880 preguntas de selección múltiple, dos o más distractores tienen anotado el mismo error («calcula mal»,
«confunde los puntos notables»...). La versión docente no dice entonces qué confusión revela cada uno. Este script
propone, solo para las etiquetas repetidas, una versión que nombra el error propio de cada distractor:

- reglas por familia (plantilla) cuando el error se puede calcular: divisibilidad, potencias de i, raíces, decimales,
  litros, tríos pitagóricos, ángulos notables, redondeo...;
- si la alternativa es texto, la confusión está en lo que elige: «confunde los puntos notables: elige «Ortocentro»»;
- si es un número, se compara con la respuesta correcta y con los datos (el doble, la mitad, el signo, el recíproco,
  la coma corrida, suma en vez de multiplicar...); si no se reconoce una relación, se nombra el valor al que llega.

El campo «errores» no forma parte de la huella. Las preguntas pendientes se corrigen directamente (--pendientes);
las aprobadas van como propuesta (grupos d6_<eje>) a la página «Correcciones propuestas» y se aplican con
aplicar_auditoria.py.

Uso: python3 herramientas/aprobacion/errores_distractores.py [--pendientes]"""
import collections
import json
import math
import os
import re
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from auditoria_fina import RAIZ, registros  # noqa: E402

EJE = {"NUM": "números", "ALG": "álgebra", "GEO": "geometría", "EST": "datos"}
PROBLEMA = ("Dos o más distractores tenían anotado el mismo error, así que la versión docente no decía qué confusión "
            "revela cada uno. Ahora cada etiqueta repetida nombra el error propio de su distractor. No cambia la "
            "pregunta ni las alternativas.")
norm = lambda s: re.sub(r"\s+", " ", (s or "").strip().lower().rstrip("."))


# ------------------------------------------------------------------ lectura de números en LaTeX
def valor(s):
    """Número de una alternativa sencilla ($-3$, $2{,}5$, $\\dfrac{3}{4}$, $1{.}200$ L...) o None."""
    t = re.sub(r"\\text\{[^}]*\}|\\,|\s|\$|\\%|°|\^\\circ|cm|m\^?2|L|u\^?2", "", s or "")
    t = t.replace("{.}", "").replace("{,}", ".").replace("\\left(", "").replace("\\right)", "")
    m = re.fullmatch(r"(-?)\\[dt]?frac\{(-?\d+)\}\{(\d+)\}", t)
    if m:
        v = Fraction(int(m.group(2)), int(m.group(3)))
        return -v if m.group(1) else v
    if re.fullmatch(r"-?\d+(\.\d+)?", t):
        return Fraction(t)
    return None


def radical(s):
    """Valor decimal de $a$, $a\\sqrt{b}$, $\\dfrac{a\\sqrt{b}}{c}$ (con unidades) o None."""
    t = re.sub(r"\\text\{[^}]*\}|\s|\$", "", s or "").replace("{,}", ".")
    m = re.fullmatch(r"\\[dt]?frac\{(\d*(?:\.\d+)?)\\sqrt\{(\d+)\}\}\{(\d+)\}", t)
    if m:
        return float(m.group(1) or 1) * math.sqrt(int(m.group(2))) / int(m.group(3))
    m = re.fullmatch(r"(\d*(?:\.\d+)?)\\sqrt\{(\d+)\}", t)
    if m:
        return float(m.group(1) or 1) * math.sqrt(int(m.group(2)))
    m = re.fullmatch(r"\d+(?:\.\d+)?", t)
    return float(t) if m else None


def puntos(enun):
    """Coordenadas de los puntos rotulados en la figura del enunciado (\\fill (x,y) ... {$A$})."""
    m = re.search(r"\[\[fig:([^\]]+)\]\]", enun)
    f = os.path.join(RAIZ, "figuras", f"{m.group(1)}.tex") if m else ""
    if not f or not os.path.exists(f):
        return {}
    t = open(f, encoding="utf-8").read()
    # Puntos rotulados: «\fill (x,y) circle ... {$A$}» o «\fill (x,y) circle; \node ... at (x,y) {$A$}».
    pts = {L: (Fraction(a), Fraction(b)) for a, b, L in
           re.findall(r"\((-?\d+(?:\.\d+)?),\s*(-?\d+(?:\.\d+)?)\)\s*circle[^{;]*\{\$([A-Z])\$\}", t)}
    pts.update({L: (Fraction(a), Fraction(b)) for a, b, L in
                re.findall(r"\\node\[[^\]]*\] at \((-?\d+(?:\.\d+)?),\s*(-?\d+(?:\.\d+)?)\) \{\$([A-Z])\$\}", t)})
    # Algunas figuras se dibujan a escala, con el origen desplazado: las coordenadas del dibujo no son las del plano.
    # Se convierten con los números marcados en los ejes (marcas «node[below] {$n$}» en X y «node[left] {$n$}» en Y).
    tx = [(Fraction(a), Fraction(n)) for a, n in re.findall(r"\\draw \((-?[\d.]+),[-\d.]+\) -- \([-\d.]+,[-\d.]+\) node\[below[^\]]*\] \{\$(-?\d+)\$\}", t)]
    ty = [(Fraction(b), Fraction(n)) for b, n in re.findall(r"\\draw \([-\d.]+,(-?[\d.]+)\) -- \([-\d.]+,[-\d.]+\) node\[left[^\]]*\] \{\$(-?\d+)\$\}", t)]
    def escala(m):
        if len(m) < 2:
            return lambda v: v
        (d0, v0), (d1, v1) = m[0], m[1]
        k = (v1 - v0) / (d1 - d0)
        return lambda v: v0 + (v - d0) * k
    fx, fy = escala(tx), escala(ty)
    return {L: (fx(a), fy(b)) for L, (a, b) in pts.items()}


def coord(x, y):
    """(x,y) en LaTeX; con decimales se separan con punto y coma para no confundir la coma decimal."""
    f = lambda v: fmt(v).replace(",", "{,}")
    sep = ";\\," if Fraction(x).denominator > 1 or Fraction(y).denominator > 1 else ","
    return f"({f(x)}{sep}{f(y)})"


def cuadrante(x, y):
    if x == 0 or y == 0:
        return "un eje, no en un cuadrante"
    return {(1, 1): "el primer cuadrante", (-1, 1): "el segundo cuadrante", (-1, -1): "el tercer cuadrante",
            (1, -1): "el cuarto cuadrante"}[(1 if x > 0 else -1, 1 if y > 0 else -1)]


def datos(enun):
    t = re.sub(r"\[\[fig:[^\]]*\]\]", "", enun).replace("{.}", "").replace("{,}", ".")
    out = []
    for m in re.finditer(r"\\[dt]?frac\{(\d+)\}\{(\d+)\}|(\d+(?:\.\d+)?)", t):
        out.append(Fraction(int(m.group(1)), int(m.group(2))) if m.group(1) else Fraction(m.group(3)))
    return out[:6]


def fmt(v):
    v = Fraction(v)
    if v.denominator == 1:
        return f"{v.numerator}"
    if v.denominator in (2, 4, 5, 8, 10, 20, 25, 50, 100, 1000):
        return f"{float(v):g}".replace(".", ",")
    return f"{v.numerator}/{v.denominator}"


def es_texto(alt):
    plano = re.sub(r"\$[^$]*\$", "", alt or "")
    return len(re.findall(r"[A-Za-zÁÉÍÓÚáéíóúñÑ]{3,}", plano)) >= 1 and not re.fullmatch(r"\s*\$[^$]*\$\s*(\\text\{[^}]*\})?\s*", alt or "")


# ------------------------------------------------------------------ relaciones numéricas genéricas
def relacion(x, c, ds, unidad=False):
    if x is None or c is None:
        return None
    if c != 0 and x == -c:
        return "cambia el signo del resultado"
    if c not in (0, 1, -1) and x != 0 and x == 1 / c:
        return "da el recíproco del resultado"
    if c != 0:
        for k, txt in ((2, "obtiene el doble"), (Fraction(1, 2), "obtiene la mitad"), (3, "obtiene el triple"),
                       (Fraction(1, 3), "obtiene la tercera parte")):
            if x == c * k:
                return txt
        for e in (1, 2, 3, -1, -2, -3):
            if x == c * Fraction(10) ** e:
                n = abs(e)
                return (f"le {'sobra' if e > 0 else 'falta'} un factor {10 ** n:,}".replace(",", ".")
                        + f" (corre la coma {n} lugar{'es' if n > 1 else ''} a la {'derecha' if e > 0 else 'izquierda'})")
    if unidad and x == c + 1:
        return "se pasa en una posición"
    if unidad and x == c - 1:
        return "se queda corto en una posición"
    if c > 0 and x == c * c and c != 1:
        return "eleva al cuadrado el resultado"
    pares = [(a, b) for i, a in enumerate(ds) for b in ds[i + 1:]]
    for a, b in pares:
        for v, txt in ((a + b, f"suma los datos ({fmt(a)} + {fmt(b)})"), (a * b, f"multiplica los datos ({fmt(a)} · {fmt(b)})"),
                       (abs(a - b), f"resta los datos ({fmt(max(a, b))} − {fmt(min(a, b))})")):
            if v == x and v != c:
                return txt
        if b and x == a / b and x != c:
            return f"divide los datos ({fmt(a)} : {fmt(b)})"
    return None


# ------------------------------------------------------------------ reglas por familia
def regla(r, L, alt, c_alt):
    p, e = r.get("plantilla") or "", r["enunciado"]
    x = valor(alt)
    if p == "dv_criterio":
        m = re.search(r"\$(\d*)\\square(\d*)\$ sea divisible por \$(\d+)\$", e)
        if m and x is not None:
            num = int(m.group(1) + str(int(x)) + m.group(2))
            d = int(m.group(3))
            if d in (3, 9):
                s = sum(map(int, str(num)))
                return f"con {int(x)} la suma de cifras es {s}, que no es múltiplo de {d}"
            if d in (2, 5, 10):
                return f"con {int(x)} el número {num} termina en {num % 10}: no cumple el criterio del {d}"
            if d == 4:
                return f"con {int(x)} las dos últimas cifras ({num % 100:02d}) no forman un múltiplo de 4"
            if d == 6:
                return f"con {int(x)}, {num} no es a la vez par y múltiplo de 3"
            return f"con {int(x)}, {num} no es divisible por {d}"
    if p == "co_potencia":
        m = re.search(r"i\^\{?(\d+)\}?", e)
        res = {"1": 0, "i": 1, "-1": 2, "-i": 3}.get(re.sub(r"[$\s]", "", alt))
        if m and res is not None:
            n = int(m.group(1))
            return f"usa resto {res} (el resto de {n} : 4 es {n % 4})"
    if p == "rz_exacta" and x is not None:
        m = re.search(r"\\sqrt\{(\d+)\}", e)
        if m:
            n = int(m.group(1))
            if x * 2 == n:
                return "divide por 2 en vez de sacar la raíz"
            return f"prueba con {fmt(x)}, pero ${fmt(x)}^2={fmt(x * x)}\\neq{n}$"
    if p == "pi_trio":
        ns = [int(v) for v in re.findall(r"\d+", alt)]
        if len(ns) == 3:
            a, b, c = sorted(ns)
            return f"para {a}, {b}, {c}: $a^2+b^2={a * a + b * b}$ y $c^2={c * c}$ no coinciden"
    if p == "tg_notable":
        tabla = {"\\dfrac{1}{2}": "el seno de 30° o el coseno de 60°", "\\dfrac{\\sqrt{2}}{2}": "el seno o coseno de 45°",
                 "\\dfrac{\\sqrt{3}}{2}": "el seno de 60° o el coseno de 30°", "\\dfrac{\\sqrt{3}}{3}": "la tangente de 30°",
                 "\\sqrt{3}": "la tangente de 60°", "1": "la tangente de 45°", "0": "el valor en 0°"}
        k = re.sub(r"[$\s]", "", alt)
        if k in tabla:
            return f"da {tabla[k]}"
    if p in ("tg_rampa", "tg_elevacion"):
        v = radical(alt)
        m = re.search(r"\$(\d+)\$ m de largo forma un ángulo de \$(\d+)\^\\circ\$", e) if p == "tg_rampa" else \
            re.search(r"\$?d=(\d+)\$? m.*?\\theta=(\d+)\^\\circ", e)
        if m and v is not None:
            n, a = int(m.group(1)), math.radians(int(m.group(2)))
            opciones = ([(n * math.sin(a), "es la respuesta"), (n * math.cos(a), "usa el coseno en vez del seno"),
                         (n, "toma el largo de la rampa como altura"), (n * math.tan(a), "usa la tangente en vez del seno"),
                         (n / 2, "usa siempre la mitad del largo, como si el ángulo fuera de 30°")] if p == "tg_rampa" else
                        [(n * math.tan(a), "es la respuesta"), (n / math.tan(a), "divide por la tangente en vez de multiplicar"),
                         (n * math.sin(a), "usa el seno en vez de la tangente"), (n * math.cos(a), "usa el coseno en vez de la tangente"),
                         (n, "toma la distancia como altura"), (2 * n, "duplica la distancia"),
                         (n / math.cos(a), "calcula la visual (hipotenusa) en vez de la altura")])
            for val, txt in opciones:
                if abs(val - v) < 1e-6 and txt != "es la respuesta":
                    return txt
    if p == "tg_razon":
        fn = re.search(r"\\(sin|sen|cos|tan)\s*\\?alpha", e)
        fr = lambda a: re.fullmatch(r"\$\\dfrac\{(\d+)\}\{(\d+)\}\$", (a or "").strip())
        mc, mx = fr(c_alt), fr(alt)
        lados = sorted({int(v) for a in r["alternativas"] if fr(a) for v in fr(a).groups()})
        if fn and mc and mx and len(lados) == 3:
            h = lados[2]
            f = {"sen": "sin"}.get(fn.group(1), fn.group(1))
            n_c, d_c = int(mc.group(1)), int(mc.group(2))
            op = n_c if f in ("sin", "tan") else (d_c if f == "tan" else [x for x in lados[:2] if x != n_c][0])
            if f == "cos":
                op = [x for x in lados[:2] if x != n_c][0]
            ad = [x for x in lados[:2] if x != op][0]
            nombre = {(op, h): "el seno (opuesto sobre hipotenusa)", (ad, h): "el coseno (adyacente sobre hipotenusa)",
                      (op, ad): "la tangente (opuesto sobre adyacente)", (ad, op): "adyacente sobre opuesto (invierte la tangente)",
                      (h, op): "hipotenusa sobre opuesto (invierte el seno)", (h, ad): "hipotenusa sobre adyacente (invierte el coseno)"}
            t = nombre.get((int(mx.group(1)), int(mx.group(2))))
            if t:
                return f"calcula {t}"
    if p == "tg_angulo" or "cateto opuesto al ángulo agudo" in e:
        m = re.search(r"opuesto al ángulo agudo \$\\theta\$ mide \$([^$]+)\$ y el adyacente mide \$([^$]+)\$", e)
        g = re.search(r"\$(\d+)\^\\circ\$", alt)
        if m and g:
            op, ad, ang = radical(f"${m.group(1)}$"), radical(f"${m.group(2)}$"), int(g.group(1))
            if ang == 90:
                return "cree que el ángulo es recto"
            if op and ad and abs(math.tan(math.radians(ang)) - ad / op) < 1e-6:
                return "invierte el cociente: calcula adyacente sobre opuesto"
            tv = {30: r"\dfrac{\sqrt{3}}{3}", 45: "1", 60: r"\sqrt{3}"}
            q = op / ad if op and ad else None
            qt = min(tv, key=lambda k: abs(math.tan(math.radians(k)) - q)) if q else None
            if ang in tv and qt:
                return f"usa $\\tan {ang}^\\circ={tv[ang]}$, pero opuesto sobre adyacente da ${tv[qt]}$"
    if "cuadrante" in e and re.fullmatch(r"\$[A-Z]\$", alt.strip()):
        pts = puntos(e)
        P = pts.get(alt.strip().strip("$"))
        if P:
            return f"marca ${alt.strip().strip('$')}{coord(*P)}$, que está en {cuadrante(*P)}"
    if "vértices consecutivos del paralelogramo" in e:
        pts, q = puntos(e), re.fullmatch(r"\$\((-?\d+),(-?\d+)\)\$", alt.strip())
        if q and all(k in pts for k in "ABC"):
            (ax, ay), (bx, by), (cx, cy) = pts["A"], pts["B"], pts["C"]
            x, y = int(q.group(1)), int(q.group(2))
            for (vx, vy), txt in (((ax + bx - cx, ay + by - cy), "calcula $A+B-C$: toma $C$ como el vértice opuesto a $D$"),
                                  ((bx + cx - ax, by + cy - ay), "calcula $B+C-A$: toma $A$ como el vértice opuesto a $D$"),
                                  ((ax + cx - bx, ay + cy - by)[::-1], "invierte las coordenadas del resultado")):
                if (x, y) == (vx, vy):
                    return txt
    if p == "re_redondeo" or "aproximación por redondeo de $\\sqrt" in e:
        m = re.search(r"\\sqrt\{(\d+)\}", e)
        if m and x is not None:
            v = math.sqrt(int(m.group(1)))
            dec = len(str(float(x)).split(".")[1]) if "." in str(float(x)) else 0
            trunc = math.floor(v * 10 ** dec) / 10 ** dec
            pide = {"décima": 1, "centésima": 2, "milésima": 3}
            obj = next((n for w, n in pide.items() if f"a la {w}" in e), None)
            if obj and dec < obj and abs(float(x) - round(v, dec)) < 1e-9:
                return "=redondea a la " + {1: "décima", 2: "centésima"}.get(dec, "unidad") + " en vez de a la " + \
                    {1: "décima", 2: "centésima", 3: "milésima"}[obj]
            if abs(float(x) - trunc) < 1e-9 and abs(float(x) - round(v, dec)) > 1e-9:
                return f"trunca en vez de redondear ($\\sqrt{{{m.group(1)}}}\\approx{f'{v:.4f}'.replace('.', '{,}')}$)"
            return f"toma {fmt(x)}, pero $\\sqrt{{{m.group(1)}}}\\approx{f'{v:.4f}'.replace('.', '{,}')}$"
    if p == "in_intervalo" or "recta numérica" in e and re.search(r"[<>]|\\[lg]eq", alt):
        sim = lambda a: (">" in a or "geq" in a or "ge " in a, "eq" in a)
        sa, sc = sim(alt), sim(c_alt)
        if sa[0] != sc[0] and sa[1] != sc[1]:
            return "=invierte el sentido de la flecha y confunde el círculo abierto con el cerrado"
        if sa[0] != sc[0]:
            return "=invierte el sentido de la flecha"
        if sa[1] != sc[1]:
            return "=confunde el círculo abierto con el cerrado" + (" (incluye el extremo)" if sa[1] else " (excluye el extremo)")
    if p == "r1_densidad" or re.search(r"está entre \$", e):
        lim = [valor(f"${t}$") for t in re.findall(r"\$([^$]+)\$", e)[:2]]
        if x is not None and all(l is not None for l in lim):
            lo, hi = sorted(lim)
            fx = lambda v: f"${v.numerator}$" if v.denominator == 1 else f"$\\dfrac{{{v.numerator}}}{{{v.denominator}}}$"
            if x > hi:
                return f"{fx(x)} es mayor que {fx(hi)}: queda fuera del intervalo"
            if x < lo:
                return f"{fx(x)} es menor que {fx(lo)}: queda fuera del intervalo"
    if p == "nm_regla" or "68-95-99" in e:
        pct = {68: "usa el tramo de una desviación (68 %)", 95: "usa el tramo de dos desviaciones (95 %)",
               Fraction("99.7"): "usa el tramo de tres desviaciones (99,7 %)", 34: "toma solo un lado de una desviación (34 %)",
               Fraction("47.5"): "toma solo un lado de dos desviaciones (47,5 %)", Fraction("49.85"): "toma solo un lado de tres desviaciones (49,85 %)",
               Fraction("13.5"): "toma la franja entre una y dos desviaciones (13,5 %)", 16: "toma una sola cola fuera de una desviación (16 %)",
               Fraction("2.5"): "toma una sola cola fuera de dos desviaciones (2,5 %)", 32: "toma las dos colas fuera de una desviación (32 %)",
               5: "toma las dos colas fuera de dos desviaciones (5 %)", Fraction("81.5"): "suma tramos que no corresponden (81,5 %)",
               Fraction("84"): "suma la mitad y un tramo de una desviación (84 %)", Fraction("97.5"): "suma la mitad y un tramo de dos desviaciones (97,5 %)",
               50: "toma la mitad de la curva (50 %)"}
        if x is not None and x in pct:
            return pct[x]
    if p == "re_conjunto":
        return f"no identifica si el número es racional o irracional: elige {alt}"
    if p == "fr_decimal" and x is not None and valor(c_alt) is not None:
        return relacion(x, valor(c_alt), []) or None
    return None



# Escritos a mano tras revisar cada pregunta (las de cálculo largo con distractores cercanos al resultado, sin una
# confusión reconocible, quedan con su etiqueta: «calcula mal» es ahí lo correcto).
MANUAL = {
    "1M-ALG-RECTA-SM202": {"C": "resta mal las coordenadas: usa diferencias $\\frac15$ y $\\frac15$", "D": "resta mal las coordenadas: usa diferencias $\\frac15$ y $\\frac25$"},
    "1M-ALG-RECTA-SM206": {"A": "usa $4$ en vez de $8$ en el numerador", "D": "divide $8$ por $2$ en vez de por $-4$"},
    "1M-ALG-RECTA-SM204": {"B": "intercambia los coeficientes de $x$ e $y$", "C": "pone la pendiente como coeficiente de $y$"},
    "1M-ALG-FACT-SM16": {"B": "lo factoriza como cuadrado de una resta", "C": "lo factoriza como cuadrado de una suma"},
    "1M-ALG-FACT-SM19": {"A": "los números multiplican $12$, pero suman $8$ y no $7$", "B": "los números multiplican $12$, pero suman $13$ y no $7$"},
    "1M-ALG-FACT-SM21": {"C": "los números multiplican $30$, pero suman $-13$ y no $-11$", "D": "los números multiplican $30$, pero suman $-17$ y no $-11$"},
    "1M-ALG-SIST-SM215": {"A": "cambia el signo de $y$ en las dos ecuaciones", "C": "cambia el signo del término independiente en la primera y el de $y$ en la segunda"},
    "2M-ALG-EXP-SM20": {"A": "lee el factor $0{,}75$ como un aumento del $75\\%$", "B": "lee el factor $0{,}75$ como una disminución del $75\\%$"},
    "2M-ALG-ECUAD-SM214": {"C": "sus valores suman $5$ y multiplican $4$; deben sumar $4$ y multiplicar $-5$", "D": "toma $-4$, el coeficiente de $x$, como solución"},
    "2M-ALG-ECUAD-SM221": {"C": "sus valores suman $10$ y multiplican $16$; deben sumar $2$ y multiplicar $-15$", "D": "sus valores suman $-9$ y multiplican $14$; deben sumar $2$ y multiplicar $-15$"},
    "2M-ALG-INV-SM19": {"B": "usa la inversa de la suma (resta $5$)", "D": "cambia la multiplicación por una suma"},
    "3M-ALG-FEXP-SM202": {"C": "usa $2^{2}$ en vez de $2^{3}$ y suma $3$ en vez de restarlo", "D": "no calcula bien $5\\cdot2^{3}-3$: llega a $29$"},
    "3M-ALG-FEXP-SM222": {"A": "da una asíntota vertical (el eje $Y$)", "D": "da una asíntota vertical ($x=1$)"},
    "3M-ALG-FEXP-SM51": {"C": "lee el corte una unidad a la derecha", "D": "lee el corte una unidad a la izquierda"},
    "3M-ALG-FEXP-SM67": {"C": "lee el corte una unidad a la derecha", "D": "lee el corte una unidad a la izquierda"},
    "3M-ALG-FEXP-SM32": {"A": "lee el factor $0{,}9$ como un aumento del $90\\%$", "B": "lee el factor $0{,}9$ como una disminución del $90\\%$"},
    "3M-ALG-LOG-SM219": {"A": "cree que el recorrido tiene máximo $7$", "D": "cree que el recorrido tiene mínimo $7$"},
    "3M-ALG-LOG-SM232": {"A": "resuelve $2^t=4$ en vez de $2^t=8$", "B": "divide $8$ por $2$ en vez de buscar el exponente"},
    "4M-ALG-POT-SM19": {"B": "confunde la simetría con el crecimiento", "D": "la confunde con una función constante"},
    "8B-ALG-ECU-SM38": {"C": "elige una ecuación con solución $x=3$ (el opuesto)", "D": "elige una ecuación con solución $x=9$"},
    "8B-ALG-ECU-SM97": {"A": "multiplica en vez de dividir", "B": "resta en vez de dividir", "D": "invierte el cociente"},
    "8B-ALG-ECU-SM98": {"A": "olvida dividir por $2$", "B": "divide solo $P$ por $2$", "C": "multiplica $P$ por $2$ en vez de dividir"},
    "8B-ALG-ECU-SM99": {"A": "multiplica en vez de dividir", "C": "invierte el cociente", "D": "resta en vez de dividir"},
    "8B-ALG-ECU-SM100": {"B": "resta $32$ después de multiplicar por $\\frac59$", "C": "no invierte la fracción $\\frac95$", "D": "olvida el factor $\\frac95$"},
    "8B-ALG-AFIN-SM222": {"A": "toma el coeficiente de posición como extremo inferior", "C": "toma el coeficiente de posición como extremo superior", "D": "toma la pendiente como extremo"},
    "8B-ALG-AFIN-SM213": {"B": "lee pendiente $3$ en vez de $2$", "D": "lee la pendiente con el signo y el valor equivocados"},
    "8B-ALG-FUN-SM17": {"C": "cree que debe pasar por el origen", "D": "cree que debe ser una recta"},
    "7B-GEO-CART-SM37": {"A": "sigue hacia arriba desde $(4,4)$", "B": "sigue hacia la derecha desde $(4,4)$"},
    "7B-GEO-CIRC-SM24": {"B": "cree que forma $45^\\circ$", "C": "cree que la tangente sigue la dirección del radio"},
    "7B-GEO-TRI-SM18": {"A": "asocia $\\beta$ al vértice $A$", "B": "asocia $\\beta$ al vértice $C$"},
    "8B-GEO-ISO-SM215": {"A": "repite el lado de $3$ en vez de $\\sqrt{13}$", "D": "repite el lado de $3$ en vez de $\\sqrt{10}$"},
    "8B-GEO-PRIS-SM40": {"C": "le sobra un factor $100$ al convertir a m$^3$", "D": "le falta un factor $10$ al convertir a m$^3$"},
    "1M-NUM-POT-SM43": {"B": "corre la coma un lugar a la derecha", "D": "corre la coma un lugar a la izquierda"},
    "2M-NUM-REAL-SM72": {"B": "cree que $\\frac{22}{7}$ es irracional (lo confunde con $\\pi$)", "C": "no ve que $\\sqrt{0{,}25}=0{,}5$", "D": "no ve que $\\sqrt{9}=3$"},
    "2M-NUM-REAL-SM105": {"A": "ordena de mayor a menor", "B": "cree que $\\sqrt{6}$ es menor que $\\frac{10}{7}$", "D": "cree que $\\sqrt{6}$ es mayor que $2{,}8$"},
    "7B-NUM-DIV-SM70": {"A": "no ve que $57=3\\cdot19$", "B": "no ve que $33=3\\cdot11$", "D": "no ve que $63=7\\cdot9$"},
    "7B-EST-TABL-SM224": {"A": "cuenta $6$ veces el $2$ (hay $7$)", "B": "cuenta $8$ veces el $2$ (hay $7$)", "C": "cuenta $5$ veces el $2$ (hay $7$)"},
    "2M-EST-COMB-SM220": {"A": "calcula $13\\cdot12$", "B": "calcula $11\\cdot10$"},
    "3M-EST-DISP-SM232": {"A": "resta $4$ en vez de sacar la raíz", "B": "aproxima la raíz a $3$", "C": "llega a $2{,}75$, pero $\\sqrt{6{,}25}=2{,}5$"},
    "3M-EST-DISP-SM233": {"B": "suma $1$ en vez de elevar al cuadrado", "D": "redondea a $2$ antes de elevar al cuadrado"},
    "1M-ALG-FACT-SM22": {"C": "cambia los signos: el término central queda $+2x^2$"},
    "7B-GEO-AREA-SM33": {"B": "cree que el área aumenta al inclinar los lados", "C": "cree que el área se duplica al inclinar los lados"},
    "1M-GEO-HOM-SM48": {"B": "cree que forman un triángulo", "D": "cree que son perpendiculares"},
    "1M-GEO-SEM-SM44": {"C": "cree que los triángulos son isósceles", "D": "cree que los triángulos son equiláteros"},
    "1M-EST-DOS-SM10": None, "1M-EST-DOS-SM12": None, "1M-EST-DOS-SM26": None, "1M-EST-DOS-SM24": None, "1M-EST-DOS-SM41": None,
}
# Alternativas repetidas: C y D eran la misma expresión en otro orden. Se cambia D por un distractor nuevo.
ALTERNATIVA = {"1M-ALG-FACT-SM22": ("D", "$(x^2-3)(x^2-5)$", "cambia el signo del término constante")}

# Etiquetas vagas: valen para cualquier respuesta equivocada. Si una etiqueta específica se repite («tiene una sola
# solución», «aplica solo una reflexión») suele ser correcta para ambos distractores y no se toca.
VAGA = re.compile(r"^(confunde|calcula mal|error|aproxima mal|no compara|no aplica|lee mal|se equivoca|usa una razón|"
                  r"usa otro tramo|transforma mal|corre mal|no identifica|no busca|no analiza|no distingue|elige una técnica|"
                  r"despeja mal|no comprueba|no reconoce|compara solo|traslada desde|cuenta mal|interpreta mal|"
                  r"compara mal)", re.I)


def nueva_etiqueta(r, L, base):
    """Etiqueta con el detalle propio del distractor, o None si no hay un detalle que aporte."""
    alts = r["alternativas"]
    alt = alts["ABCD".index(L)]
    c_alt = alts["ABCD".index(r["clave"])] if r.get("clave") in list("ABCD") else ""
    det = regla(r, L, alt, c_alt)
    numerico = re.fullmatch(r"\s*\$[^$]*\$\s*[A-Za-záéíóúñ$^0-9 ]{0,12}", alt or "") is not None
    if not det and VAGA.search(base.strip()):
        if numerico:
            if "circ" not in alt:  # en ángulos, «el doble» o «la mitad» no describen un error de cálculo
                quita = lambda a: re.sub(r"(\$[^$]*\$)\s*[A-Za-záéíóúñ ]+$", r"\1", (a or "").strip())
                det = relacion(valor(quita(alt)), valor(quita(c_alt)),
                               datos(r["enunciado"]), unidad=bool(re.search(r"cuenta|posición", base)))
        elif len(alt) <= 70:
            det = f"elige «{alt.rstrip('.').strip()}»"
    if det and det.startswith("="):
        return det[1:]
    return f"{base.rstrip('.')}: {det}" if det else None


def principal():
    props, pend, sin_cambio, parciales = [], 0, [], []
    por_archivo = collections.defaultdict(dict)
    for arch, r in registros():
        if r.get("tipo") != "seleccion_multiple" or not r.get("alternativas"):
            continue
        err = r.get("errores") or {}
        cuenta = collections.Counter(norm(v) for v in err.values() if v)
        rep = {k for k, n in cuenta.items() if n > 1}
        if not rep or "describe el error de otra alternativa" in rep:
            continue
        man = MANUAL.get(r["id"]) or {}
        nuevo = {L: (man[L] if L in man else (nueva_etiqueta(r, L, v) or v) if norm(v) in rep else v) for L, v in err.items()}
        cambios = {"errores": [err, nuevo]}
        if r["id"] in ALTERNATIVA:
            L, alt, et = ALTERNATIVA[r["id"]]
            i = "ABCD".index(L)
            cambios["alternativas"] = [r["alternativas"], r["alternativas"][:i] + [alt] + r["alternativas"][i + 1:]]
            nuevo[L] = et
            cambios["errores"] = [err, nuevo]
        if nuevo == err:
            sin_cambio.append(r)
            continue
        if len({norm(v) for v in nuevo.values()}) < len(nuevo):
            parciales.append(r["id"])
        if r["revision"]["estado"] == "aprobado":
            eje = r["id"].split("-")[1]
            prob = PROBLEMA + (" Además, las alternativas C y D eran la misma expresión en otro orden: se cambia D por "
                               "un distractor distinto." if r["id"] in ALTERNATIVA else "")
            props.append(dict(grupo=f"d6_{eje.lower()}", k=r["id"], archivo=arch, accion="corregir", problema=prob,
                              enunciado=r["enunciado"], alternativas=r["alternativas"], clave=r.get("clave"),
                              cambios=cambios))
        elif "--pendientes" in sys.argv:
            por_archivo[arch][r["id"]] = nuevo
            pend += 1
    for arch, cambios in por_archivo.items():
        f = os.path.join(RAIZ, arch)
        d = json.load(open(f, encoding="utf-8"))
        for x in d["items"]:
            if x["id"] in cambios:
                x["errores"] = cambios[x["id"]]
        with open(f, "w", encoding="utf-8") as fh:
            json.dump(d, fh, ensure_ascii=False, indent=1)
            fh.write("\n")
    vagas = [r for r in sin_cambio if any(VAGA.search(v.strip()) for v in (r.get("errores") or {}).values())]
    print(f"sin cambio: {len(sin_cambio)} (etiqueta específica compartida: {len(sin_cambio) - len(vagas)}; "
          f"vaga sin detalle automático: {len(vagas)}); con alguna etiqueta aún repetida: {len(parciales)}")
    json.dump([{"id": r["id"], "enunciado": r["enunciado"], "alternativas": r["alternativas"], "clave": r.get("clave"),
                "errores": r.get("errores")} for r in vagas],
              open(os.path.join(RAIZ, "salida", "revision", "errores_a_mano.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    if "--pendientes" in sys.argv:
        print(f"errores corregidos directamente en {pend} preguntas pendientes")
    dest = os.path.join(RAIZ, "salida", "revision", "auditoria.json")
    previas = []
    if os.path.exists(dest):  # se conservan las propuestas d5 que quedaron sin decidir
        previas = [p for p in json.load(open(dest, encoding="utf-8")) if p["grupo"].startswith("d5_")]
    json.dump(previas + props, open(dest, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(props)} propuestas nuevas → {os.path.relpath(dest, RAIZ)}")
    print("  " + ", ".join(f"{g}: {n}" for g, n in sorted(collections.Counter(p["grupo"] for p in props).items())))


if __name__ == "__main__":
    principal()
