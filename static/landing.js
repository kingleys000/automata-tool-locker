"use strict";

const video = document.getElementById("hero-video");
const videoToggle = document.getElementById("video-toggle");

if (video && videoToggle) {
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  let manuallyPaused = false;

  const updateLabel = () => {
    videoToggle.dataset.paused = String(video.paused);
    videoToggle.setAttribute("aria-label", video.paused ? "Reproducir fondo" : "Pausar fondo");
  };

  const playBackground = () => video.play().catch(updateLabel);

  const applyMotionPreference = () => {
    video.autoplay = !reducedMotion.matches;
    if (reducedMotion.matches || manuallyPaused) video.pause();
    else playBackground();
    updateLabel();
  };

  video.addEventListener("play", updateLabel);
  video.addEventListener("pause", updateLabel);
  video.addEventListener("loadeddata", () => {
    videoToggle.hidden = false;
    updateLabel();
  });
  videoToggle.addEventListener("click", () => {
    manuallyPaused = !video.paused;
    if (video.paused) playBackground();
    else video.pause();
  });
  reducedMotion.addEventListener("change", applyMotionPreference);
  if (video.readyState >= 2) videoToggle.hidden = false;
  applyMotionPreference();
}

const imageViewer = document.getElementById("image-viewer");

const processCarousel = document.querySelector(".process-carousel");

if (processCarousel) {
  const stage = processCarousel.querySelector(".steps");
  const slides = [...stage.querySelectorAll(".step")];
  const selectors = [...processCarousel.querySelectorAll("[data-process-step]")];
  const playButton = processCarousel.querySelector(".process-play");
  const status = processCarousel.querySelector(".process-status");
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  let index = 0;
  let playing = !reducedMotion.matches;
  let visible = false;
  let timer;
  let pointer;
  let swiped = false;

  const schedule = () => {
    clearTimeout(timer);
    if (playing && visible && !document.hidden && !imageViewer?.open && !pointer) {
      timer = setTimeout(() => show(index + 1), 5000);
    }
  };

  const syncPlayback = () => {
    playButton.dataset.paused = String(!playing);
    playButton.setAttribute("aria-label", playing ? "Pausar carrusel" : "Reanudar carrusel");
    status.setAttribute("aria-live", playing ? "off" : "polite");
    schedule();
  };

  const show = (next) => {
    index = (next + slides.length) % slides.length;
    slides.forEach((slide, i) => {
      slide.dataset.position = i === index ? "active" : i === (index + 1) % slides.length ? "next" : "prev";
      const link = slide.querySelector(".step-media");
      const title = slide.querySelector("h3").textContent;
      link.setAttribute("aria-label", `${i === index ? "Ampliar imagen" : "Mostrar paso"}: ${title}`);
      if (i === index) link.setAttribute("aria-haspopup", "dialog");
      else link.removeAttribute("aria-haspopup");
    });
    selectors.forEach((button, i) => button.setAttribute("aria-pressed", String(i === index)));
    processCarousel.querySelector(".process-counter").textContent = `${String(index + 1).padStart(2, "0")} / 03`;
    status.textContent = `Paso ${index + 1} de 3: ${slides[index].querySelector("h3").textContent}`;
    schedule();
  };

  processCarousel.querySelector(".process-previous").addEventListener("click", () => show(index - 1));
  processCarousel.querySelector(".process-next").addEventListener("click", () => show(index + 1));
  selectors.forEach((button, i) => button.addEventListener("click", () => show(i)));
  playButton.addEventListener("click", () => { playing = !playing; syncPlayback(); });

  // Las escenas laterales se seleccionan; la escena central permite ampliar.
  processCarousel.addEventListener("click", (event) => {
    const link = event.target.closest(".step-media");
    if (!link || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    const target = slides.indexOf(link.closest(".step"));
    if (swiped || target !== index) {
      event.preventDefault();
      event.stopImmediatePropagation();
      if (!swiped) show(target);
    }
  }, true);
  processCarousel.addEventListener("focusin", (event) => {
    if (event.target.matches(":focus-visible") && !playButton.contains(event.target)) {
      playing = false;
      syncPlayback();
      const slide = event.target.closest(".step");
      if (slide) show(slides.indexOf(slide));
    }
  });
  processCarousel.addEventListener("keydown", (event) => {
    if (event.key === "ArrowLeft" || event.key === "ArrowRight") {
      event.preventDefault();
      playing = false;
      syncPlayback();
      show(index + (event.key === "ArrowRight" ? 1 : -1));
    }
  });
  stage.addEventListener("pointerdown", (event) => {
    pointer = {x: event.clientX, y: event.clientY};
    swiped = false;
    schedule();
  });
  window.addEventListener("pointerup", (event) => {
    if (!pointer) return;
    const dx = event.clientX - pointer.x;
    const dy = event.clientY - pointer.y;
    pointer = null;
    if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.4) {
      swiped = true;
      show(index + (dx < 0 ? 1 : -1));
      setTimeout(() => { swiped = false; }, 0);
    } else schedule();
  });
  window.addEventListener("pointercancel", () => { pointer = null; schedule(); });
  document.addEventListener("visibilitychange", schedule);
  reducedMotion.addEventListener("change", () => {
    if (reducedMotion.matches) { playing = false; syncPlayback(); }
  });
  new IntersectionObserver((entries) => {
    visible = entries[0].isIntersecting;
    schedule();
  }, {threshold: .2}).observe(stage);
  if (imageViewer) new MutationObserver(schedule).observe(imageViewer, {attributes: true, attributeFilter: ["open"]});
  show(0);
  syncPlayback();
}

if (imageViewer) {
  const viewerImage = imageViewer.querySelector(".image-viewer-image");
  const viewerTitle = document.getElementById("image-viewer-title");
  const viewerStage = imageViewer.querySelector(".image-viewer-stage");
  const zoomButton = imageViewer.querySelector(".image-viewer-zoom");
  let imageTrigger;

  const setZoom = (zoomed) => {
    imageViewer.classList.toggle("is-zoomed", zoomed);
    zoomButton.setAttribute("aria-pressed", String(zoomed));
    zoomButton.textContent = zoomed ? "Ajustar imagen" : "Ver detalle";
    viewerStage.scrollLeft = zoomed ? (viewerStage.scrollWidth - viewerStage.clientWidth) / 2 : 0;
    viewerStage.scrollTop = zoomed ? (viewerStage.scrollHeight - viewerStage.clientHeight) / 2 : 0;
  };

  document.querySelectorAll(".step-media").forEach((link) => {
    link.addEventListener("click", (event) => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      imageTrigger = link;
      viewerImage.src = link.href;
      viewerImage.alt = link.querySelector("img").alt;
      viewerTitle.textContent = link.closest(".step").querySelector("h3").textContent;
      imageViewer.showModal();
      setZoom(false);
    });
  });

  zoomButton.addEventListener("click", () => setZoom(!imageViewer.classList.contains("is-zoomed")));
  imageViewer.querySelector(".image-viewer-close").addEventListener("click", () => imageViewer.close());
  imageViewer.addEventListener("click", (event) => {
    const bounds = imageViewer.getBoundingClientRect();
    if (event.target === imageViewer &&
        (event.clientX < bounds.left || event.clientX > bounds.right ||
         event.clientY < bounds.top || event.clientY > bounds.bottom)) imageViewer.close();
  });
  imageViewer.addEventListener("close", () => {
    setZoom(false);
    imageTrigger?.focus({preventScroll: true});
  });
}
