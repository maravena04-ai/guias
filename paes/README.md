# PAES · material de la pestaña PAES

Esta carpeta guarda todo lo de la pestaña **PAES** del diseñador, separado del generador de guías.
Los problemas PAES son de otro tipo y no se mezclan con las guías de problemas tipo.

- `clases/comun/`: estilo y motor compartidos de las presentaciones (navegación, recta numérica, preguntas).
- `clases/00-unidad-0/`: presentaciones interactivas de la unidad 0 de conceptos básicos (clases 0.1 a 0.5).
- `clases/`: una carpeta por clase de la secuencia de preparación PAES M1 (temario DEMRE).
  - `01-numeros-enteros/tema1-recta-orden-valor-absoluto.html`: presentación interactiva del tema 1
    (recta numérica, orden y valor absoluto). Se abre en cualquier navegador; se avanza con flechas o deslizando.

Temas pendientes de la clase 1: adición y sustracción; multiplicación y división; operatoria combinada; problemas en contexto.

- `guias/`: recetas de las guías de teoría y ejercicios de cada clase, armadas con el banco revisado del generador
  (versión estudiante y docente con solucionario). Los PDF no van a Git: se generan con
  `python3 herramientas/armar_guia.py receta paes/guias/guia-clase-0-1.json --pdf` y quedan en `salida/guias/`. En el diseñador se publican como páginas HTML con las hojas en imagen y un botón para imprimir, porque el visor no abre PDF.
