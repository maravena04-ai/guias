"""rotulos_angulos.py · Detecta (y con --corregir arregla) rótulos de ángulo mal ubicados en figuras/*.tex.

Un \\pic[angx=Rmm, "$..$"] {angle=P--V--Q} pone el rótulo a 1.6·R mm del vértice, a lo largo de la bisectriz.
En ángulos agudos con lados cortos, o en triángulos muy planos, el rótulo cae fuera del triángulo P-V-Q o encima
de otro rótulo. La corrección busca, para cada rótulo, una distancia sobre la bisectriz donde quede dentro del
triángulo con margen y separado de los demás; si no existe, agranda la figura (scale) hasta que quepa.
Uso:  python3 herramientas/validacion/rotulos_angulos.py [--corregir] [figuras...]"""
import glob
import math
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
COORD = re.compile(r"\\coordinate \((\w+)\) at \((-?[\d.]+),\s*(-?[\d.]+)\)")
PIC = re.compile(r'\\pic\[angx=([\d.]+)mm(?:, angle eccentricity=([\d.]+))?(, "([^"]*)")?\] \{angle=(\w+)--(\w+)--(\w+)\}')
VERT = re.compile(r"\\node\[([a-z ]+), inner sep=2pt\] at \((\w+)\)")
ESC = re.compile(r"(\[geo[^\]]*?scale=)([\d.]+)")
ANCLA = {"below": (0, -1), "above": (0, 1), "left": (-1, 0), "right": (1, 0)}
ECC = 1.6
MIN_SEP = 0.40   # cm entre centros de rótulos
MARGEN = 0.10    # cm del centro del rótulo a cada lado
SEP_VERT = 0.26  # cm del rótulo al nombre de un vértice
ANCHO_MAX = 8.0  # cm: ancho máximo al agrandar


def _lado(x, a, b):
    """Distancia con signo de x a la recta ab (positiva a la izquierda de a->b)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy) or 1
    return ((x[0] - a[0]) * dy * -1 + (x[1] - a[1]) * dx) / n


def leer(src):
    m = ESC.search(src)
    s = float(m.group(2)) if m else 1.0
    P = {n: (float(x), float(y)) for n, x, y in COORD.findall(src)}
    vert = []
    for pos, n in VERT.findall(src):
        if n in P:
            dx = sum(ANCLA.get(w, (0, 0))[0] for w in pos.split())
            dy = sum(ANCLA.get(w, (0, 0))[1] for w in pos.split())
            k = math.hypot(dx, dy) or 1
            vert.append((n, dx / k, dy / k))
    tramos = set()
    for linea in re.findall(r"\\draw[^;]*;", src):
        nombres = re.findall(r"\((\w+)\)", linea)
        if "cycle" in linea and nombres:
            nombres.append(nombres[0])
        for x, y in zip(nombres, nombres[1:]):
            tramos |= {(x, y), (y, x)}
    pics = []
    for m in PIC.finditer(src):
        r, ecc, lab, p1, v, p2 = float(m.group(1)), float(m.group(2) or ECC), m.group(4), m.group(5), m.group(6), m.group(7)
        if lab and all(n in P for n in (p1, v, p2)):
            pics.append(dict(m=m, r=r, ecc=ecc, p1=p1, v=v, p2=p2, opuesto=(p1, p2) in tramos))
    return s, P, vert, pics


class Escena:
    def __init__(self, s, P, vert, pics):
        self.s = s
        self.Q = {n: (x * s, y * s) for n, (x, y) in P.items()}
        self.vert = [(self.Q[n][0] + 0.3 * dx, self.Q[n][1] + 0.3 * dy) for n, dx, dy in vert]
        self.pics = []
        for p in pics:
            v, a, b = self.Q[p["v"]], self.Q[p["p1"]], self.Q[p["p2"]]
            d1, d2 = math.atan2(a[1] - v[1], a[0] - v[0]), math.atan2(b[1] - v[1], b[0] - v[0])
            ab = (d2 - d1) % (2 * math.pi)
            self.pics.append(dict(v=v, a=a, b=b, bis=d1 + ab / 2, ab=ab, d=p["r"] * p["ecc"] / 10,
                                  largo=max(math.dist(v, a), math.dist(v, b)), opuesto=p["opuesto"]))

    @staticmethod
    def punto(p, d):
        return p["v"][0] + d * math.cos(p["bis"]), p["v"][1] + d * math.sin(p["bis"])

    @staticmethod
    def margen(p, d):
        if p["ab"] >= math.pi:
            return 9
        x = Escena.punto(p, d)
        v, a, b = p["v"], p["a"], p["b"]
        # orientación antihoraria v -> a -> b
        lados = [_lado(x, v, a), _lado(x, b, v)] + ([_lado(x, a, b)] if p["opuesto"] else [])
        return min(lados)

    def ok(self, i, d, otros):
        p = self.pics[i]
        if self.margen(p, d) < MARGEN:
            return False
        if p["opuesto"] and p["ab"] < math.pi:
            # que el rótulo quede del lado de su vértice: no más allá del 60 % del camino hasta el lado opuesto
            f0, f1 = _lado(self.punto(p, 0), p["a"], p["b"]), _lado(self.punto(p, 1), p["a"], p["b"])
            if f0 - f1 > 1e-9 and d > 0.6 * f0 / (f0 - f1):
                return False
        x = self.punto(p, d)
        return (all(math.dist(x, o) >= MIN_SEP for o in otros[:len(self.pics) - 1])
                and all(math.dist(x, o) >= SEP_VERT for o in otros[len(self.pics) - 1:]))

    def resolver(self):
        """Devuelve (distancias, todo_ok). Mantiene la distancia actual si sirve."""
        ds = [p["d"] for p in self.pics]
        todo = True
        for i, p in enumerate(self.pics):
            otros = [self.punto(q, ds[j]) for j, q in enumerate(self.pics) if j != i] + self.vert
            if p["ab"] >= math.pi or self.ok(i, ds[i], otros):
                continue
            cands = [0.32 + k * (p["largo"] - 0.32) / 80 for k in range(81)]
            buenos = [d for d in cands if self.ok(i, d, otros)]
            if buenos:
                ds[i] = min(buenos, key=lambda d: abs(d - p["d"]))
            else:
                todo = False
                ds[i] = max(cands, key=lambda d: (min(self.margen(p, d), MARGEN),
                                                  min((math.dist(self.punto(p, d), o) for o in otros), default=9)))
        return ds, todo


def corregir(src):
    s0, P, vert, pics = leer(src)
    if not pics:
        return None
    xs = [x for x, _ in P.values()]
    ancho = (max(xs) - min(xs)) or 1
    escalas = [s0]
    while escalas[-1] * 1.12 * ancho <= ANCHO_MAX and len(escalas) < 12:
        escalas.append(round(escalas[-1] * 1.12, 3))
    E0 = Escena(s0, P, vert, pics)
    d0, ok0 = E0.resolver()
    if ok0 and all(abs(a - p["d"]) < 1e-9 for a, p in zip(d0, E0.pics)):
        return None
    elegido = (s0, d0)
    if not ok0:
        for s in escalas[1:]:
            ds, ok = Escena(s, P, vert, pics).resolver()
            elegido = (s, ds)
            if ok:
                break
        else:
            elegido = (s0, d0) if len(escalas) == 1 else elegido
    s, ds = elegido
    cambios = []
    for p, d, e in zip(pics, ds, Escena(s, P, vert, pics).pics):
        if abs(d - e["d"]) < 1e-9 and s == s0:
            continue
        r = min(p["r"], max(2.5, d * 10 / ECC))
        if d * 10 / r < 1.2:
            r = d * 10 / 1.2
        m = p["m"]
        cambios.append((m.start(), m.end(), f'\\pic[angx={r:.1f}mm, angle eccentricity={d * 10 / r:.2f}{m.group(3)}] '
                                            f'{{angle={m.group(5)}--{m.group(6)}--{m.group(7)}}}'))
    for a, b, t in sorted(cambios, reverse=True):
        src = src[:a] + t + src[b:]
    if s != s0:
        src = ESC.sub(lambda m: m.group(1) + f"{s:g}", src, count=1)
    return src, s != s0, ds


def main():
    aplicar = "--corregir" in sys.argv
    archivos = [a for a in sys.argv[1:] if not a.startswith("--")] or sorted(glob.glob(os.path.join(RAIZ, "figuras", "*.tex")))
    n = agrandadas = 0
    for f in archivos:
        src = open(f, encoding="utf-8").read()
        res = corregir(src)
        if not res:
            continue
        n += 1
        agrandadas += res[1]
        if aplicar:
            open(f, "w", encoding="utf-8").write(res[0])
        else:
            print(os.path.basename(f), "agrandar" if res[1] else "")
    print(f"figuras a corregir: {n} (agrandadas: {agrandadas})")


if __name__ == "__main__":
    main()
