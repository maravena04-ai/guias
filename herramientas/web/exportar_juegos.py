#!/usr/bin/env python3
"""Exporta los ítems de selección múltiple para los juegos (duelo y sala de juegos) (web/juegos/).

Lee la exportación de la app (salida/app/<eje>.json, que escribe exportar_app.py) y escribe:

  web/juegos/datos/indice.json        niveles -> contenidos (eje, título, cantidad de ítems)
  web/juegos/datos/items_<NIVEL>.json  una lista de ítems por nivel, uno por línea
  web/juegos/fig/<CÓDIGO>.svg          las figuras que usan esos ítems

No crea contenido: solo copia ítems que ya existen y están verificados.

Uso:
    python3 herramientas/web/exportar_app.py
    python3 herramientas/web/exportar_duelo.py
"""
import json
import re
import shutil
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
APP = RAIZ / "salida" / "app"
DESTINO = RAIZ / "web" / "juegos"
EJES = [("numeros", "Números"), ("algebra", "Álgebra"), ("geometria", "Geometría"), ("datos", "Datos y azar")]
NIVELES = ["7B", "8B", "1M", "2M", "3M", "4M"]
FIG = re.compile(r'<figure data-fig="([A-Za-z0-9_.-]+)"></figure>')


def con_figura(html, usadas):
    def cambiar(m):
        usadas.add(m.group(1))
        return f'<figure><img src="fig/{m.group(1)}.svg" alt="Figura"></figure>'
    return FIG.sub(cambiar, html)


def main():
    if not (APP / "algebra.json").exists():
        raise SystemExit("Falta salida/app/: corre antes herramientas/web/exportar_app.py")
    datos = DESTINO / "datos"
    datos.mkdir(parents=True, exist_ok=True)
    indice = {nivel: [] for nivel in NIVELES}
    items = {nivel: [] for nivel in NIVELES}
    usadas = set()
    for eje, nombre_eje in EJES:
        exportado = json.loads((APP / f"{eje}.json").read_text(encoding="utf-8"))
        for c in exportado["contenidos"]:
            sm = [i for i in c["items"] if i["tipo"] == "seleccion_multiple" and i.get("verificado")
                  and len(i["alternativas"]) == 4 and i.get("clave") in "ABCD"]
            if not sm:
                continue
            indice[c["nivel"]].append({"id": c["id"], "eje": nombre_eje, "titulo": c["titulo"], "n": len(sm)})
            for i in sm:
                items[c["nivel"]].append({
                    "id": i["id"],
                    "c": c["id"],
                    "s": i["subtema"],
                    "d": i["dificultad"],
                    "e": con_figura(i["enunciado"], usadas),
                    "a": [con_figura(a, usadas) for a in i["alternativas"]],
                    "k": "ABCD".index(i["clave"]),
                })
    for nivel, lista in items.items():
        texto = "[\n" + ",\n".join(json.dumps(i, ensure_ascii=False) for i in lista) + "\n]\n"
        (datos / f"items_{nivel}.json").write_text(texto, encoding="utf-8")
    (datos / "indice.json").write_text(json.dumps(indice, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    figdir = DESTINO / "fig"
    if figdir.exists():
        shutil.rmtree(figdir)
    figdir.mkdir()
    for codigo in sorted(usadas):
        shutil.copy(RAIZ / "figuras" / f"{codigo}.svg", figdir / f"{codigo}.svg")
    total = sum(len(v) for v in items.values())
    print(f"{total} ítems en {sum(len(v) for v in indice.values())} contenidos; {len(usadas)} figuras")


if __name__ == "__main__":
    main()
