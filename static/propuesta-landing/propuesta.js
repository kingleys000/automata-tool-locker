"use strict";

const steps = [
  {
    title: "Preparar la escena",
    photo: "../media/process-01.webp",
    alt: "Martillo sobre la mesa bajo el soporte de la cámara.",
    detail: "Coloca el martillo dentro de la zona marcada. Mantén fijos el soporte del celular y la iluminación durante la captura."
  },
  {
    title: "Reconocer la herramienta",
    photo: "../media/process-02.webp",
    alt: "Celular enfocado en el martillo dentro de la zona de reconocimiento.",
    detail: "Con la cámara conectada y un modelo entrenado, compara la herramienta que muestra la imagen con la clase que identifica el panel."
  },
  {
    title: "Seguir la operación",
    photo: "../media/process-03.webp",
    alt: "Pantalla con el diagrama de estados junto a la mesa de reconocimiento.",
    detail: "Consulta el estado del préstamo y la última transición en el panel. El historial conserva los eventos para revisar la secuencia."
  }
];

const sceneButtons = document.querySelectorAll("[data-step]");
const photo = document.getElementById("step-photo");
const detail = document.getElementById("paso");
let selected = steps[0];

for (const button of sceneButtons) {
  button.addEventListener("click", () => {
    selected = steps[Number(button.dataset.step)];
    photo.src = selected.photo;
    photo.alt = selected.alt;
    detail.textContent = selected.detail;
    for (const option of sceneButtons) {
      option.setAttribute("aria-pressed", String(option === button));
    }
  });
}

const viewer = document.getElementById("viewer");
const viewerTitle = document.getElementById("viewer-title");
const enlarged = document.getElementById("viewer-photo");
const film = document.getElementById("viewer-video");

document.getElementById("photo-trigger").addEventListener("click", () => {
  viewerTitle.textContent = selected.title;
  enlarged.src = selected.photo;
  enlarged.alt = selected.alt;
  enlarged.hidden = false;
  viewer.showModal();
});

document.getElementById("film-trigger").addEventListener("click", () => {
  viewerTitle.textContent = "Video de portada";
  film.hidden = false;
  film.src = "../media/tool-locker-background.mp4";
  viewer.showModal();
  film.play().catch(() => { /* Se puede iniciar con el control nativo. */ });
});

viewer.addEventListener("close", () => {
  if (!film.hidden) {
    film.pause();
    film.removeAttribute("src");
    film.load();
  }
  film.hidden = true;
  enlarged.hidden = true;
});

const localControl = ["localhost", "127.0.0.1", "[::1]"].includes(location.hostname);
const destination = new URL(location.origin);
destination.port = "8001";
destination.pathname = localControl ? "/simulador" : "/automatas";
for (const link of document.querySelectorAll("[data-simulator]")) {
  link.href = destination.href;
  if (!localControl) link.textContent = "Ver autómatas en vivo";
}
if (!localControl) {
  const cameraLink = document.querySelector("[data-camera]");
  cameraLink.href = "/monitor";
  cameraLink.textContent = "Abrir monitor";
}
