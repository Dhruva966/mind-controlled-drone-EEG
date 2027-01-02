"""Controller sandwich R2, mm. World rear +Y, upright +Z, Pi component side +Y."""
from pathlib import Path
import sys, math
import numpy as np,trimesh,manifold3d as mf
DIR=Path(__file__).resolve().parent
sys.path.insert(0,str(DIR.parent))
from build_cradle import CONTROLLER,contact_pad,along_y,block,beam,node
WEB=-13.; TH=3.; BOARD=-3.; LOW=31.5; HIGH=89.5
TOP_Y=-11.8
BOTTOM_Y=-11.0
SCREWS=[(20.5,TOP_Y,109.1,1),(-20.5,BOTTOM_Y,27.5,-1)]
def cz(x,y,z,h,r,n=60):return mf.Manifold.cylinder(h,r,quality=n).translate((x,y,z))
def union(seq):return mf.Manifold.batch_boolean(seq,mf.OpType.Add)
def blob(p,size):
 x,y,z=p;dx,dy,dz=size
 return block((x-dx,y-dy,z-dz),(x+dx,y+dy,z+dz))
def ribbon(path,sizes):
 nodes=[blob(p,s) for p,s in zip(path,sizes)]
 return union([(a+b).hull() for a,b in zip(nodes,nodes[1:])])
def rail(points,size):
 return ribbon(points,[size]*len(points))
def screw_pair(x,y,z,d):
 # Split plane at z. +d is the head entry side, -d the locking-nut side.
 def band(a,b,r,n=60):
  low,hi=sorted((z+a*d,z+b*d));return cz(x,y,low,hi-low,r,n)
 front=band(.15,4.35,7.35)-band(-.1,4.65,2.175)
 rear=band(-8.25,-.15,7.35)-band(-8.6,.05,2.175)
 # Open face lets a locknut enter axially while detached. Hex flats resist rotation.
 pocket=band(-8.55,-2.0,9.15/math.sqrt(3),6)
 rear-=pocket
 return front,rear
def key_pair(x,y,z,d):
 def band(a,b,r):
  low,hi=sorted((z+a*d,z+b*d));return cz(x,y,low,hi-low,r)
 cap=band(.15,3.05,4.5)
 # Round pin assists location; bolt and closed shell restrain the halves.
 pin=band(-2.45,.3,2.35);socket=band(-4.9,-.15,4.7)-band(-2.83,.2,2.67)
 return cap+pin,socket
def shapes():
 tri=trimesh.load(CONTROLLER).triangles
 rear=[]; front=[]
 for sg in (-1,1):
  x=sg*24.5;shoe=contact_pad(sg*41,47,tri);rear.append(shoe)
  rear.append((beam((sg*41-3,47),(sg*41+3,47),4.3,-6.9,1.4)+node((x,55),4.2,WEB,TH)).hull())
  rear.append(beam((x,LOW),(x,HIGH),4.3,WEB,TH))
  # Bottom cross member is above the socket entrance. A broad lower card opening remains.
  rear.append(beam((x,54),(0,66.5),3.15,WEB,TH))
  rear.append(beam((x,83),(0,66.5),3.15,WEB,TH))
  for z in (LOW,HIGH):rear.append(along_y(x,WEB,z,BOARD,4.25))
  rear.append(block((sg*14-1.7,-9.8,25.8),(sg*14+1.7,BOARD+1.75,27.7)))
  rear.append(rail([(x,-11.5,34.5),(sg*14,-8.3,27.1)],(1.7,1.5,1.3)))
  # Front-to-back hoops keep the top central connector and underside headset region open.
  fx=sg*20.5
  upper=[(0,-50.9,81.8),(sg*5,-51.3,85.5),(sg*12.6,-51.2,89),(sg*12.6,-51.1,98.8),(sg*14,-50.5,103.6),(sg*20.5,-48.5,112.6),(fx,-42,113.2),(fx,-32,113.2),(fx,-23,111.4),(fx,TOP_Y,111.4)]
  front.append(ribbon(upper,[(2.05,1.45,1.0),(2.0,1.45,1.3),(2.0,1.45,1.1),(2.05,1.45,1.1),(2.0,1.45,1.1),(2.05,2.,1.55),(2.15,1.6,1.5),(2.4,1.8,1.45),(2.5,1.8,1.45),(2.55,1.9,1.5)]))
  lowpath=[(0,-48.7,37.1),(sg*7,-48.0,34.2),(sg*15,-47.0,28.5),(fx,-42.5,26.1),(fx,-34,25.35),(fx,-24,25.35),(fx,BOTTOM_Y,25.35)]
  front.append(ribbon(lowpath,[(2.5,1.45,1.2),(2.5,1.45,1.2),(2.5,1.65,1.5),(2.3,1.8,1.5),(2.4,1.8,1.45),(2.55,1.8,1.45),(2.5,1.8,1.45)]))
  for y,z,d,bolt in [(TOP_Y,109.1,1,sg==1),(BOTTOM_Y,27.5,-1,sg==-1)]:
   half,rec=(screw_pair if bolt else key_pair)(fx,y,z,d)
   front.append(half);rear.append(rec)
   rz=z+(-5.0 if bolt else -3.6)*d
   starting=(x,-11.5,90 if d==1 else 36)
   target_x=fx+sg*(6.0 if bolt else 3.5)
   rear.append(rail([starting,(target_x,y+.65,rz)],(2.1,1.6,1.3)))
 # Follow the selected centre strip on the front face with gently varying offset.
 front.append(ribbon([(0,-48.7,36.5),(0,-49.8,44),(0,-51.0,52),(0,-51.7,61),(0,-51.25,71),(0,-51.05,81.8)],
                     [(3.15,1.45,1.4),(4.85,1.45,1.1),(5.15,1.45,1.1),(5.15,1.45,1.1),(4.6,1.45,1.1),(2.05,1.45,1.1)]))
 fr=union(front);rr=union(rear)
 for x in (-24.5,24.5):
  for z in (LOW,HIGH):rr-=along_y(x,WEB-1,z,BOARD+1,1.4)
 # Repeat cuts after adding rails so joining ribs never partially obstruct hardware.
 for x,y,z,d in SCREWS:
  lo,hi=sorted((z-9*d,z+5*d))
  hole=cz(x,y,lo,hi-lo,2.175);fr-=hole;rr-=hole
  lo,hi=sorted((z-8.6*d,z-2*d));rr-=cz(x,y,lo,hi-lo,9.15/math.sqrt(3),6)
  lo,hi=sorted((z-8.25*d,z-24.5*d));rr-=cz(x,y,lo,hi-lo,5.8)
 for x,y,z,d in [(-20.5,TOP_Y,109.1,1),(20.5,BOTTOM_Y,27.5,-1)]:
  lo,hi=sorted((z-2.83*d,z+.15*d));rr-=cz(x,y,lo,hi-lo,2.67)
  # Open the keyways toward the controller face so both pins exit in the same direction.
  rr-=block((x-2.67,y-9,lo),(x+2.67,y+.04,hi))
 # Leave 0.3 mm relief at the lower lips and a clear forward extraction lane.
 for x,rad in [(-20.5,7.68),(20.5,4.83)]:
  lower_clear=(cz(x,BOTTOM_Y,21,6.67,rad)+cz(x,-32,21,6.67,rad)).hull();rr-=lower_clear
 # Lower the two braces below the PCB edge and reserve the left side-port insertion lane.
 # Keep the original shell-following faces on both rear shoes wherever material remains.
 rr-=block((-58,-5.1,35),(-25,6,67))
 rr-=block((25,-5.1,40),(33,6,64))
 # Trim the newly lowered left brace back to the scanned pad substrate at its outer root.
 actual_shoe=contact_pad(-41,47,tri)
 rr-=block((-51,-26,40.45),(-39.8,3.1,52.75))-actual_shoe
 return fr,rr

def trial_fasteners(x,y,z,d):
 def band(a,b,r,n=60):
  lo,hi=sorted((z+a*d,z+b*d));return cz(x,y,lo,hi-lo,r,n)
 # 1/2-inch trial under-head length; no modeled threads. Head driver and lock insert approximate.
 screw=(band(4.35,7.1,3.85)+band(4.35-12.7,4.55,2.0828))-band(5.25,7.3,1.48,6)
 nut=band(-7.,-2.,8.731/math.sqrt(3),6)-band(-7.1,-1.9,2.13)
 return screw,nut
def export(s,name):
 m=s.to_mesh();t=trimesh.Trimesh(m.vert_properties[:,:3],m.tri_verts)
 print(name, 'bodies',t.body_count,'vol',round(t.volume/1000,3),'bounds',t.bounds,flush=True)
 assert t.body_count==1 and t.is_volume
 t.export(DIR/(name+'.stl'))
if __name__=='__main__':
 a,b=shapes();export(a,'Front fork and underwrap R2');export(b,'Rear Pi support and contoured legs R2');print('overlap', (a^b).volume(),flush=True)
 hardware=DIR/'Hardware references';hardware.mkdir(exist_ok=True)
 for label,axis in zip(('Upper','Lower'),SCREWS):
  screw,nut=trial_fasteners(*axis)
  for n,part in [('screw',screw),('locknut',nut)]:
   m=part.to_mesh();trimesh.Trimesh(m.vert_properties[:,:3],m.tri_verts).export(hardware/(label+' 8-32 '+n+' - nominal.stl'))
