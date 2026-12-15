"""Arma las guías PAES de la unidad 0: una sola versión para el estudiante con las soluciones al final.

Uso (desde la raíz del repositorio):
    python3 paes/guias/armar_guias_paes.py [carpeta_salida]

Para cada receta guia-clase-*.json: arma la guía con el generador (versión estudiante y docente),
toma el solucionario de la versión docente y lo pega al final de la del estudiante. Deja en la
carpeta de salida (por defecto salida/paes/) el PDF y una página HTML imprimible para el diseñador.
Nada de esto va a Git.
"""
import base64, glob, os, subprocess, sys, tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SAL = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(RAIZ, "salida", "paes")
os.makedirs(SAL, exist_ok=True)

def paginas(pdf):
    out = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout
    return int(next(l.split()[-1] for l in out.splitlines() if l.startswith("Pages")))

for receta in sorted(glob.glob(os.path.join(RAIZ, "paes", "guias", os.environ.get("GUIAS_PAES", "guia-clase-*.json")))):
    nombre = os.path.basename(receta)[:-5]
    subprocess.run([sys.executable, "herramientas/armar_guia.py", "receta", receta, "--pdf"], cwd=RAIZ, check=True,
                   stdout=subprocess.DEVNULL)
    est = os.path.join(RAIZ, "salida", "guias", nombre + "_estudiante.pdf")
    doc = os.path.join(RAIZ, "salida", "guias", nombre + "_docente.pdf")
    n = paginas(doc)
    desde = next(p for p in range(1, n + 1) if "Solucionario" in subprocess.run(
        ["pdftotext", "-f", str(p), "-l", str(p), doc, "-"], capture_output=True, text=True).stdout)
    tmp = tempfile.mkdtemp()
    subprocess.run(["pdfseparate", "-f", str(desde), "-l", str(n), doc, tmp + "/s%03d.pdf"], check=True)
    pdf = os.path.join(SAL, nombre + ".pdf")
    subprocess.run(["pdfunite", est, *sorted(glob.glob(tmp + "/s*.pdf")), pdf], check=True)
    subprocess.run(["pdftoppm", "-r", "110", "-jpeg", "-jpegopt", "quality=78", pdf, tmp + "/p"], check=True)
    imgs = "".join(f'<img src="data:image/jpeg;base64,{base64.b64encode(open(f, "rb").read()).decode()}" alt="Página {i + 1}">'
                   for i, f in enumerate(sorted(glob.glob(tmp + "/p*.jpg"))))
    titulo = "Guía · Clase " + nombre.split("-clase-")[1].replace("-", ".")
    num = nombre.split("-clase-")[1]
    idx = int(num[2:]) - 1 if num.startswith("0-") else int(num) + 4  # posición de la clase en la pestaña PAES
    html = f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{titulo}</title>
<style>body{{margin:0;background:#E9EDF4;font-family:system-ui,sans-serif}}.bar{{position:sticky;top:0;display:flex;gap:12px;align-items:center;justify-content:space-between;padding:10px 16px;background:#13306B;color:#fff}}
.bar button{{font:inherit;font-weight:600;border:0;border-radius:999px;padding:8px 18px;background:#2DD4BF;color:#04231F;cursor:pointer}}
img{{display:block;width:100%;max-width:850px;margin:18px auto;background:#fff;box-shadow:0 2px 12px rgba(0,0,0,.18)}}
@media print{{.bar,.volver{{display:none}}body{{background:#fff}}img{{margin:0 auto;box-shadow:none;max-width:100%;page-break-after:always}}@page{{margin:0}}}}</style></head>
<body><div class="bar"><a href="../../index.html#paes-{idx}" style="color:#fff;font-weight:600;text-decoration:none;white-space:nowrap">← Volver</a><span>{titulo}</span><button onclick="window.print()">Imprimir o guardar PDF</button></div>{imgs}</body></html>'''
    open(os.path.join(SAL, nombre + ".html"), "w", encoding="utf-8").write(html)
    print(nombre, paginas(pdf), "páginas (soluciones desde la página", str(paginas(est) + 1) + ")")
