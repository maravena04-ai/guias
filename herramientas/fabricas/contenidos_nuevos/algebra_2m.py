"""Álgebra y funciones 2.º medio · Función inversa (OA 5) y Cambio porcentual constante (OA 6).

Borrador para revisión docente: escribe teoria.json, ejercicios.json e items.json de cada contenido.
Los resultados numéricos se calculan aquí (Fraction), así enunciado y solución no se separan.
Todo queda con verificado: false hasta que el docente lo revise.
Uso (desde la raíz):  python3 herramientas/fabricas/contenidos_nuevos/algebra_2m.py"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import json
import os
import sys
from fractions import Fraction as Q

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mp import num, fr  # noqa: E402

RAIZ = os.path.abspath(__file__).split(os.sep + "herramientas" + os.sep)[0]


# ------------------------------------------------------------------ formato
def n(x, d=2):
    """Número (int, Fraction o float) -> LaTeX con coma decimal y miles con {.}; hasta d decimales."""
    x = Q(x)
    if x.denominator == 1:
        return num(x.numerator)
    v = round(float(x), d)
    s = f"{abs(v):,.{d}f}".rstrip("0").rstrip(".")
    ent, _, de = s.partition(".")
    ent = ent.replace(",", "{.}")
    return ("-" if v < 0 else "") + ent + ("{,}" + de if de else "")


def pesos(x):
    return "\\$" + num(round(Q(x)))


def af(a, b, v="x"):
    """ax+b en LaTeX (a, b Fraction)."""
    a, b = Q(a), Q(b)
    if a == 0:
        t = ""
    elif a == 1:
        t = v
    elif a == -1:
        t = "-" + v
    else:
        t = fr(a) + v
    if b == 0:
        return t or "0"
    if not t:
        return fr(b)
    return t + ("+" if b > 0 else "-") + fr(abs(b))


def inv_af(a, b):
    """Inversa de ax+b escrita como fracción cuando a es entero."""
    a, b = Q(a), Q(b)
    if a.denominator != 1 or abs(a) == 1:
        return af(1 / a, -b / a)
    if a < 0:
        d = num(int(-a))
        if b > 0:
            return f"\\dfrac{{{fr(b)}-x}}{{{d}}}"
        return f"-\\dfrac{{{af(1, -b)}}}{{{d}}}"
    numr = af(1, -b)
    if b == 0 and numr == "x":
        return f"\\dfrac{{x}}{{{num(int(a))}}}"
    return f"\\dfrac{{{numr}}}{{{num(int(a))}}}"


def porc(r):
    return n(Q(r) * 100) + "\\%"


# ------------------------------------------------------------------ habilidad
# Criterio tomado de la guía de logaritmos del docente (borrador hasta que él la revise):
#   Resolver problemas: calcular valores, despejar, resolver ecuaciones o determinar la inversa.
#   Representar: pasar de una representación a otra (máquina, pares, tabla, gráfico, fórmula) o leer
#                dominio, recorrido y parámetros.
#   Argumentar: decidir y justificar (¿es...?, ¿por qué?, ¿corresponde...?, errores típicos).
#   Modelar: situaciones en contexto y construcción de un modelo (factor de cambio, fórmula f(t)=C·a^t).
HAB_SECCION = {
    ("2M-ALG-INV-01", "practica"): "Resolver problemas", ("2M-ALG-INV-01", "representacion"): "Representar",
    ("2M-ALG-INV-02", "practica"): "Representar", ("2M-ALG-INV-03", "representacion"): "Representar",
    ("2M-ALG-INV-04", "practica"): "Resolver problemas", ("2M-ALG-INV-05", "practica"): "Argumentar",
    ("2M-ALG-INV-05", "numero_que_falta"): "Resolver problemas", ("2M-ALG-INV-06", "practica"): "Resolver problemas",
    ("2M-ALG-INV-07", "problema_rutinario"): "Modelar", ("2M-ALG-INV-08", "practica"): "Resolver problemas",
    ("2M-ALG-EXP-01", "practica"): "Modelar", ("2M-ALG-EXP-01", "problema_rutinario"): "Modelar",
    ("2M-ALG-EXP-02", "practica"): "Resolver problemas", ("2M-ALG-EXP-02", "representacion"): "Representar",
    ("2M-ALG-EXP-03", "practica"): "Resolver problemas", ("2M-ALG-EXP-04", "practica"): "Modelar",
    ("2M-ALG-EXP-05", "practica"): "Representar", ("2M-ALG-EXP-06", "problema_rutinario"): "Modelar",
}
HAB_ITEM = {  # selección múltiple, una por una
    "2M-ALG-INV-SM01": "Representar", "2M-ALG-INV-SM02": "Resolver problemas", "2M-ALG-INV-SM03": "Representar",
    "2M-ALG-INV-SM04": "Representar", "2M-ALG-INV-SM05": "Resolver problemas", "2M-ALG-INV-SM06": "Representar",
    "2M-ALG-INV-SM07": "Representar", "2M-ALG-INV-SM08": "Resolver problemas", "2M-ALG-INV-SM09": "Resolver problemas",
    "2M-ALG-INV-SM10": "Resolver problemas", "2M-ALG-INV-SM11": "Resolver problemas", "2M-ALG-INV-SM12": "Resolver problemas",
    "2M-ALG-INV-SM13": "Resolver problemas", "2M-ALG-INV-SM14": "Resolver problemas", "2M-ALG-INV-SM15": "Resolver problemas",
    "2M-ALG-INV-SM16": "Representar", "2M-ALG-INV-SM17": "Modelar", "2M-ALG-INV-SM18": "Modelar",
    "2M-ALG-EXP-SM01": "Modelar", "2M-ALG-EXP-SM02": "Representar", "2M-ALG-EXP-SM03": "Argumentar",
    "2M-ALG-EXP-SM04": "Resolver problemas", "2M-ALG-EXP-SM05": "Modelar", "2M-ALG-EXP-SM06": "Resolver problemas",
    "2M-ALG-EXP-SM07": "Resolver problemas", "2M-ALG-EXP-SM08": "Representar", "2M-ALG-EXP-SM09": "Resolver problemas",
    "2M-ALG-EXP-SM10": "Modelar", "2M-ALG-EXP-SM11": "Modelar", "2M-ALG-EXP-SM12": "Modelar",
    "2M-ALG-EXP-SM13": "Representar", "2M-ALG-EXP-SM14": "Representar", "2M-ALG-EXP-SM15": "Modelar",
    "2M-ALG-EXP-SM16": "Modelar", "2M-ALG-EXP-SM17": "Modelar",
}
ARGUMENTAR = ("explica", "justifica", "por qué", "¿es ", "¿son ", "¿corresponde", "¿la tabla")
MODELAR = ("escribe la función", "función modela", "modelo")


def habilidad_ejercicio(e):
    t = e["enunciado"].lower()
    if any(p in t for p in ARGUMENTAR):
        return "Argumentar"
    if any(p in t for p in MODELAR):
        return "Modelar"
    if (e["subtema"], e["actividad"]) in HAB_SECCION:
        return HAB_SECCION[(e["subtema"], e["actividad"])]
    return {"representacion": "Representar", "problema_rutinario": "Modelar", "problema_no_rutinario": "Modelar",
            "detecta_el_error": "Argumentar", "desafio": "Argumentar"}.get(e["actividad"], "Resolver problemas")


def habilidad_item(i):
    if i["tipo"] == "verdadero_falso":
        return "Argumentar"
    if i["tipo"] == "terminos_pareados":
        return "Representar"
    return HAB_ITEM.get(i["id"], "Resolver problemas")


# ------------------------------------------------------------------ estructura común
class Contenido:
    def __init__(self, cod, carpeta, titulo, tema_corto, subtitulo, oa):
        self.cod, self.carpeta = cod, carpeta
        self.banco = {"titulo": titulo, "tema_corto": tema_corto, "subtitulo": subtitulo, "oa": oa, "secciones": []}
        self.ej, self.items, self.bloques = [], [], []
        self.nsm = self.nvf = self.ntp = 0

    def seccion(self, titulo, sub, actividad, instruccion, lista, cols=2, cols_sol=2, ayuda=None, origen=None, hab=None):
        """lista: (dificultad, enunciado, solucion). hab: habilidad de toda la sección (si no, la regla del contenido)."""
        k = len(self.banco["secciones"]) + 1
        self.banco["secciones"].append({"n": k, "titulo": titulo, "instruccion": instruccion, "columnas": cols,
                                        "columnas_solucion": cols_sol, "nota": "", "subtema": sub, "actividad": actividad})
        for d, e, s in lista:
            r = {"id": f"{self.cod}-E{len(self.ej) + 1:03d}", "subtema": sub, "actividad": actividad, "dificultad": d,
                 "instruccion": instruccion, "instruccion_original": instruccion, "enunciado": e, "solucion": s,
                 "verificado": False, "seccion": k}
            if ayuda:
                r["ayuda"] = ayuda
            if origen:
                r["origen"] = origen
            if hab:
                r["habilidad"] = hab
            self.ej.append(r)

    def sm(self, sub, d, enun, correcta, distractores, hab=None):
        """distractores: [(texto, error)]. La clave rota A, B, C, D para repartirlas en partes iguales."""
        self.nsm += 1
        pos = (self.nsm - 1) % 4
        alts = [t for t, _ in distractores]
        errs = [e for _, e in distractores]
        alts.insert(pos, correcta)
        errs.insert(pos, None)
        letras = "ABCD"
        self.items.append({"id": f"{self.cod}-SM{self.nsm:02d}", "subtema": sub, "tipo": "seleccion_multiple",
                           "dificultad": d, "enunciado": enun, "alternativas": alts, "clave": letras[pos],
                           "errores": {letras[i]: e for i, e in enumerate(errs) if e}})
        if hab:
            self.items[-1]["habilidad"] = hab

    def vf(self, sub, d, enun, valor, just):
        self.nvf += 1
        self.items.append({"id": f"{self.cod}-VF{self.nvf:02d}", "subtema": sub, "tipo": "verdadero_falso",
                           "dificultad": d, "enunciado": enun, "valor": valor, "justificacion": just})

    def tp(self, sub, d, enun, pares, extra):
        """pares: [(a, b)]; extra: distractores de la columna B. La columna B se ordena alfabéticamente por texto."""
        self.ntp += 1
        col_b = sorted([b for _, b in pares] + extra, key=lambda s: (len(s), s))
        self.items.append({"id": f"{self.cod}-TP{self.ntp:02d}", "subtema": sub, "tipo": "terminos_pareados",
                           "dificultad": d, "enunciado": enun, "columna_a": [a for a, _ in pares], "columna_b": col_b,
                           "pares": {str(i + 1): "abcdefghij"[col_b.index(b)] for i, (_, b) in enumerate(pares)}})

    def bloque(self, sub, titulo, explicacion, definicion="", ejemplos=(), importante=(), observacion=(),
               recuadro=None, ilustracion="", n_ej=8, cols=2, problemas=None):
        b = {"subtema": sub, "titulo": titulo}
        if problemas:
            b["tipo"] = "problemas"
            b["explicacion_estandar"] = True
        b.update({"explicacion": explicacion, "definicion": definicion, "recordemos": "", "recuadro": recuadro,
                  "importante": list(importante), "observacion": list(observacion),
                  "ejemplos": [{"enunciado": e, "resolucion": r} for e, r in ejemplos] if not problemas else
                  [{"enunciado": problemas[0], "resolucion": "", "pasos": problemas[1]}],
                  "ilustracion": ilustracion, "ejercicios": None, "figuras": []})
        b["_n"], b["_cols"] = n_ej, cols
        self.bloques.append(b)

    def escribir(self, ficha):
        for e in self.ej:
            e["habilidad"] = e.get("habilidad") or habilidad_ejercicio(e)
            e["habilidad_verificada"] = False
        for i in self.items:
            i["habilidad"] = i.get("habilidad") or habilidad_item(i)
            i["habilidad_verificada"] = False
        # ejercicios de la ficha: los primeros del banco en la primera sección de cada subtema, mezclando dificultades
        for b in self.bloques:
            sec = next(s for s in self.banco["secciones"] if s["subtema"] == b["subtema"])
            pool = [e for e in self.ej if e["seccion"] == sec["n"]]
            orden = sorted(pool, key=lambda e: "BMA".index(e["dificultad"]))
            b["ejercicios"] = {"instruccion": sec["instruccion"], "columnas": 1 if b.get("tipo") else b.pop("_cols"),
                               "numeracion": "Alph" if b.get("tipo") else "arabic",
                               "lista": [{"enunciado": e["enunciado"], "solucion": e["solucion"]} for e in orden[:b["_n"]]]}
            b.pop("_n", None)
            b.pop("_cols", None)
        d = os.path.join(RAIZ, self.carpeta)
        os.makedirs(d, exist_ok=True)
        docs = {"teoria": {"contenido": self.cod, "ficha": ficha, "bloques": self.bloques},
                "ejercicios": {"contenido": self.cod, "banco": self.banco, "ejercicios": self.ej},
                "items": {"contenido": self.cod, "banco_items": {k: self.banco[k] for k in ("titulo", "tema_corto", "oa")},
                          "items": self.items}}
        for k, v in docs.items():
            with open(os.path.join(d, k + ".json"), "w", encoding="utf-8") as f:
                json.dump(v, f, ensure_ascii=False, indent=1)
                f.write("\n")
        print(f"{self.cod}: {len(self.bloques)} bloques, {len(self.ej)} ejercicios, {len(self.items)} ítems")


# ====================================================================================== FUNCIÓN INVERSA
def funcion_inversa():
    c = Contenido("2M-ALG-INV", "contenido/algebra/2M/funcion_inversa", "Función inversa", "Función inversa (OA 5)",
                  "Máquinas, tablas, gráficos y cálculo de la inversa de funciones lineales, afines y cuadráticas", "OA 5")
    S = lambda k: f"2M-ALG-INV-{k:02d}"  # noqa: E731

    # 1. Máquina ------------------------------------------------------------
    pasos1 = [("multiplica por $3$", 21, lambda x: x * 3), ("suma $8$", 15, lambda x: x + 8),
              ("resta $5$", 12, lambda x: x - 5), ("divide por $4$", 6, lambda x: Q(x, 4)),
              ("multiplica por $-2$", 14, lambda x: -2 * x)]
    inv1 = {"multiplica por $3$": lambda y: Q(y, 3), "suma $8$": lambda y: y - 8, "resta $5$": lambda y: y + 5,
            "divide por $4$": lambda y: 4 * y, "multiplica por $-2$": lambda y: Q(y, -2)}
    L = []
    for t, y, f in pasos1:
        x = inv1[t](y)
        assert f(x) == y
        L.append(("B", f"Una máquina {t} al número que entra. Si salió ${num(y)}$, ¿qué número entró?", f"${fr(x)}$"))
    dos = [(2, 5, 17), (3, -4, 20), (5, 1, -24), (-3, 7, 1), (4, -6, 0)]
    for a, b, y in dos:
        x = Q(y - b, a)
        bt = f"suma ${b}$" if b > 0 else f"resta ${-b}$"
        L.append(("M", f"Una máquina multiplica por ${a}$ y luego {bt}. Si salió ${num(y)}$, ¿qué número entró?",
                  f"${fr(x)}$ (se deshace: {'resta' if b > 0 else 'suma'} ${abs(b)}$ y divide por ${a}$)"))
    tres = [(4, 3, 1, 6), (2, 5, -3, 1), (7, 2, 4, 10), (-1, 4, 2, 5)]
    for r, dv, s, y in tres:
        # resta r, divide por dv, suma s
        x = (y - s) * dv + r
        assert Q(x - r, dv) + s == y
        rt = f"resta ${r}$" if r > 0 else f"suma ${-r}$"
        st = f"suma ${s}$" if s > 0 else f"resta ${-s}$"
        L.append(("A", f"Una máquina {rt}, luego divide por ${dv}$ y al final {st}. Si salió ${num(y)}$, ¿qué número entró?",
                  f"${fr(x)}$"))
    c.seccion("La máquina inversa", S(1), "practica",
              "Deshaz los pasos de la máquina en orden inverso para encontrar el número que entró.", L, cols=1, cols_sol=3)
    L = []
    for txt, sol, d in [("multiplica por $6$", "divide por $6$", "B"), ("resta $9$", "suma $9$", "B"),
                        ("divide por $5$", "multiplica por $5$", "B"), ("suma $-3$", "resta $-3$, es decir, suma $3$", "B"),
                        ("multiplica por $2$ y luego suma $5$", "resta $5$ y luego divide por $2$", "M"),
                        ("suma $5$ y luego multiplica por $2$", "divide por $2$ y luego resta $5$", "M"),
                        ("divide por $3$ y luego resta $4$", "suma $4$ y luego multiplica por $3$", "M"),
                        ("eleva al cuadrado un número positivo", "calcula la raíz cuadrada", "M"),
                        ("multiplica por $3$, resta $1$ y divide por $2$", "multiplica por $2$, suma $1$ y divide por $3$", "A"),
                        ("resta $2$, eleva al cuadrado (si el número es mayor o igual que $2$) y suma $1$",
                         "resta $1$, calcula la raíz cuadrada y suma $2$", "A"),
                        ("multiplica por $-1$ y suma $10$", "resta $10$ y multiplica por $-1$ (es la misma máquina: $10-x$)", "A"),
                        ("calcula el $20\\%$ del número", "divide por $0{,}2$, es decir, multiplica por $5$", "A")]:
        L.append((d, f"Máquina: {txt}.", f"Inversa: {sol}."))
    c.seccion("Describir la máquina inversa", S(1), "representacion",
              "Describe con palabras la máquina inversa, indicando las operaciones en el orden en que se aplican.", L, cols=1, cols_sol=1)

    # 2. Tablas y pares -----------------------------------------------------
    L = []
    for a, b in [(2, 7), (5, -1), (-3, 4), (0, 6)]:
        L.append(("B", f"Si $f({a})={b}$, ¿cuánto es $f^{{-1}}({b})$?", f"$f^{{-1}}({b})={a}$"))
    pares = [[(1, 4), (2, 7), (3, 10), (4, 13)], [(-2, 0), (0, 1), (2, 2), (4, 3)], [(0, -5), (1, -3), (2, -1), (3, 1)],
             [(1, 1), (2, 4), (3, 9), (4, 16)]]
    for p in pares:
        sp = ", ".join(f"({a},{b})" for a, b in p)
        si = ", ".join(f"({b},{a})" for a, b in p)
        da = ", ".join(str(a) for a, _ in p)
        db = ", ".join(str(b) for _, b in p)
        L.append(("M", f"$f=\\{{{sp}\\}}$. Escribe $f^{{-1}}$ como conjunto de pares e indica su dominio y su recorrido.",
                  f"$f^{{-1}}=\\{{{si}\\}}$; $\\mathrm{{Dom}}\\,f^{{-1}}=\\{{{db}\\}}$, $\\mathrm{{Rec}}\\,f^{{-1}}=\\{{{da}\\}}$"))
    for a, b, y in [(3, -2, 10), (-2, 5, -9), (4, 1, 3), (Q(1, 2), 3, 7)]:
        x = (y - b) / Q(a)
        L.append(("A", f"Si $f(x)={af(a, b)}$, calcula $f^{{-1}}({y})$ sin encontrar la expresión de $f^{{-1}}$.",
                  f"Se resuelve ${af(a, b)}={y}$: $f^{{-1}}({y})={fr(x)}$"))
    c.seccion("Tablas y pares ordenados", S(2), "practica",
              "Usa que $f(a)=b$ equivale a $f^{-1}(b)=a$ para responder.", L, cols=1, cols_sol=1,
              ayuda="Si $f(a)=b$, entonces $f^{-1}(b)=a$: la inversa intercambia entradas y salidas.")

    # 3. Gráfico ------------------------------------------------------------
    L = []
    for p in [(2, 5), (-1, 3), (0, -4), (6, 0)]:
        L.append(("B", f"El punto $({p[0]},{p[1]})$ pertenece a la gráfica de $f$. ¿Qué punto pertenece a la gráfica de $f^{{-1}}$?",
                  f"$({p[1]},{p[0]})$"))
    for (x1, y1), (x2, y2) in [((0, 1), (2, 5)), ((1, -1), (3, 5)), ((0, 6), (3, 0)), ((-2, 0), (2, 2))]:
        m = Q(y2 - y1, x2 - x1)
        L.append(("M", f"La gráfica de $f$ es la recta que pasa por $({x1},{y1})$ y $({x2},{y2})$. Escribe dos puntos de la gráfica de $f^{{-1}}$ y calcula la pendiente de cada recta.",
                  f"$({y1},{x1})$ y $({y2},{x2})$; pendiente de $f$: ${fr(m)}$; de $f^{{-1}}$: ${fr(1 / m)}$"))
    L.append(("A", "¿Es la función $f(x)=-x+4$ su propia inversa? Justifica con la gráfica o con el cálculo.",
              "Sí: al despejar $x$ en $y=-x+4$ se obtiene $x=-y+4$, así que $f^{-1}(x)=-x+4$. Su recta es perpendicular a $y=x$ y la reflexión la deja igual."))
    L.append(("A", "La recta de $f$ corta al eje $y$ en $(0,3)$ y al eje $x$ en $(-6,0)$. ¿Dónde corta la recta de $f^{-1}$ a cada eje?",
              "Al eje $x$ en $(3,0)$ y al eje $y$ en $(0,-6)$."))
    L.append(("A", "¿En qué punto se cortan las gráficas de $f(x)=3x-4$ y de su inversa?",
              "Sobre la recta $y=x$: $3x-4=x\\Rightarrow x=2$. Se cortan en $(2,2)$."))
    L.append(("A", "¿En qué punto se cortan las gráficas de $f(x)=\\dfrac{1}{2}x+3$ y de su inversa?",
              "Sobre la recta $y=x$: $\\dfrac{1}{2}x+3=x\\Rightarrow x=6$. Se cortan en $(6,6)$."))
    c.seccion("Gráfico de la inversa", S(3), "representacion",
              "Usa que la gráfica de $f^{-1}$ es la reflexión de la gráfica de $f$ respecto de la recta $y=x$.", L, cols=1, cols_sol=1,
              ayuda="Si $(a,b)$ está en la gráfica de $f$, entonces $(b,a)$ está en la gráfica de $f^{-1}$.")

    # 4. Lineal y afín ------------------------------------------------------
    L = []
    for a, b, d in [(2, 0, "B"), (5, 0, "B"), (-3, 0, "B"), (1, 7, "B"), (1, -4, "B"), (Q(1, 2), 0, "B"),
                    (2, 6, "M"), (3, -5, "M"), (-4, 8, "M"), (5, 2, "M"), (-1, 9, "M"), (-2, -7, "M"),
                    (Q(2, 3), 4, "A"), (Q(3, 4), Q(1, 2), "A"), (Q(-1, 5), 2, "A"), (Q(2, 5), Q(-3, 5), "A"), (Q(5, 2), -1, "A")]:
        a, b = Q(a), Q(b)
        for x in (0, 3, -7):  # comprobación
            assert (a * x + b - b) / a == x
        L.append((d, f"$f(x)={af(a, b)}$", f"$f^{{-1}}(x)={inv_af(a, b)}$"))
    c.seccion("Inversa de funciones lineales y afines", S(4), "practica",
              "Determina la función inversa: escribe $y=f(x)$, despeja $x$ e intercambia las variables.", L, cols=3, cols_sol=2,
              ayuda="Despeja $x$ en $y=ax+b$: $x=\\dfrac{y-b}{a}$.")

    # 5. Comprobar ----------------------------------------------------------
    L = []
    casos = [("x+4", "x-4", True, "B"), ("3x", "\\dfrac{x}{3}", True, "B"), ("2x+6", "\\dfrac{x}{2}-6", False, "B"),
             ("5x-1", "\\dfrac{x+1}{5}", True, "B"), ("-x+2", "x-2", False, "M"), ("4x-8", "\\dfrac{x}{4}+2", True, "M"),
             ("\\dfrac{x}{2}+1", "2x-2", True, "M"), ("6-3x", "\\dfrac{6-x}{3}", True, "M")]
    evals = {"x+4": lambda x: x + 4, "x-4": lambda x: x - 4, "3x": lambda x: 3 * x, "\\dfrac{x}{3}": lambda x: x / 3,
             "2x+6": lambda x: 2 * x + 6, "\\dfrac{x}{2}-6": lambda x: x / 2 - 6, "5x-1": lambda x: 5 * x - 1,
             "\\dfrac{x+1}{5}": lambda x: (x + 1) / 5, "-x+2": lambda x: -x + 2, "x-2": lambda x: x - 2,
             "4x-8": lambda x: 4 * x - 8, "\\dfrac{x}{4}+2": lambda x: x / 4 + 2, "\\dfrac{x}{2}+1": lambda x: x / 2 + 1,
             "2x-2": lambda x: 2 * x - 2, "6-3x": lambda x: 6 - 3 * x, "\\dfrac{6-x}{3}": lambda x: (6 - x) / 3}
    for f, g, ok, d in casos:
        ver = all(evals[g](evals[f](Q(x))) == x for x in (0, 1, 5))
        assert ver == ok, (f, g)
        x0 = Q(1)
        y0 = evals[f](x0)
        sol = (f"Sí: $f(1)={fr(y0)}$ y $g({fr(y0)})=1$; en general $g(f(x))=x$." if ok else
               f"No: $f(1)={fr(y0)}$ pero $g({fr(y0)})={fr(evals[g](y0))}\\neq1$.")
        L.append((d, f"¿Es $g(x)={g}$ la inversa de $f(x)={f}$?", sol))
    L.append(("A", "Si $f(x)=3x+5$ y $g(x)=\\dfrac{x-k}{3}$, ¿qué valor debe tener $k$ para que $g$ sea la inversa de $f$?",
              "$k=5$"))
    L.append(("A", "Si $f(x)=ax+3$ y $f^{-1}(x)=\\dfrac{x-3}{4}$, ¿cuánto vale $a$?", "$a=4$"))
    L.append(("A", "Si $f(x)=2x+b$ y $f^{-1}(7)=1$, ¿cuánto vale $b$?", "$f(1)=7\\Rightarrow 2+b=7\\Rightarrow b=5$"))
    L.append(("A", "Si $f(x)=mx-2$ y $f^{-1}(10)=4$, ¿cuánto vale $m$?", "$f(4)=10\\Rightarrow 4m-2=10\\Rightarrow m=3$"))
    c.seccion("Comprobar una inversa", S(5), "practica",
              "Comprueba si $g$ es la inversa de $f$: calcula $f$ de un número y aplica $g$ al resultado; si siempre vuelves al número inicial, $g$ es la inversa.",
              L[:8], cols=1, cols_sol=1)
    c.seccion("Encontrar el parámetro", S(5), "numero_que_falta",
              "Encuentra el valor que falta para que se cumpla la condición sobre la función inversa.", L[8:], cols=1, cols_sol=2,
              ayuda="$f^{-1}(b)=a$ significa que $f(a)=b$.")

    # 6. Cuadrática con dominio restringido ---------------------------------
    L = []
    for y in (49, 81, 2, 0):
        r = int(y ** 0.5)
        L.append(("B", f"Si $f(x)=x^2$ con $x\\ge0$, calcula $f^{{-1}}({y})$.",
                  f"$f^{{-1}}({y})=\\sqrt{{{y}}}" + (f"={r}$" if r * r == y else "$")))
    for k in (3, -5, 1):
        s = "-" if k > 0 else "+"
        L.append(("M", f"$f(x)=x^2{'+' if k > 0 else '-'}{abs(k)}$, con $x\\ge0$. Determina $f^{{-1}}(x)$ y su dominio.",
                  f"$f^{{-1}}(x)=\\sqrt{{x{s}{abs(k)}}}$, con $x\\ge{k}$"))
    L.append(("M", "$f(x)=(x-2)^2$, con $x\\ge2$. Determina $f^{-1}(x)$ y su dominio.", "$f^{-1}(x)=\\sqrt{x}+2$, con $x\\ge0$"))
    for h, k in ((1, 4), (-3, 2), (4, -1)):
        hs = f"x-{h}" if h > 0 else f"x+{-h}"
        ks = f"+{k}" if k > 0 else f"-{-k}"
        inv = f"\\sqrt{{x{'-' if k > 0 else '+'}{abs(k)}}}" + (f"+{h}" if h > 0 else f"-{-h}")
        L.append(("A", f"$f(x)=({hs})^2{ks}$, con $x\\ge{h}$. Determina $f^{{-1}}(x)$ y su dominio.",
                  f"$f^{{-1}}(x)={inv}$, con $x\\ge{k}$"))
    L.append(("A", "Explica por qué $f(x)=x^2$, definida en todos los números reales, no tiene función inversa.",
              "Dos entradas distintas dan la misma salida, por ejemplo $f(3)=f(-3)=9$; la inversa no sabría si devolver $3$ o $-3$. Por eso se restringe el dominio a $x\\ge0$."))
    c.seccion("Inversa de la función cuadrática", S(6), "practica",
              "Determina la inversa de la función cuadrática con el dominio restringido que se indica.", L, cols=1, cols_sol=1,
              ayuda="Al despejar $x$ en $y=x^2$ con $x\\ge0$ se obtiene $x=\\sqrt{y}$.")

    # 7. Problemas ----------------------------------------------------------
    L = [
        ("B", "Para convertir grados Celsius a Fahrenheit se usa $F(C)=1{,}8C+32$. Escribe la función que convierte Fahrenheit a Celsius y úsala para convertir $77\\,^\\circ$F.",
         "$C(F)=\\dfrac{F-32}{1{,}8}$; $77\\,^\\circ$F equivalen a $25\\,^\\circ$C."),
        ("B", "Un taxi cobra $\\$350$ de bajada de bandera más $\\$180$ por cada $200$ m; es decir, $P(n)=180n+350$, con $n$ tramos de $200$ m. Si un viaje costó $\\$5{.}750$, ¿cuántos tramos recorrió?",
         "$n=\\dfrac{5{.}750-350}{180}=30$ tramos, es decir, $6$ km."),
        ("B", "El precio con IVA es $P(N)=1{,}19N$, donde $N$ es el precio neto. Escribe $N$ en función de $P$ y calcula el neto de un producto que cuesta $\\$23{.}800$.",
         "$N(P)=\\dfrac{P}{1{,}19}$; el neto es $\\$20{.}000$."),
        ("B", "Si un dólar cuesta $\\$950$, la función $P(d)=950d$ da los pesos que se pagan por $d$ dólares. Escribe la inversa y calcula cuántos dólares se compran con $\\$285{.}000$.",
         "$d(P)=\\dfrac{P}{950}$; se compran $300$ dólares."),
        ("M", "Un plan de celular cuesta $\\$8{.}990$ fijos más $\\$45$ por cada MB adicional. Escribe el costo $C(m)$, su inversa $m(C)$ y calcula cuántos MB adicionales se usaron si la boleta fue de $\\$12{.}590$.",
         "$C(m)=45m+8{.}990$; $m(C)=\\dfrac{C-8{.}990}{45}$; se usaron $80$ MB adicionales."),
        ("M", "Un estanque tiene $1{.}200$ L y se vacía a razón de $15$ L por minuto: $V(t)=1{.}200-15t$. Escribe $t$ en función de $V$ e indica a los cuántos minutos quedan $450$ L.",
         "$t(V)=\\dfrac{1{.}200-V}{15}$; quedan $450$ L a los $50$ minutos."),
        ("M", "En una feria, el precio de $k$ kilos de manzanas es $P(k)=1{.}290k$. ¿Cuál es la función inversa y qué representa? ¿Cuántos kilos se compran con $\\$7{.}740$?",
         "$k(P)=\\dfrac{P}{1{.}290}$: da los kilos que se compran con $P$ pesos. Con $\\$7{.}740$ se compran $6$ kg."),
        ("M", "La longitud de un resorte es $L(m)=12+0{,}5m$ cm cuando cuelga una masa de $m$ gramos. Escribe $m(L)$ y calcula la masa que alarga el resorte hasta $20$ cm.",
         "$m(L)=\\dfrac{L-12}{0{,}5}=2L-24$; la masa es de $16$ g."),
        ("A", "Un vendedor gana $\\$450{.}000$ fijos más el $3\\%$ de lo que vende. Escribe su sueldo $S(v)$, la inversa $v(S)$, y calcula cuánto vendió si su sueldo fue $\\$720{.}000$.",
         "$S(v)=0{,}03v+450{.}000$; $v(S)=\\dfrac{S-450{.}000}{0{,}03}$; vendió $\\$9{.}000{.}000$."),
        ("A", "El área de un cuadrado de lado $x$ cm es $A(x)=x^2$, con $x>0$. Escribe el lado en función del área y calcula el lado de un cuadrado de $2{,}25$ cm$^2$.",
         "$x(A)=\\sqrt{A}$; el lado mide $1{,}5$ cm."),
        ("A", "Una piedra cae desde una torre y la distancia recorrida es $d(t)=5t^2$ metros a los $t$ segundos ($t\\ge0$). Escribe $t(d)$ y calcula cuánto tarda en recorrer $45$ m.",
         "$t(d)=\\sqrt{\\dfrac{d}{5}}$; tarda $3$ s."),
        ("A", "Una empresa cobra por un envío $C(p)=2{.}500+800p$ pesos, donde $p$ son los kilos. Otra cobra $D(p)=1{.}000p$. ¿Con cuántos pesos pagas lo mismo en ambas? Usa las inversas para decidir cuántos kilos envías con $\\$10{.}500$ en cada empresa.",
         "Con $C^{-1}(10{.}500)=\\dfrac{10{.}500-2{.}500}{800}=10$ kg en la primera y $D^{-1}(10{.}500)=10{,}5$ kg en la segunda. Cuestan lo mismo con $12{,}5$ kg ($\\$12{.}500$)."),
    ]
    assert Q(5750 - 350, 180) == 30 and Q(12590 - 8990, 45) == 80 and Q(1200 - 450, 15) == 50 and Q(7740, 1290) == 6
    assert (Q(720000) - 450000) / Q(3, 100) == 9000000 and 2500 + 800 * Q(25, 2) == 1000 * Q(25, 2)
    c.seccion("Problemas", S(7), "problema_rutinario",
              "Resuelve el problema usando la función inversa y responde con una oración completa.", L, cols=1, cols_sol=1)

    # 8. Ejercicios de la ficha «Función inversa» del docente ----------------
    ORI = "ficha Función inversa del docente (solución calculada, pendiente de revisión)"
    P = [("f", r"3x-7", (0, 3, -7), 2, "B"), ("g", r"-2x+4", (0, -2, 4), -5, "B"), ("h", r"\dfrac{5}{2}x-1", (0, Q(5, 2), -1), 0, "B"),
         ("p", r"-\dfrac{3}{4}x+6", (0, Q(-3, 4), 6), 7, "B"), ("q", r"8x+9", (0, 8, 9), -3, "B"), ("r", r"-5x-12", (0, -5, -12), 4, "B"),
         ("s", r"\dfrac{1}{3}x+\dfrac{7}{2}", (0, Q(1, 3), Q(7, 2)), -6, "M"), ("t", r"-\dfrac{2}{5}x-8", (0, Q(-2, 5), -8), 5, "M"),
         ("u", r"x^2-5x+6", (1, -5, 6), 3, "M"), ("v", r"-x^2+4x-1", (-1, 4, -1), -2, "M"), ("w", r"2x^2-3x+5", (2, -3, 5), 0, "B"),
         ("m", r"-\dfrac{1}{2}x^2+2x+7", (Q(-1, 2), 2, 7), 5, "M"), ("n", r"3x^2+x-8", (3, 1, -8), -4, "M"),
         ("k", r"-4x^2+5x-2", (-4, 5, -2), 1, "M"), ("z", r"\dfrac{1}{2}x^2-x+\dfrac{5}{2}", (Q(1, 2), -1, Q(5, 2)), -3, "M"),
         ("y", r"-x^2-\dfrac{3}{2}x+4", (-1, Q(-3, 2), 4), 6, "A")]
    L = []
    for nom, tex, (a2, a1, a0), x, d in P:
        v = Q(a2) * x * x + Q(a1) * x + Q(a0)
        L.append((d, f"${nom}(x)={tex}$; calcula ${nom}({x})$.", f"${nom}({x})={fr(v)}$"))
    c.seccion("Imagen de una función", S(8), "practica", "Calcula la imagen evaluando la función en el valor indicado.",
              L, cols=2, cols_sol=3, origen=ORI)
    L = []
    for nom, tex, a1, a0, k, d in [("f", "x+1", 1, 1, 2, "B"), ("g", "3x-5", 3, -5, 7, "B"), ("h", "-2x+4", -2, 4, -6, "B"),
                                   ("p", r"\dfrac{5}{2}x-1", Q(5, 2), -1, 9, "B"), ("q", r"-\dfrac{3}{4}x+6", Q(-3, 4), 6, 0, "M"),
                                   ("r", "8x+9", 8, 9, 25, "M"), ("s", "-5x-12", -5, -12, -22, "M"),
                                   ("t", r"\dfrac{1}{3}x+\dfrac{7}{2}", Q(1, 3), Q(7, 2), 5, "A")]:
        x = (k - Q(a0)) / Q(a1)
        L.append((d, f"${nom}(x)={tex}$, ${nom}(x)={k}$", f"$x={fr(x)}$"))
    c.seccion("Preimagen de funciones afines", S(8), "practica",
              "Determina la preimagen: encuentra el valor de $x$ que cumple $f(x)=k$.", L, cols=2, cols_sol=4, origen=ORI)
    L = []
    for nom, tex, (a2, a1, a0), _, d in P[:8]:
        L.append(("M" if d == "B" else "A", f"${nom}(x)={tex}$", f"${nom}^{{-1}}(x)={inv_af(a1, a0)}$"))
    c.seccion("Inversa de funciones afines (ficha docente)", S(4), "practica",
              "Determina la función inversa: escribe $y=f(x)$, despeja $x$ e intercambia las variables.", L, cols=2, cols_sol=2,
              origen=ORI, ayuda="Despeja $x$ en $y=ax+b$: $x=\\dfrac{y-b}{a}$.")
    # cuadráticas: (nombre, función, dominio, inversa, valor k, preimagen, comprobación numérica)
    import math
    CU = [("u", "(x-2)^2+3", "x\\ge2", "2+\\sqrt{x-3}", "x\\ge3", 12, "5", lambda x: (x - 2) ** 2 + 3, lambda y: 2 + math.sqrt(y - 3)),
          ("v", "-2(x+1)^2+5", "x\\le-1", "-1-\\sqrt{\\dfrac{5-x}{2}}", "x\\le5", -3, "-3", lambda x: -2 * (x + 1) ** 2 + 5, lambda y: -1 - math.sqrt((5 - y) / 2)),
          ("w", "\\dfrac{1}{2}(x-4)^2-1", "x\\ge4", "4+\\sqrt{2x+2}", "x\\ge-1", 7, "8", lambda x: (x - 4) ** 2 / 2 - 1, lambda y: 4 + math.sqrt(2 * y + 2)),
          ("m", "-3(x-5)^2+7", "x\\le5", "5-\\sqrt{\\dfrac{7-x}{3}}", "x\\le7", -5, "3", lambda x: -3 * (x - 5) ** 2 + 7, lambda y: 5 - math.sqrt((7 - y) / 3)),
          ("n", "2x^2+4x-6", "x\\ge-1", "-1+\\sqrt{\\dfrac{x+8}{2}}", "x\\ge-8", 8, "-1+2\\sqrt{2}", lambda x: 2 * x * x + 4 * x - 6, lambda y: -1 + math.sqrt((y + 8) / 2)),
          ("k", "-x^2+6x-5", "x\\le3", "3-\\sqrt{4-x}", "x\\le4", 0, "1", lambda x: -x * x + 6 * x - 5, lambda y: 3 - math.sqrt(4 - y)),
          ("z", "3x^2-9x+2", "x\\ge\\dfrac{3}{2}", "\\dfrac{3}{2}+\\sqrt{\\dfrac{4x+19}{12}}", "x\\ge-\\dfrac{19}{4}", 11, "\\dfrac{3+\\sqrt{21}}{2}",
           lambda x: 3 * x * x - 9 * x + 2, lambda y: 1.5 + math.sqrt((4 * y + 19) / 12)),
          ("y", "-4x^2-8x+1", "x\\le-1", "-1-\\dfrac{\\sqrt{5-x}}{2}", "x\\le5", -15, "-1-\\sqrt{5}", lambda x: -4 * x * x - 8 * x + 1, lambda y: -1 - math.sqrt(5 - y) / 2)]
    L, L2 = [], []
    for nom, f, dom, inv, dinv, k, pre, F, G in CU:
        for x0 in (0.5, 3.0, -7.0):
            y0 = F(x0)
            try:
                x1 = G(y0)
            except ValueError:
                continue
            # la inversa devuelve x0 solo si x0 está en el dominio restringido
            if abs(x1 - x0) > 1e-9:
                assert abs(F(x1) - y0) < 1e-9
        assert abs(F(G(k)) - k) < 1e-9
        d = "M" if nom in "uk" else "A"
        L.append((d, f"${nom}(x)={f}$, con ${dom}$", f"${nom}^{{-1}}(x)={inv}$, con ${dinv}$"))
        L2.append((d, f"${nom}(x)={f}$, con ${dom}$; ${nom}(x)={k}$", f"$x={pre}$"))
    c.seccion("Inversa de cuadráticas con dominio restringido", S(6), "practica",
              "Determina la función inversa de la función cuadrática con el dominio restringido que se indica; si no está en la forma $a(x-h)^2+k$, completa el cuadrado.",
              L, cols=1, cols_sol=1, origen=ORI, ayuda="Si la función no está en la forma $a(x-h)^2+k$, completa el cuadrado antes de despejar.")
    c.seccion("Preimagen en funciones cuadráticas", S(6), "practica",
              "Determina la preimagen: encuentra el valor de $x$ que cumple $f(x)=k$ y que pertenece al dominio indicado.",
              L2, cols=1, cols_sol=2, origen=ORI)

    # ---------------------------------------------------------------- teoría
    c.bloque(S(1), "La función como máquina",
             "Una función es como una máquina: a cada número que entra le asigna un único número que sale. La \\textbf{función inversa} es la máquina que hace el camino de vuelta: recibe la salida y devuelve la entrada. Para construirla se deshacen las operaciones en \\textbf{orden inverso}, usando la operación contraria.",
             "x\\ \\overset{f}{\\rightarrow}\\ y\\qquad y\\ \\overset{f^{-1}}{\\rightarrow}\\ x",
             [("$f$: multiplica por $2$ y suma $3$. Entra $5$: $5\\cdot2+3=13$.", "$f^{-1}$: resta $3$ y divide por $2$. Entra $13$: $(13-3):2=\\ro{5}$."),
              ("$f$: suma $4$ y divide por $3$.", "$f^{-1}$: \\ro{multiplica por $3$ y resta $4$}.")],
             importante=["$f^{-1}$ se lee «$f$ inversa». El $-1$ \\textbf{no} es un exponente: $f^{-1}(x)\\neq\\dfrac{1}{f(x)}$."])
    c.bloque(S(8), "Imagen y preimagen",
             "Evaluar una función es reemplazar $x$ por un número: el resultado es la \\textbf{imagen}. Buscar la \\textbf{preimagen} de $k$ es el camino contrario: encontrar el $x$ que cumple $f(x)=k$. Calcular preimágenes es justamente lo que hace la función inversa.",
             "f(a)=b\\qquad b\\ \\text{es la imagen de}\\ a\\qquad a\\ \\text{es la preimagen de}\\ b",
             [("$f(x)=3x-7$; imagen de $2$:", "$f(2)=3\\cdot2-7=\\ro{-1}$."),
              ("$g(x)=3x-5$; preimagen de $7$:", "$3x-5=7\\Rightarrow x=\\ro{4}$, porque $g(4)=7$.")], cols=2)
    c.bloque(S(2), "Tablas y pares ordenados",
             "Si $f$ transforma $a$ en $b$, la inversa transforma $b$ en $a$. Para obtener la inversa de una función dada por una tabla o por pares ordenados, se \\textbf{intercambian} las coordenadas de cada par. El dominio de $f$ pasa a ser el recorrido de $f^{-1}$, y el recorrido de $f$ pasa a ser el dominio de $f^{-1}$.",
             "f(a)=b\\quad\\Longleftrightarrow\\quad f^{-1}(b)=a",
             [("$f=\\{(1,3),(2,5),(3,7)\\}$", "$f^{-1}=\\ro{\\{(3,1),(5,2),(7,3)\\}}$"),
              ("Si $f(4)=-1$, entonces", "$f^{-1}(-1)=\\ro{4}$.")],
             observacion=["Una función tiene inversa solo si \\textbf{no repite salidas}: si dos entradas distintas dan la misma salida, la inversa no sabría cuál devolver."])
    c.bloque(S(3), "Gráfico de la inversa",
             "Como la inversa intercambia $x$ con $y$, el punto $(a,b)$ de la gráfica de $f$ se convierte en el punto $(b,a)$ de la gráfica de $f^{-1}$. Por eso la gráfica de $f^{-1}$ es la \\textbf{reflexión} de la gráfica de $f$ respecto de la recta $y=x$.",
             "(a,b)\\in f\\quad\\Longleftrightarrow\\quad(b,a)\\in f^{-1}",
             [("$f(x)=2x+1$ pasa por $(0,1)$ y $(1,3)$.", "$f^{-1}$ pasa por $\\ro{(1,0)}$ y $\\ro{(3,1)}$."),
              ("Si la recta de $f$ tiene pendiente $3$,", "la recta de $f^{-1}$ tiene pendiente $\\ro{\\dfrac{1}{3}}$.")],
             ilustracion="[[fig:2M-ALG-INV-F001]]",
             importante=["Las gráficas de $f$ y $f^{-1}$, si se cortan, lo hacen sobre la recta $y=x$."])
    c.bloque(S(4), "Inversa de la función lineal y afín",
             "Para calcular la inversa de una función afín: \\textbf{1)} se escribe $y=f(x)$; \\textbf{2)} se despeja $x$; \\textbf{3)} se intercambian las letras $x$ e $y$.",
             "f(x)=ax+b\\ (a\\neq0)\\quad\\Longrightarrow\\quad f^{-1}(x)=\\dfrac{x-b}{a}",
             [("$f(x)=3x-6$", "$y=3x-6\\Rightarrow x=\\dfrac{y+6}{3}\\Rightarrow f^{-1}(x)=\\ro{\\dfrac{x+6}{3}}$."),
              ("$f(x)=-2x+8$", "$y=-2x+8\\Rightarrow x=\\dfrac{8-y}{2}\\Rightarrow f^{-1}(x)=\\ro{\\dfrac{8-x}{2}}$."),
              ("$f(x)=5x$", "$f^{-1}(x)=\\ro{\\dfrac{x}{5}}$: la inversa de una función lineal también es lineal.")],
             observacion=["La función constante $f(x)=b$ ($a=0$) no tiene inversa: todas las entradas dan la misma salida."], cols=3)
    c.bloque(S(5), "Comprobar una inversa",
             "Para comprobar que $g$ es la inversa de $f$, se aplica $f$ y luego $g$ (o al revés): si siempre se vuelve al número de partida, $g$ es la inversa de $f$.",
             "g(f(x))=x\\quad\\text{y}\\quad f(g(x))=x",
             [("$f(x)=4x-1$, $g(x)=\\dfrac{x+1}{4}$.", "$f(2)=7$ y $g(7)=\\dfrac{8}{4}=2$ \\checkmark. En general $g(f(x))=\\dfrac{4x-1+1}{4}=x$: \\ro{sí es la inversa}."),
              ("$f(x)=2x+6$, $g(x)=\\dfrac{x}{2}-6$.", "$f(0)=6$ y $g(6)=3-6=-3\\neq0$: \\ro{no es la inversa}.")], cols=1)
    c.bloque(S(6), "Inversa de la función cuadrática",
             "La función $f(x)=x^2$ repite salidas ($f(2)=f(-2)=4$), por lo que no tiene inversa en todos los reales. Si se \\textbf{restringe el dominio} a $x\\ge0$, cada salida viene de una sola entrada y la inversa es la raíz cuadrada.",
             "f(x)=x^2,\\ x\\ge0\\quad\\Longrightarrow\\quad f^{-1}(x)=\\sqrt{x},\\ x\\ge0",
             [("$f(x)=x^2+3$, $x\\ge0$.", "$y=x^2+3\\Rightarrow x=\\sqrt{y-3}\\Rightarrow f^{-1}(x)=\\ro{\\sqrt{x-3}}$, con $x\\ge3$."),
              ("$f(x)=x^2+4x+3$, $x\\ge-2$ (completando cuadrado).", "$y=(x+2)^2-1\\Rightarrow (x+2)^2=y+1\\Rightarrow x=-2+\\sqrt{y+1}$ (rama positiva, pues $x\\ge-2$). Así $f^{-1}(x)=\\ro{-2+\\sqrt{x+1}}$, con $x\\ge-1$."),
              ("$f(x)=(x-1)^2$, $x\\ge1$.", "$y=(x-1)^2\\Rightarrow x-1=\\sqrt{y}\\Rightarrow f^{-1}(x)=\\ro{\\sqrt{x}+1}$, con $x\\ge0$."),
              ("$f(x)=-(x-1)^2+4$, $x\\le1$ (ejemplo de la ficha docente, con la tabla corregida).",
               "Tabla de $f$: $f(-2)=-5$, $f(-1)=0$, $f(0)=3$, $f(1)=4$. Luego $y=-(x-1)^2+4\\Rightarrow(x-1)^2=4-y\\Rightarrow x=1\\pm\\sqrt{4-y}$. Como $x\\le1$, se toma la \\textbf{rama negativa}: $f^{-1}(x)=\\ro{1-\\sqrt{4-x}}$, con $x\\le4$. Tabla de $f^{-1}$: $f^{-1}(-5)=-2$, $f^{-1}(0)=-1$, $f^{-1}(3)=0$, $f^{-1}(4)=1$.")],
             importante=["El dominio de $f^{-1}$ es el recorrido de $f$."], cols=1)
    assert [-(x - 1) ** 2 + 4 for x in (-2, -1, 0, 1)] == [-5, 0, 3, 4] and [1 - math.sqrt(4 - y) for y in (-5, 0, 3, 4)] == [-2, -1, 0, 1]
    c.bloque(S(7), "Resolución de problemas", "",
             problemas=("El costo de una carrera en aplicación es $C(k)=600k+900$ pesos por $k$ kilómetros. ¿Cuántos kilómetros se recorrieron si se pagó $\\$7{.}500$?",
                        ["Se pide la distancia $k$ cuando el costo es $\\$7{.}500$.",
                         "Datos: $C(k)=600k+900$ y $C=7{.}500$.",
                         "La inversa es $k(C)=\\dfrac{C-900}{600}$, así que $k(7{.}500)=\\dfrac{6{.}600}{600}=11$.",
                         "$600\\cdot11+900=7{.}500$ \\checkmark. Se recorrieron \\ro{$11$ km}."]), n_ej=6)
    c.bloques[-1]["explicacion"] = ("Aplica los cuatro pasos: \\textbf{1)} identificar qué se pregunta, \\textbf{2)} identificar "
                                    "los datos útiles, \\textbf{3)} pensar una estrategia y llevarla a cabo, \\textbf{4)} comprobar la solución.")

    # ---------------------------------------------------------------- ítems
    s = S
    c.sm(s(1), "B", "Una máquina suma $6$ y luego multiplica por $2$. ¿Cuál es su máquina inversa?",
         "Divide por $2$ y luego resta $6$", [("Resta $6$ y luego divide por $2$", "deshace en el mismo orden"),
                                                ("Divide por $6$ y luego resta $2$", "confunde los números con las operaciones"),
                                                ("Multiplica por $2$ y luego resta $6$", "invierte solo una operación")])
    c.sm(s(1), "M", "Una máquina multiplica por $3$ y luego resta $4$. Si salió $11$, ¿qué número entró?",
         "$5$", [("$29$", "aplica la máquina en vez de deshacerla"), ("$\\dfrac{7}{3}$", "resta $4$ en vez de sumarlo"),
                 ("$\\dfrac{11}{3}-4$", "deshace en el mismo orden")])
    c.sm(s(2), "B", "Si $f(3)=8$, entonces $f^{-1}(8)$ es:", "$3$",
         [("$8$", "confunde la entrada con la salida"), ("$\\dfrac{1}{8}$", "interpreta $-1$ como exponente"),
          ("$\\dfrac{1}{3}$", "invierte el número de entrada")])
    c.sm(s(2), "M", "Si $f=\\{(1,5),(2,8),(3,11)\\}$, ¿cuál es el dominio de $f^{-1}$?", "$\\{5,8,11\\}$",
         [("$\\{1,2,3\\}$", "da el dominio de $f$"), ("$\\{1,2,3,5,8,11\\}$", "une dominio y recorrido"),
          ("$\\{(5,1),(8,2),(11,3)\\}$", "da la función, no su dominio")])
    c.sm(s(2), "A", "Si $f(x)=4x-3$, ¿cuál es el valor de $f^{-1}(9)$?", "$3$",
         [("$33$", "calcula $f(9)$"), ("$\\dfrac{3}{2}$", "resta $3$ en lugar de sumarlo"), ("$\\dfrac{1}{33}$", "calcula $\\dfrac{1}{f(9)}$")])
    c.sm(s(3), "B", "Si el punto $(2,-5)$ pertenece a la gráfica de $f$, ¿qué punto pertenece a la gráfica de $f^{-1}$?", "$(-5,2)$",
         [("$(-2,5)$", "cambia los signos"), ("$(2,5)$", "refleja respecto del eje $x$"), ("$(5,-2)$", "intercambia y cambia los signos")])
    c.sm(s(3), "M", "La gráfica de $f^{-1}$ se obtiene reflejando la gráfica de $f$ respecto de:", "la recta $y=x$",
         [("el eje $x$", "confunde con la reflexión que da $-f(x)$"), ("el eje $y$", "confunde con la reflexión que da $f(-x)$"),
          ("el origen", "confunde con una rotación de $180^\\circ$")])
    c.sm(s(3), "A", "Las gráficas de $f(x)=2x-3$ y de su inversa se cortan en el punto:", "$(3,3)$",
         [("$(0,-3)$", "da el corte de $f$ con el eje $y$"), ("$\\left(\\dfrac{3}{2},0\\right)$", "da el corte de $f$ con el eje $x$"),
          ("$(-3,-3)$", "resuelve $2x-3=x$ con error de signo")])
    c.sm(s(4), "B", "¿Cuál es la inversa de $f(x)=x+9$?", "$f^{-1}(x)=x-9$",
         [("$f^{-1}(x)=\\dfrac{1}{x+9}$", "interpreta $-1$ como exponente"), ("$f^{-1}(x)=-x-9$", "cambia todos los signos"),
          ("$f^{-1}(x)=9-x$", "invierte el orden de la resta")])
    c.sm(s(4), "M", "¿Cuál es la inversa de $f(x)=2x+8$?", "$f^{-1}(x)=\\dfrac{x-8}{2}$",
         [("$f^{-1}(x)=\\dfrac{x}{2}-8$", "divide solo la $x$"), ("$f^{-1}(x)=\\dfrac{x+8}{2}$", "no cambia el signo del término libre"),
          ("$f^{-1}(x)=2x-8$", "solo cambia el signo de $8$")])
    c.sm(s(4), "M", "¿Cuál es la inversa de $f(x)=-3x+6$?", "$f^{-1}(x)=\\dfrac{6-x}{3}$",
         [("$f^{-1}(x)=\\dfrac{x-6}{3}$", "pierde el signo de $-3$"), ("$f^{-1}(x)=3x-6$", "cambia los signos sin despejar"),
          ("$f^{-1}(x)=\\dfrac{x+6}{-3}$", "no cambia el signo de $6$ al despejar")])
    c.sm(s(4), "A", "Si $f(x)=\\dfrac{2}{3}x-4$, entonces $f^{-1}(x)$ es:", "$\\dfrac{3}{2}x+6$",
         [("$\\dfrac{3}{2}x+4$", "no multiplica el término libre por $\\dfrac{3}{2}$"),
          ("$\\dfrac{3}{2}x-6$", "no cambia el signo del término libre"), ("$\\dfrac{2}{3}x+4$", "solo cambia el signo de $4$")])
    c.sm(s(5), "M", "¿Cuál de las siguientes funciones es la inversa de $f(x)=5x-10$?", "$g(x)=\\dfrac{x}{5}+2$",
         [("$g(x)=\\dfrac{x}{5}+10$", "no divide el término libre por $5$"), ("$g(x)=\\dfrac{x}{5}-2$", "conserva el signo"),
          ("$g(x)=5x+10$", "solo cambia el signo del término libre")])
    c.sm(s(5), "A", "Si $f(x)=ax+1$ y $f^{-1}(x)=\\dfrac{x-1}{4}$, ¿cuánto vale $a$?", "$4$",
         [("$\\dfrac{1}{4}$", "confunde $a$ con el coeficiente de la inversa"), ("$-4$", "error de signo"), ("$1$", "confunde $a$ con el término libre")])
    c.sm(s(6), "M", "Si $f(x)=x^2-2$, con $x\\ge0$, entonces $f^{-1}(x)$ es:", "$\\sqrt{x+2}$",
         [("$\\sqrt{x}+2$", "suma $2$ fuera de la raíz"), ("$\\sqrt{x-2}$", "no cambia el signo"), ("$x^2+2$", "invierte solo la resta")])
    c.sm(s(6), "A", "¿Cuál es el dominio de la inversa de $f(x)=x^2+5$, con $x\\ge0$?", "$x\\ge5$",
         [("$x\\ge0$", "da el dominio de $f$"), ("$x\\ge-5$", "error de signo"), ("Todos los reales", "olvida la restricción de la raíz")])
    c.sm(s(7), "M", "Un taxi cobra $C(k)=500k+800$ pesos por $k$ kilómetros. ¿Cuántos kilómetros se recorrieron si se pagó $\\$6{.}300$?", "$11$",
         [("$12{,}6$", "divide sin restar la bajada de bandera"), ("$14{,}2$", "suma la bajada de bandera"),
          ("$3{.}150{.}800$", "evalúa $C(6{.}300)$")])
    c.sm(s(7), "A", "La conversión es $F=1{,}8C+32$. ¿A cuántos grados Celsius equivalen $50\\,^\\circ$F?", "$10\\,^\\circ$C",
         [("$122\\,^\\circ$C", "aplica la función en vez de la inversa"), ("$45{,}6\\,^\\circ$C", "suma $32$ en vez de restarlo"),
          ("$32{,}4\\,^\\circ$C", "multiplica por $1{,}8$ en vez de dividir")])

    c.vf(s(1), "B", "La inversa de «sumar $7$» es «restar $7$».", True, "Restar $7$ deshace la suma de $7$.")
    c.vf(s(1), "M", "La inversa de «multiplicar por $2$ y sumar $1$» es «dividir por $2$ y restar $1$».", False,
         "Hay que deshacer en orden inverso: primero restar $1$ y luego dividir por $2$.")
    c.vf(s(1), "B", "$f^{-1}(x)$ es lo mismo que $\\dfrac{1}{f(x)}$.", False, "El $-1$ indica la función inversa, no un exponente.")
    c.vf(s(2), "B", "Si $f(2)=9$, entonces $f^{-1}(9)=2$.", True, "La inversa intercambia entrada y salida.")
    c.vf(s(2), "M", "El dominio de $f^{-1}$ es igual al dominio de $f$.", False, "El dominio de $f^{-1}$ es el recorrido de $f$.")
    c.vf(s(3), "B", "La gráfica de $f^{-1}$ es simétrica a la de $f$ respecto de la recta $y=x$.", True, "Cada punto $(a,b)$ pasa a $(b,a)$.")
    c.vf(s(3), "M", "Si la recta de $f$ tiene pendiente $4$, la recta de $f^{-1}$ tiene pendiente $-4$.", False,
         "La pendiente de la inversa es el recíproco: $\\dfrac{1}{4}$.")
    c.vf(s(4), "M", "La inversa de $f(x)=3x-12$ es $f^{-1}(x)=\\dfrac{x}{3}+4$.", True, "$\\dfrac{x+12}{3}=\\dfrac{x}{3}+4$.")
    c.vf(s(4), "B", "La función constante $f(x)=5$ tiene inversa.", False, "Todas las entradas dan $5$; la inversa no sabría qué devolver.")
    c.vf(s(5), "M", "$g(x)=\\dfrac{x}{2}+3$ es la inversa de $f(x)=2x-6$.", True, "$g(f(x))=\\dfrac{2x-6}{2}+3=x$.")
    c.vf(s(6), "M", "$f(x)=x^2$ definida en todos los reales tiene inversa.", False, "Repite salidas: $f(3)=f(-3)=9$.")
    c.vf(s(6), "A", "Si $f(x)=x^2+1$ con $x\\ge0$, entonces $f^{-1}(10)=3$.", True, "$f(3)=10$.")
    c.vf(s(7), "M", "Si $P(n)=1{,}19n$ da el precio con IVA, entonces $n=\\dfrac{P}{1{,}19}$ da el precio neto.", True,
         "Se despeja $n$ dividiendo por $1{,}19$.")
    c.vf(s(5), "A", "Si $f(x)=mx+2$ y $f^{-1}(8)=3$, entonces $m=2$.", True, "$f(3)=8\\Rightarrow3m+2=8\\Rightarrow m=2$.")

    c.tp(s(4), "M", "Une cada función con su inversa.",
         [("$f(x)=x-5$", "$x+5$"), ("$f(x)=4x$", "$\\dfrac{x}{4}$"), ("$f(x)=2x+6$", "$\\dfrac{x-6}{2}$"),
          ("$f(x)=-x+3$", "$3-x$"), ("$f(x)=\\dfrac{x}{3}-1$", "$3x+3$")],
         ["$\\dfrac{1}{4x}$", "$\\dfrac{x}{2}-6$"])
    c.tp(s(2), "B", "Une cada dato de $f$ con el dato correspondiente de $f^{-1}$.",
         [("$f(1)=6$", "$f^{-1}(6)=1$"), ("$(4,-2)\\in f$", "$(-2,4)\\in f^{-1}$"), ("$\\mathrm{Dom}\\,f=\\{1,2,3\\}$", "$\\mathrm{Rec}\\,f^{-1}=\\{1,2,3\\}$"),
          ("$\\mathrm{Rec}\\,f=\\{0,5\\}$", "$\\mathrm{Dom}\\,f^{-1}=\\{0,5\\}$"), ("pendiente de $f$: $2$", "pendiente de $f^{-1}$: $\\dfrac{1}{2}$")],
         ["$f^{-1}(1)=6$", "pendiente de $f^{-1}$: $-2$"])

    ficha = {"numero": 1, "titulo": "Función inversa",
             "oa": {"numero": "5",
                    "texto": "Mostrar que comprenden la inversa de una función:\\begin{itemize}\\item utilizando la metáfora de una máquina;\\item representándola por medio de tablas y gráficos, de manera manual y/o con software educativo;\\item utilizando la reflexión de la función representada en el gráfico en un plano cartesiano;\\item calculando las inversas en casos de funciones lineales y cuadráticas.\\end{itemize}"},
             "objetivo": "Comprender la función inversa como la que deshace lo que hace una función, y calcularla en funciones lineales, afines y cuadráticas.",
             "indicadores": ["Describen la inversa de una función como una máquina que deshace las operaciones en orden inverso.",
                             "Obtienen la inversa de una función dada por tablas o pares ordenados.",
                             "Representan la gráfica de la inversa como reflexión respecto de la recta $y=x$.",
                             "Calculan la inversa de funciones lineales y afines.",
                             "Comprueban si una función es la inversa de otra.",
                             "Calculan la inversa de funciones cuadráticas con dominio restringido.",
                             "Resuelven problemas usando la función inversa."],
             "definicion": "Sea $f$ una función de $A$ en $B$. Se dice que $f$ tiene \\textbf{función inversa} si existe una función $f^{-1}$ de $B$ en $A$ tal que\\[f^{-1}(f(x))=x\\ \\text{para todo}\\ x\\in A\\qquad\\text{y}\\qquad f(f^{-1}(y))=y\\ \\text{para todo}\\ y\\in B.\\]Es decir, $f^{-1}$ deshace lo que hace $f$. Una función tiene inversa si y solo si es \\textbf{biyectiva}: cada salida proviene de una única entrada (inyectiva) y todo elemento de $B$ es salida de alguna entrada (sobreyectiva).",
             "ejemplo": "$f(x)=2x+1$ transforma $3$ en $7$, y $f^{-1}(x)=\\dfrac{x-1}{2}$ transforma $7$ en $3$.",
             "figuras": []}
    extra_inv(c, s)
    c.escribir(ficha)


# ====================================================================================== CAMBIO PORCENTUAL
def cambio_porcentual():
    c = Contenido("2M-ALG-EXP", "contenido/algebra/2M/cambio_porcentual", "Cambio porcentual constante",
                  "Cambio porcentual constante (OA 6)",
                  "Factor de cambio, forma recursiva, interés compuesto y crecimiento exponencial", "OA 6")
    S = lambda k: f"2M-ALG-EXP-{k:02d}"  # noqa: E731

    # 1. Factor de cambio ---------------------------------------------------
    L = []
    for p, sube, d in [(15, True, "B"), (20, False, "B"), (7, True, "B"), (35, False, "B"), (2.5, True, "M"), (0.8, False, "M")]:
        f = 1 + Q(str(p)) / 100 * (1 if sube else -1)
        L.append((d, f"{'Aumento' if sube else 'Disminución'} de un ${n(Q(str(p)))}\\%$", f"${n(f, 3)}$"))
    for fct, d in [("1{,}12", "M"), ("0{,}75", "M"), ("1{,}04", "M"), ("0{,}97", "M"), ("2", "A"), ("0{,}5", "A")]:
        v = Q(fct.replace("{,}", "."))
        p = (v - 1) * 100
        L.append((d, f"Factor ${fct}$", f"{'Aumento' if p > 0 else 'Disminución'} de un ${n(abs(p))}\\%$"))
    c.seccion("Factor de cambio", S(1), "practica",
              "Escribe el factor por el que se multiplica la cantidad, o el cambio porcentual que representa el factor.",
              L, cols=3, cols_sol=3, ayuda="Aumentar un $r\\%$ es multiplicar por $1+\\dfrac{r}{100}$; disminuir un $r\\%$ es multiplicar por $1-\\dfrac{r}{100}$.")
    L = []
    for v, p, sube, d in [(24000, 15, True, "B"), (8500, 20, False, "B"), (120000, 5, True, "B"), (45000, 12, False, "B")]:
        r = v * (1 + Q(p, 100) * (1 if sube else -1))
        L.append((d, f"${pesos(v)}$ {'aumenta' if sube else 'disminuye'} un ${p}\\%$.", f"${pesos(r)}$"))
    for v, p1, p2, d in [(50000, 20, -20, "M"), (80000, 10, 10, "M"), (200000, -15, 30, "M"), (60000, 25, -20, "M")]:
        f = (1 + Q(p1, 100)) * (1 + Q(p2, 100))
        t = lambda p: f"{'aumenta' if p > 0 else 'disminuye'} un ${abs(p)}\\%$"  # noqa: E731
        L.append((d, f"${pesos(v)}$ {t(p1)} y luego {t(p2)}. ¿Cuál es el valor final y el cambio porcentual total?",
                  f"${pesos(v * f)}$; factor ${n(f, 4)}$: {'aumento' if f > 1 else 'disminución' if f < 1 else 'sin cambio'}" +
                  (f" de un ${n(abs(f - 1) * 100)}\\%$" if f != 1 else "")))
    for d, e, s in [("A", "Un precio aumenta un $25\\%$. ¿Qué porcentaje debe disminuir para volver al precio inicial?", "$20\\%$, porque $1{,}25\\cdot0{,}8=1$."),
                    ("A", "Después de un descuento del $30\\%$ un producto cuesta $\\$17{.}500$. ¿Cuál era su precio original?", "$\\$25{.}000$, porque $17{.}500:0{,}7=25{.}000$."),
                    ("A", "Un sueldo aumenta un $4\\%$ dos años seguidos. ¿El aumento total es del $8\\%$? Justifica.", "No: $1{,}04^2=1{,}0816$, el aumento total es de un $8{,}16\\%$."),
                    ("A", "Un producto subió de $\\$12{.}000$ a $\\$13{.}800$. ¿Cuál es el factor de cambio y el porcentaje de aumento?", "Factor $1{,}15$: aumento de un $15\\%$.")]:
        L.append((d, e, s))
    assert Q(17500) / Q(7, 10) == 25000 and Q(13800, 12000) == Q(115, 100)
    c.seccion("Aplicar el factor de cambio", S(1), "problema_rutinario",
              "Usa el factor de cambio para calcular el valor final o el cambio porcentual, y responde con una oración completa.",
              L, cols=1, cols_sol=1)

    # 2. Cambio porcentual repetido -----------------------------------------
    L = []
    for C, r, t, d in [(1000, 10, 2, "B"), (5000, 20, 2, "B"), (2000, 50, 3, "B"), (10000, -10, 2, "B"),
                       (40000, 5, 3, "M"), (800, -25, 3, "M"), (150000, 3, 4, "M"), (64000, -50, 4, "M"),
                       (300000, 6, 5, "A"), (1200, Q(5, 2), 4, "A"), (90000, -8, 5, "A"), (500, 12, 6, "A")]:
        f = 1 + Q(r) / 100
        v = C * f ** t
        txt = f"aumenta un ${n(Q(r))}\\%$" if r > 0 else f"disminuye un ${n(-Q(r))}\\%$"
        L.append((d, f"Una cantidad de ${num(C)}$ {txt} cada año. ¿Cuánto vale al cabo de ${t}$ años?",
                  f"${num(C)}\\cdot{n(f, 3)}^{{{t}}}\\approx{n(v)}$" if v.denominator != 1 else f"${num(C)}\\cdot{n(f, 3)}^{{{t}}}={n(v)}$"))
    c.seccion("Cambio porcentual repetido", S(2), "practica",
              "Calcula el valor final multiplicando la cantidad inicial por el factor de cambio tantas veces como periodos haya.",
              L, cols=1, cols_sol=1, ayuda="Si una cantidad $C$ cambia un $r\\%$ en cada periodo, después de $t$ periodos vale $C\\cdot\\left(1+\\dfrac{r}{100}\\right)^t$.")
    L = []
    for C, r, d in [(200, 10, "B"), (1000, -20, "B"), (5000, 4, "B"), (300, 50, "B")]:
        f = 1 + Q(r, 100)
        vals = [C * f ** k for k in range(4)]
        L.append((d, f"Completa la tabla para $t=0,1,2,3$ si $C={num(C)}$ y el cambio es de un ${r}\\%$ por periodo.",
                  ", ".join(f"${n(v)}$" for v in vals)))
    for C, r, d in [(3000, 7, "M"), (25000, -12, "M"), (800, 15, "M"), (1500, -5, "M")]:
        f = 1 + Q(r, 100)
        L.append((d, f"Escribe la función $f(t)$ si la cantidad inicial es ${num(C)}$ y cambia un ${r}\\%$ por periodo.",
                  f"$f(t)={num(C)}\\cdot{n(f, 3)}^t$"))
    for C, r, meta, d in [(1000, 20, 2000, "A"), (5000, 10, 8000, "A"), (40000, -15, 20000, "A"), (100, 50, 1000, "A")]:
        f = 1 + Q(r, 100)
        t, v = 0, Q(C)
        while (v < meta) if r > 0 else (v > meta):
            t += 1
            v *= f
        L.append((d, f"Una cantidad de ${num(C)}$ cambia un ${r}\\%$ por periodo. ¿Después de cuántos periodos {'supera' if r > 0 else 'baja de'} ${num(meta)}$? Usa una tabla.",
                  f"Después de ${t}$ periodos (vale $\\approx{n(v)}$)."))
    c.seccion("Tablas y fórmula", S(2), "representacion",
              "Representa el cambio porcentual constante con una tabla o con una fórmula, según se pida.", L, cols=1, cols_sol=1)

    # 3. Forma recursiva ----------------------------------------------------
    L = []
    for f0, fct, d in [(200, "1{,}05", "B"), (1000, "0{,}9", "B"), (50, "2", "B"), (800, "1{,}5", "B")]:
        v = Q(fct.replace("{,}", "."))
        L.append((d, f"$f(t+1)={fct}\\cdot f(t)$ y $f(0)={num(f0)}$. Calcula $f(1)$, $f(2)$ y $f(3)$.",
                  ", ".join(f"$f({k})={n(f0 * v ** k)}$" for k in (1, 2, 3))))
    for a, d in [("0{,}08", "M"), ("-0{,}15", "M"), ("0{,}3", "M"), ("-0{,}02", "M")]:
        v = Q(a.replace("{,}", "."))
        L.append((d, f"$f(t+1)-f(t)={a}\\cdot f(t)$. ¿Cuál es el factor de cambio y qué porcentaje cambia en cada periodo?",
                  f"Factor ${n(1 + v)}$: {'aumenta' if v > 0 else 'disminuye'} un ${n(abs(v) * 100)}\\%$ por periodo."))
    for seq, d in [((500, 550, 605, Q(13310, 20)), "A"), ((2000, 1600, 1280, 1024), "A"), ((40, 60, 90, 135), "A"), ((10000, 9700, 9409, Q(912673, 100)), "A")]:
        v = Q(seq[1], seq[0])
        assert all(Q(seq[i + 1]) == Q(seq[i]) * v for i in range(3))
        a = v - 1
        L.append((d, "Los valores " + ", ".join(f"${n(x)}$" for x in seq) + " cambian en un porcentaje constante. Escribe la forma recursiva y la fórmula de $f(t)$.",
                  f"$f(t+1)-f(t)={n(a)}\\cdot f(t)$; $f(t)={num(seq[0])}\\cdot{n(v)}^t$"))
    c.seccion("Forma recursiva", S(3), "practica",
              "Usa la forma recursiva $f(t+1)-f(t)=a\\cdot f(t)$, que equivale a $f(t+1)=(1+a)\\cdot f(t)$, para responder.",
              L, cols=1, cols_sol=1, ayuda="En $f(t+1)-f(t)=a\\cdot f(t)$, el número $a$ es el cambio porcentual escrito como decimal.")

    # 4. Interés compuesto --------------------------------------------------
    L = []
    for C, i, t, d in [(100000, 10, 2, "B"), (500000, 5, 2, "B"), (200000, 20, 3, "B"), (1000000, 3, 2, "B"),
                       (350000, 4, 3, "M"), (800000, 6, 4, "M"), (1500000, 2, 5, "M"), (250000, 8, 3, "M")]:
        M = C * (1 + Q(i, 100)) ** t
        L.append((d, f"Capital ${pesos(C)}$ a un ${i}\\%$ anual de interés compuesto durante ${t}$ años.",
                  f"${pesos(M)}$" + ("" if M.denominator == 1 else " (aprox.)")))
    for d, e, s in [("A", "Un capital de $\\$100{.}000$ se convirtió en $\\$121{.}000$ en $2$ años con interés compuesto anual. ¿Cuál fue la tasa?", "$10\\%$ anual, porque $1{,}1^2=1{,}21$."),
                    ("A", "¿Cuánto hay que depositar hoy al $5\\%$ anual compuesto para tener $\\$441{.}000$ en $2$ años?", "$\\$400{.}000$, porque $441{.}000:1{,}05^2=400{.}000$."),
                    ("A", "Compara $\\$200{.}000$ a $3$ años al $10\\%$ anual con interés simple y con interés compuesto. ¿Cuál es la diferencia?", "Simple: $\\$260{.}000$; compuesto: $\\$266{.}200$. Diferencia: $\\$6{.}200$."),
                    ("A", "Un depósito al $2\\%$ mensual compuesto parte con $\\$50{.}000$. ¿Cuánto hay después de $3$ meses?", "$50{.}000\\cdot1{,}02^3\\approx\\$53{.}060$")]:
        L.append((d, e, s))
    assert 441000 / Q(105, 100) ** 2 == 400000 and 200000 * Q(11, 10) ** 3 == 266200
    c.seccion("Interés compuesto", S(4), "practica",
              "Calcula el monto final con interés compuesto, o el dato que se pide, y redondea a pesos.",
              L, cols=1, cols_sol=2, ayuda="Con interés compuesto, el monto es $M=C\\cdot\\left(1+\\dfrac{i}{100}\\right)^t$.")

    # 5. Crecimiento y decrecimiento ----------------------------------------
    L = []
    for f_, d in [("f(t)=500\\cdot1{,}03^t", "B"), ("f(t)=2{.}000\\cdot0{,}85^t", "B"), ("f(t)=80\\cdot1{,}5^t", "B"), ("f(t)=10\\cdot0{,}99^t", "B")]:
        base = f_.split("\\cdot")[1].split("^")[0]
        v = Q(base.replace("{,}", "."))
        L.append((d, f"${f_}$", f"{'Crecimiento' if v > 1 else 'Decrecimiento'}: {'aumenta' if v > 1 else 'disminuye'} un ${n(abs(v - 1) * 100)}\\%$ por periodo; valor inicial ${f_.split('=')[1].split(chr(92))[0]}$."))
    tablas = [((100, 120, 140, 160), False, "suma $20$ cada vez: cambio lineal"), ((100, 120, 144, Q(1728, 10)), True, "multiplica por $1{,}2$ cada vez: cambio porcentual constante del $20\\%$"),
              ((800, 400, 200, 100), True, "multiplica por $0{,}5$: disminuye un $50\\%$ cada vez"), ((50, 45, 40, 35), False, "resta $5$ cada vez: cambio lineal")]
    for vals, exp, s in tablas:
        L.append(("M", "¿La tabla $" + "\\ ;\\ ".join(n(v) for v in vals) + "$ (para $t=0,1,2,3$) corresponde a un cambio porcentual constante?",
                  ("Sí: " if exp else "No: ") + s + "."))
    for d, e, s in [("A", "Un medicamento se elimina un $20\\%$ cada hora. Si se toman $500$ mg, ¿cuánto queda a las $3$ horas? ¿Y a las $5$ horas?", "$500\\cdot0{,}8^3=256$ mg; $500\\cdot0{,}8^5=163{,}84$ mg."),
                    ("A", "La sustancia A crece de a $10$ g por día y la B un $10\\%$ por día. Ambas parten con $100$ g. ¿Cuál tiene más al día $10$?", "A: $200$ g; B: $100\\cdot1{,}1^{10}\\approx259{,}37$ g. Tiene más la B."),
                    ("A", "Una cantidad se reduce a la mitad cada $4$ años. ¿Qué fracción queda después de $12$ años?", "$\\left(\\dfrac{1}{2}\\right)^3=\\dfrac{1}{8}$"),
                    ("A", "Un auto de $\\$12{.}000{.}000$ pierde un $15\\%$ de su valor cada año. ¿Cuánto vale a los $2$ años?", "$12{.}000{.}000\\cdot0{,}85^2=\\$8{.}670{.}000$")]:
        L.append((d, e, s))
    assert 500 * Q(8, 10) ** 5 == Q(16384, 100) and 12000000 * Q(85, 100) ** 2 == 8670000
    c.seccion("Crecimiento y decrecimiento exponencial", S(5), "practica",
              "Indica si hay crecimiento o decrecimiento y en qué porcentaje por periodo, o resuelve lo que se pide.",
              L, cols=1, cols_sol=1, ayuda="En $f(t)=C\\cdot b^t$ hay crecimiento si $b>1$ y decrecimiento si $0<b<1$.")

    # 6. Problemas ----------------------------------------------------------
    L = [
        ("B", "Una ciudad tiene $80{.}000$ habitantes y su población crece un $2\\%$ anual. ¿Cuántos habitantes tendrá en $2$ años?",
         "$80{.}000\\cdot1{,}02^2=83{.}232$ habitantes."),
        ("B", "Una colonia de bacterias se duplica cada hora. Si parte con $300$ bacterias, ¿cuántas hay a las $5$ horas?",
         "$300\\cdot2^5=9{.}600$ bacterias."),
        ("B", "Un celular de $\\$400{.}000$ pierde un $25\\%$ de su valor cada año. ¿Cuánto vale después de $2$ años?",
         "$400{.}000\\cdot0{,}75^2=\\$225{.}000$."),
        ("B", "Si los precios suben un $5\\%$ anual, ¿cuánto costará en $2$ años un producto que hoy vale $\\$20{.}000$?",
         "$20{.}000\\cdot1{,}05^2=\\$22{.}050$."),
        ("M", "Una piscina pierde por evaporación un $3\\%$ de su agua cada día. Si tiene $50{.}000$ L, ¿cuánta agua queda después de $4$ días?",
         "$50{.}000\\cdot0{,}97^4\\approx44{.}264{,}64$ L."),
        ("M", "Un video tiene $1{.}000$ visitas y las visitas aumentan un $40\\%$ cada día. Escribe la forma recursiva y calcula las visitas del día $3$.",
         "$V(t+1)-V(t)=0{,}4\\cdot V(t)$; $V(3)=1{.}000\\cdot1{,}4^3=2{.}744$ visitas."),
        ("M", "Una persona deposita $\\$600{.}000$ al $4\\%$ anual compuesto. ¿Cuánto gana en intereses en $3$ años?",
         "$600{.}000\\cdot1{,}04^3\\approx\\$674{.}918$; gana $\\approx\\$74{.}918$."),
        ("M", "El precio de una entrada sube un $10\\%$ y luego baja un $10\\%$. ¿Vuelve a su precio original? Si no, ¿qué porcentaje cambió?",
         "No: $1{,}1\\cdot0{,}9=0{,}99$. Quedó un $1\\%$ más barata."),
        ("A", "Una población de peces de $2{.}000$ ejemplares disminuye un $10\\%$ por año. ¿Después de cuántos años habrá menos de $1{.}500$ peces?",
         "$2{.}000\\cdot0{,}9^2=1{.}620$ y $2{.}000\\cdot0{,}9^3=1{.}458$: después de $3$ años."),
        ("A", "Un capital de $\\$1{.}000{.}000$ se invierte al $8\\%$ anual compuesto. ¿En cuántos años completos supera los $\\$1{.}300{.}000$?",
         "$1{,}08^3\\approx1{,}2597$ y $1{,}08^4\\approx1{,}3605$: en $4$ años."),
        ("A", "Dos ofertas de sueldo: A parte en $\\$700{.}000$ y sube $\\$40{.}000$ por año; B parte en $\\$650{.}000$ y sube un $7\\%$ anual. ¿Cuál paga más en el año $5$?",
         "A: $700{.}000+5\\cdot40{.}000=\\$900{.}000$; B: $650{.}000\\cdot1{,}07^5\\approx\\$911{.}659$. Paga más la B."),
        ("A", "Una sustancia radiactiva pierde la mitad de su masa cada $30$ años. Si hay $80$ g, ¿cuánto queda en $90$ años? Escribe la forma recursiva por periodo de $30$ años.",
         "$m(t+1)-m(t)=-0{,}5\\cdot m(t)$; quedan $80\\cdot0{,}5^3=10$ g."),
    ]
    assert 80000 * Q(102, 100) ** 2 == 83232 and 1000 * Q(14, 10) ** 3 == 2744 and 20000 * Q(105, 100) ** 2 == 22050
    assert round(float(50000 * Q(97, 100) ** 4), 2) == 44264.64 and round(float(600000 * Q(104, 100) ** 3)) == 674918
    assert 2000 * Q(9, 10) ** 3 == 1458 and round(float(650000 * Q(107, 100) ** 5)) == 911659
    c.seccion("Problemas", S(6), "problema_rutinario",
              "Resuelve el problema usando el cambio porcentual constante y responde con una oración completa.", L, cols=1, cols_sol=1)

    # ---------------------------------------------------------------- teoría
    c.bloque(S(1), "Factor de cambio",
             "Aumentar o disminuir una cantidad en un porcentaje es lo mismo que \\textbf{multiplicarla por un número}, llamado factor de cambio. Si el factor es mayor que $1$ hay un aumento; si está entre $0$ y $1$ hay una disminución.",
             "\\text{aumento de }r\\%:\\ 1+\\dfrac{r}{100}\\qquad\\text{disminución de }r\\%:\\ 1-\\dfrac{r}{100}",
             [("Aumentar un $15\\%$:", "multiplicar por $\\ro{1{,}15}$. $\\$24{.}000\\cdot1{,}15=\\$27{.}600$."),
              ("Disminuir un $20\\%$:", "multiplicar por $\\ro{0{,}8}$. $\\$8{.}500\\cdot0{,}8=\\$6{.}800$."),
              ("Factor $0{,}93$:", "\\ro{disminución de un $7\\%$}.")],
             importante=["Un aumento del $20\\%$ seguido de una disminución del $20\\%$ \\textbf{no} deja la cantidad igual: $1{,}2\\cdot0{,}8=0{,}96$."], cols=3)
    c.bloque(S(2), "Cambio porcentual repetido",
             "Cuando una cantidad cambia el \\textbf{mismo porcentaje en cada periodo} (cada año, cada mes, cada hora), se multiplica por el mismo factor una y otra vez. Así aparece una potencia: el exponente es el número de periodos.",
             "f(t)=C\\cdot\\left(1+\\dfrac{r}{100}\\right)^t",
             [("$C=1{.}000$ crece un $10\\%$ anual.", "$f(1)=1{.}100$, $f(2)=1{.}210$, $f(3)=\\ro{1{.}331}$; en general $f(t)=1{.}000\\cdot1{,}1^t$."),
              ("$C=800$ disminuye un $25\\%$ por periodo.", "$f(t)=800\\cdot0{,}75^t$; $f(2)=\\ro{450}$.")],
             observacion=["$C$ es la cantidad inicial ($t=0$) y $r$ es el porcentaje de cambio, negativo si es disminución."])
    c.bloque(S(3), "Forma recursiva",
             "El cambio porcentual constante también se describe paso a paso: lo que cambia de un periodo al siguiente es siempre la misma fracción $a$ de la cantidad que había.",
             "f(t+1)-f(t)=a\\cdot f(t)\\quad\\Longleftrightarrow\\quad f(t+1)=(1+a)\\cdot f(t)",
             [("$f(t+1)-f(t)=0{,}05\\cdot f(t)$, $f(0)=200$.", "Factor $1{,}05$: $f(1)=210$, $f(2)=\\ro{220{,}5}$."),
              ("Valores $2{.}000$, $1{.}600$, $1{.}280$.", "Cada valor es $0{,}8$ del anterior: $f(t+1)-f(t)=\\ro{-0{,}2}\\cdot f(t)$, disminuye un $20\\%$.")])
    c.bloque(S(4), "Interés compuesto",
             "En el \\textbf{interés compuesto}, los intereses de cada periodo se suman al capital y también ganan intereses en el periodo siguiente. Es un cambio porcentual constante: el capital se multiplica por $1+\\dfrac{i}{100}$ en cada periodo.",
             "M=C\\cdot\\left(1+\\dfrac{i}{100}\\right)^t",
             [("$\\$100{.}000$ al $10\\%$ anual por $2$ años.", "$M=100{.}000\\cdot1{,}1^2=\\ro{\\$121{.}000}$."),
              ("Con interés simple serían", "$100{.}000+2\\cdot10{.}000=\\$120{.}000$: el compuesto gana $\\ro{\\$1{.}000}$ más.")],
             observacion=["En el interés simple se suma siempre lo mismo (cambio lineal); en el compuesto se multiplica siempre por lo mismo (cambio exponencial)."])
    c.bloque(S(5), "Crecimiento y decrecimiento exponencial",
             "La función $f(t)=C\\cdot b^t$, con $b>0$ y $b\\neq1$, modela el cambio porcentual constante. Si $b>1$ es un \\textbf{crecimiento exponencial}; si $0<b<1$ es un \\textbf{decrecimiento exponencial}. A la larga, un crecimiento exponencial supera a cualquier crecimiento lineal.",
             "f(t)=C\\cdot b^t\\qquad b>1:\\ \\text{crece}\\qquad 0<b<1:\\ \\text{decrece}",
             [("$f(t)=500\\cdot1{,}03^t$", "\\ro{crece} un $3\\%$ por periodo."),
              ("$f(t)=2{.}000\\cdot0{,}85^t$", "\\ro{decrece} un $15\\%$ por periodo.")],
             ilustracion="[[fig:2M-ALG-EXP-F001]]",
             importante=["En una tabla, el cambio lineal \\textbf{suma} siempre lo mismo y el cambio porcentual constante \\textbf{multiplica} siempre por lo mismo."])
    c.bloque(S(6), "Resolución de problemas", "",
             problemas=("Una ciudad de $50{.}000$ habitantes crece un $4\\%$ anual. ¿Cuántos habitantes tendrá en $3$ años?",
                        ["Se pide la población después de $3$ años.",
                         "Datos: $C=50{.}000$, crece un $4\\%$ anual (factor $1{,}04$), $t=3$.",
                         "$f(3)=50{.}000\\cdot1{,}04^3=56{.}243{,}2$.",
                         "La población aumentó, como se esperaba. Tendrá unos \\ro{$56{.}243$ habitantes}."]), n_ej=6)
    c.bloques[-1]["explicacion"] = ("Aplica los cuatro pasos: \\textbf{1)} identificar qué se pregunta, \\textbf{2)} identificar "
                                    "los datos útiles, \\textbf{3)} pensar una estrategia y llevarla a cabo, \\textbf{4)} comprobar la solución.")
    assert 50000 * Q(104, 100) ** 3 == Q(562432, 10)

    # ---------------------------------------------------------------- ítems
    s = S
    c.sm(s(1), "B", "Aumentar una cantidad en un $18\\%$ equivale a multiplicarla por:", "$1{,}18$",
         [("$0{,}18$", "calcula solo el aumento"), ("$18$", "no convierte el porcentaje"), ("$0{,}82$", "usa el factor de una disminución")])
    c.sm(s(1), "B", "El factor $0{,}65$ representa:", "una disminución de un $35\\%$",
         [("una disminución de un $65\\%$", "confunde lo que queda con lo que se quita"), ("un aumento de un $65\\%$", "confunde factor con porcentaje"),
          ("un aumento de un $35\\%$", "confunde aumento con disminución")])
    c.sm(s(1), "M", "Un precio sube un $20\\%$ y luego baja un $20\\%$. Respecto del precio inicial, el precio final:", "disminuyó un $4\\%$",
         [("no cambió", "suma los porcentajes"), ("aumentó un $4\\%$", "error de signo"), ("disminuyó un $40\\%$", "multiplica los porcentajes")])
    c.sm(s(2), "B", "Una cantidad de $1{.}000$ aumenta un $10\\%$ cada año. Al cabo de $2$ años vale:", "$1{.}210$",
         [("$1{.}200$", "aplica interés simple"), ("$1{.}020$", "suma $10$ cada año"), ("$1{.}100$", "aplica un solo periodo")])
    c.sm(s(2), "M", "¿Qué función modela una cantidad inicial de $600$ que disminuye un $5\\%$ por periodo?", "$f(t)=600\\cdot0{,}95^t$",
         [("$f(t)=600\\cdot0{,}05^t$", "usa el porcentaje como factor"), ("$f(t)=600-0{,}05t$", "modela un cambio lineal"),
          ("$f(t)=600\\cdot1{,}05^t$", "usa el factor de aumento")])
    c.sm(s(2), "A", "Una cantidad crece un $50\\%$ por periodo. ¿Después de cuántos periodos se multiplica por más de $3$?", "$3$",
         [("$2$", "$1{,}5^2=2{,}25$ no alcanza a $3$"), ("$6$", "divide $3$ por $0{,}5$"), ("$4$", "calcula $\\dfrac{3}{0{,}75}$")])
    c.sm(s(3), "B", "Si $f(t+1)=1{,}2\\cdot f(t)$ y $f(0)=50$, entonces $f(2)$ es:", "$72$",
         [("$60$", "aplica un solo periodo"), ("$70$", "suma $10$ por periodo"), ("$120$", "multiplica por $2{,}4$")])
    c.sm(s(3), "M", "Si $f(t+1)-f(t)=-0{,}3\\cdot f(t)$, la cantidad:", "disminuye un $30\\%$ por periodo",
         [("disminuye un $70\\%$ por periodo", "confunde el factor con el porcentaje"), ("aumenta un $30\\%$ por periodo", "ignora el signo"),
          ("disminuye $0{,}3$ unidades por periodo", "lo interpreta como cambio lineal")])
    c.sm(s(3), "A", "Los valores $400$, $440$, $484$ cambian en un porcentaje constante. ¿Cuál es el valor siguiente?", "$532{,}4$",
         [("$528$", "suma $44$ otra vez"), ("$524$", "suma $40$"), ("$580{,}8$", "multiplica por $1{,}2$")])
    c.sm(s(4), "B", "$\\$200{.}000$ al $5\\%$ anual de interés compuesto durante $2$ años producen un monto de:", "$\\$220{.}500$",
         [("$\\$220{.}000$", "usa interés simple"), ("$\\$210{.}000$", "calcula un solo año"), ("$\\$400{.}000$", "multiplica por $2$")])
    c.sm(s(4), "M", "Un capital de $\\$500{.}000$ se convirtió en $\\$605{.}000$ en $2$ años con interés compuesto anual. La tasa fue:", "$10\\%$",
         [("$21\\%$", "da el aumento total"), ("$10{,}5\\%$", "divide el aumento total por $2$"), ("$5\\%$", "divide la tasa por $2$")])
    c.sm(s(4), "A", "¿Cuánto hay que depositar hoy al $10\\%$ anual compuesto para tener $\\$121{.}000$ en $2$ años?", "$\\$100{.}000$",
         [("$\\$98{.}010$", "resta el $10\\%$ dos veces"), ("$\\$101{.}000$", "resta $20{.}000$"), ("$\\$146{.}410$", "aplica el interés en vez de deshacerlo")])
    c.sm(s(5), "B", "¿Cuál de las siguientes funciones representa un decrecimiento exponencial?", "$f(t)=300\\cdot0{,}9^t$",
         [("$f(t)=300\\cdot1{,}09^t$", "el factor es mayor que $1$"), ("$f(t)=300-9t$", "es un decrecimiento lineal"), ("$f(t)=0{,}9\\cdot300^t$", "intercambia la base y el coeficiente")])
    c.sm(s(5), "M", "¿Cuál tabla ($t=0,1,2,3$) muestra un cambio porcentual constante?", "$100;\\ 150;\\ 225;\\ 337{,}5$",
         [("$100;\\ 150;\\ 200;\\ 250$", "suma $50$: cambio lineal"), ("$100;\\ 90;\\ 80;\\ 70$", "resta $10$: cambio lineal"),
          ("$100;\\ 200;\\ 300;\\ 400$", "suma $100$: cambio lineal")])
    c.sm(s(5), "A", "Una sustancia pierde la mitad de su masa cada $5$ horas. ¿Qué fracción queda después de $15$ horas?", "$\\dfrac{1}{8}$",
         [("$\\dfrac{1}{3}$", "divide por el número de periodos"), ("$\\dfrac{1}{6}$", "multiplica $2$ por $3$"), ("$\\dfrac{1}{2}$", "aplica un solo periodo")])
    c.sm(s(6), "M", "Una población de $10{.}000$ crece un $3\\%$ anual. ¿Cuántos habitantes tendrá en $2$ años?", "$10{.}609$",
         [("$10{.}600$", "usa interés simple"), ("$10{.}300$", "calcula un solo año"), ("$10{.}006$", "suma $3$ habitantes por año")])
    c.sm(s(6), "A", "Un auto de $\\$10{.}000{.}000$ se deprecia un $20\\%$ anual. ¿Cuánto vale a los $3$ años?", "$\\$5{.}120{.}000$",
         [("$\\$4{.}000{.}000$", "resta el $20\\%$ del valor inicial cada año"), ("$\\$4{.}880{.}000$", "calcula lo que perdió"),
          ("$\\$8{.}000{.}000$", "aplica un solo año")])

    c.vf(s(1), "B", "Disminuir un $30\\%$ es multiplicar por $0{,}7$.", True, "Queda el $70\\%$ de la cantidad.")
    c.vf(s(1), "M", "Aumentar un $10\\%$ dos veces es lo mismo que aumentar un $20\\%$.", False, "$1{,}1^2=1{,}21$: es un $21\\%$.")
    c.vf(s(2), "B", "Si una cantidad de $500$ aumenta un $20\\%$ por año, a los $2$ años vale $720$.", True, "$500\\cdot1{,}2^2=720$.")
    c.vf(s(2), "M", "En $f(t)=C\\cdot(1+r)^t$, $C$ es el valor de la cantidad cuando $t=1$.", False, "$C$ es el valor inicial, cuando $t=0$.")
    c.vf(s(3), "M", "$f(t+1)-f(t)=0{,}06\\cdot f(t)$ describe un aumento del $6\\%$ por periodo.", True, "Equivale a $f(t+1)=1{,}06\\cdot f(t)$.")
    c.vf(s(3), "A", "Si $f(t+1)=0{,}8\\cdot f(t)$, entonces $f(t+1)-f(t)=0{,}2\\cdot f(t)$.", False, "$f(t+1)-f(t)=-0{,}2\\cdot f(t)$: disminuye.")
    c.vf(s(4), "B", "Con interés compuesto, los intereses también ganan intereses.", True, "Se suman al capital en cada periodo.")
    c.vf(s(4), "M", "Con la misma tasa y el mismo plazo, el interés simple produce más que el compuesto.", False,
         "Para más de un periodo el compuesto produce más.")
    c.vf(s(5), "B", "$f(t)=1{.}000\\cdot1{,}05^t$ representa un crecimiento exponencial.", True, "La base $1{,}05$ es mayor que $1$.")
    c.vf(s(5), "M", "La tabla $10;\\ 20;\\ 30;\\ 40$ muestra un cambio porcentual constante.", False, "Suma $10$ cada vez: es un cambio lineal.")
    c.vf(s(6), "A", "Si los precios suben un $5\\%$ anual, en $2$ años un producto de $\\$10{.}000$ costará $\\$11{.}025$.", True,
         "$10{.}000\\cdot1{,}05^2=11{.}025$.")
    c.vf(s(6), "M", "Una cantidad que se reduce a la mitad cada año, a los $2$ años vale cero.", False, "Vale la cuarta parte: $\\left(\\dfrac{1}{2}\\right)^2=\\dfrac{1}{4}$.")

    c.tp(s(1), "B", "Une cada cambio porcentual con su factor.",
         [("aumento de $25\\%$", "$1{,}25$"), ("disminución de $25\\%$", "$0{,}75$"), ("aumento de $5\\%$", "$1{,}05$"),
          ("disminución de $5\\%$", "$0{,}95$"), ("aumento de $100\\%$", "$2$")],
         ["$0{,}25$", "$1{,}5$"])
    c.tp(s(3), "M", "Une cada forma recursiva con su fórmula.",
         [("$f(t+1)=1{,}1\\cdot f(t)$, $f(0)=50$", "$f(t)=50\\cdot1{,}1^t$"), ("$f(t+1)-f(t)=-0{,}1\\cdot f(t)$, $f(0)=50$", "$f(t)=50\\cdot0{,}9^t$"),
          ("$f(t+1)=2\\cdot f(t)$, $f(0)=50$", "$f(t)=50\\cdot2^t$"), ("$f(t+1)-f(t)=0{,}5\\cdot f(t)$, $f(0)=50$", "$f(t)=50\\cdot1{,}5^t$")],
         ["$f(t)=50\\cdot0{,}1^t$", "$f(t)=50+2t$"])

    ficha = {"numero": 1, "titulo": "Cambio porcentual constante",
             "oa": {"numero": "6",
                    "texto": "Explicar el cambio porcentual constante en intervalos de tiempo:\\begin{itemize}\\item por medio de situaciones de la vida real y de otras asignaturas;\\item identificándolo con el interés compuesto;\\item representándolo de forma concreta, pictórica y simbólica, de manera manual y/o con software educativo;\\item expresándolo en forma recursiva $f(t+1)-f(t)=a\\cdot f(t)$;\\item resolviendo problemas de la vida diaria y de otras asignaturas.\\end{itemize}"},
             "objetivo": "Explicar el cambio porcentual constante como una multiplicación repetida por el mismo factor, y usarlo para modelar crecimiento y decrecimiento.",
             "indicadores": ["Expresan aumentos y disminuciones porcentuales como un factor de cambio.",
                             "Calculan el valor de una cantidad después de varios cambios porcentuales iguales.",
                             "Expresan el cambio porcentual constante en forma recursiva y con una fórmula.",
                             "Identifican el interés compuesto como un cambio porcentual constante y lo comparan con el interés simple.",
                             "Distinguen crecimiento y decrecimiento exponencial de un cambio lineal en tablas y fórmulas.",
                             "Resuelven problemas de la vida diaria y de otras asignaturas."],
             "definicion": "Una cantidad tiene un \\textbf{cambio porcentual constante} si en cada intervalo de tiempo cambia el mismo porcentaje $r$. Entonces se multiplica siempre por el mismo factor $1+\\dfrac{r}{100}$:\\[f(t)=C\\cdot\\left(1+\\dfrac{r}{100}\\right)^t\\]",
             "ejemplo": "$\\$100{.}000$ que crecen un $10\\%$ anual: $f(t)=100{.}000\\cdot1{,}1^t$, y a los $2$ años hay $\\$121{.}000$.",
             "figuras": []}
    extra_exp(c, s)
    c.escribir(ficha)


# ====================================================================================== ÍTEMS ADICIONALES (meta: ~58 por contenido)
def extra_inv(c, s):
    c.sm(s(1), "B", "Una máquina multiplica por $5$. Su máquina inversa:", "divide por $5$", [("multiplica por $-5$", "confunde inverso aditivo"), ("resta $5$", "deshace otra operación"), ("suma $5$", "deshace otra operación")])
    c.sm(s(1), "M", "Una máquina resta $3$ y luego divide por $2$. Si salió $7$, ¿qué número entró?", "$17$", [("$11$", "invierte las operaciones pero no el orden"), ("$2$", "aplica la máquina directa"), ("$20$", "invierte el orden pero no las operaciones")])
    c.sm(s(1), "A", "La máquina «eleva al cuadrado y suma $1$» (para $x\\ge0$) tiene como inversa:", "resta $1$ y extrae la raíz cuadrada", [("extrae la raíz cuadrada y resta $1$", "no invierte el orden"), ("eleva al cuadrado y resta $1$", "no invierte la potencia"), ("divide por $2$ y resta $1$", "confunde cuadrado con doble")])
    c.sm(s(2), "B", "Si $f=\\{(1,4),(2,7),(3,10)\\}$, entonces $f^{-1}(7)$ es:", "$2$", [("$22$", "calcula $f(7)$"), ("$\\dfrac{1}{7}$", "confunde con el recíproco"), ("$10$", "lee otra fila")])
    c.sm(s(2), "M", "Si $f(x)=2x-1$, ¿qué par pertenece a $f^{-1}$?", "$(5,3)$", [("$(3,5)$", "es un par de $f$"), ("$(5,9)$", "evalúa $f(5)$"), ("$(1,-1)$", "error de signo")])
    c.sm(s(2), "A", "Si $f$ es afín, $f(0)=6$ y $f^{-1}(4)=-2$, entonces $f(x)$ es:", "$x+6$", [("$-x+6$", "error de signo en la pendiente"), ("$2x+6$", "calcula mal la pendiente"), ("$x+4$", "usa $4$ como coeficiente de posición")])
    c.sm(s(3), "B", "El gráfico de $f^{-1}$ es simétrico al de $f$ respecto de:", "la recta $y=x$", [("el eje $X$", "confunde con $-f$"), ("el eje $Y$", "confunde con $f(-x)$"), ("el origen", "confunde con $-f(-x)$")])
    c.sm(s(3), "M", "Si $(3,-1)$ está en el gráfico de $f$, en el de $f^{-1}$ está:", "$(-1,3)$", [("$(3,1)$", "refleja en el eje $X$"), ("$(-3,-1)$", "refleja en el eje $Y$"), ("$(1,-3)$", "cambia los signos")])
    c.sm(s(3), "A", "Los gráficos de $f(x)=2x-3$ y de su inversa se cortan en:", "$(3,3)$", [("$(0,-3)$", "da el corte de $f$ con el eje $Y$"), ("$\\left(\\dfrac{3}{2},0\\right)$", "da el corte de $f$ con el eje $X$"), ("$(-3,-3)$", "error de signo")])
    c.sm(s(4), "B", "La inversa de $f(x)=x+7$ es:", "$f^{-1}(x)=x-7$", [("$f^{-1}(x)=x+7$", "no invierte"), ("$f^{-1}(x)=7-x$", "error de signo"), ("$f^{-1}(x)=\\dfrac{x}{7}$", "confunde suma con producto")])
    c.sm(s(4), "M", "La inversa de $f(x)=4x-8$ es:", "$f^{-1}(x)=\\dfrac{x+8}{4}$", [("$f^{-1}(x)=\\dfrac{x-8}{4}$", "no cambia el signo"), ("$f^{-1}(x)=4x+8$", "no invierte el producto"), ("$f^{-1}(x)=\\dfrac{x}{4}+8$", "divide solo la $x$")])
    c.sm(s(4), "M", "La inversa de $f(x)=-3x+6$ es:", "$f^{-1}(x)=\\dfrac{6-x}{3}$", [("$f^{-1}(x)=\\dfrac{x-6}{3}$", "pierde el signo de la pendiente"), ("$f^{-1}(x)=-3x-6$", "no invierte"), ("$f^{-1}(x)=-\\dfrac{x+6}{3}$", "error de signo en el $6$")])
    c.sm(s(4), "A", "La inversa de $f(x)=\\dfrac{2x+1}{3}$ es:", "$f^{-1}(x)=\\dfrac{3x-1}{2}$", [("$f^{-1}(x)=\\dfrac{3x+1}{2}$", "error de signo"), ("$f^{-1}(x)=\\dfrac{2x-1}{3}$", "solo cambia el signo"), ("$f^{-1}(x)=\\dfrac{3}{2x+1}$", "confunde con el recíproco")])
    c.sm(s(5), "B", "Para comprobar que $g$ es la inversa de $f$ basta verificar que:", "$f(g(x))=x$ y $g(f(x))=x$", [("$f(x)\\cdot g(x)=1$", "confunde con el recíproco"), ("$f(x)+g(x)=0$", "confunde con el opuesto"), ("$f(0)=g(0)$", "compara un solo valor")])
    c.sm(s(5), "M", "¿Cuál par de funciones son inversas entre sí?", "$f(x)=2x+3$ y $g(x)=\\dfrac{x-3}{2}$", [("$f(x)=2x+3$ y $g(x)=\\dfrac{x+3}{2}$", "no cambia el signo"), ("$f(x)=2x+3$ y $g(x)=-2x-3$", "confunde con la opuesta"), ("$f(x)=2x+3$ y $g(x)=\\dfrac{1}{2x+3}$", "confunde con el recíproco")])
    c.sm(s(5), "A", "Si $f(x)=3x-2$ y $g(x)=\\dfrac{x+2}{3}$, entonces $f(g(5))$ es:", "$5$", [("$13$", "calcula $f(5)$"), ("$\\dfrac{7}{3}$", "calcula $g(5)$"), ("$15$", "multiplica")])
    c.sm(s(6), "B", "La inversa de $f(x)=x^2$, con $x\\ge0$, es:", "$f^{-1}(x)=\\sqrt{x}$", [("$f^{-1}(x)=x^2$", "no invierte"), ("$f^{-1}(x)=-\\sqrt{x}$", "toma la otra rama"), ("$f^{-1}(x)=\\dfrac{1}{x^2}$", "confunde con el recíproco")])
    c.sm(s(6), "M", "$f(x)=x^2$, definida en $\\mathbb{R}$, no tiene inversa porque:", "no es inyectiva", [("no es continua", "es continua"), ("su dominio no es $\\mathbb{R}$", "sí lo es"), ("no pasa por el origen", "sí pasa")])
    c.sm(s(6), "A", "La inversa de $f(x)=x^2+1$, con $x\\ge0$, es:", "$f^{-1}(x)=\\sqrt{x-1}$", [("$f^{-1}(x)=\\sqrt{x}-1$", "no invierte el orden"), ("$f^{-1}(x)=\\sqrt{x+1}$", "error de signo"), ("$f^{-1}(x)=(x-1)^2$", "no invierte la potencia")])
    c.sm(s(7), "M", "Un taxi cobra $C(d)=500+300d$ pesos por $d$ km. La función inversa entrega:", "la distancia según el costo: $d=\\dfrac{C-500}{300}$", [("el costo según la distancia", "describe $C$"), ("$d=\\dfrac{C+500}{300}$", "error de signo"), ("$d=300C+500$", "no invierte")])
    c.sm(s(7), "A", "Para pasar de $^\\circ$C a $^\\circ$F se usa $F=\\dfrac{9}{5}C+32$. La inversa es:", "$C=\\dfrac{5}{9}(F-32)$", [("$C=\\dfrac{5}{9}F-32$", "no invierte el orden"), ("$C=\\dfrac{9}{5}(F-32)$", "no invierte la fracción"), ("$C=\\dfrac{5}{9}(F+32)$", "error de signo")])
    c.sm(s(8), "B", "Si $f(x)=3x+1$, la imagen de $2$ es:", "$7$", [("$\\dfrac{1}{3}$", "calcula la preimagen"), ("$5$", "suma"), ("$6$", "olvida sumar $1$")])
    c.sm(s(8), "M", "Si $f(x)=3x+1$, la preimagen de $10$ es:", "$3$", [("$31$", "calcula la imagen"), ("$\\dfrac{11}{3}$", "error de signo"), ("$\\dfrac{10}{3}$", "olvida restar $1$")])
    c.vf(s(8), "M", "La preimagen de $y$ por $f$ es la imagen de $y$ por $f^{-1}$.", True, "$f^{-1}(y)=x$ si y solo si $f(x)=y$.")
    c.vf(s(3), "B", "Toda función tiene inversa.", False, "Solo las biyectivas; por ejemplo, $x^2$ en $\\mathbb{R}$ no la tiene.")
    c.tp(s(4), "B", "Relaciona cada función con su inversa.", [("$x+2$", "$x-2$"), ("$2x$", "$\\dfrac{x}{2}$"), ("$x-5$", "$x+5$"), ("$3x+1$", "$\\dfrac{x-1}{3}$")], ["$-2x$"])
    c.tp(s(8), "M", "Si $f(x)=2x-4$, relaciona cada expresión con su valor.", [("$f(3)$", "$2$"), ("$f(0)$", "$-4$"), ("$f^{-1}(6)$", "$5$"), ("$f^{-1}(-2)$", "$1$")], ["$8$"])


def extra_exp(c, s):
    c.sm(s(1), "B", "Un aumento del $15\\%$ corresponde al factor:", "$1{,}15$", [("$0{,}15$", "usa solo el porcentaje"), ("$1{,}5$", "corre la coma"), ("$0{,}85$", "confunde aumento con disminución")])
    c.sm(s(1), "B", "Una disminución del $8\\%$ corresponde al factor:", "$0{,}92$", [("$1{,}08$", "confunde disminución con aumento"), ("$0{,}08$", "usa solo el porcentaje"), ("$0{,}8$", "corre la coma")])
    c.sm(s(1), "M", "El factor $0{,}75$ corresponde a:", "una disminución del $25\\%$", [("un aumento del $75\\%$", "lee el factor como porcentaje"), ("una disminución del $75\\%$", "lee el factor como porcentaje"), ("un aumento del $25\\%$", "confunde el sentido")])
    c.sm(s(1), "M", "El factor $1{,}04$ corresponde a:", "un aumento del $4\\%$", [("un aumento del $104\\%$", "lee el factor como porcentaje"), ("un aumento del $40\\%$", "corre la coma"), ("una disminución del $4\\%$", "confunde el sentido")])
    c.sm(s(2), "M", "Un precio de $\\$10{.}000$ sube un $10\\%$ dos veces seguidas. El precio final es:", "$\\$12{.}100$", [("$\\$12{.}000$", "suma los porcentajes"), ("$\\$11{.}000$", "aplica una sola vez"), ("$\\$13{.}310$", "aplica tres veces")])
    c.sm(s(2), "M", "Subir un $20\\%$ y luego bajar un $20\\%$ equivale a:", "bajar un $4\\%$", [("no cambiar", "suma los porcentajes"), ("subir un $4\\%$", "error de sentido"), ("bajar un $40\\%$", "suma los cambios")])
    c.sm(s(2), "A", "Tres aumentos sucesivos del $10\\%$ equivalen a un aumento de:", "$33{,}1\\%$", [("$30\\%$", "suma los porcentajes"), ("$133{,}1\\%$", "lee el factor como porcentaje"), ("$13{,}31\\%$", "corre la coma")])
    c.sm(s(3), "B", "Si $P_{n+1}=1{,}05\\cdot P_n$ y $P_0=200$, entonces $P_1$ es:", "$210$", [("$205$", "suma $5$"), ("$10$", "calcula solo el aumento"), ("$250$", "suma el $25\\%$")])
    c.sm(s(3), "M", "La forma recursiva de una población que disminuye un $3\\%$ por año es:", "$P_{n+1}=0{,}97\\cdot P_n$", [("$P_{n+1}=1{,}03\\cdot P_n$", "confunde el sentido"), ("$P_{n+1}=P_n-3$", "cambio lineal"), ("$P_{n+1}=0{,}03\\cdot P_n$", "usa solo el porcentaje")])
    c.sm(s(3), "A", "Si $P_{n+1}=1{,}2\\cdot P_n$ y $P_2=144$, entonces $P_0$ es:", "$100$", [("$120$", "retrocede un solo paso"), ("$172{,}8$", "avanza en vez de retroceder"), ("$96$", "resta el $20\\%$ dos veces")])
    c.sm(s(4), "B", "Un capital de $\\$100{.}000$ al $5\\%$ anual compuesto, durante $2$ años, se convierte en:", "$\\$110{.}250$", [("$\\$110{.}000$", "usa interés simple"), ("$\\$105{.}000$", "aplica un solo año"), ("$\\$100{.}250$", "suma solo los intereses del interés")])
    c.sm(s(4), "M", "La fórmula del capital final con interés compuesto es:", "$C=C_0(1+i)^n$", [("$C=C_0(1+i\\cdot n)$", "es interés simple"), ("$C=C_0\\cdot i^n$", "olvida el $1$"), ("$C=C_0+i^n$", "suma en vez de multiplicar")])
    c.sm(s(4), "M", "$\\$500{.}000$ al $2\\%$ mensual compuesto durante $3$ meses se convierten en:", "$\\$530{.}604$", [("$\\$530{.}000$", "usa interés simple"), ("$\\$510{.}000$", "aplica un solo mes"), ("$\\$520{.}200$", "aplica dos meses")])
    c.sm(s(4), "A", "Un capital pasa de $\\$200{.}000$ a $\\$242{.}000$ en $2$ años con interés compuesto. La tasa anual es:", "$10\\%$", [("$21\\%$", "da el aumento total"), ("$10{,}5\\%$", "divide el aumento total por $2$"), ("$42\\%$", "usa la diferencia en miles")])
    c.sm(s(5), "B", "La función $f(t)=300\\cdot1{,}2^t$ representa:", "un crecimiento del $20\\%$ por período", [("un decrecimiento del $20\\%$ por período", "confunde el sentido"), ("un crecimiento del $120\\%$ por período", "lee el factor como porcentaje"), ("un crecimiento de $1{,}2$ unidades por período", "confunde con crecimiento lineal")])
    c.sm(s(5), "M", "Si $f(t)=5{.}000\\cdot0{,}9^t$, entonces $f(2)$ es:", "$4{.}050$", [("$4{.}000$", "resta el $20\\%$"), ("$4{.}500$", "aplica un solo período"), ("$5{.}000$", "no aplica el cambio")])
    c.sm(s(5), "M", "¿Cuál función representa un decrecimiento exponencial?", "$f(t)=800\\cdot0{,}85^t$", [("$f(t)=800\\cdot1{,}15^t$", "es crecimiento"), ("$f(t)=800-0{,}85t$", "es decrecimiento lineal"), ("$f(t)=0{,}85\\cdot800t$", "es lineal")])
    c.sm(s(5), "A", "Una población de bacterias se duplica cada hora. Si hay $50$, después de $5$ horas hay:", "$1{.}600$", [("$500$", "multiplica $50\\cdot2\\cdot5$"), ("$3{.}200$", "cuenta $6$ duplicaciones"), ("$800$", "cuenta $4$ duplicaciones")])
    c.sm(s(6), "M", "Un auto de $\\$10{.}000{.}000$ se deprecia un $15\\%$ anual. Después de $2$ años vale:", "$\\$7{.}225{.}000$", [("$\\$7{.}000{.}000$", "resta el $30\\%$"), ("$\\$8{.}500{.}000$", "aplica un solo año"), ("$\\$7{.}500{.}000$", "resta el $25\\%$")])
    c.sm(s(6), "M", "Una ciudad de $80{.}000$ habitantes crece un $2\\%$ anual. El modelo es:", "$P(t)=80{.}000\\cdot1{,}02^t$", [("$P(t)=80{.}000\\cdot0{,}02^t$", "olvida el $1$"), ("$P(t)=80{.}000+0{,}02t$", "modelo lineal"), ("$P(t)=80{.}000\\cdot1{,}2^t$", "usa el $20\\%$")])
    c.sm(s(6), "A", "Un medicamento se elimina un $20\\%$ por hora. ¿Después de cuántas horas completas queda menos de la mitad?", "$4$", [("$3$", "$0{,}8^3=0{,}512$ aún supera la mitad"), ("$2{,}5$", "divide $50$ entre $20$"), ("$5$", "piensa en eliminación lineal del $100\\%$")])
    c.vf(s(1), "B", "Un factor de cambio mayor que $1$ indica un aumento.", True, "Se multiplica por más que $1$.")
    c.vf(s(2), "M", "Subir un $10\\%$ y luego bajar un $10\\%$ deja el precio igual.", False, "$1{,}1\\cdot0{,}9=0{,}99$: baja un $1\\%$.")
    c.vf(s(4), "M", "Con interés compuesto, los intereses también generan intereses.", True, "Se suman al capital cada período.")
    c.vf(s(5), "M", "En $f(t)=a\\cdot b^t$ con $a>0$ y $0<b<1$ hay crecimiento.", False, "Hay decrecimiento.")
    c.tp(s(1), "B", "Relaciona cada cambio con su factor.", [("aumento del $5\\%$", "$1{,}05$"), ("disminución del $5\\%$", "$0{,}95$"), ("aumento del $50\\%$", "$1{,}5$"), ("disminución del $50\\%$", "$0{,}5$")], ["$0{,}05$"])
    c.tp(s(5), "M", "Relaciona cada modelo con su descripción.", [("$100\\cdot1{,}1^t$", "crece un $10\\%$ por período"), ("$100\\cdot0{,}9^t$", "decrece un $10\\%$ por período"), ("$100\\cdot2^t$", "se duplica cada período"), ("$100\\cdot0{,}5^t$", "se reduce a la mitad cada período")], ["crece $10$ unidades por período"])


if __name__ == "__main__":
    funcion_inversa()
    cambio_porcentual()
