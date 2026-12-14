# PAES · material de la pestaña PAES

Esta carpeta guarda todo lo de la pestaña **PAES** del diseñador, separado del generador de guías.
Los problemas PAES son de otro tipo y no se mezclan con las guías de problemas tipo.

- `clases/comun/`: estilo y motor compartidos de las presentaciones (navegación, recta numérica, preguntas).
- `clases/00-unidad-0/`: presentaciones interactivas de la unidad 0 de conceptos básicos (clases 0.1 a 0.5).
- `clases/`: una carpeta por clase de la secuencia de preparación PAES M1 (temario DEMRE).
  - `01-numeros-enteros/tema1-recta-orden-valor-absoluto.html`: presentación interactiva del tema 1
    (recta numérica, orden y valor absoluto). Se abre en cualquier navegador; se avanza con flechas o deslizando.

Temas pendientes de la clase 1: adición y sustracción; multiplicación y división; operatoria combinada; problemas en contexto.

- `guias/`: recetas de las guías de teoría y ejercicios de cada clase de la unidad 0, armadas con el banco revisado
  del generador. Es una sola guía para el estudiante, con las soluciones al final. Se arman con
  `python3 paes/guias/armar_guias_paes.py`, que deja el PDF y una página HTML imprimible en `salida/paes/`
  (nada de eso va a Git; en el diseñador se publica la página HTML, porque el visor no abre PDF).

## Ejercitación de la unidad 0

`ejercitacion/` tiene 20 preguntas tipo PAES (alternativas, dificultad media y alta) para cada clase de la unidad 0,
con retroalimentación que explica cada error. Las preguntas están en `ejercitacion/preguntas/c01.py` a `c05.py`; cada
clave y cada distractor se comprueban por código al correr `python3 paes/ejercitacion/armar_ejercitacion.py`, que
rehace las páginas `clase-0-X.html`. El motor está en `ejercitacion/comun/`. Al terminar con 12 o más correctas, la
clase queda marcada como hecha en la pestaña PAES.
