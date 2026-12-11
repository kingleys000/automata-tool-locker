import { montarCaja } from "../modelo.js";
import { montarCamara } from "../camara.js";

const caja = montarCaja(document.querySelector("#model"));
const camara = montarCamara(document.querySelector("#camera"));
const pasos = [...document.querySelectorAll(".strip li")];
const boton = document.querySelector("#next");
const textoBoton = boton.querySelector("span");
const textoPuerta = document.querySelector("#door-state");
const iconoPuerta = document.querySelector("#door-icon");
const anuncio = document.querySelector("#announcement");

const recorrido = [
  { abierta: false, presente: true, accion: "Solicitar martillo", mensaje: "Martillo disponible en la caja." },
  { abierta: true, presente: true, accion: "Simular retirada", mensaje: "Puerta abierta para retirar el martillo." },
  { abierta: false, presente: false, accion: "Iniciar devolución", mensaje: "Martillo en préstamo. Caja vacía." },
  { abierta: true, presente: false, accion: "Simular entrega", mensaje: "Puerta abierta para recibir el martillo." }
];
let etapa = 0;

function mostrarEtapa() {
  const estado = recorrido[etapa];
  caja.actualizar(estado);
  camara.actualizar(estado);
  textoBoton.textContent = estado.accion;
  textoPuerta.textContent = estado.abierta ? "Puerta abierta" : "Puerta cerrada";
  iconoPuerta.setAttribute("href", estado.abierta ? "#door-open" : "#door");
  anuncio.textContent = estado.mensaje;
  pasos.forEach((paso, indice) => {
    if (etapa === indice) paso.setAttribute("aria-current", "step");
    else paso.removeAttribute("aria-current");
  });
}

boton.addEventListener("click", () => {
  etapa = (etapa + 1) % recorrido.length;
  mostrarEtapa();
});
mostrarEtapa();
