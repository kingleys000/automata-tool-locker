---
aliases:
  - Avance 2 · Fundamentación
tags:
  - academico
  - avance
avance: 2
etapa: propuesta
---

# Avance 2 — Fundamentación

[Índice](README.md) · [Anterior](AVANCE1_FORMULACION.md) · [Siguiente: metodología](AVANCE3_METODOLOGIA.md)

**Estado:** revisión documental selectiva, con fuentes originales consultadas el 9 de noviembre de 2026. Cotejada con la sección V de la [transcripción de la plantilla](../Plantilla%20proyecto%20académico%20basado%20en%20IEEE.docx.md); falta la guía específica del avance 2. No constituye una revisión sistemática ni demuestra novedad científica o resultados propios.

## 1. Antecedentes

Como antecedente comercial, AutoCrib describe Tablet ToolRoom como una solución que registra entregas y devoluciones mediante lectura de códigos de barras y permite generar informes [1]. Esto muestra una alternativa de registro de movimientos. La descripción procede del proveedor; no se adopta como evidencia independiente de ahorro, eficacia ni pertinencia en el laboratorio aún sin identificar.

Como antecedente científico de reconocimiento visual, He, Zhang, Ren y Sun proponen aprendizaje residual para facilitar el entrenamiento de redes profundas y lo evalúan en conjuntos de imágenes de referencia [2]. Sus resultados corresponden a esas tareas y datos; no estiman el reconocimiento de herramientas de este proyecto ni establecen que YOLO11 sea una implementación de ese artículo.

El antecedente institucional sigue pendiente: se necesitan reglamentos de préstamo, registros autorizados y descripción del proceso del laboratorio seleccionado. Ningún documento del repositorio sustituye esa fuente primaria.

La siguiente ficha compara los campos de antecedentes solicitados por la plantilla. Los resultados de las fuentes no se convierten en resultados del proyecto.

| Campo de la plantilla | Antecedente comercial [1] | Antecedente científico [2] |
|---|---|---|
| Autor, año y título | Snap-on AutoCrib; sin fecha editorial identificada; Tablet ToolRoom | K. He, X. Zhang, S. Ren y J. Sun; 2015; Deep Residual Learning for Image Recognition |
| Problema | Gestión de entrega y devolución de artículos | Dificultad de entrenar redes de gran profundidad |
| Metodología | Descripción del fabricante; no presenta en la página un estudio experimental comparable | Propuesta de aprendizaje residual y evaluación en conjuntos de referencia |
| Solución | Registro mediante códigos de barras y consulta de información | Redes que aprenden funciones residuales |
| Resultados | Capacidades declaradas; sin mediciones independientes adoptadas aquí | El resumen reporta mejoras de optimización y desempeño en los conjuntos estudiados; no en herramientas de este proyecto |
| Aporte al proyecto | Alternativa con la cual contrastar el registro y la necesidad de visión | Antecedente de aprendizaje visual; no fundamenta por sí solo la elección de YOLO11 |

La ficha comercial está limitada por el tipo de fuente; se necesita ampliar la revisión con estudios aplicados al préstamo de herramientas y antecedentes institucionales.

## 2. Marco conceptual

Los autómatas finitos representan el procesamiento de símbolos mediante un conjunto finito de estados. En un AFD, una transición determina el siguiente estado para cada combinación de estado y símbolo, y la aceptación depende del estado alcanzado al terminar la cadena [3].

Para este diseño se distinguirán los siguientes conceptos:

| Concepto | Significado en la propuesta |
|---|---|
| Estado de inventario | Situación administrativa de la unidad: disponible, reservada, prestada, en revisión o fuera de servicio |
| Evento | Hecho discreto admitido por las reglas; por ejemplo, retiro verificado |
| Guarda | Condición que debe cumplirse antes de aceptar una acción; por ejemplo, correspondencia del responsable |
| Traza | Secuencia de eventos que permite recorrer y explicar el modelo |
| Reconocedor | AFD que clasifica una traza según su aceptación; no opera una puerta |
| Controlador | Máquina con condiciones y salidas que propondría acciones y rechazos; se especifica aparte del reconocedor |
| Invariante | Regla que debe conservarse en todo estado alcanzable; por ejemplo, a lo sumo un préstamo activo de la unidad |

La distinción formal entre reconocedor y controlador evita tratar registros de personas, fechas o imágenes como estados de un AFD. La adaptación de estos conceptos al préstamo es una decisión de diseño propia, detallada en el avance 5; la fuente [3] sustenta la teoría general.

La clasificación de imágenes asigna una categoría a la imagen completa, mientras que localizar objetos requeriría otra tarea. La documentación de Ultralytics describe esa diferencia y el uso de etiquetas y puntuaciones de confianza [4]. Por ello se propone una región visual controlada. Una categoría compatible con “martillo” no prueba identidad individual, custodia ni ausencia de daños; esas limitaciones derivan del alcance de la tarea elegida.

## 3. Marco tecnológico propuesto

| Tecnología o recurso | Uso previsto y justificación | Decisión pendiente |
|---|---|---|
| Clasificador YOLO11n-cls | Candidato para estudiar cinco categorías visuales; la familia YOLO11 incluye variantes de clasificación [5] | Comparar pertinencia, condiciones de uso, recursos y desempeño con datos propios; no se afirma entrenamiento |
| SQLite | Candidato para persistencia en una estación local; su documentación explica el uso como almacenamiento local [6] | Revisar concurrencia y necesidades reales antes de ratificar la elección |
| Modelo relacional con PK y FK | Representar identidades y vínculos de datos; la documentación de SQLite diferencia declarar y habilitar restricciones referenciales [7] | Especificar y comprobar restricciones en una etapa posterior; no se describe una base existente |
| Aplicación web local, con Python como candidato | Separar presentación, reglas y almacenamiento en una arquitectura comprensible | Selección de servidor, versiones y despliegue fuera de esta entrega |
| Cámara y señales de puerta/presencia | Fuentes de observaciones que el controlador interpretaría | Disponibilidad, iluminación y viabilidad del dispositivo por estudiar |
| Markdown, tablas y diagramas | Representar la propuesta y conservar versiones documentales mediante Git | Montaje posterior en las plantillas oficiales |

Las fuentes de tecnologías describen capacidades generales. No acreditan que el proyecto las implemente. No se fijan versiones de dependencias ni parámetros como 0,85 de confianza o dos segundos de estabilidad: requerirían una justificación experimental posterior.

## 4. Normativa pertinente y aplicabilidad

Si el contexto confirmado está sujeto al régimen colombiano y se tratan datos personales, debe considerarse la Ley 1581 de 2012. Su artículo 2 define el ámbito de aplicación; el artículo 4 establece principios de tratamiento; los artículos 9 y 10 regulan autorización y excepciones; el artículo 17 establece deberes de los responsables [8]. La referencia no constituye una declaración de cumplimiento del proyecto.

| Aspecto | Consecuencia prevista para el trabajo | Información pendiente |
|---|---|---|
| Datos personales, cuando aplique [8] | Definir finalidad, acceso, autorización o fundamento aplicable, conservación y atención de derechos antes de recolectar información identificable | Institución, jurisdicción, responsable del tratamiento y política institucional |
| Reglamento del laboratorio | Derivar quién puede solicitar, revisar, aprobar y reportar daños | Documento oficial, versión y aprobación del responsable |
| Reglas docentes sobre IA y formato | Declarar apoyos, comprobar fuentes y preservar las plantillas indicadas | Rúbrica y plantillas vigentes; ver [guías disponibles](FUENTES.md) |

Se propone trabajar con códigos de participantes y evitar rostros e identificadores innecesarios. Los códigos podrían seguir siendo datos personales si permiten vincular a una persona. Las normas sobre instalaciones eléctricas o construcción no se declaran aplicables sin conocer una intervención física concreta. Los ODS pueden servir como contexto de motivación, pero no se presentan como normativa técnica ni como impacto alcanzado.

## 5. Estado del arte y comparación

La selección reúne un antecedente de gestión de herramientas, uno científico y documentación del candidato tecnológico. Permite comparar funciones y límites, sin afirmar que agote el estado del arte.

| Referente | Aporte documentado | Diferencia o límite para la propuesta |
|---|---|---|
| Tablet ToolRoom [1] | Registro de entrega y retorno con códigos de barras | Su descripción no establece verificación visual por clase; no trasladar resultados comerciales al caso académico |
| Aprendizaje residual [2] | Método y evaluación de redes profundas para reconocimiento | No estudia el ciclo de préstamo ni valida datos locales |
| Clasificación Ultralytics y YOLO11 [4], [5] | Herramientas de clasificación y variantes del modelo | La salida visual sería una entrada; la autorización se diseñaría mediante reglas explícitas |
| Propuesta de este proyecto | Integrar estados administrativos, secuencia operativa, historial y revisión humana | Aporte didáctico propuesto; sin demostración de superioridad ni originalidad frente a toda la literatura |

**Síntesis propia:** el registro de movimientos y la clasificación visual atienden problemas distintos. La propuesta los relacionará mediante reglas de transición y revisión humana. Su utilidad en el laboratorio deberá contrastarse con alternativas como registro supervisado o identificación mediante códigos; no se afirma que la visión sea necesaria antes de ese contraste.

Para ampliar esta revisión: buscar estudios de préstamo de herramientas con RFID/códigos y control de estados, registrar bases consultadas, términos, fechas y criterios de selección, y comparar resultados con sus condiciones de evaluación. Esta actividad sigue pendiente y no se presenta como realizada.

## 6. Referencias en estilo IEEE

Numeración según la primera aparición en este avance. En los demás apuntes, los números remiten a esta bibliografía común; al integrar un único documento en la plantilla, revisar el orden global. Las páginas sin fecha editorial identificada se citan sin inventar un año. La consulta y el alcance de la verificación se registran en [Fuentes](FUENTES.md).

[1] Snap-on AutoCrib, “Tablet ToolRoom.” [En línea]. Disponible: [página del fabricante](https://www.autocrib.com/products/tablet-toolroom). [Consultado: 9-nov-2026].

[2] K. He, X. Zhang, S. Ren y J. Sun, “Deep Residual Learning for Image Recognition,” arXiv:1512.03385, 2015. [En línea]. Disponible: [manuscrito original](https://arxiv.org/abs/1512.03385). [Consultado: 9-nov-2026].

[3] M. Sipser, “Lecture 1: Introduction, Finite Automata, Regular Expressions,” en *18.404J Theory of Computation*, MIT OpenCourseWare, otoño de 2020. [En línea]. Disponible: [material del curso](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/resources/lecture-1-introduction-finite-automata-regular-expressions/). [Consultado: 9-nov-2026].

[4] Ultralytics, “Image Classification with Ultralytics YOLO.” [En línea]. Disponible: [documentación de clasificación](https://docs.ultralytics.com/tasks/classify/). [Consultado: 9-nov-2026].

[5] Ultralytics, “Ultralytics YOLO11.” [En línea]. Disponible: [documentación de YOLO11](https://docs.ultralytics.com/models/yolo11/). [Consultado: 9-nov-2026].

[6] SQLite, “Appropriate Uses For SQLite.” [En línea]. Disponible: [documentación de usos](https://www.sqlite.org/whentouse.html). [Consultado: 9-nov-2026].

[7] SQLite, “SQLite Foreign Key Support.” [En línea]. Disponible: [documentación de llaves foráneas](https://www.sqlite.org/foreignkeys.html). [Consultado: 9-nov-2026].

[8] Congreso de Colombia, “Ley 1581 de 2012: Por la cual se dictan disposiciones generales para la protección de datos personales,” oct. 17, 2012, arts. 2, 4, 9, 10 y 17. [En línea]. Disponible: [texto en el Gestor Normativo de Función Pública](https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=49981). [Consultado: 9-nov-2026].

## 7. Sustentación y repaso

**Idea para explicar:** “Las fuentes respaldan conceptos y alternativas. La elección para nuestro caso es una propuesta y debe justificarse con sus necesidades”.

- ¿Por qué un folleto comercial no prueba reducción de pérdidas? Describe lo que ofrece el proveedor, sin evaluar nuestro contexto.
- ¿Qué diferencia hay entre clasificar e identificar una unidad? La clasificación asigna una categoría; distinguir ejemplares requeriría otro mecanismo o evidencia.
- ¿Qué significa una confianza de clasificación? Una puntuación del modelo, no una exactitud medida del proyecto.
- ¿Qué norma aplica? Depende del contexto y de los datos; la referencia colombiana es condicional, y falta el reglamento institucional.
