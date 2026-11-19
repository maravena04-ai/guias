"""algebra_ampliacion.py · Amplía los bancos de ejercicios de Álgebra (7° básico a 4° medio).

Se ejecuta DESPUÉS de las fábricas de cada nivel (algebra_7b.py, ..., algebra_4m.py), porque toma el
ejercicios.json que ellas escriben y le agrega secciones nuevas al final, marcadas con "origen": "ampliacion".
Si se vuelve a ejecutar, primero quita lo que agregó la vez anterior (es idempotente).

Los ejercicios se generan con parámetros al azar (semilla fija) y la respuesta se CALCULA (sympy o
fracciones); nunca se escribe a mano. Cada generador recibe la dificultad pedida (B, M o A) y devuelve
(enunciado, solución). El motor:
  1. completa cada subtema hasta un mínimo por dificultad (regla 8 del validador);
  2. sigue agregando hasta el total objetivo del contenido, eligiendo siempre la dificultad que más
     se aleja de la mezcla 35 % B, 45 % M, 20 % A (regla 9), en el subtema que menos tiene;
  3. descarta enunciados repetidos (contra el banco original y contra lo ya generado).

Uso (desde la raíz):  python3 herramientas/fabricas/algebra_ampliacion.py [COD ...]"""
import json
import os
import random
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_2m import RAIZ, habilidad_ejercicio  # noqa: E402

ORIGEN = "ampliacion"
POSTERIORES = {"graficos"}
MEZCLA = {"B": 0.35, "M": 0.45, "A": 0.20}
MINIMO = {"B": 5, "M": 6, "A": 4}
TOTAL = 210


class S:
    """Una sección nueva: subtema (sufijo 01, 02, ...), título, actividad, instrucción y generador gen(d, rng)."""

    def __init__(self, sub, titulo, actividad, instruccion, gen, cols=2, cols_sol=2, hab=None, difs="BMA"):
        self.sub, self.titulo, self.actividad, self.instruccion = sub, titulo, actividad, instruccion
        self.gen, self.cols, self.cols_sol, self.hab, self.difs = gen, cols, cols_sol, hab, difs
        self.lista = []


def _norm(t):
    return "".join(t.split()).lower()


def ampliar(cod, specs, total=TOTAL, catalogo="algebra", habilidad=True):
    """catalogo: "algebra" o "numeros". habilidad: Números no la usa en sus ejercicios."""
    cat = json.load(open(os.path.join(RAIZ, "curriculo", f"{catalogo}.json"), encoding="utf-8"))
    ent = next(c for c in cat["contenidos"] if c["id"] == cod)
    ruta = os.path.join(RAIZ, ent["carpeta"], "ejercicios.json")
    doc = json.load(open(ruta, encoding="utf-8"))
    ban = doc["banco"]
    # lo que agregan scripts posteriores (p. ej. datos_graficos_7b.py, origen "graficos") se aparta y vuelve al final,
    # para que no cambie la numeración de esta ampliación
    post_s = [s for s in ban["secciones"] if s.get("origen") in POSTERIORES]
    post_e = [e for e in doc["ejercicios"] if e.get("origen") in POSTERIORES]
    ban["secciones"] = [s for s in ban["secciones"] if s.get("origen") not in POSTERIORES | {ORIGEN}]
    ej = [e for e in doc["ejercicios"] if e.get("origen") not in POSTERIORES | {ORIGEN}]
    vistos = {_norm(e["enunciado"]) for e in ej}
    subs = [s["id"] for s in ent["subtemas"]]
    cnt = {s: {"B": 0, "M": 0, "A": 0} for s in subs}
    for e in ej:
        cnt[e["subtema"]][e["dificultad"]] += 1
    for sp_ in specs:
        sp_.sub = f"{cod}-{sp_.sub}" if not sp_.sub.startswith(cod) else sp_.sub
        assert sp_.sub in cnt, sp_.sub
        sp_.lista = []
        sp_.rng = random.Random(zlib.crc32(f"{cod}|{sp_.titulo}".encode()))
    por_sub = {s: [x for x in specs if x.sub == s] for s in subs}
    giro = {s: 0 for s in subs}
    agotado = set()

    def agregar(sub, d):
        cands = [x for x in por_sub[sub] if d in x.difs]
        if not cands or (sub, d) in agotado:
            return False
        for k in range(len(cands)):
            x = cands[(giro[sub] + k) % len(cands)]
            for _ in range(80):
                r = x.gen(d, x.rng)
                if r is None:
                    continue
                e, s = r
                if _norm(e) in vistos:
                    continue
                vistos.add(_norm(e))
                x.lista.append((d, e, s))
                cnt[sub][d] += 1
                giro[sub] += 1
                return True
        agotado.add((sub, d))
        return False

    for s in subs:
        for d in "BMA":
            while cnt[s][d] < MINIMO[d] and agregar(s, d):
                pass
    n = sum(sum(v.values()) for v in cnt.values())

    def desvio():
        tot = {d: sum(cnt[s][d] for s in subs) for d in "BMA"}
        return max(abs(tot[d] / n - MEZCLA[d]) for d in "BMA")

    tope = total + 80
    while n < total or (desvio() > 0.06 and n < tope):
        tot = {d: sum(cnt[s][d] for s in subs) for d in "BMA"}
        hecho = False
        orden = sorted("BMA", key=lambda d: tot[d] - MEZCLA[d] * (n + 1))
        for d in (orden if n < total else orden[:1]):
            for s in sorted(subs, key=lambda s: (cnt[s][d], sum(cnt[s].values()))):
                if agregar(s, d):
                    hecho = True
                    break
            if hecho:
                break
        if not hecho:
            break
        n += 1

    nuevos = 0
    for x in specs:
        if not x.lista:
            continue
        k = len(ban["secciones"]) + 1
        ban["secciones"].append({"n": k, "titulo": x.titulo, "instruccion": x.instruccion, "columnas": x.cols,
                                 "columnas_solucion": x.cols_sol, "nota": "", "subtema": x.sub,
                                 "actividad": x.actividad, "origen": ORIGEN})
        for d, e, s in sorted(x.lista, key=lambda t: "BMA".index(t[0])):
            r = {"id": f"{cod}-E{len(ej) + 1:03d}", "subtema": x.sub, "actividad": x.actividad, "dificultad": d,
                 "instruccion": x.instruccion, "instruccion_original": x.instruccion, "enunciado": e, "solucion": s,
                 "verificado": False, "seccion": k, "origen": ORIGEN}
            if habilidad:
                r["habilidad"] = x.hab or habilidad_ejercicio(r)
                r["habilidad_verificada"] = False
            ej.append(r)
            nuevos += 1
    ban["secciones"] += post_s
    doc["ejercicios"] = ej + post_e
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
        f.write("\n")
    mez = {d: sum(cnt[s][d] for s in subs) for d in "BMA"}
    print(f"{cod}: +{nuevos} -> {len(ej)} ejercicios  (B {mez['B']}, M {mez['M']}, A {mez['A']})")
    return nuevos


if __name__ == "__main__":
    import amp_basica
    import amp_media1
    import amp_media2
    import amp_media34
    TODO = {}
    for mod in (amp_basica, amp_media1, amp_media2, amp_media34):
        TODO.update(mod.SPECS)
    pedidos = sys.argv[1:] or list(TODO)
    total = 0
    for cod in pedidos:
        total += ampliar(cod, TODO[cod]())
    print("Total agregado:", total)
