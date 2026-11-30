"""Vista previa del generador web: páginas reales de una guía de muestra para cada combinación de opciones.

Arma la teórico-práctica de muestra (recetas/plataforma/teorico_practica_{carta,oficio}.json) con cada disposición
(dos columnas o a todo el ancho) y cada espacio para responder (suficiente, optimizado o solo enunciados), toma la
página donde empiezan los ejercicios y la siguiente, y las guarda como JPEG en const PREV de
web/prototipo/generador.html con la clave tp_<papel>_<disposicion>_<espacio>-<n>. También renueva las páginas 1 y 2
de la muestra (teorico_practica_<papel>-1 y -2). actualizar_conteos_generador.py conserva estas imágenes.

Uso (desde la raíz; necesita pdflatex y pdftoppm): python3 herramientas/web/previas_generador.py
"""
import base64
import io
import json
import os
import re
import subprocess
import sys
import tempfile

from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HTML = os.path.join(RAIZ, "web", "prototipo", "generador.html")
DISP = ("dos_columnas", "una_columna")
ESP = ("suficiente", "optimizado", "solo_enunciados")


def jpeg(png):
    im = Image.open(png).convert("RGB")
    im.thumbnail((766, 1200))
    b = io.BytesIO()
    im.save(b, "JPEG", quality=72, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


def paginas(pdf, tmp, nombre):
    """PNG de las páginas 1 y 2 y de la página donde empiezan los ejercicios y la siguiente."""
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
    ini = next(p for p in range(1, n + 1) if "Ejercicios" in subprocess.run(
        ["pdftotext", "-f", str(p), "-l", str(p), pdf, "-"], capture_output=True, text=True).stdout)
    out = {}
    for clave, p in (("p1", 1), ("p2", 2), ("e1", ini), ("e2", min(ini + 1, n))):
        base = os.path.join(tmp, f"{nombre}_{clave}")
        subprocess.run(["pdftoppm", "-r", "90", "-png", "-singlefile", "-f", str(p), "-l", str(p), pdf, base], check=True)
        out[clave] = base + ".png"
    return out


def main():
    html = open(HTML, encoding="utf-8").read()
    m = re.search(r"^const PREV = (.*);$", html, flags=re.M)
    prev = json.loads(m.group(1))
    tmp = tempfile.mkdtemp()
    for papel in ("carta", "oficio"):
        r = json.load(open(os.path.join(RAIZ, "recetas", "plataforma", f"teorico_practica_{papel}.json"), encoding="utf-8"))
        for disp in DISP:
            for esp in ESP:
                nombre = f"previa_{papel}_{disp}_{esp}"
                ruta = os.path.join(tmp, nombre + ".json")
                rr = dict(r, nombre=nombre, disposicion=disp, espacio=esp,
                          hoja=dict(r["hoja"], logo=os.path.join(RAIZ, "plantillas", "logo_ejemplo.png")))
                json.dump(rr, open(ruta, "w", encoding="utf-8"), ensure_ascii=False)
                subprocess.run([sys.executable, os.path.join(RAIZ, "herramientas", "armar_guia.py"), "receta", ruta, "--pdf"],
                               cwd=RAIZ, check=True, stdout=subprocess.DEVNULL)
                pg = paginas(os.path.join(RAIZ, "salida", "guias", nombre + "_estudiante.pdf"), tmp, nombre)
                prev[f"tp_{papel}_{disp}_{esp}-1"] = jpeg(pg["e1"])
                prev[f"tp_{papel}_{disp}_{esp}-2"] = jpeg(pg["e2"])
                if disp == "dos_columnas" and esp == "suficiente":
                    prev[f"teorico_practica_{papel}-1"] = jpeg(pg["p1"])
                    prev[f"teorico_practica_{papel}-2"] = jpeg(pg["p2"])
                print("·", nombre)
    for k in [k for k in prev if re.match(r"teorico_practica_(carta|oficio)-[34]$", k)]:
        del prev[k]  # páginas de ejercicios antiguas: ahora salen de cada combinación de opciones
    nuevo = json.dumps(prev, separators=(",", ":"))
    html = html[:m.start(1)] + nuevo + html[m.end(1):]
    open(HTML, "w", encoding="utf-8").write(html)
    print(f"{len(prev)} imágenes en la vista previa")


if __name__ == "__main__":
    main()
