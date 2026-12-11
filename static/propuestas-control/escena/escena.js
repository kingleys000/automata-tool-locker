import { montarCaja } from "../modelo.js";
import { montarCamara } from "../camara.js";

const fases = [
  { estado: "Disponible", accion: "Solicitar martillo", abierta: false, presente: true, color: "#bfe89b" },
  { estado: "Retira el martillo", accion: "Simular retirada", abierta: true, presente: true, color: "#ffcf66" },
  { estado: "Prestado", accion: "Devolver martillo", abierta: false, presente: false, color: "#a4d7ff" },
  { estado: "Coloca el martillo", accion: "Simular colocación", abierta: true, presente: false, color: "#ffcf66" }
];

const caja = montarCaja(document.getElementById("modelo"));
const camara = montarCamara(document.getElementById("camara"));
let faseActual = 0;

function mostrarFase() {
  const fase = fases[faseActual];
  caja.actualizar(fase);
  camara?.actualizar?.(fase);
  document.getElementById("puerta").textContent = fase.abierta ? "Puerta abierta" : "Puerta cerrada";
  document.getElementById("icono-puerta").setAttribute("href", fase.abierta ? "#abierta" : "#cerrada");
  document.getElementById("estado").textContent = fase.estado;
  document.getElementById("accion-texto").textContent = fase.accion;
  document.getElementById("icono-accion").setAttribute("href", faseActual === 2 ? "#volver" : "#pasar");
  document.documentElement.style.setProperty("--estado", fase.color);
}

document.getElementById("accion").addEventListener("click", () => {
  faseActual = (faseActual + 1) % fases.length;
  mostrarFase();
});
mostrarFase();

const pantalla = document.getElementById("pantalla");
if (document.fullscreenEnabled) {
  pantalla.hidden = false;
  pantalla.addEventListener("click", async () => {
    try {
      if (document.fullscreenElement) await document.exitFullscreen();
      else await document.documentElement.requestFullscreen();
    } catch {
      pantalla.hidden = true;
    }
  });
  document.addEventListener("fullscreenchange", () => {
    const activa = Boolean(document.fullscreenElement);
    const etiqueta = activa ? "Salir de pantalla completa" : "Pantalla completa";
    pantalla.setAttribute("aria-pressed", String(activa));
    pantalla.setAttribute("aria-label", etiqueta);
    pantalla.title = etiqueta;
    pantalla.querySelector("use").setAttribute("href", activa ? "#reducir" : "#ampliar");
  });
}
