# Migración de 8° básico a 4° medio · estado y propuesta

Rama `feature/migrar-niveles` (sale de `feature/fase6-correcciones`). Mismo método que 7°: catálogo = subtemas de la
ficha, cada sección del banco va a un subtema y una actividad, el contenido queda en `contenido/numeros/<NIVEL>/`.

## Hecho

| Contenido | Subtemas | Ejercicios | Ítems | Asignados por parecido (revisar) | Subtemas sin ejercicios |
|---|---|---|---|---|---|
| 8B-NUM-ENT | 13 | 100 (banco a mano) | 58 | 0 (reglas por palabras clave) | 0 |
| 8B-NUM-RAC | 8 | 152 | 58 | 20 | 0 |
| 8B-NUM-POT | 11 | 150 | 58 | 102 | 0 |
| 8B-NUM-RAIZ | 12 | 150 | 58 | 22 | 1 |
| 8B-NUM-PORC | 12 | 150 | 58 | 34 | 0 |
| 1M-NUM-RAC | 7 | 147 | 58 | 14 | 0 |
| 1M-NUM-POT | 13 | 150 | 58 | 54 | 4 |
| 2M-NUM-REAL | 13 | 150 | 58 | 8 | 0 |
| 2M-NUM-RAIZ | 13 | 150 | 58 | 36 | 0 |
| 2M-NUM-POT | 11 | 150 | 58 | 62 | 2 |
| 2M-NUM-LOG | 12 | 150 | 58 | 26 | 1 |
| 3M-NUM-COMP | 14 | 150 | 58 | 48 | 0 |
| 4M-NUM-FIN | 14 | 150 | 58 | 18 | 0 |

Comprobaciones:
- `validar.py`: 0 errores en los 18 contenidos.
- Los 51 documentos que existían en las fábricas para estos niveles (13 fichas, 12 bancos, 26 de ítems) salen
  idénticos desde los JSON (`comparar_niveles.py`; en las fichas se ignoran las líneas de comentario `%%DEST:`).
- Los documentos de 7° no cambiaron (`comparar_7B.sh`).

## Propuesta para revisión docente (no bloquea)

1. **Catálogo de subtemas**: igual a los subtemas de cada ficha (tablas en `PROPUESTA_<NIVEL>_tablas.md`).
2. **Secciones con un solo subtema**: asignadas a mano por el título de la sección (`propuesta_mapeo_niveles.py`).
3. **Secciones mezcladas** ("Verdadero o falso", "Número que falta", "Detecta y corrige el error", "Más propiedades"…):
   cada ejercicio se asignó al subtema cuya teoría más se le parece, más reglas de forma (potencias: igual base vs igual
   exponente; raíces: multiplicación vs división). Quedan con `"metodo": "parecido"` en `mapeo_<NIVEL>.json`.
   8B-NUM-POT es el que más tiene (102).
4. **"Verdadero o falso" de los bancos** quedó como actividad `practica`, porque VF no está en la lista cerrada de
   actividades (los VF de los ítems sí son tipo `verdadero_falso`). Alternativa: agregar una actividad nueva.
5. **Ecuaciones** (1M-RAC "Ecuaciones con números racionales", 1M-POT "Ecuaciones exponenciales simples") no tienen
   subtema propio en la ficha; se asignaron a "Operaciones combinadas" / "Reducción de expresiones con potencias".
6. **Banco a mano de 8° enteros** (`legado/bancos_a_mano/banco_8b_enteros_docente.tex`): 100 ejercicios, subtema por
   palabras clave y dificultad por posición (40 % B, 40 % M, 20 % A), `verificado: false`. Es un banco nuevo: no hay
   documento anterior con qué compararlo.
7. **Banco a mano de 1° medio enteros** sigue en `legado/` (decisión 1.6 pendiente: no hay contenido de enteros en 1M).
8. Comandos LaTeX agregados a la lista permitida: `\bar`, `\varphi`, `\Delta`, `\varnothing`, `\ell`, `\Omega`, `\fbox`,
   el entorno `cases` (todos existen en KaTeX) y los propios `\fp`, `\fn` (fichas de colores) y `\definicion`.
   `\fp`/`\fn` aparecen en una instrucción de 8° enteros; en la web habría que convertirlos en figura.

## Pendiente (igual que en 7°, tareas de la Fase 6)

- Instrucciones: todos los ejercicios nuevos tienen `instruccion: ""` y conservan `instruccion_original` (aviso regla 11).
  Las escribe o aprueba el docente.
- Soluciones de los ejercicios de las fichas que no tienen solución: no se calcularon todavía para estos niveles.
- Revisión del mapeo: se corrige en `mapeo_<NIVEL>.json` y se rehace con `migrar.py <NIVEL> --forzar`
  (solo mientras no haya correcciones hechas directamente en los JSON de `contenido/`).

## Cómo se rehace

```
python3 herramientas/migracion/propuesta_mapeo_niveles.py 8B        # solo si no existe mapeo_8B.json
python3 herramientas/migracion/migrar.py 8B [--forzar]
python3 herramientas/migracion/migrar_banco_a_mano_8B.py [--forzar]
python3 herramientas/figuras_svg.py && python3 herramientas/validar.py
python3 herramientas/armar_guia.py nivel 8B && python3 herramientas/migracion/comparar_niveles.py 8B
python3 herramientas/migracion/informe_propuesta.py 8B
```
