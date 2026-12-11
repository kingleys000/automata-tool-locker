# Registro de correcciones y pendientes

[Índice](README.md) · [Matriz académica](MATRIZ_ACADEMICA.md) · [Desarrollo fuera de alcance](../desarrollo/README.md)

**Fecha:** 9 de noviembre de 2026. **Objeto:** corrección documental de los cinco avances. Se leyeron documentos y guías para clasificar su contenido; no se inspeccionaron código, dependencias, configuración del sistema ni pruebas como evidencia de cumplimiento académico.

## 1. Correcciones de contenido

| Contenido anterior | Corrección aplicada | Destino académico |
|---|---|---|
| Índice limitado a avances 3–5 | Índice con cinco avances y evidencias documentales | README del vault y de esta carpeta |
| Objetivos de desarrollar motor, entrenar y ejecutar pruebas | Objetivos de formular, especificar, modelar y revisar; construcción prevista como fase futura | A1 §5 y A3 |
| Laboratorio con pérdidas o registro manual descrito sin evidencia | Escenario hipotético y diagnóstico pendiente; sin atribuir hechos a una institución | A1 §§2–4 y A4 §1 |
| Beneficios como reducción de pérdidas o control garantizado | Resultados esperados que requerirían línea base y evaluación posterior | A1 §4 |
| Código y pruebas usados como fuente de análisis | Necesidad → actor → requisito → criterio → caso → diseño | A4 y matriz académica |
| Cifras históricas de pruebas, endpoints, comandos y capturas de interfaz | Trasladados al archivo de desarrollo; no revalidados ni usados en esta entrega | Módulo separado |
| Arquitectura y tablas presentadas como implementación real | Propuesta conceptual con modelos, PK/FK y restricciones esperadas | A5 A–C |
| Pantallas del programa presentadas como diseño | Tres bocetos de baja fidelidad con actor, función y navegación | A5 D |
| Parámetros temporales y visuales heredados como criterios definitivos | Umbrales por justificar mediante evaluación posterior | A2–A5 |
| Bibliografía con años genéricos y referencias no pertinentes para las afirmaciones | Ocho referencias originales comprobadas, citadas según su alcance | A2 §6 y FUENTES |
| Normativa eléctrica/constructiva y ODS enumerados sin justificar aplicabilidad | Marco de datos condicional y reglamentos institucionales pendientes; sin declarar cumplimiento | A2 §4 |
| Devolución, reparación y disponibilidad potencialmente confundidas | Retorno a En revisión; aprobación humana para Disponible; reparación exige nueva inspección | A4–A5 |
| Nombre de expositor tratado como dato de equipo completo | Juan Diego Torres Molina se conserva solo como expositor mencionado anteriormente; autoría por confirmar | A1 §1 |
| Declaraciones de revisión o participación previas | Se describe solo esta revisión documental; equipo y aportes humanos pendientes | A3 §6 e I-05 |

La procedencia del nombre es el encabezado de [APUNTES_PRESENTACION_UNIVERSITARIA histórico](../desarrollo/historico/docs/APUNTES_PRESENTACION_UNIVERSITARIA.md). No se infiere autoría del nombre de un archivo PowerPoint.

## 2. Separación y conservación

Se trasladó el contenido previo de 22 documentos Markdown al [archivo de desarrollo](../desarrollo/README.md), con aviso visible de procedencia, carácter histórico y ausencia de validación. En documentos mixtos se conservaron y reformularon las partes académicas en los cinco avances, instrumentos y guion nuevos. Las versiones completas anteriores permanecen archivadas para no perder contexto; sus pasajes académicos quedan expresamente sustituidos, no son una segunda entrega vigente.

Las rutas Markdown originales contienen enlaces de compatibilidad a las notas corregidas y al archivo correspondiente. Se recalcularon enlaces relativos del material trasladado. Los comandos y rutas escritos como código en documentos históricos conservan como contexto de ejecución la raíz del repositorio; no se ejecutaron.

Las guías permanecen en `docs/avances/fuentes` sin editar. Los diagramas fuente, figuras, CSV, HTML, PDF y PPTX existentes se mantienen en su ubicación, sin regenerarlos ni usarlos como evidencia del avance actual. Su clasificación queda indicada en los índices próximos y en esta nota. Ningún archivo de código se mueve o modifica.

Durante la comprobación apareció `docs/Plantilla proyecto académico basado en IEEE.docx.md`, que no figuraba en el inventario inicial. Se leyó como requisito adicional y se preservó sin modificar ni archivar como desarrollo. Se amplió el cotejo de los avances 1–2, se explicitaron propósito y método de los objetivos, y se registró la diferencia entre el ejemplo de fases de la plantilla y la guía 3. Sigue pendiente revisar el archivo Word original y confirmar vigencia; no se atribuye la creación de esa transcripción a esta revisión.

## 3. Binarios y presentaciones que requieren revisión posterior

No se inspeccionó ni modificó el interior de estos binarios. El estado siguiente se debe a que son versiones anteriores a la corrección; no atribuye defectos específicos a páginas o diapositivas no examinadas.

| Archivo conservado | Acción posterior necesaria |
|---|---|
| [AVANCE3_METODOLOGIA.pdf](../../output/pdf/AVANCE3_METODOLOGIA.pdf) | Cotejar con A3 corregido y actualizar posteriormente en formato aprobado |
| [AVANCE4_ANALISIS.pdf](../../output/pdf/AVANCE4_ANALISIS.pdf) | Cotejar con A4, retirando afirmaciones técnicas ajenas al alcance si las contiene |
| [AVANCE5_DISENO.pdf](../../output/pdf/AVANCE5_DISENO.pdf) | Cotejar modelos y estatus de propuesta con A5 |
| [PRESENTACION.pptx](../PRESENTACION.pptx) | Revisar alcance, objetivos, fuentes y beneficios antes de usar |
| [SUSTENTACION_AVANCES_JUAN_DIEGO.pptx](../SUSTENTACION_AVANCES_JUAN_DIEGO.pptx) | Revisar autoría, cinco avances y coherencia con el guion actual |
| [presentacion_formato_original.pptx](../presentacion_formato_original.pptx) | Confirmar si es la plantilla oficial vigente; su nombre no lo acredita; conservar original |
| PNG de arquitectura, autómatas y datos en [figuras anteriores](../avances/figuras/README.md) | Contrastar con nuevos modelos antes de reutilizar; no son figuras vigentes de A5 |
| [presentacion.html](../presentacion.html) y [sustentacion_avances.html](../sustentacion_avances.html) | Material previo sin actualizar, identificado aquí; no usar como presentación académica vigente |

Los SVG/DOT y Mermaid anteriores también requieren cotejo antes de reutilizarse. Las capturas históricas referidas desde desarrollo no se reinterpretan como evidencia actual ni como prototipos nuevos. Se conservan los archivos disponibles; una referencia a un adjunto ausente se identifica como tal.

Las capturas `artifacts/control-desktop.png` y `artifacts/monitor-tablet.png` no están disponibles en las rutas referidas. Se sustituyeron cuatro enlaces de imagen rotos en las versiones históricas de AVANCE5_DISENO y FIGURAS por avisos con la ruta original. No se recrearon imágenes ni se atribuyó contenido visual no observado.

## 4. Pendientes por responsable propuesto

| ID | Pendiente concreto | Responsable por asignar | Criterio de cierre |
|---|---|---|---|
| P01 | Confirmar autores, expositor, institución, programa, docente y grupo | Coordinación | Datos confirmados por el equipo, sin inferencias |
| P02 | Obtener guías específicas 1–2, rúbrica y archivos Word/PowerPoint oficiales; confirmar procedencia y versión de la transcripción T | Coordinación | Archivos o enlaces verificados; actualizar matriz y cotejar maquetación |
| P03 | Identificar laboratorio, procedimiento real y reglamento | Análisis de contexto | Fuentes autorizadas e I-01/I-02 diligenciados |
| P04 | Contrastar necesidades, actores, permisos, excepciones y requisitos | Análisis con encargado | I-03 con decisiones y motivos |
| P05 | Ampliar antecedentes y revisar alternativas al reconocimiento visual | Fundamentación | Fuentes originales y comparación con condiciones de uso |
| P06 | Confirmar contexto normativo, tratamiento de datos y custodia documental | Coordinación y responsable institucional | Políticas y responsabilidades identificadas |
| P07 | Acordar fechas, nombres de responsables y aportes | Equipo | Cronograma fechado y registro de participación |
| P08 | Revisar viabilidad, umbrales, identidad y recuperación tras reinicio | Diseño | Decisiones justificadas; sin atribuir implementación |
| P09 | Revisar bocetos y recorrer escenarios con el equipo | Diseño y documentación | I-04, observaciones y correcciones registradas |
| P10 | Adaptar Word/PPT y actualizar derivados cuando se autorice esa etapa | Documentación | Formato oficial y coherencia entre artefactos comprobados |
| P11 | Revisar declaración de IA y ensayar sustentación | Todo el equipo | I-05 y comprensión documentada |

La falta de estos insumos no se resuelve inventando datos. El trabajo documental solicitado queda preparado para revisión; la conformidad académica definitiva depende de esos cierres. Las tareas de programación y evaluación experimental permanecen fuera de alcance y sin validar.

## 5. Verificación de esta revisión

Resultado del 9 de noviembre de 2026:

- Se revisaron 65 archivos Markdown del conjunto documental, incluidos guías, archivo histórico y la transcripción de plantilla.
- Se comprobaron 323 enlaces locales y 29 anclas internas, sin destinos ausentes ni diferencias de capitalización detectadas. Las rutas con espacios se codifican en sus enlaces.
- Las ocho referencias aparecen por primera vez en orden 1–8 en el avance 2 y todas tienen entrada bibliográfica; no se detectaron números de cita sin referencia en los apuntes nuevos.
- Se comprobaron cierres de bloques Markdown y uniformidad de columnas de las tablas de los 12 apuntes de `docs/obsidian`, sin errores detectados. Los diagramas se revisaron contra sus tablas y explicaciones; no se realizó validación visual dentro de Obsidian ni maquetación Word/PowerPoint.
- Las huellas SHA-256 de los 29 archivos no Markdown inicialmente inventariados en `docs` y `output` permanecen iguales. La transcripción de plantilla incorporada durante la revisión también se conservó sin cambios.
- La revisión de diferencias de Git solo registra modificaciones documentales Markdown; `git diff --check` finalizó correctamente. No se modificaron archivos de código ni se realizaron commits o publicaciones.
- La matriz relaciona los requisitos documentales con fuentes y secciones, y conserva pendientes de campo, autoría, aprobación humana, decisiones de diseño y formato. Los modelos nuevos no se presentan como reflejo verificado de una implementación.

Esta verificación es documental: no incluye ejecución de la aplicación, tests, instalación, entrenamiento ni auditoría técnica. Los controles de enlaces y conservación no acreditan validación institucional ni desempeño del sistema.

## 6. Acceso directo desde Obsidian

Tras la observación del usuario sobre la documentación en Obsidian, se comprobó que la aplicación estaba abierta en la nota antigua `docs/APUNTES_PRESENTACION_UNIVERSITARIA.md`, una entrada de compatibilidad. Se añadió `INICIO.md` en la raíz como portada navegable, un mapa nativo `MAPA_ACADEMICO.canvas`, propiedades y etiquetas en los cinco avances y marcadores del vault. Se conservaron las preferencias existentes.

Se abrió INICIO mediante el protocolo de Obsidian y se comprobó su selección tanto en el título de la ventana como en el estado guardado por la aplicación. El componente de control visual no estaba disponible; esta comprobación no acredita una inspección de la maquetación renderizada. Los apuntes Markdown son el contenido del vault, y las nuevas entradas facilitan encontrarlos desde la aplicación.
