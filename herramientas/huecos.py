"""Detector de huecos al pie de página en un PDF ya generado.

Uso:  python3 herramientas/huecos.py archivo.pdf [más.pdf ...] [--min 4]

Para cada página mide el blanco que queda entre el último contenido y el pie (sin contar el número de página)
y lista las páginas con más de --min cm (4 por defecto). La última página y las que van antes de una sección
que siempre empieza en página nueva (Ponte a prueba, Hoja de respuestas, Solucionario) se marcan como «esperado».
Sirve para revisar el generador con muchas guías de una vez: ningún hueco debería quedar sin explicación.
"""
import os
import subprocess
import sys
import tempfile

from PIL import Image

DPI = 30
CM = DPI / 2.54
NUEVA = ("Ponte a prueba", "Hoja de respuestas", "Solucionario", "Pauta", "Respuestas")


def _texto(pdf, p):
    r = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), "-layout", pdf, "-"], stdout=subprocess.PIPE)
    return r.stdout.decode(errors="ignore")


def huecos(pdf, minimo=4.0):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["pdftoppm", "-r", str(DPI), "-gray", "-png", pdf, os.path.join(d, "p")], check=True)
        fs = sorted(os.listdir(d), key=lambda f: int(f.split("-")[1].split(".")[0]))
        res = []
        for i, f in enumerate(fs, 1):
            im = Image.open(os.path.join(d, f)).convert("L")
            w, h = im.size
            px = im.load()
            pie = h - int(2.4 * CM)  # zona del número de página
            ultimo = 0
            for y in range(int(2.8 * CM), pie):
                if any(px[x, y] < 235 for x in range(int(1.2 * CM), w - int(1.2 * CM), 2)):
                    ultimo = y
            res.append((i, (pie - ultimo) / CM))
    out = []
    for i, gap in res:
        if gap < minimo:
            continue
        sig = _texto(pdf, i + 1).strip()[:400] if i < len(res) else ""
        esperado = i == len(res) or any(n in sig.split("\n", 3)[-1][:200] or n in sig[:250] for n in NUEVA)
        out.append((i, round(gap, 1), esperado))
    return len(res), out


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    minimo = float(sys.argv[sys.argv.index("--min") + 1]) if "--min" in sys.argv else 4.0
    a = [x for x in a if x != str(minimo) and not x.replace(".", "").isdigit()]
    malos = 0
    for pdf in a:
        n, out = huecos(pdf, minimo)
        sin = [x for x in out if not x[2]]
        malos += len(sin)
        print(f"{os.path.basename(pdf)}: {n} páginas; huecos > {minimo} cm sin explicación: "
              + (", ".join(f"p{i} ({g} cm)" for i, g, _ in sin) or "ninguno")
              + ("" if not [x for x in out if x[2]] else
                 "  · esperados: " + ", ".join(f"p{i} ({g} cm)" for i, g, e in out if e)))
    sys.exit(1 if malos else 0)


if __name__ == "__main__":
    main()
