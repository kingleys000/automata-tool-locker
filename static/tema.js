"use strict";

// Aplicar la preferencia antes del primer pintado, también al regresar desde Inicio.
(() => {
  const clave = "automata.control.tema";
  const pagina = document.documentElement;
  function aplicar(valor) {
    const oscuro = valor !== "claro";
    pagina.dataset.tema = oscuro ? "oscuro" : "claro";
    const boton = document.getElementById("control-theme");
    if (boton) {
      boton.setAttribute("aria-pressed", String(oscuro));
      boton.title = oscuro ? "Cambiar a modo claro" : "Cambiar a modo oscuro";
    }
  }
  let inicial;
  try { inicial = localStorage.getItem(clave); } catch { /* Preferencia solo para esta página. */ }
  aplicar(inicial);
  document.addEventListener("DOMContentLoaded", () => {
    aplicar(pagina.dataset.tema);
    document.getElementById("control-theme")?.addEventListener("click", () => {
      aplicar(pagina.dataset.tema === "oscuro" ? "claro" : "oscuro");
      try { localStorage.setItem(clave, pagina.dataset.tema); } catch { /* El tema sigue activo en esta página. */ }
    });
  });
  window.addEventListener("storage", event => {
    if (event.key === clave || event.key === null) aplicar(event.newValue);
  });
})();
