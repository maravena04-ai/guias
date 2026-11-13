"""nam_7b.py · Generadores de la ampliación de Números para 7° básico."""
from fractions import Fraction as Q

from algebra_ampliacion import S
from nam_util import (num, fr, mixto, Z, DEC, DQ, PES, M, MB, divisores, es_primo, fact_tex, mcd, mcm, lista,
                      a, F, P, C)

# ============================================================================ 7° ENTEROS: ADICIÓN Y SUSTRACCIÓN
RANGO = {"t": (1, 30), "h": (5, 120), "d": (500, 90000), "p": (1, 12), "y": (50, 900), "g": (2, 60)}
CTX = [  # (texto con {v}, signo, tipo de valor)
    ("una temperatura de ${v}\\,^\\circ$C bajo cero", -1, "t"), ("una temperatura de ${v}\\,^\\circ$C sobre cero", 1, "t"),
    ("un buzo a ${v}$ m bajo el nivel del mar", -1, "h"), ("un avión a ${v}$ m sobre el nivel del mar", 1, "h"),
    ("un depósito de $\\$\\,{v}$", 1, "d"), ("un cargo (retiro) de $\\$\\,{v}$", -1, "d"),
    ("el subterráneo ${v}$ de un edificio", -1, "p"), ("el piso ${v}$ de un edificio", 1, "p"),
    ("una ganancia de $\\$\\,{v}$", 1, "d"), ("una pérdida de $\\$\\,{v}$", -1, "d"),
    ("el año ${v}$ antes de Cristo", -1, "y"), ("el año ${v}$ después de Cristo", 1, "y"),
    ("perder ${v}$ puntos en un juego", -1, "g"), ("ganar ${v}$ puntos en un juego", 1, "g"),
]


def _val(r, tipo):
    lo, hi = RANGO[tipo]
    v = r.randint(lo, hi)
    return v - v % 100 if tipo == "d" and v > 1000 else v


def g_ent_ctx(d, r):
    t, s, tp = r.choice(CTX)
    v = _val(r, tp)
    if d == "B":
        return "Representa con un número entero: " + t.format(v=num(v)) + ".", M(f"{'+' if s > 0 else ''}{num(s * v)}")
    if d == "M":
        t2, s2, tp2 = r.choice([c for c in CTX if c[1] == -s and c[2] == tp])
        w = _val(r, tp2)
        return (f"Representa con números enteros y compara: " + t.format(v=num(v)) + " y " + t2.format(v=num(w))
                + ". ¿Cuál es menor?", M(f"{num(s * v)}\\ \\text{{y}}\\ {num(s2 * w)}") + "; es menor "
                + M(num(min(s * v, s2 * w))) + ".")
    mov, sg, tp = r.choice([("Un ascensor sube {v} pisos y luego baja {v} pisos", 1, "p"),
                            ("Un buzo desciende {v} m y luego asciende {v} m", -1, "h"),
                            ("La temperatura baja {v} grados y luego sube {v} grados", -1, "t"),
                            ("Un jugador gana {v} puntos y luego pierde {v} puntos", 1, "g")])
    v = _val(r, tp)
    return (mov.format(v=f"${num(v)}$") + ". Escribe la adición de números enteros que lo representa y explica el resultado.",
            M(f"{Z(sg * v)}+{Z(-sg * v)}=0") + ": no hay cambio, son movimientos opuestos.")


def g_ent_recta(d, r):
    if d == "B":
        x, k = r.randint(-9, 9), r.randint(2, 9)
        lado = r.choice(["derecha", "izquierda"])
        res = x + k if lado == "derecha" else x - k
        return f"¿Qué número entero está ${k}$ unidades a la {lado} de ${num(x)}$ en la recta numérica?", M(num(res))
    if d == "M":
        v = r.sample(range(-25, 26), 5)
        return ("Ordena de menor a mayor: " + ",\\ ".join(M(num(x)) for x in v) + ".",
                M("<".join(num(x) for x in sorted(v))))
    x = r.randint(-30, -2)
    y = r.randint(x + 3, 25)
    return (f"¿Cuántos números enteros hay entre ${num(x)}$ y ${num(y)}$, sin contarlos a ellos?",
            M(num(y - x - 1)) + f" números (de ${num(x + 1)}$ a ${num(y - 1)}$).")


def g_ent_abs(d, r):
    if d == "B":
        v = r.sample([x for x in range(-60, 61) if x], 4)
        return ("Calcula: " + ",\\ ".join(M(f"|{num(x)}|") for x in v) + ".", ",\\ ".join(M(num(abs(x))) for x in v))
    if d == "M":
        x, y = r.randint(-40, -1), r.randint(-40, 40)
        op = r.choice(["+", "-"])
        res = abs(x) + abs(y) if op == "+" else abs(x) - abs(y)
        return MB(f"|{num(x)}|{op}|{num(y)}|"), M(f"{abs(x)}{op}{abs(y)}={num(res)}")
    k = r.randint(2, 30)
    tipo = r.choice(["abs", "opabs", "menor"])
    if tipo == "abs":
        return f"¿Qué números enteros tienen valor absoluto ${k}$?", M(f"{k}\\ \\text{{y}}\\ -{k}")
    if tipo == "opabs":
        return f"Calcula el opuesto de $|-{k}|$ y el valor absoluto del opuesto de ${k}$.", M(f"-{k}") + " y " + M(f"{k}")
    return (f"¿Cuántos números enteros tienen valor absoluto menor que ${k}$?",
            M(num(2 * k - 1)) + f" (de ${-(k - 1)}$ a ${k - 1}$).")


def g_ent_dist(d, r):
    if d == "B":
        x = r.randint(-20, -1)
        y = r.randint(-25, -1)
        if x == y:
            return None
        return f"¿Cuál es la distancia entre ${num(x)}$ y ${num(y)}$ en la recta numérica?", M(f"|{num(x)}-{Z(y)}|={abs(x - y)}")
    if d == "M":
        x, y = r.randint(-30, -1), r.randint(1, 30)
        return f"¿Cuál es la distancia entre ${num(x)}$ y ${num(y)}$ en la recta numérica?", M(f"|{num(y)}-{Z(x)}|={y - x}")
    if r.random() < 0.5:
        x, k = r.randint(-20, 20), r.randint(2, 12)
        return (f"¿Qué números enteros están a ${k}$ unidades de distancia de ${num(x)}$?",
                M(num(x - k)) + " y " + M(num(x + k)))
    x = r.randint(-30, 10)
    y = x + 2 * r.randint(2, 15)
    return (f"¿Qué número entero está exactamente a la misma distancia de ${num(x)}$ que de ${num(y)}$?",
            M(num((x + y) // 2)))


def g_ent_suma(d, r):
    if d == "B":
        s = r.choice([1, -1])
        x, y = s * r.randint(2, 30), s * r.randint(2, 30)
        return MB(f"{Z(x)}+{Z(y)}"), M(num(x + y))
    if d == "M":
        x, y = r.randint(5, 60), r.randint(5, 60)
        if x == y:
            return None
        x, y = r.choice([(x, -y), (-x, y)])
        return MB(f"{Z(x)}+{Z(y)}"), M(num(x + y))
    v = [r.choice([1, -1]) * r.randint(3, 50) for _ in range(r.randint(3, 4))]
    return MB("+".join(Z(x) for x in v)), M(num(sum(v)))


def g_ent_recta_suma(d, r):
    n = 2 if d != "A" else 3
    v = [r.randint(-8, 8)] + [r.choice([1, -1]) * r.randint(2, 7) for _ in range(n - 1)]
    if d == "B":
        v[1] = abs(v[1])
    elif d == "M":
        v[1] = -abs(v[1])
    pasos, pos = [], v[0]
    for x in v[1:]:
        pasos.append(f"${abs(x)}$ a la {'derecha' if x > 0 else 'izquierda'}")
        pos += x
    return MB("+".join(Z(x) for x in v)), f"Desde ${num(v[0])}$: " + ", luego ".join(pasos) + f". Llega a ${num(pos)}$."


def g_ent_prop(d, r):
    x, y, z = (r.choice([1, -1]) * r.randint(2, 25) for _ in range(3))
    if d == "B":
        return (f"Calcula ${Z(x)}+{Z(y)}$ y ${Z(y)}+{Z(x)}$. ¿Qué propiedad de la adición se verifica?",
                f"Ambos dan ${num(x + y)}$: propiedad conmutativa.")
    if d == "M":
        return (f"Calcula $[{Z(x)}+{Z(y)}]+{Z(z)}$ y ${Z(x)}+[{Z(y)}+{Z(z)}]$. ¿Qué propiedad se verifica?",
                f"${Z(x + y)}+{Z(z)}={num(x + y + z)}$ y ${Z(x)}+{Z(y + z)}={num(x + y + z)}$: propiedad asociativa.")
    if r.random() < 0.5:
        return (f"Encuentra el número que falta y nombra la propiedad: ${Z(x)}+\\square=0$",
                M(num(-x)) + ": el opuesto (elemento inverso aditivo).")
    return (f"Encuentra el número que falta y nombra la propiedad: $\\square+{Z(x)}={num(x)}$",
            M("0") + ": elemento neutro de la adición.")


def g_ent_resta(d, r):
    if d == "B":
        x, y = r.randint(1, 20), r.randint(1, 30)
        if x >= y:
            return None
        return MB(f"{num(x)}-{num(y)}"), M(num(x - y))
    if d == "M":
        x, y = r.randint(-40, 40), r.randint(-40, -1)
        return MB(f"{Z(x)}-{Z(y)}"), M(f"{Z(x)}+{num(-y)}={num(x - y)}")
    x, y = r.randint(-30, 30), r.randint(-30, 30)
    if x == 0 or y == 0 or min(x, y) > 0:
        return None
    return f"¿Cuál es la diferencia entre ${num(x)}$ y ${num(y)}$? Calcula ${Z(x)}-{Z(y)}$.", M(num(x - y))


def g_ent_variacion(d, r):
    ctx = r.choice(["temp", "alt", "saldo"])
    if ctx == "temp":
        if d == "B":
            x, y = r.randint(1, 15), r.randint(1, 25)
        elif d == "M":
            x, y = r.randint(-12, -1), r.randint(1, 20)
            if r.random() < 0.5:
                x, y = y, x
        else:
            x, y = r.randint(-25, -1), r.randint(-25, -1)
        if x == y:
            return None
        return (f"La temperatura pasó de ${num(x)}\\,^\\circ$C a ${num(y)}\\,^\\circ$C. ¿Cuál fue la variación?",
                M(f"{Z(y)}-{Z(x)}={'+' if y > x else ''}{num(y - x)}\\,^\\circ\\text{{C}}"))
    if ctx == "alt":
        h = r.randint(5, 69) * 100 if d != "B" else r.randint(10, 99) * 10
        p = r.randint(2, 80) * 100 if d != "B" else r.randint(5, 90)
        if d == "B":
            return (f"Un ave vuela a ${num(h)}$ m de altura y un pez nada a ${num(p)}$ m bajo el nivel del mar. "
                    "¿Qué distancia vertical los separa?", M(f"{num(h)}-{Z(-p)}={num(h + p)}") + " m")
        return (f"Una cumbre está a ${num(h)}$ m sobre el nivel del mar y una fosa marina a ${num(-p)}$ m. "
                "¿Cuál es la diferencia de altura?", M(f"{num(h)}-{Z(-p)}={num(h + p)}") + " m")
    x = r.randint(-90, 90) * 1000
    y = r.randint(-90, 90) * 1000
    if x == y or (d == "B" and (x < 0 or y < 0)):
        return None
    return (f"El saldo de una cuenta pasó de ${num(x)}$ pesos a ${num(y)}$ pesos. ¿Cuál fue la variación?",
            M(f"{num(y)}-{Z(x)}={'+' if y > x else ''}{num(y - x)}") + " pesos")


def g_ent_varios(d, r):
    n = {"B": 4, "M": 5, "A": 6}[d]
    t = []
    for i in range(n):
        v = r.randint(1, 25 if d != "A" else 60)
        op = r.choice(["+", "-"]) if i else ""
        neg = d != "B" and r.random() < 0.35
        t.append((op, -v if neg else v))
    tex = "".join(f"{op}{Z(v) if (op and v < 0) else num(v)}" for op, v in t)
    val = sum((v if op != "-" else -v) for op, v in t)
    return MB(tex), M(num(val))


def g_ent_parentesis(d, r):
    x, y, z, w = (r.choice([1, -1]) * r.randint(1, 20) for _ in range(4))
    if d == "B":
        e = a(x) - P(a(y) - a(z))
    elif d == "M":
        e = a(-abs(x)) - C(P(a(y)) + P(a(z))) - abs(w)
        tex = f"-\\left[{Z(y)}+{Z(z)}\\right]-{abs(w)}"
        return MB(f"{num(-abs(x))}{tex}"), M(num(-abs(x) - (y + z) - abs(w)))
    else:
        e = a(x) - C(a(y) - P(a(z) - a(w)))
    return MB(e.l.replace("\\left(", "(").replace("\\right)", ")")), M(num(int(e.v)))


def g_ent_falta(d, r):
    x, y = r.randint(-30, 30), r.randint(-30, 30)
    if x == 0 or x == y:
        return None
    if d == "B":
        return MB(f"{Z(x)}+\\square={num(y)}"), M(num(y - x))
    if d == "M":
        return MB(f"\\square-{Z(x)}={num(y)}"), M(num(y + x))
    return MB(f"{Z(x)}-\\square={num(y)}"), M(num(x - y))


def g_ent_prob(d, r):
    k = r.randint(0, 3)
    if k == 0:
        t0, s1, b1 = r.randint(-12, 8), r.randint(3, 15), r.randint(3, 15)
        if d == "B":
            return (f"A las 7:00 la temperatura era ${num(t0)}\\,^\\circ$C y al mediodía había subido ${s1}\\,^\\circ$C. "
                    "¿Qué temperatura había al mediodía?", M(f"{Z(t0)}+{s1}={num(t0 + s1)}\\,^\\circ\\text{{C}}"))
        if d == "M":
            return (f"La temperatura era ${num(t0)}\\,^\\circ$C, subió ${s1}\\,^\\circ$C y luego bajó ${b1}\\,^\\circ$C. "
                    "¿Cuál es la temperatura final?", M(f"{Z(t0)}+{s1}-{b1}={num(t0 + s1 - b1)}\\,^\\circ\\text{{C}}"))
        t1 = t0 + s1
        return (f"En una ciudad la máxima fue ${num(t1)}\\,^\\circ$C y la mínima ${num(t0)}\\,^\\circ$C. "
                "¿Cuál fue la amplitud térmica (diferencia entre máxima y mínima)?",
                M(f"{num(t1)}-{Z(t0)}={s1}\\,^\\circ\\text{{C}}"))
    if k == 1:
        p = [r.choice([1, -1]) * r.randint(3, 25) for _ in range({"B": 2, "M": 4, "A": 5}[d])]
        if d == "A":
            meta = sum(p) + r.randint(5, 20)
            return ("En un juego, Tomás obtuvo " + ", ".join(M(("+" if x > 0 else "") + num(x)) for x in p)
                    + f" puntos. ¿Cuántos puntos le faltan para llegar a ${num(meta)}$?",
                    M(f"{num(meta)}-({num(sum(p))})={num(meta - sum(p))}") + " puntos")
        return ("En un juego, Tomás obtuvo " + ", ".join(M(("+" if x > 0 else "") + num(x)) for x in p)
                + " puntos en las rondas. ¿Cuál es su puntaje final?",
                M("".join((("+" if i and x > 0 else "") + num(x)) for i, x in enumerate(p)) + f"={num(sum(p))}") + " puntos")
    if k == 2:
        piso = r.randint(-3, 8)
        mov = [r.choice([1, -1]) * r.randint(1, 6) for _ in range({"B": 2, "M": 3, "A": 4}[d])]
        txt = ", ".join(("sube" if m > 0 else "baja") + f" ${abs(m)}$" for m in mov)
        fin = piso + sum(mov)
        lug = lambda v: f"el piso ${v}$" if v > 0 else ("la calle (piso $0$)" if v == 0 else f"el subterráneo ${-v}$")
        return (f"Un ascensor está en {lug(piso)} (los subterráneos son negativos). Luego {txt} pisos. ¿Dónde queda?",
                M(f"{num(piso)}" + "".join(("+" if m > 0 else "-") + str(abs(m)) for m in mov) + f"={num(fin)}")
                + f": {lug(fin)}.")
    na, mu = r.randint(100, 600), r.randint(20, 90)
    if d == "B":
        if na <= mu:
            return None
        return (f"Un personaje nació el año ${na}$ a.\\,C. y murió a los ${mu}$ años. ¿En qué año murió?",
                M(f"-{na}+{mu}={num(-na + mu)}") + f": el año ${na - mu}$ a.\\,C.")
    nb = r.randint(1, na - 1) if d == "M" else r.randint(1, 80)
    if d == "M":
        return (f"Un filósofo nació el año ${na}$ a.\\,C. y murió el año ${nb}$ a.\\,C. ¿Cuántos años vivió?",
                M(f"-{nb}-(-{na})={na - nb}") + " años")
    return (f"Un imperio se fundó el año ${na}$ a.\\,C. y cayó el año ${nb}$ d.\\,C. ¿Cuántos años duró? (No hubo año $0$.)",
            M(f"{nb}-(-{na})-1={na + nb - 1}") + " años")


IE = "Representa la situación con números enteros y responde lo que se pide."


def ent7():
    return [
        S("01", "Los enteros en contexto", "representacion", IE, g_ent_ctx, 1, 1),
        S("02", "Enteros en la recta numérica", "practica", "Responde usando la recta numérica.", g_ent_recta),
        S("03", "Valor absoluto", "practica", "Calcula o responde usando el valor absoluto.", g_ent_abs),
        S("04", "Distancia entre enteros", "practica", "Calcula la distancia o encuentra los enteros que se piden. "
          "Puedes apoyarte en una recta numérica.", g_ent_dist, 1, 1),
        S("05", "Adición de enteros", "practica", "Calcula el resultado de la adición de números enteros.", g_ent_suma, 3, 3),
        S("06", "Adición en la recta", "representacion", "Calcula la adición en la recta numérica: indica desde dónde "
          "partes y hacia dónde avanzas.", g_ent_recta_suma, 1, 1),
        S("07", "Propiedades de la adición", "practica", "Calcula como se indica y escribe qué propiedad de la adición "
          "se verifica.", g_ent_prop, 1, 1),
        S("08", "Sustracción de enteros", "practica", "Calcula el resultado de la sustracción de números enteros.",
          g_ent_resta, 3, 3),
        S("09", "La sustracción como variación", "problema_rutinario", "Calcula la variación o la diferencia con una "
          "sustracción de números enteros y escribe la respuesta con su unidad.", g_ent_variacion, 1, 1),
        S("10", "Varios términos", "practica", "Calcula agrupando los términos positivos y los negativos.", g_ent_varios, 2, 3),
        S("11", "Paréntesis", "practica", "Calcula el resultado de la expresión paso a paso, resolviendo primero los "
          "paréntesis.", g_ent_parentesis, 2, 3),
        S("12", "Término desconocido", "numero_que_falta", "Encuentra el número entero que falta para que la igualdad "
          "sea correcta.", g_ent_falta, 3, 3),
        S("13", "Problemas con enteros", "problema_rutinario", "Escribe la operación con números enteros que resuelve "
          "el problema, calcula y responde con una oración completa.", g_ent_prob, 1, 1),
    ]


# ============================================================================ 7° DIVISIBILIDAD
def g_div_mult(d, r):
    if d == "B":
        n = r.choice([12, 15, 16, 18, 20, 24, 28, 30, 32, 36, 40, 42, 45, 48])
        return f"Escribe todos los divisores de ${n}$.", M(lista(divisores(n)))
    if d == "M":
        k = r.randint(3, 13)
        lo = r.randint(2, 9) * 10
        hi = lo + r.choice([30, 40, 50])
        m = [x for x in range(lo, hi + 1) if x % k == 0]
        if len(m) < 2:
            return None
        return f"Escribe los múltiplos de ${k}$ comprendidos entre ${lo}$ y ${hi}$.", M(lista(m))
    n = r.choice([24, 30, 36, 48, 60, 72, 84, 90, 96, 100, 120])
    return f"¿Cuántos divisores tiene ${n}$? Escríbelos.", M(num(len(divisores(n)))) + ": " + M(lista(divisores(n)))


def g_div_par(d, r):
    P_ = lambda v: "par" if v % 2 == 0 else "impar"
    if d == "B":
        x, y = r.randint(100, 999), r.randint(100, 999)
        op = r.choice(["+", "\\cdot "])
        v = x + y if op == "+" else x * y
        return f"Sin calcular, indica si ${x}{op}{y}$ es par o impar.", f"{P_(v).capitalize()}: {P_(x)} ${op.strip()}$ {P_(y)}."
    if d == "M":
        x, y, z = r.randint(11, 99), r.randint(11, 99), r.randint(11, 99)
        v = x * y + z
        return (f"Sin calcular, indica si ${x}\\cdot {y}+{z}$ es par o impar.",
                f"{P_(v).capitalize()}: ${x}\\cdot {y}$ es {P_(x * y)} y al sumar ${z}$ ({P_(z)}) queda {P_(v)}.")
    k, m = r.randint(2, 9), r.randint(1, 9)
    tipo = r.choice(["par", "impar"])
    n0 = 2 if tipo == "par" else 1
    v = k * n0 + m
    return (f"Si $n$ es un número {tipo}, ¿${k}n+{m}$ es par o impar? Justifica.",
            f"{P_(v).capitalize()}: ${k}n$ es {P_(k * n0)} y ${m}$ es {P_(m)}.")


def _crit(n, p):
    s = sum(int(c) for c in str(n))
    if p == 2:
        return n % 2 == 0, f"termina en ${n % 10}$"
    if p == 5:
        return n % 5 == 0, f"termina en ${n % 10}$"
    if p == 10:
        return n % 10 == 0, f"termina en ${n % 10}$"
    if p in (3, 9):
        return n % p == 0, f"la suma de sus cifras es ${s}$"
    if p == 4:
        return n % 4 == 0, f"${n % 100:02d}$ {'es' if n % 4 == 0 else 'no es'} múltiplo de $4$"
    if p == 8:
        return n % 8 == 0, f"${n % 1000:03d}$ {'es' if n % 8 == 0 else 'no es'} múltiplo de $8$"
    if p == 6:
        return n % 6 == 0, f"{'es' if n % 2 == 0 else 'no es'} par y la suma de sus cifras es ${s}$"


def g_div_crit(d, r, ps=(2, 3, 5, 9, 10)):
    if d == "B":
        n, p = r.randint(100, 9999), r.choice(ps)
        si, why = _crit(n, p)
        return f"¿Es ${num(n)}$ divisible por ${p}$? Justifica con el criterio.", ("Sí" if si else "No") + f": {why}."
    if d == "M":
        n = r.randint(1000, 99999)
        if r.random() < 0.5:
            n = n - n % r.choice(ps)
        res = [p for p in ps if n % p == 0]
        return (f"¿Por cuáles de los números " + ", ".join(f"${p}$" for p in ps) + f" es divisible ${num(n)}$?",
                ("Por " + ", ".join(f"${p}$" for p in res) if res else "Por ninguno") + ".")
    p = r.choice([p for p in ps if p in (3, 9, 4, 6, 8)])
    pos = r.choice([0, 1, 2]) if p in (3, 9, 6) else r.choice([1, 2])
    base = [r.randint(1, 9)] + [r.randint(0, 9) for _ in range(3)]
    sols = []
    for dig in range(10):
        b = base[:]
        b[len(b) - 1 - pos] = dig
        if int("".join(map(str, b))) % p == 0:
            sols.append(dig)
    if not sols or len(sols) == 10:
        return None
    b = [str(x) for x in base]
    b[len(b) - 1 - pos] = "\\square"
    return (f"¿Qué dígitos pueden ir en el recuadro para que ${''.join(b)}$ sea divisible por ${p}$?",
            M(lista(sols)))


def g_div_crit2(d, r):
    return g_div_crit(d, r, ps=(4, 6, 8))


def g_div_primo(d, r):
    if d == "B":
        n = r.randint(11, 99)
        if es_primo(n):
            return f"¿Es ${n}$ primo o compuesto? Justifica.", f"Primo: sus únicos divisores son $1$ y ${n}$."
        p = min(x for x in range(2, n) if n % x == 0)
        return f"¿Es ${n}$ primo o compuesto? Justifica.", f"Compuesto: ${n}={p}\\cdot {n // p}$."
    lo, hi = (24, 200) if d == "M" else (200, 2000)
    n = r.randint(lo, hi)
    if es_primo(n) or len(set(_fs(n))) < (1 if d == "M" else 2):
        return None
    return f"Descompón ${num(n)}$ en factores primos y escríbelo como producto de potencias.", M(f"{num(n)}={fact_tex(n)}")


def _fs(n):
    from nam_util import factores
    return factores(n)


PRIMOS = [p for p in range(2, 200) if es_primo(p)]


def g_div_criba(d, r):
    if d == "B":
        lo = r.randint(1, 8) * 10
        hi = lo + 20
        return (f"Usa la criba de Eratóstenes para escribir los números primos entre ${lo}$ y ${hi}$.",
                M(lista([p for p in PRIMOS if lo < p < hi])))
    if d == "M":
        lo = r.randint(0, 7) * 10
        hi = lo + r.choice([30, 40])
        c = [p for p in PRIMOS if lo < p < hi]
        return f"¿Cuántos números primos hay entre ${lo}$ y ${hi}$? Escríbelos.", M(num(len(c))) + ": " + M(lista(c))
    n = r.choice([50, 60, 80, 100, 120, 150, 170, 200])
    ps = [p for p in PRIMOS if p * p <= n]
    return (f"Para encontrar con la criba todos los primos hasta ${n}$, ¿los múltiplos de qué primos basta tachar? Explica.",
            f"Los de {', '.join(f'${p}$' for p in ps)}: el siguiente primo, ${PRIMOS[len(ps)]}$, cumple "
            f"${PRIMOS[len(ps)]}^2={PRIMOS[len(ps)] ** 2}>{n}$.")


def g_div_comunes(d, r):
    if d == "B":
        x, y = r.sample([12, 16, 18, 20, 24, 30, 36, 40, 42, 45, 48], 2)
        c = [k for k in divisores(x) if y % k == 0]
        return f"Escribe los divisores comunes de ${x}$ y ${y}$. ¿Cuál es el mayor?", M(lista(c)) + f"; el mayor es ${c[-1]}$."
    if d == "M":
        x, y = r.sample([4, 6, 8, 9, 10, 12, 15], 2)
        m = mcm(x, y)
        return (f"Escribe los tres primeros múltiplos comunes de ${x}$ y ${y}$. ¿Cuál es el menor?",
                M(lista([m, 2 * m, 3 * m])) + f"; el menor es ${m}$.")
    x, y, z = r.sample([12, 18, 24, 30, 36, 42, 48, 54, 60], 3)
    c = [k for k in divisores(x) if y % k == 0 and z % k == 0]
    return f"Escribe los divisores comunes de ${x}$, ${y}$ y ${z}$.", M(lista(c))


def g_div_tabla(d, r):
    pool = {"B": [4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20], "M": [12, 15, 18, 20, 24, 28, 30, 36, 40, 45],
            "A": [6, 8, 10, 12, 14, 15, 18, 20, 24, 30]}[d]
    v = sorted(r.sample(pool, 3 if d == "A" else 2))
    return ("Calcula el MCD y el m.c.m. de " + ",\\ ".join(f"${x}$" for x in v) + " usando una tabla.",
            f"MCD $={mcd(*v)}$, \\ m.c.m. $={num(mcm(*v))}$")


def g_div_desc(d, r):
    pool = {"B": [12, 18, 20, 24, 28, 30, 36, 40], "M": [48, 54, 60, 72, 84, 90, 96, 100, 108, 120, 126, 150],
            "A": [36, 48, 60, 72, 84, 90, 120]}[d]
    v = sorted(r.sample(pool, 3 if d == "A" else 2))
    return ("Descompón en factores primos y calcula el MCD y el m.c.m. de " + ", ".join(f"${x}$" for x in v[:-1])
            + f" y ${v[-1]}$.",
            "; ".join(f"${x}={fact_tex(x)}$" for x in v) + f". MCD $={mcd(*v)}$; m.c.m. $={num(mcm(*v))}$.")


def g_div_coprimos(d, r):
    if d == "B":
        x, y = r.sample(range(4, 30), 2)
        g = mcd(x, y)
        return (f"¿Son ${x}$ y ${y}$ primos entre sí? Justifica.",
                "Sí: su MCD es $1$." if g == 1 else f"No: ambos son divisibles por ${g}$.")
    if d == "M":
        while True:
            x, y = r.sample(range(4, 40), 2)
            if mcd(x, y) == 1 and not (es_primo(x) and es_primo(y)):
                break
        return (f"${x}$ y ${y}$ son primos entre sí. Calcula su m.c.m. sin descomponer.", M(f"{x}\\cdot {y}={num(x * y)}"))
    n = r.choice([12, 14, 15, 18, 20, 21, 24])
    c = [k for k in range(1, 21) if mcd(k, n) == 1]
    return f"Escribe todos los números del $1$ al $20$ que son primos entre sí con ${n}$.", M(lista(c))


MCD_TXT = [
    ("Se quieren repartir ${a}$ {o1} y ${b}$ {o2} en bolsas iguales, con la mayor cantidad posible de bolsas y sin "
     "que sobre nada. ¿Cuántas bolsas se arman?", "MCD", "bolsas"),
    ("Dos cuerdas de ${a}$ cm y ${b}$ cm se cortan en trozos iguales, lo más largos posible, sin que sobre. "
     "¿Cuánto mide cada trozo?", "MCD", "cm"),
    ("Un piso rectangular de ${a}$ cm por ${b}$ cm se cubre con baldosas cuadradas iguales, lo más grandes posible. "
     "¿Cuánto mide el lado de cada baldosa?", "MCD", "cm"),
]
MCM_TXT = [
    ("Dos luces parpadean cada ${a}$ y cada ${b}$ segundos. Si parpadean juntas ahora, ¿en cuántos segundos vuelven "
     "a coincidir?", "m.c.m.", "s"),
    ("Dos buses salen del terminal cada ${a}$ y cada ${b}$ minutos. Si salen juntos ahora, ¿en cuántos minutos "
     "vuelven a salir juntos?", "m.c.m.", "min"),
    ("Ana va a la piscina cada ${a}$ días y Luis cada ${b}$ días. Hoy coincidieron. ¿En cuántos días vuelven a "
     "coincidir?", "m.c.m.", "días"),
]
OBJ = [("manzanas", "peras"), ("lápices", "gomas"), ("chocolates", "caramelos"), ("cuadernos", "reglas")]


def g_div_cual(d, r):
    tipo = r.choice(["MCD", "mcm"])
    if tipo == "MCD":
        g = r.choice([4, 6, 8, 9, 12] if d != "B" else [2, 3, 4, 5, 6])
        x, y = r.sample(range(2, 9), 2)
        if mcd(x, y) != 1:
            return None
        A, B = g * x, g * y
        t, _, u = r.choice(MCD_TXT)
        o1, o2 = r.choice(OBJ)
        enun = t.format(a=A, b=B, o1=o1, o2=o2)
        sol = f"Se reparte: MCD$({A},{B})={g}$" + (f": ${g}$ bolsas, cada una con ${x}$ {o1} y ${y}$ {o2}."
                                                   if u == "bolsas" else f": ${g}$ {u}.")
    else:
        A, B = r.sample([4, 6, 8, 9, 10, 12, 14, 15, 18, 20] if d != "B" else [2, 3, 4, 5, 6, 8], 2)
        t, _, u = r.choice(MCM_TXT)
        enun = t.format(a=A, b=B)
        sol = f"Se repite: m.c.m.$({A},{B})={mcm(A, B)}$ {u}."
    if d == "A":
        enun = enun.replace("¿", "Decide si usas el MCD o el m.c.m. y explica por qué. ¿", 1)
    return enun, sol


def g_div_prob(d, r):
    if d == "B":
        n = r.choice([12, 18, 20, 24, 30, 36])
        return (f"¿De cuántas maneras se pueden ordenar ${n}$ sillas en filas con la misma cantidad de sillas, sin que "
                "sobre ninguna?", f"De ${len(divisores(n))}$ maneras (los divisores de ${n}$): " + M(lista(divisores(n))) + ".")
    if d == "M":
        a_, b_, c_ = r.sample([2, 3, 4, 5, 6], 3)
        m = mcm(a_, b_, c_)
        k = r.randint(1, 3)
        return (f"Un grupo de alumnos se puede ordenar en filas de ${a_}$, de ${b_}$ o de ${c_}$ sin que sobre nadie. "
                f"Si son menos de ${m * (k + 1)}$ y más de ${m * k - 1}$, ¿cuántos son?",
                f"Es múltiplo común de ${a_}$, ${b_}$ y ${c_}$: m.c.m. $={m}$; son ${m * k}$.")
    a_, b_ = r.sample([3, 4, 5, 6], 2)
    m = mcm(a_, b_)
    return (f"Al ordenar unas fichas en grupos de ${a_}$ o de ${b_}$ siempre sobra $1$. ¿Cuál es la menor cantidad de "
            "fichas mayor que $1$ que puede haber?", f"m.c.m.$({a_},{b_})={m}$ y sobra $1$: ${m + 1}$ fichas.")


def div7():
    return [
        S("01", "Múltiplos y divisores", "practica", "Escribe los números que se piden, separados por comas.", g_div_mult, 1, 1),
        S("02", "Pares e impares", "practica", "Indica si el resultado es par o impar, sin calcular, y justifica.",
          g_div_par, 1, 1),
        S("03", "Criterios de divisibilidad", "practica", "Responde usando los criterios de divisibilidad por 2, 3, 5, "
          "9 y 10.", g_div_crit, 1, 1),
        S("04", "Criterios por 4, 6 y 8", "practica", "Responde usando los criterios de divisibilidad por 4, 6 y 8.",
          g_div_crit2, 1, 1),
        S("05", "Primos y factorización", "practica", "Clasifica el número o descomponlo en factores primos, según "
          "se pida.", g_div_primo, 1, 1),
        S("06", "Criba de Eratóstenes", "practica", "Responde usando la criba de Eratóstenes.", g_div_criba, 1, 1),
        S("07", "Divisores y múltiplos comunes", "practica", "Escribe los divisores o múltiplos comunes que se piden.",
          g_div_comunes, 1, 1),
        S("08", "MCD y m.c.m. con tabla", "practica", "Calcula el MCD y el m.c.m. de los números usando una tabla de "
          "divisiones por números primos.", g_div_tabla, 2, 2),
        S("09", "MCD y m.c.m. con factores primos", "practica", "Descompón cada número en factores primos y calcula "
          "el MCD y el m.c.m.", g_div_desc, 1, 1),
        S("10", "Primos entre sí", "practica", "Responde la pregunta y justifica tu respuesta.", g_div_coprimos, 1, 1),
        S("11", "¿MCD o m.c.m.?", "problema_rutinario", "Decide si el problema se resuelve con el MCD o con el m.c.m., "
          "calcúlalo y responde con una oración completa.", g_div_cual, 1, 1),
        S("12", "Problemas de divisibilidad", "problema_no_rutinario", "Lee el problema, resuelve y responde con una "
          "oración completa.", g_div_prob, 1, 1),
    ]


# ============================================================================ 7° FRACCIONES Y DECIMALES
def _fq(r, dmax=12, nmax=None):
    den = r.randint(2, dmax)
    nu = r.randint(1, nmax or den - 1)
    return Q(nu, den)


def g_fr_repr(d, r):
    if d == "B":
        n, k = r.choice([12, 16, 18, 20, 24, 30]), None
        k = r.randint(1, n - 1)
        return (f"De ${n}$ estudiantes, ${k}$ llegaron en bus. ¿Qué fracción del curso llegó en bus?",
                M(fr(Q(k, n))))
    if d == "M":
        u, tot = r.choice([("minutos", 60, "una hora"), ("horas", 24, "un día"), ("meses", 12, "un año"),
                           ("centímetros", 100, "un metro")])[0:2], None
        u, tot, de = r.choice([("minutos", 60, "una hora"), ("horas", 24, "un día"), ("meses", 12, "un año"),
                               ("centímetros", 100, "un metro"), ("gramos", 1000, "un kilogramo")])
        k = r.choice([x for x in range(1, tot) if mcd(x, tot) > 1])
        return f"¿Qué fracción de {de} son ${num(k)}$ {u}? Escríbela como fracción irreductible.", M(fr(Q(k, tot)))
    n = r.choice([24, 30, 32, 36, 40])
    m = r.randint(5, n - 5)
    return (f"En un curso de ${n}$ estudiantes hay ${m}$ mujeres. ¿Qué fracción del curso son hombres? Escríbela como "
            "fracción irreductible.", M(f"\\dfrac{{{n - m}}}{{{n}}}={fr(Q(n - m, n))}"))


def g_fr_ampl(d, r):
    q = _fq(r, 9)
    if q.denominator == 1:
        return None
    if d == "B":
        k = r.randint(2, 6)
        return f"Amplifica ${fr(q)}$ por ${k}$.", M(f"\\dfrac{{{q.numerator * k}}}{{{q.denominator * k}}}")
    if d == "M":
        k = r.randint(3, 9)
        return MB(f"{fr(q)}=\\dfrac{{\\square}}{{{q.denominator * k}}}"), M(num(q.numerator * k))
    k1, k2 = r.sample(range(2, 8), 2)
    return (MB(f"{fr(q)}=\\dfrac{{{q.numerator * k1}}}{{\\square}}=\\dfrac{{\\square}}{{{q.denominator * k2}}}"),
            M(f"{q.denominator * k1}") + " y " + M(f"{q.numerator * k2}"))


def g_fr_simpl(d, r):
    q = _fq(r, 15)
    if q.denominator == 1:
        return None
    k = {"B": r.randint(2, 5), "M": r.randint(6, 12), "A": r.choice([14, 15, 16, 18, 21, 24, 25])}[d]
    nu, de = q.numerator * k, q.denominator * k
    if d == "A":
        return (f"Simplifica al máximo $\\dfrac{{{nu}}}{{{de}}}$ usando el MCD del numerador y el denominador.",
                f"MCD $={k}$: " + M(fr(q)))
    return f"Simplifica al máximo $\\dfrac{{{nu}}}{{{de}}}$.", M(fr(q))


def g_fr_comp(d, r):
    if d == "B":
        den = r.randint(3, 12)
        x, y = r.sample(range(1, 2 * den), 2)
        p, q = Q(x, den), Q(y, den)
        if p.denominator != den or q.denominator != den:
            return None
    elif d == "M":
        p, q = _fq(r, 9), _fq(r, 9)
    else:
        n = r.randint(5, 20)
        p, q = Q(n - 1, n), Q(n, n + 1)
    if p == q:
        return None
    s = "<" if p < q else ">"
    return (MB(f"{fr(p)}\\;\\square\\;{fr(q)}") if d != "A" else
            MB(f"{fr(p)}\\;\\square\\;{fr(q)}"), M(f"{fr(p)}{s}{fr(q)}"))


def g_fr_mixto(d, r):
    den = r.randint(2, 9)
    e = r.randint(1, 9)
    n = r.randint(1, den - 1)
    q = e + Q(n, den)
    if q.denominator != den:
        return None
    if d == "B":
        return MB(f"\\dfrac{{{q.numerator}}}{{{den}}}"), M(mixto(q))
    if d == "M":
        return MB(mixto(q)), M(f"\\dfrac{{{q.numerator}}}{{{den}}}")
    return (f"¿Entre qué números naturales consecutivos está $\\dfrac{{{q.numerator}}}{{{den}}}$? Escríbelo como número "
            "mixto.", f"Entre ${e}$ y ${e + 1}$: " + M(mixto(q)))


def g_fr_recta(d, r):
    den = r.choice([2, 3, 4, 5, 6, 8])
    if d == "B":
        ns = sorted(r.sample(range(1, den + 1), 3))
        v = [Q(n, den) for n in ns]
        txt = ",\\ ".join(f"\\dfrac{{{n}}}{{{den}}}" for n in ns)
        return (f"Ubica en una misma recta numérica: ${txt}$.",
                f"Cada unidad en ${den}$ partes iguales: marcas " + ", ".join(f"${n}$" for n in ns) + " desde $0$.")
    if d == "M":
        ns = sorted(r.sample([n for n in range(1, 2 * den) if n % den], 3))
        if all(n < den for n in ns):
            return None
        txt = ",\\ ".join(mixto(Q(n, den)) if n > den and Q(n, den).denominator == den else f"\\dfrac{{{n}}}{{{den}}}"
                          for n in ns)
        return (f"Ubica en una misma recta numérica: ${txt}$.",
                f"Cada unidad en ${den}$ partes: marcas " + ", ".join(f"${n}$" for n in ns) + " desde $0$.")
    p, q = _fq(r, 8), _fq(r, 8)
    if p == q:
        return None
    m = (p + q) / 2
    return (f"¿Qué fracción está justo a mitad de camino entre ${fr(p)}$ y ${fr(q)}$ en la recta numérica?",
            M(f"\\dfrac{{1}}{{2}}\\left({fr(p)}+{fr(q)}\\right)={fr(m)}"))


def g_fr_decimal(d, r):
    q = Q(r.randint(1, 99), r.choice([2, 4, 5, 8, 10, 20, 25, 50]))
    if q.denominator == 1:
        return None
    if d == "B":
        return f"Escribe como decimal: ${fr(q)}$", M(DQ(q))
    if d == "M":
        return f"Escribe como fracción irreductible: ${DQ(q)}$", M(fr(q))
    v = [q, Q(r.randint(1, 99), r.choice([4, 5, 8, 20, 25]))]
    v.append(v[0] + Q(r.choice([1, -1]), 100))
    if len(set(v)) < 3 or v[2] <= 0 or v[1].denominator == 1 or v[2].denominator == 1:
        return None
    txt = [f"${fr(v[0])}$", f"${DQ(v[1])}$", f"${DQ(v[2])}$"]
    orden = sorted(range(3), key=lambda i: v[i])
    tex = [fr(v[0]), DQ(v[1]), DQ(v[2])]
    return ("Ordena de menor a mayor: " + ",\\ ".join(txt) + ".", M("<".join(tex[i] for i in orden)))


def g_fr_comb_b(d, r):
    p, q, s = _fq(r, 6), _fq(r, 6), _fq(r, 6)
    if d == "B":
        e = a(p) + a(q) * a(s)
    elif d == "M":
        e = a(p) * a(q) + a(s) / a(q)
    else:
        e = P(a(p) + a(q)) * a(s) - a(q) / a(2)
    if e.v < 0:
        return None
    return MB(e.l), M(fr(e.v))


def g_fr_mult3(d, r):
    v = [_fq(r, 9) for _ in range(3)]
    e = a(v[0]) * a(v[1]) * a(v[2])
    return MB(e.l), M(fr(e.v))


def g_dec_ops(d, r):
    x, y, z = (Q(r.randint(2, 40), 10) for _ in range(3))
    e = r.choice([a(x) * a(y) * a(z), a(x) * a(y) + a(z), P(a(x) + a(y)) * a(z)])
    tex = e.l
    for q in (x, y, z):
        tex = tex.replace(fr(q), DQ(q))
    return MB(tex), M(DQ(e.v))


def g_fr_prob(d, r):
    if d == "B":
        tot = r.choice([24, 30, 36, 40, 48, 60])
        q = r.choice([Q(1, 2), Q(1, 3), Q(2, 3), Q(1, 4), Q(3, 4), Q(1, 6), Q(5, 6)])
        if (tot * q).denominator != 1:
            return None
        return (f"Un curso tiene ${tot}$ estudiantes y ${fr(q)}$ de ellos practica deporte. ¿Cuántos practican deporte?",
                M(f"{fr(q)}\\cdot {tot}={num(int(tot * q))}") + " estudiantes")
    if d == "M":
        L = r.choice([2, 3, 4, 5])
        q = Q(r.randint(1, 3), 4)
        k = r.randint(2, 6)
        tot = L * k
        resto = tot - k * q * 2
        if resto <= 0:
            return None
        return (f"Una botella tiene ${tot}$ L de agua. Se llenan ${2 * k}$ vasos de ${fr(q)}$ L. ¿Cuántos litros quedan?",
                M(f"{tot}-{2 * k}\\cdot {fr(q)}={fr(Q(resto))}") + " L")
    tot = r.choice([120, 180, 240, 360])
    p, q = r.choice([Q(1, 3), Q(1, 4), Q(2, 5), Q(1, 6)]), r.choice([Q(1, 2), Q(1, 3), Q(3, 4)])
    g1 = tot * p
    g2 = (tot - g1) * q
    if g1.denominator != 1 or g2.denominator != 1:
        return None
    return (f"De ${num(tot)}$ páginas, Ana leyó ${fr(p)}$ el lunes y ${fr(q)}$ de lo que le quedaba el martes. "
            "¿Cuántas páginas le faltan?",
            f"Lunes ${num(int(g1))}$; martes ${fr(q)}\\cdot {num(int(tot - g1))}={num(int(g2))}$; faltan "
            + M(num(int(tot - g1 - g2))) + ".")


def frac7():
    return [
        S("01", "Representación de fracciones", "representacion", "Escribe la fracción que se pide como fracción "
          "irreductible.", g_fr_repr, 1, 1),
        S("02", "Amplificación", "practica", "Amplifica la fracción o encuentra los números que faltan para que las "
          "fracciones sean equivalentes.", g_fr_ampl, 2, 3),
        S("03", "Simplificación", "practica", "Simplifica la fracción hasta obtener una fracción irreductible.",
          g_fr_simpl, 2, 3),
        S("04", "Comparación de fracciones", "practica", "Completa con $<$, $>$ o $=$ para comparar las fracciones.",
          g_fr_comp, 3, 3),
        S("05", "Números mixtos", "practica", "Si la fracción es impropia, escríbela como número mixto; si es un número "
          "mixto, escríbelo como fracción impropia.", g_fr_mixto, 3, 3),
        S("06", "Fracciones en la recta", "representacion", "Ubica las fracciones o encuentra la que se pide en la recta "
          "numérica.", g_fr_recta, 1, 1),
        S("10", "Fracciones y decimales", "practica", "Escribe el número en la forma que se pide u ordénalos.",
          g_fr_decimal, 2, 2),
        S("08", "Producto de tres fracciones", "practica", "Calcula el producto y exprésalo como fracción irreductible.",
          g_fr_mult3, 2, 3, difs="A"),
        S("11", "Operaciones con decimales", "practica", "Calcula el resultado de la operación con números decimales.",
          g_dec_ops, 2, 3, difs="A"),
        S("12", "Operaciones combinadas", "practica", "Calcula el resultado respetando la prioridad de las operaciones "
          "y exprésalo como fracción irreductible.", g_fr_comb_b, 2, 3),
        S("13", "Problemas con fracciones", "problema_rutinario", "Plantea la operación, resuélvela y responde con una "
          "oración completa.", g_fr_prob, 1, 1),
    ]


# ============================================================================ 7° PORCENTAJES
def g_po_repr(d, r):
    if d == "B":
        k = r.randint(1, 99)
        return (f"En una cuadrícula de $10\\times10$ se pintaron ${k}$ cuadrados. ¿Qué porcentaje está pintado y qué "
                "porcentaje no?", M(f"{k}\\%") + " pintado y " + M(f"{100 - k}\\%") + " sin pintar.")
    if d == "M":
        n = r.choice([4, 5, 10, 20, 25])
        k = r.randint(1, n - 1)
        return (f"Una barra está dividida en ${n}$ partes iguales y se pintaron ${k}$. ¿Qué porcentaje está pintado?",
                M(f"\\dfrac{{{k}}}{{{n}}}={num(k * 100 // n) if k * 100 % n == 0 else DEC(k * 100 / n)}\\%"))
    n = r.choice([4, 5, 10, 20, 25, 50])
    p = r.choice([x for x in range(5, 100, 5) if (x * n) % 100 == 0])
    return (f"Una figura está dividida en ${n}$ partes iguales. ¿Cuántas partes hay que pintar para que quede pintado "
            f"el ${p}\\%$?", M(f"{p}\\%\\cdot {n}={p * n // 100}") + " partes")


def g_po_fdp(d, r):
    q = r.choice([Q(k, n) for n in (2, 4, 5, 8, 10, 20, 25) for k in range(1, n) if mcd(k, n) == 1])
    v = [q, q + Q(r.choice([-3, -1, 2, 4]), 100), q + Q(r.choice([-2, 1, 3]), 100)]
    if len(set(v)) < 3 or min(v) <= 0:
        return None
    tex = [fr(v[0]), DQ(v[1]), DEC(float(v[2] * 100), 2) + "\\%"]
    orden = sorted(range(3), key=lambda i: v[i])
    return ("Escribe todo en la misma forma y ordena de menor a mayor: " + ",\\ ".join(f"${t}$" for t in tex) + ".",
            M("<".join(tex[i] for i in orden)))


def g_po_ref(d, r):
    refs = [(50, "la mitad", 2), (25, "la cuarta parte", 4), (10, "la décima parte", 10), (20, "la quinta parte", 5),
            (1, "la centésima parte", 100)]
    p, txt, k = r.choice(refs)
    c = k * r.randint(2, 99) * (10 if d == "A" else 1)
    if d == "B":
        return f"Calcula mentalmente el ${p}\\%$ de ${num(c)}$.", M(num(c // k)) + f" ({txt})"
    if d == "M":
        return (f"¿Qué fracción del total es el ${p}\\%$? Úsala para calcular el ${p}\\%$ de ${num(c)}$.",
                M(f"\\dfrac{{1}}{{{k}}}") + "; " + M(num(c // k)))
    return (f"Si el ${p}\\%$ de un número es ${num(c // k)}$, ¿cuál es el número?", M(f"{num(c // k)}\\cdot {k}={num(c)}"))


def g_po_mental(d, r):
    c = r.randint(2, 60) * 20
    if d == "B":
        p = r.choice([10, 50, 25])
        return f"El ${p}\\%$ de ${num(c)}$", M(num(c * p // 100))
    if d == "M":
        p = r.choice([5, 15, 30, 40, 60, 75])
        return f"El ${p}\\%$ de ${num(c)}$", M(num(c * p // 100))
    p = r.choice([35, 45, 55, 65, 85, 95])
    if (c * p) % 100:
        return None
    return (f"Calcula mentalmente el ${p}\\%$ de ${num(c)}$ y explica cómo lo descompusiste.",
            M(num(c * p // 100)) + f": por ejemplo ${p}\\%={p // 10 * 10}\\%+5\\%$.")


def g_po_cant(d, r):
    c = r.randint(2, 99) * 10
    p = {"B": r.choice([10, 20, 50]), "M": r.choice([15, 35, 45, 60, 80]), "A": r.choice([12, 18, 24, 36, 48])}[d]
    v = Q(c * p, 100)
    if v.denominator != 1:
        return None
    if d == "A":
        return (f"El ${p}\\%$ de los ${num(c)}$ asistentes a un concierto son menores de edad. ¿Cuántos son mayores de "
                "edad?", M(f"{num(c)}-{num(int(v))}={num(c - int(v))}"))
    return f"${p}\\%$ de ${num(c)}$", M(num(int(v)))


def g_po_prop(d, r):
    c = r.randint(2, 60) * (100 if d != "B" else 4)
    p = r.choice([3, 6, 12, 15, 24, 35, 45])
    if d == "B":
        return (f"Completa la tabla: \\ $100\\%\\to{num(c)}$, \\ $1\\%\\to\\square$, \\ ${p}\\%\\to\\square$",
                M(DEC(c / 100)) + "; \\ " + M(DEC(c * p / 100)))
    if d == "M":
        return (f"Si $100\\%$ corresponde a ${num(c)}$, ¿a cuánto corresponde el ${p}\\%$? Plantea la proporción.",
                M(f"\\dfrac{{{p}}}{{100}}=\\dfrac{{x}}{{{num(c)}}}\\Rightarrow x={DEC(c * p / 100)}"))
    x = c * p // 100
    if (c * p) % 100:
        return None
    return (f"Si ${num(x)}$ corresponde al ${p}\\%$, ¿a cuánto corresponde el $100\\%$? Plantea la proporción.",
            M(f"\\dfrac{{{p}}}{{100}}=\\dfrac{{{num(x)}}}{{x}}\\Rightarrow x={num(c)}"))


def g_po_quees(d, r):
    tot = r.choice([20, 25, 40, 50, 80, 200, 250, 400, 500])
    p = r.choice([x for x in range(5, 100, 5) if tot * x % 100 == 0])
    k = tot * p // 100
    if d == "B":
        return f"¿Qué porcentaje es ${num(k)}$ de ${num(tot)}$?", M(f"{p}\\%")
    if d == "M":
        return (f"En un curso de ${tot}$ estudiantes, ${k}$ usan lentes. ¿Qué porcentaje del curso usa lentes?",
                M(f"\\dfrac{{{k}}}{{{tot}}}\\cdot 100={p}\\%"))
    return (f"Un artículo de {PES(tot * 100).join(['$', '$'])} se vende con {PES(k * 100).join(['$', '$'])} de "
            "descuento. ¿Qué porcentaje de descuento es?", M(f"\\dfrac{{{num(k * 100)}}}{{{num(tot * 100)}}}\\cdot 100={p}\\%"))


def g_po_total(d, r):
    tot = r.randint(2, 80) * 10
    p = {"B": r.choice([10, 50]), "M": r.choice([20, 25, 40, 75]), "A": r.choice([15, 35, 45, 60])}[d]
    if tot * p % 100:
        return None
    k = tot * p // 100
    if d == "A":
        return (f"Se vendió el ${p}\\%$ de las entradas de un evento, que son ${num(k)}$. ¿Cuántas entradas había?",
                M(f"{num(k)}:{p}\\cdot 100={num(tot)}") + " entradas")
    return f"Si el ${p}\\%$ de un número es ${num(k)}$, ¿cuál es el número?", M(num(tot))


def g_po_extremos(d, r):
    c = r.randint(2, 50) * 20
    if d == "B":
        p = r.choice([100, 200, 300])
        return f"${p}\\%$ de ${num(c)}$", M(num(c * p // 100))
    if d == "M":
        p = r.choice([110, 120, 125, 150, 175, 250])
        if c * p % 100:
            return None
        return f"${p}\\%$ de ${num(c)}$", M(num(c * p // 100))
    p = r.choice(["0{,}5", "0{,}2", "0{,}1", "0{,}25"])
    pv = float(p.replace("{,}", "."))
    c = r.choice([1000, 2000, 4000, 10000, 20000])
    return f"${p}\\%$ de ${num(c)}$", M(DEC(c * pv / 100))


def g_po_compara(d, r):
    if d == "B":
        q = r.choice([Q(1, 2), Q(1, 4), Q(3, 4), Q(1, 5), Q(2, 5), Q(3, 5), Q(1, 10), Q(7, 10)])
        p = int(q * 100) + r.choice([-5, 5, 10, -10])
        return (f"¿Qué es mayor: ${fr(q)}$ o el ${p}\\%$?",
                f"${fr(q)}={int(q * 100)}\\%$: es mayor " + (f"${fr(q)}$." if q * 100 > p else f"el ${p}\\%$."))
    if d == "M":
        p1, c1, p2, c2 = r.choice([10, 20, 25, 50]), r.randint(2, 20) * 20, r.choice([10, 20, 25, 50]), r.randint(2, 20) * 20
        v1, v2 = c1 * p1 // 100, c2 * p2 // 100
        res = "son iguales" if v1 == v2 else ("es mayor el primero" if v1 > v2 else "es mayor el segundo")
        return (f"¿Qué es mayor: el ${p1}\\%$ de ${num(c1)}$ o el ${p2}\\%$ de ${num(c2)}$?",
                f"${num(v1)}$ y ${num(v2)}$: {res}.")
    n1, n2 = r.choice([20, 25, 40, 50]), r.choice([30, 32, 36, 45])
    k1, k2 = r.randint(5, n1 - 3), r.randint(5, n2 - 3)
    p1, p2 = Q(k1 * 100, n1), Q(k2 * 100, n2)
    if p1 == p2:
        return None
    return (f"En el curso A, ${k1}$ de ${n1}$ estudiantes aprobaron; en el curso B, ${k2}$ de ${n2}$. ¿Qué curso tiene "
            "mayor porcentaje de aprobación?", f"A: ${DEC(float(p1), 1)}\\%$; B: ${DEC(float(p2), 1)}\\%$. Mayor en "
            + ("A." if p1 > p2 else "B."))


def g_po_grafico(d, r):
    p = r.choice([5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 60, 75])
    if d == "B":
        return (f"¿Cuántos grados mide el sector de un gráfico circular que representa el ${p}\\%$?",
                M(f"{p}\\%\\cdot 360^\\circ={DEC(p * 3.6, 1)}^\\circ"))
    if d == "M":
        g = r.choice([18, 36, 54, 72, 90, 108, 126, 144, 180, 216])
        return (f"Un sector de un gráfico circular mide ${g}^\\circ$. ¿Qué porcentaje representa?",
                M(f"\\dfrac{{{g}}}{{360}}\\cdot 100={DEC(g / 3.6, 1)}\\%"))
    n = r.choice([40, 50, 80, 120, 200, 400])
    k = n * p // 100
    if n * p % 100:
        return None
    return (f"En una encuesta a ${n}$ personas, ${k}$ prefieren el cine. ¿Qué porcentaje y cuántos grados les corresponden "
            "en un gráfico circular?", M(f"{p}\\%") + "; " + M(f"{DEC(p * 3.6, 1)}^\\circ"))


def g_po_desc(d, r):
    c = r.randint(5, 99) * 1000
    p = {"B": r.choice([10, 20, 50]), "M": r.choice([15, 25, 30, 40]), "A": r.choice([12, 18, 35, 45])}[d]
    tipo = r.choice(["descuento", "alza"])
    v = c * (100 - p) // 100 if tipo == "descuento" else c * (100 + p) // 100
    if c * p % 100:
        return None
    if d == "A":
        return (f"Un producto de ${PES(c)}$ tiene un {tipo} de ${p}\\%$. ¿Cuánto es el {tipo} y cuál es el precio final?",
                f"{tipo.capitalize()} ${PES(c * p // 100)}$; precio final ${PES(v)}$.")
    return f"Precio final de ${PES(c)}$ con ${p}\\%$ de {tipo}.", M(PES(v))


def g_po_prob(d, r):
    if d == "B":
        n = r.choice([20, 25, 30, 40, 50])
        p = r.choice([x for x in (10, 20, 30, 40, 50, 60) if n * x % 100 == 0])
        return (f"En un curso de ${n}$ estudiantes, el ${p}\\%$ llega en bicicleta. ¿Cuántos llegan en bicicleta?",
                M(num(n * p // 100)) + " estudiantes")
    if d == "M":
        s = r.randint(20, 80) * 1000
        p1, p2 = r.choice([10, 15, 20, 25]), r.choice([30, 35, 40, 45])
        if s * p1 % 100 or s * p2 % 100:
            return None
        return (f"De una mesada de ${PES(s)}$, Sofía ahorra el ${p1}\\%$ y gasta el ${p2}\\%$ en transporte. ¿Cuánto le "
                "queda para otros gastos?", M(PES(s * (100 - p1 - p2) // 100)))
    k = r.choice([5, 10, 15, 20, 25])
    p1 = r.choice([20, 30, 40, 50])
    p2 = p1 - r.choice([5, 10])
    if (p1 - p2) == 0:
        return None
    n = Q(k * 100, p1 - p2)
    if n.denominator != 1:
        return None
    return (f"El ${p1}\\%$ de un número es ${k}$ más que el ${p2}\\%$ del mismo número. ¿Cuál es el número?",
            M(f"{p1 - p2}\\%\\to{k}") + ", entonces el número es " + M(num(int(n))) + ".")


def porc7():
    return [
        S("01", "Representación de porcentajes", "representacion", "Responde lo que se pide sobre la figura descrita.",
          g_po_repr, 1, 1),
        S("02", "Porcentaje, fracción y decimal", "practica", "Escribe los números en la misma forma y ordénalos.",
          g_po_fdp, 1, 1, difs="A"),
        S("03", "Porcentajes de referencia", "calculo_mental", "Usa los porcentajes de referencia ($50\\%$, $25\\%$, "
          "$10\\%$, $20\\%$ y $1\\%$) para responder.", g_po_ref, 1, 1),
        S("04", "Cálculo mental", "calculo_mental", "Calcula mentalmente el porcentaje indicado de la cantidad.",
          g_po_mental, 2, 2),
        S("05", "Porcentaje de una cantidad", "practica", "Calcula el porcentaje indicado de la cantidad.", g_po_cant, 2, 2),
        S("06", "Porcentajes y proporciones", "practica", "Completa la tabla o plantea la proporción y calcula.",
          g_po_prop, 1, 1),
        S("07", "¿Qué porcentaje es?", "practica", "Calcula qué porcentaje representa la parte del total.", g_po_quees, 1, 1),
        S("08", "Cálculo del total", "practica", "Calcula el total a partir del porcentaje dado.", g_po_total, 1, 1),
        S("09", "Más de $100\\%$ y menos de $1\\%$", "practica", "Calcula el porcentaje indicado de la cantidad.",
          g_po_extremos, 3, 3),
        S("10", "Comparación de porcentajes", "practica", "Compara las cantidades y responde la pregunta, mostrando tus "
          "cálculos.", g_po_compara, 1, 1),
        S("11", "Gráficos circulares", "practica", "Calcula lo que se pide sobre el sector del gráfico circular.",
          g_po_grafico, 1, 1),
        S("12", "Aumentos y descuentos", "practica", "Calcula el precio final después del descuento o del alza.",
          g_po_desc, 1, 1),
        S("13", "Problemas con porcentajes", "problema_rutinario", "Resuelve el problema y responde con una oración "
          "completa.", g_po_prob, 1, 1),
    ]


# ============================================================================ 7° POTENCIAS DE BASE 10
def g_p10_terminos(d, r):
    n = r.randint(2, 9)
    if d == "B":
        return (f"En $10^{{{n}}}$, ¿cuál es la base, cuál el exponente y cuál el valor?",
                f"Base $10$, exponente ${n}$, valor ${num(10 ** n)}$.")
    if d == "M":
        return (f"Escribe como potencia de $10$: ${'\\cdot '.join(['10'] * n)}$", M(f"10^{{{n}}}"))
    return (f"Un compañero escribió $10^{{{n}}}={10 * n}$. Explica el error y escribe el valor correcto.",
            f"No se multiplica $10$ por ${n}$: $10^{{{n}}}={num(10 ** n)}$.")


def g_p10_pot(d, r):
    n = r.randint(1, 9)
    if d == "B":
        return MB(f"10^{{{n}}}"), M(num(10 ** n))
    if d == "M":
        return MB(f"{num(10 ** n)}=10^{{\\square}}"), M(str(n))
    k = r.randint(2, 9)
    return (f"¿Cuántos ceros tiene ${k}\\cdot10^{{{n}}}$ escrito en forma estándar y cuál es su valor?",
            f"${n}$ ceros: ${num(k * 10 ** n)}$.")


def g_p10_cero(d, r):
    n = r.randint(1, 6)
    if d == "B":
        return MB(f"10^0+10^{{{n}}}"), M(num(1 + 10 ** n))
    if d == "M":
        k = r.randint(2, 9)
        return MB(f"{k}\\cdot10^{{{n}}}+{k}\\cdot10^0"), M(num(k * 10 ** n + k))
    if r.random() < 0.7:
        k, m = r.randint(2, 9), r.randint(1, 9)
        return MB(f"{k}\\cdot10^{{\\square}}+{m}\\cdot10^0={num(k * 10 ** n + m)}"), M(str(n))
    return (f"Completa el patrón y explica por qué $10^0=1$: \\ $10^{{3}}={num(1000)}$, \\ $10^2=100$, \\ $10^1=10$, "
            "\\ $10^0=\\square$", "$1$: cada vez que el exponente baja en $1$, el valor se divide por $10$; $10:10=1$.")


def g_p10_pos(d, r):
    n = r.randint(10 ** 4, 10 ** 7 - 1) if d != "B" else r.randint(1000, 99999)
    s = str(n)
    k = r.randint(0, len(s) - 1)
    c = int(s[len(s) - 1 - k])
    if d == "A":
        if s.count(str(c)) != 1:
            return None
        return (f"En ${num(n)}$, ¿en qué posición (como potencia de $10$) está la cifra ${c}$ y cuánto vale?",
                M(f"{c}\\cdot10^{{{k}}}={num(c * 10 ** k)}"))
    return (f"En ${num(n)}$, ¿qué valor tiene la cifra ubicada en la posición $10^{{{k}}}$?", M(f"{c}\\cdot10^{{{k}}}={num(c * 10 ** k)}"))


def _desc(n):
    s = str(n)
    t = [f"{c}\\cdot10^{{{len(s) - 1 - i}}}" for i, c in enumerate(s) if c != "0"]
    return "+".join(t)


def g_p10_desc(d, r):
    n = {"B": r.randint(1000, 9999), "M": r.randint(10000, 999999), "A": r.randint(10 ** 5, 10 ** 7)}[d]
    if d == "A":
        s = list(str(n))
        for i in r.sample(range(1, len(s)), 2):
            s[i] = "0"
        n = int("".join(s))
    return f"Descompón ${num(n)}$ usando potencias de $10$.", M(_desc(n))


def g_p10_comp(d, r):
    n = {"B": r.randint(1000, 9999), "M": r.randint(10000, 999999), "A": r.randint(10 ** 5, 10 ** 7)}[d]
    s = list(str(n))
    if d != "B":
        for i in r.sample(range(1, len(s)), 2):
            s[i] = "0"
    n = int("".join(s))
    t = _desc(n).split("+")
    if d == "A":
        r.shuffle(t)
    return f"Compón: ${'+'.join(t)}$", M(num(n))


def g_p10_mul(d, r):
    k = {"B": r.randint(2, 99), "M": r.randint(100, 999), "A": None}[d]
    n = r.randint(1, 6)
    if d == "A":
        k = Q(r.randint(11, 999), 10 ** r.randint(1, 2))
        return MB(f"{DQ(k)}\\cdot10^{{{n}}}"), M(DQ(k * 10 ** n))
    return MB(f"{num(k)}\\cdot10^{{{n}}}"), M(num(k * 10 ** n))


def g_p10_div(d, r):
    n = r.randint(1, 5)
    if d == "B":
        k = r.randint(2, 99) * 10 ** n
        return MB(f"{num(k)}:10^{{{n}}}"), M(num(k // 10 ** n))
    k = r.randint(11, 9999)
    if d == "M":
        return MB(f"{num(k)}:10^{{{n}}}"), M(DQ(Q(k, 10 ** n)))
    q = Q(r.randint(11, 999), 10)
    return MB(f"{DQ(q)}:10^{{{n}}}"), M(DQ(q / 10 ** n))


def g_p10_ops(d, r):
    m, n = r.randint(2, 8), r.randint(1, 6)
    if d == "B":
        return f"¿Cuántas veces mayor es $10^{{{m + n}}}$ que $10^{{{m}}}$?", M(f"10^{{{n}}}={num(10 ** n)}") + " veces"
    if d == "M":
        return MB(f"10^{{{m}}}\\cdot10^{{\\square}}=10^{{{m + n}}}"), M(str(n))
    x, y = r.randint(2, 9), r.randint(1, 4)
    if x * y >= 10:
        return MB(f"({x}\\cdot10^{{{m}}})\\cdot({y}\\cdot10^{{{n}}})"), M(f"{x * y}\\cdot10^{{{m + n}}}={DQ(Q(x * y, 10))}\\cdot10^{{{m + n + 1}}}")
    return MB(f"({x}\\cdot10^{{{m}}})\\cdot({y}\\cdot10^{{{n}}})"), M(f"{x * y}\\cdot10^{{{m + n}}}")


def g_p10_nc(d, r):
    if d == "B":
        n = r.randint(11, 99) * 10 ** r.randint(2, 6)
        return f"Escribe en notación científica: ${num(n)}$", M(_nc(n))
    if d == "M":
        q = Q(r.randint(11, 99), 10)
        e = r.randint(3, 9)
        return f"Escribe en forma estándar: ${DQ(q)}\\cdot10^{{{e}}}$", M(num(int(q * 10 ** e)))
    a_, b_ = r.randint(11, 99), r.randint(11, 99)
    ea, eb = r.randint(4, 6), r.randint(3, 5)
    x, y = a_ * 10 ** (ea - 1), b_ * 10 ** (eb - 1)
    return (f"Una ciudad tiene ${_nc(x)}$ habitantes y otra ${_nc(y)}$. ¿Cuántos habitantes tienen entre las dos? "
            "Responde en notación científica.", M(f"{num(x)}+{num(y)}={num(x + y)}={_nc(x + y)}"))


def _nc(n):
    s = str(n).rstrip("0")
    e = len(str(n)) - 1
    m = s[0] + ("{,}" + s[1:] if len(s) > 1 else "")
    return f"{m}\\cdot10^{{{e}}}"


def g_p10_comp_nc(d, r):
    def rnd():
        return Q(r.randint(10, 99), 10), r.randint(3, 9)
    if d == "B":
        (x, e), (y, f) = rnd(), rnd()
        if e == f:
            return None
    elif d == "M":
        (x, e), (y, _) = rnd(), rnd()
        f = e
        if x == y:
            return None
    else:
        v = [rnd() for _ in range(4)]
        if len({q * 10 ** e for q, e in v}) < 4:
            return None
        txt = [f"{DQ(q)}\\cdot10^{{{e}}}" for q, e in v]
        orden = sorted(range(4), key=lambda i: v[i][0] * 10 ** v[i][1])
        return ("Ordena de menor a mayor: " + ",\\ ".join(f"${t}$" for t in txt) + ".", M("<".join(txt[i] for i in orden)))
    s = "<" if x * 10 ** e < y * 10 ** f else ">"
    return (MB(f"{DQ(x)}\\cdot10^{{{e}}}\\ \\square\\ {DQ(y)}\\cdot10^{{{f}}}"), M(s))


def g_p10_prob(d, r):
    datos = [("La distancia media de la Tierra al Sol", 149600000, "km"), ("La población aproximada de Chile", 19600000,
             "habitantes"), ("La velocidad de la luz", 300000, "km/s"), ("La distancia de la Tierra a la Luna", 384400, "km"),
             ("La población aproximada del mundo", 8100000000, "personas"), ("El radio de la Tierra", 6371, "km")]
    t, v, u = r.choice(datos)
    if d == "B":
        return f"{t} es ${num(v)}$ {u}. Escríbela en notación científica.", M(_nc(v)) + f" {u}"
    if d == "M":
        return f"{t} es ${num(v)}$ {u}. Descompón ese número usando potencias de $10$.", M(_desc(v))
    k = r.choice([10, 100, 1000])
    return (f"{t} es ${num(v)}$ {u}. Si se multiplica por ${num(k)}$, ¿cuál es el resultado en notación científica?",
            M(_nc(v * k)))


def pot7():
    return [
        S("01", "Términos de una potencia", "practica", "Responde lo que se pide sobre la potencia de base 10.",
          g_p10_terminos, 1, 1),
        S("02", "Potencias de base 10", "practica", "Calcula el valor o encuentra el exponente que falta.", g_p10_pot, 3, 3),
        S("03", "El exponente cero", "practica", "Calcula el resultado o completa el patrón.", g_p10_cero, 2, 2),
        S("04", "Valor posicional", "practica", "Responde usando el valor posicional y las potencias de 10.", g_p10_pos, 1, 1),
        S("05", "Descomposición", "practica", "Descompón el número usando potencias de 10.", g_p10_desc, 1, 1),
        S("06", "Composición", "practica", "Escribe el número que corresponde a la descomposición.", g_p10_comp, 1, 1),
        S("07", "Multiplicación por potencias de 10", "practica", "Calcula el resultado de la multiplicación por la "
          "potencia de 10.", g_p10_mul, 3, 3),
        S("08", "División por potencias de 10", "practica", "Calcula el resultado de la división por la potencia de 10.",
          g_p10_div, 3, 3),
        S("09", "Producto y cociente de potencias de 10", "practica", "Responde, completa o calcula usando las "
          "propiedades de las potencias de 10.", g_p10_ops, 1, 1),
        S("10", "Notación científica", "practica", "Escribe el número en la forma que se pide o resuelve en notación "
          "científica.", g_p10_nc, 1, 1),
        S("11", "Comparación en notación científica", "practica", "Compara u ordena los números escritos en notación "
          "científica.", g_p10_comp_nc, 2, 2),
        S("12", "Problemas con potencias de 10", "problema_rutinario", "Resuelve el problema usando potencias de 10 o "
          "notación científica y responde con una oración completa.", g_p10_prob, 1, 1),
    ]


SPECS = {"7B-NUM-ENT": ent7, "7B-NUM-DIV": div7, "7B-NUM-FRAC": frac7, "7B-NUM-PORC": porc7, "7B-NUM-POT": pot7}
