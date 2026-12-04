# Componentes y presupuesto de compra — Colombia

**PRESUPUESTO PARA VERSIÓN FUTURA OPCIONAL — 16/11/2026.** Estas compras no son necesarias para la entrega actual de reconocimiento físico y caja virtual. Se conserva la investigación como referencia histórica. [Alcance vigente](../docs/ALCANCE_ACTUAL.md).

Investigación del **16 de noviembre de 2026**, en **pesos colombianos (COP)** salvo donde se indique USD. Ciudad de entrega pendiente. Corresponde al prototipo de caja con cámara Samsung A25, puerta accionada por servo, indicadores y tres herramientas de demostración.

**Presupuesto orientativo: $160.000–$190.000 de electrónica y accesorios; reservar otros $180.000–$350.000 para impresión. Total redondeado: $340.000–$540.000, más envíos.** La impresión es una previsión propia, no una cotización del taller. La barrera infrarroja importada aún requiere confirmar especificaciones y entrega; una compra directa internacional puede cambiar el presupuesto.

Se compararon fichas de producto, catálogos y disponibilidad publicada. Los precios del buscador y de la tienda pueden diferir. No se hicieron compras, solicitudes de cotización ni envíos de archivos a terceros. Se usaron los precios mostrados al público, sin aplicar descuentos por volumen ni añadir IVA de nuevo; la factura final debe aclarar impuestos y transporte.

## Lista para el esquema propuesto

Los enlaces llevan a las referencias consultadas. La selección del servo MG90S mejora la piñonería respecto a la referencia SG90 del CAD; **no confirma todavía el encaje ni el par requerido por la puerta**.

| Cant. | Componente y función | Referencia / tienda | Unitario COP | Subtotal COP | Estado y condición |
|---:|---|---|---:|---:|---|
| 1 | Uno R3 compatible CH340 + cable USB de datos; control de sensores, servo y LED | [Vistrónica VIS913](https://www.vistronica.com/board-de-desarrollo/arduino/board/arduino-uno-r3-con-ch340-detail.html) | 20.230 | 20.230 | Disponibilidad publicada. Es compatible/genérico, no Arduino original. Cable ya incluido |
| 1 | Microservo MG90S metálico, posicional de 180°, con accesorios | [Vistrónica VIS280](https://www.vistronica.com/robotica/motores/micro-servomotor-mg90s-pinoneria-metalica-detail.html) | 15.514 | 15.514 | Disponibilidad publicada. Ficha: 4,8–6 V. Medir carcasa, eje y brazo antes de ajustar el soporte |
| 1 | Fuente externa de 5 V, 3 A, salida USB-A hembra | [Vistrónica VIS1394](https://www.vistronica.com/fuente-de-voltaje/adaptadores/adaptador-de-voltaje-5v-3a-con-salida-usb-tipo-a-detail.html) | 23.204 | 23.204 | Disponibilidad publicada. El cable de salida hacia el servo se presupuestó aparte |
| 2 | Microinterruptor de fin de carrera de 3 terminales; puerta abierta/cerrada | [Vistrónica VIS732](https://www.vistronica.com/sensores/proximidad-y-distancia/sensor-final-de-carrera-detail.html) | 1.369 | 2.738 | Precio conservador del [catálogo consultado](https://www.vistronica.com/proximidad-y-distancia/?page=3); la ficha indexada mostraba $1.131. Confirmar palanca, COM/NO/NC y medidas |
| 1 par | Barrera IR: emisor + receptor separados; presencia de una herramienta en su posición | [Mercado Libre, oferta internacional](https://www.mercadolibre.com.co/sensor-de-haz-de-rotura-ir-modulo-fotoelectrico-interruptor/p/MCO2097449502) | 27.340 | 27.340 | **Referencia de precio, compra pendiente de validación**. El resultado indexado indica importación; no se pudo reabrir la ficha por bloqueo HTTP 403. Confirmar que incluya el par, alimentación a 5 V, salida compatible y plazo |
| 1 | Protoboard MB102 de 830 puntos, para prueba en mesa | [Vistrónica VIS63](https://www.vistronica.com/conectores-cables-y-switches/placas-universales/protoboard/protoboard-mb102-830-puntos-detail.html) | 14.221 | 14.221 | Disponibilidad publicada |
| 1 paquete | 40 cables Dupont macho–macho, 30 cm | [Vistrónica VIS2980](https://www.vistronica.com/conectores-cables-y-switches/cable-dupont-macho-macho-30-cm-detail.html) | 10.234 | 10.234 | Para señales y protoboard |
| 1 paquete | 40 cables Dupont hembra–macho, 30 cm | [Vistrónica VIS2768](https://www.vistronica.com/conectores-cables-y-switches/cable-dupont-hembra-macho-30-cm-detail.html) | 8.152 | 8.152 | Para señales; no usar estos cables finos para alimentar el servo |
| 1 + 1 | LED rojo y verde difusos de 5 mm | [Rojo VIS151](https://www.vistronica.com/componentes-activos/diodos/led/led-rojo-5mm-difuso-detail.html), [verde VIS141](https://www.vistronica.com/componentes-activos/diodos/led/led-verde-5mm-difuso-detail.html) | 179 | 358 | Coinciden con los dos alojamientos nominales de 5 mm del CAD |
| 2 | Resistencias axiales de 330 Ω; una por LED | [Vistrónica VIS4188, 1/2 W](https://www.vistronica.com/componentes-pasivos/resistencias/resistencia-330-ohm-metal-film-axial-1w-1-detail.html) | 238 | 476 | Disponibilidad contradictoria entre ficha y catálogo: confirmar. Una de 330 Ω y 1/4 W también sirve; se puede conseguir localmente |
| | **Suma de referencias** | Incluye precios pendientes de confirmar | | **122.467** | No equivale a una orden lista para entrega inmediata |

La fuente de 3 A deja margen para el microservo; su suficiencia se debe comprobar midiendo los picos en el montaje real. El recorrido utilizado se calibrará y no tiene que abarcar los 180° nominales. No comprar la variante de rotación continua de 360° para esta propuesta.

## Accesorios que completan el montaje

Estos valores son **reservas estimadas**, sin una referencia comercial cerrada. Se pueden comprar en una tienda de electrónica y ferretería local, o agregar al pedido principal una vez definidas las medidas. No están incluidos en los $122.467 anteriores.

| Lote | Especificación para pedir | Reserva COP |
|---|---|---:|
| Alimentación y terminaciones | Cable USB-A macho de alimentación apto para la corriente de la fuente, salida a conductores/bornera, cable corto de cobre de unos 20–22 AWG, conectores firmes, placa perforada pequeña y termoencogible. Dimensionar y aislar las uniones del servo; no llevar su corriente por la protoboard | 10.000–18.000 |
| Iluminación interior | Barra o pequeño módulo blanco de 5 V, luz continua y difusor, preferiblemente hasta 1 W para empezar. Comprar un módulo completo con limitación de corriente, no un LED de potencia desnudo. Ajustar exposición con el A25 | 10.000–20.000 |
| Montaje mecánico | Tornillos, tuercas y arandelas M3 para pivotes y sujeciones; separadores aislantes para Uno; tornillos acordes con los taladros piloto del techo; 2 correas de velcro de unos 12 mm y longitud suficiente para abrazar teléfono/cuna; bridas y apoyo blando | 15.000–25.000 |
| **Total accesorios** | | **35.000–63.000** |

Electrónica + accesorios calculados: **$157.467–$185.467**. Se redondea a **$160.000–$190.000** para compras pequeñas y diferencias de precio. Las longitudes exactas de tornillos y los soportes de los sensores se cierran con las piezas reales.

## Sensor de presencia: decisión pendiente

La opción coherente con el esquema original sigue siendo una **barrera**, con emisor y receptor a lados opuestos. Como referencia técnica verificada, [Adafruit 2167](https://www.adafruit.com/product/2167) funciona a 5 V, cubre aproximadamente 25 cm y tiene receptor de colector abierto. El fabricante publica **USD 2,95 por par**, antes de envío e importación; no es el precio entregado en Colombia. También figura en [DigiKey](https://www.digikey.com/es/products/detail/adafruit-industries-llc/2167/6226609). La oferta genérica de Mercado Libre no se debe asumir equivalente solo por la apariencia.

Alternativa de compra local: [E18-D80NK, Vistrónica VIS232](https://www.vistronica.com/sensores/sensor-de-proximidad-infrarrojo-e18-d80nk-detail.html), **$13.804**, con disponibilidad publicada, alimentación a 5 V y distancia ajustable. Es **reflectivo**, requiere calibrar con las miniaturas y comprobar que no detecte el fondo. No sustituye automáticamente a la barrera: cambian el alojamiento, la colocación y posiblemente la polaridad de la señal. Si se valida como sustituto, se compra uno u otro, no ambos; la diferencia de precio de referencia es $13.536.

Ninguna opción identifica por sí sola el martillo. La cámara hace el reconocimiento; el sensor confirma ocupación de una zona definida. Tampoco es un detector de seguridad de manos.

## Impresión 3D por encargo

Para este prototipo de interior, pedir cotización de **FDM en PLA**, capa inicial de referencia de **0,2 mm**, **3 perímetros**, **15–20 % de relleno**, piezas a **100 % en milímetros**. El taller debe ajustar orientación y soportes según sus máquinas. La caja principal mide 180 × 140 × 160 mm; el STL del cuerpo llega a 180 × 158 × 160 mm por las bisagras. La cuna sobresale del cuerpo y debe contemplarse en el tamaño del montaje.

Proveedores encontrados:

| Servicio | Dónde / cómo cotiza | Observación |
|---|---|---|
| [Vistrónica, impresión 3D](https://www.vistronica.com/impresion-3d-en-pla-y-abs-o-resina-detail.html) | Permite cargar STL y seleccionar tecnología, color, relleno, capa y soportes | Puede ser cómodo por comprar también electrónica. No se cargaron los archivos ni se generó precio para este modelo |
| [Grupo SRM](https://gruposrm.com/web/inicio/cotizador-de-impresion-3d/) | Cota, Cundinamarca; indica envíos nacionales y cotización por piezas | Publica que retira soportes; envío y postprocesado adicional se cobran aparte |
| [Lío 3D](https://lio3d.com/) | Medellín; recibe STL/OBJ/3MF y cotiza trabajos a pedido | Alternativa para comparar una segunda cotización |

**Reserva provisional para el conjunto: $180.000–$350.000.** Incluye en el alcance previsto cuerpo, puerta, techo, cuna, separadores, soportes y tres miniaturas; añadir al presupuesto del taller el futuro soporte de Arduino/sensores cuando se modele. Esta reserva es una estimación de planificación, no un precio ofrecido por los proveedores ni un máximo garantizado.

Como referencia de mercado, [Zuluprints publica rangos de PLA de $150–$400 por gramo](https://zuluprints.co/precio-de-impresion-3d-por-gramo-en-colombia-y-como-calcularlo/), y señala que tamaño de pedido, tiempo y acabados alteran el costo. No usar el extremo mínimo como cotización de esta caja. Por ejemplo, **solo si** un taller informara 600 g a $300/g con impresión incluida, serían $180.000; 800 g a $400/g serían $320.000. Esos pesos son escenarios para presupuestar, **no masas calculadas del modelo**. Si el taller cobra horas aparte, deben sumarse sin duplicar cargos ya incluidos.

La masa y el tiempo reales todavía requieren laminado. El campo `solid_volume_cm3` de `caja_v1/validacion_geometria.json` es volumen geométrico: no se convierte directamente en una factura ni se multiplica simplemente por el porcentaje de relleno.

Archivos para cotizar, sin ordenar aún la fabricación completa:

- [STL del proyecto](caja_v1/stl/): una unidad de cada modelo, excepto `05_separador_cuna_x2` y `07_placa_fin_carrera`, dos unidades de cada uno. Son **12 piezas físicas** de los 10 STL actuales.
- [Instrucciones del CAD](caja_v1/README.md): orientación inicial, límites y encajes pendientes.
- Solicitar precio desglosado de estructura, soporte del teléfono, herramientas y pruebas de ajuste. Pedir masa, tiempo, material, retiro de soportes, impuestos y envío.
- Primero probar una miniatura, cuna y unión de bisagra/servo. Falta medir el A25 con su funda y comprobar enfoque. El alojamiento actual usa SG90 como referencia y debe adaptarse al MG90S que se reciba.
- Las miniaturas impresas son objetos de demostración para reconocer; no herramientas para hacer trabajo mecánico.

## Totales y alcance

| Concepto | COP |
|---|---:|
| Referencias de electrónica | 122.467 |
| Accesorios estimados | 35.000–63.000 |
| Electrónica y accesorios, redondeados | **160.000–190.000** |
| Reserva para impresión del conjunto | **180.000–350.000** |
| **Proyecto físico, rango redondeado** | **340.000–540.000 + envíos** |

Se supone que se reutilizan el **Samsung A25 con su funda, su cable/cargador y el computador**. No se presupuestan como compras nuevas. No se incluyen honorarios de ensamblaje, herramientas de taller (multímetro, cautín, etc.) ni servicios de programación. Si se encarga también el ensamblaje, pedir ese rubro por separado.

Para empezar conviene comprar la electrónica común y validar el mecanismo en mesa. Agrupar productos en una tienda evita que varios portes superen el ahorro de unos pocos componentes. El destino y el pedido final determinarán el envío; no se ofrece una fecha de llegada sin esos datos.

## Compatibilidad con el proyecto

El esquema y el trabajo de software pendiente están en [INTEGRACION_ARDUINO.md](INTEGRACION_ARDUINO.md). Esta investigación no implementa firmware ni la comunicación serial.

- Uno se conecta por USB al computador. La fuente externa alimenta el servo y, si su consumo lo permite, la luz blanca. Compartir GND con Uno; mantener separado el positivo externo del pin 5 V del Uno alimentado por USB. Véase [Arduino: alimentación de servos](https://support.arduino.cc/hc/en-us/articles/360017053760-Troubleshoot-servo-motors).
- Las resistencias van en serie con los LED. Los finales de carrera se leen como contactos de baja tensión; la corriente de potencia del servo no pasa por ellos.
- La sujeción de Arduino y los alojamientos definitivos de sensores están pendientes de modelar. Una compra de componentes no significa que los STL actuales tengan ya todos esos encajes.

## Alternativas revisadas y no usadas en la suma

- [Fuente 5 V / 2 A de Electronilab](https://electronilab.co/tienda/adaptador-de-voltaje-5v-2-5a-jack-2-1/): $19.900 con IVA publicado. El buscador mostraba disponibilidad, pero la lectura directa de la tienda devolvió **agotado**; no se eligió para el pedido principal.
- [Fuente 5 V / 2 A VIS955](https://www.vistronica.com/fuente-de-voltaje/adaptadores/fuente-de-voltaje-5v-2a-conector-jack-2-1mm-detail.html): $16.601; sin stock/importación o en tránsito según la página consultada. Su descripción también mezcla una mención a 12 V con la tabla de 5 V; conviene verificar etiqueta antes de usarla.
- [Bigtrónica, adaptadores](https://bigtronica.com/adaptadores): catálogo indexado con adaptador 5 V / 2 A a $12.000. No se consiguió verificar la ficha individual ni existencias por bloqueo de acceso; se deja para comparar, no como compra confirmada.

