1. # **PLANTILLA DE PROYECTO DE INGENIERÍA DE SISTEMAS**

1. ## **Configuración general del documento en Word**

Como primera actividad está configurar el documento así:

| Elemento | Configuración recomendada |
| ----- | ----- |
| Tamaño de papel | Carta (Letter) |
| Ancho | 21,59 cm |
| Alto | 27,94 cm |
| Márgenes superior | 1,9 cm |
| Margen inferior | 2,54 cm |
| Margen izquierdo | 1,9 cm |
| Margen derecho | 1,9 cm |
| Fuente principal | Times New Roman |
| Tamaño texto | 10 pt |
| Interlineado | Sencillo |
| Espacio antes | 0 pt |
| Espacio después | 0 pt |
| Alineación | Justificada |
| Sangría primera línea | 0 cm |
| Columnas | 2 columnas para el cuerpo técnico |
| Separación entre columnas | Aproximadamente 0,64 cm |
| Numeración | Secciones con números romanos |
| Color del texto | Negro |
| Idioma | Español |
| Citas | IEEE: \[1\], \[2\], \[3\]... |

| Estilo Word | Nivel IEEE | Fuente | Tamaño | Negrita | Mayúsculas | Alineación |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| Título 1 | Sección principal (I., II., III., …) | Times New Roman | 10 pt | Sí | MAYÚSCULAS | Centrado |
| Título 2 | Subsección (A., B., C., …) | Times New Roman | 10 pt | Sí | Tipo oración | Izquierda |
| Título 3 | Sub-subsección (1., 2., 3., ...) | Times New Roman | 10 pt | Sí | Tipo oración | Izquierda |

**Nota 1:** El presente documento es una configuración académica recomendada, más no los parámetros universales obligatorios de IEEE, ya que IEEE proporciona plantillas Word oficiales para sus diferentes publicaciones. 

**Nota 2: ¿Por qué dos columnas?** La estructura de dos columnas es característica de muchos documentos técnicos IEEE y permite presentar bastante información de forma compacta.

**Portada →** una columna  
**Resumen →** una columna  
**Palabras clave →** una columna  
**Desarrollo del proyecto →** dos columnas  
**Referencias →** dos columnas

Esto permitirá que el documento tenga apariencia de artículo/proyecto técnico profesional, sin sacrificar los componentes académicos necesarios.

2. ## **Estructura completa del proyecto**

El documento debe quedar organizado así:

PORTADA

TÍTULO DEL PROYECTO  
AUTORES  
INSTITUCIÓN  
ASIGNATURA  
DOCENTE  
SEMESTRE  
AÑO

TABLA DE CONTENIDO  
LISTA DE TABLAS  
LISTA DE ILUSTRACIONES  
LISTA DE ANEXOS

RESUMEN

PALABRAS CLAVE

I. INTRODUCCIÓN

II. PLANTEAMIENTO DEL PROBLEMA

III. JUSTIFICACIÓN

IV. OBJETIVOS  
    A. Objetivo general  
    B. Objetivos específicos

V. ANTECEDENTES Y MARCO TEÓRICO  
    A. Antecedentes  
    B. Marco conceptual  
    C. Marco tecnológico  
    D. Marco legal y normativo *(cuando aplique)*  
    E. Estado del arte

VI. METODOLOGÍA  
    A. Enfoque  
    B. Tipo de proyecto  
    C. Fases  
    D. Herramientas

VII. ANÁLISIS DEL PROBLEMA  
    A. Descripción de la situación actual  
    B. Requerimientos  
    C. Actores  
    D. Procesos

VIII. DISEÑO DE LA SOLUCIÓN  
    A. Arquitectura  
    B. Diseño funcional  
    C. Diseño de datos  
    D. Interfaces

IX. DESARROLLO E IMPLEMENTACIÓN

X. PRUEBAS Y VALIDACIÓN

XI. RESULTADOS

XII. DISCUSIÓN

XIII. CONCLUSIONES

XIV. TRABAJO FUTURO

REFERENCIAS

ANEXOS

3. ## **PORTADA**

Debe contener:

**Nombre de la institución**  
**Programa académico**  
**Asignatura**  
**Título del proyecto**  
**Autores**  
**Docente**  
**Semestre**  
**Ciudad**  
**Año**

**Ejemplo:**  
**UNIVERSIDAD XXXXX**  
**FACULTAD DE INGENIERÍA**  
**PROGRAMA DE INGENIERÍA DE SISTEMAS**  
**DESARROLLO DE UN SISTEMA WEB PARA LA GESTIÓN DE INVENTARIOS EN PEQUEÑAS EMPRESAS**  
Presentado por:  
Juan Pérez  
María Rodríguez  
Carlos Gómez  
Asignatura: Ingeniería de Software  
Docente: XXXXX  
Cúcuta, Norte de Santander  
2026

4. ## **TÍTULO DEL PROYECTO**

El título debe responder:

**¿Qué se va a desarrollar? \+ ¿para quién? \+ ¿dónde o con qué propósito?**

**Ejemplo:**  
Desarrollo de una aplicación web para la gestión de inventarios de pequeñas empresas comerciales de Cúcuta  
Evitar

* "Mi proyecto"   
* "Proyecto final"   
* "Sistema innovador"   
* "Nueva aplicación"   
* "El mejor sistema..." 

5. ## **RESUMEN**

El resumen debe ser un solo párrafo, breve y autosuficiente.  
IEEE recomienda para artículos un resumen de hasta aproximadamente **250 palabras**, sin referencias, notas al pie ni ecuaciones. 

Debe responder:  
**¿Cuál es el problema?  \+ ¿Qué se propone? \+ ¿Cómo se desarrolló?  \+ ¿Qué se obtuvo?  \+ ¿Cuál es el aporte?** 

**Ejemplo:**  
Este proyecto presenta el desarrollo de \_\_\_\_\_\_\_\_\_\_\_\_, orientado a solucionar \_\_\_\_\_\_\_\_\_\_\_\_. El problema identificado se relaciona con \_\_\_\_\_\_\_\_\_\_\_\_. Para abordar esta situación se empleó \_\_\_\_\_\_\_\_\_\_\_\_, utilizando herramientas como \_\_\_\_\_\_\_\_\_\_\_\_. El sistema/prototipo propuesto permite \_\_\_\_\_\_\_\_\_\_\_\_. Los resultados obtenidos evidencian \_\_\_\_\_\_\_\_\_\_\_\_. Se concluye que \_\_\_\_\_\_\_\_\_\_\_\_.

No deben escribir el resumen al inicio del semestre.  
Debe construirse al final, cuando el proyecto esté desarrollado.

6. ## **PALABRAS CLAVE**

Debajo del resumen:  
**Palabras clave** IEEE recomienda utilizar aproximadamente **3 a 5 palabras o expresiones clave**. 

**Ejemplo:**  
Sistema de información, desarrollo web, bases de datos, gestión de inventarios, Python.

7. ## **I. INTRODUCCIÓN**

La introducción debe permitir que una persona que no conoce el proyecto pueda entender rápidamente:

* contexto;   
* problema;   
* importancia;   
* propuesta;   
* metodología general;   
* estructura del documento. 

**Estructura recomendada**  
**Párrafo 1:** contexto general.  
**Párrafo 2:** situación problemática.  
**Párrafo 3:** necesidad identificada.  
**Párrafo 4:** propuesta.  
**Párrafo 5:** metodología general.  
**Párrafo 6:** organización del documento.

**Ejemplo de cierre**  
El presente documento se estructura de la siguiente manera. La Sección II presenta el planteamiento del problema; la Sección III expone la justificación; la Sección IV presenta los objetivos; la Sección V desarrolla los antecedentes y fundamentos teóricos; la Sección VI describe la metodología; las Secciones VII a X presentan el análisis, diseño, implementación y pruebas; finalmente, las Secciones XI a XIV presentan los resultados, discusión, conclusiones y trabajo futuro.

8. ## **II. PLANTEAMIENTO DEL PROBLEMA**

El estudiante debe demostrar que existe realmente un problema que vale la pena solucionar.  
Debe incluir:

1. **Contexto**

¿Dónde ocurre?

2. **Situación actual**

¿Cómo se realiza actualmente el proceso?

3. **Problema**

¿Qué está funcionando mal?

4. **Consecuencias**

¿Qué ocurre si no se soluciona?

5. **Pregunta problema**

La pregunta problema debería integrar, de manera general, cuatro elementos:  
**La situación problemática:** ¿qué situación necesita ser mejorada o solucionada?   
**La solución o acción tecnológica:** ¿qué se propone hacer para atenderla?   
**El objeto o población beneficiaria:** ¿a quién, qué proceso o qué organización está dirigida?   
**El contexto:** ¿dónde se presenta la situación?   
Una estructura útil para los estudiantes es:

**¿Cómo \+ solución tecnológica \+ para qué \+ población/proceso \+ contexto?**

**Ejemplo**  
¿Cómo desarrollar un sistema web que permita mejorar la gestión y control de inventarios en pequeñas empresas comerciales de Cúcuta?

9. ## **III. JUSTIFICACIÓN**

Debe responder:  
**¿Por qué vale la pena realizar este proyecto?**  
Se recomienda abordar cuatro dimensiones:  
**Justificación tecnológica**  
¿Qué mejora tecnológica proporciona?  
**Justificación social**  
¿A quién beneficia?  
**Justificación económica**  
¿Permite reducir costos, tiempos o errores?  
**Justificación académica**  
¿Qué conocimientos de Ingeniería de Sistemas permite aplicar?

10. ## **IV. OBJETIVOS**

**A. Objetivo general**  
Debe expresar qué se pretende lograr con el proyecto completo. En la redacción se debe responder a las preguntas ¿Qué?, ¿Cómo? y ¿Para qué?

**Ejemplo:**  
Desarrollar un sistema web para optimizar la gestión de inventarios de pequeñas empresas comerciales mediante el registro, consulta y control de productos.

**B. Objetivos específicos**  
Entre 3 y 5\.  
Deben representar etapas reales del proyecto y cada uno debe responder a las preguntas ¿Qué?, ¿Cómo? y ¿Para qué?  
**Ejemplo:**

* Analizar los procesos actuales relacionados con la gestión de inventarios, mediante la observación de los procedimientos y el levantamiento de información con los usuarios involucrados, con el propósito de reconocer las necesidades, dificultades y oportunidades de mejora que orientarán la solución tecnológica.  
* Establecer los requerimientos funcionales y no funcionales del sistema, a partir de la información recopilada durante el análisis y de las necesidades identificadas en los procesos actuales, para definir las características, restricciones y funcionalidades que deberá cumplir la solución propuesta.  
* Diseñar la arquitectura del sistema y el modelo de base de datos, empleando herramientas de modelado y principios de diseño de sistemas de información, con el fin de estructurar de manera organizada los componentes, procesos y datos necesarios para el funcionamiento de la solución.  
* Desarrollar los módulos principales del sistema, mediante la aplicación de los requerimientos y diseños previamente establecidos y utilizando las tecnologías de desarrollo seleccionadas, para proporcionar las funcionalidades necesarias que permitan atender las necesidades identificadas en la gestión de inventarios.  
* Validar el funcionamiento de la solución desarrollada, mediante la ejecución de pruebas funcionales y la verificación del cumplimiento de los requerimientos definidos, con el propósito de identificar errores, comprobar el comportamiento esperado del sistema y determinar el nivel de cumplimiento de los objetivos planteados. 

**Regla fundamental**  
Los objetivos deben poder comprobarse o medirse.  
No utilizar:  
"Conocer..."  
"Aprender..."  
"Comprender..."  
Mejor:  
Analizar, diseñar, implementar, desarrollar, evaluar, validar, comparar.

11. ## **V. ANTECEDENTES Y MARCO TEÓRICO**

Esta sección es fundamental ya que aquí es donde se plasman todos los temas que se investigaron **antes de programar**.  
**A. Antecedentes**  
Buscar proyectos, artículos, tesis o sistemas similares.  
Para cada antecedente:

* autor;   
* año;   
* título;   
* problema;   
* metodología;   
* solución;   
* resultados;   
* aporte al proyecto actual. 

**B. Marco conceptual**  
Definir conceptos fundamentales.  
Ejemplo:

* Sistema de información.   
* Base de datos.   
* CRUD.   
* API.   
* Desarrollo web.   
* Seguridad informática. 

**C. Marco tecnológico**  
Explicar las tecnologías utilizadas.  
Ejemplo:

* Python.   
* Java.   
* JavaScript.   
* PostgreSQL.   
* MySQL.   
* HTML.   
* CSS.   
* Git. 

**D. Estado del arte**  
Analizar qué soluciones similares existen actualmente.  
**No se trata de copiar definiciones de Internet.**  
Los estudiantes deben **investigar, comparar y citar**.

12. ## **VI. METODOLOGÍA**

Aquí deben explicar:  
**¿Cómo se desarrollará el proyecto?**  
Por ejemplo:  
**Fase 1\. Análisis**  
Identificación del problema y requerimientos.  
**Fase 2\. Diseño**  
Diseño de arquitectura, base de datos e interfaces.  
**Fase 3\. Desarrollo**  
Programación de módulos.  
**Fase 4\. Pruebas**  
Validación del sistema.  
**Fase 5\. Implementación**  
Puesta en funcionamiento.  
**Fase 6\. Evaluación**  
Análisis de resultados.

IEEE señala que la metodología debe explicar claramente **qué se hizo y cómo se hizo**, con suficiente detalle para permitir comprender o reproducir el trabajo. 

13. ## **VII. ANÁLISIS DEL PROBLEMA**

Esta sección es especialmente importante para proyectos de ingeniería de Sistemas.  
Debe contener:  
**A. Situación actual**  
Descripción del proceso existente.  
**B. Actores**  
**Ejemplo:**

* Administrador.   
* Cliente.   
* Empleado.   
* Proveedor. 

**C. Requerimientos funcionales**  
**Ejemplo:**  
RF01. El sistema deberá permitir registrar usuarios.  
RF02. El sistema deberá permitir modificar productos.  
RF03. El sistema deberá generar reportes.  
**D. Requerimientos no funcionales**  
**Ejemplo:**  
RNF01. El sistema deberá responder en menos de 3 segundos.  
RNF02. El sistema deberá proteger las contraseñas mediante mecanismos de cifrado apropiados.  
**E. Casos de uso**  
Aquí pueden incorporar diagramas UML.

14. ## **VIII. DISEÑO DE LA SOLUCIÓN**

Debe responder:  
**¿Cómo se construirá la solución?**  
Puede incluir:  
**Arquitectura del sistema**  
**Por ejemplo:**  
Usuario  
   ↓  
Interfaz  
   ↓  
Lógica de negocio  
   ↓  
Base de datos  
**Diseño de base de datos**

* Modelo entidad-relación.   
* Modelo relacional.   
* Tablas.   
* Relaciones.   
* Llaves primarias.   
* Llaves foráneas. 

**Diseño de interfaces**  
Incluir prototipos:  
**Fig. 1\. Diseño de la pantalla de inicio.**  
**Diseño de procesos**  
Diagramas de flujo, UML, BPMN, etc.

15. ## **IX. DESARROLLO E IMPLEMENTACIÓN**

Aquí comienza a evidenciarse el **producto construido durante el semestre**.  
Debe documentarse:

* lenguaje utilizado;   
* herramientas;   
* entorno de desarrollo;   
* estructura del proyecto;   
* módulos;   
* clases;   
* funciones;   
* base de datos;   
* interfaces;   
* integración;   
* dificultades encontradas;   
* soluciones implementadas. 

**Importante**  
No colocar 20 páginas de código.  
El código fuente debe estar en el repositorio correspondiente.  
En el documento se deben mostrar **fragmentos de código relevantes**, explicándolos.

16. ## **X. PRUEBAS Y VALIDACIÓN**

Cada proyecto debe demostrar que **funciona**.  
Puede utilizarse una tabla:

**TABLA I**  
**PRUEBAS FUNCIONALES DEL SISTEMA**

| ID | Funcionalidad | Entrada | Resultado esperado | Resultado obtenido | Estado |
| :---- | :---- | :---- | :---- | :---- | :---- |
| PF01 | Inicio de sesión | Usuario válido | Acceso | Acceso | Aprobada |
| PF02 | Registro | Datos válidos | Usuario creado | Usuario creado | Aprobada |
| PF03 | Consulta | Producto existente | Mostrar producto | Mostrado | Aprobada |

Adicionalmente, es indispensable que las pruebas y validaciones no solo sean realizadas por el equipo desarrollador del proyecto, sino por otros usuarios finales, de quienes se deberá registrar los comentarios, observaciones, propuestas de mejora, etc.

IEEE recomienda utilizar tablas para presentar valores exactos y figuras para tendencias o información visual. 

17. ## **XI. RESULTADOS**

Aquí se responde:  
**¿Qué se consiguió?**  
No debe repetirse la metodología.  
Puede incluir:

* funcionalidades desarrolladas;   
* porcentaje de cumplimiento;   
* resultados de pruebas;   
* tiempos;   
* comparación antes/después;   
* satisfacción de usuarios;   
* indicadores. 

**Ejemplo:**  
De las 20 pruebas funcionales ejecutadas, 19 fueron satisfactorias, correspondiente a un nivel de cumplimiento del 95 %.

18. ## **XII. DISCUSIÓN**

Esta es una sección que muchos estudiantes olvidan.  
No basta con decir:  
"El sistema funcionó."  
Deben interpretar:  
¿Qué significan los resultados?  
**Por ejemplo:**  
Los resultados muestran que la implementación del módulo de inventario permitió reducir los errores asociados al registro manual. Este comportamiento coincide con los resultados reportados por \[4\], quienes identificaron mejoras en la trazabilidad de los procesos después de implementar sistemas automatizados.  
IEEE recomienda que la discusión explique qué significan los resultados y cuál es su importancia. 

19. ## **XIII. CONCLUSIONES**

Las conclusiones deben estar directamente relacionadas con los objetivos.  
Una excelente técnica es:

| Objetivo | Resultado | Conclusión |
| ----- | ----- | ----- |
| Analizar | Se identificaron 5 procesos | Se logró caracterizar... |
| Diseñar | Se creó la arquitectura | Se estableció... |
| Implementar | Se desarrollaron 4 módulos | Se implementó... |
| Validar | 95 % pruebas satisfactorias | Se validó... |

**Regla**  
**Cada objetivo debe tener evidencia de cumplimiento.**  
No introducir información nueva en las conclusiones.

20. ## **XIV. TRABAJO FUTURO**

Aquí se presentan funcionalidades que no se desarrollaron, pero podrían incorporarse posteriormente.  
Ejemplo:

* Aplicación móvil.   
* Integración con inteligencia artificial.   
* Sistema de notificaciones.   
* Integración con pagos electrónicos.   
* Analítica predictiva.   
* Implementación en la nube. 

Esto ayuda a comprender que un proyecto tecnológico puede tener **evolución posterior**.

21. ## **TABLAS EN IEEE**

Las tablas deben identificarse mediante números romanos:

**TABLA I**  
**CARACTERÍSTICAS DE LOS USUARIOS**  
Luego:

| Tipo | Cantidad |
| ----- | ----- |
| Administradores | 5 |
| Empleados | 20 |
| Clientes | 100 |

En el texto:  
Como se observa en la **Tabla I**, la mayoría de los usuarios corresponde a clientes.  
IEEE exige que las primeras menciones de tablas y figuras aparezcan en **orden numérico**. 

22. ## **FIGURAS**

Las figuras se numeran con números arábigos:  
**Fig. 1\. Arquitectura general del sistema.**  
**Fig. 2\. Diagrama de casos de uso.**  
**Fig. 3\. Interfaz principal del sistema.**  
IEEE utiliza específicamente la abreviatura **“Fig.”** al hacer referencia a una figura dentro del texto. 

**Regla para los estudiantes**  
Nunca:  
"En la imagen anterior..."  
Mejor:  
"Como se observa en la Fig. 2..."  
**Calidad**  
Para gráficos e imágenes, IEEE recomienda imágenes de alta resolución; para gráficos no vectoriales, señala más de **300 dpi** para color/grises y más de **600 dpi** para gráficos lineales en blanco y negro. 

23. ## **CITAS IEEE**

Esta es probablemente una regla primordial, ya que el incumplimiento de la misma, puede llevar al rechazo o desaprobación de un proyecto.  
**Una fuente**  
La computación en la nube permite acceder a recursos informáticos bajo demanda \[1\].  
**Dos fuentes**  
Diversos autores han estudiado esta problemática \[1\], \[2\].  
**Varias consecutivas**  
Esta problemática ha sido ampliamente estudiada \[3\]–\[6\].  
**Una afirmación con una fuente concreta**  
El aprendizaje basado en proyectos favorece la participación activa del estudiante \[7\].

1. ### ¿Dónde colocar la cita?

La cita debe aparecer inmediatamente después de la información tomada de la fuente.  
**Ejemplo:**  
Incorrecto:  
Python es un lenguaje de programación interpretado y de alto nivel. Es utilizado ampliamente en educación. \[1\]  
Si \[1\] solo respalda la primera afirmación, es ambiguo.  
Mejor:  
Python es un lenguaje de programación interpretado y de alto nivel \[1\]. Su utilización en contextos educativos también ha sido documentada en diferentes investigaciones \[2\].

**26\. REFERENCIAS**  
Las referencias aparecen al final:  
**REFERENCES**  
Y se enumeran:  
\[1\] A. Apellido, “Título del artículo,” Nombre de la revista,  
    vol. 10, no. 2, pp. 20–30, 2025\.

\[2\] A. Apellido, Título del libro. Ciudad, País:  
    Editorial, 2024\.

\[3\] Organización, “Título de la página,” sitio web.  
    \[Online\]. Available: URL. \[Accessed: Aug. 29, 2026\].

IEEE recomienda incluir únicamente referencias que realmente respalden el trabajo, evitando agregar fuentes simplemente para aumentar la bibliografía. 

2. ### Regla de oro de las referencias

Debe existir correspondencia:  
**Cita en el texto → Referencia**  
y  
**Referencia → Cita en el texto**

**Por ejemplo:**  
En el texto:  
La inteligencia artificial está transformando la educación \[8\].  
Al final:  
\[8\] A. Autor, “Artificial intelligence in education...”  
No debe existir una referencia \[15\] que nunca se mencione en el documento.

24. ## **ECUACIONES**

Cuando el proyecto utilice cálculos, las ecuaciones deben estar claramente presentadas y numeradas cuando sea necesario.  
**Ejemplo:**  
**$P=\frac{Na}{Nt}X\ 100$**               (1)  
Luego:  
El porcentaje de aprobación se calculó mediante (1).

25. ## **CÓDIGO FUENTE**

Para proyectos de Ingeniería de Sistemas, se recomienda establecer esta regla:  
**NO:**  
20 páginas de código.  
**SÍ:**  
def calcular\_promedio(notas):  
    return sum(notas) / len(notas)

Y posteriormente:  
El fragmento de código anterior implementa la función encargada de calcular el promedio de las calificaciones registradas.  
El **código completo** debe estar en un repositorio o archivo complementario.

26. ## **ANEXOS**

Los anexos pueden incluir:

* manual de usuario;   
* encuestas;   
* entrevistas;   
* código fuente;   
* capturas adicionales;   
* diagramas completos;   
* diccionario de datos;   
* documentación técnica;   
* evidencias de pruebas. 

**Ejemplo:**  
**ANEXO A**  
Instrumento de recolección de información  
**ANEXO B**  
Manual de usuario  
**ANEXO C**  
Evidencias de pruebas

27. ## **CRONOGRAMA**

Aquí está, en mi opinión, la parte más útil para tu asignatura.  
En lugar de pedir el proyecto completo al final, puedes convertirlo en un **proyecto incremental**.  
**Semana 1–2**  
**Problema \+ idea**  
Producto:  
Título preliminar \+ problema \+ pregunta problema.  
**Semana 3–4**  
**Investigación**  
Producto:  
Antecedentes \+ referencias \+ marco conceptual.  
**Semana 5**  
**Objetivos**  
Producto:  
Objetivo general \+ específicos.  
**Semana 6–7**  
**Análisis**  
Producto:  
Actores \+ requerimientos \+ casos de uso.  
**Semana 8–9**  
**Diseño**  
Producto:  
Arquitectura \+ base de datos \+ diagramas.  
**Semana 10–13**  
**Programación**  
Producto:  
Prototipo funcional.  
**Semana 14**  
**Pruebas**  
Producto:  
Matriz de pruebas.  
**Semana 15**  
**Resultados**  
Producto:  
Resultados \+ análisis.  
**Semana 16**  
**Documento final**  
Producto:  
Proyecto completo en formato IEEE.  
Esto convierte el proyecto en un **hilo conductor del aprendizaje**, en lugar de convertirlo en una tarea que los estudiantes intentan construir durante las últimas semanas.

**Reglas generales del proyecto: “10 mandamientos"**  
**1\.** Cada proyecto nace de la idea de proyecto elegida, del listado de ideas de proyectos.  
**2\.** Todo problema debe estar respaldado por **evidencia**.  
**3\.** Toda información tomada de otra fuente debe estar **citada**.  
**4\.** Toda cita utilizada debe aparecer en **Referencias**.  
**5\.** Toda figura debe tener número y título.  
**6\.** Toda tabla debe tener número y título.  
**7\.** Toda figura o tabla debe ser mencionada en el texto.  
**8\.** Todo objetivo debe tener una evidencia de cumplimiento.  
**9\.** El código debe estar documentado, no simplemente pegado.  
**10\.** El documento debe demostrar el proceso:  
**PROBLEMA → ANÁLISIS → DISEÑO → DESARROLLO → PRUEBAS → RESULTADOS → CONCLUSIONES.**  
