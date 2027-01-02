"""Ground controller mount R1. Millimetres; rear is +Y and upright is +Z."""
from pathlib import Path
import math
import numpy as np
import trimesh
import manifold3d as mf

DIR=Path(__file__).resolve().parent
PCB_BOTTOM=28.0
BOARD_REAR=16.0
WEB_REAR=6.0
WEB_THICK=3.2
HALF_HOLES=24.5
# Contact-shoe centers. Actual release and trigger use require a physical controller.
PADS=[(-41.,47.),(41.,47.)]
CONTROLLER=DIR.parents[2]/'Ground station'/'Xbox One S reference'/'Xbox One S reference - installed mm.stl'

def along_y(x,y0,z,y1,r,n=56):
    return mf.Manifold.cylinder(y1-y0,r,quality=n).rotate((-90,0,0)).translate((x,y0,z))
def node(p,r,y,t):
    return along_y(p[0],y,p[1],y+t,r)
def beam(a,b,r,y,t):
    return (node(a,r,y,t)+node(b,r,y,t)).hull()
def block(lo,hi):
    return mf.Manifold.cube(np.subtract(hi,lo)).translate(lo)
def slot(x,z,eye_y):
    # Rounded eye to feed a 10 mm-wide flexible strap along Y. Central opening 12 x 3.8.
    return beam((x-4.1,z),(x+4.1,z),1.9,eye_y-1,WEB_THICK+2)
def contact_pad(xc,zc,tri):
    # Sample the source rear surface along +Y; retain 1.8 mm along Y for compliant padding.
    xx=np.linspace(xc-10,xc+10,25); zz=np.linspace(zc-6.5,zc+6.5,17)
    ax,az=tri[:,0,0],tri[:,0,2]
    ux,uz=tri[:,1,0]-ax,tri[:,1,2]-az
    vx,vz=tri[:,2,0]-ax,tri[:,2,2]-az; det=ux*vz-uz*vx
    points=[]
    for x in xx:
        for z in zz:
            with np.errstate(divide='ignore',invalid='ignore'):
                u=((x-ax)*vz-(z-az)*vx)/det;v=(ux*(z-az)-uz*(x-ax))/det
                ok=(u>=-1e-7)&(v>=-1e-7)&(u+v<=1.0000001)&(abs(det)>1e-9)
                y=tri[:,0,1]+u*(tri[:,1,1]-tri[:,0,1])+v*(tri[:,2,1]-tri[:,0,1])
            points.append((x,max(y[ok])+1.8,z))
    N=len(points);points+= [(x,3,z) for x,y,z in points];faces=[]
    def quad(a,b,c,d):faces.extend([(a,b,c),(a,c,d)])
    for i in range(len(xx)-1):
        for j in range(len(zz)-1):
            a=i*len(zz)+j;b=a+len(zz);c=b+1;d=a+1
            quad(a,b,c,d);quad(d+N,c+N,b+N,a+N)
            for edge,open_edge in [((a,b),j==0),((b,c),i==len(xx)-2),((c,d),j==len(zz)-2),((d,a),i==0)]:
                if open_edge:
                    l,r=edge;quad(r,l,l+N,r+N)
    h=trimesh.Trimesh(points,faces);h.fix_normals()
    cap=mf.Manifold(mf.Mesh(h.vertices.astype('float32'),h.faces.astype('uint32')))
    return cap ^ beam((xc-4,zc),(xc+4,zc),5.2,-30,35)

def main():
    low,high=PCB_BOTTOM+3.5,PCB_BOTTOM+61.5
    mounts=[(sx*HALF_HOLES,z) for sx in (-1,1) for z in (low,high)]
    bodies=[]
    for sign in (-1,1):
        x=sign*HALF_HOLES
        bodies.append(beam((x,low),(x,high),4.2,WEB_REAR,WEB_THICK))
        bodies.append(beam((x,low+14),(0,low+35),3.1,WEB_REAR,WEB_THICK))
        bodies.append(beam((x,high-4),(0,low+35),3.1,WEB_REAR,WEB_THICK))
    tri=trimesh.load(CONTROLLER).triangles
    for x,z in PADS:
        sign=1 if x>0 else -1; post=sign*HALF_HOLES
        shoe=contact_pad(x,z,tri)
        bridge=(beam((x-3,z),(x+3,z),4.4,2,1)+node((post,z+7),4.2,WEB_REAR,WEB_THICK)).hull()
        eyex=x+sign*3;eyez=z+10
        ear=beam((eyex-6,eyez),(eyex+6,eyez),4.6,WEB_REAR,WEB_THICK)
        bodies += [shoe,bridge,ear,beam((post,z+7),(eyex,eyez),3.8,WEB_REAR,WEB_THICK)]
    for x,z in mounts:
        bodies.append(along_y(x,WEB_REAR,z,BOARD_REAR,4.2))
    frame=mf.Manifold.batch_boolean(bodies,mf.OpType.Add)
    for x,z in mounts:
        frame-=along_y(x,WEB_REAR-1,z,BOARD_REAR+1,1.4)
        # Screw from component side; nut installed while controller is detached.
    for x,z in PADS:
        sign=1 if x>0 else -1
        frame-=slot(x+sign*3,z+10,WEB_REAR)
    mesh=frame.to_mesh(); obj=trimesh.Trimesh(mesh.vert_properties[:,:3],mesh.tri_verts)
    assert obj.is_volume and obj.body_count==1
    obj.export(DIR/'Rear cradle R1 - fit study.stl')
    print('Bounds, mm',obj.bounds.tolist(),'Volume, cubic cm',round(obj.volume/1000,3))
if __name__=='__main__':main()
