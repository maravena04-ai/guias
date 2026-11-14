"""Extrae todo el texto con LaTeX de los contenidos (ejercicios, ítems y teoría) para revisarlo con KaTeX.

Salida: JSON con [{id, campo, texto}] en stdout.  Uso:  python3 herramientas/web/extraer_tex.py > textos.json"""
import glob
import json
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def textos():
    for f in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        nombre = os.path.basename(f)
        if nombre == "ejercicios.json":
            for e in d["ejercicios"]:
                for k in ("instruccion", "enunciado", "solucion"):
                    yield e["id"], k, e.get(k) or ""
        elif nombre == "items.json":
            for i in d["items"]:
                yield i["id"], "enunciado", i["enunciado"]
                for j, a in enumerate(i.get("alternativas", [])):
                    yield i["id"], f"alt{'ABCD'[j] if j < 4 else j}", a if isinstance(a, str) else json.dumps(a)
        elif nombre == "teoria.json":
            for b in d["bloques"]:
                for k in ("explicacion", "definicion", "recordemos"):
                    yield b["subtema"], k, b.get(k) or ""
                if b.get("recuadro"):
                    yield b["subtema"], "recuadro", b["recuadro"].get("contenido", "")
                for n, e in enumerate(b.get("ejemplos", [])):
                    yield b["subtema"], f"ej{n + 1}", e.get("enunciado", "")
                    yield b["subtema"], f"ej{n + 1}_res", e.get("resolucion", "")
                    for p in e.get("pasos", []) or []:
                        yield b["subtema"], f"ej{n + 1}_paso", p


if __name__ == "__main__":
    print(json.dumps([{"id": i, "campo": c, "texto": t} for i, c, t in textos() if t], ensure_ascii=False))
