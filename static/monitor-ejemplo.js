// Cada paso agrupa los eventos que el motor confirma en una misma acción.
const prestamo = [
  {inventario:"solicitud_verificada", operacion:"iniciar"},
  {operacion:"abrir_retiro"},
  {operacion:"solicitar_cierre"},
  {operacion:"cierre_confirmado"},
  {inventario:"retiro_verificado", operacion:"verificacion_correcta"},
  {operacion:"finalizar"},
];
const devolucion = [
  {operacion:"iniciar"},
  {operacion:"abrir_deposito"},
  {operacion:"solicitar_cierre"},
  {operacion:"cierre_confirmado"},
  {inventario:"devolucion_verificada", operacion:"verificacion_correcta"},
  {operacion:"finalizar"},
];

export function crearEjemplo(definiciones) {
  let vista = {};
  for (const [id,definicion] of Object.entries(definiciones)) {
    vista[id] = {estado:definicion.initial, transicion:null};
  }
  const pasos = [{fase:"Inicio",vista}];
  for (const [fase,acciones] of [["Préstamo",prestamo],["Devolución",devolucion],["Revisión",[{inventario:"aprobacion"}]]]) {
    for (const accion of acciones) {
      vista = {...vista};
      for (const [id,evento] of Object.entries(accion)) {
        const arista = definiciones[id].transitions.find(t => t.from === vista[id].estado && t.event === evento);
        if (!arista) throw new Error("Transición de ejemplo desconocida: "+evento);
        vista[id] = {estado:arista.to, transicion:{
          seq:"ejemplo-"+pasos.length, event:evento, previous:arista.from, current:arista.to,
        }};
      }
      pasos.push({fase,vista});
    }
  }
  return pasos;
}
