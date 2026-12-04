import * as THREE from 'three';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {STLLoader} from 'three/addons/loaders/STLLoader.js';

const $=id=>document.getElementById(id);
const host=$('scene'), scene=new THREE.Scene();
scene.background=new THREE.Color('#ecf1f3');
const camera=new THREE.PerspectiveCamera(36,1,.001,20);
camera.up.set(0,0,1);
let renderer;
try {renderer=new THREE.WebGLRenderer({antialias:true});}
catch(error){$('loading').textContent='No se pudo iniciar WebGL. Prueba este enlace en Chrome o Edge con aceleración gráfica.';throw error;}
renderer.setPixelRatio(Math.min(devicePixelRatio,2));
renderer.outputColorSpace=THREE.SRGBColorSpace;
renderer.toneMapping=THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure=1;
host.append(renderer.domElement);
const controls=new OrbitControls(camera,renderer.domElement);
controls.enableDamping=true;controls.minDistance=.03;controls.maxDistance=2;
scene.add(new THREE.HemisphereLight(0xffffff,0x7c8d96,1.7));
const key=new THREE.DirectionalLight(0xffffff,2);key.position.set(.2,-.4,.8);scene.add(key);
const fill=new THREE.DirectionalLight(0xcde7f5,.6);fill.position.set(-.4,.2,.3);scene.add(fill);
const grid=new THREE.GridHelper(1,50,0xc2cfd5,0xd9e2e6);grid.rotation.x=Math.PI/2;grid.position.z=-.001;scene.add(grid);
const gltfLoader=new GLTFLoader(), stlLoader=new STLLoader();
let assembly, single, active, loadVersion=0;
const meshes=new Map();
const notes={
 '01_cuerpo':'180 × 158 × 160 mm incluyendo las orejas de bisagra. Alojamiento para dos LED de 5 mm y salida posterior de cables.',
 '02_puerta':'Puerta ligera con dos pivotes M3. El brazo superior se ajustará al brazo real del servo.',
 '03_techo':'Techo desmontable con ventana para la cámara y puntos de sujeción de la cuna y del servo.',
 '04_cuna_celular':'Hueco provisional de 177 × 92 mm. Dos correas de velcro sujetan el A25 con funda; falta medir el teléfono.',
 '05_separador_cuna_x2':'Imprimir dos unidades. Elevan la cuna 10 mm sobre el techo para dejar pasar las correas.',
 '06_soporte_servo_PROVISIONAL':'Referencia SG90. Confirmar el servo, sus tornillos, el eje y la altura del brazo antes de fabricar.',
 '07_placa_fin_carrera':'Plantilla con ranuras para adaptar un interruptor de puerta. La posición definitiva depende del sensor.',
 '08_martillo':'Miniatura de una pieza. Longitud de 99 mm. Se usa como objeto para reconocer con la cámara.',
 '09_destornillador':'Miniatura de una pieza. Longitud de 101 mm, con punta ancha.',
 '10_alicate':'Miniatura fija de una pieza, de 106,5 mm. Las mordazas no articulan.'
};

function resize(){const {width,height}=host.getBoundingClientRect();renderer.setSize(width,height);camera.aspect=width/height;camera.updateProjectionMatrix();}
new ResizeObserver(resize).observe(host);
function fit(){
 if(!active)return;
 const bounds=new THREE.Box3().setFromObject(active),size=bounds.getSize(new THREE.Vector3()),center=bounds.getCenter(new THREE.Vector3());
 const radius=size.length()/2;
 const angle=Math.min(camera.fov*Math.PI/360,Math.atan(Math.tan(camera.fov*Math.PI/360)*camera.aspect));
 const distance=radius/Math.sin(angle)*1.05;
 const direction=new THREE.Vector3(1,-1.8,1.15).normalize();
 controls.target.copy(center);camera.position.copy(center).addScaledVector(direction,distance);controls.update();
}
function animate(){requestAnimationFrame(animate);controls.update();renderer.render(scene,camera);}
animate();

function arrange(){
 if(!assembly)return;
 const opening=Number($('door').value),spread=Number($('explode').value)/100;
 $('door-value').value=opening+'°';$('explode-value').value=Math.round(spread*100)+' %';
 const offsets={1:[-.025,-.04,.015],2:[0,0,.075],3:[0,0,.145],4:[0,0,.105],5:[0,0,.105],6:[-.045,0,.065],7:[-.045,0,.105],8:[0,0,.19],9:[.13,0,.015],10:[.03,-.02,0],11:[.03,-.02,0]};
 for(const [index,node] of meshes){
   node.position.copy(node.userData.base);
   const offset=offsets[index];if(offset)node.position.addScaledVector(new THREE.Vector3(...offset),spread);
   if(index===1)node.rotation.z=THREE.MathUtils.degToRad(65-opening);
   if(index===2)node.visible=$('roof').checked;
   if(index===8)node.visible=$('phone').checked;
 }
 assembly.updateMatrixWorld(true);
 document.body.dataset.door=String(opening);
 document.body.dataset.spread=String(spread);
}

async function showPart(){
 const version=++loadVersion,id=$('part').value;
 $('loading').hidden=false;$('loading').textContent='Cargando modelo 3D…';
 document.body.dataset.ready='false';
 try{
   if(id==='assembly'){
     if(!assembly){
       const gltf=await gltfLoader.loadAsync('../ensamblaje_preliminar.glb');
       assembly=gltf.scene;
       assembly.traverse(node=>{
         if(!node.isMesh)return;
         const index=Number(node.name.split('_')[0]);
         const palette=[0xd9e4e7,0x299584,0xbccdd2,0xe5a44c,0x667e88,0x667e88,0x3477aa,0x2353a0,0x26323c,0xe88f37,0xd63a41,0x32a879];
         // GLTFLoader uses flat shading when the exported mesh has no normals.
         // Preserve that fallback when replacing its material with our palette.
         node.material=new THREE.MeshStandardMaterial({
           color:palette[index]??0x8eafb9,roughness:.72,metalness:0,
           flatShading:!node.geometry.hasAttribute('normal')
         });
         if(index===1){node.geometry.translate(-.010,.012,0);node.position.set(.010,-.012,0);}
         node.userData.base=node.position.clone();meshes.set(index,node);
       });
       scene.add(assembly);
     }
     if(version!==loadVersion)return;
     assembly.visible=true;if(single)single.visible=false;active=assembly;arrange();
     $('assembly-controls').hidden=false;
     $('part-note').textContent='Cuerpo principal de 180 × 140 × 160 mm. La cuna y las bisagras sobresalen. Celular y servo son volúmenes de referencia.';
     $('download').href='../ensamblaje_preliminar.glb';$('download').textContent='Descargar conjunto 3D';
     $('dimensions').textContent='Escala real · cuerpo de 18 × 14 × 16 cm';
   }else{
     const geometry=await stlLoader.loadAsync('../stl/'+id+'.stl');
     if(version!==loadVersion){geometry.dispose();return;}
     if(assembly)assembly.visible=false;
     if(single){scene.remove(single);single.geometry.dispose();single.material.dispose();}
     geometry.computeBoundingBox();const size=geometry.boundingBox.getSize(new THREE.Vector3());
     geometry.translate(-geometry.boundingBox.min.x,-geometry.boundingBox.min.y,-geometry.boundingBox.min.z);geometry.scale(.001,.001,.001);
     const colors={'08_martillo':0xe3973e,'09_destornillador':0x367dae,'10_alicate':0x299987};
     single=new THREE.Mesh(geometry,new THREE.MeshStandardMaterial({color:colors[id]||0x8eafb9,roughness:.7,metalness:0}));
     scene.add(single);active=single;$('assembly-controls').hidden=true;$('part-note').textContent=notes[id];
     $('download').href='../stl/'+id+'.stl';$('download').textContent='Descargar esta pieza STL';
     $('dimensions').textContent=size.toArray().map(v=>v.toFixed(1)).join(' × ')+' mm';
   }
   $('view-name').textContent=$('part').selectedOptions[0].textContent;
   resize();fit();$('loading').hidden=true;document.body.dataset.ready='true';document.body.dataset.part=id;
 }catch(error){
   console.error(error);$('loading').textContent='No se pudo cargar el modelo. Recarga la página o abre el visor con el servidor local indicado.';
 }
}
$('part').addEventListener('change',showPart);
$('reset').addEventListener('click',fit);
for(const id of ['door','explode','phone','roof'])$(id).addEventListener('input',arrange);
showPart();
