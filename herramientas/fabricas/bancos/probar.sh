#!/bin/bash
# Uso: bash herramientas/fabricas/bancos/probar.sh modulo CODIGO
# Convierte cadenas a crudas, aplica el módulo al banco y compila el PDF del banco de ítems.
set -e
cd "$(dirname "$0")/../../.."
B=herramientas/fabricas/bancos
python3 $B/crudas.py $B/$1.py >/dev/null
python3 -W error::SyntaxWarning $B/aplicar.py $1
if timeout 300 python3 herramientas/armar_guia.py items $2 --pdf 2>&1 | grep -qi "falló"; then echo "PDF FALLÓ"; exit 1; else echo "PDF ok"; fi
