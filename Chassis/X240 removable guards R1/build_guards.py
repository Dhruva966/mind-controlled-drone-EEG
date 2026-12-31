"""X240 R1 prototype. All dimensions in mm. Local X runs outward along an arm."""
from pathlib import Path
from math import cos, sin, radians, sqrt
import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold
from shapely.geometry import box, Polygon
from shapely.geometry.polygon import orient

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "Installed STL"
MOTOR = 85 * sqrt(2)
U = 92.0
LENGTH = 16.0
BOLT_V = 19.8

def extrude(poly, height):
    return CrossSection([np.array(orient(poly, sign=1).exterior.coords)[:-1]]).extrude(height)

def section(poly, start, length):
    # Sketch is in tangential/vertical coordinates; extrude along the arm.
    return extrude(poly, length).transform([[0,0,1,start],[1,0,0,0],[0,1,0,0]])

def block(low, high):
    return Manifold.cube(np.subtract(high, low)).translate(low)

def cylinder(radius, low, high, u, v):
    return Manifold.cylinder(high-low, radius, quality=80).translate((u,v,low))

def collar():
    # Nominal arm is a 20 x 15 rounded rectangle, 5 mm corner radius.
    core = box(-5,-10,5,-5)
    hole = section(core.buffer(5.18,quad_segs=24), U-10, 20)
    outer = section(core.buffer(8.3,quad_segs=24), U-LENGTH/2, LENGTH)
    # Bridge over a longitudinal top wire passage, leaving bearing shoulders.
    channel = block((U-10,-4.5,-1), (U+10,4.5,4.5))
    roof = block((U-8,-7.5,-1),(U+8,7.5,7.5))
    shell = (outer+roof)-hole-channel
    top = shell ^ block((70,-30,-7.1),(112,30,12))
    bottom = shell ^ block((70,-30,-25),(112,30,-7.9))
    for side in (-1,1):
        y = side*BOLT_V
        ear_plan = box(U-5,min(y,side*10),U+5,max(y,side*10)).buffer(1.5)
        top += extrude(ear_plan,3.8).translate((0,0,-7.1)) + cylinder(5.7,-7.1,-3.3,U,y)
        bottom += extrude(ear_plan,3.8).translate((0,0,-11.7)) + cylinder(5.7,-11.7,-7.9,U,y)
        bore = cylinder(4.35/2,-22,12,U,y)
        top -= bore
        bottom -= bore
    return top-hole,bottom-hole

def polar(angle, radius):
    a=radians(angle)
    return np.array([MOTOR+radius*cos(a),radius*sin(a)])

def guard():
    top,bottom=collar()
    angles=np.linspace(-140,140,225)
    band=Polygon([polar(a,72.5) for a in angles]+[polar(a,69.5) for a in angles[::-1]])
    top += extrude(band,9.0).translate((0,0,18.0))
    for side in (-1,1):
        for angle, root_u in ((63,98),(131,86)):
            tip=polar(side*angle,71.0)
            start=cylinder(2.7,6.2,9.2,root_u,side*6)
            end=cylinder(2.4,8.4,12.4,*tip)
            top += (start+end).hull()
            top += cylinder(2.4,7,20,*tip)
    return top,bottom

def main():
    OUT.mkdir(exist_ok=True)
    upper,lower=guard()
    for front_back,y,seat in [('Front',1,-13),('Back',-1,-8)]:
        for side,x in [('Left',-1),('Right',1)]:
            for name, part in [('guard',upper),('lower_jaw',lower)]:
                solid=part.transform([[x/sqrt(2),-y/sqrt(2),0,0],[y/sqrt(2),x/sqrt(2),0,0],[0,0,1,seat]])
                m=solid.to_mesh()
                mesh=trimesh.Trimesh(m.vert_properties[:,:3],m.tri_verts)
                assert mesh.is_watertight and mesh.body_count==1, (name,mesh.body_count)
                mesh.export(OUT/f'{front_back}_{side}_{name}.stl')
                print(front_back,side,name,round(mesh.volume/1000,3),'cm3')
if __name__ == '__main__':
    main()
