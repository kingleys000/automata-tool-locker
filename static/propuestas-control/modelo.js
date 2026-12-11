import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { STLLoader } from 'three/addons/loaders/STLLoader.js';

const ensamblaje = '/hardware/caja_v1/ensamblaje_preliminar.glb';
const colores = [0x98adb4, 0x196a65, 0x8fa3ac, 0xeeab50, 0x546774, 0x546774,
  0x4076a1, 0x304d72, 0x283944, 0xf39123, 0xe55350, 0x4cc898];

function material(color) {
  return new THREE.MeshStandardMaterial({color, roughness: .67, flatShading: true});
}

// El CAD exporta el cuerpo como una sola malla en metros. Separamos las
// caras de la pared derecha (177–180 mm) para poder mirar a través de ella.
function abrirVistaLateral(cuerpo) {
  const geometria = cuerpo.geometry;
  const puntos = geometria.getAttribute('position');
  const indices = geometria.index.array;
  const solidos = [], ventana = [];
  for (let i = 0; i < indices.length; i += 3) {
    const cara = [indices[i], indices[i + 1], indices[i + 2]];
    const lateral = cara.every(p => puntos.getX(p) >= .1769 && puntos.getY(p) >= -.0001);
    (lateral ? ventana : solidos).push(...cara);
  }
  geometria.setIndex(solidos.concat(ventana));
  geometria.clearGroups();
  geometria.addGroup(0, solidos.length, 0);
  geometria.addGroup(solidos.length, ventana.length, 1);
  cuerpo.material = [cuerpo.material, new THREE.MeshStandardMaterial({
    color: 0x8ed7de, transparent: true, opacity: .15, depthWrite: false,
    side: THREE.DoubleSide, roughness: .38, flatShading: true
  })];
}

function sombraDeContacto() {
  const lienzo = document.createElement('canvas');
  lienzo.width = lienzo.height = 128;
  const ctx = lienzo.getContext('2d');
  const gradiente = ctx.createRadialGradient(64, 64, 1, 64, 64, 64);
  gradiente.addColorStop(0, 'rgba(15,32,40,.35)');
  gradiente.addColorStop(.6, 'rgba(15,32,40,.18)');
  gradiente.addColorStop(1, 'rgba(15,32,40,0)');
  ctx.fillStyle = gradiente;
  ctx.fillRect(0, 0, 128, 128);
  const sombra = new THREE.Mesh(new THREE.PlaneGeometry(.37, .31),
    new THREE.MeshBasicMaterial({map: new THREE.CanvasTexture(lienzo), transparent: true, depthWrite: false}));
  sombra.position.set(.09, .06, -.002);
  return sombra;
}

export function montarCaja(elemento) {
  const estado = {abierta: false, presente: true, herramienta: 'martillo'};
  const piezas = new Map();
  const cargando = new Set();
  const archivos = {destornillador: '09_destornillador', alicate: '10_alicate'};
  let puerta, actualizarPiezas, render, angulo = 0, frame = 0, imagen;
  const fotograma = () => new URL('./vistas/' + (estado.abierta ? 'abierta' : 'cerrada') +
    (estado.presente ? '-' + (estado.herramienta === 'martillo' ? 'presente' : estado.herramienta) : '-vacia') + '.webp', import.meta.url).href;
  function usarImagen() {
    if (imagen) return;
    imagen = document.createElement('img');
    imagen.className = 'caja-vista-alternativa';
    imagen.src = fotograma();
    elemento.replaceChildren(imagen);
    actualizar(estado);
  }
  function actualizar(cambio) {
    Object.assign(estado, cambio);
    const descripcion = 'Caja ' + (estado.abierta ? 'abierta' : 'cerrada') +
      (estado.presente ? ', con ' + estado.herramienta + ' dentro' : ', sin herramienta representada');
    elemento.setAttribute('aria-label', descripcion);
    elemento.dataset.puerta = estado.abierta ? 'abierta' : 'cerrada';
    elemento.dataset.herramienta = estado.presente ? 'presente' : 'ausente';
    elemento.dataset.pieza = estado.presente ? estado.herramienta : '';
    if (imagen) {
      imagen.alt = descripcion;
      if (imagen.src !== fotograma()) imagen.src = fotograma();
    }
    if (actualizarPiezas) actualizarPiezas();
    if (render) render();
  }
  actualizar(estado);
  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({alpha: true, antialias: true});
  } catch {
    usarImagen();
    return {actualizar};
  }
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.75));
  renderer.setClearColor(0x000000, 0);
  renderer.domElement.className = 'caja-lienzo';
  renderer.domElement.setAttribute('aria-hidden', 'true');
  elemento.append(renderer.domElement);
  const escena = new THREE.Scene();
  function colocar(pieza) {
    pieza.geometry.rotateX(THREE.MathUtils.degToRad(67));
    pieza.geometry.rotateZ(THREE.MathUtils.degToRad(-67));
    pieza.geometry.computeBoundingBox();
    const limites = pieza.geometry.boundingBox;
    pieza.position.set(.177 - limites.max.x, .083, .003 - limites.min.z);
  }
  actualizarPiezas = () => {
    for (const [nombre, pieza] of piezas) pieza.visible = estado.presente && nombre === estado.herramienta;
    const nombre = estado.herramienta;
    if (!estado.presente || !archivos[nombre] || piezas.has(nombre) || cargando.has(nombre) || imagen) return;
    cargando.add(nombre);
    new STLLoader().load('/hardware/caja_v1/stl/' + archivos[nombre] + '.stl', geometria => {
      geometria.scale(.001, .001, .001);
      geometria.computeBoundingBox();
      const centro = geometria.boundingBox.getCenter(new THREE.Vector3());
      geometria.translate(-centro.x, -geometria.boundingBox.min.y, -geometria.boundingBox.min.z);
      const pieza = new THREE.Mesh(geometria, material(nombre === 'alicate' ? 0x2d9a70 : 0x437cbe));
      colocar(pieza);
      piezas.set(nombre, pieza);
      escena.add(pieza);
      actualizarPiezas();
      render();
    }, undefined, usarImagen);
  };
  escena.add(sombraDeContacto(), new THREE.HemisphereLight(0xfff8eb, 0x8296a6, 2.2));
  const luz = new THREE.DirectionalLight(0xffffff, 2.2);
  luz.position.set(.55, -.75, 1);
  escena.add(luz);
  const camara = new THREE.OrthographicCamera(-1, 1, 1, -1, .01, 4);
  camara.up.set(0, 0, 1);
  const controles = new OrbitControls(camara, renderer.domElement);
  controles.target.set(.09, .055, .098);
  camara.position.copy(controles.target).add(new THREE.Vector3(.7, -.36, .31));
  controles.enablePan = false;
  controles.minZoom = .75;
  controles.maxZoom = 2;
  controles.maxPolarAngle = Math.PI / 2 - .025;
  controles.update();
  const movimiento = window.matchMedia('(prefers-reduced-motion: reduce)');
  let anterior = 0;
  function dibujar(tiempo) {
    frame = 0;
    if (imagen) return;
    const destino = estado.abierta ? 76 : 0;
    const paso = movimiento.matches ? 90 : Math.min(tiempo - anterior, 50) * .16;
    anterior = tiempo;
    angulo += Math.sign(destino - angulo) * Math.min(Math.abs(destino - angulo), paso);
    if (puerta) puerta.rotation.z = THREE.MathUtils.degToRad(65 - angulo);
    renderer.render(escena, camara);
    if (angulo !== destino) render();
  }
  render = () => {
    if (!frame && !imagen) frame = requestAnimationFrame(dibujar);
  };
  controles.addEventListener('change', render);
  function ajustar() {
    const ancho = elemento.clientWidth, alto = elemento.clientHeight;
    if (!ancho || !alto || imagen) return;
    const aspecto = ancho / alto;
    const altura = Math.max(.286, .33 / aspecto);
    Object.assign(camara, {left: -altura * aspecto / 2, right: altura * aspecto / 2, top: altura / 2, bottom: -altura / 2});
    camara.updateProjectionMatrix();
    renderer.setSize(ancho, alto, false);
    render();
  }
  new ResizeObserver(ajustar).observe(elemento);
  ajustar();
  renderer.domElement.addEventListener('webglcontextlost', usarImagen, {once: true});
  new GLTFLoader().load(ensamblaje, ({scene}) => {
    scene.traverse(pieza => {
      if (!pieza.isMesh) return;
      const indice = parseInt(pieza.name, 10);
      pieza.material = material(colores[indice]);
      if (indice === 0) abrirVistaLateral(pieza);
      if (indice === 1) {
        puerta = pieza;
        pieza.geometry.translate(-.010, .012, 0);
        pieza.position.set(.010, -.012, 0);
      }
      if (indice === 9) {
        piezas.set('martillo', pieza);
        // Apoyar el mango en el piso y la cabeza en el interior de la pared.
        pieza.geometry.translate(-.083, -.022, -.003);
        colocar(pieza);
      }
    });
    escena.add(scene);
    actualizarPiezas();
    elemento.dataset.modelo = 'listo';
    render();
  }, undefined, usarImagen);
  return {actualizar};
}
