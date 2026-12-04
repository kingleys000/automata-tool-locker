"use strict";

const motionToggle = document.getElementById("motion-toggle");
const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

const updateMotionControl = () => {
  motionToggle.hidden = reducedMotion.matches;
  const paused = document.body.classList.contains("motion-paused");
  motionToggle.textContent = paused ? "Reanudar animaciones" : "Pausar animaciones";
  motionToggle.setAttribute("aria-pressed", String(paused));
};
motionToggle.addEventListener("click", () => {
  document.body.classList.toggle("motion-paused");
  updateMotionControl();
});
reducedMotion.addEventListener("change", updateMotionControl);
updateMotionControl();

document.querySelectorAll(".demo-button").forEach(button => {
  let timer;
  button.addEventListener("click", () => {
    const feedback = button.closest(".proposal").querySelector(".sample-feedback");
    feedback.textContent = `${button.dataset.sample}: respuesta al pulsar.`;
    button.classList.remove("is-clicked");
    void button.offsetWidth;
    button.classList.add("is-clicked");
    clearTimeout(timer);
    timer = setTimeout(() => button.classList.remove("is-clicked"), 450);
  });
});
