export function montarCamara(elemento) {
  elemento.classList.add('cam-feria');
  elemento.innerHTML = `
    <div class="cam-ejemplo" aria-hidden="true"></div>
    <div class="cam-vacia" hidden><span>Zona vacía</span></div>
    <video class="cam-video" muted autoplay playsinline hidden></video>
    <div class="cam-borde" aria-hidden="true"></div>
    <span class="cam-fuente" role="status">Cámara · Demo</span>
    <button type="button" class="cam-interruptor" aria-label="Activar cámara local" title="Activar cámara local" aria-pressed="false">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" aria-hidden="true"><rect x="3" y="6" width="12" height="12" rx="2"/><path d="m15 10 6-3v10l-6-3"/></svg>
    </button>`;
  const video = elemento.querySelector('video');
  const muestra = elemento.querySelector('.cam-ejemplo');
  const vacia = elemento.querySelector('.cam-vacia');
  const fuente = elemento.querySelector('.cam-fuente');
  const boton = elemento.querySelector('button');
  let stream = null, presente = true, sesion = 0;

  function actualizar(estado) {
    presente = estado.presente;
    muestra.hidden = !!stream || !presente;
    vacia.hidden = !!stream || presente;
    video.hidden = !stream;
  }
  function detener(etiqueta = 'Cámara · Demo') {
    sesion++;
    stream?.getTracks().forEach(pista => pista.stop());
    stream = null;
    video.srcObject = null;
    fuente.textContent = etiqueta;
    boton.setAttribute('aria-pressed', 'false');
    boton.title = 'Activar cámara local';
    boton.setAttribute('aria-label', boton.title);
    boton.disabled = false;
    actualizar({presente});
  }
  boton.addEventListener('click', async () => {
    if (stream) { detener(); return; }
    const intento = ++sesion;
    boton.disabled = true;
    fuente.textContent = 'Conectando…';
    try {
      const nuevo = await navigator.mediaDevices.getUserMedia({audio: false, video: true});
      if (intento !== sesion) { nuevo.getTracks().forEach(pista => pista.stop()); return; }
      stream = nuevo;
      video.srcObject = nuevo;
      await video.play();
      if (intento !== sesion) return;
      nuevo.getVideoTracks()[0].addEventListener('ended', () => detener('Sin señal · Demo'), {once: true});
      fuente.textContent = 'Cámara en vivo';
      boton.setAttribute('aria-pressed', 'true');
      boton.title = 'Volver a la cámara de muestra';
      boton.setAttribute('aria-label', boton.title);
      actualizar({presente});
      boton.disabled = false;
    } catch (error) {
      if (intento === sesion) detener(error.name === 'NotAllowedError' ? 'Sin permiso · Demo' : 'Sin señal · Demo');
    }
  });
  window.addEventListener('pagehide', () => detener());
  return {actualizar};
}
