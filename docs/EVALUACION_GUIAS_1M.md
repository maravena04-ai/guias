# Evaluación de las guías de 1° medio

## Revisión completa del nivel (14-12-2026)

Todo el contenido de 1° medio está aprobado o protegido por huellas (3.724 ejercicios y 2.426 ítems; 8 ítems
rechazados, que no salen en las guías). Por la regla de huellas no se cambió ningún texto: se revisó y se dejan
aquí los hallazgos para marcelo.

- **Compilación:** `armar_guia.py nivel 1M --pdf` arma las 48 guías (fichas teórico-prácticas, bancos de
  ejercitación e ítems de alternativas) sin errores de LaTeX.
- **Claves:** se recalcularon con `sympy` las claves de selección múltiple que se pueden verificar. No apareció
  ninguna clave incorrecta: los avisos fueron de preguntas de notación científica (donde $16\cdot10^7$ no es
  respuesta válida aunque valga lo mismo) o de expresiones que la verificación no sabe leer.
- **Para marcelo, solo forma:**
  - «$1$ unidades» o «$1$ pasos» en `1M-ALG-RECTA-E008`, `1M-EST-PROB-E080` y `E255`.
  - Miles sin `{.}` en `1M-ALG-SIST-E072`, `E076`, `E306` a `E308` y `1M-NUM-POT-E032`, `E083`, `E085`,
    `E092`, `E303`, `E304`, `E363`, `E364`.
  - Varios ítems aprobados escriben los miles con punto simple (`$2.601$`); se ve bien, pero no sigue la
    convención `{.}` del resto del banco.
