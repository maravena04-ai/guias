"""revisar_plantillas.py · Prueba cada plantilla de r30 con varios números y avisa errores (antes de correr ampliar_r30.py).

Uso: python3 herramientas/fabricas/ampliacion/r30/revisar_plantillas.py [módulo ...]"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import glob
import importlib
import os
import random
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, os.path.dirname(AQUI)]
mods = sys.argv[1:] or [os.path.basename(f)[:-3] for f in glob.glob(os.path.join(AQUI, "[bm][0-9]_*.py"))]
malos = 0
for m in sorted(mods):
    mod = importlib.import_module(m)
    for sub, d in mod.PLANTILLAS.items():
        for tipo, lst in d.items():
            for p in lst:
                nombre = f"{m}:{sub}:{getattr(p, '__name__', p)}"
                problemas = set()
                ok = 0
                for k in range(40):
                    try:
                        x = p(random.Random(k))
                    except Exception as ex:  # noqa: BLE001
                        problemas.add(f"excepción {type(ex).__name__}: {ex}")
                        continue
                    if not x:
                        continue
                    ok += 1
                    if tipo == "sm":
                        errs = [e for _, e in x["distractores"]]
                        if len(set(errs)) < 3:
                            problemas.add(f"errores repetidos: {errs}")
                        if not x.get("resolucion"):
                            problemas.add("sin resolución")
                    textos = " ".join(str(v) for v in x.values() if isinstance(v, str))
                    if textos.count("{") != textos.count("}"):
                        problemas.add("llaves desbalanceadas")
                    if (textos.count("$") - textos.count("\\$")) % 2:
                        problemas.add("cantidad impar de $")
                    if re.search(r"\\ro\{[^}]*\$[^}]*\}", textos) and False:
                        problemas.add("posible $ dentro de \\ro")
                if ok == 0:
                    problemas.add("nunca produce nada")
                for pr in problemas:
                    malos += 1
                    print(nombre, "->", pr[:200])
print("problemas:", malos)
