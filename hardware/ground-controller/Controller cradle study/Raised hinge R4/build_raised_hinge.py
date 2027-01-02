"""Installed coordinates mm. Player's right is positive X; front is negative Y."""
from pathlib import Path
import sys,math
import numpy as np,trimesh,manifold3d as mf
DIR=Path(__file__).resolve().parent
sys.path[:0]=[str(DIR.parent/'Two-piece R2'),str(DIR.parent)]
from build_sandwich import block,rail,ribbon,cz,union,screw_pair,trial_fasteners,blob
from build_cradle import CONTROLLER,contact_pad,beam,node,along_y
H=(45.,-32.);OPEN=120.; BOARD=-3.; WEB=-13.
TOP_Y=-11.8; BOT_Y=-11.; HINGE_LOW=(112.,129.2)
BOLTS=[(-20.5,TOP_Y,109.1,1),(-20.5,BOT_Y,27.5,-1)]
def pivot(z,h,r):return cz(*H,z,h,r)
def swing(piece,angle):return piece.translate((-H[0],-H[1],0)).rotate((0,0,angle)).translate((H[0],H[1],0))
def cylinder_points(a,b,r):
 a,b=map(np.array,(a,b)); v=b-a;z=v/np.linalg.norm(v); seed=np.array([0.,0.,1.]) if abs(z[2])<.92 else np.array([1.,0.,0.])
 x=np.cross(seed,z);x/=np.linalg.norm(x);y=np.cross(z,x)
 return mf.Manifold.cylinder(np.linalg.norm(v),r,quality=36).transform(np.column_stack((x,y,z,a)))
def pin_hardware(z):
 # Boneham CPSS 3 x 30 mm, head 4.5 x 1.2, cross hole 1.1 centred 2.1 from tip.
 x,y=H;base=HINGE_LOW[-1]+8.7+.13;bottom=base-30;axis_z=bottom+2.1
 shaft=pivot(bottom,30,1.5)+pivot(base-.02,1.22,2.25)
 shaft-=cylinder_points((x-2,y,axis_z),(x+2,y,axis_z),.55)
 # Nominal DIN 94 split cotter: simplified installed envelope; clinched legs point away from the controller.
 # Two 0.42 mm round wires approximate the split section, with one return loop and two outward legs.
 cot=[]
 for sign in (-1,1):
  tip=8.5 if sign>0 else 9.5
  pts=[(x+2.75,y+sign*.80,axis_z),(x+1.55,y+sign*.22,axis_z),(x-1.7,y+sign*.22,axis_z),(x-3.0,y+sign*.65,axis_z),(x-tip,y+sign*2.1,axis_z)]
  cot+=[cylinder_points(a,b,.212) for a,b in zip(pts,pts[1:])]
 # Approximate the bent head on the right at the outer rim of the pin.
 arc=[(x+2.75+1.15*np.sin(t),y+.80*np.cos(t),axis_z) for t in np.linspace(0,np.pi,10)]
 cot.extend(cylinder_points(a,b,.23) for a,b in zip(arc,arc[1:]))
 return shaft,union(cot)
def hinge_modules(z):
 x,y=H; ro=4.55;clear_bore=1.69
 # Two fixed journal cheeks and central moving leaf, with 0.40 mm gap each side.
 lower=pivot(z,2.5,ro);moving=pivot(z+2.90,2.9,ro);upper=pivot(z+6.20,2.5,ro)
 fixed=lower+upper
 # Connect fixed cheeks at +Y. Moving spoke sweeps on the opposite side.
 # Horizontal ribs in each cheek's own height interval. Each extended neck starts inside the actual barrel.
 def neck(za):return (cz(x,y+1,za,2.5,3.0)+cz(x,y+7.1,za,2.5,2.7)).hull()
 fixed+=neck(z)+neck(z+6.2)+block((x-2.5,y+5.4,z),(x+2.5,y+8.4,z+8.7))
 drill=pivot(z-1,11,clear_bore)
 return moving-drill,fixed-drill
def shapes():
 tri=trimesh.load(CONTROLLER).triangles;rear=[];front=[]
 for sg in (-1,1):
  x=sg*24.5;xc=sg*33.;zc=71.
  # Keep only 2.6 mm of conforming shoe thickness along Y. Limit its footprint to 14 x 8 mm.
  contact=contact_pad(xc,zc,tri)
  shoe=(contact-contact.translate((0,2.6,0))) ^ beam((xc-3.,zc),(xc+3.,zc),4.,-35,45)
  rear.append(shoe)
  # Rear rib and low-profile saddle overlap inside the shoe while staying behind its contact face.
  end=node((sg*30.5,zc),1.5,-16.5,1.9)
  start=node((x,zc),3.5,WEB,3)
  rear.append((start+end).hull())
  rear.append(beam((x,31.5),(x,89.5),4.3,WEB,3))
  rear.extend(beam((x,zz),(0,66.5),3.15,WEB,3) for zz in (54,83))
  for z in (31.5,89.5):rear.append(along_y(x,WEB,z,BOARD,4.25))
  rear.append(block((sg*14-1.7,-9.8,25.8),(sg*14+1.7,BOARD+1.75,27.7)))
  rear.append(rail([(x,-11.5,34.5),(sg*14,-8.3,27.1)],(1.7,1.5,1.3)))
  upper=[(0,-50.9,81.8),(sg*5,-51.3,85.5),(sg*12.6,-51.2,89),(sg*12.6,-51.1,98.8),(sg*14,-50.5,103.6)]
  low=[(0,-48.7,37.1),(sg*7,-48.0,34.2),(sg*15,-47.,28.5)]
  if sg<0:
   upper +=[(-20.5,-48.5,112.6),(-20.5,-42,113.2),(-20.5,-32,113.2),(-20.5,-23,111.4),(-20.5,TOP_Y,111.4)]
   low +=[(-20.5,-42.5,26.1),(-20.5,-34,25.35),(-20.5,-24,25.35),(-20.5,BOT_Y,25.35)]
  else:
   upper +=[(24,-48,112.3),(35,-42,HINGE_LOW[0]+4.35),(H[0],H[1],HINGE_LOW[0]+4.35)]
   low=low[:1]  # The far-right lower branch formerly led to the grip-tip journal.
   front.append(rail([(36.5,-41.1,HINGE_LOW[0]+3.1),(36.5,-41.1,HINGE_LOW[1]+4.35),(H[0],H[1],HINGE_LOW[1]+4.35)],(2.25,1.65,1.4)))
  usz=[(2.05,1.45,1.0),(2.0,1.45,1.3),(2.0,1.45,1.1),(2.05,1.45,1.1),(2.0,1.45,1.1)]+[(2.25,1.65,1.40)]*(len(upper)-5)
  lsz=[(2.5,1.45,1.2),(2.5,1.45,1.2),(2.5,1.65,1.3)]+[(2.30,1.65,1.40)]*(len(low)-3)
  front.append(ribbon(upper,usz))
  if sg<0:front.append(ribbon(low,lsz))
 front.append(ribbon([(0,-48.7,36.5),(0,-49.8,44),(0,-51.,52),(0,-51.7,61),(0,-51.25,71),(0,-51.05,81.8)],[(3.15,1.45,1.4),(4.85,1.45,1.1),(5.15,1.45,1.1),(5.15,1.45,1.1),(4.6,1.45,1.1),(2.05,1.45,1.1)]))
 for x,y,z,d in BOLTS:
  f,r=screw_pair(x,y,z,d);front.append(f);rear.append(r)
  rear.append(rail([(-24.5,-11.5,90 if d==1 else 36),(x-6.,y+.65,z-5*d)],(2.1,1.6,1.3)))
 for idx,z in enumerate(HINGE_LOW):
  f,r=hinge_modules(z);front.append(f);rear.append(r)
  anchors=([(24.5,-11.5,88),(25.5,-10.5,103.5),(30.5,-13,113.6),(39.5,-19.5,z+4.35),(H[0],H[1]+6.8,z+4.35)] if idx==0 else [(39.5,-19.5,HINGE_LOW[0]+4.35),(39.5,-19.5,z+4.35),(H[0],H[1]+6.8,z+4.35)])
  rear.append(rail(anchors,(2.1,1.7,1.6)))
 fr,rr=union(front),union(rear)
 for x in (-24.5,24.5):
  for z in (31.5,89.5):rr-=along_y(x,WEB-1,z,BOARD+1,1.4)
 for x,y,z,d in BOLTS:
  lo,hi=sorted((z-9*d,z+5*d));hole=cz(x,y,lo,hi-lo,2.175);fr-=hole;rr-=hole
  lo,hi=sorted((z-8.6*d,z-2*d));rr-=cz(x,y,lo,hi-lo,9.15/math.sqrt(3),6)
  lo,hi=sorted((z-8.25*d,z-24.5*d));rr-=cz(x,y,lo,hi-lo,5.8)
 for z in HINGE_LOW:
  hole=pivot(z-2,13,1.69);fr-=hole;rr-=hole
 for x,rad in [(-20.5,7.68)]:
  rr-=(cz(x,BOT_Y,21,6.67,rad)+cz(x,-32,21,6.67,rad)).hull()
 rr-=block((-58,-5.1,35),(-25,6,67));rr-=block((25,-5.1,40),(33,6,64))

 return fr,rr
def write(obj,path,one=True):
 m=obj.to_mesh();t=trimesh.Trimesh(m.vert_properties[:,:3],m.tri_verts)
 print(path.name,'connected',t.body_count,'volume',round(t.volume,2),flush=True)
 assert t.is_watertight and (not one or t.body_count==1)
 t.export(path)
if __name__=='__main__':
 f,r=shapes();write(f,DIR/'Player-right hinged front door R4.stl');write(r,DIR/'Rear support with raised shoes R4.stl')
 print('as assembled intersections',round((f^r).volume(),4))
 hd=DIR/'Hardware references';hd.mkdir(exist_ok=True)
 for n,axis in zip(('Upper','Lower'),BOLTS):
  sc,nut=trial_fasteners(*axis);write(sc,hd/(n+' left latch screw.stl'));write(nut,hd/(n+' left latch locknut.stl'))
 pin,clip=pin_hardware(HINGE_LOW[0]);write(pin,hd/'Raised right 30 mm clevis pin.stl');write(clip,hd/'Raised right split cotter.stl',False)
