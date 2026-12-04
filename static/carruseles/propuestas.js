"use strict";

(() => {
  const carousel = document.querySelector(".carousel");
  const variant = document.body.dataset.variant;
  const stage = carousel.querySelector(".stage");
  const slides = [...carousel.querySelectorAll(".slide")];
  const selectors = [...carousel.querySelectorAll("[data-slide]")];
  const toggle = carousel.querySelector(".play-toggle");
  const status = carousel.querySelector('[role="status"]');
  const motion = window.matchMedia("(prefers-reduced-motion: reduce)");
  const steps = [
    ["Prepara la escena", "Coloca la herramienta dentro de la zona observada por la cámara.", "HERRAMIENTAS FÍSICAS"],
    ["Comprueba el reconocimiento", "Observa qué herramienta identifica el modelo y verifica la evidencia.", "RECONOCIMIENTO VISUAL"],
    ["Sigue cada transición", "Consulta los estados y el historial de la operación en el dashboard.", "SIMULACIÓN EN EL DASHBOARD"]
  ];
  let index = 0;
  let playing = !motion.matches;
  let timer;
  let hovered = false;
  let visible = true;
  let pointer;
  let swiped = false;

  function schedule() {
    clearTimeout(timer);
    if (playing && visible && !hovered && !document.hidden) {
      timer = setTimeout(() => show(index + 1), 5000);
    }
  }

  function syncPlayback() {
    toggle.setAttribute("aria-pressed", String(playing));
    toggle.querySelector(".play-label").textContent = playing ? "Pausar demo" : "Reproducir demo";
    toggle.querySelector(".play-symbol").textContent = playing ? "Ⅱ" : "▷";
    status.setAttribute("aria-live", playing ? "off" : "polite");
    schedule();
  }

  function show(next, manual = false) {
    index = (next + steps.length) % steps.length;
    if (manual && variant !== "gallery") playing = false;
    const number = String(index + 1).padStart(2, "0");
    if (variant === "editorial") {
      carousel.querySelector(".editorial-track").style.transform = `translateX(-${index * 100}%)`;
      slides.forEach((slide, i) => slide.setAttribute("aria-hidden", String(i !== index)));
    } else if (variant === "photographic") {
      slides.forEach((slide, i) => {
        slide.classList.toggle("is-active", i === index);
        slide.setAttribute("aria-hidden", String(i !== index));
      });
      carousel.querySelector(".photo-number").textContent = `${number} / 03`;
      const copy = carousel.querySelector(".photo-copy");
      copy.querySelector(".step-number").textContent = number;
      copy.querySelector("h2").textContent = steps[index][0];
      copy.querySelector("p").textContent = steps[index][1];
      copy.querySelector(".step-caption").textContent = steps[index][2];
    } else {
      slides.forEach((slide, i) => {
        slide.dataset.position = i === index ? "active" : i === (index + 1) % 3 ? "next" : "prev";
      });
    }
    selectors.forEach(button => button.setAttribute("aria-pressed", String(Number(button.dataset.slide) === index)));
    carousel.querySelector(".counter").innerHTML = `${number} <span>/ 03</span>`;
    syncPlayback();
    status.textContent = `Paso ${index + 1} de 3: ${steps[index][0]}`;
  }

  carousel.querySelector(".previous").addEventListener("click", () => show(index - 1, true));
  carousel.querySelector(".next").addEventListener("click", () => show(index + 1, true));
  selectors.forEach(button => button.addEventListener("click", () => {
    if (!swiped) show(Number(button.dataset.slide), true);
    swiped = false;
  }));
  toggle.addEventListener("click", () => { playing = !playing; hovered = false; syncPlayback(); });
  carousel.addEventListener("keydown", event => {
    if (event.key === "ArrowRight" || event.key === "ArrowLeft") {
      event.preventDefault();
      show(index + (event.key === "ArrowRight" ? 1 : -1), true);
    }
  });
  carousel.addEventListener("pointerenter", event => { if (event.pointerType === "mouse" && variant !== "gallery") { hovered = true; schedule(); } });
  carousel.addEventListener("pointerleave", () => { hovered = false; schedule(); });
  carousel.addEventListener("focusin", event => {
    if (!toggle.contains(event.target) && (variant !== "gallery" || event.target.matches(":focus-visible"))) { playing = false; syncPlayback(); }
  });
  stage.addEventListener("pointerdown", event => { pointer = {x:event.clientX, y:event.clientY}; swiped = false; });
  stage.addEventListener("pointerup", event => {
    if (!pointer) return;
    const dx = event.clientX - pointer.x;
    const dy = event.clientY - pointer.y;
    if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.4) {
      swiped = true;
      show(index + (dx < 0 ? 1 : -1), true);
      setTimeout(() => { swiped = false; }, 0);
    }
    pointer = null;
  });
  stage.addEventListener("pointercancel", () => { pointer = null; });
  document.addEventListener("visibilitychange", schedule);
  motion.addEventListener("change", () => { if (motion.matches) { playing = false; syncPlayback(); } });
  new IntersectionObserver(entries => { visible = entries[0].isIntersecting; schedule(); }, {threshold:.15}).observe(carousel);
  syncPlayback();
})();
