"""fcuad_tabla_oferta.py · Ejercicios nuevos de función cuadrática para el OA 3 (revisión del docente, 08-12-2026).

La revisión de la guía de 2° medio de álgebra encontró dos vacíos frente al OA 3:
- ningún ejercicio pedía construir una tabla de valores y graficar la parábola a mano;
- no aparecía la situación de oferta y demanda que menciona el OA.

Esta fábrica agrega, con la respuesta calculada por código (verificado: true) y la revisión del docente pendiente:
- 2M-ALG-FCUAD-01: tabla de valores y gráfico a mano, mirando hacia dónde abre la parábola (sin pedir el vértice,
  que se enseña en el tema 5);
- 2M-ALG-FCUAD-11: tabla, gráfico y análisis (vértice, cortes, eje de simetría) y problemas de oferta y demanda
  (precio de equilibrio, con una solución que se descarta por el contexto).

Es idempotente: al volver a correr rehace solo lo suyo (origen "fcuad_tabla_oferta") y conserva la revisión del
docente de lo que sale igual. No modifica ningún ejercicio existente.

Uso (desde la raíz):  python3 herramientas/fabricas/contenidos_nuevos/fcuad_tabla_oferta.py
Después: python3 herramientas/validar.py
"""
import json
import os
import random
import sys

RAIZ = os.path.abspath(__file__).split(os.sep + "herramientas" + os.sep)[0]
RUTA = os.path.join(RAIZ, "contenido", "algebra", "2M", "funcion_cuadratica", "ejercicios.json")
COD = "2M-ALG-FCUAD"
ORIGEN = "fcuad_tabla_oferta"


def num(v):
    return str(v) if v >= 0 else f"-{abs(v)}"


def poli(a, b, c, lhs="f(x)"):
    t = {1: "", -1: "-"}.get(a, str(a)) + "x^2"
    if b:
        t += ("+" if b > 0 else "-") + ("" if abs(b) == 1 else str(abs(b))) + "x"
    if c:
        t += ("+" if c > 0 else "-") + str(abs(c))
    return f"{lhs}={t}"


def par(x, y):
    return f"({num(x)},{num(y)})"


def tabla_grafico(r, analisis):
    """Tabla de valores y gráfico a mano. analisis: también vértice, cortes y eje (tema 11)."""
    out, vistos = [], set()
    while len(out) < 6:
        a = r.choice([1, -1]) if not analisis else r.choice([1, -1, 2, -2])
        h = r.randint(-2, 2)
        x1 = h - r.choice([1, 2]) if analisis else None
        if analisis:
            # dos cortes enteros simétricos respecto de h
            d = h - x1
            k = -a * d * d
        else:
            k = r.randint(-4, 4)
        b, c = -2 * a * h, a * h * h + k
        if abs(c) > 9 or (a, b, c) in vistos:
            continue
        vistos.add((a, b, c))
        xs = list(range(h - 2, h + 3))
        ys = [a * x * x + b * x + c for x in xs]
        if max(abs(y) for y in ys) > 12:
            continue
        f = poli(a, b, c)
        lista = ",\\ ".join(num(x) for x in xs)
        puntos = "$" + "$, $".join(par(x, y) for x, y in zip(xs, ys)) + "$"
        abre = "hacia arriba" if a > 0 else "hacia abajo"
        if not analisis:
            enun = (f"Construye una tabla de valores de ${f}$ con $x={lista}$. Ubica los puntos en el plano cartesiano, "
                    "únelos con una curva suave y responde: ¿la parábola abre hacia arriba o hacia abajo? ¿Por qué?")
            sol = f"Puntos: {puntos}. La parábola abre \\ro{{{abre}}}, porque $a={num(a)}$ es {'positivo' if a > 0 else 'negativo'}."
            dif = "B"
        else:
            x2 = 2 * h - x1
            enun = (f"Construye una tabla de valores de ${f}$ con $x={lista}$ y grafica la parábola en el plano "
                    "cartesiano. Con tu gráfico, indica el vértice, el eje de simetría y los puntos donde corta a los ejes.")
            sol = (f"Puntos: {puntos}. Vértice $\\ro{{{par(h, k)}}}$; eje de simetría $\\ro{{x={num(h)}}}$; corta al eje $X$ en "
                   f"$\\ro{{{par(min(x1, x2), 0)}}}$ y $\\ro{{{par(max(x1, x2), 0)}}}$ y al eje $Y$ en $\\ro{{{par(0, c)}}}$.")
            dif = "M" if abs(a) == 1 else "A"
        out.append({"sub": "11" if analisis else "01", "enun": enun, "sol": sol, "dif": dif})
    return out


CONTEXTOS = [("un juguete", "unidades"), ("una mochila", "unidades"), ("un helado artesanal", "cajas"),
             ("una entrada al cine", "entradas"), ("un kilo de frutillas", "kilos"), ("una polera estampada", "poleras")]


def oferta_demanda(r):
    """Precio de equilibrio: D(p) = K - p^2 y O(p) = m p + n con raíces enteras p1 > 0 y p2 < 0 (se descarta)."""
    out, vistos = [], set()
    while len(out) < 6:
        p1 = r.randint(2, 6)
        p2 = -r.randint(p1 + 1, p1 + 6)
        m = -(p1 + p2)          # pendiente de la oferta (positiva)
        n = r.randint(2, 12)
        K = n - p1 * p2         # p^2 + m p + (n - K) = 0  tiene raíces p1 y p2
        q = K - p1 * p1
        if q <= 0 or K > 120 or (p1, m, n) in vistos:
            continue
        vistos.add((p1, m, n))
        prod, unid = CONTEXTOS[len(out) % len(CONTEXTOS)]
        enun = (f"En un mercado, la cantidad de {unid} de {prod} que los compradores quieren llevar (demanda) es "
                f"$D(p)={K}-p^2$, y la cantidad que los vendedores ofrecen (oferta) es $O(p)={'' if m == 1 else m}p+{n}$, "
                "con $p$ el precio en miles de pesos. a) Plantea la ecuación del precio de equilibrio, en el que la "
                "oferta es igual a la demanda. b) Resuélvela y descarta la solución que no tiene sentido. "
                f"c) ¿Cuántas {unid} se venden a ese precio?")
        sol = (f"a) ${K}-p^2={'' if m == 1 else m}p+{n}\\Rightarrow p^2+{'' if m == 1 else m}p{n - K:+d}=0$. "
               f"b) $(p-{p1})(p+{abs(p2)})=0$: $p={p1}$ o $p={p2}$; un precio no es negativo, así que "
               f"$p=\\ro{{{p1}}}$ mil pesos. c) $D({p1})={K}-{p1 * p1}=\\ro{{{q}}}$ {unid}.")
        out.append({"sub": "11", "enun": enun, "sol": sol, "dif": "A" if p1 >= 4 else "M"})
    return out


SECCIONES = {
    "tabla01": ("Tabla de valores y gráfico", "Construye la tabla de valores, grafica la parábola a mano y responde.", "01", "representacion", "Representar"),
    "tabla11": ("Tabla, gráfico y análisis", "Construye la tabla de valores, grafica la parábola a mano y analízala.", "11", "representacion", "Representar"),
    "oferta": ("Oferta y demanda", "Plantea la ecuación, resuélvela y responde en el contexto.", "11", "problema_rutinario", "Modelar"),
}


def main():
    d = json.load(open(RUTA, encoding="utf-8"))
    previas = {(e["enunciado"]): e for e in d["ejercicios"] if e.get("origen") == ORIGEN}
    base = [e for e in d["ejercicios"] if e.get("origen") != ORIGEN]
    secs = [s for s in d["banco"]["secciones"] if s.get("origen") != ORIGEN]
    r = random.Random(ORIGEN)
    grupos = {"tabla01": tabla_grafico(r, False), "tabla11": tabla_grafico(r, True), "oferta": oferta_demanda(r)}
    n_sec = max(s["n"] for s in secs)
    n_id = max(int(e["id"][-3:]) for e in base)
    nuevos = []
    for clave, lista in grupos.items():
        tit, ins, sub, act, hab = SECCIONES[clave]
        n_sec += 1
        secs.append({"n": n_sec, "titulo": tit, "instruccion": ins, "columnas": 1, "columnas_solucion": 1, "nota": "",
                     "subtema": f"{COD}-{sub}", "actividad": act, "origen": ORIGEN})
        for g in sorted(lista, key=lambda x: "BMA".index(x["dif"])):
            n_id += 1
            assert n_id <= 999
            e = {"id": f"{COD}-E{n_id:03d}", "subtema": f"{COD}-{g['sub']}", "actividad": act, "dificultad": g["dif"],
                 "instruccion": ins, "instruccion_original": ins, "enunciado": g["enun"], "solucion": g["sol"],
                 "verificado": True, "seccion": n_sec, "habilidad": hab, "habilidad_verificada": False,
                 "revision": {"estado": "pendiente", "fecha": "", "obs": ""}, "origen": ORIGEN}
            ant = previas.get(e["enunciado"])
            if ant and ant.get("solucion") == e["solucion"]:
                e["revision"] = ant["revision"]
            nuevos.append(e)
    todos = list(base)
    for e in nuevos:  # cada ejercicio va después del último de su temática
        pos = max([i for i, t in enumerate(todos) if t["subtema"] == e["subtema"]] or [len(todos) - 1])
        todos.insert(pos + 1, e)
    d["ejercicios"], d["banco"]["secciones"] = todos, secs
    with open(RUTA, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{COD}: +{len(nuevos)} ejercicios ({', '.join(f'{k}: {len(v)}' for k, v in grupos.items())})")


if __name__ == "__main__":
    sys.exit(main())
