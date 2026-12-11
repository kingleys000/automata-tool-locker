import {duracionTransicion, montarDiagrama} from "./monitor-diagrama.js";
import {crearEjemplo} from "./monitor-ejemplo.js";

const porId = id => document.getElementById(id);
const estados = {inventario:"inventory", operacion:"operation"};
const graficos = new Map();
const intervaloPaso = duracionTransicion+50;
let lectura = null;
let pendientes = [];
let temporizador = null;
let conectado = false;
let pasos = [];
let paso = null;
let herramientaEjemplo;

function texto(id, valor) {
  const el = porId(id);
  if (el.textContent !== valor) el.textContent = valor;
}

function mostrar(id, estado, transicion, herramienta, direccion=null) {
  graficos.get(id)(estado, transicion, herramienta.id, direccion);
  const rotulo = estados[id]+"-state";
  texto(rotulo, estado);
  porId(rotulo).classList.toggle("incident", estado === "Incidencia");
}

function mostrarLectura() {
  clearTimeout(temporizador);
  temporizador = null;
  pendientes = [];
  texto("monitor-tool", lectura.tool.name);
  for (const [id, clave] of Object.entries(estados)) {
    mostrar(id, lectura.state[clave], lectura.last_transitions[id], lectura.tool);
  }
}

function siguienteEvento() {
  temporizador = null;
  const evento = pendientes.shift();
  if (!evento) return;
  mostrar(evento.machine, evento.current, evento, lectura.tool, "avance");
  temporizador = setTimeout(siguienteEvento, intervaloPaso);
}

function recibir(datos) {
  const anterior = lectura;
  lectura = datos;
  if (!anterior) {
    for (const id of Object.keys(estados)) {
      graficos.set(id, montarDiagrama(porId("graph-"+id), datos.definitions[id], porId("transition-"+id)));
    }
    pasos = crearEjemplo(datos.definitions);
    porId("example-toggle").disabled = false;
  }
  if (paso !== null) return;
  // Una instantánea da el punto de partida al abrir, reconectar o cambiar de herramienta.
  if (!conectado || document.hidden || anterior.tool.id !== datos.tool.id ||
      datos.has_more || datos.revision < anterior.revision) {
    mostrarLectura();
    return;
  }
  const eventos = datos.events.filter(e => e.accepted && graficos.has(e.machine) && e.tool === datos.tool.id);
  pendientes.push(...eventos);
  if (temporizador === null) siguienteEvento();
}

function mostrarEjemplo(indice, direccion=null) {
  paso = indice;
  const {fase,vista} = pasos[paso];
  texto("example-step", fase+" · Paso "+(paso+1)+" de "+pasos.length);
  texto("monitor-tool", herramientaEjemplo.name);
  for (const [id,{estado,transicion}] of Object.entries(vista)) {
    mostrar(id, estado, transicion, herramientaEjemplo, direccion);
  }
  porId("example-prev").disabled = paso === 0;
  texto("example-next", paso === pasos.length-1 ? "Repetir" : "Siguiente");
}

porId("example-toggle").addEventListener("click", () => {
  const entrar = paso === null;
  porId("example-controls").hidden = !entrar;
  texto("example-toggle", entrar ? "Ver en vivo" : "Ver ejemplo");
  if (entrar) {
    clearTimeout(temporizador);
    temporizador = null;
    pendientes = [];
    herramientaEjemplo = lectura.tool;
    texto("monitor-mode", "Ejemplo de préstamo y devolución");
    mostrarEjemplo(0);
  } else {
    paso = null;
    texto("monitor-mode", conectado ? "En vivo" : "Última lectura");
    texto("example-step", "");
    mostrarLectura();
  }
});
porId("example-prev").addEventListener("click", () => mostrarEjemplo(paso-1, "retroceso"));
porId("example-next").addEventListener("click", () => {
  const siguiente = (paso+1) % pasos.length;
  mostrarEjemplo(siguiente, siguiente === 0 ? null : "avance");
});
document.addEventListener("visibilitychange", () => {
  if (document.hidden && lectura && paso === null) mostrarLectura();
});

async function sincronizar() {
  let espera = 450;
  try {
    const respuesta = await fetch("/api/estado?desde="+(lectura?.revision ?? 0), {
      cache:"no-store", signal:AbortSignal.timeout(4000),
    });
    if (!respuesta.ok) throw new Error("Estado no disponible");
    recibir(await respuesta.json());
    conectado = true;
    texto("connection","Conectado");
    if (paso === null) texto("monitor-mode","En vivo");
    porId("offline-banner").hidden = true;
  } catch {
    if (conectado && paso === null) mostrarLectura();
    conectado = false;
    texto("connection","Desconectado");
    if (paso === null) texto("monitor-mode",lectura ? "Última lectura" : "Sin conexión");
    texto("offline-banner",lectura ? "Sin conexión con el monitor en vivo" : "Sin conexión · esperando al computador");
    porId("offline-banner").hidden = false;
    espera = 1200;
  }
  setTimeout(sincronizar,espera);
}
sincronizar();
