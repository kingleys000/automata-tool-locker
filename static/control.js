"use strict";

function actualizarMesa(data, online, busy) {
  const state = data.state;
  $("inventory-state").dataset.inventory = state.inventory;
  const libre = state.operation === "Inactiva";
  const bloqueado = busy || !online;
  const usuario = data.users.find(user => user.code === $("user-code").value.trim());
  const encargado = usuario?.role === "encargado";
  const responsable = usuario && (usuario.code === state.owner || encargado);
  const devolucion = state.mode === "devolucion" || (libre && state.inventory === "Prestada");
  const esperando = ["Esperando retiro", "Esperando depósito"].includes(state.operation);
  const nombre = data.tool.name;
  const propia = data.active_loan?.user_code === usuario?.code;
  const lecturaEsperada = devolucion ? "vacio" : state.tool;
  const lista = state.hardware_connected && state.door_closed && data.camera.stable_label === lecturaEsperada;

  const codes = $("user-codes");
  if (!codes.children.length) {
    for (const user of data.users) codes.append(new Option(user.name, user.code));
  }
  $("user-name").textContent = usuario?.name || ($("user-code").value.trim() ? "Código no registrado" : "Elige o escribe un código");
  for (const item of data.tools) {
    const card = document.querySelector('[data-tool="' + item.id + '"]');
    card.dataset.inventory = item.inventory;
    card.setAttribute("aria-pressed", String(item.id === state.tool));
    card.querySelector("[data-status]").textContent = item.inventory;
    card.disabled = bloqueado || !libre;
  }
  $("tool-title").textContent = nombre;
  $("door-status").textContent = state.door_closed ? "Puerta cerrada" : "Puerta abierta";
  const observada = data.camera.last_scene_label;
  const objeto = observada ? (data.tools.some(item => item.id === observada) ? observada : "") :
    (state.inventory === "Prestada" ? "" : state.tool);
  const vista = $("fair-model");
  if (vista.dataset.abierta !== String(!state.door_closed) || vista.dataset.objeto !== objeto) {
    vista.dataset.abierta = String(!state.door_closed);
    vista.dataset.objeto = objeto;
    vista.dispatchEvent(new Event("estado-caja"));
  }
  $("scene-source").textContent = observada ?
    (data.camera.stable_label ? "Cámara · " : "Última lectura · ") + labels[observada] :
    "Vista de inventario · Sin lectura";

  const etapa = libre ? (usuario ? 1 : 0) : (["Cerrando","Verificando","Completada","Incidencia"].includes(state.operation) ? 3 : 2);
  const pasos = document.querySelectorAll(".process-strip li");
  pasos[1].querySelector("span").textContent = devolucion ? "Devolver" : "Solicitar";
  pasos[2].querySelector("span").textContent = devolucion ? "Depositar" : "Retirar";
  pasos[2].querySelector("use").setAttribute("href", devolucion ? "#i-return" : "#i-take");
  pasos.forEach((paso, i) => {
    if (i === etapa) paso.setAttribute("aria-current", "step");
    else paso.removeAttribute("aria-current");
  });

  const mostrar = {
    solicitar: libre && state.inventory === "Disponible",
    devolver: libre && state.inventory === "Prestada",
    cerrar: esperando, puerta_abierta: state.operation === "Abriendo", puerta_cerrada: state.operation === "Cerrando",
    finalizar: state.operation === "Completada", reintentar: state.operation === "Incidencia",
    cancelar: state.operation === "Esperando retiro",
    aprobar: libre && state.inventory === "En revisión", danada: libre && state.inventory === "En revisión",
    reparada: libre && state.inventory === "Fuera de servicio"
  };
  for (const button of document.querySelectorAll("[data-action]")) {
    const action = button.dataset.action;
    if (button.closest(".fair-actions")) button.hidden = !mostrar[action];
    let autorizado = responsable;
    if (action === "solicitar") autorizado = usuario && lista;
    if (action === "devolver") autorizado = usuario && propia && lista;
    if (["aprobar","danada","reparada"].includes(action)) autorizado = encargado;
    button.disabled = bloqueado || !mostrar[action] || !autorizado;
    if (action === "solicitar") button.textContent = "Solicitar " + state.tool;
    if (action === "devolver") button.textContent = "Devolver " + state.tool;
  }
  const indicaciones = {
    Abriendo:"Abriendo la caja", "Esperando retiro":"Retira " + state.tool, "Esperando depósito":"Coloca " + state.tool,
    Cerrando:"Cerrando la caja", Verificando:"Verificando con la cámara", Completada:"Operación verificada", Incidencia:"Revisa la operación"
  };
  $("command-title").textContent = libre ? (!usuario ? "Ingresa tu código" : devolucion ? "Devolución de " + state.tool :
    state.inventory === "Disponible" ? "Préstamo de " + state.tool : state.inventory) : indicaciones[state.operation];
  let ayuda = "";
  if (!state.hardware_connected) ayuda = "Reconecta el sensor en Cámara y sensores.";
  else if (libre && devolucion && !propia && data.active_loan) ayuda = "Responsable del préstamo · " + data.active_loan.user_code;
  else if (libre && state.inventory === "En revisión") ayuda = "El encargado debe revisar la herramienta.";
  else if (libre && usuario && !data.camera.fresh && !data.camera_device.running) ayuda = "Inicia la cámara para reconocer la zona de la mesa.";
  else if (libre && usuario && !data.camera.fresh && !data.camera_device.model_ready) ayuda = "Falta el modelo de reconocimiento. Puedes capturar imágenes en Cámara y sensores.";
  else if (libre && usuario && !lista) ayuda = devolucion ? "Deja vacía la zona de la cámara antes de la devolución." : "Coloca el " + state.tool + " frente a la cámara.";
  else if (libre && devolucion && data.active_loan) ayuda = "Responsable del préstamo · " + data.active_loan.user_code;
  else if (esperando) ayuda = state.guided ? "La cámara confirma el cambio en la mesa." : "Confirma los sensores en Cámara y sensores.";
  else if (!libre && state.owner) ayuda = "Operación de " + state.owner;
  $("command-hint").textContent = ayuda;
  $("loan-info").textContent = data.active_loan ? nombre + " · Responsable " + data.active_loan.user_code : nombre + " · Sin préstamo activo.";
  $("manual-sensors").hidden = libre || state.guided;
  if (!busy) {
    $("presence").checked = state.presence;
    $("sensor-connected").checked = state.hardware_connected;
  }
  $("presence").disabled = bloqueado || !state.hardware_connected;
  $("sensor-connected").disabled = bloqueado;
  $("toggle-camera").textContent = data.camera_device.running ? "Detener cámara" : "Iniciar cámara";
  $("toggle-camera").disabled = bloqueado;
  $("start-camera").disabled = bloqueado || data.camera_device.running;
  $("stop-camera").disabled = bloqueado || !data.camera_device.running;
  $("capture-image").disabled = bloqueado || !data.camera_device.preview_ready;
  $("model-badge").textContent = data.camera_device.model_ready ? "Modelo activo" : "Modelo pendiente";
  $("camera-status").textContent = data.camera_device.status;
  $("model-help").hidden = data.camera_device.model_ready;
  if (!data.camera_device.preview_ready || !online) {
    $("camera-image").hidden = true;
    $("camera-placeholder").hidden = false;
  }
}
