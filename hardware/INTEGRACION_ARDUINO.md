# Integración propuesta: caja, Arduino y reconocimiento

**VERSIÓN FUTURA OPCIONAL — 16/11/2026.** Este diseño queda fuera de la entrega actual, centrada en reconocimiento con objetos reales y dashboard con caja/puerta simuladas. [Alcance vigente](../docs/ALCANCE_ACTUAL.md).

Fecha: 16 de noviembre de 2026. **Documento de diseño y trabajo pendiente; no es una integración ya ejecutada.**

La investigación de componentes, tiendas y presupuesto en Colombia está en [COMPRAS_COLOMBIA.md](COMPRAS_COLOMBIA.md). Propone comprar un MG90S metálico posicional y fuente externa de 5 V / 3 A, sujetos a la prueba del mecanismo y a adaptar el soporte provisional del CAD. La barrera de presencia todavía requiere confirmar proveedor y especificaciones de la unidad.

## Estado comprobado

| Elemento | Estado |
|---|---|
| Caja, puerta, cuna y miniaturas | CAD y STL preliminares en `caja_v1/`, con visor local |
| Soporte del servo | Provisional, pendiente de medir la unidad y el brazo |
| Sujeción del Arduino y módulo de electrónica | No modelados todavía |
| Montaje de sensores | Plantilla genérica para interruptor; ubicación final y soporte de presencia pendientes |
| Motor Python, autómatas, base e interfaz | Existen; trabajan actualmente con hardware simulado |
| Adaptador Arduino por USB | No implementado |
| Firmware Arduino | No implementado ni cargado |
| Cámara del A25 y reconocimiento | Adaptador de cámara disponible; dataset propio y modelo entrenado pendientes |
| Prueba física de apertura, cierre y préstamo | No realizada |

La animación del visor 3D únicamente permite inspeccionar la geometría. No controla un Arduino ni certifica el acople del servo. La revisión local no encontró un dispositivo en `/dev/ttyACM*` o `/dev/ttyUSB*`; esto no determina qué componentes posee el usuario.

## Lista de materiales para el primer montaje

La propuesta usa Arduino Uno R3 por su conexión USB y facilidad para cablear. Si el usuario ya tiene una placa distinta, se debe adaptar el plan a su modelo y tensión lógica antes de definir la bandeja.

| Cantidad | Material | Condición |
|---|---|---|
| 1 | Arduino Uno R3 y cable USB de datos adecuado | Lógica de 5 V; dejar accesibles USB y reset |
| 1 | Microservo posicional, con brazo y tornillos | SG90 como referencia actual del CAD; confirmar unidad, recorrido y par necesario. Evitar una versión de rotación continua para este diseño |
| 1 | Fuente regulada para el servo | Tensión según fabricante y corriente suficiente para sus picos; seleccionar después de confirmar el servo |
| 2 | Microinterruptores de fin de carrera con palanca, COM y NO | Uno confirma puerta cerrada; otro, abierta |
| 1 par | Barrera infrarroja de presencia: emisor y receptor | Elegir una compatible con 5 V y receptor de colector abierto, como la referencia Adafruit; validar la polaridad real de su salida |
| 1 | LED rojo de 5 mm | Indicador de estado |
| 1 | LED verde de 5 mm | Indicador de estado |
| 2 | Resistencias de 330 Ω, 1/4 W | Una por LED |
| 1 | Protoboard y juego de cables Dupont | Prueba inicial fuera de la caja |
| 1 juego | Borneras/conectores y cableado de alimentación adecuado | Para fijar el montaje después de probarlo; no depender de contactos flojos de protoboard para el motor |
| 1 | Luz blanca difusa pequeña | Alimentación acorde con el módulo elegido; ilumina el interior, independientemente de los LED de estado |
| 1 juego | Tornillos, arandelas, separadores aislantes y tuercas | Pivotes M3, placa, sensores y brazo del servo; longitudes según montaje |
| 2 | Correas de velcro | Sujeción del A25 con funda |
| 1 juego | Piezas impresas | Primero pruebas de encaje; después el cuerpo completo |

El A25 y el computador forman parte del montaje. El programa de reconocimiento se ejecuta en el computador. Una unidad de herramienta entra cada vez en una zona definida. La barrera detecta que se ocupa esa zona; la cámara determina qué objeto es. El haz tiene que quedar a una altura y posición donde las tres miniaturas lo interrumpan de forma repetible.

## Distribución física propuesta

- A25 arriba, en su cuna, con cámaras traseras hacia el fondo y cable accesible.
- Servo junto al pivote superior de la puerta. Las bisagras sostienen el peso; el brazo transmite el movimiento.
- LED rojo y verde en la jamba frontal derecha, donde ya hay orificios en el CAD.
- Fin de carrera de cierre accionado por la puerta al llegar al cierre; el de apertura, al llegar al ángulo calibrado. Las órdenes enviadas al servo no sustituyen estas lecturas.
- Barrera de presencia a ambos lados de la zona de apoyo. Requiere añadir alojamientos cuando se elija el sensor.
- Luz blanca bajo el techo, fuera del campo directo de la lente, para evitar brillos.
- **Módulo trasero desmontable para Arduino y conexiones**, debajo del voladizo de la cuna. Debe incorporar separadores, salida USB, entrada de alimentación y alivio de tensión de los cables. Es una propuesta de ubicación, aún no una pieza STL.

No fijar la placa suelta ni usar su conector como soporte mecánico. El módulo trasero permitirá cambiar conexiones sin desmontar la cámara ni alterar la escena de reconocimiento.

## Cableado propuesto para Uno R3

| Elemento | Conexión |
|---|---|
| USB de Arduino | Computador; datos y alimentación de la placa |
| Señal del servo | D9 |
| Positivo del servo | Positivo de su fuente externa regulada |
| Negativo del servo | Negativo de su fuente externa y GND de Arduino |
| LED rojo | D5 → 330 Ω → ánodo; cátodo → GND |
| LED verde | D6 → 330 Ω → ánodo; cátodo → GND |
| Fin de carrera cerrado | COM → GND; NO → D2; configurar INPUT_PULLUP |
| Fin de carrera abierto | COM → GND; NO → D3; configurar INPUT_PULLUP |
| Receptor de barrera | Alimentación según su ficha, GND y señal → D4; pull-up si es colector abierto |
| Emisor de barrera | Alimentación según su ficha |
| Luz blanca interior | Fuente correspondiente al módulo; no alimentarla desde un pin digital |

Con los interruptores propuestos, LOW significa accionado. El firmware deberá filtrar el rebote y detectar la combinación imposible de ambos finales de carrera activados simultáneamente. Para una barrera distinta a la referencia, no asumir que LOW significa presencia sin comprobarlo.

La fuente del servo y Arduino comparten GND. El positivo de esa fuente no se conecta al pin 5 V del Arduino mientras la placa está alimentada por USB. La ficha de TowerPro SG90 publica 4,8 V como tensión de operación; no se presupone que una unidad comercial diferente tenga idénticas especificaciones. La selección de fuente y el soporte final se hacen con el modelo concreto.

## Integración del programa

Se integrará en el **portal principal del puerto 8000**, donde ya están la cámara, los préstamos y la base SQLite. El simulador educativo del puerto 8001 y el visor CAD del 8002 siguen siendo herramientas de demostración y revisión.

```mermaid
flowchart LR
  A[A25 con DroidCam] -->|Video| C[Python: cámara y reconocimiento]
  C --> E[Motor de autómatas y SQLite]
  UI[Portal de control] --> E
  E <-->|Adaptador USB serial| MCU[Arduino]
  MCU --> S[Servo]
  MCU --> L[LED rojo y verde]
  FC[Finales de carrera] --> MCU
  P[Barrera de presencia] --> MCU
```

Cambios a implementar:

| Parte del proyecto | Trabajo |
|---|---|
| Nuevo firmware `hardware/arduino/locker/locker.ino` | Servo, sensores, antirrebote, LED, estado periódico, tiempos máximos y tratamiento de pérdida de conexión |
| `app/hardware.py` y nuevo adaptador serial | Ampliar el contrato actual; comunicación USB con pySerial, identificación de placa, comandos y lecturas reales |
| `app/engine.py` | Recibir observaciones físicas desde un canal interno; confirmar apertura/cierre solo por sensores, identificar incidencias y mantener la evidencia visual nueva tras cierre |
| `app/web.py` | Seleccionar el adaptador, arrancarlo y detenerlo; exponer diagnóstico de conexión y rechazar los controles de sensores simulados cuando se use hardware real |
| `config.json` | Añadir modo de hardware, puerto serial, velocidad, tiempos y parámetros de calibración, conservando simulación por defecto hasta completar la puesta en marcha |
| `templates/portal.html` y `static/app.js` | Indicadores de placa, sensores, fallos y modo real; reemplazar las confirmaciones manuales de sensores por lecturas físicas |
| Pruebas | Protocolo serial, pérdida de conexión, reinicio, eventos repetidos, sensores contradictorios y ciclo completo con adaptador controlado |

El contrato actual solo tiene `request("abrir"/"cerrar")`. No basta con cambiar ese método: también hace falta el camino de retorno desde los sensores y la salida de LED. Las lecturas físicas deben registrarse con origen de hardware, sin etiquetarlas como simulación.

### Contrato de comunicación a concretar

- USB serial local, por ejemplo 115200 baudios, con mensajes delimitados y tamaño máximo fijo.
- Cada orden lleva identificador y sesión de conexión. Una confirmación de recepción significa que se recibió la orden, no que terminó el movimiento.
- Arduino reporta estado de ambos finales de carrera, presencia, movimiento y fallos; Python traduce esos datos en eventos del motor.
- Repetir una orden con el mismo identificador no inicia otro movimiento. Tras un reinicio se descartan órdenes antiguas y se pide estado nuevo.
- El estado físico comienza como desconocido hasta recibir lecturas recientes; no reutilizar el valor persistido de puerta cerrada para autorizar la primera operación.
- Las órdenes físicas no pueden deshacerse con un rollback SQLite. Preparar una cola de órdenes confirmadas por la transacción y gestionar explícitamente envío, recepción y resultado antes de completar el préstamo.
- Establecer tiempos máximos de movimiento y de ausencia de mensajes. Si se desconecta el USB o falta la confirmación del sensor, pasar a incidencia sin registrar una operación exitosa ni reanudar movimiento automáticamente.
- Calibrar los extremos en banco; al arrancar no forzar ciegamente la puerta hacia una posición supuesta.

Estos puntos son requisitos de la implementación futura, no funciones disponibles hoy.

## Secuencia de funcionamiento prevista

1. Conectar Arduino, iniciar la cámara y confirmar hardware operativo, puerta cerrada, presencia y reconocimiento estable del martillo.
2. El usuario pulsa **Solicitar**. Python autoriza la reserva y envía abrir; Arduino acciona el servo.
3. El sensor confirma apertura; se permite retirar la herramienta. LED verde durante la operación autorizada.
4. Cámara y barrera indican compartimiento vacío. El operador pulsa **Cerrar** después de retirar la mano.
5. El servo cierra; el sensor confirma el cierre. Python exige imágenes nuevas después de esa confirmación y solo entonces registra el préstamo.
6. Para devolver se sigue la secuencia equivalente, con el compartimiento vacío al inicio y el martillo presente al final. El inventario pasa a revisión antes de volver a disponible.
7. Una desconexión, contradicción o tiempo agotado produce incidencia; LED rojo intermitente y recuperación explícita.

En la lógica existente, rojo fijo significa herramienta no disponible, verde significa operación en curso y ambos apagados significa disponible/inactiva. No usar el reconocimiento del objeto como detector de ausencia de mano ni cerrar por el simple transcurso de un tiempo.

## Orden práctico y criterios de aceptación

1. **Confirmar componentes y medidas.** Modelo de placa, servo, brazo, interruptores, barrera y medidas del A25 con funda. Con esto se cierran los soportes del CAD.
2. **Probar en mesa.** Arduino y protoboard: los LED responden, cada sensor cambia independientemente y el servo recorre sus extremos sin brazo unido a la puerta.
3. **Implementar y comprobar el enlace.** Abrir/cerrar desde Python, confirmar por sensores, repetir órdenes y desconectar USB para verificar incidencias. Primero con adaptadores controlados; luego con la placa real.
4. **Montar la mecánica.** Bisagras con giro libre, servo calibrado, finales de carrera ajustados y cables fijados. Comprobar corriente, atascos y holguras antes de completar el recinto.
5. **Preparar visión.** Cámara fija, luz constante, ROI con herramienta completa; capturar las cinco clases con sesiones separadas, entrenar y evaluar. No se incluyen imágenes ni métricas ficticias.
6. **Validar integración.** Diez ciclos físicos documentados, pruebas de herramienta incorrecta, interrupción de cámara, desconexión del Arduino, puerta que no llega al sensor y reinicio durante una operación.

Un ciclo simulado o una animación 3D no cumple el criterio de validación física. La entrega funcional debe identificar versión de código, firmware, componentes, modelo de visión y resultados de las pruebas.

## Referencias

- [Arduino Uno R3](https://docs.arduino.cc/hardware/uno-rev3/): placa y recursos oficiales.
- [Arduino: servos y alimentación](https://support.arduino.cc/hc/en-us/articles/360017053760-Troubleshoot-servo-motors): fuente externa y tierra común.
- [TowerPro SG90](https://towerpro.com.tw/product/sg90-analog/): referencia dimensional y eléctrica provisional.
- [Adafruit: barrera infrarroja con Arduino](https://learn.adafruit.com/ir-breakbeam-sensors/arduino): receptor de colector abierto, alimentación y entrada D4.
- [pySerial](https://pyserial.readthedocs.io/en/stable/pyserial_api.html): comunicación serial y tiempos de espera.
