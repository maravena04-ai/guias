"""planificacion.py · Arma todas las guías de una planificación (la receta que entrega el formulario docente).

Recibe {"planificacion": [receta, receta, ...]} (o una sola receta) y genera cada guía en orden, en versión estudiante y
docente. Con excluir_vistos, lo que ya salió en una clase no se repite en las siguientes (base del "sin repetir" de la
cuenta: la plataforma guardará esos ids por usuario). Junta además todas las versiones del estudiante en un solo PDF.
Uso (desde la raíz):  python3 herramientas/planificacion.py <receta.json> <carpeta_salida>"""
import json
import os
import re
import subprocess
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armar_guia as A  # noqa: E402

LOGO = os.path.join(A.RAIZ, "plantillas", "logo_ejemplo.png")


def _slug(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "_", t).strip("_")[:60]


def main(entrada, carpeta):
    d = json.load(open(entrada, encoding="utf-8"))
    recetas = d["planificacion"] if "planificacion" in d else [d]
    usados, pdfs = set(), []
    os.makedirs(carpeta, exist_ok=True)
    for i, r in enumerate(recetas, 1):
        r = dict(r, semilla=r.get("semilla", i))
        r["hoja"] = dict(r.get("hoja") or {}, logo=(r.get("hoja") or {}).get("logo") or LOGO)
        if r.pop("excluir_vistos", False):
            r["excluir"] = sorted(set(r.get("excluir", [])) | usados)
        _, _, sel = A.armar(r)
        usados |= {x["id"] for k in ("sm", "vf", "tp", "ej") for x in sel[k]}
        base = f"{i:02d}_{_slug(r['titulo'])}"
        A.escribir(base + "_docente", A.tex_receta(r, True), True, carpeta)
        A.escribir(base + "_estudiante", A.tex_receta(r, False), True, carpeta)
        pdfs.append(os.path.join(carpeta, base + "_estudiante.pdf"))
        print(f"  {r['titulo']}: {sum(len(sel[k]) for k in sel)} preguntas")
    if len(pdfs) > 1:
        subprocess.run(["pdfunite", *pdfs, os.path.join(carpeta, "planificacion_completa_estudiante.pdf")], check=True)
    print(f"{len(usados)} ejercicios e ítems distintos, ninguno repetido")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
