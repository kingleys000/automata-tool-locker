---
aliases:
  - Avance 1 · Formulación
tags:
  - academico
  - avance
avance: 1
etapa: propuesta
---

# Avance 1 — Formulación

[Índice](README.md) · [Siguiente: fundamentación](AVANCE2_FUNDAMENTACION.md)

**Estado:** propuesta académica. Cotejada con la [transcripción de la plantilla académica](../Plantilla%20proyecto%20académico%20basado%20en%20IEEE.docx.md), apartados de portada e I–IV. Guía específica del avance 1 pendiente de recibir. No se atribuyen actividades de desarrollo a esta entrega.

## 1. Título y autores

**Sistema de préstamo de herramientas basado en autómatas finitos y verificación visual.**

| Dato | Información disponible y pendiente |
|---|---|
| Autores | Nómina completa y orden de autoría por confirmar con el equipo |
| Expositor mencionado previamente | Juan Diego Torres Molina figura como expositor en el guion anterior; ese dato no establece autoría única ni participación de otros integrantes |
| Institución, programa, asignatura, docente y grupo | Por confirmar; no inferirlos del nombre del repositorio |
| Laboratorio y ubicación | Por seleccionar y documentar |
| Fecha oficial de entrega | Por confirmar con el calendario docente |

La procedencia del nombre del expositor está registrada en [correcciones y pendientes](CORRECCIONES_Y_PENDIENTES.md). Debe confirmarse antes de una portada oficial.

## 2. Introducción

El préstamo de herramientas requiere relacionar disponibilidad, persona responsable, retiro, devolución y revisión del objeto. En un escenario académico, estas decisiones permiten estudiar cómo representar reglas discretas mediante estados y eventos y cómo relacionarlas con observaciones visuales y registros de información.

Se propone diseñar una solución para el ciclo de una unidad de martillo. La propuesta distinguirá la disponibilidad administrativa de la secuencia de interacción con un compartimiento. Una observación de imagen sería una entrada al proceso de decisión; la aceptación de una operación dependería de reglas y condiciones explícitas. La revisión de daños seguiría a cargo de una persona.

Los cinco avances organizan la formulación del problema, sus fundamentos, el método de trabajo, los requisitos y los modelos de diseño. La entrega actual ofrece esos documentos y no acredita un sistema programado, un modelo entrenado ni resultados experimentales.

El método previsto combina revisión de fuentes, indagación institucional pendiente y modelado de requisitos y estados. Su importancia académica reside en hacer explícitas las condiciones de cada decisión. El título incorpora el objeto y los medios de la propuesta; la población e institución se precisarán cuando se confirme el contexto solicitado por la plantilla.

## 3. Planteamiento del problema

**Situación por estudiar.** En un laboratorio que presta herramientas sería necesario responder: ¿qué unidad está disponible?, ¿quién es responsable de su retiro?, ¿qué permite registrar su devolución? y ¿quién autoriza su regreso al inventario disponible?

**Vacío de información.** No se dispone aquí de un diagnóstico institucional respaldado por observaciones, entrevistas o registros autorizados. Por tanto, no se afirma que una institución use cuadernos, pierda herramientas o presente demoras. Esos hechos deberán documentarse mediante los [instrumentos previstos](INSTRUMENTOS.md).

**Problema de diseño.** Se necesita formular un modelo que relacione el ciclo administrativo del préstamo con condiciones observables de retiro y devolución, sin confundir apariencia visual con identidad de una unidad ni con ausencia de daños.

**Consecuencias por contrastar.** Si no se puede reconstruir responsabilidad o disponibilidad, podrían producirse desacuerdos de asignación o devoluciones no conciliadas. Son riesgos hipotéticos que motivan la indagación, no consecuencias observadas ni cuantificadas en una institución.

**Pregunta orientadora:** ¿Cómo diseñar un sistema de préstamo de una unidad de herramienta que articule autómatas finitos, registro de responsables y verificación visual propuesta para representar retiros, devoluciones y revisión humana en un escenario académico delimitado?

La pregunta podrá precisarse cuando se seleccione el laboratorio y se contrasten sus reglas. La evidencia pendiente afecta la pertinencia del problema en ese contexto, no se reemplaza con la existencia de software.

## 4. Justificación

| Dimensión | Justificación de la propuesta | Resultado esperado y límite |
|---|---|---|
| Académica | Relacionar estados, eventos y lenguajes regulares con un proceso comprensible | Un modelo explicable con trazas; no una prueba empírica de eficacia |
| Social y organizativa | Vincular responsabilidad, disponibilidad e historial para solicitantes y encargado | Facilitar la reconstrucción de movimientos, sujeto a reglas y datos reales |
| Técnica | Separar observaciones inciertas y decisiones regladas | Diseñar respuestas ante evidencia insuficiente y eventos inválidos |
| Económica y de viabilidad | Acotar el caso a una unidad, una escena controlada y una estación local propuesta | Reducir la complejidad del diseño; costos, equipos y desempeño por estudiar, sin ahorros demostrados |

La reducción de pérdidas, errores o tiempos solo podría informarse como resultado después de contar con una línea base, una intervención y mediciones comparables. En esta entrega son beneficios potenciales, sin porcentajes ni ahorros atribuidos al proyecto.

## 5. Objetivos

**OG.** Diseñar una propuesta académica de sistema de préstamo de una unidad de herramienta que articule autómatas finitos, registro de responsables y verificación visual, con requisitos, modelos y criterios de revisión trazables.

| ID | Objetivo específico | Producto documental esperado |
|---|---|---|
| OE1 | Formular el problema, alcance y fundamentos mediante revisión de fuentes e identificación de vacíos del contexto, para sustentar la pertinencia de la propuesta | Avances 1–2, fuentes y preguntas de campo |
| OE2 | Definir la metodología y especificar actores, necesidades, requisitos y casos mediante análisis del proceso propuesto y criterios observables, para delimitar el comportamiento esperado | Avances 3–4, instrumentos y criterios de aceptación |
| OE3 | Modelar arquitectura, autómatas, datos e interfaces mediante diagramas, tablas y bocetos vinculados a requisitos, para estructurar la solución propuesta | Avance 5 y trazabilidad de componentes |
| OE4 | Revisar la coherencia documental mediante trazabilidad y recorridos de escritorio, para identificar contradicciones y establecer criterios de evaluación posterior | Matriz académica, recorridos de escritorio, registro de límites y pendientes |

Los objetivos se evalúan con documentos y argumentos. Construir software, entrenar un modelo o ejecutar ciclos físicos corresponde a una fase posterior y no es requisito de cumplimiento de estos objetivos actuales.

## 6. Alcance y delimitación

La unidad de análisis propuesta es un ciclo de préstamo y devolución de **una unidad de martillo**. Se proponen dos máquinas de estados coordinadas: inventario y operación. El diseño incluirá registro de responsables, historial, consulta de disponibilidad, devolución verificada y revisión humana.

Se estudiará la clasificación de una región de imagen en cinco categorías candidatas: martillo, destornillador, alicate, vacío y otros. Estas categorías no constituyen cinco herramientas prestables ni acreditan reconocimiento de ejemplares individuales. Equipos, umbrales y políticas de acceso permanecen sujetos a evaluación posterior.

Quedan fuera de la entrega actual la programación, ejecución, pruebas técnicas, entrenamiento, instalación física, mediciones de funcionamiento, despliegue institucional y validación de seguridad. No se presume que la solución esté implementada o que no exista código: simplemente no se usa como evidencia académica de estos avances.

## 7. Sustentación y repaso

**Idea para explicar:** “Proponemos diseñar reglas para relacionar disponibilidad, responsabilidad y devolución. Primero debemos confirmar el contexto; luego podremos valorar si el diseño atiende sus necesidades”.

- ¿Qué evidencia demostraría que el problema ocurre en el laboratorio elegido? Observaciones, entrevistas y documentos autorizados; todavía pendientes.
- ¿Por qué una sola unidad? Permite delimitar reglas y explicar transiciones sin introducir gestión de múltiples unidades.
- ¿Qué diferencia hay entre objetivo y beneficio? El objetivo produce un diseño revisable; la reducción de pérdidas es una expectativa que exige medición posterior.
- ¿Qué se entrega ahora? Cinco avances documentales y sus instrumentos de revisión, sin resultados de software.
