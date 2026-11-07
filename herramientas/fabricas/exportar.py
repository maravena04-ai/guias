"""exportar.py · Guarda el contenido completo de cada documento generado (texto, soluciones, alternativas)
en ../../salida/fabricas/crudo/<nombre>.json. Lo lee herramientas/migracion/migrar.py para producir los
JSON de contenido/. Es la exportación de las tareas 2.1 a 2.3 del plan de mejoras."""
import json
import os

CRUDO = "../../salida/fabricas/crudo"


def exportar_crudo(nombre, tipo, datos):
    os.makedirs(CRUDO, exist_ok=True)
    with open(os.path.join(CRUDO, nombre + ".json"), "w") as f:
        json.dump(dict(nombre=nombre, tipo=tipo, datos=datos), f, ensure_ascii=False, indent=1)
