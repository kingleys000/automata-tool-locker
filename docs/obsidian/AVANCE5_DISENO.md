---
aliases:
  - Avance 5 · Diseño
tags:
  - academico
  - avance
avance: 5
etapa: propuesta
---

# Avance 5 — Diseño de la solución

[Índice](README.md) · [Anterior: análisis](AVANCE4_ANALISIS.md) · [Matriz académica](MATRIZ_ACADEMICA.md)

**Requisito de referencia:** [guía del avance 5](../avances/fuentes/guia_avance5.md), sección VIII, componentes A–D. Todos los modelos siguientes son propuestas. No representan código inspeccionado, capturas de un programa ni un esquema de base de datos existente. Las referencias [3]–[7] remiten al [avance 2](AVANCE2_FUNDAMENTACION.md#6-referencias-en-estilo-ieee).

## A. Arquitectura propuesta

Se propone una estación local con separación de presentación, reglas y almacenamiento. El controlador sería la autoridad que valida acciones y coordina estados. La interpretación visual aportaría observaciones, sin decidir por sí sola la autorización. La interfaz de consulta obtendría información del mismo controlador y no mantendría un inventario independiente.

**Fig. D1. Arquitectura conceptual propuesta.** Las flechas indican solicitudes, observaciones o intercambio de registros; no especifican endpoints ni protocolos ya implementados.

```mermaid
flowchart TD
    U[Solicitante y encargado] --> P[Interfaz de operación]
    O[Observador autorizado] --> M[Monitor de consulta]
    P --> C[Controlador: permisos, reglas y coordinación]
    M -->|Solo consulta| C
    C --> I[Modelo de inventario]
    C --> Q[Modelo de operación]
    C <-->|Cambios consistentes e historial| D[(Registro relacional propuesto)]
    V[Interpretación visual] -->|Categoría, vigencia y suficiencia| C
    CAM[Cámara propuesta] --> V
    H[Interfaz de puerta y presencia] -->|Señales discretas| C
    C -->|Órdenes previstas| H
```

| Componente | Responsabilidad propuesta | Requisitos |
|---|---|---|
| Presentación y monitor | Recoger solicitudes autorizadas y mostrar estados, motivos y vigencia | RF01, RF09, RNF05 |
| Controlador | Validar identidad/rol, condiciones y secuencias; coordinar registro e incidencias | RF02–RF07, RF10, RNF01, RNF03 |
| Interpretación visual | Transformar una región observada en información de categoría y suficiencia | RF03, RF05, RNF06 |
| Interfaz de puerta/presencia | Separar las señales discretas del mecanismo que eventualmente las produzca | RF02–RF05, RF10 |
| Registro relacional | Conservar responsables, préstamos, operaciones, revisiones y eventos | RF08, RNF02, RNF04 |

Python, aplicación web local, SQLite y YOLO11n-cls son candidatos justificados en el avance 2. Su elección definitiva depende del contexto y de una evaluación posterior. Una arquitectura local acota el diseño, pero no garantiza desempeño, permisos efectivos o disponibilidad por sí misma. El mecanismo de autenticación, el transporte y el equipo físico se definirán después; no se describen como controles ya operativos.

## B. Diseño funcional y autómatas

### B.1 Reglas e invariantes

1. Una unidad podrá tener a lo sumo un préstamo activo. Solo el retiro verificado crearía ese préstamo.
2. Reservada vinculará la solicitud con un responsable; no equivaldrá a un préstamo confirmado.
3. Prestada conservará un préstamo activo hasta verificar la devolución. En revisión y Fuera de servicio no admitirán reservas.
4. La devolución verificada cerraría el préstamo, pero la disponibilidad dependería de la inspección del encargado.
5. Un fallo operativo conservaría el inventario y el préstamo previos. Una acción rechazada conservaría esos datos y dejaría constancia del intento.
6. Las confirmaciones de inventario, préstamo y evento formarían un cambio consistente. Una observación antigua o ambigua no confirmaría ese cambio.

Son condiciones del diseño, no propiedades verificadas de un programa. El estado administrativo y el operativo deben interpretarse juntos: por ejemplo, Reservada/Incidencia no habilita otro préstamo.

### B.2 Máquina de inventario

Se propone `Qinv = {Disponible, Reservada, Prestada, En revisión, Fuera de servicio}`. El estado inicial Disponible es una condición de arranque académico que presupone unidad revisada y sin préstamo; no autoriza asumir disponibilidad tras un reinicio con situación desconocida.

El alfabeto de eventos verificados es `Σinv = {solicitud_verificada, retiro_verificado, cancelacion_verificada, devolucion_verificada, aprobacion, dano, reparacion}`.

| Estado | Evento | Destino | Condición y efecto propuestos |
|---|---|---|---|
| Disponible | solicitud_verificada | Reservada | Persona autorizada, operación Inactiva, casilla cerrada y martillo observado; vincular reserva al solicitante |
| Reservada | retiro_verificado | Prestada | Cierre confirmado, ausencia de presencia y nueva observación de vacío; crear préstamo del reservante |
| Reservada | cancelacion_verificada | Disponible | Cancelación antes de retiro, cierre confirmado y martillo presente verificado; no crear préstamo |
| Prestada | devolucion_verificada | En revisión | Responsable correspondiente, cierre y evidencia nueva de martillo; registrar fecha de retorno |
| En revisión | aprobacion | Disponible | Encargado, operación Inactiva, inspección conforme y unidad presente |
| En revisión | dano | Fuera de servicio | Encargado, operación Inactiva e inspección con daño registrado |
| Fuera de servicio | reparacion | En revisión | Encargado, operación Inactiva y registro de reparación; exigir nueva inspección |

**Fig. D2. Transiciones propuestas de inventario.** Los nombres del diagrama corresponden a la tabla; las guardas se explican en ella.

```mermaid
stateDiagram-v2
    state "En revisión" as Revision
    state "Fuera de servicio" as Fuera
    [*] --> Disponible
    Disponible --> Reservada: solicitud_verificada
    Reservada --> Prestada: retiro_verificado
    Reservada --> Disponible: cancelacion_verificada
    Prestada --> Revision: devolucion_verificada
    Revision --> Disponible: aprobacion
    Revision --> Fuera: dano
    Fuera --> Revision: reparacion
```

### B.3 Máquina de operación

Se proponen ocho estados: Inactiva, Abriendo, Esperando retiro, Esperando depósito, Cerrando, Verificando, Completada e Incidencia. El modo finito será préstamo, devolución o cancelación. El modo forma parte de la especificación del control; permite que una misma etapa exija contenidos distintos sin ambigüedad.

| Estado de origen | Evento o condición discreta | Destino y salida propuesta |
|---|---|---|
| Inactiva | Inicio de préstamo con RF02 satisfecho | Abriendo, modo préstamo; ordenar apertura |
| Inactiva | Inicio de devolución con RF04 satisfecho | Abriendo, modo devolución; ordenar apertura |
| Abriendo | Puerta abierta en préstamo | Esperando retiro |
| Abriendo | Puerta abierta en devolución | Esperando depósito |
| Esperando retiro | Solicitud de cierre tras retiro | Cerrando, modo préstamo; ordenar cierre |
| Esperando retiro | Cancelación autorizada antes del retiro, con unidad aún presente | Cerrando, modo cancelación; ordenar cierre |
| Esperando depósito | Solicitud de cierre tras depósito | Cerrando, modo devolución; ordenar cierre |
| Cerrando | Confirmación de cierre | Verificando; comenzar una nueva ventana de observación |
| Verificando | Evidencia suficiente de contenido esperado, posterior al cierre | Completada; emitir el evento de inventario y guardar el cambio consistente |
| Completada | Finalización del trámite | Inactiva; conservar registros y liberar operación |
| Abriendo, Esperando retiro, Esperando depósito, Cerrando o Verificando | Fallo, incoherencia o tiempo agotado | Incidencia; conservar modo, inventario, responsable y préstamo previos |
| Incidencia | Recuperación autorizada por encargado, tras revisión de la situación y contenido esperado | Cerrando; confirmar nuevamente cierre y volver a exigir evidencia nueva |

Contenido esperado: vacío para préstamo; martillo para devolución o cancelación. La cancelación nominal se solicita en Esperando retiro antes de extraer la herramienta. Una solicitud de cancelación en otra etapa no se acepta automáticamente; se deberá resolver la operación o su incidencia con revisión del encargado. Si no se puede restablecer el contenido esperado, la operación seguirá en Incidencia hasta definir un procedimiento institucional excepcional.

En un diseño de recuperación no se saltará directamente de Incidencia a Completada. La recuperación prevista obliga a revisar contenido, confirmar cierre y observar otra vez. La política de reinicio y conciliación de estados desconocidos requiere especificación adicional antes de construir el sistema; no se presume que arrancar equivale a Disponible/Inactiva.

**Fig. D3. Ruta operativa propuesta.** La tabla anterior define además la cancelación y las condiciones del modo. Las ramas de fallo alcanzan Incidencia desde todas las etapas activas.

```mermaid
stateDiagram-v2
    state "Esperando retiro" as Retiro
    state "Esperando depósito" as Deposito
    [*] --> Inactiva
    Inactiva --> Abriendo: inicio autorizado
    Abriendo --> Retiro: abierta en préstamo
    Abriendo --> Deposito: abierta en devolución
    Retiro --> Cerrando: cierre o cancelación admisible
    Deposito --> Cerrando: cierre solicitado
    Cerrando --> Verificando: cierre confirmado
    Verificando --> Completada: contenido esperado verificado
    Completada --> Inactiva: finalizar
    Abriendo --> Incidencia: fallo
    Retiro --> Incidencia: fallo
    Deposito --> Incidencia: fallo
    Cerrando --> Incidencia: fallo
    Verificando --> Incidencia: fallo
    Incidencia --> Cerrando: recuperación revisada
```

La máquina operativa es un modelo con salidas y guardas, no un AFD que reconozca directamente imágenes, personas y tiempos continuos. Para razonar sobre finitud, las observaciones se abstraen a categorías discretas como suficiente/insuficiente, abierta/cerrada y tiempo vigente/agotado. Los valores numéricos que producirían esas categorías siguen pendientes.

### B.4 Reconocedor académico de trazas

Con base en la definición general de AFD [3], se propone `M = (Qinv ∪ {Error}, Σinv, δ, Disponible, {Disponible})`. La función δ sigue la tabla de inventario para pares definidos, lleva los demás a Error y mantiene Error para todo símbolo posterior. De esta manera δ es total. La aceptación describe trazas administrativas válidas que terminan disponibles; no demuestra condiciones físicas.

| Traza ilustrativa | Recorrido razonado | Interpretación |
|---|---|---|
| ε | Disponible | Aceptada por ser inicial y final; no representa un préstamo realizado |
| solicitud_verificada → retiro_verificado → devolucion_verificada → aprobacion | Disponible → Reservada → Prestada → En revisión → Disponible | Ciclo nominal aceptado por el modelo |
| solicitud_verificada → cancelacion_verificada | Disponible → Reservada → Disponible | Cancelación aceptada; no es ciclo con retiro |
| solicitud_verificada → retiro_verificado | Termina Prestada | Prefijo válido, no aceptado como cierre |
| retiro_verificado | Disponible → Error | Traza inválida desde el estado inicial |

Estos recorridos son ejemplos de razonamiento sobre la tabla, no ejecuciones. El controlador rechazaría una acción inválida sin cambiar inventario; el reconocedor llevaría a Error una traza que contenga un símbolo inválido. El historial distinguiría intentos rechazados y eventos aceptados para no confundir ambos usos.

## C. Diseño de datos

### C.1 Modelo entidad-relación propuesto

La información se organizará alrededor de personas autorizadas, unidades, préstamos, operaciones, eventos e inspecciones. Una persona podrá tener varios préstamos históricos, cada préstamo corresponderá a una unidad y responsable, y la unidad podrá tener múltiples préstamos a lo largo del tiempo, con uno activo como máximo.

**Fig. D4. Modelo conceptual propuesto.** Cada vínculo hacia una entidad hija indica exactamente un padre para cada registro hijo, salvo préstamo–operación y operación–evento, que admiten referencia opcional para reserva e intentos sin operación.

```mermaid
erDiagram
    PERSONA ||--o{ PRESTAMO : asume
    HERRAMIENTA ||--o{ PRESTAMO : participa
    PERSONA ||--o{ OPERACION : solicita
    HERRAMIENTA ||--o{ OPERACION : afecta
    PRESTAMO |o--o{ OPERACION : vincula
    HERRAMIENTA ||--o{ EVENTO : registra
    OPERACION |o--o{ EVENTO : contextualiza
    HERRAMIENTA ||--o{ REVISION : recibe
    PERSONA ||--o{ REVISION : realiza
```

Las personas revisadoras deberán tener rol encargado. Esto es una regla del dominio además de una relación entre entidades; una FK por sí sola no comprueba el rol.

### C.2 Modelo relacional y diccionario

PK identifica una fila; FK referencia otra entidad. La propuesta define relaciones explícitas, sin afirmar que ya existan en SQLite. La documentación [7] se usa como fundamento de integridad referencial, no como verificación del repositorio.

| Tabla | Atributos propuestos, claves y tipos conceptuales | Propósito |
|---|---|---|
| PERSONA | id_persona PK: identificador; codigo UNIQUE: texto; rol: categoría | Identidad autorizada mínima y responsabilidad; evitar nombre/correo si no son necesarios |
| HERRAMIENTA | id_herramienta PK: identificador; descripcion: texto; estado_inventario: categoría | Representar la única unidad del alcance y su situación administrativa |
| PRESTAMO | id_prestamo PK; id_persona FK → PERSONA; id_herramienta FK → HERRAMIENTA; fecha_retiro: fecha/hora; fecha_devolucion: fecha/hora opcional | Conservar responsabilidad y período de préstamo; devolución vacía significa activo |
| OPERACION | id_operacion PK; id_solicitud UNIQUE; id_persona FK → PERSONA; id_herramienta FK → HERRAMIENTA; id_prestamo FK opcional → PRESTAMO; modo, estado: categorías; inicio y fin opcional: fecha/hora | Vincular reserva y secuencia operativa; asociar préstamo al confirmarlo o iniciar devolución |
| EVENTO | id_evento PK; id_herramienta FK → HERRAMIENTA; id_operacion FK opcional → OPERACION; fecha: fecha/hora; origen, accion, estado_previo, estado_resultante, motivo: texto/categoría; aceptado: booleano | Registrar decisiones, transiciones e intentos; conservar eventos aunque no exista operación admitida |
| REVISION | id_revision PK; id_herramienta FK → HERRAMIENTA; id_encargado FK → PERSONA; fecha: fecha/hora; resultado y motivo: categoría/texto | Conservar aprobación, daño y registro de reparación |

Este es el modelo relacional propuesto: las filas de la tabla definen relaciones, atributos y referencias. No es DDL ejecutable ni copia de tablas existentes. Los tipos concretos y la estrategia de migración se decidirían durante desarrollo.

### C.3 Restricciones y consistencia

- Unicidad de préstamo activo por herramienta y de operación no finalizada por herramienta; una reserva estaría asociada a la operación y su solicitante.
- Las fechas de devolución y finalización no podrán anteceder a sus fechas iniciales.
- Una operación de préstamo podrá tener vínculo vacío a PRESTAMO hasta confirmar retiro; una devolución deberá referenciar un préstamo activo de la misma persona y unidad.
- Repetir una solicitud con el mismo identificador no deberá duplicar el efecto; un contenido diferente con ese identificador se rechazará.
- Actualizar inventario, préstamo y evento de confirmación deberá constituir una unidad consistente, en cumplimiento de RNF04.
- El historial y las revisiones no se perderán al cambiar disponibilidad. Conservación, correcciones autorizadas y eliminación de datos requieren política institucional; no se fija retención indefinida.

Los registros conservan fechas y responsables como datos auxiliares. Su cantidad no modifica el conjunto finito de estados del reconocedor académico.

## D. Interfaces propuestas

Los siguientes prototipos de baja fidelidad son bocetos de diseño escritos para estos apuntes. Los textos entre corchetes son campos o botones previstos; no son resultados ni capturas del software. La navegación prevista es Panel → Solicitud/Devolución → Resultado; Encargado → Revisión/Historial. El monitor es una vista independiente de consulta.

### Fig. D5. Panel de solicitud y devolución

```text
+-----------------------------------------------------+
| PRÉSTAMO DE HERRAMIENTA              [Ver historial*] |
| Unidad: martillo                                    |
| Inventario: <estado>   Operación: <estado>            |
| Datos: <vigentes / sin actualización>                |
| Identificación autorizada: [____________________]    |
| [Solicitar préstamo]  [Iniciar devolución]            |
| Paso actual: <instrucción y condición pendiente>     |
| [Solicitar cierre]    [Solicitar cancelación**]       |
| Evidencia: <suficiente / insuficiente / pendiente>   |
| Mensaje: <resultado o motivo de rechazo>             |
+-----------------------------------------------------+
```

Actor: solicitante, con acceso del encargado a opciones propias. Función: RF01–RF05, RF07 y RF10. La disponibilidad de botones dependería del estado y los permisos; un botón oculto no sustituye validación de la acción. `*` Historial completo solo para encargado. `**` Cancelación únicamente en la condición de B.3. El campo de identificación es una representación de la entrada; el mecanismo institucional de autenticación está pendiente.

### Fig. D6. Revisión e historial para encargado

```text
+-----------------------------------------------------+
| REVISIÓN DE UNIDAD                    [Volver]       |
| Unidad: <id>    Estado: <En revisión / Fuera servicio>|
| Inspección y motivo: [____________________________]  |
| [Aprobar] [Reportar daño] [Registrar reparación]      |
| [Examinar incidencia] [Proponer recuperación]        |
| HISTORIAL: unidad [____] préstamo [____] [Consultar]  |
| Fecha | Acción | Resultado | Motivo                  |
| <filas que correspondan a registros autorizados>     |
+-----------------------------------------------------+
```

Actor: encargado. Función: RF06, RF08 y RF10. Las acciones de revisión solo se habilitarían en el estado correspondiente y con operación Inactiva. Recuperar una incidencia volvería a la verificación operativa, sin aprobar automáticamente el préstamo o retorno. La vista recogería el motivo de decisiones y comunicaría el resultado esperado al actor.

### Fig. D7. Monitor de consulta

```text
+-----------------------------------------------------+
| ESTADO DE LA UNIDAD — CONSULTA                       |
| Disponibilidad: <estado administrativo>              |
| Operación: <etapa actual>                            |
| Última actualización: <fecha / sin conexión>          |
| Inventario: <diagrama y estado resaltado con texto>   |
| Operación:  <diagrama y condición pendiente>          |
| No se muestra identidad del solicitante              |
+-----------------------------------------------------+
```

Actor: observador autorizado. Función: RF01 y RF09; RNF03 y RNF05. Se propone mostrar etiquetas además de colores, comunicar información no vigente y excluir acciones de modificación y datos personales. La adaptación a tamaños de pantalla y su comprensión requieren revisión posterior con usuarios.

## E. Trazabilidad, revisión y sustentación

| Función o calidad | Diseño que la atendería | Recorrido documental previsto |
|---|---|---|
| RF01, RF09, RNF03, RNF05 | Arquitectura de consulta y D5–D7 | Contrastar acciones y datos visibles de cada rol |
| RF02, RF03, RNF01, RNF02 | B.1–B.3 y PRESTAMO/OPERACION | Recorrer reserva y retiro; comprobar que una segunda solicitud no cumple condiciones |
| RF04–RF06, RNF06 | B.2–B.3, REVISION y D6 | Devolver → En revisión → aprobar o reportar daño |
| RF07, RF10 | B.3–B.4 y EVENTO | Rechazo, cancelación e incidencia sin confirmar un movimiento |
| RF08, RNF04 | C.1–C.3 y D6 | Localizar responsable, fechas y evento de cada transición confirmada |
| RNF07 | A y candidatos del avance 2 | Examinar dependencias locales previstas; evaluación técnica posterior |

Quedan por concretar identidad, criterios cuantitativos de observación, recuperación tras reinicio, excepciones institucionales, disponibilidad de recursos y revisión de los bocetos con usuarios. No se verifica el funcionamiento del sistema para cerrar estos apuntes.

**Idea para explicar:** “El diseño traduce los requisitos a modelos. Las tablas indican qué debería ocurrir y los bocetos cómo se comunicaría, sin demostrar una implementación”.

- ¿Por qué dos máquinas? Inventario responde por disponibilidad; operación explica la secuencia y sus incidencias.
- ¿Por qué la devolución exige revisión humana? Una clase visual no establece aptitud ni ausencia de daño.
- ¿Por qué ε es aceptada? El estado inicial es también final; el lenguaje no exige que haya ocurrido un préstamo.
- ¿Qué diferencia hay entre relación conceptual y FK? La primera expresa un vínculo del dominio; la segunda es una restricción propuesta para representarlo en tablas.
- ¿Qué puede defenderse hoy? La coherencia de la propuesta y sus fuentes, con los pendientes identificados.
