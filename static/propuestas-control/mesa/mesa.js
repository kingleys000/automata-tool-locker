import { montarCaja } from "../modelo.js";
import { montarCamara } from "../camara.js";

const model = montarCaja(document.querySelector("#model"));
const camera = montarCamara(document.querySelector("#camera"));
const stations = [...document.querySelectorAll(".steps li")];
const doorLabel = document.querySelector("#door-label");
const stateHeading = document.querySelector("#state");
const action = document.querySelector("#action");
const actionLabel = document.querySelector("#action-label");

const steps = [
  { title: "En la caja", action: "Solicitar martillo", abierta: false, presente: true },
  { title: "Retira el martillo", action: "Simular retiro", abierta: true, presente: true },
  { title: "En préstamo", action: "Iniciar devolución", abierta: false, presente: false },
  { title: "Devuelve el martillo", action: "Simular devolución", abierta: true, presente: false },
];

let currentStep = 0;

function showStep(index) {
  const step = steps[index];
  stateHeading.textContent = step.title;
  actionLabel.textContent = step.action;
  doorLabel.textContent = step.abierta ? "Puerta abierta" : "Puerta cerrada";
  document.querySelector(".door").classList.toggle("is-open", step.abierta);

  stations.forEach((station, position) => {
    if (position === index) station.setAttribute("aria-current", "step");
    else station.removeAttribute("aria-current");
    station.classList.toggle("done", position < index);
  });

  model.actualizar({ abierta: step.abierta, presente: step.presente });
  camera.actualizar({ presente: step.presente });
}

action.addEventListener("click", () => {
  currentStep = (currentStep + 1) % steps.length;
  showStep(currentStep);
});

showStep(currentStep);
action.disabled = false;
