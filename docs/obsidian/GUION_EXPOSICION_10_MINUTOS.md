# Guion de Exposición — Sustentación Parcial Corte II (10 Minutos Exactos)

**Expositor:** Juan Diego Torres Molina  
**Presentación:** `docs/sustentacion_motion_graphics.html`  
**Duración total:** 10:00 minutos (ritmo natural: ~130 palabras por minuto)

---

## Distribución rápida de tiempo

| Escena | Tema en pantalla | Tiempo asignado | Marca acumulada |
|---|---|---|---|
| **Escena 1** | Portada y presentación del proyecto | 0:35 min | 0:00 – 0:35 |
| **Escena 2** | Avance 1: Problema, pregunta y justificación | 0:55 min | 0:35 – 1:30 |
| **Escena 3** | Avance 1: Objetivos, alcance y trazabilidad | 0:45 min | 1:30 – 2:15 |
| **Escena 4** | Avance 2: Marco teórico, antecedentes y separación de roles | 0:55 min | 2:15 – 3:10 |
| **Escena 5** | Avance 3: Metodología (tipo, enfoque y 5 fases) | 1:05 min | 3:10 – 4:15 |
| **Escena 6** | Avance 4: Análisis de proceso y ciclo de préstamo | 0:50 min | 4:15 – 5:05 |
| **Escena 7** | Avance 4: Requisitos RF/RNF y caso de uso CU03 | 0:50 min | 5:05 – 5:55 |
| **Escena 8** | Avance 5: Arquitectura física y lógica en 4 capas | 0:55 min | 5:55 – 6:50 |
| **Escena 9** | Avance 5: Autómata de sesión vs. Autómata de la unidad | 1:05 min | 6:50 – 7:55 |
| **Escena 10** | Avance 5: Simulador AFD formal y Modelo de datos (6 tablas) | 0:55 min | 7:55 – 8:50 |
| **Escena 11** | Avance 5: Prototipo de interfaces (UI-01 a UI-04) | 0:40 min | 8:50 – 9:30 |
| **Escena 12** | Cierre, síntesis de los 5 avances y defensa ante jurado | 0:30 min | 9:30 – 10:00 |

---

## Guion escena por escena

### Escena 1 — Portada (0:00 – 0:35 | 35 s)
- **En pantalla:** Casillero 3D animado y datos institucionales de la Universidad de Pamplona.
- **Qué decir:**
  > "Buenos días. Mi nombre es Juan Diego Torres Molina y presento la propuesta **Sistema inteligente de gestión de préstamos de herramientas con visión artificial y autómatas**, cubriendo desde el Avance 1 hasta el Avance 5.  
  > El propósito del proyecto es formular, fundamentar, analizar y diseñar la arquitectura y el modelo formal de control para un casillero inteligente de préstamo de una unidad de herramienta en un laboratorio académico, garantizando que cada cambio entre disponibilidad, retiro y devolución ocurra únicamente mediante eventos verificados."

---

### Escena 2 — Avance 1: Planteamiento del Problema y Justificación (0:35 – 1:30 | 55 s)
- **Acción:** Presiona `Flecha Derecha` para pasar a la Escena 2.
- **Qué decir:**
  > "En el Avance 1 abordo la problemática del préstamo manual en talleres y laboratorios. Cuando el control se lleva en planillas de papel o mediante entrega verbal, ocurren tres fallas críticas: primero, **incertidumbre de disponibilidad**, porque no se sabe en tiempo real quién tiene la herramienta; segundo, **entrega sin verificación**, donde la apertura del compartimento no queda vinculada al retiro físico real; y tercero, **devolución sin inspección**, cuando una herramienta regresa deteriorada o incompleta y vuelve a prestarse sin revisión previa.  
  > De ahí surge la pregunta de investigación: ¿cómo diseñar un sistema para el préstamo de una unidad de herramienta que articule identificación, verificación física y visión artificial bajo reglas de transición explícitas? La justificación es directa: conservar la trazabilidad de responsabilidad desde la reserva hasta la inspección final."

---

### Escena 3 — Avance 1: Objetivos y Alcance (1:30 – 2:15 | 45 s)
- **Acción:** Pasa a la Escena 3.
- **Qué decir:**
  > "El **objetivo general** es diseñar la propuesta de este sistema de préstamo integrando identificación de usuario, control de compartimento, apoyo de visión artificial y máquinas de estados finitos.  
  > Para lograrlo tracé **cuatro objetivos específicos**, cada uno conectado con un entregable verificable:  
  > 1. Caracterizar el proceso de préstamo, que entrega la matriz de necesidades y actores.  
  > 2. Fundamentar teóricamente los autómatas y la visión artificial, plasmado en la matriz de antecedentes y alternativas.  
  > 3. Especificar requisitos funcionales, no funcionales y casos de uso con criterios medibles.  
  > 4. Diseñar la arquitectura, las dos máquinas de estados, el esquema relacional y las interfaces."

---

### Escena 4 — Avance 2: Marco Teórico y Antecedentes (2:15 – 3:10 | 55 s)
- **Acción:** Pasa a la Escena 4 (se activa el visor animado de cámara y clasificación ROI).
- **Qué decir:**
  > "En el Avance 2 establezco el fundamento teórico a partir de cuatro referentes clave: **Sipser** y **Hopcroft, Motwani y Ullman** para la teoría formal de autómatas finitos deterministas; **Bradski y Kaehler** para el procesamiento de imagen con OpenCV; y **Redmon** para detección de objetos en tiempo real con YOLO.  
  > El aporte central de este marco es la **separación estricta de responsabilidades**: la cámara y el clasificador visual únicamente entregan una observación sobre la región de interés del compartimento (`ConHerramienta`, `SinHerramienta` o `Dudosa`). La cámara **nunca** abre la cerradura ni absuelve al usuario; es el **autómata finito** quien evalúa esa evidencia junto con los sensores físicos para autorizar o rechazar una transición."

---

### Escena 5 — Avance 3: Metodología (3:10 – 4:15 | 65 s)
- **Acción:** Pasa a la Escena 5 (rúbrica ajustada: tipo de proyecto, metodología seleccionada y fases).
- **Qué decir:**
  > "En el Avance 3 defino el diseño metodológico respondiendo a los tres elementos de la rúbrica:  
  > - **Tipo y enfoque de proyecto:** Es un proyecto de **investigación aplicada y desarrollo tecnológico** con **enfoque mixto**: cualitativo para levantar las reglas de negocio y roles del laboratorio, y cuantitativo para evaluar métricas verificables de tiempos, transiciones y eventos.  
  > - **Metodología seleccionada:** Utilizo una **metodología iterativa e incremental por fases documentales**, articulada con diseño dirigido por modelos (MDD) mediante máquinas de estados finitos.  
  > - **Cinco fases de implementación:**  
  >   1. **Fase 1 (Diagnóstico):** caracterización del flujo actual e instrumentos de observación.  
  >   2. **Fase 2 (Revisión teórica):** análisis de literatura y selección tecnológica.  
  >   3. **Fase 3 (Análisis de requisitos):** especificación de RF01–RF08, RNF01–RNF05 y casos de uso.  
  >   4. **Fase 4 (Diseño lógico y físico):** arquitectura, autómatas, base de datos e interfaces.  
  >   5. **Fase 5 (Validación documental):** verificación de consistencia y trazabilidad completa entre los cinco avances."

---

### Escena 6 — Avance 4: Análisis del Proceso Operativo (4:15 – 5:05 | 50 s)
- **Acción:** Pasa a la Escena 6. Puedes hacer clic en los nodos `3. Retiro` o `5. Inspección` de la pista interactiva mientras hablas.
- **Qué decir:**
  > "En el Avance 4 analizo los tres actores del sistema: **Usuario** (estudiante o docente), **Encargado de laboratorio** y **Administrador**, a lo largo de un ciclo operativo de cinco etapas: Reserva, Identificación, Retiro, Devolución e Inspección.  
  > La regla de negocio más importante del análisis está entre las etapas 4 y 5: cuando el usuario devuelve la herramienta y la cámara más el sensor confirman el reingreso físico, la herramienta **no pasa directamente a Disponible**, sino al estado **En revisión**. Solo cuando el encargado del laboratorio valida su integridad física regresa a **Disponible**. Así evitamos que una herramienta dañada pase al siguiente usuario sin responsable."

---

### Escena 7 — Avance 4: Requisitos y Caso de Uso CU03 (5:05 – 5:55 | 50 s)
- **Acción:** Pasa a la Escena 7.
- **Qué decir:**
  > "Este análisis se formaliza en ocho requisitos funcionales (`RF01` a `RF08`) y cinco no funcionales (`RNF01` a `RNF05`). Destaco el `RF05` y `RF06`, que exigen evidencia conjunta de sensor físico y captura visual para registrar tanto el retiro como la devolución, y el `RNF03`, que prohíbe transiciones ambiguas o saltos de estado fuera de la tabla formal.  
  > A la derecha se sintetiza el caso de uso crítico **CU03 (Retirar herramienta)**: si se abre la cerradura pero no se verifica el retiro o la puerta no cierra dentro de la ventana temporal, el sistema revierte la reserva o abre una incidencia automática."

---

### Escena 8 — Avance 5: Arquitectura Física y Lógica (5:55 – 6:50 | 55 s)
- **Acción:** Pasa a la Escena 8 (se observa el flujo animado de partículas entre los 6 nodos).
- **Qué decir:**
  > "Entrando al Avance 5, presento la arquitectura distribuida en cuatro capas:  
  > 1. **Interacción e Identificación:** interfaz web/kiosco y lector de credencial.  
  > 2. **Coordinación y Lógica:** servicio central que ejecuta los autómatas de sesión y de unidad.  
  > 3. **Captura y Control Físico:** cámara en el compartimento, cerradura eléctrica y sensores de puerta y presencia.  
  > 4. **Persistencia:** base de datos relacional y repositorio de capturas.  
  > Ningún sensor ni cámara actúa directamente sobre la base de datos ni sobre la cerradura; todo evento pasa por el motor del autómata."

---

### Escena 9 — Avance 5: Las Dos Máquinas de Estados (6:50 – 7:55 | 65 s)
- **Acción:** Pasa a la Escena 9 (dos diagramas animados con trayectorias de estado).
- **Qué decir:**
  > "El corazón del diseño son **dos máquinas de estados desacopladas pero sincronizadas**:  
  > - A la izquierda, el **Autómata del Flujo Operativo de Sesión**, de naturaleza transitoria: va desde `Inactivo`, valida credencial, habilita el compartimento, evalúa el retiro o devolución en el nodo de decisión y cierra la transacción.  
  > - A la derecha, el **Autómata Formal de la Unidad de Herramienta**, que es persistente y tiene seis estados: `Disponible (q0)`, `Reservada (q1)`, `En préstamo (q2)`, `En revisión (q3)`, `En mantenimiento (q4)` y `Extraviada (q5)`.  
  > Separar ambas máquinas garantiza que aunque una sesión de usuario expire o falle en pantalla, el estado real de la herramienta jamás pierda su trazabilidad."

---

### Escena 10 — Avance 5: Simulador AFD y Modelo de Datos (7:55 – 8:50 | 55 s)
- **Acción:** Pasa a la Escena 10. Haz clic rápidamente en `σ1: reservar`, `σ3: retirar_ok`, `σ5: devolver_ok` y `σ6: insp_conforme` en el simulador izquierdo.
- **Qué decir:**
  > "Aquí se define formalmente la quíntupla $M = (Q, \Sigma, \delta, q_0, F)$ con alfabeto de diez eventos verificados ($\sigma_1$ a $\sigma_{10}$). Como se observa en el simulador interactivo, desde `q0 (Disponible)` el evento `σ1` lleva a `q1 (Reservada)`, `σ3` registra el préstamo en `q2`, `σ5` lleva a `q3 (En revisión)` y únicamente la inspección conforme `σ6` restituye `q0`.  
  > A la derecha está el modelo relacional de seis entidades (`USUARIO`, `UNIDAD_HERRAMIENTA`, `PRESTAMO`, `REGISTRO_EVENTO`, `CAPTURA_REVISION` e `INCIDENCIA`), donde cada disparo de $\delta(q, \sigma)$ se guarda de forma inmutable en `REGISTRO_EVENTO`."

---

### Escena 11 — Avance 5: Prototipo de Interfaces (8:50 – 9:30 | 40 s)
- **Acción:** Pasa a la Escena 11 y haz clic en las pestañas `UI-01`, `UI-02`, `UI-03` y `UI-04`.
- **Qué decir:**
  > "Para la interacción diseñé cuatro pantallas operativas:  
  > - **UI-01 (Acceso):** lectura de credencial y estado actual de la unidad.  
  > - **UI-02 (Operación de retiro):** guía paso a paso con confirmación de sensores y cámara.  
  > - **UI-03 (Devolución asistida):** captura visual del compartimento y paso automático a `En revisión`.  
  > - **UI-04 (Panel del encargado):** donde el responsable revisa la captura, emite dictamen conforme o reporta daño hacia mantenimiento."

---

### Escena 12 — Cierre y Defensa ante el Jurado (9:30 – 10:00 | 30 s)
- **Acción:** Pasa a la Escena 12.
- **Qué decir:**
  > "En síntesis, la propuesta presenta coherencia y trazabilidad completa desde el Avance 1 hasta el Avance 5: el problema formulado en el Avance 1 se sustenta teóricamente en el Avance 2, se estructura metodológicamente en cinco fases en el Avance 3, se traduce en requisitos y casos de uso en el Avance 4, y culmina en la arquitectura, los dos autómatas, el modelo de datos y las interfaces del Avance 5. Muchas gracias. Quedo atento a las preguntas del jurado."

---

## Respuestas rápidas para preguntas del jurado (Chuleta de defensa)

1. **¿Por qué usar dos autómatas y no uno solo?**  
   Porque la **sesión frente al kiosco** dura segundos (puede cancelarse o expirar por *timeout*), mientras que el **ciclo de vida de la herramienta** dura horas o días. Mezclarlos obligaría a multiplicar estados espurios de error de interfaz dentro del inventario físico.
2. **¿Por qué la cámara no devuelve la herramienta directamente a `Disponible`?**  
   Porque una cámara 2D en el compartimento confirma presencia y silueta de la herramienta (`ConHerramienta`), pero no certifica desgaste mecánico interno o calibración. Por eso pasa a `q3 (En revisión)` hasta que el encargado ejecuta `σ6 (insp_conforme)`.
3. **¿Qué pasa si la cámara tiene mala iluminación o da resultado dudoso?**  
   El clasificador emite `Dudosa`, el autómata bloquea la transición nominal, mantiene la responsabilidad activa del último usuario y genera un registro en la tabla `INCIDENCIA` con la captura adjunta para revisión humana.
4. **¿Cuál es el alcance exacto de esta entrega?**  
   Llega hasta el **Avance 5 (Diseño arquitectónico, formal, de datos e interfaces)** con verificación documental completa; la construcción física del casillero y el entrenamiento en campo corresponden a la fase posterior de implementación.
