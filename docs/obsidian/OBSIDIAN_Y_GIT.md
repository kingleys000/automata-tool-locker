# Obsidian y traslado mediante Git

[Índice académico](README.md)

## Abrir el vault

En Obsidian, abrir como vault la **raíz del repositorio**, `automata-tool-locker`, no solo `docs/obsidian`. Abrir luego [INICIO](../../INICIO.md). Desde allí están disponibles los cinco avances, la sustentación y el [mapa Canvas](MAPA_ACADEMICO.canvas). Así los enlaces a guías, desarrollo y artefactos conservados quedan dentro del mismo vault.

Los cinco avances tienen propiedades de Obsidian: alias legible, etiquetas `academico` y `avance`, número de avance y etapa de propuesta. El vault incluye marcadores para INICIO, el mapa y cada avance en `.obsidian/bookmarks.json`. Son funciones nativas de Obsidian; no requieren plugins comunitarios. La aplicación puede conservar el archivo abierto en su configuración personal de espacio de trabajo.

Los nombres nuevos usan caracteres compatibles con Windows y Linux, sin dos puntos ni nombres reservados. Los enlaces usan `/`, rutas relativas y la misma capitalización que los archivos. El texto está en UTF-8. No se necesitan plugins comunitarios; las tablas y explicaciones permiten leer los modelos aunque no se renderice Mermaid.

La configuración personal `.obsidian`, el estado de ventanas y los plugins no son necesarios para trasladar los apuntes. Decidir por separado qué configuración personal se quiere versionar; esta revisión no modifica reglas globales de Git ni instala complementos.

## Revisar y guardar cambios cuando el usuario lo decida

Estos comandos son instrucciones manuales; **no se han ejecutado commits ni publicaciones**. Desde la raíz del repositorio, tanto PowerShell como una terminal Linux admiten:

```text
git status --short
git diff --stat
git diff -- README.md INICIO.md docs
```

Revisar los cambios antes de seleccionar archivos. Para trasladar también los documentos separados de desarrollo y las rutas de compatibilidad, se necesita conservar el conjunto documental, no copiar únicamente las cinco notas. Si no hay cambios ajenos en esas rutas y se desea guardarlos:

```text
git add -- README.md INICIO.md docs
git diff --cached --stat
git diff --cached
git commit -m "Organiza cinco avances academicos y separa desarrollo"
```

Si existen cambios adicionales en `docs`, seleccionar rutas o fragmentos concretos antes del commit. Evitar incluir datos de participantes, secretos o configuración personal por una selección demasiado amplia.

El mapa Canvas se guarda junto a las notas y se incluye al seleccionar `docs`. Para trasladar también los marcadores, se puede seleccionar expresamente `.obsidian/bookmarks.json` tras revisarlo. El archivo `.obsidian/workspace.json` contiene la distribución personal de ventanas y no es necesario compartirlo.

## Trasladar a otro equipo

**Con remoto ya autorizado:** comprobar cuál es el repositorio y la rama antes de publicar. El usuario podrá ejecutar `git remote -v` y `git branch --show-current`, y decidir si hace `git push`. En el otro equipo, clonar la URL confirmada con `git clone URL_DEL_REPOSITORIO`; sustituir el marcador por la URL real. Abrir la carpeta clonada como vault. No se crea ni configura un remoto en esta revisión.

**Sin publicar en un servicio:** una vez guardados los cambios deseados en commits, crear un paquete Git y transferirlo por el medio elegido:

```text
git bundle create ../automata-tool-locker.bundle --all
```

En el equipo de destino, desde la carpeta que contiene el paquete:

```text
git clone automata-tool-locker.bundle automata-tool-locker
```

El paquete contiene historial y archivos versionados, no cambios sin commit ni archivos ignorados. Revisar el contenido del historial antes de compartirlo con terceros. Si se desea transportar PDF/PPTX u otros adjuntos no versionados, incorporarlos conscientemente o copiarlos por separado conservando sus rutas. No hace falta instalar dependencias del sistema para leer las notas.

## Comprobación en destino

Abrir el índice y recorrer las cinco notas, la matriz y las guías. Comprobar tildes, tablas y enlaces relativos. Los vínculos externos requieren conexión; el contenido principal y las guías locales se pueden estudiar sin ella. En Linux, comprobar especialmente mayúsculas y minúsculas de rutas.

Para sincronizaciones posteriores, revisar `git status` y guardar o resolver cambios propios antes de usar `git pull --ff-only`. Si hay divergencia o conflictos, resolver los textos y revisar enlaces antes de continuar; no descartar trabajo local automáticamente.
