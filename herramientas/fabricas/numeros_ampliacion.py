"""numeros_ampliacion.py · Amplía los bancos de ejercicios de Números (7° básico a 4° medio).

Usa el mismo motor que Álgebra (algebra_ampliacion.ampliar): completa cada subtema hasta el mínimo por
dificultad (B 5, M 6, A 4), sigue hasta 210 ejercicios por contenido y corrige la mezcla 35/45/20. Los
ejercicios nuevos van al final del banco, marcados con "origen": "ampliacion", y la respuesta se calcula.
Es idempotente: si se vuelve a ejecutar, primero quita lo que agregó. Va después de las fábricas de Números.

Uso (desde la raíz):  python3 herramientas/fabricas/numeros_ampliacion.py [COD ...]"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_ampliacion import ampliar  # noqa: E402


def specs():
    import importlib
    todo = {}
    for nombre in ("nam_7b", "nam_8b", "nam_1m", "nam_2m", "nam_34"):
        if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), nombre + ".py")):
            todo.update(importlib.import_module(nombre).SPECS)
    return todo


if __name__ == "__main__":
    TODO = specs()
    pedidos = sys.argv[1:] or list(TODO)
    total = 0
    for cod in pedidos:
        total += ampliar(cod, TODO[cod](), catalogo="numeros", habilidad=False)
    print("Total agregado:", total)
