# Formato para la aplicación (etapa 1)

Los contenidos siguen escritos en LaTeX en `contenido/` (es la fuente de los PDF). Para la app se **exportan** aparte;
nada de esto cambia los archivos de contenido.

## Cómo se genera

```
python3 herramientas/web/exportar_app.py            # escribe salida/app/{algebra,numeros}.json, formulas.json, resumen.json
node herramientas/web/revisar_katex.js salida/app/formulas.json <node_modules con katex>   # debe dar 0 errores
```

## Qué trae cada ejercicio

| Campo | Contenido |
|---|---|
| `instruccion`, `enunciado`, `solucion` | HTML; fórmulas entre `\( \)` y `\[ \]` para KaTeX, con las macros de `herramientas/web/macros_katex.json`. Un `$` en el texto es un peso. Las figuras van como `<figure data-fig="CÓDIGO">` (el SVG está en `figuras/CÓDIGO.svg`). |
| `correccion` | `automatica` o `con_pauta`. |
| `respuesta` | Solo si es automática: `partes` (una o más), `unidad` opcional y `forma_exigida` cuando el enunciado pide una forma (simplifica, amplifica, notación científica, forma binomial…): la app debe revisar la forma escrita y no solo el valor. |
| `motivo_pauta` | Solo si es con pauta: por qué no se corrige sola. |

Cada parte tiene `tex` (la respuesta en LaTeX) y `tipo`: `entero`, `decimal`, `fraccion`, `numero`, `raiz`,
`porcentaje`, `dinero`, `complejo` (con `re` e `im`), `par`, `lista`, `conjunto`, `intervalo`, `desigualdad`,
`relacion` (<, > o =), `vf`, `opcion` (respuesta corta en palabras), `dos_valores` (±, con `valores`) o `expresion`.
Las numéricas traen `valor` y, si la solución usa ≈ o el enunciado pide aproximar, `tolerancia`. Si la respuesta
venía como `x=…`, la parte trae `incognita`.

## Ids congelados (regla 13 del validador)

`curriculo/huellas.json` guarda una huella de cada ejercicio e ítem aprobado. Si un generador cambia algo aprobado,
el validador da error. Para cambiarlo a propósito: `python3 herramientas/huellas.py --liberar ID`. Los scripts
`aplicar_aprobacion_*.py` congelan solos lo que se aprueba.

## Cómo se decide la respuesta

`herramientas/web/respuesta.py`: en Álgebra cada `\ro{…}` es una parte; en Números, la última fórmula de la
solución (lo que sigue al último = o ≈). Es con pauta si el enunciado pide justificar, explicar, representar, comparar
o dar un ejemplo, si la respuesta es una frase o si la solución es una figura.
