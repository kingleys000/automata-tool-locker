# Guion de operación y exposición

Para explorar los estados, abre `/monitor` y pulsa **Ver ejemplo**. Usa **Siguiente** y **Anterior** para recorrer el préstamo y la devolución de la herramienta. El ejemplo se ejecuta en tu navegador. Pulsa **Ver en vivo** para volver al estado actual del sistema.

Para realizar el ciclo real, activa la cámara y carga el modelo propio. Abre `/monitor` en la tablet y `/control` en el computador. La puerta virtual se mueve automáticamente y la presencia se actualiza con la lectura estable de la cámara. Coloca una sola herramienta en la zona observada.

En la tablet, el monitor abre directamente los dos autómatas en 3D. En horizontal aparecen lado a lado y en vertical, uno encima del otro. El nodo elevado indica el estado actual y la flecha ámbar marca la última transición. Puedes arrastrar cada diagrama para girarlo y tocar una flecha para leer el evento que representa.

## Préstamo correcto

1. Escribe el código `1001`. Selecciona **Martillo** en el inventario y coloca el martillo frente a la cámara. En **Cámara y sensores**, comprueba que el sensor esté conectado.
2. Espera la lectura estable de **Martillo** y pulsa **Solicitar martillo**. La puerta se abre y la tablet muestra **Reservada**.
3. Retira el martillo de la mesa. Cuando se reconoce **Vacío**, el martillo desaparece de la caja 3D y la puerta se cierra.
4. Mantén la zona vacía durante la verificación posterior al cierre. La tarjeta del martillo pasa a **Prestada**. Pulsa **Finalizar operación**.
5. Selecciona el destornillador o el alicate para mostrar que cada herramienta conserva su propio estado.

## Devolución correcta

1. Con el código del responsable, selecciona el martillo prestado. Con la zona vacía y la puerta cerrada, pulsa **Devolver martillo**.
2. Cuando la puerta se abra, coloca el martillo en la mesa. La cámara debe reconocer la herramienta seleccionada.
3. Mantenla visible durante el cierre y la segunda comprobación. Se cierra el préstamo y la tarjeta muestra **En revisión**.
4. Pulsa **Finalizar operación**. Escribe `ADMIN`, abre **Revisión del encargado** y pulsa **Aprobar** para devolverla a **Disponible**.

## Casos para explicar el autómata

- **Cancelar la reserva.** Con la puerta abierta y la herramienta aún visible, pulsa **Cancelar reserva**. La caja verifica su contenido y libera la reserva.
- **Herramienta incorrecta.** Durante la devolución del martillo, coloca el alicate. El sistema sigue esperando el martillo y conserva el préstamo.
- **Cambio durante la verificación.** Retira la herramienta devuelta antes de la segunda comprobación. El sistema conserva el préstamo y señala la incidencia.
- **Desconexión.** Detén la cámara o desactiva **Sensor conectado** durante una operación. Restablece la señal y pulsa **Reintentar**.
- **Daño.** Tras una devolución, el encargado puede registrar un daño. La herramienta pasa a **Fuera de servicio**. Registrar la reparación la devuelve a **En revisión**.
- **Tablet desconectada.** Al perder la red, la tablet indica que los datos están desactualizados. Al reconectarla recupera el estado y los eventos.

## Mensaje académico

“Los estados y transiciones que se ven aquí son los mismos que ejecuta el programa. La cámara aporta observaciones; solo el autómata puede autorizar una transición. La base de datos guarda el responsable, los préstamos y el historial. En esta primera etapa los sensores y la puerta están simulados, por lo que demostramos la lógica del proceso, no la custodia física de la herramienta.”

Completa diez ciclos con el celular y exporta el historial CSV como evidencia. Los tests automatizados usan observaciones controladas y se presentan por separado.
