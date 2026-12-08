"""nuevos_base.py · Piezas comunes para crear un contenido nuevo completo (etapa 6, 07-12-2026).

Un contenido nuevo lleva: entrada en el catálogo (curriculo/<eje>.json), teoria.json, teoria_ampliada.json,
ejercicios.json e items.json en su carpeta, y las lecturas de sus fórmulas en lecturas_formulas.json (si no, el
script de lecturas las borraría). Todo queda con revision.estado «pendiente»; lo que sale con la respuesta calculada
por código lleva verificado: true.

Uso desde un script de contenido:
    C = Contenido("7B-ALG-ECU", carpeta="contenido/algebra/7B/ecuaciones", eje="algebra")
    C.ej(sub, actividad, dificultad, instruccion, enunciado, solucion, habilidad)
    C.sm(sub, dificultad, enunciado, correcta, [(distractor, error), ...], habilidad, resolucion)
    C.vf(...); C.tp(...)
    C.guardar(catalogo=..., ficha=..., bloques=..., ampliada=...)
"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import json
import os
import random

RAIZ = os.path.abspath(__file__).split(os.sep + "herramientas" + os.sep)[0]
HOY = "2026-12-07"
ORDEN = ["7B", "8B", "1M", "2M", "3M", "4M"]


def frac(p, q=1):
    """Fracción en LaTeX simplificada, con signo adelante."""
    from fractions import Fraction
    f = Fraction(p, q)
    if f.denominator == 1:
        return f"{f.numerator}"
    s = "-" if f < 0 else ""
    return f"{s}\\dfrac{{{abs(f.numerator)}}}{{{f.denominator}}}"


def num(x):
    """Número en notación chilena (coma decimal, punto de miles) para LaTeX."""
    if isinstance(x, float) and x.is_integer():
        x = int(x)
    if isinstance(x, int):
        s = f"{abs(x):,}".replace(",", "{.}")
        return ("-" if x < 0 else "") + s
    s = f"{x:.10g}".replace(".", "{,}")
    return s


class Contenido:
    def __init__(self, cod, carpeta, eje, semilla=7):
        self.cod, self.carpeta, self.eje = cod, carpeta, eje
        self.ejercicios, self.items = [], []
        self.rnd = random.Random(semilla)
        self.nsm = self.nvf = self.ntp = 0
        self._claves = []
        self.lecturas = {}

    # ---------------------------------------------------------------- ejercicios
    def ej(self, sub, actividad, dificultad, instruccion, enunciado, solucion, habilidad, seccion=None, ayuda=None):
        assert dificultad in "BMA" and habilidad in ("Resolver problemas", "Representar", "Modelar", "Argumentar")
        assert instruccion.strip().endswith((".", "?", ":")), instruccion
        n = len(self.ejercicios) + 1
        r = {"id": f"{self.cod}-E{n:03d}", "subtema": f"{self.cod}-{sub:02d}", "actividad": actividad,
             "dificultad": dificultad, "instruccion": instruccion, "instruccion_original": instruccion,
             "enunciado": enunciado, "solucion": solucion, "verificado": True, "seccion": seccion or sub,
             "habilidad": habilidad, "habilidad_verificada": False,
             "revision": {"estado": "pendiente", "fecha": "", "obs": ""}, "origen": "contenido_nuevo"}
        if ayuda:
            r["ayuda"] = ayuda
        self.ejercicios.append(r)
        return r

    # ---------------------------------------------------------------- ítems
    def _clave(self):
        """Claves repartidas en partes iguales: bloques barajados de A, B, C, D."""
        if not self._claves:
            self._claves = list("ABCD")
            self.rnd.shuffle(self._claves)
        return self._claves.pop()

    def sm(self, sub, dificultad, enunciado, correcta, distractores, habilidad, resolucion, clave=None):
        assert len(distractores) == 3, enunciado
        alts = [correcta] + [d for d, _ in distractores]
        assert len(set(alts)) == 4, f"alternativas repetidas en {enunciado}: {alts}"
        assert all(e.strip() for _, e in distractores)
        assert len({e for _, e in distractores}) == 3, f"errores repetidos en {enunciado}"
        clave = clave or self._clave()
        i = "ABCD".index(clave)
        resto = list(distractores)
        orden = resto[:i] + [(correcta, None)] + resto[i:]
        self.nsm += 1
        it = {"id": f"{self.cod}-SM{self.nsm:02d}", "subtema": f"{self.cod}-{sub:02d}", "tipo": "seleccion_multiple",
              "dificultad": dificultad, "enunciado": enunciado, "alternativas": [a for a, _ in orden], "clave": clave,
              "errores": {"ABCD"[k]: e for k, (_, e) in enumerate(orden) if e is not None},
              "resolucion_completa": resolucion, "habilidad": habilidad, "habilidad_verificada": False,
              "verificado": True, "revision": {"estado": "pendiente", "fecha": "", "obs": ""}, "origen": "contenido_nuevo"}
        self.items.append(it)
        return it

    def vf(self, sub, dificultad, enunciado, valor, justificacion, habilidad="Argumentar"):
        self.nvf += 1
        it = {"id": f"{self.cod}-VF{self.nvf:02d}", "subtema": f"{self.cod}-{sub:02d}", "tipo": "verdadero_falso",
              "dificultad": dificultad, "enunciado": enunciado, "valor": bool(valor), "justificacion": justificacion,
              "habilidad": habilidad, "habilidad_verificada": False, "verificado": True,
              "revision": {"estado": "pendiente", "fecha": "", "obs": ""}, "origen": "contenido_nuevo"}
        self.items.append(it)
        return it

    def tp(self, sub, dificultad, enunciado, pares, sobrantes=(), habilidad="Representar"):
        """pares: lista de (izquierda, derecha). La columna B se baraja y puede llevar sobrantes."""
        a = [x for x, _ in pares]
        b = [y for _, y in pares] + list(sobrantes)
        assert len(set(b)) == len(b) and len(set(a)) == len(a), enunciado
        self.rnd.shuffle(b)
        self.ntp += 1
        it = {"id": f"{self.cod}-TP{self.ntp:02d}", "subtema": f"{self.cod}-{sub:02d}", "tipo": "terminos_pareados",
              "dificultad": dificultad, "enunciado": enunciado, "columna_a": a, "columna_b": b,
              "pares": {str(k + 1): chr(97 + b.index(y)) for k, (_, y) in enumerate(pares)},
              "habilidad": habilidad, "habilidad_verificada": False, "verificado": True,
              "revision": {"estado": "pendiente", "fecha": "", "obs": ""}, "origen": "contenido_nuevo"}
        self.items.append(it)
        return it

    # ---------------------------------------------------------------- lecturas de fórmulas
    def lectura(self, clave, formula, concepto, lectura=None):
        x = {"titulo": "", "formula": formula, "concepto": concepto}
        if lectura:
            x["lectura"] = lectura
        self.lecturas[clave] = x

    def lecturas_de(self, bloques, ampliada):
        """Registra las lecturas escritas junto a cada fórmula (campos _concepto/_lectura) para que
        lecturas_formulas.py no las borre."""
        for b in bloques:
            s = b["subtema"]
            if b.get("definicion"):
                self.lectura(f"{s}|D", b["definicion"], b.pop("_d_concepto"), b.pop("_d_lectura", None))
            if b.get("recuadro"):
                r = b["recuadro"]
                self.lectura(f"{s}|R", r["contenido"], r.pop("_concepto"), r.pop("_lectura", None))
        for b in ampliada:
            for k, df in enumerate(b.get("definiciones", [])):
                self.lectura(f"{b['subtema']}|{k}", df["contenido"], df.pop("_concepto"), df.pop("_lectura", None))

    # ---------------------------------------------------------------- guardar
    def guardar(self, catalogo, ficha, bloques, ampliada, banco, eje_json, despues_de=None, graficas=None):
        d = os.path.join(RAIZ, self.carpeta)
        os.makedirs(d, exist_ok=True)
        sub = {f"{self.cod}-{k:02d}" for k in range(1, 30)}
        for r in self.ejercicios + self.items:
            assert r["subtema"] in {s["id"] for s in catalogo["subtemas"]}, r["id"]
        # lecturas en teoría: definicion_concepto/lectura del bloque y concepto/lectura de cada definición ampliada
        for b in bloques:
            for suf, campo in (("D", "definicion"), ("M", "recordemos")):
                x = self.lecturas.get(f"{b['subtema']}|{suf}")
                if x:
                    assert x["formula"] == b.get(campo), f"{b['subtema']}|{suf}: la fórmula registrada no coincide"
                    b[campo + "_concepto"] = x["concepto"]
                    if x.get("lectura"):
                        b[campo + "_lectura"] = x["lectura"]
            x = self.lecturas.get(f"{b['subtema']}|R")
            if x and b.get("recuadro"):
                assert x["formula"] == b["recuadro"]["contenido"], f"{b['subtema']}|R: la fórmula no coincide"
                b["recuadro"]["concepto"] = x["concepto"]
                if x.get("lectura"):
                    b["recuadro"]["lectura"] = x["lectura"]
        for b in ampliada:
            for k, df in enumerate(b.get("definiciones", [])):
                x = self.lecturas.get(f"{b['subtema']}|{k}")
                if x:
                    assert x["formula"] == df["contenido"], f"{b['subtema']}|{k}: la fórmula no coincide"
                    df["concepto"] = x["concepto"]
                    if x.get("lectura"):
                        df["lectura"] = x["lectura"]
        escribir(os.path.join(d, "teoria.json"), {"contenido": self.cod, "ficha": ficha, "bloques": bloques})
        escribir(os.path.join(d, "teoria_ampliada.json"), {
            "contenido": self.cod, "bloques": ampliada,
            "nota": "Teoría ampliada para la guía teórico-práctica: explicación desarrollada, pasos, ejemplos resueltos "
                    "con el razonamiento escrito, error frecuente y consejo. Se suma a teoria.json, no lo reemplaza."})
        escribir(os.path.join(d, "ejercicios.json"), {"contenido": self.cod, "banco": banco, "ejercicios": self.ejercicios})
        escribir(os.path.join(d, "items.json"), {"contenido": self.cod, "banco_items": {
            "titulo": banco["titulo"], "tema_corto": banco["tema_corto"], "oa": banco["oa"]}, "items": self.items})
        if graficas:
            escribir(os.path.join(d, "graficas.json"), graficas)
        # catálogo
        ruta = os.path.join(RAIZ, "curriculo", f"{eje_json}.json")
        cat = json.load(open(ruta, encoding="utf-8"))
        lista = cat["contenidos"]
        viejo = next((c for c in lista if c["id"] == self.cod), None)
        if viejo:
            # se conservan los enlaces agregados por otros contenidos
            catalogo["prerrequisitos"] = sorted(set(catalogo["prerrequisitos"]) | set(viejo.get("prerrequisitos", [])),
                                                key=lambda x: (ORDEN.index(x[:2]), x))
            catalogo["continua_en"] = sorted(set(catalogo["continua_en"]) | set(viejo.get("continua_en", [])),
                                             key=lambda x: (ORDEN.index(x[:2]), x))
            lista[lista.index(viejo)] = catalogo
        else:
            pos = next((k + 1 for k, c in enumerate(lista) if c["id"] == despues_de), len(lista))
            lista.insert(pos, catalogo)
        escribir(ruta, cat)
        enlazar(self.cod, catalogo)
        # lecturas
        rl = os.path.join(RAIZ, "herramientas", "fabricas", "habilidades", "lecturas_formulas.json")
        L = json.load(open(rl, encoding="utf-8"))
        L.update(self.lecturas)
        escribir(rl, L)
        print(f"{self.cod}: {len(bloques)} bloques, {len(self.ejercicios)} ejercicios, "
              f"{self.nsm} SM, {self.nvf} VF, {self.ntp} TP")


def escribir(ruta, d):
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write("\n")


def enlazar(cod, catalogo):
    """Completa en los otros contenidos los enlaces en sentido contrario (prerrequisito ↔ continuación)."""
    for eje in ("numeros", "algebra", "geometria", "datos"):
        ruta = os.path.join(RAIZ, "curriculo", f"{eje}.json")
        cat = json.load(open(ruta, encoding="utf-8"))
        cambio = False
        for c in cat["contenidos"]:
            for campo, otro in (("continua_en", "prerrequisitos"), ("prerrequisitos", "continua_en")):
                if c["id"] in catalogo[otro] and cod not in c[campo]:
                    c[campo] = sorted(c[campo] + [cod], key=lambda x: (ORDEN.index(x[:2]), x))
                    cambio = True
        if cambio:
            escribir(ruta, cat)


def marcar_progresion(linea, nivel, quitar_pendiente=True, cubierta_por=None):
    ruta = os.path.join(RAIZ, "curriculo", "progresion.json")
    p = json.load(open(ruta, encoding="utf-8"))
    for e in p["ejes"]:
        for l in e["lineas"]:
            if l["id"] == linea:
                for c in l["celdas"]:
                    if c["nivel"] == nivel:
                        if quitar_pendiente:
                            c.pop("pendiente", None)
                        if cubierta_por:
                            c["cubierta_por"] = cubierta_por
    escribir(ruta, p)
