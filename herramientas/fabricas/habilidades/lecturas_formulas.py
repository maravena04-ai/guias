"""lecturas_formulas.py · Agrega a cada fórmula de la teoría su «lectura»: qué es cada letra y por qué la fórmula es así.

Pedido del docente (04-12-2026): «las fórmulas no queden sueltas y queden con su respectiva definición». Cada
recuadro de fórmula de las guías teórico-prácticas (7° básico a 4° medio) lleva debajo una línea natural por cada
símbolo («$a$ es cuánto se mueve el punto en horizontal.»), sin párrafos ni «¿por qué?» (pedido del mismo día:
«no quiero que salga el porqué, quiero que sea natural»). Cada lectura es una lista de líneas. Además, cada
recuadro parte con una frase que define el concepto («concepto»), antes de la fórmula: primero se define, después
viene la fórmula y al final qué es cada letra (pedido del docente, 04-12-2026: «no defines nada, das la fórmula y
después explicas»). Las lecturas están en lecturas_formulas.json, redactadas a mano, con esta clave:
  <subtema>|<k>  definición k de teoria_ampliada.json  → campos «concepto» y «lectura» de esa definición
  <subtema>|R    recuadro de teoria.json                → campos «concepto» y «lectura» del recuadro
  <subtema>|D    fórmula «En resumen» de teoria.json    → «definicion_concepto» y «definicion_lectura» del bloque
  <subtema>|M    «Recordemos que» de teoria.json        → «recordemos_concepto» y «recordemos_lectura» del bloque
Solo se escribe si la fórmula sigue igual a la que se leyó (campo «formula»); si cambió, se avisa y no se toca.
Las fórmulas que ya son una frase (pasos para resolver un problema, reglas en palabras) no llevan lectura.

Uso: python3 herramientas/fabricas/habilidades/lecturas_formulas.py   (idempotente)
"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import glob
import json
import os

RAIZ = os.path.abspath(__file__).split(os.sep + "herramientas" + os.sep)[0]
LECT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lecturas_formulas.json"), encoding="utf-8"))


def guardar(ruta, d):
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write("\n")


def poner(dest, x, c_conc, c_lect):
    """Escribe (o quita, si x es None) el concepto y la lectura en el diccionario dest. Devuelve cuántos cambió."""
    n = 0
    for campo, val in ((c_conc, (x or {}).get("concepto")), (c_lect, (x or {}).get("lectura") or None)):
        if val is None:
            n += dest.pop(campo, None) is not None
        elif dest.get(campo) != val:
            dest[campo] = val
            n += 1
    return n


def main():
    puestas, cambiadas = 0, []
    for ra in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "teoria_ampliada.json"))):
        A = json.load(open(ra, encoding="utf-8"))
        rb = os.path.join(os.path.dirname(ra), "teoria.json")
        B = json.load(open(rb, encoding="utf-8")) if os.path.exists(rb) else {"bloques": []}
        for bl in A["bloques"]:
            for k, df in enumerate(bl.get("definiciones", [])):
                x = LECT.get(f"{bl['subtema']}|{k}")
                if x and x["formula"] != df["contenido"]:
                    cambiadas.append(f"{bl['subtema']}|{k}")
                    continue
                puestas += poner(df, x, "concepto", "lectura")
        for bl in B["bloques"]:
            s = bl["subtema"]
            for suf, pref, formula in (("R", None, (bl.get("recuadro") or {}).get("contenido")),
                                       ("D", "definicion", bl.get("definicion")),
                                       ("M", "recordemos", bl.get("recordemos"))):
                x = LECT.get(f"{s}|{suf}")
                if formula is None:
                    continue
                if x and x["formula"] != formula:
                    cambiadas.append(f"{s}|{suf}")
                    continue
                if pref is None:
                    puestas += poner(bl["recuadro"], x, "concepto", "lectura")
                else:
                    puestas += poner(bl, x, pref + "_concepto", pref + "_lectura")
        guardar(ra, A)
        if B["bloques"]:
            guardar(rb, B)
    print(f"{puestas} campos escritos; {len(LECT)} fórmulas en la lista")
    if cambiadas:
        print("Fórmulas que cambiaron desde que se escribió su lectura (no se tocaron): " + " ".join(cambiadas))


if __name__ == "__main__":
    main()
