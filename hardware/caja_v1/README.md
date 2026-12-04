# Caja con cámara, puerta y herramientas — v0.1 preliminar

**DISEÑO PARA VERSIÓN FUTURA OPCIONAL — 16/11/2026.** Se conserva para una posible maqueta posterior. La entrega actual usa herramientas físicas disponibles, cámara real y caja/puerta simuladas en el dashboard; no requiere imprimir estas piezas. [Alcance vigente](../../docs/ALCANCE_ACTUAL.md).

Diseño de propuesta del 16 de noviembre de 2026 para enviar a un servicio de impresión 3D. Incluye una caja, puerta abatible, soporte de teléfono con funda, alojamiento de microservo, dos LED y miniaturas de martillo, destornillador y alicate.

**Estado: geometría generada y comprobada digitalmente; encaje, enfoque y accionamiento físico pendientes.** Los STL sirven para revisar, cotizar y producir pruebas de ajuste. El soporte del servo y la cuna deben confirmarse antes de encargar la caja completa. No hay firmware Arduino ni integración serial implementados por esta propuesta.

La lista de materiales, distribución del Arduino, cableado y plan de integración están en [INTEGRACION_ARDUINO.md](../INTEGRACION_ARDUINO.md). El módulo de sujeción del Arduino aún no está modelado.

Los componentes propuestos, enlaces de compra y presupuesto en COP están en [COMPRAS_COLOMBIA.md](../COMPRAS_COLOMBIA.md). La selección comercial propuesta es MG90S; el soporte actual sigue siendo provisional y no ha sido adaptado ni probado con una unidad real.

## Archivos

- `visor/`: visor interactivo local para girar, acercar, abrir la puerta, separar piezas, ocultar techo/celular y examinar cada STL. Incluye Three.js 0.180.0 y su licencia; no requiere internet ni subir el modelo a un servicio.
- `abrir_visor.py`: inicia el visor en este computador.
- `vista_preliminar.png`: vista del conjunto; teléfono y servo representados como volúmenes de referencia.
- `herramientas.png`: las tres miniaturas.
- `stl/`: diez modelos STL en milímetros, uno por tipo de pieza.
- `scad/`: las mismas geometrías editables en OpenSCAD.
- `ensamblaje.scad` y `ensamblaje_preliminar.glb`: vista armada; no imprimir como una sola pieza. GLB usa metros, STL y SCAD usan milímetros.
- `parametros.json` y `generar.py`: fuente reproducible. Cambiar las dimensiones generales puede exigir recolocar los soportes, que usan coordenadas explícitas.
- `esquema.mmd`: arquitectura propuesta de control.
- `validacion_geometria.json`: tamaños, volúmenes y comprobaciones digitales.

## Visualizar en 3D

Desde la raíz del proyecto:

```bash
.venv/bin/python hardware/caja_v1/abrir_visor.py
```

Abrir **http://127.0.0.1:8002/visor/**. Arrastrar para girar, rueda para acercar y botón derecho para desplazar. En el panel se puede abrir/cerrar visualmente la puerta, separar las piezas y seleccionar cualquiera de los diez STL. El teléfono y el servo son referencias de volumen. La animación no es una simulación de fuerzas ni confirma el acople del servo.

En otro computador, extraer el ZIP y ejecutar `python abrir_visor.py` dentro de `caja_v1/` con Python 3 instalado. Mantener esa terminal abierta. El servidor solo escucha en loopback; el enlace funciona en el mismo computador. Abrir `index.html` directamente como archivo puede impedir cargar los modelos, por lo que se proporciona el servidor.

El visor se comprobó en Chromium: ensamblaje GLB, diez STL, apertura de puerta, separación, visibilidad y ancho móvil sin desbordamiento. El selector permite descargar cada pieza STL. OpenSCAD puede abrir también `ensamblaje.scad`.

La prueba `node tests/cad_viewer_browser.cjs`, desde la raíz del proyecto y con el visor iniciado, comprueba los colores renderizados del montaje, una herramienta y el despiece. Cubre el fallo en que reemplazar los materiales del GLB sin conservar el sombreado plano producía una silueta negra; el GLB exportado no incluye normales y necesita ese modo de iluminación.

## Tamaños y disposición

El cuerpo principal mide **180 × 140 × 160 mm**. Las orejas de bisagra sobresalen 18 mm hacia delante: el STL del cuerpo mide 180 × 158 × 160 mm. El techo añade 4 mm. La cuna sobresale aproximadamente 71 mm por detrás; el conjunto cerrado con el soporte del servo ocupa aproximadamente 180 × 236 × 193 mm, usando los volúmenes de referencia. Dejar además espacio libre delante para abrir la puerta.

El A25 se coloca horizontal, pantalla arriba y cámaras traseras hacia el interior. Samsung publica 161 × 76,5 × 8,3 mm para el teléfono sin funda. **Todavía no se han medido la funda del usuario ni su relieve sobre las cámaras.** La cuna provisional tiene 177 × 92 mm libres, borde bajo, acceso al cable y ranuras para dos correas de velcro de unos 12 mm. El bloque de teléfono de la vista mide 169 × 84 × 12 mm únicamente como referencia visual; no es una medida del equipo del usuario.

La ventana de cámara es amplia para no asumir la posición exacta de cada lente. Antes de fabricar el conjunto, usar el A25 con su funda y la cámara de DroidCam a unos 17 cm sobre una herramienta para comprobar enfoque y campo visible. Definir una ROI que contenga la pieza completa. Si no funciona, cambiar altura/posición del soporte. No se ha calculado ni validado un campo óptico a partir de esta maqueta.

Las miniaturas miden: martillo 42 × 99 × 12 mm; destornillador 22 × 101 × 10 mm; alicate 53 × 106,5 × 12 mm. Son modelos de demostración de una sola pieza; el alicate no articula. Capturar el dataset con las piezas que se impriman, el fondo definitivo y la iluminación definitiva.

## Puerta y servo

La puerta pesa sobre dos pivotes independientes con orificios nominales de 3,6 mm para tornillería M3. No apretar hasta bloquear el giro; usar arandelas y tuerca autoblocante. Tiene 0,6 mm de separación axial entre orejas. La tapa de la caja se atornilla a cuatro taladros piloto de 2,6 mm para tornillos apropiados para plástico; no son roscas M3 impresas.

La propuesta coloca un microservo sobre el pivote superior. Su brazo original se une a la ranura del brazo impreso de la puerta con tornillos y separadores. **La geometría final depende de la unidad elegida:** altura del eje, recorrido, forma del brazo y patrón de tornillos. El archivo `06_soporte_servo_PROVISIONAL.stl` reserva una ventana de 14 × 25 mm y ranuras de ajuste. No se imprime el estriado del servo. TowerPro publica 23 × 12,2 × 29 mm y 1,8 kg·cm a 4,8 V para el SG90; esa referencia no acredita que moverá este montaje sin una prueba de fricción y carga.

La comprobación digital de la puerta frente al cuerpo se hace de 0 a 90 grados en pasos de 5 grados. No comprueba el brazo real del servo, cables, tornillos ni las deformaciones de impresión. La puerta no es una cerradura de seguridad ni un recinto hermético.

## Esquema eléctrico propuesto

Base: Arduino Uno R3 o Nano clásico de lógica de 5 V, conectado al computador por USB. El teléfono transmite video al computador; el Arduino recibe órdenes y devuelve lecturas de sensores.

| Elemento | Conexión propuesta |
|---|---|
| Señal del servo | D9; confirmar el cable de señal de la unidad elegida |
| Positivo del servo | Fuente regulada externa, a la tensión especificada por ese servo; el SG90 de referencia indica 4,8 V |
| Negativo del servo | Negativo de la fuente y GND del Arduino, todos unidos |
| LED rojo de 5 mm | D5 → resistencia de 330 Ω → ánodo; cátodo a GND |
| LED verde de 5 mm | D6 → resistencia de 330 Ω → ánodo; cátodo a GND |
| Fin de carrera «cerrada» | COM a GND, NO a D2; entrada `INPUT_PULLUP` y antirrebote por software |
| Fin de carrera «abierta» | COM a GND, NO a D3; entrada `INPUT_PULLUP` y antirrebote por software |
| Presencia de herramienta | Reservar D4; elegir y verificar módulo/tensión antes de cablear |

No unir el positivo de la fuente del servo al pin 5 V del Arduino mientras este se alimenta por USB. La tierra común sí es necesaria. Dimensionar la corriente de la fuente para el servo elegido, incluyendo sus picos. Los LED de estado no iluminan el interior; prever una luz blanca difusa aparte para reconocimiento estable.

La placa `07_placa_fin_carrera.stl` es una plantilla con ranuras para adaptar un interruptor pequeño. Existe un punto de montaje en el lateral derecho; la posición del pulsador y la segunda placa para «abierta» deben ajustarse al interruptor y al recorrido definitivos. El sensor de presencia todavía no tiene alojamiento específico.

## Comportamiento y software pendiente

1. El programa autoriza la operación y enciende verde durante el proceso.
2. Arduino recibe la orden de abrir y mueve el servo. El fin de carrera de apertura confirma la posición; no se infiere solo del ángulo ordenado.
3. El usuario retira o deposita una miniatura. La cámara y el sensor de presencia aportan evidencia.
4. Una acción explícita de cierre mueve la puerta. El fin de carrera de cierre confirma y el motor exige nuevas imágenes después del cierre.
5. Se registra el resultado. Rojo fijo cuando la herramienta no está disponible; rojo intermitente ante incidencia. En disponible/inactiva, la lógica actual del proyecto apaga ambos LED.

`app/hardware.py` contiene actualmente el contrato de un adaptador simulado. Para activar hardware real faltan el adaptador serial, firmware Arduino, eventos de ambos sensores, salida para LED, tiempos máximos de movimiento y recuperación tras perder conexión. Los botones de sensores simulados no deben servir como confirmaciones de una operación física. No cerrar automáticamente por el simple reconocimiento de una herramienta ni usar ese reconocimiento para afirmar que no hay una mano.

## Para el servicio de impresión

- Cotizar FDM en PLA para el primer prototipo de interior, con altura de capa orientativa de 0,2 mm, 3 perímetros y 15–20 % de relleno donde exista volumen interior. El operador debe revisar su perfil y el esfuerzo de cada pieza. No se suministra G-code.
- Importar los STL **en milímetros, a escala 100 %**. Todas las piezas tienen huella menor de 200 × 200 mm. Cuerpo: 160 mm de altura.
- Cantidades: una de cada pieza; dos separadores de cuna; inicialmente dos placas de fin de carrera si se usarán ambos interruptores.
- Cuerpo vertical, base en la cama. Revisar soportes localizados bajo orejas superiores y refuerzos interiores. Puerta acostada: requiere revisar soportes para cilindros/orejas y salientes. Techo, cuna, soporte y herramientas con cara plana en cama.
- Primero imprimir una miniatura, cuna/soporte y una prueba local de bisagra; ajustar holguras con las piezas reales antes de fabricar el cuerpo grande. El proveedor puede recortar una sección de las orejas en el laminador para esa prueba.
- Separar el precio del cuerpo, tapa, puerta, cuna y miniaturas. La masa y tiempo deben salir de su laminador; `solid_volume_cm3` del informe es volumen geométrico, no una predicción del material consumido.
- Tornillos, tuercas, arandelas, correas, Arduino, servo, LED, resistencias, cables y sensores se compran aparte. Sujeciones del celular con apoyo blando; ningún apoyo debe cargar una lente.

## Reproducir

En un entorno Python 3.12 aparte del de la aplicación:

```bash
python3.12 -m venv /tmp/caja-cad-env
/tmp/caja-cad-env/bin/pip install -r hardware/caja_v1/requirements-cad.txt
/tmp/caja-cad-env/bin/python hardware/caja_v1/generar.py
```

Comprobaciones: mallas cerradas, orientación consistente, volumen positivo, un componente por STL, dimensiones máximas de cama y giro discretizado sin intersección puerta/cuerpo. Se inspeccionan además las vistas generadas. Estas comprobaciones no certifican fuerza, durabilidad, compatibilidad de piezas compradas ni precisión de impresión.

## Fuentes de las referencias

- Samsung, dimensiones del A25 5G: https://image-us.samsung.com/SamsungUS/samsungbusiness/mobile/phones/galaxy-a/HHP449741_A25_5G_SpecSheet.pdf
- TowerPro, SG90: https://towerpro.com.tw/product/sg90-analog/
- Arduino, alimentación y tierra común de servos: https://support.arduino.cc/hc/en-us/articles/360017053760-Troubleshoot-servo-motors
