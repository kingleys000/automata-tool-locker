// Coordenadas sobre el tablero (X, Z) y altura de cada nodo sobre él.
const distribuciones = {
  inventario: {
    "Disponible":[-148,-139,34], "Reservada":[56,-170,26], "Prestada":[161,25,21],
    "En revisión":[13,167,27], "Fuera de servicio":[-162,83,19]
  },
  operacion: {
    "Inactiva":[-156,-162,32], "Abriendo":[12,-182,25], "Esperando retiro":[174,-143,36],
    "Esperando depósito":[174,17,21], "Cerrando":[91,171,24], "Verificando":[-82,176,32],
    "Completada":[-170,39,23], "Incidencia":[-3,2,15]
  }
};
const ancho = 57, fondo = 32;
export const duracionTransicion = 700;
const finDescenso = 170, llegadaPulso = 490, elevacionActiva = 18;
const azimutInicial = .12, inclinacionInicial = .85;
const contorno = [[-231,-233],[231,-233],[253,-211],[253,211],[231,233],[-231,233],[-253,211],[-253,-211]];
const circulo = Array.from({length:48}, (_, i) => {
  const t = i * 2 * Math.PI / 48;
  return [Math.cos(t), Math.sin(t)];
});
const lineasLargas = {
  "Esperando retiro":["Esperando","retiro"], "Esperando depósito":["Esperando","depósito"],
  "Fuera de servicio":["Fuera de","servicio"]
};

function svg(tag, atributos = {}, texto) {
  const el = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const [k,v] of Object.entries(atributos)) el.setAttribute(k,v);
  if (texto) el.textContent = texto;
  return el;
}
const xy = p => p.map(n => n.toFixed(2)).join(",");
const recorrido = puntos => "M" + puntos.map(xy).join("L");
const cerrado = puntos => recorrido(puntos) + "Z";
const limitar = (n,min,max) => Math.max(min,Math.min(max,n));
function suavizar(fraccion) {
  const t = limitar(fraccion,0,1);
  return t*t*(3-2*t);
}

function corresponde(arista,evento) {
  return evento && evento.previous===arista.from && evento.event===arista.event && evento.current===arista.to;
}

function controlDeCurva(origen,destino,arista) {
  if (arista.from === "Esperando retiro" && arista.to === "Cerrando") return [289,71];
  if (arista.from === "En revisión" && arista.to === "Disponible") return [-33,-62];
  const dx = destino[0]-origen[0], dz = destino[1]-origen[1];
  const largo = Math.hypot(dx,dz);
  const curva = arista.event === "fallo" || arista.from === "Incidencia" ? 25 : 36;
  return [(origen[0]+destino[0])/2 - dz*curva/largo, (origen[1]+destino[1])/2 + dx*curva/largo];
}

// Puerto en el borde elíptico del nodo, orientado hacia la tangente de la curva.
function puerto(centro,control,margen) {
  const dx = control[0]-centro[0], dz = control[1]-centro[1];
  const escala = 1/Math.hypot(dx/(ancho+margen),dz/(fondo+margen));
  return [centro[0]+dx*escala,centro[1]+dz*escala];
}

export function montarDiagrama(host,definicion,descripcion) {
  const maquina = definicion.id, lugares = distribuciones[maquina];
  const lienzo = svg("svg",{class:"automaton-svg",role:"group","aria-label":definicion.title});
  const defs = svg("defs");
  for (const tipo of ["normal","latest"]) {
    const id = maquina+"-"+tipo;
    const marcador = svg("marker",{id,viewBox:"0 0 10 10",refX:9,refY:5,
      markerWidth:8,markerHeight:8,markerUnits:"userSpaceOnUse",orient:"auto"});
    marcador.append(svg("path",{d:"M0 0 10 5 0 10 2.5 5Z",class:"marker-"+tipo}));
    defs.append(marcador);
  }
  const pared = svg("path",{class:"board-depth"}), tablero = svg("path",{class:"board"});
  const rejilla = svg("path",{class:"board-grid"}), sombras = svg("g"), flechas = svg("g"), piezas = svg("g");
  const inicio = svg("path",{class:"start-arrow","marker-end":"url(#"+maquina+"-normal)"});
  inicio.append(svg("title",{},"Estado inicial · "+definicion.initial));
  lienzo.append(defs,pared,tablero,rejilla,sombras,inicio,flechas,piezas);
  host.append(lienzo);

  let azimut = azimutInicial, inclinacion = inclinacionInicial;
  let actual, ultima, inspeccion = null, gesto = null, frame = 0;
  let azimutPintado, inclinacionPintada, resaltado, movimiento = null;
  const reducirMovimiento = matchMedia("(prefers-reduced-motion: reduce)");
  const nodos = definicion.states.map(nombre => {
    const grupo = svg("g",{class:"graph-node","data-state":nombre});
    const sombra = svg("path",{class:"node-shadow"}), aro = svg("path",{class:"node-ring"});
    const lateral = svg("path",{class:"node-wall"}), tapa = svg("path",{class:"node-top"});
    const rotulo = svg("text",{class:"node-label"});
    grupo.classList.toggle("incident",nombre==="Incidencia");
    aro.classList.toggle("incident",nombre==="Incidencia");
    const lineas = lineasLargas[nombre] || [nombre];
    lineas.forEach((linea,i) => rotulo.append(svg("tspan",{x:0,y:(i-(lineas.length-1)/2)*15+4.5},linea)));
    sombras.append(sombra,aro);
    grupo.append(lateral,tapa,rotulo);
    piezas.append(grupo);
    return {nombre,pos:lugares[nombre],grupo,sombra,aro,lateral,tapa,rotulo};
  });
  const aristas = definicion.transitions.map((arista,i) => {
    const fallo = arista.event === "fallo" || arista.from === "Incidencia";
    const grupo = svg("g",{"data-edge":i,tabindex:0,role:"button",
      "aria-label":arista.from+" → "+arista.to+" · "+arista.label});
    const trazo = svg("path",{class:"edge"+(fallo?" failure":"")});
    const pulso = svg("path",{class:"edge-flow",pathLength:1,"aria-hidden":"true"});
    const zona = svg("path",{class:"edge-hit"});
    grupo.append(svg("title",{},grupo.getAttribute("aria-label")),zona,trazo,pulso);
    flechas.append(grupo);
    return {arista,grupo,trazo,zona,pulso};
  });

  function activarNodo(nombre) {
    if (resaltado===nombre) return;
    resaltado=nombre;
    for (const nodo of nodos) {
      nodo.grupo.classList.toggle("active",nodo.nombre===nombre);
      nodo.aro.classList.toggle("current-ring",nodo.nombre===nombre);
    }
  }

  function terminarMovimiento() {
    if (!movimiento) return;
    movimiento.enlace.pulso.classList.remove("travelling");
    movimiento.enlace.grupo.classList.remove("in-transit");
    lienzo.classList.remove("animating");
    movimiento=null;
    activarNodo(actual);
    resaltar();
  }

  function pintar(tiempo) {
    frame = 0;
    let elevacionOrigen=0, elevacionDestino=elevacionActiva;
    if (movimiento) {
      const ms=Math.max(0,tiempo-movimiento.inicio);
      if (ms>=duracionTransicion || reducirMovimiento.matches || document.hidden) {
        terminarMovimiento();
      } else {
        elevacionOrigen=elevacionActiva*(1-suavizar(ms/finDescenso));
        elevacionDestino=elevacionActiva*suavizar((ms-llegadaPulso)/(duracionTransicion-llegadaPulso));
        const avance=suavizar((ms-finDescenso)/(llegadaPulso-finDescenso));
        const posicion=movimiento.retroceso ? 1-avance : avance;
        movimiento.enlace.pulso.setAttribute("stroke-dashoffset",.14-1.14*posicion);
        if (ms>=llegadaPulso) activarNodo(actual);
        redibujar();
      }
    }
    const alturas = nombre => lugares[nombre][2]+(nombre===actual ? elevacionDestino :
      nombre===movimiento?.origen ? elevacionOrigen : 0);
    const giro = azimut!==azimutPintado || inclinacion!==inclinacionPintada;
    if (!giro && nodos.every(nodo=>nodo.altura===alturas(nodo.nombre))) return;
    azimutPintado=azimut; inclinacionPintada=inclinacion;
    const ca = Math.cos(azimut), sa = Math.sin(azimut), ci = Math.cos(inclinacion), si = Math.sin(inclinacion);
    const profundidad = ([x,z]) => x*sa + z*ca;
    const proyectar = (p,altura) => [p[0]*ca-p[1]*sa,profundidad(p)*si-altura*ci];
    if (giro) {
      const superficie = contorno.map(p => proyectar(p,-12));
      const base = contorno.map(p => proyectar(p,-25));
      tablero.setAttribute("d",cerrado(superficie));
      pared.setAttribute("d",superficie.map((p,i) => {
        const j = (i+1)%superficie.length;
        return superficie[j][0]<p[0] ? cerrado([p,superficie[j],base[j],base[i]]) : "";
      }).join(""));
      let trama = "";
      for (let i=-200;i<=200;i+=40) {
        trama += recorrido([[i,-210],[i,210]].map(p=>proyectar(p,-12)));
        trama += recorrido([[-230,i],[230,i]].map(p=>proyectar(p,-12)));
      }
      rejilla.setAttribute("d",trama);
      const extremos = [...superficie,...base,...contorno.map(p=>proyectar(p,25))];
      const xs = extremos.map(p=>p[0]), ys = extremos.map(p=>p[1]);
      const x = Math.min(...xs)-9, y = Math.min(...ys)-4;
      lienzo.setAttribute("viewBox",[x,y,Math.max(...xs)-x+9,Math.max(...ys)-y+9].join(" "));
    }
    // Las flechas del lado cercano llegan al pie del cilindro para que su punta quede visible.
    function extremo(nombre,control,margen) {
      const centro = lugares[nombre], borde = puerto(centro,control,margen);
      const cara = (borde[0]-centro[0])*sa/(ancho*ancho) + (borde[1]-centro[1])*ca/(fondo*fondo);
      return proyectar(borde,cara>0 ? 0 : alturas(nombre));
    }
    const nodoInicial = lugares[definicion.initial];
    const entrada = [nodoInicial[0]-93,nodoInicial[1]-18];
    inicio.setAttribute("d",recorrido([proyectar(entrada,alturas(definicion.initial)),extremo(definicion.initial,entrada,5)]));
    for (const {arista,trazo,zona,pulso} of aristas) {
      const a = lugares[arista.from], b = lugares[arista.to], c = controlDeCurva(a,b,arista);
      const principio = extremo(arista.from,c,2);
      const fin = extremo(arista.to,c,6);
      const medio = proyectar(c,(alturas(arista.from)+alturas(arista.to))/2+6);
      const d = "M"+xy(principio)+"Q"+xy(medio)+" "+xy(fin);
      trazo.setAttribute("d",d); zona.setAttribute("d",d); pulso.setAttribute("d",d);
    }
    const orden = giro ? [...nodos].sort((a,b)=>profundidad(a.pos)-profundidad(b.pos)) : nodos;
    for (const nodo of orden) {
      const {pos} = nodo, h = alturas(nodo.nombre);
      if (!giro && nodo.altura===h) continue;
      nodo.altura=h;
      const anillo = (altura,radio=0) => circulo.map(([u,v]) =>
        proyectar([pos[0]+u*(ancho+radio),pos[1]+v*(fondo+radio)],altura));
      const arriba = anillo(h), abajo = anillo(0);
      // La mitad del cilindro que mira a la cámara une la tapa y la base.
      const derecha = arriba.reduce((j,p,i)=>p[0]>arriba[j][0]?i:j,0);
      const indices = Array.from({length:25},(_,i)=>(derecha+i)%48);
      nodo.lateral.setAttribute("d",cerrado(indices.map(i=>arriba[i]).concat([...indices].reverse().map(i=>abajo[i]))));
      nodo.tapa.setAttribute("d",cerrado(arriba));
      nodo.sombra.setAttribute("d",cerrado(anillo(-11,3)));
      nodo.aro.setAttribute("d",cerrado(anillo(-8,8)));
      nodo.rotulo.setAttribute("transform","translate("+xy(proyectar(pos,h))+")");
      if (giro) piezas.append(nodo.grupo);
    }
  }
  function redibujar() { if (!frame) frame=requestAnimationFrame(pintar); }
  function resaltar() {
    let evento = null;
    for (const [i,{arista,trazo}] of aristas.entries()) {
      const reciente = movimiento ? arista===movimiento.enlace.arista : !!corresponde(arista,ultima);
      trazo.classList.toggle("latest",reciente);
      trazo.classList.toggle("inspected",inspeccion===i);
      trazo.setAttribute("marker-end","url(#"+maquina+"-"+(reciente||inspeccion===i?"latest":"normal")+")");
      if (reciente) evento=arista;
    }
    const mostrar = inspeccion===null ? evento : aristas[inspeccion].arista;
    const retroceso = movimiento?.retroceso && inspeccion===null;
    const texto = retroceso ? "Retroceso del ejemplo · "+movimiento.origen+" → "+actual :
      mostrar ? mostrar.from+" → "+mostrar.to+" · "+mostrar.label : "";
    if (descripcion.textContent!==texto) descripcion.textContent=texto;
  }
  function inspeccionar(i) { inspeccion=i; resaltar(); }
  function indiceDe(target) {
    const grupo = target.closest("[data-edge]");
    return grupo ? Number(grupo.dataset.edge) : null;
  }
  host.addEventListener("pointerdown",e => {
    if (gesto || e.button!==0) return;
    gesto={id:e.pointerId,x:e.clientX,y:e.clientY,azimut,inclinacion,indice:indiceDe(e.target),movido:false};
    host.setPointerCapture(e.pointerId);
  });
  host.addEventListener("pointermove",e => {
    if (gesto?.id!==e.pointerId) return;
    const dx=e.clientX-gesto.x,dy=e.clientY-gesto.y;
    if (Math.hypot(dx,dy)>4) gesto.movido=true;
    if (!gesto.movido) return;
    azimut=limitar(gesto.azimut+dx*.003,-.38,.38);
    inclinacion=limitar(gesto.inclinacion+dy*.003,.65,1.13);
    redibujar();
  });
  host.addEventListener("pointerup",e => {
    if (gesto?.id!==e.pointerId) return;
    if (!gesto.movido) inspeccionar(gesto.indice);
    gesto=null;
  });
  host.addEventListener("lostpointercapture",()=>{gesto=null;});
  host.addEventListener("keydown",e => {
    if (e.key==="Home") { azimut=azimutInicial; inclinacion=inclinacionInicial; }
    else if (e.key==="ArrowLeft" || e.key==="ArrowRight") azimut=limitar(azimut+(e.key==="ArrowLeft"?-.07:.07),-.38,.38);
    else if (e.key==="ArrowUp" || e.key==="ArrowDown") inclinacion=limitar(inclinacion+(e.key==="ArrowUp" ? .06 : -.06),.65,1.13);
    else if (e.key==="Escape") inspeccionar(null);
    else if (e.key==="Enter" || e.key===" ") inspeccionar(indiceDe(e.target));
    else return;
    e.preventDefault(); redibujar();
  });
  host.addEventListener("focusin",e=>{if(indiceDe(e.target)!==null) inspeccionar(indiceDe(e.target));});
  host.addEventListener("focusout",e=>{if(!host.contains(e.relatedTarget)) inspeccionar(null);});
  let herramienta;
  return function actualizar(estado,transicion,seleccion,direccion=null) {
    if (actual===estado && ultima?.seq===transicion?.seq && herramienta===seleccion) {
      if (!direccion && movimiento) { terminarMovimiento(); redibujar(); }
      return;
    }
    terminarMovimiento();
    const origen=actual, retroceso=direccion==="retroceso";
    const evento=retroceso ? ultima : transicion;
    const enlace=direccion && herramienta===seleccion && !reducirMovimiento.matches && !document.hidden &&
      aristas.find(({arista})=>corresponde(arista,evento) &&
        (retroceso ? arista.to===origen && arista.from===estado : arista.from===origen && arista.to===estado));
    inspeccion=null; actual=estado; ultima=transicion; herramienta=seleccion;
    if (enlace) {
      movimiento={origen,enlace,retroceso,inicio:performance.now()};
      lienzo.classList.add("animating");
      enlace.grupo.classList.add("in-transit");
      enlace.pulso.setAttribute("stroke-dashoffset",retroceso ? -1 : .14);
      enlace.pulso.classList.add("travelling");
    }
    activarNodo(enlace ? null : actual);
    resaltar();
    redibujar();
  };
}
