# Planes y límites de descarga (propuesta, 22-11-2026)

Copia del documento que estaba en claude.ai («Planes y límites de descarga»). Es una **propuesta por cerrar**:
la plataforma todavía no tiene cuentas, pagos ni servidor de PDF.

Reglas ya decididas: nadie descarga el banco completo (tampoco Colegio), solo se entregan PDF (nunca LaTeX ni
ejercicios sueltos), el docente edita dentro de la plataforma y todos los planes tienen límites.

## 1. Planes

|  | Gratis | Docente | Docente Pro | Colegio |
| --- | --- | --- | --- | --- |
| Precio | $0 | $8.990/mes o $59.990/año | $13.990/mes o $99.990/año | Desde $350.000/año (hasta 10 docentes) + $30.000/año por docente adicional |
| Documentos al mes | 3 | 15 | 40 | 30 por docente, en bolsa compartida |
| Tope diario | 1 | 5 | 8 | 8 por docente |
| Ejercicios por documento (máx.) | 10 | 25 | 30 | 30 |
| Contenido | Solo versión estudiante, con marca de agua | Estudiante + solucionario | Todo lo de Docente + versiones A/B/C + 2 planificaciones/mes | Todo lo de Pro + logo del colegio + panel de uso |
| Pago | — | Tarjeta | Tarjeta | Contrato anual con factura |

## 2. Qué cuenta como una descarga

- **Un documento = una descarga.** Una guía o prueba generada consume 1 cupo, e incluye su versión estudiante y su solucionario.
- **Versiones A/B/C** de la misma prueba cuentan como 1.
- **Volver a descargar** el mismo documento (sin cambios) durante 30 días es gratis. Si se edita y se cambian ejercicios, es un documento nuevo.
- **Planificaciones** (Pro) tienen su propio cupo de 2 al mes y no consumen documentos.
- **Los cupos no se acumulan.** El plan anual entrega el mismo cupo mensual.
- **Paquete extra:** 10 documentos por $3.990, máximo 2 paquetes al mes, vencen a los 60 días. El tope diario sigue rigiendo.
- **Cada PDF lleva** el nombre del docente y del colegio en el pie de página.

## 3. Cómo se hacen cumplir los límites

### 3.1 Requisito previo: el banco no puede viajar al navegador
Hoy el prototipo (`web/prototipo/generador.html`, 2 MB) trae el banco completo dentro del archivo. Con eso cualquier
límite se salta abriendo el código de la página. En la plataforma real:
- El navegador recibe solo el catálogo (contenidos, subtemas, cantidad de ejercicios) y vistas previas.
- La vista previa muestra el enunciado como imagen de baja resolución, sin solución.
- El PDF se arma y compila en el servidor, y solo se entrega después de descontar el cupo.

### 3.2 Registro de descargas
Una tabla `descargas` con: usuario, colegio, plan, identificador del documento (huella de la lista de ejercicios y
opciones), cantidad de ejercicios, fecha y hora. Antes de compilar, el servidor revisa en este orden:
1. ¿Es el mismo documento descargado hace menos de 30 días? Entrega sin descontar.
2. ¿Quedan cupos del mes (o de un paquete extra)?
3. ¿Queda tope diario?
4. ¿Respeta el máximo de ejercicios por documento?
5. Si todo pasa, descuenta y compila. Si no, muestra cuántos cupos quedan y cuándo se renuevan.

### 3.3 Freno a la descarga masiva
- **Máximo de ejercicios por documento** (tabla de la sección 1). Con Docente, el techo práctico es 375 ejercicios al mes.
- **Ejercicios distintos por mes:** tope de ejercicios no repetidos (sugerido: 300 en Docente, 600 en Pro).
- **Detección de recorrido sistemático:** si una cuenta cubre un porcentaje alto del banco (sugerido: 25 % en 30 días), se pausa y se revisa a mano.
- **Cuentas compartidas:** máximo 2 sesiones activas por docente.
- **Plan Gratis:** correo verificado y una cuenta por correo.
- **Ritmo:** máximo 1 documento por minuto.

### 3.4 Rastreo de filtraciones
Cada PDF lleva un código interno (metadatos y texto casi invisible) que identifica la descarga.

### 3.5 Colegio
- El administrador ve el consumo por docente y puede fijar un tope individual dentro de la bolsa.
- La bolsa se renueva cada mes y no se acumula.
- El colegio paga por cantidad de docentes.

## 4. Decisiones pendientes

- Máximo de ejercicios por documento (propuesta: 25 en Docente, 30 en Pro y Colegio).
- Tope de ejercicios distintos al mes (propuesta: 300 / 600).
- Precio del Colegio por tamaño (propuesta: $350.000 hasta 10 docentes y $30.000 por docente extra).
- Si el Gratis debe tener tope diario de 1 o basta con 3 al mes.

## Antecedente: primera propuesta de precios (18-11-2026)

La propuesta anterior («Propuesta de planes y precios») tenía precios más bajos (Docente $5.990/mes, Pro $9.990/mes,
Colegio $39.900 por docente al año, mínimo 5) y fue reemplazada por la tabla de arriba. De ella siguen vigentes como
ideas: prueba gratis de 14 días de Pro; pagos recurrentes con Flow (Chile) o Stripe; boleta electrónica automática
conectada al SII; app como PWA cobrando desde la web (no desde las tiendas); y este orden de construcción:
1. Servicio de PDF y cuentas (compilar en servidor, registro, cupo, marca de agua) → plan Gratis.
2. Pagos y boleta → plan Docente.
3. Historial, logo propio y cursos → plan Pro.
4. Colegios: invitaciones, roles, panel y factura.
5. App instalable (PWA).

Decisiones abiertas de esa propuesta: pasarela (Flow o Stripe), dónde se aloja el servicio que compila los PDF,
cobrar como persona natural o empresa, y si el plan Gratis existe desde el lanzamiento.
