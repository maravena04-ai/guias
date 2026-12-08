"""7B-EST-PROB · Probabilidad: ejercicios con ruletas, urnas y gráficos de resultados."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as Q

from comun import NOMBRES, enun, plantilla, ro, sol
from datos_comun import N, PC, barras, fr, ruleta, urna

COL = [("R", "rojo", "roja"), ("A", "azul", "azul"), ("V", "verde", "verde"), ("M", "morado", "morada")]


def dat_urna(r, k=3, tot=(6, 12)):
    for _ in range(100):
        ns = [r.randint(1, 5) for _ in range(k)]
        if tot[0] <= sum(ns) <= tot[1]:
            return [(COL[i][0], ns[i], COL[i][1]) for i in range(k)], ns
    return None


def ley(cuentas):
    nombres = {c[0]: c[2] for c in COL}
    return ", ".join(f"{l} = {nombres[l]}" for l, _, _ in cuentas)


def dat_ruleta(r):
    k = r.choice([4, 6, 8])
    nums = [r.randint(1, 4) for _ in range(k)]
    return nums


# ================================================================== 01 · Experimentos, espacio muestral y eventos
@plantilla("Espacio muestral de una ruleta", "Escribe el espacio muestral de la ruleta y el evento pedido.", habilidad="Representar")
def p01_ruleta(r, F, dif):
    nums = list(range(1, r.choice([5, 7, 9])))
    m = F(ruleta(nums))
    par = [x for x in nums if x % 2 == 0]
    return {"enunciado": enun("Se gira la ruleta y se anota el número donde se detiene la flecha.", m, ["Escribe el espacio muestral.",
            "Escribe el evento «sale un número par».", "¿Es un experimento aleatorio? ¿Por qué?"]),
            "solucion": sol(f"$\\Omega=\\{{{ro(', '.join(map(str, nums)))}\\}}$", f"$\\{{{ro(', '.join(map(str, par)))}\\}}$",
                            f"{ro('sí')}: no se puede saber el resultado antes de girarla"), "dificultad": "B"}


@plantilla("Eventos en una urna", "Escribe los resultados posibles al sacar una bolita y clasifica los eventos.", habilidad="Argumentar")
def p01_urna(r, F, dif):
    d = dat_urna(r, k=r.choice([2, 3]))
    if not d:
        return None
    cuentas, ns = d
    tz, _ = urna(cuentas)
    m = F(tz)
    nombres = {c[0]: c[2] for c in COL}
    falta = [c for c in COL if c[0] not in {x[0] for x in cuentas}][0][2]
    return {"enunciado": enun(f"Se saca una bolita de la urna sin mirar ({ley(cuentas)}).", m, ["¿Cuáles son los colores posibles?",
            f"¿El evento «sale {falta}» es posible, imposible o seguro?", "Nombra un evento seguro."]),
            "solucion": sol(ro(", ".join(nombres[l] for l, _, _ in cuentas)), ro("imposible"),
                            f"por ejemplo, {ro('«sale una bolita de color ' + ' o '.join(nombres[l] for l, _, _ in cuentas) + '»')}"),
            "dificultad": "B"}


@plantilla("Espacio muestral de dos ruletas", "Escribe todos los resultados posibles de girar las dos ruletas.", habilidad="Representar")
def p01_dos(r, F, dif):
    a = list(range(1, r.choice([3, 4]) + 1))
    b = r.sample(["A", "B", "C"], r.choice([2, 3]))
    import est
    t1, t2 = ruleta(a), ruleta(b)
    c1, c2 = t1.split("\n", 1)[1].rsplit("\n", 1)[0], t2.split("\n", 1)[1].rsplit("\n", 1)[0]
    m = F(est.tikz([c1, "\\begin{scope}[shift={(3.4,0)}]", c2, "\\end{scope}"]))
    res = [f"({x},{y})" for x in a for y in sorted(b)]
    return {"enunciado": enun("Se giran las dos ruletas: la primera da un número y la segunda una letra.", m, ["Escribe el espacio muestral.", "¿Cuántos resultados tiene?"]),
            "solucion": sol(f"$\\{{{ro(', '.join(res))}\\}}$", f"${ro(len(res))}$"), "dificultad": "M"}


# ================================================================== 02 · Probabilidad experimental
def exp_dado(r):
    n = r.choice([30, 40, 50, 60])
    for _ in range(300):
        fs = [r.randint(3, 14) for _ in range(6)]
        if sum(fs) == n:
            return n, fs
    return None


@plantilla("Frecuencia relativa de un experimento", "Usa el gráfico de resultados para calcular la probabilidad experimental.", habilidad="Resolver problemas")
def p02_dado(r, F, dif):
    d = exp_dado(r)
    if not d:
        return None
    n, fs = d
    m = F(barras([str(i) for i in range(1, 7)], fs, 2, ty="Veces", tx="Resultado del dado"))
    k = r.randint(1, 6)
    return {"enunciado": enun(f"Se lanzó un dado ${n}$ veces. El gráfico muestra cuántas veces salió cada número.", m, [f"¿Cuál es la probabilidad experimental de obtener ${k}$?",
            "Exprésala como porcentaje."]),
            "solucion": sol(f"$\\dfrac{{{fs[k - 1]}}}{{{n}}}$", f"${ro(PC(Q(100 * fs[k - 1], n), 1))}$"), "dificultad": "B" if dif == "B" else "M"}


@plantilla("Moneda lanzada muchas veces", "Lee el gráfico y compara la probabilidad experimental con la teórica.", habilidad="Argumentar")
def p02_moneda(r, F, dif):
    n = r.choice([20, 40, 50])
    c = r.choice([x for x in range(n // 2 - 6, n // 2 + 7, 2) if x != n // 2])
    m = F(barras(["Cara", "Sello"], [c, n - c], 2, ty="Veces"))
    return {"enunciado": enun(f"Una moneda se lanzó ${n}$ veces.", m, ["¿Cuál fue la probabilidad experimental de obtener cara?", "¿Cuál es la probabilidad teórica?",
            "¿Por qué no coinciden? ¿Qué pasaría con muchos más lanzamientos?"]),
            "solucion": sol(f"$\\dfrac{{{c}}}{{{n}}}={ro(PC(Q(100 * c, n)))}$", f"${ro('50\\%')}$",
                            "por azar; con muchos lanzamientos la frecuencia relativa se acerca a la teórica"), "dificultad": "M"}


@plantilla("Estimar con la frecuencia", "Usa los resultados del gráfico para estimar cuántas veces ocurrirá en más intentos.", habilidad="Resolver problemas")
def p02_estimar(r, F, dif):
    n = r.choice([20, 25, 50])
    ok = r.choice([x for x in range(2, n, 1) if (x * 100) % n == 0])
    m = F(barras(["Encesta", "Falla"], [ok, n - ok], 5 if n >= 25 else 2, ty="Lanzamientos"))
    N2 = r.choice([100, 200, 300])
    return {"enunciado": enun(f"Una basquetbolista registró ${n}$ lanzamientos.", m, ["¿Cuál es su probabilidad experimental de encestar?",
            f"¿Cuántas veces se espera que enceste en ${N2}$ lanzamientos?"]),
            "solucion": sol(f"$\\dfrac{{{ok}}}{{{n}}}={ro(PC(Q(100 * ok, n)))}$", f"${ro(N(Q(ok * N2, n)))}$"), "dificultad": "M"}


# ================================================================== 04 · Probabilidad como fracción, decimal y porcentaje
@plantilla("Probabilidad en una urna", "Calcula la probabilidad pedida y exprésala como fracción, decimal y porcentaje.", actividad="practica",
           habilidad="Resolver problemas")
def p04_urna(r, F, dif):
    for _ in range(50):
        d = dat_urna(r, tot=(4, 10))
        if d and 100 % sum(d[1]) == 0 or (d and sum(d[1]) in (4, 5, 8, 10)):
            break
    cuentas, ns = d
    tz, _ = urna(cuentas)
    m = F(tz)
    i = r.randrange(len(ns))
    p = Q(ns[i], sum(ns))
    nombre = COL[i][2]
    return {"enunciado": enun(f"Se saca una bolita al azar ({ley(cuentas)}). ¿Cuál es la probabilidad de que sea {nombre}?", m),
            "solucion": f"$\\dfrac{{{ns[i]}}}{{{sum(ns)}}}={ro(fr(p))}={ro(N(p, 3))}={ro(PC(100 * p, 1))}$", "dificultad": "B" if dif == "B" else "M"}


@plantilla("Probabilidad en una ruleta", "Calcula las probabilidades pedidas en la ruleta.", actividad="practica", habilidad="Resolver problemas")
def p04_ruleta(r, F, dif):
    k = r.choice([4, 5, 8, 10])
    nums = [r.randint(1, 3) for _ in range(k)]
    m = F(ruleta(nums))
    v = r.choice(sorted(set(nums)))
    c = nums.count(v)
    return {"enunciado": enun(f"La ruleta tiene ${k}$ sectores iguales.", m, [f"¿Cuál es la probabilidad de que salga ${v}$?", "Exprésala como decimal y como porcentaje.",
            "¿Qué número es más probable?"]),
            "solucion": sol(f"$\\dfrac{{{c}}}{{{k}}}={ro(fr(Q(c, k)))}$", f"${ro(N(Q(c, k), 3))}={ro(PC(Q(100 * c, k), 1))}$",
                            ro(", ".join(str(x) for x in sorted(set(nums)) if nums.count(x) == max(nums.count(y) for y in nums)))),
            "dificultad": "M"}


@plantilla("Compara dos urnas", "Decide de qué urna conviene sacar para tener más probabilidad de éxito.", habilidad="Argumentar")
def p04_compara(r, F, dif):
    a1, b1 = r.randint(1, 4), r.randint(1, 5)
    a2, b2 = r.randint(1, 4), r.randint(1, 5)
    if Q(a1, a1 + b1) == Q(a2, a2 + b2):
        return None
    import est
    t1, _ = urna([("R", a1, "rojo"), ("A", b1, "azul")])
    t2, _ = urna([("R", a2, "rojo"), ("A", b2, "azul")])
    c1, c2 = t1.split("\n", 1)[1].rsplit("\n", 1)[0], t2.split("\n", 1)[1].rsplit("\n", 1)[0]
    m = F(est.tikz(["\\node[font=\\bfseries] at (0,2.3) {Urna 1};", c1, "\\begin{scope}[shift={(4,0)}]", "\\node[font=\\bfseries] at (0,2.3) {Urna 2};", c2, "\\end{scope}"]))
    p1, p2 = Q(a1, a1 + b1), Q(a2, a2 + b2)
    return {"enunciado": enun("Ganas si sacas una bolita roja (R). Las azules están marcadas con A.", m, ["Calcula la probabilidad de ganar en cada urna.", "¿Qué urna conviene?"]),
            "solucion": sol(f"Urna 1: ${ro(fr(p1))}$; urna 2: ${ro(fr(p2))}$", ro("la urna 1" if p1 > p2 else "la urna 2")), "dificultad": "M"}


# ================================================================== 06 · Frecuencia relativa y probabilidad teórica
@plantilla("¿Está cargado el dado?", "Compara las frecuencias del gráfico con la probabilidad teórica y concluye.", habilidad="Argumentar")
def p06_cargado(r, F, dif):
    n = 60
    fs = [10] * 6
    k = r.randrange(6)
    extra = r.choice([10, 14, 16])
    fs[k] += extra
    for j in range(extra):
        i = (k + 1 + j) % 6
        if i == k:
            i = (i + 1) % 6
        fs[i] -= 1
    if min(fs) < 2:
        return None
    m = F(barras([str(i) for i in range(1, 7)], fs, 2, ty="Veces", tx="Resultado"))
    return {"enunciado": enun(f"Un dado se lanzó ${n}$ veces.", m, ["¿Cuántas veces se esperaba cada número si el dado no está cargado?",
            f"¿Qué número se aleja más de lo esperado?", "¿Hay razones para sospechar que el dado está cargado?"]),
            "solucion": sol(f"$\\dfrac{{1}}{{6}}\\cdot{n}={ro(10)}$", f"${ro(k + 1)}$ (salió ${fs[k]}$ veces)",
                            f"{ro('sí, hay motivo para sospechar')}: se aleja mucho de lo esperado, aunque para estar seguros habría que lanzarlo más veces"),
            "dificultad": "A" if dif == "A" else "M"}


@plantilla("Frecuencia relativa y ruleta", "Compara la frecuencia relativa obtenida con la probabilidad teórica de la ruleta.", habilidad="Resolver problemas")
def p06_ruleta(r, F, dif):
    nombres = ["A", "B", "C", "D"]
    m1 = F(ruleta(nombres))
    n = r.choice([40, 80])
    fs = [n // 4 + r.choice([-4, -2, 0, 2, 4]) for _ in range(3)]
    fs.append(n - sum(fs))
    i = r.randrange(4)
    return {"enunciado": enun(f"La ruleta se giró ${n}$ veces y la letra {nombres[i]} salió ${fs[i]}$ veces.", m1, ["¿Cuál es la probabilidad teórica de que salga " + nombres[i] + "?",
            "¿Cuál fue su frecuencia relativa?", "¿Cuál es la diferencia entre ambas, en puntos porcentuales?"]),
            "solucion": sol(f"${ro('\\dfrac{1}{4}=25\\%')}$", f"$\\dfrac{{{fs[i]}}}{{{n}}}={ro(PC(Q(100 * fs[i], n), 1))}$",
                            f"${ro(N(abs(Q(100 * fs[i], n) - 25), 1))}$ puntos"), "dificultad": "M"}


@plantilla("Detecta el error: lo que salió antes", "Explica el error en el razonamiento sobre la ruleta.", actividad="detecta_el_error", habilidad="Argumentar")
def p06_error(r, F, dif):
    m = F(ruleta(["1", "2", "3", "4"]))
    nom = r.choice(NOMBRES)
    k = r.choice([4, 5, 6])
    return {"enunciado": enun(f"La flecha cayó ${k}$ veces seguidas en el $1$, como en la figura. {nom} dice que en el próximo giro es casi imposible que vuelva a salir $1$.", m),
            "solucion": f"Cada giro es independiente de los anteriores: la probabilidad de que salga $1$ sigue siendo ${ro('\\dfrac{1}{4}')}$.", "dificultad": "M"}


# ================================================================== 07 · Problemas de probabilidad
@plantilla("Agregar bolitas para cambiar la probabilidad", "Resuelve cuántas bolitas hay que agregar para obtener la probabilidad pedida.",
           actividad="problema_no_rutinario", habilidad="Resolver problemas")
def p07_agregar(r, F, dif):
    a, b = r.randint(1, 4), r.randint(2, 6)
    objetivo = Q(1, 2)
    if a >= b:
        return None
    tz, _ = urna([("R", a, "rojo"), ("A", b, "azul")])
    m = F(tz)
    return {"enunciado": enun("En la urna hay bolitas rojas (R) y azules (A).", m, ["¿Cuál es la probabilidad de sacar una roja?",
            "¿Cuántas rojas hay que agregar para que la probabilidad sea $\\dfrac{1}{2}$?"]),
            "solucion": sol(f"${ro(fr(Q(a, a + b)))}$", f"${ro(b - a)}$, para que haya igual cantidad de rojas y azules"), "dificultad": "M"}


@plantilla("Juego justo", "Decide si el juego con la ruleta es justo y justifica.", habilidad="Argumentar")
def p07_justo(r, F, dif):
    nums = list(range(1, r.choice([7, 9]) + 0))
    m = F(ruleta(nums))
    a = r.choice(["un número par", "un número mayor que 4", "un múltiplo de 3"])
    cond = {"un número par": lambda x: x % 2 == 0, "un número mayor que 4": lambda x: x > 4, "un múltiplo de 3": lambda x: x % 3 == 0}[a]
    c = sum(1 for x in nums if cond(x))
    return {"enunciado": enun(f"Dos amigos juegan con la ruleta: uno gana si sale {a} y el otro gana en cualquier otro caso. ¿Es justo el juego?", m),
            "solucion": f"$P=\\dfrac{{{c}}}{{{len(nums)}}}$ para el primero y $\\dfrac{{{len(nums) - c}}}{{{len(nums)}}}$ para el segundo: "
                        f"{ro('es justo') if 2 * c == len(nums) else ro('no es justo')}.", "dificultad": "M"}


@plantilla("Problema con el gráfico de una encuesta", "Usa el gráfico para calcular la probabilidad pedida.", actividad="problema_rutinario", habilidad="Resolver problemas")
def p07_encuesta(r, F, dif):
    cats = r.sample(["Fútbol", "Básquetbol", "Vóleibol", "Tenis"], 4)
    vals = [2 * r.randint(1, 6) for _ in cats]
    m = F(barras(cats, vals, 2, ty="Estudiantes", tx="Deporte favorito"))
    i, j = r.sample(range(4), 2)
    n = sum(vals)
    return {"enunciado": enun("Se elige al azar a un estudiante del curso del gráfico.", m, [f"¿Cuál es la probabilidad de que prefiera {cats[i].lower()}?",
            f"¿Y de que prefiera {cats[i].lower()} o {cats[j].lower()}?"]),
            "solucion": sol(f"$\\dfrac{{{vals[i]}}}{{{n}}}={ro(fr(Q(vals[i], n)))}$", f"$\\dfrac{{{vals[i] + vals[j]}}}{{{n}}}={ro(fr(Q(vals[i] + vals[j], n)))}$"),
            "dificultad": "M"}


PLANTILLAS = {
    "01": [p01_ruleta, p01_urna, p01_dos],
    "02": [p02_dado, p02_moneda, p02_estimar],
    "04": [p04_urna, p04_ruleta, p04_compara],
    "06": [p06_cargado, p06_ruleta, p06_error],
    "07": [p07_agregar, p07_justo, p07_encuesta],
}
