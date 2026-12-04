"""CAD preliminar reproducible. Genera STL, OpenSCAD y ensamblaje GLB en mm.

Dependencias: manifold3d, trimesh, numpy, matplotlib.
Las piezas mecánicas necesitan ajuste físico antes de encargar el conjunto.
"""
from dataclasses import dataclass
from pathlib import Path
import json
import math

import manifold3d as m
import numpy as np
import trimesh

ROOT = Path(__file__).resolve().parent
P = json.loads((ROOT / 'parametros.json').read_text())
W, D, H, T = [P[k] for k in ('ancho_caja', 'fondo_caja', 'alto_caja', 'pared')]


@dataclass
class Solid:
    shape: object
    scad: str

    def __add__(self, other):
        return Solid(self.shape + other.shape, 'union(){' + self.scad + other.scad + '}')

    def __sub__(self, other):
        return Solid(self.shape - other.shape, 'difference(){' + self.scad + other.scad + '}')

    def move(self, x=0, y=0, z=0):
        return Solid(self.shape.translate([x, y, z]), f'translate({[x,y,z]}){{{self.scad}}}')

    def rotate(self, x=0, y=0, z=0):
        return Solid(self.shape.rotate([x, y, z]), f'rotate({[x,y,z]}){{{self.scad}}}')

    def mesh(self):
        mesh = self.shape.to_mesh()
        return trimesh.Trimesh(vertices=np.asarray(mesh.vert_properties)[:, :3], faces=np.asarray(mesh.tri_verts), process=True)


def box(x, y, z, at=(0, 0, 0)):
    return Solid(m.Manifold.cube([x, y, z]), f'cube({[x,y,z]});').move(*at)


def cyl(r, h, at=(0, 0, 0)):
    return Solid(m.Manifold.cylinder(h, r, circular_segments=48), f'cylinder(r={r},h={h},$fn=48);').move(*at)


def polygon(points, h):
    area = sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(points,points[1:]+points[:1]))
    if area < 0:
        points = list(reversed(points))
    return Solid(m.Manifold.extrude(m.CrossSection([points]), h), f'linear_extrude({h})polygon({points});')


def slot(x, y, length, diameter, h, z=-1):
    r = diameter / 2
    return (cyl(r, h, (x, y, z)) + cyl(r, h, (x + length, y, z)) + box(length, diameter, h, (x, y-r, z)))


def capsule(a, b, width, height):
    dx, dy = b[0]-a[0], b[1]-a[1]
    length = math.hypot(dx, dy)
    angle = math.degrees(math.atan2(dy, dx))
    return (box(length, width, height, (0, -width/2, 0)) + cyl(width/2, height) + cyl(width/2, height, (length, 0, 0))).rotate(z=angle).move(*a)


# Body: base, three walls, front jambs and bearing lugs. Pivot axis (10,-12).
body = box(W, D, T) + box(T, D, H) + box(T, D, H, (W-T, 0, 0)) + box(W, T, H, (0, D-T, 0))
body += box(18, 11.6, H, (0,-5.6,0)) + box(18, 11.6, H, (W-18, -5.6, 0))
for z in (3, H-19):
    lug = cyl(6, 7, (10, -12, z)) + box(16, 17, 7, (2, -12, z))
    body += lug - cyl(1.8, 9, (10, -12, z-1))
# Two LED bores, horizontal through the right jamb.
for z in (H-30, H-46):
    body -= cyl(2.65, 20).rotate(x=90).move(W-9, 8, z)
# Cable exit in rear wall, high enough to keep the observation floor plain.
body -= box(18, 8, 8, (W-30, D-5, 14))
# Small replaceable switch plate attaches to these pilot holes.
for z in (44, 54):
    body -= cyl(1.3, 7).rotate(y=90).move(W-6, 16, z)
# Top fastening bosses; pilot holes for M3 plastic screws, not printed threads.
lid_holes = [(9, 16), (W-9, 16), (9, D-9), (W-9, D-9)]
for x,y in lid_holes:
    body += box(12, 12, 10, (x-6, y-6, H-10))
    body -= cyl(1.3, 12, (x, y, H-11))

# Door in assembly coordinates. Two independent bolts bear the load.
door = box(W-39.6, 2.4, H-12, (18.6, -13.2, 6))
for z in (10.6, H-11.4):
    door += cyl(5.3, 6, (10, -12, z)) - cyl(1.8, 8, (10, -12, z-1))
    door += box(10,2.4,6,(10,-13.2,z))
    door -= cyl(1.8,8,(10,-12,z-1))
# Ribs on outer face keep the panel lightweight; horn attaches above top hinge.
door += box(3, 2, H-9, (23, -15.2, 7)) + box(3, 2, H-14, (W-25, -15.2, 7))
door += box(30, 8, 3, (8, -16, H-5))
door -= cyl(3.6, 5, (10, -12, H-6))
door -= slot(21, -12, 10, 2.4, 5, H-6)
# Small outside pull tab permits manual adjustment while the drive is detached.
door += box(12, 5, 12, (W-48, -18.2, H/2))

# Removable roof and camera opening; separate phone cradle overhangs the back.
roof = box(W, D, 4)
roof -= box(88, 83, 6, (65, 22, -1))
for x,y in lid_holes:
    roof -= cyl(1.7, 6, (x, y, -1))
for x in (55, 163):
    for y in (100, 128):
        roof -= slot(x-3, y, 6, 3.4, 6)
# Servo cradle fastening holes.
for x,y in ((5,25), (39,25)):
    roof -= cyl(1.7, 6, (x,y,-1))

# Open phone cradle: rear cameras down, screen up, two hook-and-loop straps.
cw, cl = P['cuna_ancho_interior']+6, P['cuna_largo_interior']+6
tray = box(cw, cl, 4)
tray -= box(cw-12, 72, 6, (6,6,-1))
# Low edge stops do not constrain case thickness or cover side buttons.
for x in (0,cw-3):
    for y in (0,cl-24):
        tray += box(3,24,8,(x,y,3))
tray += box(cw,3,8,(0,0,3))
# Cable access at phone bottom.
tray += box(25,3,8,(0,cl-3,3)) + box(25,3,8,(cw-25,cl-3,3))
for x in (-10,cw):
    for y in (72,100):
        tray += box(10,14,4,(x,y-7,0))
        tray -= cyl(1.7,6,(x+5,y,-1))
for y in (95,145):
    for x in (4,cw-7):
        tray -= box(3,15,6,(x,y,-1))
# A pair of spacer rails raises the straps above the roof; four M3 through bolts.
rail = box(10,42,10)
for y in (7,35):
    rail -= cyl(1.7,12,(5,y,-1))

# Interchangeable SG90 envelope holder. Fit/shaft/horn height is deliberately provisional.
# Clamp the flanges with two M2 screws and nuts through the long slots.
servo = box(44,58,4,(0,-25,0))
servo -= box(14,25,6,(3,-19,-1))
for y in (-22,9):
    servo -= slot(7,y,6,2.4,6)
for x in (5,39):
    servo -= cyl(1.7,6,(x,25,-1))

# Replaceable limit-switch plate with slots rather than assuming a switch model.
switch = box(24,28,3)
for x,y in ((5,5),(5,15)):
    switch -= cyl(1.4,5,(x,y,-1))
for y in (8,21):
    switch -= slot(10,y,8,2.4,5)

# Miniatures have a flat back, broad tips and visibly different silhouettes.
hammer = capsule((0,8),(0,87),14,10)
hammer += box(42,18,12,(-21,82,0))
hammer -= polygon([[8,101],[21,101],[21,90],[16,90]],14)
driver = capsule((0,12),(0,42),22,10)
driver += box(6,52,7,(-3,40,0))
driver += polygon([[-3,87],[3,87],[5,102],[-5,102]],7)
pliers = capsule((-20,7),(-4,59),13,10) + capsule((20,7),(4,59),13,10)
pliers += cyl(11,12,(0,62,0))
pliers += polygon([[-9,62],[-17,90],[-11,107],[-3,100],[-5,84],[0,75],[5,84],[3,100],[11,107],[17,90],[9,62]],10)


def normalized(solid):
    minimum = solid.mesh().bounds[0]
    return solid.move(*(-minimum))


parts = {
    '01_cuerpo': body,
    '02_puerta': normalized(door.rotate(x=90)),
    '03_techo': roof,
    '04_cuna_celular': normalized(tray),
    '05_separador_cuna_x2': rail,
    '06_soporte_servo_PROVISIONAL': normalized(servo.rotate(x=180)),
    '07_placa_fin_carrera': switch,
    '08_martillo': normalized(hammer),
    '09_destornillador': normalized(driver),
    '10_alicate': normalized(pliers),
}


def main():
    stl_dir, scad_dir = ROOT/'stl', ROOT/'scad'
    stl_dir.mkdir(exist_ok=True)
    scad_dir.mkdir(exist_ok=True)
    report = {'version':P['version'], 'units':'mm', 'physical_fit_validated':False, 'parts':{}}
    sweep = {}
    for angle in range(0,91,5):
        rotated = door.move(-10,12).rotate(z=-angle).move(10,-12)
        overlap = (rotated.shape ^ body.shape).volume()
        assert overlap < .001, (angle, overlap)
        sweep[str(angle)] = round(overlap,6)
    report['door_body_intersection_mm3_by_angle'] = sweep
    for name,solid in parts.items():
        mesh = solid.mesh()
        assert mesh.is_watertight and mesh.is_winding_consistent and mesh.volume > 0, name
        assert len(mesh.split()) == 1, (name, 'disconnected pieces')
        assert max(mesh.extents[:2]) <= 220, (name, mesh.extents)
        mesh.export(stl_dir/(name+'.stl'))
        (scad_dir/(name+'.scad')).write_text('// mm. Generado por generar.py. Ajuste fisico pendiente.\n'+solid.scad+'\n')
        report['parts'][name] = {'dimensions_mm':mesh.extents.round(2).tolist(), 'closed_mesh':bool(mesh.is_watertight), 'components':1, 'solid_volume_cm3':round(mesh.volume/1000,2)}
    (ROOT/'validacion_geometria.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')

    # The phone and servo are reference envelopes, never included among printable STLs.
    assembly = [
        ('Caja',body,'#d9e4e7'),
        ('Puerta',door.move(-10,12).rotate(z=-P['puerta_apertura_visual']).move(10,-12),'#299584'),
        ('Techo',roof.move(z=H),'#bccdd2'),
        ('Cuna',tray.move(60,28,H+14),'#e5a44c'),
        ('Rail izquierdo',rail.move(50,93,H+4),'#667e88'),
        ('Rail derecho',rail.move(158,93,H+4),'#667e88'),
        ('Soporte servo',servo.move(z=H+4),'#3477aa'),
        ('Servo referencia',box(12.2,23,25,(3.9,-18,H+8)),'#2353a0'),
        ('A25 con funda referencia',box(84,169,12,(67,35,H+18)),'#26323c'),
        ('Martillo',hammer.move(83,20,T),'#e88f37'),
    ]
    for z,color in ((H-30,'#d63a41'),(H-46,'#32a879')):
        assembly.append(('LED',cyl(2.5,4).rotate(x=90).move(W-9,-5.6,z),color))
    (ROOT/'ensamblaje.scad').write_text('// Vista, no imprimir como una sola pieza. Unidades mm.\n'+''.join(f'color("{color}"){{{solid.scad}}}\n' for _,solid,color in assembly))
    scene = trimesh.Scene()
    for i,(name,solid,color) in enumerate(assembly):
        mesh = solid.mesh()
        mesh.visual.vertex_colors = trimesh.visual.color.hex_to_rgba(color)
        # GLB standard uses metres; STL stays millimetres.
        mesh.apply_scale(.001)
        scene.add_geometry(mesh,node_name=f'{i}_{name}')
    scene.export(ROOT/'ensamblaje_preliminar.glb')
    draw(assembly)
    print(json.dumps(report,indent=2,ensure_ascii=False))


def raster(assembly, size=(1000,1000), view=(1,-1.8,1.05)):
    """Orthographic depth-buffer preview of actual mesh triangles, without a GUI."""
    from matplotlib.colors import to_rgb
    width,height=size
    toward=np.asarray(view,dtype=float); toward/=np.linalg.norm(toward)
    right=np.cross([0,0,1],toward); right/=np.linalg.norm(right)
    up=np.cross(toward,right)
    basis=np.array([right,up,toward])
    meshes=[(s.mesh(),to_rgb(c)) for _,s,c in assembly]
    projected=[mesh.vertices@basis.T for mesh,_ in meshes]
    lo=np.min([v.min(axis=0) for v in projected],axis=0)
    hi=np.max([v.max(axis=0) for v in projected],axis=0)
    scale=min((width-50)/(hi[0]-lo[0]),(height-50)/(hi[1]-lo[1]))
    mid=(lo+hi)/2
    image=np.full((height,width,3),[245,247,246],dtype=np.uint8)
    depth=np.full((height,width),-np.inf)
    light=np.array([-.4,-.8,1.5]); light/=np.linalg.norm(light)
    for (mesh,color),v in zip(meshes,projected):
        screen=np.column_stack(((v[:,0]-mid[0])*scale+width/2,height/2-(v[:,1]-mid[1])*scale,v[:,2]))
        for face,normal in zip(mesh.faces,mesh.face_normals):
            if normal@toward < 0:
                continue
            tri=screen[face]
            x0=max(0,int(np.floor(tri[:,0].min()))); x1=min(width-1,int(np.ceil(tri[:,0].max())))
            y0=max(0,int(np.floor(tri[:,1].min()))); y1=min(height-1,int(np.ceil(tri[:,1].max())))
            if x0>x1 or y0>y1:
                continue
            a,b,c=tri
            denominator=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
            if abs(denominator)<1e-9:
                continue
            yy,xx=np.mgrid[y0:y1+1,x0:x1+1]; xx=xx+.5; yy=yy+.5
            wa=((b[1]-c[1])*(xx-c[0])+(c[0]-b[0])*(yy-c[1]))/denominator
            wb=((c[1]-a[1])*(xx-c[0])+(a[0]-c[0])*(yy-c[1]))/denominator
            wc=1-wa-wb
            z=wa*a[2]+wb*b[2]+wc*c[2]
            target=depth[y0:y1+1,x0:x1+1]
            mask=(wa>=-1e-6)&(wb>=-1e-6)&(wc>=-1e-6)&(z>target)
            target[mask]=z[mask]
            shade=.67+.33*max(0,normal@light)
            image[y0:y1+1,x0:x1+1][mask]=np.asarray(color)*255*shade
    return image


def draw(assembly):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams['font.family'] = 'DejaVu Sans'
    fig = plt.figure(figsize=(15,9),facecolor='#f5f7f6')
    ax = fig.add_axes([.02,.07,.64,.78])
    ax.imshow(raster(assembly,size=(1300,950)))
    ax.set_axis_off()
    fig.text(.055,.93,'CAJA DE HERRAMIENTAS · PROTOTIPO 01',size=24,weight='bold',color='#193e45')
    fig.text(.055,.89,'Modelo preliminar · puerta con servo · cámara superior',size=14,color='#536a6f')
    descriptions = [
        ('18 × 14 × 16 cm','Cuerpo principal. La cuna sobresale detrás.'),
        ('Samsung A25 con funda','Pantalla arriba; cámaras traseras hacia el fondo.\nCuna abierta y dos correas de velcro.'),
        ('Puerta abatible','Dos pivotes sostienen el peso.\nSoporte azul para un microservo.'),
        ('Rojo / verde','Dos LED de 5 mm en el marco frontal.\nSensor independiente para confirmar el cierre.'),
        ('Herramientas pequeñas','Martillo, destornillador y alicate de 10–11 cm.\nUna pieza por vez en la zona de observación.'),
    ]
    for i,(title,body_text) in enumerate(descriptions):
        y=.79-i*.125
        fig.text(.68,y,title,size=16,weight='bold',color='#193e45')
        fig.text(.68,y-.047,body_text,size=11.5,color='#536a6f',linespacing=1.5)
    fig.text(.055,.035,'Pendientes: medidas reales de la funda, servo elegido, enfoque y prueba de encajes. No es una fabricación validada.',size=11,color='#825b32')
    fig.savefig(ROOT/'vista_preliminar.png',dpi=160)
    plt.close(fig)

    fig = plt.figure(figsize=(12,6),facecolor='#f5f7f6')
    for i,(name,solid,color) in enumerate([('Martillo',normalized(hammer),'#de8d39'),('Destornillador',normalized(driver),'#3477aa'),('Alicate',normalized(pliers),'#299584')]):
        ax=fig.add_subplot(1,3,i+1)
        ax.imshow(raster([(name,solid,color)],size=(500,650),view=(.4,-.6,2.2)))
        ax.set_axis_off(); ax.set_title(name,size=18,color='#193e45')
    fig.suptitle('Miniaturas con cara plana para imprimir · unidades en mm',fontsize=16,color='#193e45')
    fig.savefig(ROOT/'herramientas.png',dpi=150)
    plt.close(fig)


if __name__ == '__main__':
    main()
