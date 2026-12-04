# Alcance de la entrega: reconocimiento físico y caja virtual

Decisión del usuario: **16 de noviembre de 2026**. Esta definición actualiza la prioridad del proyecto y sus condiciones de cierre. Se pospone la fabricación de la maqueta para reducir costo y tiempo.

## Resultado principal

**Evaluar el reconocimiento de herramientas físicas mediante una cámara real, con resultados medidos y reproducibles, y visualizar en el dashboard la simulación de una caja y su puerta dentro del proceso de préstamo.**

La escena de evaluación puede ser una mesa con fondo uniforme y un soporte disponible para el Samsung A25 con funda. Se utilizan herramientas pequeñas que ya se tengan o se puedan conseguir prestadas; no se exige imprimir miniaturas ni fabricar un recinto. Conviene mantener fijos cámara, distancia, zona observada e iluminación durante cada sesión.

## Versión de entrega

| Elemento | Definición |
|---|---|
| Objetos | Herramientas físicas disponibles; registrar cuáles se utilizaron |
| Cámara | Video real del A25 o cámara disponible, conectado al programa |
| Clasificación | `martillo`, `destornillador`, `alicate`, `vacio` y `otros`, según el contrato actual del modelo |
| Inventario demostrativo | Una unidad de martillo; las otras herramientas permiten evaluar clasificación y rechazo de objetos incorrectos |
| Dashboard principal | Puerto 8000: cámara, reconocimiento, caja/puerta virtuales, autómatas e historial |
| Puerta, presencia y LED | Representaciones y señales simuladas, manejadas con los controles existentes y etiquetadas como simuladas |
| Simulador didáctico | Puerto 8001: recurso adicional para explicar escenarios sin cámara; no genera resultados de reconocimiento |
| Persistencia | Estado, operaciones e historial en SQLite |

El compartimiento dibujado representa el estado simulado. La etiqueta de reconocimiento y la imagen de cámara muestran la evidencia visual. La presencia de un dibujo de martillo no constituye por sí misma una predicción del modelo.

## Evaluación del resultado principal

1. Identificar los objetos reales, cámara, soporte, fondo, iluminación y región de interés. Capturar sesiones distintas para entrenamiento, validación y prueba.
2. Revisar etiquetas y separación por sesiones; entrenar el modelo de cinco clases y conservar la configuración y versión obtenidas.
3. Definir antes de la evaluación final las metas de exactitud y el límite aceptable de falsos positivos de martillo. Registrar las metas en el informe; el umbral de confianza 0,85 del programa es un parámetro, no una exactitud demostrada.
4. Evaluar un conjunto de prueba independiente con las cinco clases. Conservar conteos, matriz de confusión, exactitud, errores por clase y falsos positivos con su denominador. `tools/evaluate_model.py` produce el informe y las predicciones; las tasas por clase y denominadores se pueden calcular desde esos resultados.
5. Realizar una sesión en vivo con las cinco clases y varios cambios de posición, retiradas y objetos incorrectos. Registrar por intento la clase esperada, respuesta, estabilización, acierto/error e incidencia; no contar cada fotograma repetido como un ensayo independiente.
6. Presentar resultados y límites. Si no se alcanzan las metas, registrar el incumplimiento y ajustar usando entrenamiento/validación; una evaluación final nueva requiere sesiones de prueba que no se hayan usado para decidir esos ajustes.

**Pendiente actual:** dataset, modelo propio, metas cuantitativas y mediciones con objetos reales. Esta definición de alcance no convierte esas tareas en resultados ejecutados.

## Demostración de integración y cierre

La evaluación visual es el producto principal. Como evidencia complementaria de integración, se conserva la meta académica de diez ciclos de préstamo/devolución con cámara real, puerta/presencia simuladas e historial exportado, conforme a `DEMOSTRACION.md`. Los ensayos visuales independientes aportan evidencia específica de reconocimiento; los ciclos muestran su uso dentro del programa.

La entrega se cierra con:

- Dataset documentado por clases y sesiones, modelo y configuración identificados.
- Informe de evaluación independiente, registro de ensayos en vivo y conclusión frente a las metas definidas previamente.
- Dashboard mostrando cámara, reconocimiento y estados de caja/puerta simuladas, con demostración e historial del proceso.
- Instrucciones para iniciar el sistema y reproducir la evaluación.
- Documentos y presentación coherentes con este alcance, con pendientes o incumplimientos declarados.

## Versión futura opcional

Imprimir caja, puerta, cuna y soportes; incorporar Arduino, servomotor, LED y sensores físicos; implementar firmware y enlace serial; calibrar y validar el mecanismo y repetir la evaluación visual en el recinto definitivo. No forma parte de los requisitos, compras ni criterios de cierre de la entrega actual.

Se conservan `hardware/caja_v1/`, `hardware/INTEGRACION_ARDUINO.md` y `hardware/COMPRAS_COLOMBIA.md` como antecedentes de esa posible ampliación. Sus precios y medidas preliminares deben actualizarse si se retoma. La maqueta no queda comprometida como un entregable posterior obligatorio.
