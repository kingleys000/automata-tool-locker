---
aliases:
  - Avance 4 · Análisis
tags:
  - academico
  - avance
avance: 4
etapa: propuesta
---

# Avance 4 — Análisis del problema

[Índice](README.md) · [Anterior](AVANCE3_METODOLOGIA.md) · [Siguiente: diseño](AVANCE5_DISENO.md)

**Requisito de referencia:** [guía del avance 4](../avances/fuentes/guia_avance4.md), sección VII: situación actual, actores, RF, RNF, procesos y casos de uso. El contenido es una propuesta por contrastar; el código no es fuente de requisitos.

## 1. Situación actual y necesidades

Se plantea un laboratorio académico que presta herramientas menores. Su institución, procedimiento real, registros, frecuencia de uso y dificultades todavía no cuentan con evidencia de campo en esta entrega. No se describen pérdidas, demoras o prácticas manuales como hechos observados.

Como **hipótesis para la indagación**, se propone consultar si el proceso incluye solicitud, comprobación de disponibilidad, entrega, registro de responsable, devolución y revisión. I-01 e I-02 permitirán confirmar, corregir o descartar esa secuencia. El proceso propuesto más adelante describe el comportamiento deseado de la solución, no el proceso actual de una institución.

| ID | Necesidad candidata | Actor beneficiario | Sustento y contraste pendiente |
|---|---|---|---|
| N1 | Conocer la disponibilidad y evitar asignaciones incompatibles de la misma unidad | Solicitante, encargado | Delimitación del avance 1; contrastar reglas de reserva y préstamo |
| N2 | Relacionar un movimiento con su responsable e historial | Encargado, solicitante | Pregunta del proyecto; revisar registros autorizados |
| N3 | Distinguir retorno registrado y aptitud para volver a prestar | Encargado | Decisión propuesta de revisión humana; confirmar protocolo del laboratorio |
| N4 | Explicar rechazos e incidencias sin inventar confirmaciones | Solicitante, encargado | Necesidad de consistencia del modelo; contrastar excepciones reales |
| N5 | Consultar estados sin facultad de modificarlos | Observador autorizado | Separación propuesta de roles; confirmar necesidad de segunda pantalla |

## 2. Actores y límite del sistema

| Actor propuesto | Responsabilidad | Información que entrega o recibe | Necesidad |
|---|---|---|---|
| Solicitante | Solicitar préstamo y devolución de la unidad asignada | Identificador autorizado, solicitudes y mensajes de resultado | N1, N2, N4 |
| Encargado | Revisar devoluciones, decidir aptitud y gestionar incidencias | Resultado de inspección, motivo de daño o recuperación, historial | N1–N4 |
| Observador autorizado | Consultar el estado visible | Disponibilidad y estado de operación; sin identidad personal expuesta | N5 |

El límite propuesto incluye interfaz, controlador, registro y componente de interpretación visual. Cámara y señales de puerta/presencia se modelan como fuentes de entrada de ese conjunto, no como personas ni actores humanos. Un proveedor institucional de identidad sería un sistema externo solo si se incorpora en una decisión posterior. No se presume autenticación implementada a partir de códigos de demostración.

## 3. Requerimientos funcionales

Los IDs RF01–RF10 son los identificadores canónicos de estos apuntes. Los criterios son **resultados esperados**, no resultados de pruebas. Su fuente es la necesidad candidata indicada; la aprobación del responsable del contexto está pendiente.

| ID | El sistema propuesto deberá… | Necesidad / actor | Criterio observable previsto |
|---|---|---|---|
| RF01 | Mostrar disponibilidad administrativa y estado de operación | N1 / todos | Ambas situaciones aparecen diferenciadas; no se identifica “disponible” con “puerta abierta” |
| RF02 | Admitir una reserva solo para una unidad disponible, sin operación pendiente y con condiciones iniciales verificadas | N1 / solicitante | Una solicitud válida pasa a Reservada; otra incompatible no crea una segunda reserva |
| RF03 | Registrar el préstamo tras el retiro y su verificación posterior al cierre | N1, N2 / solicitante | Se vinculan unidad, responsable y fecha; inventario pasa a Prestada solo tras confirmación |
| RF04 | Iniciar devolución solo para el responsable del préstamo activo, con operación inactiva y casilla inicialmente vacía y cerrada | N2 / solicitante | Un identificador no correspondiente no inicia el trámite; una discrepancia de contenido impide abrir la operación |
| RF05 | Registrar retorno tras depósito y verificación posterior al cierre, dejando la unidad En revisión | N2, N3 / solicitante | El préstamo queda devuelto; la unidad todavía no puede reservarse |
| RF06 | Permitir al encargado aprobar revisión, reportar daño y registrar reparación para nueva revisión | N3 / encargado | Aprobación lleva a Disponible, daño a Fuera de servicio y reparación a En revisión |
| RF07 | Rechazar acciones no permitidas con motivo explicable | N4 / solicitante y encargado | El rechazo no cambia inventario ni préstamo y deja un evento del intento |
| RF08 | Conservar y permitir consultar el historial por unidad y préstamo | N2 / encargado | Cada registro tiene fecha, origen, resultado y vínculo que permite reconstruir la secuencia |
| RF09 | Proporcionar consulta sin modificación para el observador | N5 / observador | El monitor carece de acciones de escritura; una solicitud de cambio de ese rol debe rechazarse |
| RF10 | Registrar incidencias y admitir recuperación revisada, o cancelación verificada de una reserva antes del retiro | N1, N4 / solicitante y encargado | Un fallo conserva el inventario y préstamo previos; una cancelación solo libera la reserva tras confirmar la unidad en la casilla |

La identidad y permisos efectivos deberán concretarse con políticas institucionales. No se infieren del nombre del actor ni de un campo de texto.

## 4. Requerimientos no funcionales

| ID | Condición de calidad propuesta | Necesidad / actor | Criterio previsto y límite |
|---|---|---|---|
| RNF01 | Determinismo de reglas discretas | N1, N4 / todos | Cada combinación de estado, evento y modo admitida tiene un único destino; guardas excluyentes |
| RNF02 | Integridad de responsabilidad | N1, N2 / encargado | A lo sumo un préstamo activo por unidad y ningún préstamo sin responsable existente |
| RNF03 | Acceso según rol | N2, N3, N5 / todos | Solo encargado aprueba o reporta reparación; observador no modifica; mecanismo concreto pendiente |
| RNF04 | Consistencia de registro | N2, N4 / encargado | Cambio de inventario, préstamo y evento de confirmación se conservan juntos o ninguno; no quedan confirmaciones parciales |
| RNF05 | Claridad y actualización visible | N1, N4, N5 / todos | Estado expresado en texto, acciones identificables y aviso si no hay datos vigentes; plazo de actualización por acordar |
| RNF06 | Calidad y vigencia de observación | N1, N3, N4 / solicitante y encargado | Evidencia ausente, ambigua o anterior al cierre no confirma una operación; umbrales temporales y visuales por justificar |
| RNF07 | Operación local prevista | N1, N5 / todos | Funciones esenciales previstas disponibles en red local sin servicio externo durante operación; viabilidad por evaluar después |

Los criterios cualitativos verificables no deben sustituirse por promesas de rapidez, seguridad absoluta o precisión. Si el contexto requiere metas numéricas de respuesta o exactitud, deberán acordarse con su fundamento antes de evaluar.

## 5. Procesos propuestos

**Préstamo.** Entrada: solicitud de persona autorizada y unidad disponible. Se comprobarían identidad, ausencia de préstamo activo y condiciones iniciales; se reservaría la unidad y se iniciaría la apertura. Tras el retiro y cierre confirmado, se exigiría observación nueva compatible con casilla vacía. Solo entonces se registraría el préstamo y el inventario pasaría a Prestada. Una verificación insuficiente produciría incidencia, sin préstamo confirmado ni liberación de la reserva.

**Devolución y revisión.** Entrada: préstamo activo y solicitud de su responsable. Se comprobarían identidad y condiciones iniciales de casilla vacía y cerrada; se abriría para depositar la unidad. Después del cierre se exigiría evidencia nueva compatible con martillo. El retorno registrado dejaría el inventario En revisión. El encargado decidiría aprobación o daño; una reparación devolvería la unidad a revisión, sin habilitarla directamente.

**Fig. A1. Flujo general propuesto del préstamo y retorno.** Las ramas de fallo conservan el estado administrativo previo hasta resolver la situación. La figura resume las tablas de requisitos, no representa una ejecución.

```mermaid
flowchart TD
    A[Solicitud] --> B{Condiciones iniciales válidas}
    B -->|No| R[Rechazo motivado]
    B -->|Sí| C[Reserva y apertura]
    C --> D[Retiro y cierre]
    D --> E{Evidencia nueva de vacío}
    E -->|No o insuficiente| I[Incidencia y revisión de recuperación]
    E -->|Sí| F[Préstamo registrado]
    F --> G[Devolución del responsable]
    G --> H[Depósito y cierre]
    H --> J{Evidencia nueva compatible con martillo}
    J -->|No o insuficiente| I
    J -->|Sí| K[Retorno registrado: En revisión]
    K --> L{Inspección del encargado}
    L -->|Aprobada| M[Disponible]
    L -->|Daño| N[Fuera de servicio]
```

## 6. Casos de uso

| Caso | Actor | Precondición | Secuencia principal y postcondición | Alternativa | Requisitos |
|---|---|---|---|---|---|
| CU01 Consultar estado | Todos | Consulta autorizada | Consultar; recibir inventario, operación y vigencia | Sin conexión: mostrar información no vigente | RF01, RF09 |
| CU02 Solicitar y retirar | Solicitante | Identidad válida, Disponible, operación Inactiva y condiciones iniciales conformes | Solicitar → reservar → retirar → cerrar → verificar → registrar; termina Prestada | Rechazo antes de reserva; cancelación verificada antes de retiro; incidencia si falta confirmación | RF02, RF03, RF07, RF10 |
| CU03 Devolver | Responsable del préstamo | Prestada, operación Inactiva, casilla vacía y cerrada verificadas | Solicitar → depositar → cerrar → verificar → registrar retorno; termina En revisión | Persona no correspondiente: rechazo; objeto distinto: incidencia, préstamo continúa activo | RF04, RF05, RF07, RF10 |
| CU04 Revisar unidad | Encargado | En revisión, operación Inactiva, identidad y observaciones conformes | Inspeccionar → aprobar o reportar daño → registrar motivo; Disponible o Fuera de servicio | Inspección inconclusa: conservar En revisión | RF06, RF08 |
| CU05 Gestionar incidencia o reparación | Encargado | Incidencia registrada o unidad Fuera de servicio | Examinar situación → decidir recuperación de operación o registrar reparación → nueva verificación/revisión | Evidencia insuficiente: mantener bloqueo y motivo | RF06, RF10 |
| CU06 Consultar historial | Encargado | Acceso autorizado | Elegir unidad o préstamo → consultar secuencia y resultados | Sin coincidencias: informar ausencia de registros | RF08 |

**CU03, ejemplo de contrato detallado.** Disparador: el responsable solicita devolver. Entradas: identidad autorizada, préstamo activo y observaciones iniciales. El sistema comprobaría que el préstamo corresponde a esa persona, iniciaría una operación de devolución y esperaría depósito y cierre. La observación válida posterior al cierre permitiría registrar la fecha de retorno y el evento asociado, en un mismo cambio consistente. Postcondición: préstamo sin estado activo, inventario En revisión y operación Completada; al finalizar, operación Inactiva. Si la imagen es ambigua, no se registra devolución ni se modifica el inventario Prestada. La recuperación exige nueva evidencia, no una aprobación automática.

**Fig. A2. Mapa de actores y casos de uso dentro del sistema propuesto.** Es un mapa funcional con nodos redondeados, no una declaración de conformidad gráfica UML. Si la plantilla exige notación UML estricta, deberá adaptarse en el montaje oficial.

```mermaid
flowchart LR
    U[Solicitante]
    E[Encargado]
    O[Observador autorizado]
    subgraph S[Sistema de préstamo propuesto]
        C1([CU01 Consultar estado])
        C2([CU02 Solicitar y retirar])
        C3([CU03 Devolver])
        C4([CU04 Revisar unidad])
        C5([CU05 Gestionar incidencia o reparación])
        C6([CU06 Consultar historial])
    end
    U --- C1
    U --- C2
    U --- C3
    E --- C1
    E --- C4
    E --- C5
    E --- C6
    O --- C1
```

## 7. Cierre del análisis y sustentación

La [matriz académica](MATRIZ_ACADEMICA.md) conecta estas necesidades con los objetivos y el diseño. El análisis no se considera validado en campo hasta confirmar el proceso, los actores, las reglas de identidad, los permisos y los criterios cuantitativos pendientes.

**Idea para explicar:** “Un requisito expresa un comportamiento esperado y cómo se observaría. Aquí su origen es una necesidad propuesta; falta contrastarla con el laboratorio”.

- ¿Por qué devolver no significa disponible? La revisión humana determina aptitud; la clasificación solo contribuiría a verificar categoría visual.
- ¿Quién confirma los requisitos? El equipo y el responsable del contexto, con registros de revisión todavía pendientes.
- ¿Qué diferencia hay entre RF03 y RNF04? Uno describe registrar un préstamo; el otro exige que el registro y sus cambios sean consistentes.
- ¿Por qué no aparece la cámara como estudiante o encargado? Es una fuente técnica incluida en el diseño, con una responsabilidad distinta de los roles humanos.
