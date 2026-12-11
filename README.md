# Laboratorio de herramientas con autómatas

**Alcance vigente (16/11/2026):** el resultado principal es evaluar el reconocimiento con herramientas físicas y cámara real, mostrando la caja y la puerta simuladas en el dashboard. La impresión 3D, Arduino y la maqueta física quedan como versión futura opcional. [Resultado esperado y criterios de cierre](docs/ALCANCE_ACTUAL.md).

Documentación académica: [avances 3, 4 y 5 y material de sustentación](docs/avances/README.md).

El prototipo gestiona **martillo, destornillador y alicate** con inventario y préstamos independientes. El computador muestra la caja 3D y la cámara real. La tablet sigue los dos autómatas de la herramienta seleccionada. Una zona de cámara atiende una operación a la vez. El reconocimiento requiere imágenes de tus herramientas y un modelo entrenado.

Revisión del 18 de octubre de 2026: [estado actual, correcciones y pendientes para continuar](docs/ESTADO.md).

## Nuevo módulo: simulador completo

El módulo independiente permite explorar los dos autómatas sin cámara ni modelo. Incluye un compartimiento 3D animado, avance manual, cinco demostraciones automáticas, pausa y cambio de velocidad.

```powershell
.\.venv\Scripts\python.exe run_simulador.py
```

```bash
./iniciar_simulador.sh
# o directamente:
.venv/bin/python run_simulador.py
```

- Computador: **http://127.0.0.1:8001/simulador** (escena, controles y diagramas).
- Tablet: **http://IP_DEL_COMPUTADOR:8001/automatas** (solo autómatas y sus eventos).
- También puedes ejecutar `iniciar_simulador.ps1` (Windows) o `iniciar_simulador.sh` (Linux).

El simulador conserva su estado en memoria durante la sesión. El módulo de cámara continúa en el puerto 8000, con su base de datos propia. [Guía del simulador y comprobaciones](docs/SIMULADOR.md).

## Inicio en este computador

El entorno `.venv` contiene las dependencias instaladas durante la implementación. En PowerShell, desde esta carpeta:

```powershell
.\.venv\Scripts\python.exe run.py
```

En Linux o Fedora:

```bash
./iniciar.sh
# o directamente:
.venv/bin/python run.py
```

También puedes ejecutar `iniciar.ps1` (Windows) o `iniciar.sh` (Linux). Mantén la terminal abierta; `Ctrl+C` detiene el servidor.

- Control del computador: **http://127.0.0.1:8000/control**
- Página de presentación: **http://127.0.0.1:8000/**, con video de fondo, acceso al dashboard y explicación del alcance. El video se reproduce en silencio y en bucle, se puede pausar y respeta la preferencia de movimiento reducido. La portada no activa la cámara ni envía órdenes.
- Tablet: **http://IP_DEL_COMPUTADOR:8000/monitor**, usando la misma red.
- Las direcciones candidatas para la tablet aparecen al final del control. Elige la IPv4 de la conexión Wi-Fi o Ethernet que comparten, no una VPN.
- Si Windows solicita acceso de red, habilítalo únicamente para tu red privada. No hace falta publicar en internet ni abrir puertos en el router.
- Si la tablet no conecta, comprueba que la red no aísla dispositivos invitados y consulta `ipconfig`.

## Instalación en otro equipo

Recomendado: Python **3.12 de 64 bits** (es la versión validada del proyecto), Windows 10/11 o Linux (Fedora), y navegador actualizado. No copies `.venv` a otro computador: recréalo.

En PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pip install -r requirements-vision.txt
.\.venv\Scripts\python.exe run.py
```

En Linux o Fedora:

```bash
./instalar.sh          # elige $PYTHON, luego .tools/python312/bin/python3, luego python3.12 del PATH
./instalar_vision.sh   # solo si necesitas cámara y modelo
./iniciar.sh
```

También puedes ejecutar los pasos a mano: crea el entorno con `python3.12 -m venv .venv` e instala con `.venv/bin/python -m pip install -r requirements-dev.txt`.

`instalar.ps1`/`instalar.sh` e `instalar_vision.ps1`/`instalar_vision.sh` automatizan esos pasos. No es necesario activar el entorno ni cambiar la política global de ejecución de PowerShell: siempre puedes ejecutar los comandos anteriores directamente. Las descargas iniciales de PyTorch y del peso base requieren internet; el portal y el modelo ya entrenado funcionan localmente.

## Primer uso

1. Abre `/control` en el computador y `/monitor` en la tablet.
2. Configura DroidCam en Android y Windows, preferiblemente por USB. Inicia DroidCam antes de iniciar la cámara en el portal.
3. Selecciona su índice de cámara y delimita una zona con fondo sencillo. La cámara solo se activa al pulsar **Iniciar cámara**.
4. Sin modelo, podrás ver video y guardar imágenes; el portal indicará **Modelo pendiente** y bloqueará los préstamos.
5. Sigue [la guía de reconocimiento](docs/RECONOCIMIENTO.md) para crear el dataset, entrenar y evaluar.
6. Detén e inicia la cámara después de guardar `models/herramientas.pt`.
7. Sigue [el guion de demostración](docs/DEMOSTRACION.md).

Usuarios de demostración: `1001`, `1002`; encargado: `ADMIN`. Son códigos académicos, no autenticación para un sistema productivo. El control de escritura se limita al computador mediante loopback, origen y token de control. La tablet no recibe el token ni puede escribir aunque intente llamar directamente a la API.

## Pruebas

`requirements-lock.txt` registra las versiones exactas instaladas y comprobadas en Python 3.12. Para reproducir este entorno puedes instalar ese archivo en lugar de los requisitos por rango.

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp=.pytest_tmp
node --check static/app.js
```

En Linux o Fedora:

```bash
.venv/bin/python -m pytest -q --basetemp=.pytest_tmp
node --check static/app.js
```

Las pruebas de lógica usan un adaptador de cámara controlado **solo dentro de los tests**. No existe un endpoint para introducir resultados de reconocimiento falsos. Diez ciclos en tests no equivalen a diez ciclos con el celular y tus herramientas.

La comprobación visual usa Playwright con el servidor iniciado: `node tests/browser_check.cjs` (o `npm run test:browser` con el Playwright local de `node_modules`). Si Playwright no está en el proyecto, pasa como segundo argumento la ruta de su módulo instalado. Opcionalmente, pasa la URL del servidor como tercer argumento. Las capturas se guardan en `artifacts/`.

Las pruebas de navegador son portables: usan el intérprete `.venv/bin/python` en Linux o `.venv/Scripts/python.exe` en Windows (anulable con `PYTHON_BIN`) y, en Linux, el Chromium gestionado por Playwright; define `BROWSER_CHANNEL` para usar otro canal, y en Windows se conserva Edge por defecto.

`node tests/browser_cycle.cjs` (`npm run test:browser:cycle`) verifica un ciclo de interfaz en un servidor temporal independiente, con observaciones controladas solo para tests. `node tests/simulator_browser.cjs` (`npm run test:browser:simulator`) hace lo propio con el simulador aislado. [Resultados y límites de validación](docs/VALIDACION.md).

## Organización

- `app/automata.py`: estados y transiciones compartidos por motor y diagramas; AFD reconocedor académico.
- `app/engine.py`: validación, estabilidad visual, operaciones atómicas, préstamos y recuperación.
- `app/hardware.py`: contrato del futuro adaptador Arduino y simulador actual.
- `app/camera.py`: video real, inferencia y captura del dataset.
- `app/web.py`: API, control local y monitor de lectura.
- `templates/`, `static/`: portal adaptable y diagramas SVG sin dependencias externas.
- `tools/`: entrenamiento y evaluación.
- `docs/`: informe técnico, reconocimiento, guion y validación.
- `data/prestamos.sqlite`: estado e historial persistentes. Respáldalo con el servidor detenido.

## Configuración y límites

`config.json` define puerto, cámara, ROI, umbral, estabilidad y tiempo de verificación. Reinicia el servidor tras editarlo. Los cambios de cámara/ROI hechos en el portal duran esa ejecución; copia los valores a la configuración para conservarlos. Una nueva ROI puede requerir nuevas fotografías.

Un reinicio durante una operación produce una incidencia y borra la evidencia visual temporal. El responsable o ADMIN debe reconectar cámara/sensores, revisar el contenido y pulsar **Reintentar**. No se borran los préstamos.

El modelo comprueba apariencia, no identidad de una unidad ni daños. El sensor simulado y la ilustración de la caja no son reconocimiento. Se exige evidencia nueva después del cierre simulado, pero esta versión no prueba custodia física ni resistencia al engaño. La fuente virtual de video también debe transmitir en vivo: una imagen congelada repetida por un controlador externo puede no distinguirse de una escena estática. Al añadir la caja física se deberán validar nuevamente cámara, iluminación y sensores.

No hay Arduino ni puerta física implementados en esta etapa. El siguiente hito es evaluar el reconocimiento con herramientas físicas disponibles y demostrar su integración con la caja virtual. La construcción del mecanismo queda como una versión futura opcional.
