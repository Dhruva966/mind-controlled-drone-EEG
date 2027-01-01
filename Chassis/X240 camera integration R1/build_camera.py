"""Installed millimetre geometry. Positive Y points forward; Z points upward."""
from pathlib import Path
import csv
import numpy as np
import trimesh
import manifold3d as mf
from math import sqrt
HERE=Path(__file__).resolve().parent
OUT=HERE/'Models'
BASE=HERE.parent/'Aidenrowe X240 - wide bay 4.35 mm revision 2'/'Individual print jobs'/'Frame STL'
def block(lo,hi): return mf.Manifold.cube(np.subtract(hi,lo)).translate(lo)
def cyl_z(x,y,z0,z1,r):return mf.Manifold.cylinder(z1-z0,r,quality=56).translate((x,y,z0))
def cyl_x(x0,x1,y,z,r):return mf.Manifold.cylinder(x1-x0,r,quality=60).rotate((0,90,0)).translate((x0,y,z))
def cyl_y(y0,y1,x,z,r):return mf.Manifold.cylinder(y1-y0,r,quality=60).rotate((-90,0,0)).translate((x,y0,z))
def load(p):
 t=trimesh.load(p); m=mf.Mesh(t.vertices.astype('float32'),t.faces.astype('uint32'));m.merge();return mf.Manifold(m)
def write(s,n):
 m=s.to_mesh();t=trimesh.Trimesh(m.vert_properties[:,:3],m.tri_verts);assert t.is_watertight and t.body_count==1,(n,t.body_count);t.export(OUT/(n+'.stl'))
def geom():
 old=load(next(BASE.glob('Camera_protector*')))
 # Smooth 14 mm camera housing and forward lens barrel from orthographic drawing.
 center=50; z=-8
 camera=block((-7,center-8.2,z-7),(7,center+3,z+7))+cyl_y(center+2.8,center+6,0,z,5.5)+cyl_y(center+5.8,center+13.6,0,z,5.0)
 camera-=cyl_x(-8,-5.4,center,z,1);camera-=cyl_x(5.4,8,center,z,1)
 mount=old
 for sign in (-1,1):
  x0,x1=sorted([sign*7.25,sign*15.5])
  mount+=cyl_x(x0,x1,center,z,4.7)
  mount-=cyl_x(-20,20,center,z,1.15)
  if sign>0:mount-=cyl_x(10.3,19,center,z,2.5)
  else:mount-=cyl_x(-19,-10.3,center,z,2.5)
 # The board sits over the front of the protector. A recessed central opening retains access and ventilation.
 tray=block((-16.1,48.8,22),(16.1,81,24.4))-block((-10,52,21),(10,78,25))
 pcb=block((-14.5,50.5,27.4),(14.5,79.5,28.4))
 for x in (-12.75,12.75):
  for y in (52.25,77.75):
   tray+=cyl_z(x,y,24,27.4,3.0);tray-=cyl_z(x,y,19,29,1.15)
   pcb-=cyl_z(x,y,27,29,1.1)
 for sign in (-1,1):
  # Short diagonal cheeks join the tray to the existing outside protector cheeks.
  lower=block((sign*13.8-1.2,49.8,3),(sign*13.8+1.2,54,5))
  higher=block((sign*13.8-1.2,52,22),(sign*13.8+1.2,71,24))
  tray+= (lower+higher).hull()
 # Second set of inward rails accepts the optional nominal 16 mm sled from below.
 for y in (57,73):
  tray+=block((-12,y-2.4,22),(12,y+2.4,24.4))
  for x in (-8,8):tray-=cyl_z(x,y,20,26,1.15)
 # Leave a through-notch at the aft edge for ribbon access to either board face.
 tray-=block((-5.8,48.7,21),(5.8,53,25))
 mount+=tray
 return old,mount,camera,pcb

def transmitter():
 # Size of related V2 in XY; provisional height budget only. No connector/sled model.
 return block((-8.5,58.75,14),(8.5,71.25,19))
def main():
 old,mount,lens,pcb=geom(); pieces={p.stem:load(p) for p in BASE.glob('*.stl') if 'Camera_protector' not in p.name and 'Wire_Protector' not in p.name}
 pieces.update({p.stem:load(p) for p in (HERE.parent/'X240 removable guards R1'/'Installed STL').glob('*.stl')})
 for n,s in [('RunCam Split 4 V3 lens - drawing reconstruction',lens),('RunCam Split 4 V3 recorder - board outline only',pcb),('Camera protector with recorder carrier R1',mount),('RUSH Tank Tiny - provisional module only',transmitter())]:
  print(n,len(s.decompose()),s.volume());write(s,n)
  for k,m in pieces.items():
   ov=(s^m).volume()
   if ov>.001:print('intersects',k,round(ov,5),'old baseline',(old^m).volume() if s is mount else 0)
 for n,m in [('lens',lens),('recorder',pcb)]:print('to mount',n,(m^mount).volume())
if __name__=='__main__':main()
