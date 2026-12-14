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

## Evaluación de las guías teórico-prácticas por eje (14-12-2026)

Igual que en 8°: una guía por eje (Números, Álgebra, Geometría, Datos y azar), armada con el tipo de receta del
generador web (todos los subtemas 1M del eje, 6 ejercicios por subtema, dificultad B-M-A, dos columnas, semilla 1).
Recetas: `recetas/guia_tp_1M_<eje>.json`. Se evaluó con las revisiones automáticas (orden de dificultad, pares casi
iguales, ejercicios de razonamiento, ejemplos con comprobación, figuras, texto extraído del PDF) y lectura de
páginas de muestra; no fue una lectura completa página por página.

| Guía | Páginas | Ejercicios | Razonamiento | Ejemplos con comprobación (antes → después) | Nota (antes → después) |
|---|---|---|---|---|---|
| Números | 52 | 120 | 30 | 3 → 21 | 8,8 → 9,2 |
| Álgebra | 113 | 196 | 55 | 4 → 35 | 8,6 → 9,1 |
| Geometría | 75 | 112 | 36 | 2 → 19 | 8,7 → 9,0 |
| Datos y azar | 69 | 114 | 33 | 1 → 16 | 8,6 → 9,0 |

Lo que más bajaba la nota: casi ningún ejemplo resuelto traía comprobación (en 8° ya se había resuelto),
productos notables salía después de factorización, y en Datos salían seguidos ejercicios del mismo molde
(«¿cuántos puntos de la nube…?», «construye la nube…», percentil de la tabla).

Cambios:

- `teoria_ampliada.json` de 1M: campo `comprobacion` en el primer ejemplo de 83 subtemas (los 3 restantes son
  conceptuales). La teoría no está protegida por huellas.
- `curriculo/algebra.json`: productos notables antes de factorización (solo se reordenó la lista).
- Datos 1M: campo `molde` en 55 ejercicios del mismo molde, para que el motor no los junte. El campo no forma parte
  de la huella, así que el texto aprobado no cambia.
- Receta de Datos: excluye `1M-EST-PROB-E273`, casi igual a `E071`.

Para marcelo (aprobado, sin cambios):

- `1M-EST-DOS-E033`, `E154`, `E160` y `E161`: la solución dice «$1$ puntos».
- Miles sin separador en las figuras de sistemas (`1M-ALG-SIST-J055` a `J059`, ejes con «20000») y en
  `1M-GEO-SEM-E323` («54000 cm³») y `1M-NUM-POT-E067` («100000»), además de los ya anotados arriba.
- Geometría trae figura en 33 de 112 preguntas (29 %) y la regla 18 pide entre 40 y 60 %; faltan preguntas con
  figura en el banco de homotecia y semejanza.
- `1M-ALG-PNOT-07` y `1M-GEO-CONO-04` tienen 5 ejercicios disponibles de los 6 que pide la receta.
