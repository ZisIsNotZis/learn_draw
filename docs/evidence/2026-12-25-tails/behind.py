"""Nearest strip interval and underlying support at report and authored line samples."""
from collections import Counter
from math import dist
from source.full import figure as f, assemble_full as assembly, ribbon as r
from source.lines import densify, DEPTH_TOLERANCE
import numpy as np
import sys
step=float(sys.argv[1]) if len(sys.argv)>1 else 1
scene=f.build()
bow=scene['parts'][r.OWNER]
names=[n for n,_ in r.sections()]
stride=r.STEPS*2*(len(bow.grid[0])-1)
def owner(i):
    return 'wind' if i<names.index('root')*stride else 'drop' if i>=names.index('knot')*stride else 'tie'
cloth=[(t,c,owner(i)) for i,(t,c,n) in enumerate(bow.faces())]
rest=[face for face in assembly.scene_faces(scene) if face[2]!=r.OWNER]
def nearest(points,faces):
    x,y=points[:,:2].T
    left,right,bottom,top=x.min(),x.max(),y.min(),y.max()
    z=np.full(len(x),-np.inf)
    index=np.full(len(x),-1)
    for i,((a,b,c),_,_) in enumerate(faces):
        if max(a[0],b[0],c[0])<left or min(a[0],b[0],c[0])>right: continue
        if max(a[1],b[1],c[1])<bottom or min(a[1],b[1],c[1])>top: continue
        u,v=np.subtract(a,c),np.subtract(b,c)
        det=u[0]*v[1]-u[1]*v[0]
        if abs(det)<1e-12: continue
        l=((x-c[0])*v[1]-(y-c[1])*v[0])/det
        k=((y-c[1])*u[0]-(x-c[0])*u[1])/det
        depth=c[2]+l*u[2]+k*v[2]
        hit=(l>=-1e-9)&(k>=-1e-9)&(l+k<=1+1e-9)&(depth>z)
        z[hit]=depth[hit]
        index[hit]=i
    return z,index
axis=np.arange(544+step/2,672,step)
points=np.stack(np.meshgrid(axis,f.HEIGHT-axis),axis=-1).reshape(-1,2)
z,i=nearest(points,cloth)
w,j=nearest(points,rest)
counts=Counter((cloth[a][2],cloth[a][1],rest[b][2] if b>=0 else 'field')
               for a,b in zip(i[z>w],j[z>w]))
for key,count in sorted(counts.items()):
    print(*key,count*step**2)
print('total',sum(counts.values())*step**2)
# Attribute projected arc length by short segment midpoint, excluding marks
# still buried by other surfaces after lifting the entire bow.
bounds=np.array([p for tri,_,_ in cloth for p in tri])
lo,hi=bounds.min(axis=0),bounds.max(axis=0)
samples=[]
labels=[]
for name,support,_,_,line in assembly.mark_geometry(scene):
    if support==r.OWNER: continue
    line=densify(line,step)
    for a,b in zip(line,line[1:]):
        p=(np.array(a)+b)/2
        if lo[0]<=p[0]<=hi[0] and lo[1]<=p[1]<=hi[1]:
            samples.append(p)
            labels.append((name,dist(a[:2],b[:2])))
points=np.array(samples)
z,i=nearest(points,cloth)
w,j=nearest(points,rest)
lost=Counter()
whole=Counter()
for q in np.flatnonzero((z>points[:,2]+DEPTH_TOLERANCE)&(w<=points[:,2]+DEPTH_TOLERANCE)):
    name,length=labels[q]
    whole[cloth[i[q]][2],name]+=length
    if not (544<=points[q,0]<672 and 544<=f.HEIGHT-points[q,1]<672): continue
    lost[cloth[i[q]][2],cloth[i[q]][1],name]+=length
for key,length in lost.most_common():
    print(*key,round(length,2))
for key,length in whole.most_common():
    print("whole",*key,round(length,2))
