import {montarCaja} from './propuestas-control/modelo.js';

const host = document.getElementById('fair-model');
const caja = montarCaja(host);
function mostrar() {
  caja.actualizar({
    abierta: host.dataset.abierta === 'true',
    presente: Boolean(host.dataset.objeto),
    herramienta: host.dataset.objeto || 'martillo'
  });
}
host.addEventListener('estado-caja', mostrar);
mostrar();
