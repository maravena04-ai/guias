"""lecturas_formulas.py · Agrega a cada fórmula de la teoría su «lectura»: qué es cada letra y por qué la fórmula es así.

Pedido del docente (04-12-2026): «las fórmulas no queden sueltas y queden con su respectiva definición». Cada
recuadro de fórmula de las guías teórico-prácticas (7° básico a 4° medio) lleva debajo una línea natural por cada
símbolo («$a$ es cuánto se mueve el punto en horizontal.»), sin párrafos ni «¿por qué?» (pedido del mismo día:
«no quiero que salga el porqué, quiero que sea natural»). Cada lectura es una lista de líneas. Las lecturas están en lecturas_formulas.json, redactadas a mano, con esta clave:
  <subtema>|<k>  definición k de teoria_ampliada.json  → campo «lectura» de esa definición
  <subtema>|R    recuadro de teoria.json                → campo «lectura» del recuadro
  <subtema>|D    fórmula «En resumen» de teoria.json    → campo «definicion_lectura» del bloque
  <subtema>|M    «Recordemos que» de teoria.json        → campo «recordemos_lectura» del bloque
Solo se escribe si la fórmula sigue igual a la que se leyó (campo «formula»); si cambió, se avisa y no se toca.
Las fórmulas que ya son una frase (pasos para resolver un problema, reglas en palabras) no llevan lectura.

Uso: python3 herramientas/fabricas/lecturas_formulas.py   (idempotente)
"""
import glob
import json
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LECT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lecturas_formulas.json"), encoding="utf-8"))


def guardar(ruta, d):
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write("\n")


def main():
    puestas, cambiadas = 0, []
    for ra in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "teoria_ampliada.json"))):
        A = json.load(open(ra, encoding="utf-8"))
        rb = os.path.join(os.path.dirname(ra), "teoria.json")
        B = json.load(open(rb, encoding="utf-8")) if os.path.exists(rb) else {"bloques": []}
        for bl in A["bloques"]:
            for k, df in enumerate(bl.get("definiciones", [])):
                x = LECT.get(f"{bl['subtema']}|{k}")
                if not x:
                    puestas += df.pop("lectura", None) is not None  # ya no lleva lectura
                    continue
                if x["formula"] != df["contenido"]:
                    cambiadas.append(f"{bl['subtema']}|{k}")
                    continue
                if df.get("lectura") != x["lectura"]:
                    df["lectura"] = x["lectura"]
                    puestas += 1
        for bl in B["bloques"]:
            s = bl["subtema"]
            for suf, campo, formula in (("R", None, (bl.get("recuadro") or {}).get("contenido")),
                                        ("D", "definicion_lectura", bl.get("definicion")),
                                        ("M", "recordemos_lectura", bl.get("recordemos"))):
                x = LECT.get(f"{s}|{suf}")
                if not x:
                    if suf == "R" and bl.get("recuadro"):
                        puestas += bl["recuadro"].pop("lectura", None) is not None
                    elif campo:
                        puestas += bl.pop(campo, None) is not None
                    continue
                if x["formula"] != formula:
                    cambiadas.append(f"{s}|{suf}")
                    continue
                if campo is None:
                    if bl["recuadro"].get("lectura") != x["lectura"]:
                        bl["recuadro"]["lectura"] = x["lectura"]
                        puestas += 1
                elif bl.get(campo) != x["lectura"]:
                    bl[campo] = x["lectura"]
                    puestas += 1
        guardar(ra, A)
        if B["bloques"]:
            guardar(rb, B)
    print(f"{puestas} lecturas escritas; {len(LECT)} en la lista")
    if cambiadas:
        print("Fórmulas que cambiaron desde que se escribió su lectura (no se tocaron): " + " ".join(cambiadas))


if __name__ == "__main__":
    main()
