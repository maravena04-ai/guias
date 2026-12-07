#!/usr/bin/env python3
"""Mide la dificultad real de los ítems con las respuestas de los estudiantes (debilidad 2, 06-12-2026).

Entrada: un archivo CSV (separado por comas o punto y coma) con una fila por estudiante y una columna por ítem.
La primera columna es el nombre o número del estudiante; el encabezado de las demás columnas es el código del ítem
(por ejemplo 7B-NUM-ENT-SM39). Cada celda es la letra que marcó el estudiante (A, B, C, D) en selección múltiple,
o V/F en verdadero y falso. Una celda vacía cuenta como omitida (incorrecta).

    estudiante;7B-NUM-ENT-SM39;7B-NUM-ENT-SM40;7B-NUM-ENT-VF03
    Ana;B;C;V
    Benjamín;B;A;F

Calcula, para cada ítem:
  p              proporción de respuestas correctas (índice de dificultad clásico)
  discriminacion diferencia de p entre el 27 % de mejor puntaje y el 27 % de peor puntaje
  sugerida       B si p ≥ 0,70; M si 0,40 ≤ p < 0,70; A si p < 0,40

Los resultados se acumulan en el campo dificultad_empirica del ítem (se suman las aplicaciones). Con --aplicar, los
ítems con 30 o más respuestas acumuladas cambian su dificultad a la sugerida (dificultad_revision.estado = "medida").
Un ítem con discriminación menor que 0,20 se informa como sospechoso (puede estar mal redactado o tener otra
respuesta correcta).

Uso: python3 herramientas/calibrar.py respuestas.csv [--aplicar]
"""
import csv
import glob
import json
import os
import sys
from datetime import date

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIN_N = 30


def sugerida(p):
    return "B" if p >= 0.70 else ("M" if p >= 0.40 else "A")


def correcta(item, resp):
    resp = (resp or "").strip().upper()
    if item["tipo"] == "seleccion_multiple":
        clave = item.get("clave")
        letra = clave if isinstance(clave, str) and len(clave) == 1 else "ABCD"[int(clave)] if isinstance(clave, int) else None
        return resp == letra
    if item["tipo"] == "verdadero_falso":
        return resp[:1] == ("V" if item.get("valor") else "F")
    return None


def leer(ruta):
    txt = open(ruta, encoding="utf-8-sig").read()
    dial = csv.Sniffer().sniff(txt.splitlines()[0], delimiters=",;\t")
    filas = list(csv.reader(txt.splitlines(), dial))
    return filas[0][1:], filas[1:]


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    aplicar = "--aplicar" in sys.argv
    codigos, filas = leer(sys.argv[1])
    archivos = {}
    items = {}
    for p in glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "items.json")):
        d = json.load(open(p, encoding="utf-8"))
        for x in d["items"]:
            if x["id"] in codigos:
                items[x["id"]] = x
                archivos.setdefault(p, d)
    faltan = [c for c in codigos if c not in items]
    if faltan:
        print("Códigos que no están en el banco (se ignoran): " + ", ".join(faltan))
    # matriz de aciertos
    acierto = []
    for f in filas:
        acierto.append([correcta(items[c], f[k + 1] if k + 1 < len(f) else "") if c in items else None
                        for k, c in enumerate(codigos)])
    total = [sum(1 for a in fila if a) for fila in acierto]
    orden = sorted(range(len(filas)), key=lambda i: total[i])
    g = max(1, round(len(filas) * 0.27))
    bajos, altos = orden[:g], orden[-g:]
    print(f"{len(filas)} estudiantes, {len(items)} ítems")
    for k, c in enumerate(codigos):
        it = items.get(c)
        if not it:
            continue
        col = [acierto[i][k] for i in range(len(filas)) if acierto[i][k] is not None]
        if not col:
            continue
        n_ok = sum(col)
        disc = (sum(acierto[i][k] for i in altos) - sum(acierto[i][k] for i in bajos)) / g
        prev = it.get("dificultad_empirica") or {"n": 0, "aciertos": 0, "aplicaciones": 0}
        n = prev["n"] + len(col)
        ok = prev["aciertos"] + n_ok
        p = ok / n
        it["dificultad_empirica"] = {"n": n, "aciertos": ok, "p": round(p, 3), "discriminacion": round(disc, 2),
                                     "sugerida": sugerida(p), "aplicaciones": prev["aplicaciones"] + 1,
                                     "fecha": date.today().isoformat()}
        marca = "  ← discrimina poco, revisar" if disc < 0.20 else ""
        print(f"  {c}: p={p:.2f} (n={n}) estimada {it['dificultad']} → medida {sugerida(p)}{marca}")
        if aplicar and n >= MIN_N and it["dificultad"] != sugerida(p):
            ant = it["dificultad"]
            it["dificultad"] = sugerida(p)
            it["dificultad_revision"] = {"estado": "medida", "criterio": f"p={p:.2f} con {n} respuestas",
                                         "fecha": date.today().isoformat(), "anterior": ant}
    for p, d in archivos.items():
        with open(p, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
            f.write("\n")


if __name__ == "__main__":
    main()
