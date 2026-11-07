#!/bin/sh
# Regenera los documentos completos de 7° y los compara con una copia de referencia (carpeta $1).
python3 herramientas/armar_guia.py nivel 7B >/dev/null && for f in "$1"/*.tex; do cmp -s "$f" "salida/7B/$(basename "$f")" || echo "CAMBIÓ $(basename "$f")"; done; echo "comparación terminada"
