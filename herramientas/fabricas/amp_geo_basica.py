"""amp_geo_basica.py · Generadores de la ampliación de Geometría de 7° y 8° básico (ver geometria_ampliacion.py).

Cada generador recibe la dificultad (B, M o A) y un random.Random con semilla fija, y devuelve (enunciado, solución)
con la respuesta calculada. Las figuras se registran con F.con(texto, tikz) (código <contenido>-Gnnn)."""
import math
import os
import sys
from fractions import Fraction as Q

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geo  # noqa: E402
from algebra_ampliacion import S  # noqa: E402
from amp_geo_util import (LETRAS, G, M, N, R, Fig, _f, g, lim, malla, plano, poli, recta_puntos, reg,  # noqa: E402,F401
                          tikz, tri_angulos, tri_lados, caja_plano, pos_fuera)
import geo3d  # noqa: E402
import geo_7b_circ  # noqa: E402

GRIEGAS = ["\\alpha", "\\beta", "\\gamma", "\\delta", "\\theta", "\\varphi"]


def letras(r, n):
    i = r.randint(0, len(LETRAS) - n)
    return list(LETRAS[i:i + n])


def gs(seg):
    """Segundos -> medida sexagesimal (sin $)."""
    return G(Q(seg, 3600))


def ang_rand(r, d, lo=10, hi=170):
    """Medida al azar en segundos: B en grados enteros, M con minutos, A con minutos y segundos."""
    if d == "B":
        return r.randint(lo, hi - 1) * 3600
    if d == "M":
        return r.randint(lo, hi - 1) * 3600 + r.randint(1, 59) * 60
    return r.randint(lo, hi - 1) * 3600 + r.randint(1, 59) * 60 + r.randint(1, 59)


def tipo_ang(v):
    v = Q(v)
    if v == 0:
        return "nulo"
    if v < 90:
        return "agudo"
    if v == 90:
        return "recto"
    if v < 180:
        return "obtuso"
    if v == 180:
        return "extendido"
    if v < 360:
        return "cóncavo"
    return "completo"


def reloj(h, m, scale=0.55):
    s = ["\\draw[line width=0.8pt, fill=azul!5] (0,0) circle (1.6);"]
    for k in range(12):
        a = 90 - 30 * k
        s.append(f"\\draw[thin] ({a}:1.4) -- ({a}:1.6);")
    for k, t in ((0, 12), (3, 3), (6, 6), (9, 9)):
        s.append(f"\\node[font=\\scriptsize] at ({90 - 30 * k}:1.15) {{{t}}};")
    ah = 90 - (30 * (h % 12) + m / 2)
    am = 90 - 6 * m
    s.append(f"\\draw[line width=1.8pt] (0,0) -- ({_f(ah)}:0.8);")
    s.append(f"\\draw[line width=1pt] (0,0) -- ({_f(am)}:1.3);")
    s.append("\\fill (0,0) circle (1.6pt);")
    return tikz(s, scale)


def angulo_libre(med, rot, nombre="\\alpha", scale=0.7):
    """Ángulo de medida med (grados, puede ser cóncavo) con vértice O, girado rot."""
    F = Fig(scale)
    F.pt("O", 0, 0)
    F.polar("A", "O", rot, 2.2)
    F.polar("B", "O", rot + med, 2.2)
    F.draw("\\draw (A) -- (O) -- (B); \\fill (O) circle (1.3pt);")
    if med < 180:
        F.arco("O", "A", "B", nombre)
    else:
        F.arco_reflejo("O", "A", "B", nombre)
    return F.tex()


# ====================================================================== 7B · Ángulos
def ang():
    cod = "7B-GEO-ANG"
    F = reg(cod)

    def segmentos(d, r):
        n = {"B": r.randint(3, 4), "M": r.randint(5, 6), "A": r.randint(5, 7)}[d]
        nom = letras(r, n)
        xs = [0.0]
        for _ in range(n - 1):
            xs.append(xs[-1] + r.choice([0.7, 0.9, 1.1, 1.3]))
        seg = n * (n - 1) // 2
        if d == "B":
            lista = ", ".join(f"$\\overline{{{nom[i]}{nom[j]}}}$" for i in range(n) for j in range(i + 1, n))
            return F.con("Nombra todos los segmentos que tienen sus dos extremos en los puntos marcados.",
                         recta_puntos(nom, xs)), f"{R(seg)} segmentos: {lista}."
        if d == "M":
            return F.con("¿Cuántos segmentos distintos tienen sus extremos en los puntos marcados?", recta_puntos(nom, xs)), \
                f"$\\dfrac{{{n}\\cdot{n - 1}}}{{2}}=\\ro{{{seg}}}$ segmentos."
        return F.con("¿Cuántos segmentos y cuántos rayos con origen en los puntos marcados hay sobre la recta?",
                     recta_puntos(nom, xs)), \
            f"Segmentos: $\\dfrac{{{n}\\cdot{n - 1}}}{{2}}=\\ro{{{seg}}}$. Rayos: dos por punto, $\\ro{{{2 * n}}}$."

    def colineales(d, r):
        a, b, c = r.randint(2, 12), r.randint(2, 12), r.randint(2, 12)
        if d != "B" and r.random() < 0.5:
            a, b, c = a + r.choice([0.5, 0.2, 0.4]), b, c + r.choice([0.5, 0.6, 0.8])
        nom = letras(r, 4)
        A_, B_, C_, D_ = nom
        k = 4.2 / (a + b + c)
        xs = [0, a * k, (a + b) * k, (a + b + c) * k]
        dat = f"Los puntos {', '.join('$' + x + '$' for x in nom[:3])} y ${D_}$ están en ese orden sobre una recta"
        if d == "B":
            return F.con(f"{dat}, con $\\overline{{{A_}{B_}}}={N(a)}$ cm, $\\overline{{{B_}{C_}}}={N(b)}$ cm y "
                         f"$\\overline{{{C_}{D_}}}={N(c)}$ cm. Calcula $\\overline{{{A_}{D_}}}$ y $\\overline{{{B_}{D_}}}$.",
                         recta_puntos(nom, xs)), \
                f"$\\overline{{{A_}{D_}}}=\\ro{{{N(a + b + c)}}}$ cm y $\\overline{{{B_}{D_}}}=\\ro{{{N(b + c)}}}$ cm"
        if d == "M":
            return F.con(f"{dat}, con $\\overline{{{A_}{D_}}}={N(a + b + c)}$ cm, $\\overline{{{A_}{B_}}}={N(a)}$ cm y "
                         f"$\\overline{{{C_}{D_}}}={N(c)}$ cm. Calcula $\\overline{{{B_}{C_}}}$.", recta_puntos(nom, xs)), \
                f"${N(a + b + c)}-{N(a)}-{N(c)}=\\ro{{{N(b)}}}$ cm"
        a, b, c = 2 * r.randint(2, 9), r.randint(2, 10), 2 * r.randint(2, 9)
        k = 4.6 / (a + b + c)
        xs = [0, a * k / 2, a * k, (a + b) * k, (a + b + c / 2) * k, (a + b + c) * k]
        P, Qn = ("M", "N")
        nom6 = [A_, P, B_, C_, Qn, D_]
        return F.con(f"Sobre una recta están $\\overline{{{A_}{B_}}}={a}$ cm, $\\overline{{{B_}{C_}}}={b}$ cm y "
                     f"$\\overline{{{C_}{D_}}}={c}$ cm, uno a continuación del otro. ${P}$ es el punto medio de "
                     f"$\\overline{{{A_}{B_}}}$ y ${Qn}$ el de $\\overline{{{C_}{D_}}}$. Calcula $\\overline{{{P}{Qn}}}$.",
                     recta_puntos(nom6, xs)), f"${a // 2}+{b}+{c // 2}=\\ro{{{a // 2 + b + c // 2}}}$ cm"

    def rectas_puntos(d, r):
        if d == "A":
            n = r.randint(5, 14)
            return (f"Al unir de a dos los puntos de un conjunto, sin tres alineados, se obtienen {n * (n - 1) // 2} rectas. "
                    f"¿Cuántos puntos hay?",
                    f"$\\dfrac{{n(n-1)}}{{2}}={n * (n - 1) // 2}$: $n(n-1)={n * (n - 1)}={n}\\cdot{n - 1}$, así que hay {M(n)} puntos.")
        n = r.randint(4, 6) if d == "B" else r.randint(5, 8)
        nom = letras(r, n)
        rot = r.randint(0, 359)
        pts = [(1.6 * math.cos(math.radians(rot + 360 * k / n + r.uniform(-12, 12))),
                1.3 * math.sin(math.radians(rot + 360 * k / n + r.uniform(-12, 12)))) for k in range(n)]
        s = [f"\\fill ({_f(x)},{_f(y)}) circle (1.6pt) node[{pos_fuera((x, y), (0, 0))}] {{${m}$}};" for m, (x, y) in zip(nom, pts)]
        t = "¿Cuántas rectas distintas determinan los puntos, si no hay tres alineados?"
        if d == "B":
            t = "Dibuja todas las rectas que pasan por dos de los puntos (no hay tres alineados). ¿Cuántas son?"
        return F.con(t, tikz(s, 0.75)), f"$\\dfrac{{{n}\\cdot{n - 1}}}{{2}}=\\ro{{{n * (n - 1) // 2}}}$ rectas"

    def transp(d, r):
        if d == "B":
            a1, a2 = 0, 5 * r.randint(2, 34)
            if r.random() < 0.5:
                a1, a2 = 180 - a2, 180
        else:
            a1, a2 = sorted(r.sample(range(5, 180, 5), 2))
            if a2 - a1 < 15:
                return None
        m = a2 - a1
        if d == "A":
            return F.con("Mide el ángulo formado por los dos rayos y calcula cuánto le falta para ser un ángulo extendido.",
                         geo.transportador(a1, a2)), f"Mide ${a2}^\\circ-{a1}^\\circ={m}^\\circ$; le faltan {M(f'{180 - m}^\\circ')}."
        t = "Lee la medida del ángulo y clasifícalo." if d == "B" else "Calcula la medida del ángulo restando las lecturas y clasifícalo."
        sol = f"{M(f'{m}^\\circ')}, {tipo_ang(m)}" if d == "B" else f"${a2}^\\circ-{a1}^\\circ=\\ro{{{m}^\\circ}}$, {tipo_ang(m)}"
        return F.con(t, geo.transportador(a1, a2)), sol

    def relojes(d, r):
        if d == "B":
            h, m = r.randint(1, 11), 0
        elif d == "M":
            h, m = r.randint(1, 12), 30
        else:
            h, m = r.randint(1, 12), 5 * r.choice([1, 2, 3, 4, 5, 7, 8, 9, 10, 11])
        x = abs(Q(30 * (h % 12)) - Q(11, 2) * m)
        x = min(x, 360 - x)
        hh = f"{h}:{m:02d}"
        if d == "B":
            sol = f"Cada hora del reloj son $30^\\circ$: $\\ro{{{G(x)}}}$"
        else:
            sol = (f"Horario: $30^\\circ\\cdot{h % 12}+{G(Q(m, 2))}={G(30 * (h % 12) + Q(m, 2))}$; minutero: "
                   f"$6^\\circ\\cdot{m}={6 * m}^\\circ$. Ángulo menor: $\\ro{{{G(x)}}}$")
        return F.con(f"¿Qué ángulo (el menor) forman las agujas del reloj a las {hh}?", reloj(h, m)), sol

    def convertir(d, r):
        if d == "B":
            a, b = r.randint(1, 75), r.randint(1, 59)
            return f"Expresa ${a}^\\circ {b}'$ solo en minutos.", f"${a}\\cdot60+{b}=\\ro{{{60 * a + b}'}}$"
        if d == "M":
            t = r.randint(70, 5000)
            return f"Expresa ${t}'$ en grados y minutos.", f"${t}'=\\ro{{{gs(60 * t)}}}$ (${t}:60={t // 60}$, resto ${t % 60}$)"
        a, c = r.randint(1, 170), r.randint(1, 99)
        if c % 10 == 0:
            return None
        v = Q(100 * a + c, 100)
        return f"Expresa ${N(float(v))}^\\circ$ en grados, minutos y segundos.", \
            f"$0{{,}}{c:02d}\\cdot60={N(c * 0.6)}'$: $\\ro{{{G(v)}}}$"

    def op_sex(d, r, tipo):
        if tipo == "suma":
            k = 2 if d != "A" else 3
            while True:
                xs = [ang_rand(r, "M" if d == "B" else d, 5, 120) for _ in range(k)]
                mins = sum((x // 60) % 60 for x in xs)
                if (d == "B") == (mins < 60) and sum(xs) < 360 * 3600:
                    break
            return "$" + "+".join(gs(x) for x in xs) + "$", f"$\\ro{{{gs(sum(xs))}}}$"
        if tipo == "resta":
            if d == "A":
                base = r.choice([90, 180, 360]) * 3600
                x = ang_rand(r, "A", 5, base // 3600 - 1)
                return f"${G(base // 3600)}-{gs(x)}$", f"${G(base // 3600 - 1)} 59' 60''-{gs(x)}=\\ro{{{gs(base - x)}}}$"
            while True:
                x, y = sorted([ang_rand(r, "M", 10, 170), ang_rand(r, "M", 10, 170)], reverse=True)
                pide = (x // 60) % 60 < (y // 60) % 60
                if (d == "M") == pide and x - y > 3600:
                    break
            return f"${gs(x)}-{gs(y)}$", f"$\\ro{{{gs(x - y)}}}$"
        k = r.randint(2, 6)
        if tipo == "mult":
            x = ang_rand(r, "M" if d == "M" else "A", 5, 50)
            return f"${gs(x)}\\cdot{k}$", f"$\\ro{{{gs(k * x)}}}$"
        x = ang_rand(r, "M" if d == "M" else "A", 5, 50)
        return f"$({gs(k * x)}):{k}$", f"$\\ro{{{gs(x)}}}$"

    def clasif(d, r):
        if d == "B":
            v = r.choice([r.randint(1, 89), r.randint(91, 179), r.randint(181, 359), 90, 180, 360])
            v = Q(v) + (Q(r.randint(1, 59), 60) if r.random() < 0.4 and v not in (90, 180, 360) else 0)
            return f"Clasifica el ángulo según su medida: ${G(v)}$.", R(tipo_ang(v))
        if d == "M":
            a, x = r.randint(2, 9), r.randint(5, 40)
            b = r.randint(-30, 60)
            v = a * x + b
            if not 0 < v < 360:
                return None
            sb = f"+{b}" if b > 0 else (f"-{-b}" if b < 0 else "")
            return (f"Si $\\alpha=({a}x{sb})^\\circ$ y $x={x}$, calcula $\\alpha$ y clasifícalo.",
                    f"$\\alpha={a}\\cdot{x}{sb}=\\ro{{{v}^\\circ}}$: {R(tipo_ang(v))}")
        v = Q(r.randint(20, 170)) + Q(r.choice([0, 30]), 60)
        if v == 90:
            return None
        return (f"Si $\\alpha={G(v)}$, calcula y clasifica $2\\alpha$, $\\dfrac{{\\alpha}}{{2}}$ y $360^\\circ-\\alpha$.",
                f"$2\\alpha=\\ro{{{G(2 * v)}}}$ ({tipo_ang(2 * v)}), $\\dfrac{{\\alpha}}{{2}}=\\ro{{{G(v / 2)}}}$ ({tipo_ang(v / 2)}) y "
                f"$360^\\circ-\\alpha=\\ro{{{G(360 - v)}}}$ ({tipo_ang(360 - v)})")

    def clasif_fig(d, r):
        v = r.choice([r.randint(15, 75), r.randint(105, 165), r.randint(200, 330)])
        rot = r.randint(0, 72) * 5
        return F.con("Sin medir, ¿qué tipo de ángulo es $\\alpha$? Justifica comparándolo con un ángulo recto y uno extendido.",
                     angulo_libre(v, rot)), R(tipo_ang(v)) + (": menor que un recto" if v < 90 else
                                                           ": entre un recto y uno extendido" if v < 180 else ": mayor que un extendido")

    def adyacentes(d, r):
        a = ang_rand(r, d, 25, 155)
        if abs(a - 90 * 3600) < 8 * 3600:
            return None
        rot = r.choice([0, 0, 10, -10, 20])
        fig = geo.rayos([rot, rot + a / 3600, rot + 180], [(0, 1, "\\alpha"), (1, 2, "\\beta")])
        return F.con(f"$\\alpha$ y $\\beta$ son adyacentes y $\\alpha={gs(a)}$. Calcula $\\beta$.", fig), \
            f"$\\beta=180^\\circ-{gs(a)}=\\ro{{{gs(180 * 3600 - a)}}}$"

    def opuestos(d, r):
        if d == "A":
            p, s_ = r.randint(2, 7), r.randint(2, 7)
            if p == s_:
                return None
            x = r.randint(5, 30)
            v = r.randint(25, 150)
            q, t = v - p * x, v - s_ * x
            if q == 0 or t == 0:
                return None
            sq = f"+{q}" if q > 0 else f"-{-q}"
            st = f"+{t}" if t > 0 else f"-{-t}"
            fig = geo.rayos([10, 10 + v, 190, 190 + v], [(0, 1, "\\alpha"), (2, 3, "\\beta")])
            return F.con(f"Dos rectas se cortan; $\\alpha=({p}x{sq})^\\circ$ y $\\beta=({s_}x{st})^\\circ$ son opuestos por el "
                         f"vértice. Calcula $x$ y la medida de los cuatro ángulos.", fig), \
                f"${p}x{sq}={s_}x{st}$: $x=\\ro{{{x}}}$; ángulos $\\ro{{{v}^\\circ}}$, $\\ro{{{180 - v}^\\circ}}$, ${v}^\\circ$ y ${180 - v}^\\circ$"
        a = ang_rand(r, d, 30, 150)
        if abs(a - 90 * 3600) < 10 * 3600:
            return None
        rot = r.choice([0, 15, -15, 25])
        v = a / 3600
        fig = geo.rayos([rot, rot + v, rot + 180, rot + 180 + v],
                        [(0, 1, "\\alpha"), (1, 2, "\\beta"), (2, 3, "\\gamma"), (3, 0, "\\delta")])
        return F.con(f"Dos rectas se cortan en $O$. Si $\\alpha={gs(a)}$, calcula $\\beta$, $\\gamma$ y $\\delta$.", fig), \
            f"$\\gamma=\\alpha=\\ro{{{gs(a)}}}$ (opuestos) y $\\beta=\\delta=\\ro{{{gs(180 * 3600 - a)}}}$"

    def razon_consec(d, r):
        tot = 180 if d != "A" else r.choice([90, 180, 360])
        k = 3 if d != "B" else 2
        while True:
            p = [r.randint(1, 7) for _ in range(k)]
            if tot % sum(p) == 0 and len(set(p)) == k:
                break
        u = tot // sum(p)
        vals = [u * x for x in p]
        nom = GRIEGAS[:k]
        dirs = [0]
        for v in vals:
            dirs.append(dirs[-1] + v)
        que = {90: "un ángulo recto", 180: "un ángulo extendido", 360: "un ángulo completo"}[tot]
        if tot == 360:
            fig = geo.rayos(dirs[:-1], [(i, (i + 1) % k, nom[i]) for i in range(k)])
        else:
            fig = geo.rayos(dirs, [(i, i + 1, nom[i]) for i in range(k)])
        razon = ":".join(str(x) for x in p)
        return F.con(f"Los ángulos consecutivos ${'$, $'.join(nom)}$ forman {que} y están en la razón ${razon}$. Calcula cada uno.", fig), \
            f"Cada parte: ${tot}^\\circ:{sum(p)}={u}^\\circ$: " + ", ".join(f"${n}=\\ro{{{v}^\\circ}}$" for n, v in zip(nom, vals))

    def complementos(d, r):
        if d == "A":
            k = r.choice(["veces_c", "veces_s", "suma", "dif"])
            if k == "veces_c":
                m = r.choice([2, 3, 4, 5, 8, 9, 14, 17])
                x = Q(90 * m, m + 1)
                return f"Un ángulo mide {m} veces su complemento. ¿Cuánto mide?", f"$x={m}(90^\\circ-x)$: $x=\\ro{{{G(x)}}}$"
            if k == "veces_s":
                m = r.choice([3, 4, 5, 6, 7, 9, 10, 11])
                x = Q(90 * m - 180, m - 1)
                return (f"El suplemento de un ángulo es {m} veces su complemento. ¿Cuánto mide el ángulo?",
                        f"$180^\\circ-x={m}(90^\\circ-x)$: $x=\\ro{{{G(x)}}}$")
            if k == "suma":
                x = r.randint(5, 85)
                return (f"La suma del complemento y del suplemento de un ángulo es ${270 - 2 * x}^\\circ$. ¿Cuánto mide el ángulo?",
                        f"$(90^\\circ-x)+(180^\\circ-x)={270 - 2 * x}^\\circ$: $x=\\ro{{{x}^\\circ}}$")
            x = r.randint(5, 85)
            c = r.randint(2, 4)
            if (180 - x) - c * (90 - x) <= 0:
                return None
            dd = (180 - x) - c * (90 - x)
            return (f"El suplemento de un ángulo supera en ${dd}^\\circ$ al {['', '', 'doble', 'triple', 'cuádruple'][c]} de su "
                    f"complemento. ¿Cuánto mide el ángulo?",
                    f"$180^\\circ-x={c}(90^\\circ-x)+{dd}^\\circ$: $x=\\ro{{{x}^\\circ}}$")
        a = ang_rand(r, d, 2, 89)
        q = r.choice(["complemento", "suplemento", "conjugado"])
        tot = {"complemento": 90, "suplemento": 180, "conjugado": 360}[q]
        if d == "B" and r.random() < 0.5:
            a2 = ang_rand(r, "B", 2, 89)
            return (f"Calcula el complemento y el suplemento de ${gs(a2)}$.",
                    f"Complemento $\\ro{{{gs(90 * 3600 - a2)}}}$; suplemento $\\ro{{{gs(180 * 3600 - a2)}}}$")
        return f"Calcula el {q} de ${gs(a)}$.", f"${tot}^\\circ-{gs(a)}=\\ro{{{gs(tot * 3600 - a)}}}$"

    REL = {}
    for p, q, n in ((1, 5, "correspondientes"), (2, 6, "correspondientes"), (3, 7, "correspondientes"), (4, 8, "correspondientes"),
                    (3, 5, "alternos internos"), (4, 6, "alternos internos"), (1, 7, "alternos externos"),
                    (2, 8, "alternos externos"), (3, 6, "colaterales internos"), (4, 5, "colaterales internos"),
                    (1, 8, "colaterales externos"), (2, 7, "colaterales externos"), (1, 3, "opuestos por el vértice"),
                    (2, 4, "opuestos por el vértice"), (5, 7, "opuestos por el vértice"), (6, 8, "opuestos por el vértice"),
                    (1, 2, "adyacentes"), (5, 8, "adyacentes"), (6, 7, "adyacentes"), (3, 4, "adyacentes")):
        REL[(p, q)] = REL[(q, p)] = n

    def paralelas(d, r):
        while True:
            p, q = r.sample(range(1, 9), 2)
            if (p, q) in REL:
                break
        rel = REL[(p, q)]
        if d == "B" and rel not in ("correspondientes", "opuestos por el vértice", "adyacentes"):
            return None
        th = r.randint(32, 148)
        if abs(th - 90) < 12:
            return None
        th = th + (r.randint(1, 59) / 60 if d != "B" else 0)
        th = Q(round(th * 60), 60)
        mp, mq = (th if p % 2 else 180 - th), (th if q % 2 else 180 - th)
        fig = geo.paralelas(float(th), {p: "\\alpha", q: "x"})
        if d == "A":
            k1, k2 = r.randint(2, 6), r.randint(2, 6)
            y = r.randint(4, 20)
            mp_i = r.randint(35, 145)
            if abs(mp_i - 90) < 10:
                return None
            mq_i = mp_i if p % 2 == q % 2 else 180 - mp_i
            c1, c2 = mp_i - k1 * y, mq_i - k2 * y
            if k1 == k2 and p % 2 == q % 2:
                return None
            th_i = mp_i if p % 2 else 180 - mp_i
            fig = geo.paralelas(th_i, {p: "\\alpha", q: "x"})
            f1 = f"{k1}y" + (f"+{c1}" if c1 > 0 else f"-{-c1}" if c1 < 0 else "")
            f2 = f"{k2}y" + (f"+{c2}" if c2 > 0 else f"-{-c2}" if c2 < 0 else "")
            ec = f"{f1}={f2}" if p % 2 == q % 2 else f"({f1})+({f2})=180"
            return F.con(f"$L_1\\parallel L_2$, $\\alpha=({f1})^\\circ$ y $x=({f2})^\\circ$. Calcula $y$ y la medida de $x$.", fig), \
                f"Son {rel}: ${ec}$, $y=\\ro{{{y}}}$ y $x=\\ro{{{mq_i}^\\circ}}$"
        t = f"$L_1\\parallel L_2$ y $\\alpha={G(mp)}$. ¿Qué nombre recibe el par $\\alpha$, $x$? Calcula $x$."
        return F.con(t, fig), f"{R(rel.capitalize())}: $x=\\ro{{{G(mq)}}}$"

    def zigzag(d, r):
        a, b = r.randint(25, 70), r.randint(25, 70)
        if d == "M":
            fig = geo.zigzag(a, b, r.choice(["der", "izq"]))
            return F.con(f"$L_1\\parallel L_2$, $\\alpha={a}^\\circ$ y $\\beta={b}^\\circ$. Calcula $x$.", fig), \
                f"Trazando por $P$ una paralela a $L_1$: $x=\\alpha+\\beta=\\ro{{{a + b}^\\circ}}$"
        if a == b:
            return None
        x = a + b
        fig = geo.zigzag(a, b, r.choice(["der", "izq"]))
        return F.con(f"$L_1\\parallel L_2$, $x={x}^\\circ$ y $\\alpha$ mide ${abs(a - b)}^\\circ$ "
                     f"{'más' if a > b else 'menos'} que $\\beta$. Calcula $\\alpha$ y $\\beta$.", fig), \
            f"$\\alpha+\\beta={x}^\\circ$ y $\\alpha-\\beta={a - b}^\\circ$: $\\alpha=\\ro{{{a}^\\circ}}$, $\\beta=\\ro{{{b}^\\circ}}$"

    REG_N = [5, 6, 8, 9, 10, 12, 15, 18, 20, 24, 30, 36, 40, 45]
    NOMBRE = {5: "pentágono", 6: "hexágono", 7: "heptágono", 8: "octágono", 9: "eneágono", 10: "decágono", 11: "endecágono",
              12: "dodecágono", 15: "pentadecágono", 20: "icoságono"}

    def polig(d, r):
        if d == "B":
            n = r.randint(5, 20)
            nom = NOMBRE.get(n, f"polígono de {n} lados")
            return f"Calcula la suma de los ángulos interiores de un {nom}.", f"$180^\\circ({n}-2)=\\ro{{{180 * (n - 2)}^\\circ}}$"
        if d == "M":
            n = r.choice(REG_N)
            nom = NOMBRE.get(n, f"polígono regular de {n} lados")
            if n in NOMBRE:
                nom += " regular"
            return (f"Calcula la medida de cada ángulo exterior y de cada ángulo interior de un {nom}.",
                    f"Exterior: $360^\\circ:{n}=\\ro{{{G(Q(360, n))}}}$; interior: $180^\\circ-{G(Q(360, n))}=\\ro{{{G(180 - Q(360, n))}}}$")
        k = r.choice(["n_int", "n_ext", "n_suma", "diag"])
        n = r.choice(REG_N[1:])
        if k == "n_int":
            return (f"Cada ángulo interior de un polígono regular mide ${G(180 - Q(360, n))}$. ¿Cuántos lados tiene?",
                    f"Exterior $180^\\circ-{G(180 - Q(360, n))}={G(Q(360, n))}$; $n=360^\\circ:{G(Q(360, n))}=\\ro{{{n}}}$")
        if k == "n_ext":
            return (f"Cada ángulo exterior de un polígono regular mide ${G(Q(360, n))}$. ¿Cuántos lados tiene y cuánto suman sus ángulos interiores?",
                    f"$n=360^\\circ:{G(Q(360, n))}=\\ro{{{n}}}$; suma $180^\\circ\\cdot{n - 2}=\\ro{{{180 * (n - 2)}^\\circ}}$")
        n = r.randint(5, 30)
        if k == "n_suma":
            return (f"Los ángulos interiores de un polígono suman ${num_(180 * (n - 2))}^\\circ$. ¿Cuántos lados tiene?",
                    f"$180^\\circ(n-2)={num_(180 * (n - 2))}^\\circ$: $n-2={n - 2}$, $n=\\ro{{{n}}}$")
        return (f"¿Cuántas diagonales tiene un polígono de {n} lados?", f"$\\dfrac{{{n}({n}-3)}}{{2}}=\\ro{{{n * (n - 3) // 2}}}$")

    def polig_fig(d, r):
        n = {"B": 4, "M": r.choice([4, 5]), "A": r.choice([5, 6])}[d]
        tot = 180 * (n - 2)
        for _ in range(200):
            vals = [r.randint(75, 165) for _ in range(n - 1)]
            last = tot - sum(vals)
            if 75 <= last <= 165:
                break
        else:
            return None
        vals.append(last)
        nom = GRIEGAS[:n - 1] + ["x"]
        try:
            fig = geo.poligono(vals, nom, scale=0.55)
        except ValueError:
            return None
        dat = ", ".join(f"${a}={v}^\\circ$" for a, v in zip(nom[:-1], vals[:-1]))
        return F.con(f"En el polígono, {dat}. Calcula $x$.", fig), \
            f"Suman $180^\\circ\\cdot{n - 2}={tot}^\\circ$: $x={tot}^\\circ-{sum(vals[:-1])}^\\circ=\\ro{{{last}^\\circ}}$"

    def exterior_tri(d, r):
        a, b = r.randint(30, 80), r.randint(30, 80)
        c = 180 - a - b
        if c < 25:
            return None
        if d == "B":
            fig = geo.triangulo(a, b, ("\\alpha", "\\beta", None), exterior="C", nombre_ext="x")
            return F.con(f"Si $\\alpha={a}^\\circ$ y $\\beta={b}^\\circ$, calcula el ángulo exterior $x$.", fig), \
                f"$x=\\alpha+\\beta=\\ro{{{a + b}^\\circ}}$"
        if d == "M":
            fig = geo.triangulo(a, b, ("\\alpha", "y", None), exterior="C", nombre_ext="x")
            return F.con(f"Si $x={a + b}^\\circ$ y $\\alpha={a}^\\circ$, calcula $y$ y el ángulo interior en $C$.", fig), \
                f"$y={a + b}^\\circ-{a}^\\circ=\\ro{{{b}^\\circ}}$; en $C$: $180^\\circ-{a + b}^\\circ=\\ro{{{c}^\\circ}}$"
        fig = geo.triangulo(a, b, ("\\alpha", "\\beta", None), exterior="C", nombre_ext="x", paralela=True)
        return F.con(f"$L_1\\parallel L_2$. Si $\\alpha={a}^\\circ$ y $\\beta={b}^\\circ$, calcula $x$ usando ángulos entre paralelas "
                     f"(sin usar la suma de ángulos del triángulo).", fig), \
            f"Por alternos internos, los ángulos en $C$ junto a $L_1$ miden ${a}^\\circ$ y ${b}^\\circ$: $x=\\ro{{{a + b}^\\circ}}$"

    return [
        S("01", "Contar segmentos y rayos", "representacion", "Observa los puntos marcados y responde.", lim(segmentos, 14), cols=1, cols_sol=1),
        S("01", "Segmentos sobre una recta", "practica", "Usa que las medidas de segmentos consecutivos se suman.", colineales, cols=1, cols_sol=1),
        S("01", "Rectas que determinan varios puntos", "problema_no_rutinario", "Cada par de puntos determina una recta.", lim(rectas_puntos, 20), cols=1, cols_sol=1),
        S("02", "Leer el transportador", "representacion", "Lee las dos marcas en el transportador.", transp, cols=2, cols_sol=2),
        S("02", "Ángulos en el reloj", "problema_rutinario", "El minutero avanza $6^\\circ$ por minuto y el horario $0{,}5^\\circ$ por minuto.", relojes, cols=2, cols_sol=1),
        S("02", "Grados, minutos y segundos", "practica", "Recuerda: $1^\\circ=60'$ y $1'=60''$.", convertir),
        S("03", "Sumas en el sistema sexagesimal", "practica", "Suma por separado grados, minutos y segundos, y luego reagrupa cada $60$.", lambda d, r: op_sex(d, r, "suma")),
        S("03", "Restas en el sistema sexagesimal", "practica", "Si no alcanza, pide $1^\\circ=60'$ o $1'=60''$ prestado.", lambda d, r: op_sex(d, r, "resta")),
        S("03", "Multiplicar y dividir medidas", "practica", "Opera cada unidad y reagrupa (o convierte el resto a la unidad siguiente).",
          lambda d, r: op_sex(d, r, "mult" if r.random() < 0.5 else "div"), difs="MA"),
        S("04", "Clasificar ángulos", "practica", "Compara la medida con $90^\\circ$, $180^\\circ$ y $360^\\circ$.", clasif),
        S("04", "Clasificar a simple vista", "representacion", "Observa la abertura del ángulo.", lim(clasif_fig, 18), cols=2, cols_sol=1, difs="B"),
        S("05", "Ángulos adyacentes", "practica", "Los ángulos adyacentes suman $180^\\circ$.", adyacentes, difs="BM"),
        S("05", "Ángulos opuestos por el vértice", "practica", "Los ángulos opuestos por el vértice son iguales.", opuestos, cols=1, cols_sol=1),
        S("05", "Ángulos consecutivos en una razón", "problema_rutinario", "Divide el total en partes proporcionales a la razón.", razon_consec, cols=1, cols_sol=1),
        S("06", "Complemento, suplemento y conjugado", "practica", "Complementarios suman $90^\\circ$, suplementarios $180^\\circ$ y conjugados $360^\\circ$.", complementos, cols=1, cols_sol=1),
        S("07", "Pares de ángulos entre paralelas", "practica", "Identifica el par de ángulos y usa si son iguales o suplementarios.", paralelas, cols=2, cols_sol=1),
        S("07", "Ángulo entre paralelas con un quiebre", "problema_rutinario", "Traza por el vértice una paralela a las rectas dadas.", zigzag, cols=2, cols_sol=1, difs="MA"),
        S("08", "Ángulos de polígonos", "practica", "La suma de los ángulos interiores de un polígono de $n$ lados es $180^\\circ(n-2)$.", polig, cols=1, cols_sol=1),
        S("08", "Ángulo que falta en un polígono", "representacion", "Usa la suma de los ángulos interiores.", polig_fig, cols=2, cols_sol=1),
        S("09", "Ángulo exterior del triángulo", "problema_rutinario", "El ángulo exterior es igual a la suma de los dos interiores no adyacentes.", exterior_tri, cols=2, cols_sol=1),
    ]


def num_(v):
    from mp import num
    return num(v)



def sx(c):
    """Término independiente con signo: +3, -5 o vacío."""
    return f"+{c}" if c > 0 else (f"-{-c}" if c < 0 else "")


def expr(a, c, v="x"):
    return (f"{a}{v}" if a != 1 else v) + sx(c)


def tri_fig(r, nombres=None, angulos=None, lados=None, marcas=None, alfa=None, beta=None, rectos=(), scale=0.65):
    alfa = alfa or r.randint(40, 85)
    beta = beta or r.randint(35, 80)
    if alfa + beta > 150:
        beta = 150 - alfa
    return poli(tri_angulos(alfa, beta), nombres, scale, lados=lados, angulos=angulos, marcas=marcas, rectos=rectos)


# ====================================================================== 7B · Triángulos
def tri():
    cod = "7B-GEO-TRI"
    F = reg(cod)

    def notacion(d, r):
        X, Y, Z = r.sample(LETRAS, 3)
        fig = tri_fig(r, [X, Y, Z])
        if d == "B":
            return F.con(f"En el $\\triangle {X}{Y}{Z}$, nombra el lado opuesto al vértice ${Y}$ y el ángulo opuesto al lado "
                         f"$\\overline{{{X}{Y}}}$.", fig), f"Lado $\\ro{{\\overline{{{X}{Z}}}}}$; ángulo $\\ro{{\\angle {Z}}}$ (en ${Z}$)"
        if d == "M":
            return F.con(f"En el $\\triangle {X}{Y}{Z}$, ¿qué ángulo está comprendido entre los lados $\\overline{{{Z}{X}}}$ y "
                         f"$\\overline{{{Z}{Y}}}$? ¿Qué lado está entre los ángulos de ${X}$ y ${Y}$?", fig), \
                f"$\\ro{{\\angle {X}{Z}{Y}}}$ y $\\ro{{\\overline{{{X}{Y}}}}}$"
        a, b, c = r.randint(1, 4), r.randint(1, 4), r.randint(1, 4)
        p, q, t = r.randint(-5, 9), r.randint(-5, 9), r.randint(-5, 9)
        x = r.randint(3, 12)
        L = [a * x + p, b * x + q, c * x + t]
        if min(L) <= 0 or 2 * max(L) >= sum(L):
            return None
        fig = poli(tri_lados(*L), [X, Y, Z], 0.6)
        return F.con(f"En el $\\triangle {X}{Y}{Z}$, $\\overline{{{Y}{Z}}}={expr(a, p)}$, $\\overline{{{Z}{X}}}={expr(b, q)}$ y "
                     f"$\\overline{{{X}{Y}}}={expr(c, t)}$ (en cm). Si el perímetro es ${sum(L)}$ cm, calcula $x$ y cada lado.", fig), \
            f"${a + b + c}x{sx(p + q + t)}={sum(L)}$: $x=\\ro{{{x}}}$; lados $\\ro{{{L[0]}}}$, $\\ro{{{L[1]}}}$ y $\\ro{{{L[2]}}}$ cm"

    def por_lados(d, r):
        k = r.choice(["equi", "iso", "esc"])
        if k == "equi":
            a = r.randint(2, 30) + (r.choice([0, 0.5]) if d != "B" else 0)
            L = [a, a, a]
        elif k == "iso":
            a, b = r.randint(3, 25), r.randint(2, 30)
            if a == b or b >= 2 * a:
                return None
            L = [a, a, b]
            r.shuffle(L)
        else:
            L = sorted(r.sample(range(2, 30), 3))
            if L[2] >= L[0] + L[1]:
                return None
            r.shuffle(L)
        nombre = {"equi": "equilátero", "iso": "isósceles", "esc": "escaleno"}[k]
        if d == "B":
            return f"Clasifica según sus lados el triángulo de lados ${N(L[0])}$ cm, ${N(L[1])}$ cm y ${N(L[2])}$ cm.", R(nombre)
        P = sum(L)
        return (f"Un triángulo tiene perímetro ${N(P)}$ cm y dos lados de ${N(L[0])}$ cm y ${N(L[1])}$ cm. Calcula el tercer lado "
                f"y clasifica el triángulo según sus lados.", f"${N(P)}-{N(L[0])}-{N(L[1])}=\\ro{{{N(L[2])}}}$ cm: {R(nombre)}")

    def por_angulos(d, r):
        if d == "A":
            while True:
                p = [r.randint(1, 9) for _ in range(3)]
                if 180 % sum(p) == 0:
                    break
            u = 180 // sum(p)
            v = [u * x for x in p]
            tipo = "rectángulo" if 90 in v else ("obtusángulo" if max(v) > 90 else "acutángulo")
            lad = "equilátero" if len(set(v)) == 1 else ("isósceles" if len(set(v)) == 2 else "escaleno")
            return (f"Los ángulos de un triángulo están en la razón ${p[0]}:{p[1]}:{p[2]}$. Calcula cada ángulo y clasifica el triángulo "
                    f"según sus ángulos y sus lados.",
                    f"${180}^\\circ:{sum(p)}={u}^\\circ$: ${v[0]}^\\circ$, ${v[1]}^\\circ$, ${v[2]}^\\circ$; {R(tipo)} y {R(lad)}")
        a = r.randint(15, 120)
        b = r.randint(15, 160 - a)
        c = 180 - a - b
        tipo = "rectángulo" if c == 90 or a == 90 or b == 90 else ("obtusángulo" if max(a, b, c) > 90 else "acutángulo")
        if d == "B":
            return (f"Dos ángulos de un triángulo miden ${a}^\\circ$ y ${b}^\\circ$. Calcula el tercero y clasifica el triángulo según sus ángulos.",
                    f"$180^\\circ-{a}^\\circ-{b}^\\circ=\\ro{{{c}^\\circ}}$: {R(tipo)}")
        lad = "isósceles" if len({a, b, c}) < 3 else "escaleno"
        return (f"En el $\\triangle ABC$, $\\alpha={a}^\\circ$ y $\\beta={b}^\\circ$. Clasifícalo según sus ángulos y según sus lados.",
                f"$\\gamma={c}^\\circ$: {R(tipo)} y {R(lad)}" + (" (dos ángulos iguales)" if lad == "isósceles" else " (ángulos distintos)"))

    def interiores(d, r):
        a, b = r.randint(25, 95), r.randint(25, 95)
        c = 180 - a - b
        if c < 20:
            return None
        if d == "B":
            fig = geo.triangulo(a, b, ("\\alpha", "\\beta", "x"), scale=0.7)
            return F.con(f"Si $\\alpha={a}^\\circ$ y $\\beta={b}^\\circ$, calcula $x$.", fig), f"$x=180^\\circ-{a}^\\circ-{b}^\\circ=\\ro{{{c}^\\circ}}$"
        if d == "M":
            e = r.choice(["B", "C"])
            if e == "C":
                fig = geo.triangulo(a, b, ("\\alpha", "\\beta", None), exterior="C", nombre_ext="x", scale=0.7)
                return F.con(f"Si $\\alpha={a}^\\circ$ y $\\beta={b}^\\circ$, calcula el ángulo exterior $x$.", fig), \
                    f"$x=\\alpha+\\beta=\\ro{{{a + b}^\\circ}}$"
            fig = geo.triangulo(a, b, ("\\alpha", None, "\\gamma"), exterior="B", nombre_ext="x", scale=0.7)
            return F.con(f"Si $\\alpha={a}^\\circ$ y $\\gamma={c}^\\circ$, calcula el ángulo exterior $x$.", fig), \
                f"$x=\\alpha+\\gamma=\\ro{{{a + c}^\\circ}}$"
        p, q, s_ = r.randint(1, 4), r.randint(1, 4), r.randint(1, 4)
        x = r.randint(5, 25)
        c1, c2 = r.randint(-10, 30), r.randint(-10, 30)
        A_, B_ = p * x + c1, q * x + c2
        C_ = 180 - A_ - B_
        c3 = C_ - s_ * x
        if min(A_, B_, C_) < 15:
            return None
        fig = geo.triangulo(A_, B_, ("\\alpha", "\\beta", "\\gamma"), scale=0.7)
        return F.con(f"En el triángulo, $\\alpha=({expr(p, c1)})^\\circ$, $\\beta=({expr(q, c2)})^\\circ$ y "
                     f"$\\gamma=({expr(s_, c3)})^\\circ$. Calcula $x$ y los tres ángulos.", fig), \
            f"${p + q + s_}x{sx(c1 + c2 + c3)}=180$: $x=\\ro{{{x}}}$; $\\ro{{{A_}^\\circ}}$, $\\ro{{{B_}^\\circ}}$ y $\\ro{{{C_}^\\circ}}$"

    def isosceles(d, r):
        if d == "B":
            g_ = r.randint(10, 160)
            if g_ % 2:
                g_ += 1
            b = (180 - g_) // 2
            fig = geo.triangulo(b, b, ("x", "x", "\\gamma"), marcas={"AC": "l1", "CB": "l1"}, scale=0.65)
            return F.con(f"El triángulo es isósceles con $\\overline{{AC}}=\\overline{{BC}}$ y $\\gamma={g_}^\\circ$. Calcula $x$.", fig), \
                f"$x=\\dfrac{{180^\\circ-{g_}^\\circ}}{{2}}=\\ro{{{b}^\\circ}}$"
        if d == "M":
            b = r.randint(20, 85)
            fig = geo.triangulo(b, b, ("\\alpha", None, "x"), marcas={"AC": "l1", "CB": "l1"}, scale=0.65)
            k = r.random()
            if k < 0.5:
                return F.con(f"El triángulo es isósceles con $\\overline{{AC}}=\\overline{{BC}}$ y $\\alpha={b}^\\circ$. Calcula $x$.", fig), \
                    f"$x=180^\\circ-2\\cdot{b}^\\circ=\\ro{{{180 - 2 * b}^\\circ}}$"
            a, base = r.randint(4, 30), r.randint(2, 30)
            if base >= 2 * a:
                return None
            return (f"Un triángulo isósceles tiene lados iguales de ${a}$ cm y base de ${base}$ cm. Calcula su perímetro.",
                    f"$2\\cdot{a}+{base}=\\ro{{{2 * a + base}}}$ cm")
        k = r.choice(["veces", "ext", "equi"])
        if k == "veces":
            m = r.choice([1, 2, 3, 4, 7, 8, 13])
            b = Q(180, m + 2)
            return (f"En un triángulo isósceles, el ángulo del vértice mide {m if m > 1 else 'lo mismo que'}"
                    f"{' veces' if m > 1 else ''} cada ángulo basal. Calcula los ángulos.",
                    f"$2x+{m if m > 1 else ''}x=180^\\circ$: basales $\\ro{{{G(b)}}}$ y vértice $\\ro{{{G(m * b)}}}$")
        if k == "ext":
            b = r.randint(20, 85)
            fig = geo.triangulo(b, b, (None, None, None), exterior="B", nombre_ext="x", marcas={"AC": "l1", "CB": "l1"}, scale=0.65)
            return F.con(f"El triángulo es isósceles de base $\\overline{{AB}}$ y el ángulo exterior en $B$ mide ${180 - b}^\\circ$. "
                         f"Calcula los ángulos interiores.", fig), \
                f"Basales $180^\\circ-{180 - b}^\\circ=\\ro{{{b}^\\circ}}$; vértice $\\ro{{{180 - 2 * b}^\\circ}}$"
        P = r.randint(6, 90) + (r.choice([0, 0.3, 0.6]))
        return (f"Un triángulo equilátero tiene perímetro ${N(P)}$ cm. ¿Cuánto mide cada lado y cada ángulo?",
                f"Lado ${N(P)}:3=\\ro{{{N(P / 3)}}}$ cm; ángulos de $\\ro{{60^\\circ}}$")

    def desigualdad(d, r):
        if d == "B":
            L = [r.randint(1, 20) for _ in range(3)]
            ok = 2 * max(L) < sum(L)
            m = sorted(L)
            return (f"¿Se puede construir un triángulo con lados ${L[0]}$ cm, ${L[1]}$ cm y ${L[2]}$ cm?",
                    f"{R('Sí') if ok else R('No')}: ${m[0]}+{m[1]}={m[0] + m[1]}{'>' if ok else ('=' if m[0] + m[1] == m[2] else '<')}{m[2]}$")
        if d == "M":
            a, b = r.randint(2, 25), r.randint(2, 25)
            lo, hi = abs(a - b), a + b
            return (f"Dos lados de un triángulo miden ${a}$ cm y ${b}$ cm. ¿Entre qué valores está el tercer lado? "
                    f"¿Cuántas medidas enteras puede tener?",
                    f"$\\ro{{{lo}<x<{hi}}}$: $\\ro{{{hi - lo - 1}}}$ valores enteros")
        a = r.randint(25, 100)
        b = r.randint(20, 150 - a)
        c = 180 - a - b
        if len({a, b, c}) < 3:
            return None
        orden = sorted([(a, "a"), (b, "b"), (c, "c")], reverse=True)
        fig = geo.triangulo(a, b, ("\\alpha", "\\beta", "\\gamma"), lados={"BC": "a", "CA": "b", "AB": "c"}, scale=0.65)
        return F.con(f"En el triángulo, $\\alpha={a}^\\circ$ y $\\beta={b}^\\circ$. Ordena los lados $a$, $b$ y $c$ de mayor a menor.", fig), \
            f"$\\gamma={c}^\\circ$; al mayor ángulo se opone el mayor lado: $\\ro{{{'>'.join(x[1] for x in orden)}}}$"

    def criterio(d, r):
        c = r.choice(["LAL", "ALA", "LLL", "LLA", "AAA"])
        sol = {"LAL": "LAL", "ALA": "ALA", "LLL": "LLL", "LLA": "LLA (el ángulo es opuesto al lado mayor)",
               "AAA": "ninguno: tres ángulos iguales no aseguran congruencia"}[c]
        return F.con("¿Qué criterio de congruencia muestran las marcas de los triángulos?", geo.pareja(c, 0.6)), R(sol)

    def correspondencia(d, r):
        X = r.sample(LETRAS, 6)
        A_, B_, C_, P, Qn, Rr = X
        a, b = r.randint(30, 90), r.randint(25, 80)
        if a + b > 160:
            return None
        L1, L2 = r.randint(3, 20), r.randint(3, 20)
        if d == "A":
            k1, k2 = r.randint(2, 6), r.randint(2, 6)
            if k1 == k2:
                return None
            x = r.randint(2, 9)
            c1 = r.randint(1, 15)
            c2 = k1 * x + c1 - k2 * x
            return (f"$\\triangle {A_}{B_}{C_}\\cong\\triangle {P}{Qn}{Rr}$, con $\\overline{{{A_}{B_}}}={expr(k1, c1)}$ y "
                    f"$\\overline{{{P}{Qn}}}={expr(k2, c2)}$ (en cm). Calcula $x$ y $\\overline{{{A_}{B_}}}$.",
                    f"Lados correspondientes: ${expr(k1, c1)}={expr(k2, c2)}$, $x=\\ro{{{x}}}$ y "
                    f"$\\overline{{{A_}{B_}}}=\\ro{{{k1 * x + c1}}}$ cm")
        pts = tri_angulos(a, b)
        fig = poli(pts, [A_, B_, C_], 0.55)
        return F.con(f"$\\triangle {A_}{B_}{C_}\\cong\\triangle {P}{Qn}{Rr}$. Si $\\overline{{{B_}{C_}}}={L1}$ cm, "
                     f"$\\overline{{{A_}{C_}}}={L2}$ cm, $\\angle {A_}={a}^\\circ$ y $\\angle {B_}={b}^\\circ$, calcula "
                     f"$\\overline{{{Qn}{Rr}}}$, $\\overline{{{P}{Rr}}}$ y $\\angle {Rr}$.", fig), \
            f"$\\overline{{{Qn}{Rr}}}=\\ro{{{L1}}}$ cm, $\\overline{{{P}{Rr}}}=\\ro{{{L2}}}$ cm y $\\angle {Rr}=\\angle {C_}=\\ro{{{180 - a - b}^\\circ}}$"

    CTX = ["un terreno", "una plaza", "un jardín", "un huerto", "un parque", "un patio", "un estacionamiento"]

    def problemas(d, r):
        lugar = r.choice(CTX)
        if d == "B":
            L = sorted(r.sample(range(5, 60), 3))
            if L[2] >= L[0] + L[1]:
                return None
            pm = r.choice([500, 800, 1200, 1500, 2000])
            return (f"Se quiere cercar {lugar} triangular de lados ${L[0]}$ m, ${L[1]}$ m y ${L[2]}$ m. Si el metro de cerca cuesta "
                    f"\\${num_(pm)}, ¿cuánto se gasta?", f"Perímetro ${sum(L)}$ m: ${sum(L)}\\cdot{num_(pm)}=\\ro{{\\${num_(sum(L) * pm)}}}$")
        if d == "M":
            a, b = r.randint(5, 40), r.randint(4, 40)
            if b >= 2 * a:
                return None
            return (f"Con ${2 * a + b}$ m de cuerda se marca {lugar} con forma de triángulo isósceles de base ${b}$ m. "
                    f"¿Cuánto mide cada lado igual?", f"$\\dfrac{{{2 * a + b}-{b}}}{{2}}=\\ro{{{a}}}$ m")
        a = r.randint(30, 80)
        e = r.randint(a + 20, 170)
        b, c = e - a, 180 - e
        if b < 15 or c < 15:
            return None
        return (f"En un triángulo, un ángulo interior mide ${a}^\\circ$ y el ángulo exterior en otro vértice mide ${180 - b}^\\circ$. "
                f"Calcula los tres ángulos interiores.",
                f"$\\ro{{{a}^\\circ}}$, $\\ro{{{b}^\\circ}}$ (suplemento del exterior) y $\\ro{{{c}^\\circ}}$")

    return [
        S("01", "Notación del triángulo", "representacion", "Usa la notación: vértices con mayúscula y el lado opuesto a cada vértice.", notacion, cols=2, cols_sol=1),
        S("02", "Clasificar según sus lados", "practica", "Compara las medidas de los tres lados.", por_lados, difs="BM", cols=1, cols_sol=1),
        S("02", "Clasificar según sus ángulos", "practica", "Calcula el ángulo que falta y compáralo con $90^\\circ$.", por_angulos, cols=1, cols_sol=1),
        S("03", "Ángulos interiores y exteriores", "practica", "Los ángulos interiores suman $180^\\circ$; el exterior es la suma de los dos interiores no adyacentes.", interiores, cols=2, cols_sol=1),
        S("04", "Triángulos isósceles y equiláteros", "practica", "En el isósceles los ángulos basales son iguales; en el equilátero los tres miden $60^\\circ$.", isosceles, cols=2, cols_sol=1),
        S("05", "Desigualdad triangular", "practica", "Cada lado es menor que la suma de los otros dos y mayor que su diferencia.", desigualdad, cols=1, cols_sol=1),
        S("06", "Reconocer el criterio", "representacion", "Observa qué lados y ángulos están marcados como iguales.", lim(criterio, 5), cols=2, cols_sol=1, difs="B"),
        S("06", "Elementos correspondientes", "practica", "En triángulos congruentes, los elementos correspondientes son iguales.", correspondencia, cols=1, cols_sol=1),
        S("07", "Problemas con triángulos", "problema_rutinario", "Haz un dibujo y anota los datos antes de calcular.", problemas, cols=1, cols_sol=1),
    ]


def tri_elementos(pts, nombres=("A", "B", "C"), altura=None, bisectrices=False, transversales=False, mediana=False,
                  simetrales=False, punto=None, scale=0.65):
    """Triángulo con elementos secundarios. altura: índice del vértice desde el que se traza (pie con ángulo recto)."""
    F = Fig(scale)
    c = (sum(p[0] for p in pts) / 3, sum(p[1] for p in pts) / 3)
    for k, (x, y) in enumerate(pts):
        F.pt("ABC"[k], x, y, nombres[k], pos_fuera((x, y), c))
    F.draw("\\draw[fig] (A) -- (B) -- (C) -- cycle;")
    A, B, C = pts
    if altura is not None:
        v = "ABC"[altura]
        P, Q1, Q2 = pts[altura], pts[(altura + 1) % 3], pts[(altura + 2) % 3]
        dx, dy = Q2[0] - Q1[0], Q2[1] - Q1[1]
        t = ((P[0] - Q1[0]) * dx + (P[1] - Q1[1]) * dy) / (dx * dx + dy * dy)
        F.pt("H", Q1[0] + t * dx, Q1[1] + t * dy)
        if t < 0 or t > 1:
            ext = "ABC"[(altura + 1) % 3] if t < 0 else "ABC"[(altura + 2) % 3]
            F.draw(f"\\draw[aux] ({ext}) -- (H);")
        F.draw(f"\\draw[thin] ({v}) -- (H) node[midway, right, font=\\small] {{$h$}};")
        F.arco("H", v, "ABC"[(altura + 1) % 3] if 0 < t else "ABC"[(altura + 2) % 3], recto=True)
    if bisectrices:
        a, b, cc = math.dist(B, C), math.dist(C, A), math.dist(A, B)
        I = ((a * A[0] + b * B[0] + cc * C[0]) / (a + b + cc), (a * A[1] + b * B[1] + cc * C[1]) / (a + b + cc))
        F.pt("I", *I, "I", "above")
        F.draw("\\draw[thin] (A) -- (I) -- (B); \\fill (I) circle (1.2pt);")
        for v, p1, p2 in (("A", "B", "I"), ("A", "I", "C"), ("B", "I", "A"), ("B", "C", "I")):
            F.arco(v, p1, p2, "", r=6 if v == "A" else 5)
    if transversales:
        mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)  # noqa: E731
        F.pt("M", *mid(A, B), "M", "below")
        F.pt("N", *mid(B, C), "N", pos_fuera(mid(B, C), c))
        F.pt("Gg", *c, "G", "above left")
        F.draw("\\draw[thin] (C) -- (M) (A) -- (N); \\fill (Gg) circle (1.2pt);")
        F.draw("\\draw[l1] (A) -- (M); \\draw[l1] (M) -- (B);")
    if mediana:
        F.pt("D", (A[0] + C[0]) / 2, (A[1] + C[1]) / 2, "D", "left")
        F.pt("E", (B[0] + C[0]) / 2, (B[1] + C[1]) / 2, "E", "right")
        F.draw("\\draw[thin] (D) -- (E); \\draw[l1] (A) -- (D); \\draw[l1] (D) -- (C); \\draw[l2] (C) -- (E); \\draw[l2] (E) -- (B);")
    if punto:
        n, (x, y), pos = punto
        F.pt("Pp", x, y, n, pos)
        F.draw("\\fill (Pp) circle (1.3pt);")
    return F.tex()


def ubica(angs):
    m = max(angs)
    return "dentro" if m < 90 else ("en el vértice del ángulo recto" if m == 90 else "fuera")


# ====================================================================== 7B · Elementos secundarios
def sec():
    cod = "7B-GEO-SEC"
    F = reg(cod)

    def punto_medio(d, r):
        X, Y = r.sample(LETRAS[:12], 2)
        if d == "B":
            L = r.randint(3, 40) + r.choice([0, 0, 0.4, 0.6, 0.8])
            return F.con(f"$M$ es el punto medio de $\\overline{{{X}{Y}}}$ y $\\overline{{{X}{Y}}}={N(L)}$ cm. Calcula $\\overline{{{X}M}}$.",
                         recta_puntos([X, "M", Y], [0, 1.6, 3.2], flechas=False)), f"$\\dfrac{{{N(L)}}}{{2}}=\\ro{{{N(L / 2)}}}$ cm"
        p, s_ = r.sample(range(1, 7), 2)
        x = r.randint(2, 12)
        q = r.randint(-5, 12)
        t = p * x + q - s_ * x
        v = p * x + q
        if v <= 0:
            return None
        return F.con(f"$M$ es el punto medio de $\\overline{{{X}{Y}}}$, con $\\overline{{{X}M}}={expr(p, q)}$ y "
                     f"$\\overline{{M{Y}}}={expr(s_, t)}$ (en cm). Calcula $x$ y $\\overline{{{X}{Y}}}$.",
                     recta_puntos([X, "M", Y], [0, 1.6, 3.2], flechas=False)), \
            f"${expr(p, q)}={expr(s_, t)}$: $x=\\ro{{{x}}}$; $\\overline{{{X}{Y}}}=2\\cdot{v}=\\ro{{{2 * v}}}$ cm"

    def bisectriz(d, r):
        if d == "A":
            p, s_ = r.sample(range(1, 7), 2)
            x = r.randint(3, 15)
            v = r.randint(15, 85)
            q, t = v - p * x, v - s_ * x
            fig = geo.rayos([0, v, 2 * v], [(0, 1, "\\alpha"), (1, 2, "\\beta")], nombres=["A", "C", "B"], scale=0.75)
            return F.con(f"$\\overrightarrow{{OC}}$ es bisectriz del $\\angle AOB$, con $\\alpha=({expr(p, q)})^\\circ$ y "
                         f"$\\beta=({expr(s_, t)})^\\circ$. Calcula $x$ y $\\angle AOB$.", fig), \
                f"$\\alpha=\\beta$: $x=\\ro{{{x}}}$ y $\\angle AOB=\\ro{{{2 * v}^\\circ}}$"
        a = ang_rand(r, d, 20, 178)
        v = a / 3600
        fig = geo.rayos([0, v / 2, v], [(0, 1, "\\alpha"), (1, 2, "\\alpha")], nombres=["A", "C", "B"], scale=0.75)
        return F.con(f"$\\overrightarrow{{OC}}$ es bisectriz del $\\angle AOB={gs(a)}$. Calcula $\\alpha$.", fig), \
            f"$\\alpha=\\dfrac{{{gs(a)}}}{{2}}=\\ro{{{G(Q(a, 7200))}}}$"

    def distancia(d, r):
        h = r.randint(5, 8)
        y0 = r.randint(1, h - 2) if d != "B" else 0
        n = 2 if d == "B" else 3
        noms = letras(r, n)
        pts = []
        for _ in range(n):
            pts.append((r.randint(1, 9), r.choice([y for y in range(0, h + 1) if y != y0])))
        if len({p[1] for p in pts}) < n:
            return None
        s = [f"\\draw[gray!35, very thin] (0,0) grid (10,{h});", f"\\draw[line width=1pt] (-0.3,{y0}) -- (10.3,{y0}) node[right] {{$L$}};"]
        for m, (x, y) in zip(noms, pts):
            s.append(f"\\fill ({x},{y}) circle (2.5pt) node[above right, inner sep=1pt, font=\\small] {{${m}$}};")
        dist = [abs(y - y0) for _, y in pts]
        t = "Cada cuadrado mide $1$ cm. Calcula la distancia de cada punto a la recta $L$."
        if d == "A":
            t += " ¿Cuál está más cerca?"
        sol = ", ".join(f"${m}$: $\\ro{{{v}}}$ cm" for m, v in zip(noms, dist))
        if d == "A":
            mn = min(dist)
            if dist.count(mn) > 1:
                return None
            sol += f"; la más cercana es ${noms[dist.index(mn)]}$"
        return F.con(t, tikz(s, 0.4)), sol + " (por la perpendicular)"

    def construcciones(d, r):
        if d == "B":
            L = r.randint(3, 14) + r.choice([0, 0.4, 0.6])
            ops = sorted({round(L / 2 - 1, 1), round(L / 2, 2), round(L / 2 + 1, 1)})
            return (f"Para trazar la simetral de un segmento de ${N(L)}$ cm se hacen dos arcos con centro en los extremos. "
                    f"¿Cuál abertura del compás sirve: ${N(ops[0])}$ cm, ${N(ops[1])}$ cm o ${N(ops[2])}$ cm? ¿Por qué?",
                    f"\\ro{{${N(ops[2])}$ cm}}: el radio debe ser mayor que la mitad, ${N(L / 2)}$ cm, para que los arcos se corten.")
        base = r.choice([60, 90, 120, 180])
        k = r.randint(1, 4) if d == "M" else r.randint(2, 4)
        como = {60: "se construye un triángulo equilátero (ángulo de $60^\\circ$)", 90: "se traza una perpendicular ($90^\\circ$)",
                120: "se construyen dos ángulos de $60^\\circ$ consecutivos", 180: "se toma un ángulo extendido"}[base]
        if d == "M":
            return (f"Con regla y compás {como} y luego se traza la bisectriz {k} {'vez' if k == 1 else 'veces'} seguidas "
                    f"(siempre del ángulo más pequeño obtenido). ¿Qué ángulo resulta?",
                    f"$\\dfrac{{{base}^\\circ}}{{{2 ** k}}}=\\ro{{{G(Q(base, 2 ** k))}}}$")
        b2 = r.choice([60, 90])
        a1, a2 = Q(base, 2 ** k), Q(b2, 2 ** r.randint(0, 2))
        if a1 == a2:
            return None
        return (f"Con regla y compás solo se pueden copiar ángulos, trazar perpendiculares, construir $60^\\circ$ y bisectrices. "
                f"Explica cómo construir un ángulo de ${G(a1 + a2)}$.",
                f"Por ejemplo, ${G(a2)}+{G(a1)}=\\ro{{{G(a1 + a2)}}}$: se construye ${G(a2)}$ y a continuación se copia ${G(a1)}$ "
                f"(obtenido con bisectrices).")

    def alturas(d, r):
        if d == "B":
            a = r.randint(20, 110)
            b = r.randint(20, 160 - a)
            c = 180 - a - b
            if r.random() < 0.3:
                a, b, c = 90, r.randint(20, 70), 0
                c = 90 - b
            return (f"Los ángulos de un triángulo miden ${a}^\\circ$, ${b}^\\circ$ y ${c}^\\circ$. ¿Dónde está su ortocentro: dentro, "
                    f"fuera o sobre el triángulo?", R(ubica([a, b, c])) + (" del triángulo" if max(a, b, c) != 90 else ""))
        if d == "M":
            b = r.randint(3, 20)
            h = r.randint(2, 16) + r.choice([0, 0.5])
            A_ = b * h / 2
            pts = [(0, 0), (4, 0), (r.uniform(0.6, 3.4), r.uniform(1.8, 2.8))]
            fig = tri_elementos(pts, altura=2)
            return F.con(f"El área del $\\triangle ABC$ es ${N(A_)}$ cm$^2$ y $\\overline{{AB}}={b}$ cm. Calcula la altura $h$.", fig), \
                f"$h=\\dfrac{{2\\cdot{N(A_)}}}{{{b}}}=\\ro{{{N(h)}}}$ cm"
        a, ha, b = r.randint(4, 24), r.randint(3, 20), r.randint(4, 24)
        if a == b or (a * ha) % b:
            return None
        return (f"En un triángulo, el lado $a={a}$ cm tiene altura $h_a={ha}$ cm, y el lado $b={b}$ cm. Calcula la altura $h_b$.",
                f"El área es la misma: ${a}\\cdot{ha}={b}\\cdot h_b$, $h_b=\\ro{{{a * ha // b}}}$ cm")

    def altura_malla(d, r):
        b = r.randint(3, 8)
        h = r.randint(2, 6)
        cx = r.randint(-2, b + 2) if d != "B" else r.randint(1, b - 1)
        x0 = max(0, -cx) + 1
        w = max(b, cx) - min(0, cx) + 2
        A_, B_, C_ = (x0, 1), (x0 + b, 1), (x0 + cx, 1 + h)
        s = [f"\\draw[gray!35, very thin] (0,0) grid ({w},{h + 2});",
             f"\\draw[fig] ({A_[0]},{A_[1]}) -- ({B_[0]},{B_[1]}) -- ({C_[0]},{C_[1]}) -- cycle;"]
        for n, p, pos in (("A", A_, "below left"), ("B", B_, "below right"), ("C", C_, "above")):
            s.append(f"\\node[{pos}, inner sep=1pt, font=\\small] at ({p[0]},{p[1]}) {{${n}$}};")
        dentro = 0 < cx < b
        pie = "dentro del lado $\\overline{AB}$" if dentro else ("en el vértice" if cx in (0, b) else "fuera de $\\overline{AB}$, en su prolongación")
        t = "Dibuja la altura desde $C$ y mide su longitud contando cuadrados. ¿Dónde cae su pie?"
        if d == "A":
            t = "Dibuja la altura desde $C$. ¿Cuánto mide? ¿Dónde cae su pie? Clasifica el triángulo según sus ángulos."
            if dentro:
                return None
        sol = f"$h=\\ro{{{h}}}$; el pie cae {R(pie)}"
        if d == "A":
            sol += " (obtusángulo)" if cx not in (0, b) else " (rectángulo)"
        return F.con(t, tikz(s, 0.4)), sol

    def circuncentro(d, r):
        if d == "B":
            a = r.randint(20, 110)
            b = r.randint(20, 160 - a)
            c = 180 - a - b
            if r.random() < 0.3:
                a, b = 90, r.randint(20, 70)
                c = 90 - b
            return (f"Un triángulo tiene ángulos de ${a}^\\circ$, ${b}^\\circ$ y ${c}^\\circ$. ¿Dónde está su circuncentro?",
                    R({"dentro": "dentro del triángulo", "fuera": "fuera del triángulo"}.get(ubica([a, b, c]), "en el punto medio de la hipotenusa")))
        if d == "M":
            cx, cy = r.randint(-5, 3), r.randint(-4, 2)
            u, v = 2 * r.randint(1, 4) * r.choice([1, -1]), 2 * r.randint(1, 3) * r.choice([1, -1])
            C_ = (cx, cy)
            A_ = (cx + u, cy)
            B_ = (cx, cy + v)
            O = ((A_[0] + B_[0]) / 2, (A_[1] + B_[1]) / 2)
            xm, xM, ym, yM = caja_plano([A_, B_, C_])
            cen = ((A_[0] + B_[0] + C_[0]) / 3, (A_[1] + B_[1] + C_[1]) / 3)
            fig = plano(xm, xM, ym, yM, puntos=[(n, p, pos_fuera(p, cen)) for n, p in (("A", A_), ("B", B_), ("C", C_))],
                        polis=[[A_, B_, C_]], scale=0.42)
            return F.con("El triángulo $ABC$ es rectángulo en $C$. Escribe las coordenadas de su circuncentro.", fig), \
                f"Es el punto medio de la hipotenusa $\\overline{{AB}}$: $\\ro{{({N(O[0])},{N(O[1])})}}$"
        p, s_ = r.sample(range(1, 7), 2)
        x = r.randint(2, 10)
        q = r.randint(-4, 10)
        t = p * x + q - s_ * x
        v = p * x + q
        if v <= 0:
            return None
        fig = tri_elementos(tri_angulos(r.randint(45, 75), r.randint(45, 75)), punto=("O", (2, 0.9), "below"))
        return F.con(f"$O$ es el circuncentro del $\\triangle ABC$. Si $\\overline{{OA}}={expr(p, q)}$ y $\\overline{{OB}}={expr(s_, t)}$ "
                     f"(en cm), calcula $x$ y $\\overline{{OC}}$.", fig), \
            f"El circuncentro equidista de los vértices: $x=\\ro{{{x}}}$ y $\\overline{{OC}}=\\ro{{{v}}}$ cm"

    def incentro(d, r):
        a = r.randint(30, 100)
        b = r.randint(30, 150 - a)
        c = 180 - a - b
        if c < 20:
            return None
        pts = tri_angulos(a, b)
        fig = tri_elementos(pts, bisectrices=True)
        if d == "B":
            if a % 2 or b % 2:
                return None
            return F.con(f"$I$ es el incentro del $\\triangle ABC$, con $\\angle A={a}^\\circ$ y $\\angle B={b}^\\circ$. Calcula "
                         f"$\\angle IAB$ y $\\angle IBA$.", fig), f"$\\ro{{{a // 2}^\\circ}}$ y $\\ro{{{b // 2}^\\circ}}$ (las bisectrices dividen en mitades)"
        if d == "M":
            return F.con(f"$I$ es el incentro del $\\triangle ABC$, con $\\angle A={a}^\\circ$ y $\\angle B={b}^\\circ$. Calcula $\\angle AIB$.", fig), \
                f"$180^\\circ-{G(Q(a, 2))}-{G(Q(b, 2))}=\\ro{{{G(180 - Q(a + b, 2))}}}$"
        return F.con(f"$I$ es el incentro del $\\triangle ABC$ y $\\angle AIB={G(90 + Q(c, 2))}$. Calcula $\\angle C$.", fig), \
            f"$\\angle AIB=90^\\circ+\\dfrac{{\\angle C}}{{2}}$: $\\angle C=\\ro{{{c}^\\circ}}$"

    def inradio(d, r):
        P = r.randint(12, 60)
        rr = r.randint(1, 6) + r.choice([0, 0.5])
        A_ = P * rr / 2
        return (f"Un triángulo tiene perímetro ${P}$ cm y área ${N(A_)}$ cm$^2$. Calcula la distancia del incentro a cada lado.",
                f"$A=\\dfrac{{r\\cdot P}}{{2}}$: $r=\\dfrac{{2\\cdot{N(A_)}}}{{{P}}}=\\ro{{{N(rr)}}}$ cm")

    def baricentro(d, r):
        fig = tri_elementos(tri_angulos(r.randint(45, 80), r.randint(40, 75)), transversales=True)
        if d == "B":
            t = 3 * r.randint(2, 15)
            return F.con(f"$G$ es el baricentro y la transversal $\\overline{{CM}}$ mide ${t}$ cm. Calcula $\\overline{{CG}}$ y $\\overline{{GM}}$.", fig), \
                f"$\\overline{{CG}}=\\ro{{{2 * t // 3}}}$ cm y $\\overline{{GM}}=\\ro{{{t // 3}}}$ cm (razón $2:1$)"
        if d == "M":
            gm = r.randint(2, 15) + r.choice([0, 0.5])
            return F.con(f"$G$ es el baricentro y $\\overline{{GN}}={N(gm)}$ cm. Calcula $\\overline{{AG}}$ y la transversal $\\overline{{AN}}$.", fig), \
                f"$\\overline{{AG}}=2\\cdot{N(gm)}=\\ro{{{N(2 * gm)}}}$ cm y $\\overline{{AN}}=\\ro{{{N(3 * gm)}}}$ cm"
        while True:
            A_ = (r.randint(-6, 6), r.randint(-5, 5))
            B_ = (r.randint(-6, 6), r.randint(-5, 5))
            C_ = (r.randint(-6, 6), r.randint(-5, 5))
            if (A_[0] + B_[0] + C_[0]) % 3 == 0 and (A_[1] + B_[1] + C_[1]) % 3 == 0:
                ar = abs((B_[0] - A_[0]) * (C_[1] - A_[1]) - (C_[0] - A_[0]) * (B_[1] - A_[1]))
                if ar >= 12:
                    break
        Gc = ((A_[0] + B_[0] + C_[0]) // 3, (A_[1] + B_[1] + C_[1]) // 3)
        cen = Gc
        fig = plano(*caja_plano([A_, B_, C_]), puntos=[(n, p, pos_fuera(p, cen)) for n, p in (("A", A_), ("B", B_), ("C", C_))],
                    polis=[[A_, B_, C_]], scale=0.38)
        prom = f"\\left(\\dfrac{{{A_[0]}+{B_[0]}+{C_[0]}}}{{3}},\\dfrac{{{A_[1]}+{B_[1]}+{C_[1]}}}{{3}}\\right)".replace("+-", "-")
        return F.con("Lee las coordenadas de los vértices y calcula las del baricentro $G$ (promedio de las coordenadas).", fig), \
            f"${prom}=\\ro{{({Gc[0]},{Gc[1]})}}$"

    def medianas(d, r):
        fig = tri_elementos(tri_angulos(r.randint(45, 80), r.randint(40, 75)), mediana=True)
        if d == "B":
            ab = r.randint(4, 40) + r.choice([0, 0.4])
            if r.random() < 0.5:
                return F.con(f"$D$ y $E$ son los puntos medios de $\\overline{{AC}}$ y $\\overline{{BC}}$, y $\\overline{{AB}}={N(ab)}$ cm. "
                             f"Calcula $\\overline{{DE}}$.", fig), f"$\\dfrac{{{N(ab)}}}{{2}}=\\ro{{{N(ab / 2)}}}$ cm"
            return F.con(f"$D$ y $E$ son los puntos medios de $\\overline{{AC}}$ y $\\overline{{BC}}$, y $\\overline{{DE}}={N(ab)}$ cm. "
                         f"Calcula $\\overline{{AB}}$.", fig), f"$2\\cdot{N(ab)}=\\ro{{{N(2 * ab)}}}$ cm"
        if d == "M":
            L = sorted(r.sample(range(4, 40), 3))
            if L[2] >= L[0] + L[1]:
                return None
            if r.random() < 0.5:
                return (f"Un triángulo tiene lados de ${L[0]}$, ${L[1]}$ y ${L[2]}$ cm. Calcula el perímetro del triángulo que forman sus tres medianas.",
                        f"Cada mediana es la mitad del lado paralelo: $\\dfrac{{{sum(L)}}}{{2}}=\\ro{{{N(sum(L) / 2)}}}$ cm")
            A_ = 4 * r.randint(3, 60)
            return (f"Un triángulo tiene área ${A_}$ cm$^2$. ¿Cuál es el área del triángulo que forman sus tres medianas?",
                    f"Las medianas lo dividen en $4$ triángulos congruentes: $\\dfrac{{{A_}}}{{4}}=\\ro{{{A_ // 4}}}$ cm$^2$")
        p, s_ = r.randint(1, 5), r.randint(1, 5)
        x = r.randint(2, 10)
        q = r.randint(-3, 8)
        de = p * x + q
        if de <= 0 or 2 * p == s_:
            return None
        t = 2 * de - s_ * x
        return F.con(f"$D$ y $E$ son los puntos medios de $\\overline{{AC}}$ y $\\overline{{BC}}$, $\\overline{{DE}}={expr(p, q)}$ y "
                     f"$\\overline{{AB}}={expr(s_, t)}$ (en cm). Calcula $x$ y $\\overline{{AB}}$.", fig), \
            f"$2({expr(p, q)})={expr(s_, t)}$: $x=\\ro{{{x}}}$ y $\\overline{{AB}}=\\ro{{{2 * de}}}$ cm"

    def especiales(d, r):
        if d == "B":
            h = 3 * r.randint(2, 20)
            return (f"En un triángulo equilátero de altura ${h}$ cm, el ortocentro, el baricentro, el circuncentro y el incentro coinciden "
                    f"en un punto $P$. ¿A qué distancia está $P$ de cada vértice y de cada lado?",
                    f"De cada vértice $\\dfrac{{2}}{{3}}\\cdot{h}=\\ro{{{2 * h // 3}}}$ cm; de cada lado $\\ro{{{h // 3}}}$ cm")
        if d == "M":
            b = r.randint(4, 30)
            g_ = r.randint(40, 150)
            fig = tri_elementos([(0, 0), (3, 0), (1.5, 1.5 / math.tan(math.radians(g_ / 2)))], altura=2)
            return F.con(f"El $\\triangle ABC$ es isósceles de base $\\overline{{AB}}={b}$ cm y $\\angle C={g_}^\\circ$. La altura desde $C$ "
                         f"es también bisectriz y transversal de gravedad. ¿En qué partes divide a la base y al $\\angle C$?", fig), \
                f"Base en dos partes de $\\ro{{{N(b / 2)}}}$ cm; ángulo en dos de $\\ro{{{G(Q(g_, 2))}}}$"
        og = r.randint(1, 15) + r.choice([0, 0.5])
        k = r.choice(["og", "oh", "gh"])
        dato = {"og": f"$\\overline{{OG}}={N(og)}$ cm", "oh": f"$\\overline{{OH}}={N(3 * og)}$ cm", "gh": f"$\\overline{{GH}}={N(2 * og)}$ cm"}[k]
        return (f"En la recta de Euler, $G$ está entre $O$ (circuncentro) y $H$ (ortocentro), con $\\overline{{GH}}=2\\cdot\\overline{{OG}}$. "
                f"Si {dato}, calcula las otras dos distancias.",
                f"$\\overline{{OG}}=\\ro{{{N(og)}}}$, $\\overline{{GH}}=\\ro{{{N(2 * og)}}}$ y $\\overline{{OH}}=\\ro{{{N(3 * og)}}}$ cm")

    def problemas(d, r):
        if d == "B":
            k = r.choice([("una antena que quede a la misma distancia de tres pueblos", "circuncentro (cruce de las simetrales)"),
                          ("una fuente que quede a la misma distancia de los tres bordes de una plaza triangular", "incentro (cruce de las bisectrices)"),
                          ("el punto donde una placa triangular se equilibra sobre un dedo", "baricentro (cruce de las transversales de gravedad)"),
                          ("un faro a igual distancia de tres boyas", "circuncentro (cruce de las simetrales)"),
                          ("una banca a igual distancia de los tres lados de un jardín triangular", "incentro (cruce de las bisectrices)"),
                          ("el centro de gravedad de un cartel triangular", "baricentro (cruce de las transversales de gravedad)")])
            return f"¿Qué punto notable del triángulo conviene para ubicar {k[0]}?", R(k[1])
        if d == "M":
            c = 2 * r.randint(5, 60)
            lug = r.choice(["una plaza", "un parque", "un campo", "un terreno"])
            return (f"{lug.capitalize()} tiene forma de triángulo rectángulo con hipotenusa de ${c}$ m. Se instalará un foco a la misma "
                    f"distancia de las tres esquinas. ¿Dónde va y a qué distancia de cada esquina queda?",
                    f"En el punto medio de la hipotenusa (circuncentro): a $\\ro{{{c // 2}}}$ m")
        while True:
            pts = [(r.randint(0, 9), r.randint(0, 7)) for _ in range(3)]
            sx_, sy_ = sum(p[0] for p in pts), sum(p[1] for p in pts)
            ar = abs((pts[1][0] - pts[0][0]) * (pts[2][1] - pts[0][1]) - (pts[2][0] - pts[0][0]) * (pts[1][1] - pts[0][1]))
            if sx_ % 3 == 0 and sy_ % 3 == 0 and ar >= 14:
                break
        Gc = (sx_ // 3, sy_ // 3)
        fig = malla(10, 8, polis=[pts], puntos=[(n, p, pos_fuera(p, Gc)) for n, p in zip("PQR", pts)], scale=0.4)
        return F.con("Una placa triangular $PQR$ se apoya en un solo punto. Cada cuadrado mide $10$ cm y el vértice inferior "
                     "izquierdo de la cuadrícula es el $(0,0)$. ¿En qué punto debe apoyarse para quedar en equilibrio?", fig), \
            f"En el baricentro: $\\ro{{({Gc[0]},{Gc[1]})}}$, es decir, a ${Gc[0] * 10}$ cm a la derecha y ${Gc[1] * 10}$ cm hacia arriba"

    return [
        S("01", "Punto medio de un segmento", "practica", "El punto medio divide al segmento en dos partes iguales.", punto_medio, cols=2, cols_sol=1, difs="BM"),
        S("01", "Bisectriz de un ángulo", "practica", "La bisectriz divide al ángulo en dos ángulos iguales.", bisectriz, cols=2, cols_sol=1),
        S("01", "Distancia de un punto a una recta", "representacion", "La distancia se mide por la perpendicular a la recta.", distancia, cols=1, cols_sol=1),
        S("02", "Construcciones con regla y compás", "problema_no_rutinario", "Piensa en qué permite hacer cada instrumento.", construcciones, cols=1, cols_sol=1),
        S("03", "Alturas y ortocentro", "practica", "La altura es perpendicular al lado (o a su prolongación) y pasa por el vértice opuesto.", alturas, cols=1, cols_sol=1),
        S("03", "Alturas en la cuadrícula", "representacion", "Cuenta cuadrados en la dirección perpendicular a la base.", altura_malla, cols=2, cols_sol=1),
        S("04", "Simetrales y circuncentro", "practica", "El circuncentro equidista de los tres vértices.", circuncentro, cols=1, cols_sol=1),
        S("05", "Bisectrices e incentro", "practica", "El incentro está en el cruce de las bisectrices y equidista de los tres lados.", incentro, cols=2, cols_sol=1),
        S("05", "Distancia del incentro a los lados", "problema_rutinario", "Divide el triángulo en tres triángulos con vértice en el incentro.", inradio, cols=1, cols_sol=1, difs="MA"),
        S("06", "Baricentro", "practica", "El baricentro divide cada transversal de gravedad en razón $2:1$ desde el vértice.", baricentro, cols=2, cols_sol=1),
        S("07", "Medianas del triángulo", "practica", "La mediana une puntos medios de dos lados: es paralela al tercero y mide su mitad.", medianas, cols=2, cols_sol=1),
        S("08", "Casos especiales y recta de Euler", "problema_rutinario", "Usa las propiedades del triángulo equilátero, del isósceles y de la recta de Euler.", especiales, cols=1, cols_sol=1),
        S("09", "Problemas con puntos notables", "problema_rutinario", "Decide qué punto notable resuelve el problema.", problemas, cols=1, cols_sol=1),
    ]



def area_pol(pts):
    return abs(sum(pts[i][0] * pts[i - 1][1] - pts[i - 1][0] * pts[i][1] for i in range(len(pts)))) / 2


def cuadrilatero(tipo, r):
    """Vértices enteros (antihorario desde abajo a la izquierda) de un cuadrilátero del tipo pedido."""
    b, h = r.randint(2, 6), r.randint(2, 4)
    s_ = r.randint(1, 3)
    if tipo == "cuadrado":
        return [(0, 0), (b, 0), (b, b), (0, b)]
    if tipo == "rectángulo":
        if b == h:
            b += 1
        return [(0, 0), (b, 0), (b, h), (0, h)]
    if tipo == "romboide":
        return [(0, 0), (b, 0), (b + s_, h), (s_, h)]
    if tipo == "rombo":
        a, c = r.randint(1, 3), r.randint(1, 3)
        if a == c:
            c += 1
        return [(a, 0), (2 * a, c), (a, 2 * c), (0, c)]
    if tipo == "trapecio isósceles":
        k = r.randint(1, 2)
        return [(0, 0), (b + 2 * k, 0), (b + k, h), (k, h)]
    if tipo == "trapecio rectángulo":
        return [(0, 0), (b + s_, 0), (b, h), (0, h)]
    if tipo == "trapecio escaleno":
        return [(0, 0), (b + 3, 0), (b + 2, h), (1 if s_ == 1 else 0, h)] if s_ != 2 else [(0, 0), (b + 3, 0), (b, h), (2, h)]
    return [(0, 0), (b + 1, 0), (b + 2, h + 1), (1, h - 1 if h > 2 else h + 2)]


PARALELOS = {"cuadrado": 2, "rectángulo": 2, "romboide": 2, "rombo": 2, "trapecio isósceles": 1, "trapecio rectángulo": 1,
             "trapecio escaleno": 1, "trapezoide": 0}


def ortogonal(r, w=7, h=5):
    """Polígono ortogonal (sin huecos) en la cuadrícula: rectángulo al que se le quitan una o dos esquinas."""
    W, H = r.randint(4, w), r.randint(3, h)
    pts = [(0, 0), (W, 0), (W, H), (0, H)]
    cortes = r.sample(range(4), r.randint(1, 2))
    out = []
    for k, (x, y) in enumerate(pts):
        if k in cortes:
            dx, dy = r.randint(1, W // 2), r.randint(1, H - 1)
            sx_ = 1 if x == 0 else -1
            sy_ = 1 if y == 0 else -1
            p1 = (x, y + sy_ * dy)
            p2 = (x + sx_ * dx, y + sy_ * dy)
            p3 = (x + sx_ * dx, y)
            out += [p1, p2, p3] if k % 2 == 0 else [p3, p2, p1]
        else:
            out.append((x, y))
    return [(x + 1, y + 1) for x, y in out], W + 2, H + 2


def perim(pts):
    return sum(math.dist(pts[i], pts[i - 1]) for i in range(len(pts)))


# ====================================================================== 7B · Área y perímetro
def area():
    cod = "7B-GEO-AREA"
    F = reg(cod)
    TIPOS = list(PARALELOS)

    def reconocer(d, r):
        t = r.choice(TIPOS)
        pts = cuadrilatero(t, r)
        w = max(p[0] for p in pts) + 2
        hh = max(p[1] for p in pts) + 2
        pts = [(x + 1, y + 1) for x, y in pts]
        fig = malla(w, hh, polis=[pts], scale=0.4)
        if d == "B":
            return F.con("¿Qué cuadrilátero es? Fíjate en los lados paralelos, los lados iguales y los ángulos rectos.", fig), R(t.capitalize())
        return F.con("Clasifica el cuadrilátero e indica cuántos pares de lados paralelos tiene.", fig), \
            f"{R(t.capitalize())}: {R(PARALELOS[t])} par{'es' if PARALELOS[t] != 1 else ''}"

    def poligonos(d, r):
        n = r.randint(4, 20) if d != "A" else r.randint(7, 40)
        if d == "B":
            return (f"Desde un vértice de un polígono de {n} lados, ¿cuántas diagonales se pueden trazar y en cuántos triángulos queda dividido?",
                    f"$\\ro{{{n - 3}}}$ diagonales y $\\ro{{{n - 2}}}$ triángulos")
        if d == "M":
            return (f"Un polígono queda dividido en {n - 2} triángulos al trazar las diagonales desde un vértice. ¿Cuántos lados tiene?",
                    f"$n-2={n - 2}$: $\\ro{{{n}}}$ lados")
        return (f"Un polígono tiene {n * (n - 3) // 2} diagonales en total. ¿Cuántos lados tiene?",
                f"$\\dfrac{{n(n-3)}}{{2}}={n * (n - 3) // 2}$: $n(n-3)={n * (n - 3)}={n}\\cdot{n - 3}$, $n=\\ro{{{n}}}$")

    def paralelogramo_ang(d, r):
        a = r.randint(40, 85) if d == "B" else r.randint(35, 85) + r.choice([0, Q(1, 2)])
        fig = poli([(0, 0), (4, 0), (4 + 2.2 * math.cos(math.radians(a)), 2.2 * math.sin(math.radians(a))),
                    (2.2 * math.cos(math.radians(a)), 2.2 * math.sin(math.radians(a)))], ["A", "B", "C", "D"], 0.6,
                   angulos={0: "\\alpha", 1: "\\beta", 2: "\\gamma", 3: "\\delta"})
        if d == "A":
            k = r.randint(2, 5)
            a = Q(180, k + 1)
            return (f"En un paralelogramo, un ángulo mide {k} veces su ángulo vecino. Calcula los cuatro ángulos.",
                    f"$x+{k}x=180^\\circ$: dos de $\\ro{{{G(a)}}}$ y dos de $\\ro{{{G(k * a)}}}$")
        return F.con(f"$ABCD$ es un paralelogramo y $\\alpha={G(a)}$. Calcula $\\beta$, $\\gamma$ y $\\delta$.", fig), \
            f"$\\gamma=\\ro{{{G(a)}}}$ (opuestos) y $\\beta=\\delta=\\ro{{{G(180 - Q(a))}}}$ (consecutivos suplementarios)"

    def perimetro_malla(d, r):
        pts, w, h = ortogonal(r)
        u = {"B": 1, "M": r.choice([1, 2, 5]), "A": r.choice([2, 3, 5])}[d]
        fig = malla(w, h, polis=[pts], scale=0.4)
        P = perim(pts)
        if d == "A":
            return F.con(f"Cada cuadrado tiene lado ${u}$ cm. Calcula el perímetro y el área de la figura.", fig), \
                f"$P={int(P)}\\cdot{u}=\\ro{{{int(P) * u}}}$ cm y $A={int(area_pol(pts))}\\cdot{u * u}=\\ro{{{int(area_pol(pts)) * u * u}}}$ cm$^2$"
        return F.con(f"Cada cuadrado tiene lado ${u}$ cm. Calcula el perímetro de la figura.", fig), \
            (f"$\\ro{{{int(P)}}}$ cm" if u == 1 else f"${int(P)}\\cdot{u}=\\ro{{{int(P) * u}}}$ cm")

    def perimetro_txt(d, r):
        if d == "B":
            b, h = r.randint(2, 40), r.randint(2, 40)
            if b == h:
                return None
            return F.con(f"Calcula el perímetro del rectángulo si $b={b}$ cm y $h={h}$ cm.", _rect_bh()), \
                f"$2\\cdot{b}+2\\cdot{h}=\\ro{{{2 * b + 2 * h}}}$ cm"
        if d == "M":
            n = r.choice([3, 5, 6, 8, 10, 12])
            P = n * r.randint(2, 30) + r.choice([0, n * 0.5])
            nom = {3: "triángulo equilátero", 5: "pentágono regular", 6: "hexágono regular", 8: "octágono regular",
                   10: "decágono regular", 12: "dodecágono regular"}[n]
            return f"Un {nom} tiene perímetro ${N(P)}$ cm. ¿Cuánto mide cada lado?", f"${N(P)}:{n}=\\ro{{{N(P / n)}}}$ cm"
        h = r.randint(2, 20)
        k = r.randint(1, 15)
        P = 2 * (h + h + k)
        return (f"El largo de un rectángulo mide ${k}$ cm más que su ancho y su perímetro es ${P}$ cm. Calcula sus lados y su área.",
                f"$2(x+x+{k})={P}$: ancho $\\ro{{{h}}}$ cm, largo $\\ro{{{h + k}}}$ cm; área $\\ro{{{h * (h + k)}}}$ cm$^2$")

    def unidades(d, r):
        if d == "B":
            v = r.randint(2, 90)
            u = r.choice([("m^2", "cm^2", 10000), ("dm^2", "cm^2", 100), ("m^2", "dm^2", 100), ("cm^2", "mm^2", 100), ("km^2", "m^2", 1000000)])
            return f"Expresa ${v}$ {u[0][:-2]}$^2$ en {u[1][:-2]}$^2$.", f"${v}\\cdot{num_(u[2])}=\\ro{{{num_(v * u[2])}}}$ {u[1][:-2]}$^2$"
        if d == "M":
            v = r.randint(5, 9999)
            u = r.choice([("cm^2", "m^2", 10000), ("cm^2", "dm^2", 100), ("mm^2", "cm^2", 100), ("m^2", "km^2", 1000000)])
            return (f"Expresa ${num_(v)}$ {u[0][:-2]}$^2$ en {u[1][:-2]}$^2$.",
                    f"${num_(v)}:{num_(u[2])}=\\ro{{{N(v / u[2], 6)}}}$ {u[1][:-2]}$^2$")
        v = r.randint(2, 900) / 10
        return (f"Un campo mide ${N(v)}$ hectáreas ($1$ ha $=10.000$ m$^2$). ¿Cuántos m$^2$ y cuántos km$^2$ son?",
                f"$\\ro{{{N(v * 10000)}}}$ m$^2$ $=\\ro{{{N(v / 100, 4)}}}$ km$^2$")

    def area_malla(d, r):
        if d == "B":
            pts, w, h = ortogonal(r)
            return F.con("Cada cuadrado mide $1$ cm$^2$. Cuenta y calcula el área de la figura.", malla(w, h, polis=[pts], scale=0.4)), \
                f"$\\ro{{{int(area_pol(pts))}}}$ cm$^2$"
        while True:
            pts = [(r.randint(0, 7), r.randint(0, 5)) for _ in range(3)]
            ar = area_pol(pts)
            if ar >= 4 and (d == "A" or any(pts[i][1] == pts[j][1] for i in range(3) for j in range(i))):
                break
        pts = [(x + 1, y + 1) for x, y in pts]
        sol = f"$\\ro{{{N(ar)}}}$ cm$^2$"
        if d == "A":
            xs, ys = [p[0] for p in pts], [p[1] for p in pts]
            caja = (max(xs) - min(xs)) * (max(ys) - min(ys))
            sol = f"Rectángulo que lo encierra: ${caja}$; se restan los triángulos: $\\ro{{{N(ar)}}}$ cm$^2$"
        return F.con("Cada cuadrado mide $1$ cm$^2$. Calcula el área del triángulo" +
                     (" encerrándolo en un rectángulo." if d == "A" else "."), malla(9, 7, polis=[pts], scale=0.4)), sol

    def rect_paral(d, r):
        k = r.choice(["rect", "cuad", "paral"])
        if d == "B":
            b, h = r.randint(2, 30), r.randint(2, 30)
            if k == "cuad":
                return f"Calcula el área de un cuadrado de lado ${b}$ cm.", f"${b}^2=\\ro{{{b * b}}}$ cm$^2$"
            fig = _rect_bh() if k == "rect" else geo_area_paral()
            return F.con(f"Calcula el área del {'rectángulo' if k == 'rect' else 'paralelogramo'} si $b={b}$ cm y $h={h}$ cm.", fig), \
                f"${b}\\cdot{h}=\\ro{{{b * h}}}$ cm$^2$"
        if d == "M":
            b = r.randint(3, 25)
            h = r.randint(2, 25) + r.choice([0, 0.5])
            A_ = b * h
            fig = _rect_bh() if k != "paral" else geo_area_paral()
            fn = "rectángulo" if k != "paral" else "paralelogramo"
            return F.con(f"Un {fn} tiene área ${N(A_)}$ cm$^2$ y base $b={b}$ cm. Calcula su altura $h$.", fig), \
                f"$h={N(A_)}:{b}=\\ro{{{N(h)}}}$ cm"
        while True:
            A_ = (r.randint(0, 2), 1)
            b = r.randint(3, 6)
            h = r.randint(2, 4)
            s_ = r.randint(-2, 3)
            pts = [(A_[0] + 1, 1), (A_[0] + 1 + b, 1), (A_[0] + 1 + b + s_, 1 + h), (A_[0] + 1 + s_, 1 + h)]
            if min(p[0] for p in pts) >= 0 and s_ != 0:
                break
        u = r.choice([1, 2, 3])
        return F.con(f"Cada cuadrado tiene lado ${u}$ cm. Calcula el área del paralelogramo.", malla(10, h + 2, polis=[pts], scale=0.4)), \
            f"Base ${b * u}$ cm y altura ${h * u}$ cm: $\\ro{{{b * h * u * u}}}$ cm$^2$"

    def triangulo_area(d, r):
        if d == "B":
            b, h = r.randint(2, 30), r.randint(2, 30)
            return F.con(f"Calcula el área del triángulo si $b={b}$ cm y $h={h}$ cm.", _tri_bh()), \
                f"$\\dfrac{{{b}\\cdot{h}}}{{2}}=\\ro{{{N(b * h / 2)}}}$ cm$^2$"
        if d == "M":
            b, h = r.randint(2, 20), r.randint(2, 20)
            if r.random() < 0.5:
                return F.con(f"Un triángulo rectángulo tiene catetos de ${b}$ cm y ${h}$ cm. Calcula su área.",
                             poli([(0, 0), (3.2, 0), (0, 3.2 * h / b if h <= b else 3.2)], None, 0.55, rectos=(0,))), \
                    f"$\\dfrac{{{b}\\cdot{h}}}{{2}}=\\ro{{{N(b * h / 2)}}}$ cm$^2$"
            A_ = b * h / 2
            return F.con(f"Un triángulo tiene área ${N(A_)}$ cm$^2$ y altura $h={h}$ cm. Calcula la base $b$.", _tri_bh()), \
                f"$b=\\dfrac{{2\\cdot{N(A_)}}}{{{h}}}=\\ro{{{b}}}$ cm"
        b, h = r.randint(4, 20), r.randint(4, 20)
        return (f"Un triángulo y un rectángulo tienen la misma área. El rectángulo mide ${b}$ cm por ${h}$ cm y el triángulo tiene base "
                f"${2 * b}$ cm. ¿Cuál es la altura del triángulo?",
                f"$\\dfrac{{{2 * b}\\cdot h}}{{2}}={b * h}$: $h=\\ro{{{h}}}$ cm")

    def rombo_trap(d, r):
        if r.random() < 0.5:
            D_, d_ = r.randint(4, 30), r.randint(2, 28)
            if D_ <= d_:
                D_, d_ = d_ + 2, D_
            if d == "A":
                A_ = D_ * d_ / 2
                return F.con(f"Un rombo tiene área ${N(A_)}$ cm$^2$ y una diagonal de ${D_}$ cm. Calcula la otra diagonal.", _rombo()), \
                    f"$d=\\dfrac{{2\\cdot{N(A_)}}}{{{D_}}}=\\ro{{{d_}}}$ cm"
            return F.con(f"Calcula el área del rombo si $D={D_}$ cm y $d={d_}$ cm.", _rombo()), \
                f"$\\dfrac{{{D_}\\cdot{d_}}}{{2}}=\\ro{{{N(D_ * d_ / 2)}}}$ cm$^2$"
        a, c, h = r.randint(6, 30), r.randint(2, 20), r.randint(2, 20)
        if c >= a:
            return None
        if d == "B":
            return F.con(f"Calcula el área del trapecio si $a={a}$ cm, $c={c}$ cm y $h={h}$ cm.", _trap()), \
                f"$\\dfrac{{({a}+{c})\\cdot{h}}}{{2}}=\\ro{{{N((a + c) * h / 2)}}}$ cm$^2$"
        if d == "M":
            k = r.randint(1, 2)
            bb, hh = r.randint(2, 5), r.randint(2, 4)
            pts = [(1, 1), (1 + bb + 2 * k, 1), (1 + bb + k, 1 + hh), (1 + k, 1 + hh)]
            if r.random() < 0.5:
                pts = [(1, 1), (1 + bb + k, 1), (1 + bb, 1 + hh), (1, 1 + hh)]
            ar = area_pol(pts)
            return F.con("Cada cuadrado mide $1$ cm$^2$. Calcula el área del trapecio con la fórmula y comprueba contando.",
                         malla(bb + 2 * k + 2, hh + 2, polis=[pts], scale=0.4)), f"$\\ro{{{N(ar)}}}$ cm$^2$"
        A_ = (a + c) * h / 2
        return F.con(f"Un trapecio tiene área ${N(A_)}$ cm$^2$ y bases $a={a}$ cm y $c={c}$ cm. Calcula su altura $h$.", _trap()), \
            f"$h=\\dfrac{{2\\cdot{N(A_)}}}{{{a}+{c}}}=\\ro{{{h}}}$ cm"

    NOMR = {5: "pentágono", 6: "hexágono", 8: "octágono", 10: "decágono", 12: "dodecágono"}

    def regulares(d, r):
        n = r.choice(list(NOMR))
        a = r.randint(2, 20)
        ap = round(a / (2 * math.tan(math.pi / n)), 1)
        fig = _regular(n)
        if d == "B":
            P = n * a
            return F.con(f"Un {NOMR[n]} regular tiene lado $a={a}$ cm y apotema $ap={N(ap)}$ cm. Calcula su perímetro y su área.", fig), \
                f"$P={P}$ cm; $A=\\dfrac{{{P}\\cdot{N(ap)}}}{{2}}=\\ro{{{N(P * ap / 2)}}}$ cm$^2$"
        if d == "M":
            P = n * a
            A_ = round(P * ap / 2, 2)
            return F.con(f"Un {NOMR[n]} regular tiene área ${N(A_)}$ cm$^2$ y perímetro ${P}$ cm. Calcula su apotema.", fig), \
                f"$ap=\\dfrac{{2\\cdot{N(A_)}}}{{{P}}}=\\ro{{{N(ap)}}}$ cm"
        A_ = round(n * a * ap / 2, 2)
        return F.con(f"Un {NOMR[n]} regular tiene área ${N(A_)}$ cm$^2$ y apotema ${N(ap)}$ cm. Calcula su lado.", fig), \
            f"$P=\\dfrac{{2\\cdot{N(A_)}}}{{{N(ap)}}}={n * a}$ cm; lado $\\ro{{{a}}}$ cm"

    def compuestas(d, r):
        if d in "BM":
            pts, w, h = ortogonal(r, 8, 6)
            u = 1 if d == "B" else r.choice([2, 3, 10])
            ar = int(area_pol(pts))
            return F.con(f"Cada cuadrado tiene lado ${u}$ {'m' if u == 10 else 'cm'}. Descompón la figura en rectángulos y calcula su área.",
                         malla(w, h, polis=[pts], scale=0.4)), \
                (f"$\\ro{{{ar}}}$ cm$^2$" if u == 1 else f"${ar}\\cdot{u * u}=\\ro{{{num_(ar * u * u)}}}$ {'m' if u == 10 else 'cm'}$^2$")
        W, H = r.randint(5, 8), r.randint(4, 6)
        hx, hy = r.randint(1, W - 3), r.randint(1, H - 3)
        hw, hh = r.randint(1, W - hx - 1), r.randint(1, H - hy - 1)
        out = [(1, 1), (W + 1, 1), (W + 1, H + 1), (1, H + 1)]
        hole = [(hx + 1, hy + 1), (hx + hw + 1, hy + 1), (hx + hw + 1, hy + hh + 1), (hx + 1, hy + hh + 1)]
        if r.random() < 0.5:
            hole = [(hx + 1, hy + 1), (hx + hw + 1, hy + 1), (hx + 1, hy + hh + 1)]
        ar = W * H - area_pol(hole)
        return F.con("Cada cuadrado mide $1$ cm$^2$. Calcula el área de la región pintada (rectángulo con un hueco).",
                     malla(W + 2, H + 2, polis=[out], huecos=[hole], scale=0.4)), \
            f"${W * H}-{N(area_pol(hole))}=\\ro{{{N(ar)}}}$ cm$^2$"

    def area_perimetro(d, r):
        if d == "B":
            P = 2 * r.randint(6, 20)
            a1 = r.randint(1, P // 4 - 1)
            a2 = r.randint(a1 + 1, P // 2 - 1)
            b1, b2 = P // 2 - a1, P // 2 - a2
            if b2 <= 0 or a2 == b1:
                return None
            return (f"Dos rectángulos tienen perímetro ${P}$ cm: uno mide ${a1}\\times{b1}$ cm y el otro ${a2}\\times{b2}$ cm. "
                    f"¿Tienen la misma área?", f"{R('No')}: ${a1 * b1}$ cm$^2$ y ${a2 * b2}$ cm$^2$")
        if d == "M":
            b, h = r.randint(2, 15), r.randint(2, 15)
            k = r.choice([2, 3, 4, 10])
            return (f"Un rectángulo de ${b}\\times{h}$ cm se amplía multiplicando sus lados por ${k}$. ¿Cuántas veces aumenta su "
                    f"perímetro? ¿Y su área?", f"Perímetro: $\\ro{{{k}}}$ veces (${2 * (b + h)}\\to{2 * k * (b + h)}$); área: "
                    f"$\\ro{{{k * k}}}$ veces (${b * h}\\to{k * k * b * h}$)")
        P = 2 * r.randint(8, 30)
        s_ = P // 2
        lados = [(x, s_ - x) for x in range(1, s_ // 2 + 1)]
        mejor = max(lados, key=lambda t: t[0] * t[1])
        return (f"Con ${P}$ m de malla se cerca un corral rectangular de lados enteros. ¿Qué medidas dan el área mayor? ¿Cuál es esa área?",
                f"Lados que suman ${s_}$: el mayor producto es ${mejor[0]}\\cdot{mejor[1]}$: $\\ro{{{mejor[0] * mejor[1]}}}$ m$^2$ "
                f"(${mejor[0]}\\times{mejor[1]}$ m)")

    def problemas(d, r):
        k = r.choice(["pintura", "baldosa", "pasto", "alfombra"])
        if k == "pintura":
            b, h = r.randint(3, 9), r.choice([2.4, 2.5, 2.6, 2.7, 3])
            rend = r.choice([8, 10, 12])
            ar = b * h
            tarros = math.ceil(ar / rend)
            return (f"Se pintará una pared de ${b}$ m de largo y ${N(h)}$ m de alto. Un tarro de pintura alcanza para ${rend}$ m$^2$. "
                    f"¿Cuántos tarros se necesitan?", f"Área ${N(ar)}$ m$^2$: ${N(ar)}:{rend}\\approx{N(ar / rend)}$, se necesitan {M(tarros)} tarros")
        if k == "baldosa":
            L = r.randint(2, 8) * 10
            b, h = r.randint(2, 8), r.randint(2, 6)
            n = (b * 100 // L) * (h * 100 // L)
            if (b * 100) % L or (h * 100) % L:
                return None
            return (f"Un piso de ${b}\\times{h}$ m se cubre con baldosas cuadradas de ${L}$ cm de lado. ¿Cuántas baldosas se necesitan?",
                    f"${b * 100 // L}\\cdot{h * 100 // L}=\\ro{{{n}}}$ baldosas")
        if k == "pasto":
            b, h = r.randint(5, 30), r.randint(4, 20)
            pm = r.choice([1500, 2500, 3200, 4000])
            return (f"Un jardín rectangular de ${b}\\times{h}$ m se cubrirá con pasto en rollo, que cuesta \\${num_(pm)} el m$^2$. "
                    f"¿Cuánto cuesta?", f"${b * h}\\cdot{num_(pm)}=\\ro{{\\${num_(b * h * pm)}}}$")
        b, h = r.randint(2, 6), r.randint(2, 5)
        bb, hh = r.randint(1, b - 1) if b > 1 else 1, r.randint(1, h - 1) if h > 1 else 1
        if b < 2 or h < 2:
            return None
        return (f"Una pieza rectangular de ${b}\\times{h}$ m tiene un closet de ${bb}\\times{hh}$ m en una esquina. ¿Cuántos m$^2$ de "
                f"alfombra se necesitan para el resto?", f"${b * h}-{bb * hh}=\\ro{{{b * h - bb * hh}}}$ m$^2$")

    return [
        S("01", "Reconocer cuadriláteros en la cuadrícula", "representacion", "Observa lados paralelos, lados iguales y ángulos rectos.", reconocer, cols=2, cols_sol=1, difs="BM"),
        S("01", "Diagonales de un polígono", "practica", "Desde un vértice salen $n-3$ diagonales que forman $n-2$ triángulos.", poligonos, cols=1, cols_sol=1),
        S("01", "Ángulos del paralelogramo", "practica", "Los ángulos opuestos son iguales y los consecutivos suplementarios.", paralelogramo_ang, cols=2, cols_sol=1),
        S("02", "Perímetro en la cuadrícula", "representacion", "Recorre el borde contando lados de cuadrados.", perimetro_malla, cols=2, cols_sol=1),
        S("02", "Calcular perímetros", "practica", "El perímetro es la suma de las medidas de los lados.", perimetro_txt, cols=1, cols_sol=1),
        S("03", "Unidades de superficie", "practica", "Cada unidad de superficie es $100$ veces la siguiente menor.", unidades, cols=1, cols_sol=1),
        S("03", "Área contando cuadrados", "representacion", "Cuenta cuadrados enteros y completa con mitades.", area_malla, cols=2, cols_sol=1),
        S("04", "Rectángulo, cuadrado y paralelogramo", "practica", "Área $=$ base $\\cdot$ altura.", rect_paral, cols=2, cols_sol=1),
        S("05", "Área del triángulo", "practica", "Área $=\\dfrac{b\\cdot h}{2}$.", triangulo_area, cols=2, cols_sol=1),
        S("06", "Rombo y trapecio", "practica", "Rombo: $\\dfrac{D\\cdot d}{2}$. Trapecio: $\\dfrac{(a+c)\\cdot h}{2}$.", rombo_trap, cols=2, cols_sol=1),
        S("07", "Polígonos regulares", "practica", "Área $=\\dfrac{P\\cdot ap}{2}$.", regulares, cols=2, cols_sol=1),
        S("08", "Figuras compuestas", "representacion", "Descompón en figuras conocidas o completa y resta.", compuestas, cols=2, cols_sol=1),
        S("09", "Área y perímetro", "problema_no_rutinario", "Compara cómo cambian el área y el perímetro.", area_perimetro, cols=1, cols_sol=1),
        S("10", "Problemas de área", "problema_rutinario", "Calcula el área y luego responde la pregunta.", problemas, cols=1, cols_sol=1),
    ]


def _rect_bh():
    return poli([(0, 0), (3.4, 0), (3.4, 2), (0, 2)], None, 0.6, lados={0: "$b$", 1: "$h$"})


def geo_area_paral():
    return poli([(0, 0), (3.4, 0), (4.4, 2), (1, 2)], None, 0.6, lados={0: "$b$"},
                extra=["\\draw[aux] (1,0) -- (V3) node[midway, right] {$h$};"])


def _tri_bh():
    return poli([(0, 0), (4, 0), (1.3, 2.4)], None, 0.6, lados={0: "$b$"},
                extra=["\\draw[aux] (1.3,0) -- (V2) node[midway, right] {$h$};"])


def _rombo():
    return poli([(0, 0), (2, -1.3), (4, 0), (2, 1.3)], None, 0.6,
                extra=["\\draw[aux] (V0) -- (V2) node[pos=0.75, above] {$D$}; \\draw[aux] (V1) -- (V3) node[pos=0.3, right] {$d$};"])


def _trap():
    return poli([(0, 0), (4.4, 0), (3.4, 2), (1, 2)], None, 0.6, lados={0: "$a$", 2: "$c$"},
                extra=["\\draw[aux] (1,0) -- (V3) node[midway, right] {$h$};"])


def _regular(n):
    R_ = 1.6
    pts = [(R_ * math.cos(math.radians(-90 + 180 / n + 360 * k / n)), R_ * math.sin(math.radians(-90 + 180 / n + 360 * k / n))) for k in range(n)]
    apy = -R_ * math.cos(math.pi / n)
    return poli(pts, None, 0.6, lados={0: "$a$"},
                extra=[f"\\fill (0,0) circle (1.2pt); \\draw[aux] (0,0) -- (0,{_f(apy)}) node[midway, right] {{$ap$}};"])


def PI(k, u=""):
    """k·π con su aproximación (π ≈ 3,14), en rojo."""
    k = round(float(k), 4)
    kk = "" if k == 1 else N(k, 4)
    return f"$\\ro{{{kk}\\pi\\approx{N(k * 3.14)}}}$" + (f" {u}" if u else "")


def circulo(extra=(), r=1.6, centro=True, scale=0.75):
    s = [f"\\draw[line width=0.8pt] (0,0) circle ({_f(r)});"]
    if centro:
        s.append("\\fill (0,0) circle (1.3pt); \\node[below left, inner sep=1.5pt] at (0,0) {$O$};")
    return tikz(s + list(extra), scale)


# ====================================================================== 7B · Circunferencia y círculo
def circ():
    cod = "7B-GEO-CIRC"
    F = reg(cod)

    def posicion(d, r):
        rad = r.randint(3, 12)
        noms = letras(r, 3)
        ds = [r.choice([rad - r.randint(1, rad - 1), rad, rad + r.randint(1, 6)]) for _ in range(3)]
        if len(set(ds)) < 3:
            return None
        k = 1.5 / rad
        ex = []
        for n, dd in zip(noms, ds):
            a = r.randint(0, 359)
            x, y = dd * k * math.cos(math.radians(a)), dd * k * math.sin(math.radians(a))
            ex.append(f"\\fill ({_f(x)},{_f(y)}) circle (1.4pt) node[{pos_fuera((x, y), (0, 0))}, font=\\small] {{${n}$}};")
        dat = ", ".join(f"$\\overline{{O{n}}}={dd}$ cm" for n, dd in zip(noms, ds))
        lugar = lambda dd: "en la circunferencia" if dd == rad else ("interior" if dd < rad else "exterior")  # noqa: E731
        if d == "B":
            return F.con(f"La circunferencia tiene radio ${rad}$ cm y {dat}. ¿Qué puntos están en la circunferencia, cuáles son interiores y cuáles exteriores?",
                         circulo(ex)), "; ".join(f"${n}$: {R(lugar(dd))}" for n, dd in zip(noms, ds))
        return F.con(f"La circunferencia tiene diámetro ${2 * rad}$ cm y {dat}. ¿Qué puntos pertenecen al círculo?", circulo(ex)), \
            f"Radio ${rad}$ cm; pertenecen al círculo los que están a ${rad}$ cm o menos: " + \
            (", ".join(f"${n}$" for n, dd in zip(noms, ds) if dd <= rad) or "ninguno")

    def elementos(d, r):
        k = r.choice(["radio", "diámetro", "cuerda", "tangente", "secante", "arco"])
        a = r.randint(0, 359)
        b = a + r.randint(50, 140)
        ex = {"radio": [f"\\draw[line width=1.2pt, naranjo] (0,0) -- ({a}:1.6) node[pos=0.5, above, black] {{$s$}};"],
              "diámetro": [f"\\draw[line width=1.2pt, naranjo] ({a}:1.6) -- ({a + 180}:1.6); \\node at ({a + 20}:0.75) {{$s$}};"],
              "cuerda": [f"\\draw[line width=1.2pt, naranjo] ({a}:1.6) -- ({b}:1.6); \\node at ({(a + b) / 2}:1.15) {{$s$}};"],
              "tangente": [f"\\draw[line width=1.2pt, naranjo] ($({a}:1.6)+({a + 90}:1.5)$) -- ($({a}:1.6)+({a - 90}:1.5)$); "
                           f"\\node at ($({a}:1.85)+({a + 90}:1.1)$) {{$s$}};"],
              "secante": [f"\\draw[line width=1.2pt, naranjo] ($({a}:1.6)!-0.5!({b}:1.6)$) -- ($({b}:1.6)!-0.5!({a}:1.6)$); "
                          f"\\node at ($({b}:1.6)!-0.6!({a}:1.6)$) {{$s$}};"],
              "arco": [f"\\draw[line width=2pt, naranjo] ({a}:1.6) arc ({a}:{b}:1.6); \\node at ({(a + b) / 2}:1.95) {{$s$}};"]}[k]
        return F.con("¿Qué elemento de la circunferencia es $s$?", circulo(ex, scale=0.65)), R(k.capitalize())

    def radio_diam(d, r):
        if d == "B":
            v = r.randint(2, 60) + r.choice([0, 0.5])
            if r.random() < 0.5:
                return f"El radio de una circunferencia mide ${N(v)}$ cm. ¿Cuánto mide su diámetro?", f"$2\\cdot{N(v)}=\\ro{{{N(2 * v)}}}$ cm"
            return f"El diámetro de una circunferencia mide ${N(v)}$ cm. ¿Cuánto mide su radio?", f"${N(v)}:2=\\ro{{{N(v / 2)}}}$ cm"
        n = r.randint(2, 5)
        rad = r.randint(2, 15)
        return (f"Se dibujan {n} circunferencias iguales de radio ${rad}$ cm, en fila, cada una tocando a la siguiente, dentro de un "
                f"rectángulo que las encierra justo. ¿Cuánto miden los lados del rectángulo?",
                f"Largo ${n}\\cdot{2 * rad}=\\ro{{{2 * n * rad}}}$ cm y ancho $\\ro{{{2 * rad}}}$ cm")

    def longitud(d, r):
        if d == "B":
            rad = r.randint(1, 30)
            return F.con(f"Calcula la longitud de la circunferencia de radio $r={rad}$ cm. Usa $\\pi\\approx3{{,}}14$.",
                         circulo([f"\\draw (0,0) -- (30:1.6) node[midway, above] {{$r$}};"], scale=0.5)), \
                f"$2\\pi\\cdot{rad}=$ " + PI(2 * rad, "cm")
        if d == "M":
            dd = r.randint(2, 60)
            if r.random() < 0.5:
                return f"Calcula el perímetro de una circunferencia de diámetro ${dd}$ cm.", f"$\\pi\\cdot{dd}=$ " + PI(dd, "cm")
            P = round(dd * 3.14, 2)
            return f"Una circunferencia mide ${N(P)}$ cm de largo. ¿Cuál es su diámetro? Usa $\\pi\\approx3{{,}}14$.", \
                f"$d={N(P)}:3{{,}}14=\\ro{{{dd}}}$ cm"
        dd = r.choice([50, 60, 64, 70, 80])
        v = r.randint(10, 500)
        dist = round(dd * 3.14 * v / 100, 2)
        return (f"La rueda de una bicicleta tiene ${dd}$ cm de diámetro. ¿Cuántos metros avanza al dar ${v}$ vueltas? Usa $\\pi\\approx3{{,}}14$.",
                f"Una vuelta: ${N(dd * 3.14)}$ cm; ${v}$ vueltas: $\\ro{{{N(dist)}}}$ m")

    def area_circ(d, r):
        if d == "B":
            rad = r.randint(1, 20)
            return F.con(f"Calcula el área del círculo de radio $r={rad}$ cm.",
                         circulo([f"\\fill[azul!12] (0,0) circle (1.6); \\draw[line width=0.8pt] (0,0) circle (1.6);",
                                  f"\\draw (0,0) -- (30:1.6) node[midway, above] {{$r$}}; \\fill (0,0) circle (1.3pt);"], centro=False, scale=0.5)), \
                f"$\\pi\\cdot{rad}^2=$ " + PI(rad * rad, "cm$^2$")
        if d == "M":
            dd = 2 * r.randint(1, 20)
            return f"Calcula el área de un círculo de diámetro ${dd}$ cm.", f"$r={dd // 2}$: $\\pi\\cdot{dd // 2}^2=$ " + PI((dd // 2) ** 2, "cm$^2$")
        rad = r.randint(2, 20)
        return (f"Una circunferencia mide ${2 * rad}\\pi$ cm. Calcula el área del círculo que encierra.",
                f"$2\\pi r={2 * rad}\\pi$: $r={rad}$ cm; área " + PI(rad * rad, "cm$^2$"))

    def sector(d, r):
        al = r.choice([30, 36, 40, 45, 60, 72, 90, 120, 135, 150, 180, 210, 240, 270, 300])
        rad = r.randint(2, 18)
        fig = geo_7b_circ.f_sector(al)
        fr = Q(al, 360)
        if d == "B":
            return F.con(f"Calcula la longitud del arco del sector de radio $r={rad}$ cm y ángulo $\\alpha={al}^\\circ$.", fig), \
                f"$\\dfrac{{{al}}}{{360}}\\cdot2\\pi\\cdot{rad}=$ " + PI(fr * 2 * rad, "cm")
        if d == "M":
            return F.con(f"Calcula el área del sector circular de radio $r={rad}$ cm y ángulo $\\alpha={al}^\\circ$.", fig), \
                f"$\\dfrac{{{al}}}{{360}}\\cdot\\pi\\cdot{rad}^2=$ " + PI(fr * rad * rad, "cm$^2$")
        if (fr * rad * rad * 10).denominator != 1:
            return None
        return F.con(f"El sector de radio $r={rad}$ cm tiene área ${N(float(fr * rad * rad), 4)}\\pi$ cm$^2$. Calcula el ángulo $\\alpha$ "
                     f"y el perímetro del sector.", fig), \
            f"$\\alpha={G(360 * fr)}$; perímetro $2\\cdot{rad}+{N(float(fr * 2 * rad), 4)}\\pi\\approx\\ro{{{N(2 * rad + float(fr * 2 * rad) * 3.14)}}}$ cm"

    def corona(d, r):
        R_, rr = sorted(r.sample(range(2, 20), 2), reverse=True)
        fig = tikz(["\\fill[azul!12, even odd rule] (0,0) circle (1.6) (0,0) circle (0.9);",
                    "\\draw[line width=0.8pt] (0,0) circle (1.6) (0,0) circle (0.9); \\fill (0,0) circle (1.2pt);",
                    "\\draw (0,0) -- (40:1.6) node[pos=0.8, above left] {$R$}; \\draw (0,0) -- (-60:0.9) node[midway, right] {$r$};"], 0.6)
        if d == "B":
            return F.con(f"Calcula el área de la corona circular si $R={R_}$ cm y $r={rr}$ cm.", fig), \
                f"$\\pi({R_}^2-{rr}^2)=$ " + PI(R_ * R_ - rr * rr, "cm$^2$")
        if d == "M":
            al = r.choice([60, 90, 120, 180, 45])
            fig = tikz([f"\\fill[azul!12] (0:1.6) arc (0:{al}:1.6) -- ({al}:0.9) arc ({al}:0:0.9) -- cycle;",
                        "\\draw[thin] (0,0) circle (1.6) (0,0) circle (0.9);",
                        f"\\draw[line width=0.8pt] (0:1.6) arc (0:{al}:1.6) -- ({al}:0.9) arc ({al}:0:0.9) -- cycle;",
                        "\\draw[aux] (0,0) -- (0:0.9) (0,0) -- (" + str(al) + ":0.9); \\fill (0,0) circle (1.2pt);"], 0.6)
            return F.con(f"Calcula el área del trapecio circular de ángulo ${al}^\\circ$, con $R={R_}$ cm y $r={rr}$ cm.", fig), \
                f"$\\dfrac{{{al}}}{{360}}\\cdot\\pi({R_}^2-{rr}^2)=$ " + PI(Q(al, 360) * (R_ * R_ - rr * rr), "cm$^2$")
        return (f"Una corona circular tiene área ${R_ * R_ - rr * rr}\\pi$ cm$^2$ y su radio mayor mide ${R_}$ cm. Calcula el radio menor.",
                f"${R_}^2-r^2={R_ * R_ - rr * rr}$: $r^2={rr * rr}$, $r=\\ro{{{rr}}}$ cm")

    SOMB = {
        "cuad_circ": ("un cuadrado de lado $a$ con un círculo inscrito; la región sombreada es la que queda fuera del círculo",
                      ["\\fill[somb] (-1.5,-1.5) rectangle (1.5,1.5); \\fill[white] (0,0) circle (1.5);",
                       "\\draw[line width=0.8pt] (-1.5,-1.5) rectangle (1.5,1.5) (0,0) circle (1.5);",
                       "\\path (-1.5,-1.5) -- node[below] {$a$} (1.5,-1.5);"],
                      lambda a: (a * a, -Q(a * a, 4))),
        "cuarto": ("un cuadrado de lado $a$ y un cuarto de círculo con centro en un vértice y radio $a$; se sombrea el cuarto de círculo",
                   ["\\fill[somb] (0,0) -- (3,0) arc (0:90:3) -- cycle;", "\\draw[line width=0.8pt] (0,0) rectangle (3,3) (3,0) arc (0:90:3);",
                    "\\path (0,0) -- node[below] {$a$} (3,0);"],
                   lambda a: (0, Q(a * a, 4))),
        "fuera_cuarto": ("un cuadrado de lado $a$ y un cuarto de círculo con centro en un vértice y radio $a$; se sombrea lo que queda fuera del cuarto de círculo",
                         ["\\fill[somb] (3,0) arc (0:90:3) -- (3,3) -- cycle;", "\\draw[line width=0.8pt] (0,0) rectangle (3,3) (3,0) arc (0:90:3);",
                          "\\path (0,0) -- node[below] {$a$} (3,0);"],
                         lambda a: (a * a, -Q(a * a, 4))),
        "semi": ("un rectángulo de base $a$ y altura $\\dfrac{a}{2}$ con un semicírculo de diámetro $a$ sobre la base; se sombrea lo que queda fuera del semicírculo",
                 ["\\fill[somb] (0,0) rectangle (3,1.5); \\fill[white] (3,0) arc (0:180:1.5) -- cycle;",
                  "\\draw[line width=0.8pt] (0,0) rectangle (3,1.5) (3,0) arc (0:180:1.5);", "\\path (0,0) -- node[below] {$a$} (3,0);"],
                 lambda a: (Q(a * a, 2), -Q(a * a, 8))),
        "dos_semi": ("un círculo de diámetro $a$ al que se le sombrean dos semicírculos interiores de diámetro $\\dfrac{a}{2}$ (uno a cada lado del centro)",
                     ["\\draw[line width=0.8pt] (0,0) circle (1.6);", "\\fill[somb] (-1.6,0) arc (180:0:0.8) -- cycle; \\fill[somb] (1.6,0) arc (0:-180:0.8) -- cycle;",
                      "\\draw (-1.6,0) arc (180:0:0.8) (1.6,0) arc (0:-180:0.8) (-1.6,0) -- (1.6,0);", "\\path (-1.6,-0.1) -- node[below=10pt] {$a$} (1.6,-0.1);"],
                     lambda a: (0, Q(a * a, 16))),
    }

    def sombreadas(d, r):
        k = r.choice(list(SOMB))
        a = 2 * r.randint(1, 15) if k != "dos_semi" else 4 * r.randint(1, 8)
        txt, fig, f = SOMB[k]
        c0, cpi = f(a)
        if d == "B" and c0:
            return None
        if d == "A" and not c0:
            return None
        val = float(c0) + float(cpi) * 3.14
        expr_ = (f"{num_(int(c0))}" if c0 else "") + (f"{'-' if cpi < 0 else ('+' if c0 else '')}{N(float(abs(cpi)), 4)}\\pi")
        return F.con(f"La figura es {txt}. Si $a={a}$ cm, calcula el área sombreada. Usa $\\pi\\approx3{{,}}14$.", tikz(fig, 0.6)), \
            f"${expr_}\\approx\\ro{{{N(val)}}}$ cm$^2$"

    def problemas(d, r):
        k = r.choice(["pizza", "pista", "riego", "mesa"])
        if k == "pizza":
            d1, d2 = sorted(r.sample([20, 24, 26, 30, 32, 36, 40], 2))
            p1, p2 = r.randint(5, 9) * 1000, r.randint(10, 18) * 1000
            a1, a2 = (d1 / 2) ** 2 * 3.14, (d2 / 2) ** 2 * 3.14
            mejor = "la grande" if p2 / a2 < p1 / a1 else "la mediana"
            return (f"Una pizza mediana de ${d1}$ cm de diámetro cuesta \\${num_(p1)} y una grande de ${d2}$ cm cuesta \\${num_(p2)}. "
                    f"¿Cuál conviene según el precio por cm$^2$?",
                    f"Áreas $\\approx{N(a1)}$ y ${N(a2)}$ cm$^2$; precio por cm$^2$: ${N(p1 / a1)}$ y ${N(p2 / a2)}$. Conviene {R(mejor)}")
        if k == "pista":
            L, rad = r.randint(50, 120), r.randint(20, 40)
            return (f"Una pista tiene dos rectas de ${L}$ m y dos semicircunferencias de ${rad}$ m de radio. ¿Cuánto mide una vuelta?",
                    f"$2\\cdot{L}+2\\pi\\cdot{rad}\\approx\\ro{{{N(2 * L + 2 * 3.14 * rad)}}}$ m")
        if k == "riego":
            rad = r.randint(2, 15)
            return (f"Un aspersor gira y moja un círculo de ${rad}$ m de radio. ¿Qué superficie riega? Usa $\\pi\\approx3{{,}}14$.",
                    f"$\\pi\\cdot{rad}^2\\approx\\ro{{{N(rad * rad * 3.14)}}}$ m$^2$")
        dd = r.randint(8, 20) * 10
        pm = r.choice([200, 300, 450, 500])
        return (f"Se pondrá un borde decorativo a una mesa circular de ${dd}$ cm de diámetro. Si el metro de borde cuesta \\${num_(pm * 10)}, "
                f"¿cuánto se gasta? Usa $\\pi\\approx3{{,}}14$.",
                f"Borde $\\approx{N(dd * 3.14 / 100)}$ m: $\\approx\\ro{{\\${num_(round(dd * 3.14 / 100 * pm * 10))}}}$")

    return [
        S("01", "Posición de un punto", "practica", "Compara la distancia al centro con el radio.", posicion, cols=1, cols_sol=1),
        S("02", "Reconocer elementos", "representacion", "Recuerda: radio, diámetro, cuerda, arco, secante y tangente.", lim(elementos, 12), cols=2, cols_sol=2, difs="B"),
        S("02", "Radio y diámetro", "practica", "El diámetro mide el doble que el radio.", radio_diam, cols=1, cols_sol=1, difs="BMA"),
        S("03", "Longitud de la circunferencia", "practica", "$P=2\\pi r=\\pi d$. Usa $\\pi\\approx3{,}14$.", longitud, cols=1, cols_sol=1),
        S("04", "Área del círculo", "practica", "$A=\\pi r^2$. Usa $\\pi\\approx3{,}14$.", area_circ, cols=2, cols_sol=1),
        S("05", "Arco y sector circular", "practica", "El arco y el sector son la fracción $\\dfrac{\\alpha}{360^\\circ}$ de la circunferencia y del círculo.", sector, cols=2, cols_sol=1),
        S("06", "Corona y trapecio circular", "practica", "Corona: $\\pi(R^2-r^2)$.", corona, cols=2, cols_sol=1),
        S("07", "Regiones sombreadas", "representacion", "Suma o resta áreas de figuras conocidas.", sombreadas, cols=1, cols_sol=1),
        S("08", "Problemas con círculos", "problema_rutinario", "Decide si necesitas la longitud o el área.", problemas, cols=1, cols_sol=1),
    ]


def cuadrante(p):
    x, y = p
    if x == 0 and y == 0:
        return "el origen"
    if x == 0:
        return "el eje $Y$"
    if y == 0:
        return "el eje $X$"
    return "el cuadrante " + {(1, 1): "I", (-1, 1): "II", (-1, -1): "III", (1, -1): "IV"}[((x > 0) - (x < 0), (y > 0) - (y < 0))]


def pc(p):
    return f"({p[0]},{p[1]})"


def puntos_azar(r, n, lo=-6, hi=6, cero=False):
    out = set()
    while len(out) < n:
        p = (r.randint(lo, hi), r.randint(lo, hi))
        if cero or (p[0] and p[1]):
            out.add(p)
    return list(out)


# ====================================================================== 7B · Plano cartesiano
def cart():
    cod = "7B-GEO-CART"
    F = reg(cod)

    def leer(d, r):
        n = {"B": 3, "M": 4, "A": 5}[d]
        lo = 0 if d == "B" else -6
        pts = puntos_azar(r, n, lo if d == "B" else -6, 6, cero=(d == "A"))
        if d == "B" and any(p[0] <= 0 or p[1] <= 0 for p in pts):
            return None
        noms = letras(r, n)
        fig = plano(*caja_plano(pts), puntos=[(m, p, "above right") for m, p in zip(noms, pts)], scale=0.4)
        return F.con("Escribe las coordenadas de cada punto.", fig), "$" + ",\\ ".join(f"\\ro{{{m}{pc(p)}}}" for m, p in zip(noms, pts)) + "$"

    def ubicar(d, r):
        pts = puntos_azar(r, 4 if d != "A" else 5, -7, 7, cero=(d != "B"))
        noms = letras(r, len(pts))
        if d == "A":
            p = pts[0]
            t = r.choice(["(-a,b)", "(a,-b)", "(-a,-b)", "(b,a)"])
            img = {"(-a,b)": (-p[0], p[1]), "(a,-b)": (p[0], -p[1]), "(-a,-b)": (-p[0], -p[1]), "(b,a)": (p[1], p[0])}[t]
            if not (p[0] and p[1]):
                return None
            return (f"El punto $P(a,b)$ está en {cuadrante(p)}. ¿En qué cuadrante está el punto $Q{t}$?",
                    f"Por ejemplo, con $P{pc(p)}$: $Q{pc(img)}$ está en {R(cuadrante(img))}")
        return ("¿En qué cuadrante o eje está cada punto? " + ", ".join(f"${m}{pc(p)}$" for m, p in zip(noms, pts)) + ".",
                "; ".join(f"${m}$: {R(cuadrante(p))}" for m, p in zip(noms, pts)))

    def signos(d, r):
        q = r.choice(["I", "II", "III", "IV"])
        sg = {"I": ("positiva", "positiva"), "II": ("negativa", "positiva"), "III": ("negativa", "negativa"), "IV": ("positiva", "negativa")}[q]
        if d == "B":
            return f"¿Qué signo tienen las coordenadas de un punto del cuadrante {q}?", f"Abscisa {R(sg[0])} y ordenada {R(sg[1])}"
        a = r.randint(1, 9)
        x = r.choice([1, -1]) * a
        if d == "M":
            b = r.randint(1, 9)
            y = r.choice([1, -1]) * b
            return (f"Un punto tiene abscisa ${x}$ y ordenada ${y}$. Si se le cambia el signo a la abscisa, ¿en qué cuadrante queda?",
                    f"$({-x},{y})$: {R(cuadrante((-x, y)))}")
        k = r.randint(2, 9)
        return (f"El punto $P({k}-m,\\ {k + 1})$ está en el cuadrante II. ¿Qué valores enteros puede tomar $m$? Da tres ejemplos.",
                f"$m>{k}$: por ejemplo $m=\\ro{{{k + 1}}}$, $\\ro{{{k + 2}}}$, $\\ro{{{k + 3}}}$ (cualquier $m>{k}$)")

    def simetria(d, r):
        p = puntos_azar(r, 1, -6, 6)[0]
        eje = r.choice(["X", "Y", "O"])
        img = {"X": (p[0], -p[1]), "Y": (-p[0], p[1]), "O": (-p[0], -p[1])}[eje]
        nom = {"X": "el eje $X$", "Y": "el eje $Y$", "O": "el origen"}[eje]
        if d == "B":
            return f"Escribe el simétrico de $P{pc(p)}$ respecto de {nom}.", f"$\\ro{{P'{pc(img)}}}$"
        if d == "M":
            tri = puntos_azar(r, 3, -5, 5)
            if area_pol(tri) < 3:
                return None
            im = [{"X": (x, -y), "Y": (-x, y), "O": (-x, -y)}[eje] for x, y in tri]
            fig = plano(*caja_plano(tri + im), polis=[tri], puntos=[(m, q, "above right") for m, q in zip("ABC", tri)], scale=0.38)
            return F.con(f"Dibuja el simétrico del triángulo respecto de {nom} y escribe las coordenadas de $A'$, $B'$ y $C'$.", fig), \
                "$" + ",\\ ".join(f"\\ro{{{m}'{pc(q)}}}" for m, q in zip("ABC", im)) + "$"
        e2 = r.choice([e for e in "XYO" if e != eje])
        im2 = {"X": (img[0], -img[1]), "Y": (-img[0], img[1]), "O": (-img[0], -img[1])}[e2]
        nom2 = {"X": "el eje $X$", "Y": "el eje $Y$", "O": "el origen"}[e2]
        return (f"Se refleja $P{pc(p)}$ respecto de {nom} y luego el resultado respecto de {nom2}. ¿Dónde queda? ¿Qué simetría "
                f"habría dado lo mismo de una vez?",
                f"${pc(img)}\\to\\ro{{{pc(im2)}}}$; equivale a la simetría respecto de " +
                R({frozenset("XY"): "el origen", frozenset("XO"): "el eje Y", frozenset("YO"): "el eje X"}[frozenset(eje + e2)]))

    def vectores(d, r):
        a = puntos_azar(r, 1, -5, 3)[0]
        v = (r.randint(-5, 5), r.randint(-5, 5))
        if v[0] == 0 or v[1] == 0:
            return None
        b = (a[0] + v[0], a[1] + v[1])
        if d == "B":
            fig = plano(*caja_plano([a, b]), vecs=[(a, b, "v")], scale=0.4)
            return F.con("Escribe las componentes del vector $\\vec v$.", fig), f"$\\vec v=\\ro{{{pc(v)}}}$"
        if d == "M":
            return (f"Traslada el punto $A{pc(a)}$ según el vector $\\vec v={pc(v)}$. ¿Cuáles son las coordenadas de $A'$?",
                    f"$({a[0]}+{v[0]},{a[1]}+{v[1]})$".replace("+-", "-") + f" $=\\ro{{{pc(b)}}}$")
        return (f"Un vector lleva el punto $A{pc(a)}$ hasta $B{pc(b)}$. ¿Cuáles son sus componentes? ¿Dónde llevaría al punto $C(0,0)$?",
                f"$\\vec v=\\ro{{{pc(v)}}}$ y $C'=\\ro{{{pc(v)}}}$")

    def figuras_plano(d, r):
        x0, y0 = r.randint(-6, 1), r.randint(-5, 1)
        b, h = r.randint(2, 7), r.randint(2, 6)
        if d == "B":
            pts = [(x0, y0), (x0 + b, y0), (x0 + b, y0 + h), (x0, y0 + h)]
            fig = plano(*caja_plano(pts), polis=[pts], puntos=[(m, p, pos_fuera(p, (x0 + b / 2, y0 + h / 2))) for m, p in zip("ABCD", pts)], scale=0.4)
            return F.con("Calcula el perímetro y el área del rectángulo $ABCD$ (unidad: $1$ cm).", fig), \
                f"Lados ${b}$ y ${h}$: $P=\\ro{{{2 * (b + h)}}}$ cm y $A=\\ro{{{b * h}}}$ cm$^2$"
        if d == "M":
            pts = [(x0, y0), (x0 + b, y0), (x0 + r.randint(0, b), y0 + h)]
            fig = plano(*caja_plano(pts), polis=[pts], puntos=[(m, p, pos_fuera(p, (x0 + b / 2, y0 + h / 2))) for m, p in zip("ABC", pts)], scale=0.4)
            return F.con("Calcula el área del triángulo $ABC$ (unidad: $1$ cm).", fig), \
                f"Base ${b}$ y altura ${h}$: $\\dfrac{{{b}\\cdot{h}}}{{2}}=\\ro{{{N(b * h / 2)}}}$ cm$^2$"
        t = r.choice(["cuadrado", "rectángulo", "paralelogramo"])
        s_ = r.randint(1, 3) if t == "paralelogramo" else 0
        if t == "cuadrado":
            h = b
        pts = [(x0, y0), (x0 + b, y0), (x0 + b + s_, y0 + h), (x0 + s_, y0 + h)]
        k = r.randint(0, 3)
        dato = [f"{m}{pc(p)}" for m, p in zip("ABCD", pts) if m != "ABCD"[k]]
        return (f"Los puntos ${dato[0]}$, ${dato[1]}$ y ${dato[2]}$ son tres vértices del {t} $ABCD$. Encuentra el vértice "
                f"${'ABCD'[k]}$ y calcula el área.", f"$\\ro{{{'ABCD'[k]}{pc(pts[k])}}}$; área $\\ro{{{b * h}}}$ unidades cuadradas")

    def problemas(d, r):
        lug = r.sample([("C", "el colegio"), ("P", "la plaza"), ("H", "el hospital"), ("E", "el estadio"), ("B", "la biblioteca"),
                        ("M", "el mercado"), ("K", "la casa de Kai")], 3)
        pts = puntos_azar(r, 3, -5, 5)
        fig = plano(*caja_plano(pts), puntos=[(m, p, "above right") for (m, _), p in zip(lug, pts)], scale=0.38)
        (m1, n1), (m2, n2) = lug[0], lug[1]
        p1, p2 = pts[0], pts[1]
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]
        if d == "B":
            return F.con(f"En el mapa, cada unidad es una cuadra. ${m1}$ es {n1}, ${m2}$ es {n2} y ${lug[2][0]}$ es {lug[2][1]}. "
                         f"Escribe las coordenadas de los tres lugares.", fig), \
                "$" + ",\\ ".join(f"\\ro{{{m}{pc(p)}}}" for (m, _), p in zip(lug, pts)) + "$"
        if d == "M":
            return F.con(f"En el mapa, cada unidad es una cuadra. ¿Cuántas cuadras hay que caminar como mínimo para ir de {n1} (${m1}$) a "
                         f"{n2} (${m2}$) por las calles (solo en horizontal y vertical)?", fig), \
                f"${abs(dx)}$ en horizontal y ${abs(dy)}$ en vertical: $\\ro{{{abs(dx) + abs(dy)}}}$ cuadras"
        if not (dx and dy):
            return None
        return F.con(f"En el mapa, cada unidad es una cuadra. Desde {n1} (${m1}$) se caminan ${abs(dx)}$ cuadras hacia el "
                     f"{'este' if dx > 0 else 'oeste'} y ${abs(dy)}$ hacia el {'norte' if dy > 0 else 'sur'}. ¿A qué lugar se llega? "
                     f"¿Qué vector describe el recorrido?", fig), f"A {R(n2)} (${m2}$); vector $\\ro{{{pc((dx, dy))}}}$"

    return [
        S("01", "Leer coordenadas", "representacion", "Primero la abscisa ($x$) y luego la ordenada ($y$).", leer, cols=2, cols_sol=1),
        S("02", "Cuadrantes y ejes", "practica", "Observa el signo de cada coordenada.", ubicar, cols=1, cols_sol=1),
        S("02", "Signos de las coordenadas", "practica", "Cuadrante I $(+,+)$, II $(-,+)$, III $(-,-)$ y IV $(+,-)$.", signos, cols=1, cols_sol=1),
        S("03", "Simetrías en el plano", "practica", "Eje $X$: cambia el signo de $y$; eje $Y$: el de $x$; origen: ambos.", simetria, cols=2, cols_sol=1),
        S("04", "Vectores y traslaciones", "practica", "Las componentes indican cuánto se avanza en $x$ y en $y$.", vectores, cols=2, cols_sol=1),
        S("05", "Figuras en el plano cartesiano", "representacion", "Cuenta unidades en las cuadrículas para obtener los lados.", figuras_plano, cols=2, cols_sol=1),
        S("06", "Mapas y recorridos", "problema_rutinario", "Cada unidad del plano es una cuadra.", problemas, cols=2, cols_sol=1),
    ]



def cubos(alturas, scale=0.45):
    """Pila de cubos unitarios. alturas[z][x]: cubos en la columna (x, z); z = 0 es la fila de adelante."""
    c = geo3d.c
    s = []
    celdas = [(x, y, z) for z, fila in enumerate(alturas) for x, h in enumerate(fila) for y in range(h)]
    for x, y, z in sorted(celdas, key=lambda t: (-t[2], t[1], t[0])):
        P = lambda a, b, cc: c((x + a, y + b, z + cc))  # noqa: E731
        s.append(f"\\filldraw[fill=azul!12] {P(0, 0, 0)} -- {P(1, 0, 0)} -- {P(1, 1, 0)} -- {P(0, 1, 0)} -- cycle;")
        s.append(f"\\filldraw[fill=azul!5] {P(0, 1, 0)} -- {P(1, 1, 0)} -- {P(1, 1, 1)} -- {P(0, 1, 1)} -- cycle;")
        s.append(f"\\filldraw[fill=azul!25] {P(1, 0, 0)} -- {P(1, 0, 1)} -- {P(1, 1, 1)} -- {P(1, 1, 0)} -- cycle;")
    return tikz(s, scale)


def pi_txt(k):
    k = round(float(k), 4)
    return ("" if k == 1 else N(k, 4)) + "\\pi"


# ====================================================================== 8B · Prismas y cilindros
def pris():
    cod = "8B-GEO-PRIS"
    F = reg(cod)
    NOMB = {3: "triangular", 4: "cuadrangular", 5: "pentagonal", 6: "hexagonal", 7: "heptagonal", 8: "octogonal"}

    def euler(d, r):
        n = r.randint(3, 8)
        cuerpo = r.choice(["prisma", "pirámide"])
        Cc, V, A_ = (n + 2, 2 * n, 3 * n) if cuerpo == "prisma" else (n + 1, n + 1, 2 * n)
        fig = geo3d.prisma_regular(n, "", "", scale=0.55) if cuerpo == "prisma" else geo3d.piramide(n, "", "", scale=0.55)
        nom = f"{cuerpo} {NOMB[n]}"
        if d == "B":
            return F.con(f"Cuenta las caras, los vértices y las aristas del {nom} y comprueba la fórmula de Euler $C+V=A+2$.", fig), \
                f"$C=\\ro{{{Cc}}}$, $V=\\ro{{{V}}}$, $A=\\ro{{{A_}}}$: ${Cc}+{V}={A_}+2$"
        if d == "M":
            k = r.choice(["C", "V", "A"])
            dat = {"C": f"{V} vértices y {A_} aristas", "V": f"{Cc} caras y {A_} aristas", "A": f"{Cc} caras y {V} vértices"}[k]
            val = {"C": Cc, "V": V, "A": A_}[k]
            nomk = {"C": "caras", "V": "vértices", "A": "aristas"}[k]
            return (f"Un poliedro tiene {dat}. ¿Cuántas {nomk} tiene?" if k != "V" else f"Un poliedro tiene {dat}. ¿Cuántos vértices tiene?",
                    f"$C+V=A+2$: $\\ro{{{val}}}$ {nomk}")
        n = r.randint(5, 20)
        if cuerpo == "prisma":
            return (f"Un prisma tiene ${3 * n}$ aristas. ¿Qué forma tiene su base y cuántas caras y vértices tiene?",
                    f"$3n={3 * n}$: base de $\\ro{{{n}}}$ lados; $\\ro{{{n + 2}}}$ caras y $\\ro{{{2 * n}}}$ vértices")
        return (f"Una pirámide tiene ${2 * n}$ aristas. ¿Cuántos lados tiene su base y cuántas caras y vértices tiene?",
                f"$2n={2 * n}$: base de $\\ro{{{n}}}$ lados; $\\ro{{{n + 1}}}$ caras y $\\ro{{{n + 1}}}$ vértices")

    def area_total(d, r):
        if d == "B":
            a = r.randint(2, 25)
            return F.con(f"Calcula el área total del cubo de arista $a={a}$ cm.", geo3d.cubo("a", scale=0.55)), \
                f"$6\\cdot{a}^2=\\ro{{{6 * a * a}}}$ cm$^2$"
        if d == "M":
            a, b, c_ = r.randint(2, 20), r.randint(2, 20), r.randint(2, 20)
            return F.con(f"Calcula el área total del paralelepípedo de aristas $a={a}$ cm, $b={b}$ cm y $c={c_}$ cm.", geo3d.caja(scale=0.55)), \
                f"$2({a}\\cdot{b}+{b}\\cdot{c_}+{a}\\cdot{c_})=\\ro{{{2 * (a * b + b * c_ + a * c_)}}}$ cm$^2$"
        a = r.randint(2, 30)
        if r.random() < 0.5:
            return f"El área total de un cubo es ${6 * a * a}$ cm$^2$. Calcula su arista y su volumen.", \
                f"$a^2={a * a}$: $a=\\ro{{{a}}}$ cm; $V=\\ro{{{num_(a ** 3)}}}$ cm$^3$"
        b, h = r.randint(2, 12), r.randint(2, 15)
        At = 2 * b * b + 4 * b * h
        return (f"Un prisma de base cuadrada de lado ${b}$ cm tiene área total ${At}$ cm$^2$. Calcula su altura.",
                f"$2\\cdot{b * b}+4\\cdot{b}\\cdot h={At}$: $h=\\ro{{{h}}}$ cm")

    def red(d, r):
        n = r.choice([3, 4, 5, 6])
        a = r.randint(2, 12)
        h = r.randint(3, 20)
        if n == 4:
            lat = 4 * a * h
            return F.con(f"La red de un prisma de base cuadrada tiene caras laterales de ${a}\\times{h}$ cm. Calcula el área lateral y el área total.",
                         geo3d.prisma_regular(4, "a", "h", scale=0.55)), \
                f"Lateral $4\\cdot{a}\\cdot{h}=\\ro{{{lat}}}$ cm$^2$; total ${lat}+2\\cdot{a * a}=\\ro{{{lat + 2 * a * a}}}$ cm$^2$"
        if n == 3:
            tr = r.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (9, 12, 15), (8, 15, 17)])
            lat = sum(tr) * h
            ab = tr[0] * tr[1] // 2
            return F.con(f"Un prisma recto tiene por base un triángulo rectángulo de lados ${tr[0]}$, ${tr[1]}$ y ${tr[2]}$ cm, y altura "
                         f"${h}$ cm. Calcula su área total.", geo3d.prisma_base([(0, 0), (2.4, 0), (0, 1.6)], 2.2, {}, 0.55)), \
                f"Lateral ${sum(tr)}\\cdot{h}={lat}$; bases $2\\cdot{ab}={2 * ab}$: $\\ro{{{lat + 2 * ab}}}$ cm$^2$"
        ap = round(a / (2 * math.tan(math.pi / n)), 1)
        ab = round(n * a * ap / 2, 2)
        lat = n * a * h
        return F.con(f"Un prisma {NOMB[n]} regular tiene arista basal $a={a}$ cm, apotema basal ${N(ap)}$ cm y altura $h={h}$ cm. "
                     f"Calcula su área total.", geo3d.prisma_regular(n, "a", "h", scale=0.55)), \
            f"Lateral ${n}\\cdot{a}\\cdot{h}={lat}$; cada base $\\dfrac{{{n * a}\\cdot{N(ap)}}}{{2}}={N(ab)}$: $\\ro{{{N(lat + 2 * ab)}}}$ cm$^2$"

    def unidades_vol(d, r):
        if d == "B":
            v = r.randint(2, 90)
            u = r.choice([("dm", "cm", 1000), ("m", "dm", 1000), ("cm", "mm", 1000), ("m", "cm", 1000000)])
            return f"Expresa ${v}$ {u[0]}$^3$ en {u[1]}$^3$.", f"${v}\\cdot{num_(u[2])}=\\ro{{{num_(v * u[2])}}}$ {u[1]}$^3$"
        if d == "M":
            v = r.randint(2, 9000)
            k = r.choice(["L_cm", "cm_L", "m_L"])
            if k == "L_cm":
                return f"¿Cuántos cm$^3$ son ${N(v / 10)}$ litros?", f"$1$ L $=1.000$ cm$^3$: $\\ro{{{num_(v * 100)}}}$ cm$^3$"
            if k == "cm_L":
                return f"¿Cuántos litros son ${num_(v)}$ cm$^3$?", f"${num_(v)}:1.000=\\ro{{{N(v / 1000, 3)}}}$ L"
            return f"¿Cuántos litros caben en ${N(v / 100)}$ m$^3$?", f"$1$ m$^3=1.000$ L: $\\ro{{{N(v * 10)}}}$ L"
        a, b, c_ = r.randint(2, 6), r.randint(2, 5), r.randint(1, 4)
        alt = [[c_] * a for _ in range(b)]
        hueco = r.random() < 0.5
        if hueco:
            alt[0][a - 1] = max(0, c_ - 1)
        n = sum(map(sum, alt))
        return F.con("¿Cuántos cubos de $1$ cm$^3$ forman el cuerpo? (Bajo cada cubo visible hay cubos hasta el suelo.)", cubos(alt)), \
            f"$\\ro{{{n}}}$ cubos, es decir, ${n}$ cm$^3$" + (" (falta un cubo en la esquina delantera derecha)" if hueco else "")

    def cubo_caja(d, r):
        if d == "B":
            a, b, c_ = r.randint(2, 20), r.randint(2, 20), r.randint(2, 20)
            if r.random() < 0.4:
                return F.con(f"Calcula el volumen del cubo de arista $a={a}$ cm.", geo3d.cubo("a", scale=0.55)), \
                    f"${a}^3=\\ro{{{num_(a ** 3)}}}$ cm$^3$"
            return F.con(f"Calcula el volumen del paralelepípedo de aristas $a={a}$ cm, $b={b}$ cm y $c={c_}$ cm.", geo3d.caja(scale=0.55)), \
                f"${a}\\cdot{b}\\cdot{c_}=\\ro{{{num_(a * b * c_)}}}$ cm$^3$"
        if d == "M":
            a, b, c_ = r.randint(2, 20), r.randint(2, 20), r.randint(2, 20) + r.choice([0, 0.5])
            V = a * b * c_
            return F.con(f"Un paralelepípedo tiene volumen ${N(V)}$ cm$^3$, $a={a}$ cm y $b={b}$ cm. Calcula $c$.", geo3d.caja(scale=0.55)), \
                f"$c={N(V)}:{a * b}=\\ro{{{N(c_)}}}$ cm"
        a = r.randint(2, 12)
        k = r.choice([2, 3])
        return (f"Si la arista de un cubo de ${a}$ cm se multiplica por ${k}$, ¿cuántas veces aumenta su volumen? Calcula ambos volúmenes.",
                f"$\\ro{{{k ** 3}}}$ veces: ${a ** 3}$ cm$^3$ y ${num_((k * a) ** 3)}$ cm$^3$")

    def prisma_vol(d, r):
        n = r.choice([3, 5, 6, 8])
        h = r.randint(2, 30)
        if d == "B":
            Ab = r.randint(4, 120)
            return F.con(f"Un prisma {NOMB[n]} tiene área basal ${Ab}$ cm$^2$ y altura ${h}$ cm. Calcula su volumen.",
                         geo3d.prisma_regular(n, "", "h", scale=0.55)), f"${Ab}\\cdot{h}=\\ro{{{num_(Ab * h)}}}$ cm$^3$"
        if d == "M":
            c1, c2 = r.randint(2, 15), r.randint(2, 15)
            return F.con(f"Un prisma recto tiene por base un triángulo rectángulo de catetos ${c1}$ y ${c2}$ cm, y altura ${h}$ cm. "
                         f"Calcula su volumen.", geo3d.prisma_base([(0, 0), (2.4, 0), (0, 1.6)], 2.2, {}, 0.55)), \
                f"$\\dfrac{{{c1}\\cdot{c2}}}{{2}}\\cdot{h}=\\ro{{{N(c1 * c2 * h / 2)}}}$ cm$^3$"
        Ab = r.randint(6, 80)
        V = Ab * h
        return F.con(f"Un prisma {NOMB[n]} tiene volumen ${num_(V)}$ cm$^3$ y altura ${h}$ cm. ¿Cuál es el área de su base?",
                     geo3d.prisma_regular(n, "", "h", scale=0.55)), f"$A_B={num_(V)}:{h}=\\ro{{{Ab}}}$ cm$^2$"

    def cilindro(d, r):
        rad, h = r.randint(1, 12), r.randint(2, 25)
        fig = geo3d.cilindro(scale=0.55)
        if d == "B":
            return F.con(f"Calcula el volumen del cilindro de radio $r={rad}$ cm y altura $h={h}$ cm. Usa $\\pi\\approx3{{,}}14$.", fig), \
                f"$\\pi\\cdot{rad}^2\\cdot{h}=$ " + PI(rad * rad * h, "cm$^3$")
        if d == "M":
            return F.con(f"Calcula el área total del cilindro de radio $r={rad}$ cm y altura $h={h}$ cm.", fig), \
                f"$2\\pi\\cdot{rad}^2+2\\pi\\cdot{rad}\\cdot{h}=$ " + PI(2 * rad * rad + 2 * rad * h, "cm$^2$")
        V = rad * rad * h
        return F.con(f"Un cilindro tiene volumen ${V}\\pi$ cm$^3$ y radio ${rad}$ cm. Calcula su altura y su área lateral.", fig), \
            f"$h={V}:{rad * rad}=\\ro{{{h}}}$ cm; lateral $2\\pi\\cdot{rad}\\cdot{h}=$ " + PI(2 * rad * h, "cm$^2$")

    def compuestos(d, r):
        if d == "B":
            a, b, c_ = r.randint(2, 10), r.randint(2, 10), r.randint(2, 10)
            a2 = r.randint(1, a - 1) if a > 2 else 1
            c2 = r.randint(1, c_ - 1) if c_ > 2 else 1
            k = 3.0 / max(a, b, c_ + c2)
            fig = tikz([geo3d.prisma_cmd([(0, 0), (a * k, 0), (a * k, b * k), (0, b * k)], c_ * k),
                        geo3d.prisma_cmd([(0, 0), (a2 * k, 0), (a2 * k, b * k), (0, b * k)], c2 * k, y0=c_ * k)], 0.6)
            return F.con(f"El cuerpo está formado por un paralelepípedo de ${a}\\times{b}\\times{c_}$ cm y, encima, otro de "
                         f"${a2}\\times{b}\\times{c2}$ cm (largo, fondo y alto). Calcula su volumen.", fig), \
                f"${a * b * c_}+{a2 * b * c2}=\\ro{{{a * b * c_ + a2 * b * c2}}}$ cm$^3$"
        if d == "M":
            a = r.randint(4, 20)
            rad = r.randint(1, a // 2 - 1) if a > 4 else 1
            fig = tikz([geo3d.prisma_cmd([(0, 0), (2.4, 0), (2.4, 2.4), (0, 2.4)], 2.4, {("b", 0): "a"}),
                        f"\\draw[fill=white] {geo3d.c((1.2, 2.4, 1.2))} ellipse (0.55 and 0.22);"], 0.55)
            return F.con(f"A un cubo de arista $a={a}$ cm se le hace una perforación cilíndrica de lado a lado, de radio ${rad}$ cm. "
                         f"Calcula el volumen que queda. Usa $\\pi\\approx3{{,}}14$.", fig), \
                f"${a ** 3}-\\pi\\cdot{rad}^2\\cdot{a}\\approx\\ro{{{N(a ** 3 - 3.14 * rad * rad * a)}}}$ cm$^3$"
        rad, h, H = r.randint(1, 6), r.randint(2, 10), r.randint(2, 10)
        rad2 = r.randint(rad + 1, rad + 5)
        return (f"Una torta tiene dos pisos cilíndricos: el de abajo de radio ${rad2}$ cm y altura ${H}$ cm, y el de arriba de radio ${rad}$ cm "
                f"y altura ${h}$ cm. Calcula su volumen total.",
                f"$\\pi({rad2}^2\\cdot{H}+{rad}^2\\cdot{h})=$ " + PI(rad2 * rad2 * H + rad * rad * h, "cm$^3$"))

    def problemas(d, r):
        k = r.choice(["piscina", "acuario", "estanque", "caja"])
        if k == "piscina":
            a, b, c_ = r.randint(4, 25), r.randint(3, 12), r.choice([1, 1.2, 1.5, 1.8, 2])
            return (f"Una piscina de ${a}$ m de largo, ${b}$ m de ancho y ${N(c_)}$ m de profundidad se llena completa. ¿Cuántos litros de agua necesita?",
                    f"$V={N(a * b * c_)}$ m$^3$ $=\\ro{{{num_(round(a * b * c_ * 1000))}}}$ L")
        if k == "acuario":
            a, b, c_ = r.randint(3, 12) * 10, r.randint(2, 6) * 10, r.randint(3, 8) * 10
            f = r.choice([2, 3, 4])
            return (f"Un acuario de ${a}\\times{b}\\times{c_}$ cm se llena hasta $\\dfrac{{{f - 1}}}{{{f}}}$ de su altura. ¿Cuántos litros tiene?",
                    f"${a}\\cdot{b}\\cdot{N(c_ * (f - 1) / f)}={N(a * b * c_ * (f - 1) / f)}$ cm$^3$ $=\\ro{{{N(a * b * c_ * (f - 1) / f / 1000)}}}$ L")
        if k == "estanque":
            rad, h = r.choice([0.5, 1, 1.5, 2, 2.5]), r.choice([1, 1.5, 2, 3])
            V = 3.14 * rad * rad * h
            return (f"Un estanque cilíndrico tiene ${N(rad)}$ m de radio y ${N(h)}$ m de altura. ¿Cuántos litros caben? Usa $\\pi\\approx3{{,}}14$.",
                    f"$\\pi\\cdot{N(rad)}^2\\cdot{N(h)}\\approx{N(V)}$ m$^3$ $\\approx\\ro{{{num_(round(V * 1000))}}}$ L")
        L, a = r.randint(2, 6) * 10, r.randint(2, 5) * 10
        c_ = r.randint(2, 4) * 10
        k_ = r.choice([5, 10])
        n = (L // k_) * (a // k_) * (c_ // k_)
        return (f"¿Cuántos cubos de ${k_}$ cm de arista caben en una caja de ${L}\\times{a}\\times{c_}$ cm?",
                f"${L // k_}\\cdot{a // k_}\\cdot{c_ // k_}=\\ro{{{n}}}$ cubos")

    return [
        S("01", "Fórmula de Euler", "practica", "En todo poliedro convexo, $C+V=A+2$.", euler, cols=2, cols_sol=1),
        S("02", "Área total", "practica", "Suma las áreas de todas las caras.", area_total, cols=2, cols_sol=1),
        S("02", "Área a partir de la red", "practica", "El área lateral es el perímetro basal por la altura.", red, cols=1, cols_sol=1),
        S("03", "Unidades de volumen y capacidad", "practica", "$1$ dm$^3=1$ L y cada unidad de volumen es $1.000$ veces la siguiente menor.", unidades_vol, cols=2, cols_sol=1),
        S("04", "Volumen del cubo y del paralelepípedo", "practica", "$V=a\\cdot b\\cdot c$.", cubo_caja, cols=2, cols_sol=1),
        S("05", "Volumen de prismas", "practica", "$V=A_B\\cdot h$.", prisma_vol, cols=2, cols_sol=1),
        S("06", "Volumen y área del cilindro", "practica", "$V=\\pi r^2h$ y $A_T=2\\pi r^2+2\\pi rh$.", cilindro, cols=2, cols_sol=1),
        S("07", "Cuerpos compuestos", "problema_rutinario", "Suma o resta los volúmenes de los cuerpos que lo forman.", compuestos, cols=1, cols_sol=1),
        S("08", "Problemas de volumen", "problema_rutinario", "Calcula el volumen y convierte a la unidad pedida.", problemas, cols=1, cols_sol=1),
    ]


TRIOS = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41), (12, 35, 37), (11, 60, 61), (28, 45, 53),
         (33, 56, 65), (16, 63, 65), (48, 55, 73), (13, 84, 85), (36, 77, 85), (39, 80, 89), (65, 72, 97)]


def trio(r, tope=100):
    while True:
        a, b, c = r.choice(TRIOS)
        k = r.randint(1, max(1, tope // c))
        if c * k <= tope:
            return (a * k, b * k, c * k) if r.random() < 0.5 else (b * k, a * k, c * k)


def raiz(n):
    """√n simplificada (texto) y su valor."""
    k = 1
    for i in range(int(math.isqrt(n)), 1, -1):
        if n % (i * i) == 0:
            k = i
            break
    m = n // (k * k)
    if m == 1:
        return f"{k}", float(k)
    return (f"{k}\\sqrt{{{m}}}" if k > 1 else f"\\sqrt{{{m}}}"), math.sqrt(n)


def tri_r(c1, c2, n1="a", n2="b", nh="c", vert=False):
    import geo_8b_pit
    return geo_8b_pit.tri_rect(c1, c2, n1, n2, nh, vert=vert, scale=0.6)


# ====================================================================== 8B · Teorema de Pitágoras
def pit():
    cod = "8B-GEO-PIT"
    F = reg(cod)

    def cuadrados_lados(d, r):
        a, b = r.randint(2, 7), r.randint(2, 6)
        if d == "B":
            A1, A2 = a * a, b * b
            return (f"Sobre los catetos de un triángulo rectángulo se construyen cuadrados de áreas ${A1}$ cm$^2$ y ${A2}$ cm$^2$. "
                    f"¿Cuál es el área del cuadrado construido sobre la hipotenusa?", f"${A1}+{A2}=\\ro{{{A1 + A2}}}$ cm$^2$")
        x0, y0 = 1, 1
        pts = [(x0, y0), (x0 + a, y0), (x0, y0 + b)]
        fig = malla(a + 2, b + 2, polis=[pts], scale=0.45)
        if d == "M":
            return F.con("Cada cuadrado mide $1$ cm de lado. Calcula las áreas de los cuadrados construidos sobre los catetos y sobre la hipotenusa.", fig), \
                f"${a * a}$ y ${b * b}$ cm$^2$; sobre la hipotenusa $\\ro{{{a * a + b * b}}}$ cm$^2$"
        rz, v = raiz(a * a + b * b)
        return F.con("Cada cuadrado mide $1$ cm de lado. Calcula la longitud de la hipotenusa.", fig), \
            f"$\\sqrt{{{a * a}+{b * b}}}=\\ro{{{rz}}}" + (f"\\approx{N(v)}$" if "sqrt" in rz else "$") + " cm"

    def hipotenusa(d, r):
        if d == "B":
            a, b, c = trio(r, 60)
            return F.con(f"Calcula la hipotenusa $c$ si $a={a}$ cm y $b={b}$ cm.", tri_r(a, b)), \
                f"$c=\\sqrt{{{a * a}+{b * b}}}=\\sqrt{{{c * c}}}=\\ro{{{c}}}$ cm"
        if d == "M":
            a, b = r.randint(1, 15), r.randint(1, 15)
            n = a * a + b * b
            if math.isqrt(n) ** 2 == n:
                return None
            rz, v = raiz(n)
            return F.con(f"Calcula la hipotenusa si los catetos miden ${a}$ y ${b}$ cm. Deja la raíz simplificada y aproxima.", tri_r(a, b)), \
                f"$\\sqrt{{{n}}}=\\ro{{{rz}\\approx{N(v)}}}$ cm"
        a, b, c = trio(r, 50)
        f = r.choice([10, 2, 4])
        return (f"Calcula la hipotenusa de un triángulo rectángulo de catetos ${N(a / f)}$ m y ${N(b / f)}$ m.",
                f"$\\sqrt{{{N(a * a / f / f, 4)}+{N(b * b / f / f, 4)}}}=\\ro{{{N(c / f)}}}$ m")

    def cateto(d, r):
        a, b, c = trio(r, 80)
        if d == "B":
            return F.con(f"Calcula el cateto $b$ si $c={c}$ cm y $a={a}$ cm.", tri_r(a, b)), \
                f"$b=\\sqrt{{{c * c}-{a * a}}}=\\sqrt{{{b * b}}}=\\ro{{{b}}}$ cm"
        if d == "M":
            c_, a_ = r.randint(3, 20), r.randint(1, 18)
            if a_ >= c_:
                return None
            n = c_ * c_ - a_ * a_
            if math.isqrt(n) ** 2 == n:
                return None
            rz, v = raiz(n)
            return (f"La hipotenusa de un triángulo rectángulo mide ${c_}$ cm y un cateto ${a_}$ cm. Calcula el otro cateto.",
                    f"$\\sqrt{{{c_ * c_}-{a_ * a_}}}=\\sqrt{{{n}}}=\\ro{{{rz}\\approx{N(v)}}}$ cm")
        return (f"En un triángulo rectángulo la hipotenusa mide ${c}$ cm y un cateto mide ${c - a}$ cm menos que ella. Calcula el área del triángulo.",
                f"Cateto ${a}$; el otro $\\sqrt{{{c * c}-{a * a}}}={b}$: área $\\dfrac{{{a}\\cdot{b}}}{{2}}=\\ro{{{N(a * b / 2)}}}$ cm$^2$")

    def reciproco(d, r):
        if d == "A":
            a, b, c = trio(r, 60)
            m, n_ = max(a, b), min(a, b)
            return (f"Un triángulo rectángulo tiene dos lados de ${m}$ cm y ${n_}$ cm, y un tercer lado $x$. Calcula $x$ si: a) $x$ es la "
                    f"hipotenusa; b) $x$ es un cateto.",
                    f"a) $\\sqrt{{{m * m}+{n_ * n_}}}=\\ro{{{c}}}$ cm; b) $\\sqrt{{{m * m}-{n_ * n_}}}\\approx\\ro{{{N(math.sqrt(m * m - n_ * n_))}}}$ cm")
        if r.random() < 0.5:
            a, b, c = trio(r, 60)
        else:
            a, b = r.randint(3, 30), r.randint(3, 30)
            c = math.isqrt(a * a + b * b) + r.choice([0, 1])
            if c <= max(a, b):
                return None
        L = sorted([a, b, c])
        ok = L[0] ** 2 + L[1] ** 2 == L[2] ** 2
        comp = "=" if ok else ("<" if L[0] ** 2 + L[1] ** 2 < L[2] ** 2 else ">")
        t = "rectángulo" if ok else ("obtusángulo" if comp == "<" else "acutángulo")
        if d == "B":
            return (f"¿Es rectángulo el triángulo de lados ${L[0]}$, ${L[1]}$ y ${L[2]}$ cm?",
                    f"${L[0] ** 2}+{L[1] ** 2}={L[0] ** 2 + L[1] ** 2}" + f"{comp}{L[2] ** 2}$: {R('Sí' if ok else 'No')}")
        return (f"Clasifica según sus ángulos el triángulo de lados ${L[0]}$, ${L[1]}$ y ${L[2]}$ cm comparando $a^2+b^2$ con $c^2$.",
                f"${L[0] ** 2 + L[1] ** 2}{comp}{L[2] ** 2}$: {R(t)}")

    def notables(d, r):
        a = r.randint(2, 20)
        k = r.choice(["cuad", "equi"])
        if k == "cuad":
            import geo_8b_pit
            if d == "A":
                return (f"La diagonal de un cuadrado mide ${a}\\sqrt{{2}}$ cm. Calcula su lado, su perímetro y su área.",
                        f"Lado $\\ro{{{a}}}$ cm, perímetro $\\ro{{{4 * a}}}$ cm y área $\\ro{{{a * a}}}$ cm$^2$")
            return F.con(f"Calcula la diagonal $d$ de un cuadrado de lado ${a}$ cm.", geo_8b_pit.cuadrado_diag()), \
                f"$d=\\sqrt{{{a * a}+{a * a}}}=\\ro{{{a}\\sqrt{{2}}\\approx{N(a * math.sqrt(2))}}}$ cm"
        import geo_8b_pit
        a2 = 2 * a
        if d == "A":
            return (f"La altura de un triángulo equilátero mide ${a}\\sqrt{{3}}$ cm. Calcula su lado y su área.",
                    f"$h=\\dfrac{{\\ell\\sqrt3}}{{2}}$: $\\ell=\\ro{{{a2}}}$ cm; área $\\dfrac{{{a2}\\cdot{a}\\sqrt3}}{{2}}=\\ro{{{a * a}\\sqrt{{3}}\\approx{N(a * a * math.sqrt(3))}}}$ cm$^2$")
        return F.con(f"Calcula la altura $h$ de un triángulo equilátero de lado ${a2}$ cm.", geo_8b_pit.equilatero()), \
            f"$h=\\sqrt{{{a2 * a2}-{a * a}}}=\\ro{{{a}\\sqrt{{3}}\\approx{N(a * math.sqrt(3))}}}$ cm"

    def en_figuras(d, r):
        import geo_8b_pit
        k = r.choice(["rect", "rombo", "trap", "caja"] if d != "B" else ["rect", "rombo"])
        if k == "rect":
            a, b, c = trio(r, 60)
            return F.con(f"Calcula la diagonal $d$ de un rectángulo de lados $a={a}$ cm y $b={b}$ cm.", geo_8b_pit.rect_diag()), \
                f"$d=\\sqrt{{{a * a}+{b * b}}}=\\ro{{{c}}}$ cm"
        if k == "rombo":
            a, b, c = trio(r, 50)
            return F.con(f"Las diagonales de un rombo miden ${2 * a}$ cm y ${2 * b}$ cm. Calcula su lado y su perímetro.", geo_8b_pit.rombo()), \
                f"Semidiagonales ${a}$ y ${b}$: lado $\\ro{{{c}}}$ cm; perímetro $\\ro{{{4 * c}}}$ cm"
        if k == "trap":
            a, b, c = trio(r, 40)
            base_m = r.randint(2, 20)
            return F.con(f"Un trapecio isósceles tiene bases de ${base_m + 2 * a}$ cm y ${base_m}$ cm, y lados no paralelos de ${c}$ cm. "
                         f"Calcula su altura y su área.", geo_8b_pit.trapecio_iso()), \
                f"$h=\\sqrt{{{c * c}-{a * a}}}=\\ro{{{b}}}$ cm; área $\\ro{{{N((2 * base_m + 2 * a) * b / 2)}}}$ cm$^2$"
        a, b, c = r.randint(1, 12), r.randint(1, 12), r.randint(1, 12)
        n = a * a + b * b + c * c
        rz, v = raiz(n)
        return F.con(f"Calcula la diagonal $D$ de una caja de ${a}\\times{b}\\times{c}$ cm (la que une dos vértices opuestos).",
                     tikz([geo3d.prisma_cmd([(0, 0), (3, 0), (3, 1.8), (0, 1.8)], 1.6),
                           f"\\draw[naranjo, thick] {geo3d.c((0, 0, 0))} -- {geo3d.c((3, 1.6, 1.8))} node[pos=0.6, above, black] {{$D$}};"], 0.6)), \
            f"$D=\\sqrt{{{a * a}+{b * b}+{c * c}}}=\\ro{{" + (f"{rz}\\approx{N(v)}" if "sqrt" in rz else rz) + "}$ cm"

    def contexto(d, r):
        k = r.choice(["escalera", "tele", "rampa", "volantin", "plano", "cancha"])
        if k == "escalera":
            a, b, c = trio(r, 30)
            f = 2 if c > 10 else 1
            import geo_8b_pit
            return F.con(f"Una escalera de ${N(c / f)}$ m se apoya en una pared con su pie a ${N(a / f)}$ m de ella. ¿A qué altura llega?",
                         geo_8b_pit.escalera()), f"$\\sqrt{{{N(c * c / f / f)}-{N(a * a / f / f)}}}=\\ro{{{N(b / f)}}}$ m"
        if k == "tele":
            a, b = r.choice([(16, 9), (4, 3)])
            p = r.choice([24, 32, 40, 43, 50, 55, 65]) if (a, b) == (16, 9) else r.choice([10, 15, 20, 25, 30])
            dg = math.hypot(a, b)
            return (f"Una pantalla de proporción ${a}:{b}$ tiene ${p}$ pulgadas de diagonal. ¿Cuánto miden su ancho y su alto, en pulgadas?",
                    f"Diagonal de la proporción: $\\sqrt{{{a * a}+{b * b}}}\\approx{N(dg)}$; ancho $\\approx\\ro{{{N(p * a / dg, 1)}}}$ y alto $\\approx\\ro{{{N(p * b / dg, 1)}}}$")
        if k == "rampa":
            h = r.choice([0.4, 0.5, 0.6, 0.75, 0.8, 0.9, 1.2])
            L = r.choice([3, 4, 5, 6, 8])
            return (f"Una rampa sube ${N(h)}$ m en una distancia horizontal de ${L}$ m. ¿Cuánto mide la rampa?",
                    f"$\\sqrt{{{N(L * L)}+{N(h * h, 4)}}}\\approx\\ro{{{N(math.hypot(L, h))}}}$ m")
        if k == "volantin":
            a, b, c = trio(r, 100)
            return (f"Un volantín está a ${b}$ m de altura sobre las manos de quien lo eleva, y su sombra queda a ${a}$ m de él en el suelo. "
                    f"¿Cuánto hilo tiene suelto (en línea recta)?", f"$\\sqrt{{{a * a}+{b * b}}}=\\ro{{{c}}}$ m")
        if k == "plano":
            p = puntos_azar(r, 2, -6, 6)
            dx, dy = p[1][0] - p[0][0], p[1][1] - p[0][1]
            if not (dx and dy):
                return None
            n = dx * dx + dy * dy
            rz, v = raiz(n)
            fig = plano(*caja_plano(p), puntos=[("A", p[0], "above left"), ("B", p[1], "above right")], segs=[(p[0], p[1])], scale=0.38)
            return F.con("Calcula la distancia entre $A$ y $B$ formando un triángulo rectángulo con la cuadrícula.", fig), \
                f"Catetos ${abs(dx)}$ y ${abs(dy)}$: $\\sqrt{{{n}}}=\\ro{{" + (f"{rz}\\approx{N(v)}" if "sqrt" in rz else rz) + "}$"
        a, b = r.choice([(90, 45), (100, 60), (105, 68), (40, 20), (28, 15), (24, 12)])
        return (f"Una cancha rectangular mide ${a}\\times{b}$ m. ¿Cuántos metros se ahorra quien la cruza en diagonal en vez de ir por los bordes?",
                f"Diagonal $\\approx{N(math.hypot(a, b))}$ m: se ahorra $\\approx\\ro{{{N(a + b - math.hypot(a, b))}}}$ m")

    def perimetro_tr(d, r):
        a, b, c = trio(r, 60 if d == "B" else 100)
        if d == "B":
            return F.con(f"Un triángulo rectángulo tiene catetos $a={a}$ cm y $b={b}$ cm. Calcula su perímetro.", tri_r(a, b)), \
                f"$c={c}$: $P={a}+{b}+{c}=\\ro{{{a + b + c}}}$ cm"
        if d == "M":
            return F.con(f"Un triángulo rectángulo tiene hipotenusa $c={c}$ cm y cateto $a={a}$ cm. Calcula su perímetro y su área.", tri_r(a, b)), \
                f"$b={b}$: $P=\\ro{{{a + b + c}}}$ cm y $A=\\ro{{{N(a * b / 2)}}}$ cm$^2$"
        return F.con(f"Un triángulo rectángulo tiene área ${N(a * b / 2)}$ cm$^2$ y un cateto $a={a}$ cm. Calcula su perímetro.", tri_r(a, b)), \
            f"$b=\\dfrac{{2\\cdot{N(a * b / 2)}}}{{{a}}}={b}$, $c={c}$: $P=\\ro{{{a + b + c}}}$ cm"

    return [
        S("01", "Áreas de los cuadrados sobre los lados", "representacion", "El área del cuadrado sobre la hipotenusa es la suma de las otras dos.", cuadrados_lados, cols=2, cols_sol=1),
        S("02", "Calcular la hipotenusa", "practica", "$c=\\sqrt{a^2+b^2}$.", hipotenusa, cols=2, cols_sol=1),
        S("03", "Calcular un cateto", "practica", "$b=\\sqrt{c^2-a^2}$.", cateto, cols=1, cols_sol=1),
        S("03", "Perímetro y área del triángulo rectángulo", "practica", "Calcula primero el lado que falta con el teorema de Pitágoras.", perimetro_tr, cols=2, cols_sol=1),
        S("04", "Recíproco del teorema", "practica", "Si $a^2+b^2=c^2$ (con $c$ el lado mayor), el triángulo es rectángulo.", reciproco, cols=1, cols_sol=1),
        S("05", "Diagonal del cuadrado y altura del equilátero", "practica", "Divide la figura en triángulos rectángulos.", notables, cols=2, cols_sol=1),
        S("06", "Pitágoras en figuras y cuerpos", "practica", "Busca el triángulo rectángulo dentro de la figura.", en_figuras, cols=2, cols_sol=1),
        S("07", "Problemas con Pitágoras", "problema_rutinario", "Haz un dibujo e identifica catetos e hipotenusa.", contexto, cols=1, cols_sol=1),
    ]


def bandera(r, x0, y0):
    """Figura asimétrica de 4 vértices (sirve para distinguir reflexiones de rotaciones)."""
    a, b = r.randint(2, 3), r.randint(1, 2)
    return [(x0, y0), (x0, y0 + a), (x0 + b, y0 + a - 1 if a > 2 else y0 + a), (x0 + 1, y0 + 1)]


ISOF = {"tx": None, "ry": lambda p: (-p[0], p[1]), "rx": lambda p: (p[0], -p[1]), "r90": lambda p: (-p[1], p[0]),
        "r180": lambda p: (-p[0], -p[1]), "r270": lambda p: (p[1], -p[0])}
ISON = {"tx": "una traslación", "ry": "una reflexión respecto del eje $Y$", "rx": "una reflexión respecto del eje $X$",
        "r90": "una rotación de $90^\\circ$ en sentido antihorario con centro en el origen", "r180": "una rotación de $180^\\circ$ con centro en el origen (simetría central)",
        "r270": "una rotación de $90^\\circ$ en sentido horario con centro en el origen"}


def lista_pts(noms, pts):
    return ",\\ ".join(f"{n}{pc(p)}" for n, p in zip(noms, pts))


# ====================================================================== 8B · Isometrías
def iso():
    cod = "8B-GEO-ISO"
    F = reg(cod)

    def identificar(d, r):
        k = r.choice(list(ISOF))
        P = bandera(r, r.randint(1, 3), r.randint(1, 2))
        if k == "tx":
            v = (r.choice([-6, -5, -4, 4, 5]), r.choice([-4, -3, 0, 3]))
            Im = [(x + v[0], y + v[1]) for x, y in P]
        else:
            Im = [ISOF[k](p) for p in P]
        fig = plano(*caja_plano(P + Im), polis=[P], imag=[Im], scale=0.38)
        if d == "B":
            return F.con("¿Qué isometría transforma la figura azul en la roja?", fig), R(ISON[k].capitalize()) + (f" según $\\vec v={pc(v)}$" if k == "tx" else "")
        ori = "conserva" if k in ("tx", "r90", "r180", "r270") else "invierte"
        return F.con("¿Qué isometría transforma la figura azul en la roja? ¿Conserva o invierte la orientación?", fig), \
            R(ISON[k].capitalize()) + (f" según $\\vec v={pc(v)}$" if k == "tx" else "") + f"; {R(ori)} la orientación"

    def traslacion(d, r):
        P = puntos_azar(r, 3, -4, 4)
        if area_pol(P) < 2:
            return None
        v = (r.randint(-5, 5), r.randint(-5, 5))
        if v == (0, 0):
            return None
        Im = [(x + v[0], y + v[1]) for x, y in P]
        if d == "B":
            return (f"Traslada el triángulo ${lista_pts('ABC', P)}$ según $\\vec v={pc(v)}$.",
                    "$" + lista_pts(["\\ro{A'", "\\ro{B'", "\\ro{C'"], Im).replace(")", ")}") + "$")
        if d == "M":
            fig = plano(*caja_plano(P + Im), polis=[P], imag=[Im], puntos=[("A", P[0], "below left"), ("A'", Im[0], "below left")], scale=0.38)
            return F.con("La figura roja es la traslación de la azul. Escribe el vector de traslación.", fig), f"$\\vec v=\\ro{{{pc(v)}}}$"
        w = (r.randint(-5, 5), r.randint(-5, 5))
        return (f"Al punto $A{pc(P[0])}$ se le aplica la traslación $\\vec v={pc(v)}$ y luego $\\vec w={pc(w)}$. ¿Dónde queda? "
                f"¿Qué traslación única produce el mismo efecto?",
                f"$\\ro{{{pc((P[0][0] + v[0] + w[0], P[0][1] + v[1] + w[1]))}}}$; $\\vec v+\\vec w=\\ro{{{pc((v[0] + w[0], v[1] + w[1]))}}}$")

    def reflexion(d, r):
        if d == "B":
            p = puntos_azar(r, 1, -7, 7)[0]
            e = r.choice(["X", "Y"])
            q = (p[0], -p[1]) if e == "X" else (-p[0], p[1])
            return f"Refleja el punto $P{pc(p)}$ respecto del eje ${e}$.", f"$\\ro{{P'{pc(q)}}}$"
        P = puntos_azar(r, 3, -3, 4)
        if area_pol(P) < 2:
            return None
        if d == "M":
            k = r.randint(-3, 3)
            vert = r.random() < 0.5
            Im = [(2 * k - x, y) for x, y in P] if vert else [(x, 2 * k - y) for x, y in P]
            xm, xM, ym, yM = caja_plano(P + Im)
            eje = f"({k},{ym - 0.5}) -- ({k},{yM + 0.5})" if vert else f"({xm - 0.5},{k}) -- ({xM + 0.5},{k})"
            fig = plano(xm, xM, ym, yM, polis=[P], puntos=[(n, p, "above right") for n, p in zip("ABC", P)], scale=0.38, ejes_extra=[eje])
            L = f"x={k}" if vert else f"y={k}"
            return F.con(f"Refleja el triángulo respecto de la recta ${L}$ (punteada) y escribe las coordenadas de la imagen.", fig), \
                "$" + ",\\ ".join(f"\\ro{{{n}'{pc(q)}}}" for n, q in zip("ABC", Im)) + "$"
        p = P[0]
        return (f"Refleja $P{pc(p)}$ respecto de la recta $y=x$ y luego respecto del eje $X$. ¿Dónde queda?",
                f"$y=x$ intercambia las coordenadas: ${pc((p[1], p[0]))}$; luego el eje $X$: $\\ro{{{pc((p[1], -p[0]))}}}$")

    def central(d, r):
        p = puntos_azar(r, 1, -7, 7)[0]
        if d == "B":
            return f"Escribe el simétrico de $P{pc(p)}$ respecto del origen.", f"$\\ro{{P'{pc((-p[0], -p[1]))}}}$"
        c = (r.randint(-4, 4), r.randint(-4, 4))
        q = (2 * c[0] - p[0], 2 * c[1] - p[1])
        if d == "M":
            P = puntos_azar(r, 3, -3, 3)
            if area_pol(P) < 2:
                return None
            Im = [(2 * c[0] - x, 2 * c[1] - y) for x, y in P]
            fig = plano(*caja_plano(P + Im + [c]), polis=[P], puntos=[(n, pp, "above right") for n, pp in zip("ABC", P)] + [("O", c, "below right")], scale=0.36)
            return F.con(f"Aplica al triángulo la simetría central de centro $O{pc(c)}$. Escribe las coordenadas de la imagen.", fig), \
                "$" + ",\\ ".join(f"\\ro{{{n}'{pc(qq)}}}" for n, qq in zip("ABC", Im)) + "$"
        return (f"Con una simetría central, el punto $P{pc(p)}$ va a parar a $P'{pc(q)}$. ¿Cuál es el centro de simetría?",
                f"El punto medio de $\\overline{{PP'}}$: $\\ro{{{pc(c)}}}$")

    def rotacion(d, r):
        g_ = r.choice([90, 180, 270])
        f = {90: ISOF["r90"], 180: ISOF["r180"], 270: ISOF["r270"]}[g_]
        txt = {90: "$90^\\circ$ en sentido antihorario", 180: "$180^\\circ$", 270: "$90^\\circ$ en sentido horario"}[g_]
        if d == "B":
            p = puntos_azar(r, 1, -7, 7)[0]
            return f"Rota el punto $P{pc(p)}$ en {txt} con centro en el origen.", f"$\\ro{{P'{pc(f(p))}}}$"
        if d == "M":
            P = puntos_azar(r, 3, -4, 4)
            if area_pol(P) < 2:
                return None
            fig = plano(*caja_plano(P + [f(p) for p in P]), polis=[P], puntos=[(n, p, "above right") for n, p in zip("ABC", P)], scale=0.38)
            return F.con(f"Rota el triángulo en {txt} con centro en el origen y escribe las coordenadas de la imagen.", fig), \
                "$" + ",\\ ".join(f"\\ro{{{n}'{pc(f(p))}}}" for n, p in zip("ABC", P)) + "$"
        c = (r.randint(-3, 3), r.randint(-3, 3))
        p = puntos_azar(r, 1, -5, 5)[0]
        rel = (p[0] - c[0], p[1] - c[1])
        fr = f(rel)
        q = (fr[0] + c[0], fr[1] + c[1])
        return (f"Rota el punto $P{pc(p)}$ en {txt} con centro en $C{pc(c)}$.",
                f"Respecto de $C$, $P$ está en ${pc(rel)}$; rotado: ${pc(fr)}$; sumando $C$: $\\ro{{P'{pc(q)}}}$")

    def composicion(d, r):
        if d == "B":
            p = puntos_azar(r, 1, -6, 6)[0]
            return (f"Refleja $P{pc(p)}$ respecto del eje $X$ y luego respecto del eje $Y$. ¿Dónde queda? ¿Qué isometría única equivale?",
                    f"${pc((p[0], -p[1]))}\\to\\ro{{{pc((-p[0], -p[1]))}}}$: una \\ro{{rotación de $180^\\circ$ con centro en el origen}} (simetría central)")
        if d == "M":
            p = puntos_azar(r, 1, -6, 6)[0]
            v = (r.randint(-5, 5), r.randint(-5, 5))
            e = r.choice(["X", "Y"])
            t = (p[0] + v[0], p[1] + v[1])
            q = (t[0], -t[1]) if e == "X" else (-t[0], t[1])
            return (f"Al punto $P{pc(p)}$ se le aplica la traslación $\\vec v={pc(v)}$ y luego la reflexión respecto del eje ${e}$. ¿Dónde queda?",
                    f"${pc(t)}\\to\\ro{{{pc(q)}}}$")
        a, b = sorted(r.sample(range(-5, 6), 2))
        p = (r.randint(-6, 6), r.randint(-4, 4))
        q1 = (2 * a - p[0], p[1])
        q2 = (2 * b - q1[0], q1[1])
        return (f"Se refleja $P{pc(p)}$ respecto de la recta $x={a}$ y luego respecto de $x={b}$. ¿Dónde queda? ¿Qué isometría única equivale?",
                f"${pc(q1)}\\to\\ro{{{pc(q2)}}}$: una traslación de vector $\\ro{{({2 * (b - a)},0)}}$ (el doble de la distancia entre las rectas)")

    def simetrias_fig(d, r):
        nom = {3: "triángulo equilátero", 4: "cuadrado", 5: "pentágono regular", 6: "hexágono regular",
               8: "octágono regular", 9: "eneágono regular", 10: "decágono regular", 12: "dodecágono regular"}
        n = r.choice(list(nom))
        nom = nom[n]
        Rr = 1.3
        pts = [(Rr * math.cos(math.radians(90 + 360 * k / n)), Rr * math.sin(math.radians(90 + 360 * k / n))) for k in range(n)]
        fig = poli(pts, None, 0.6)
        if d == "B":
            return F.con(f"¿Cuántos ejes de simetría tiene el {nom}?", fig), M(n)
        if d == "M":
            return F.con(f"¿Cuál es el menor ángulo de rotación que deja al {nom} igual? ¿Cuántas rotaciones distintas (menores que $360^\\circ$) lo dejan igual?", fig), \
                f"$\\ro{{{G(Q(360, n))}}}$; $\\ro{{{n}}}$ rotaciones, contando la de $0^\\circ$"
        I = 180 - Q(360, n)
        tes = 360 % I == 0
        return (f"Cada ángulo interior de un {nom} mide ${G(I)}$. ¿Se puede teselar el plano solo con {nom.split()[0]}s regulares iguales? Justifica.",
                f"{R('Sí') if tes else R('No')}: $360^\\circ:{G(I)}" + (f"={int(360 / I)}$ es exacto." if tes else f"\\approx{N(float(360 / I))}$ no es entero."))

    def problemas(d, r):
        if d == "B":
            p = (r.randint(-8, 8), r.randint(-6, 6))
            v = (r.randint(-6, 6), r.randint(-6, 6))
            if 0 in v:
                return None
            return (f"Un barco está en el punto ${pc(p)}$ de un mapa (en km). Navega ${abs(v[0])}$ km hacia el {'este' if v[0] > 0 else 'oeste'} y "
                    f"${abs(v[1])}$ km hacia el {'norte' if v[1] > 0 else 'sur'}. ¿En qué punto queda y cuál es el vector de traslación?",
                    f"$\\ro{{{pc((p[0] + v[0], p[1] + v[1]))}}}$, $\\vec v=\\ro{{{pc(v)}}}$")
        if d == "M":
            m = r.randint(5, 55)
            return (f"El minutero de un reloj gira con centro en el eje del reloj. ¿Cuántos grados gira entre las 3:00 y las 3:{m:02d}? "
                    f"¿Es una rotación en sentido horario o antihorario?", f"$6^\\circ\\cdot{m}=\\ro{{{6 * m}^\\circ}}$, en sentido {R('horario')}")
        x, y = r.randint(1, 6), r.randint(1, 6)
        return (f"Un diseño se arma con la pieza de vértice $P({x},{y})$ y sus imágenes al rotarla $90^\\circ$, $180^\\circ$ y $270^\\circ$ con "
                f"centro en el origen. ¿Dónde quedan las tres copias de $P$?",
                f"$\\ro{{({-y},{x})}}$, $\\ro{{({-x},{-y})}}$ y $\\ro{{({y},{-x})}}$")

    return [
        S("01", "Reconocer la isometría", "representacion", "Compara posición, orientación y sentido de la figura y su imagen.", identificar, cols=2, cols_sol=1),
        S("02", "Traslaciones", "practica", "Suma las componentes del vector a cada coordenada.", traslacion, cols=2, cols_sol=1),
        S("03", "Reflexiones", "practica", "Cada punto y su imagen están a la misma distancia del eje, en una perpendicular a él.", reflexion, cols=2, cols_sol=1),
        S("04", "Simetría central", "practica", "El centro es el punto medio entre cada punto y su imagen.", central, cols=2, cols_sol=1),
        S("05", "Rotaciones", "practica", "Con centro en el origen: $90^\\circ$ antihorario lleva $(x,y)$ a $(-y,x)$; $180^\\circ$ a $(-x,-y)$.", rotacion, cols=2, cols_sol=1),
        S("06", "Composición de isometrías", "problema_rutinario", "Aplica las isometrías una tras otra, en el orden indicado.", composicion, cols=1, cols_sol=1),
        S("07", "Simetrías de polígonos y teselaciones", "practica", "Un polígono regular de $n$ lados tiene $n$ ejes de simetría.", simetrias_fig, cols=2, cols_sol=1),
        S("08", "Problemas de isometrías", "problema_rutinario", "Identifica qué isometría describe el movimiento.", problemas, cols=1, cols_sol=1),
    ]


SPECS = {"7B-GEO-ANG": ang, "7B-GEO-TRI": tri, "7B-GEO-SEC": sec, "7B-GEO-AREA": area, "7B-GEO-CIRC": circ, "7B-GEO-CART": cart,
         "8B-GEO-PRIS": pris, "8B-GEO-PIT": pit, "8B-GEO-ISO": iso}
