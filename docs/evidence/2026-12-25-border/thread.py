"""Locate the facing thread under the observed dark arc, through both leaves."""
from source.full import figure as f
from source.lines import Occluders
import numpy as np
parts=f.lower_parts()
lip=parts['A-underskirt']
cloth=lip.faces()
mesh=Occluders(cloth+[face for k,v in parts.items() if k!=lip.name for face in v.faces()])
a,b,c=mesh.a,mesh.b,mesh.c
def cross(u,v):
    return u[:,0]*v[:,1]-u[:,1]*v[:,0]
det=cross(a-c,b-c)
valid=abs(det)>1e-10
det=np.where(valid,det,1.)
def seat(x,y):
    pt=np.array((x+.5,f.HEIGHT-y-.5,0))
    u,v=cross(pt-c,b-c)/det,cross(a-c,pt-c)/det
    z=c[:,2]+u*(a[:,2]-c[:,2])+v*(b[:,2]-c[:,2])
    layers=np.flatnonzero(valid&(u>=0)&(v>=0)&(u+v<=1))
    def label(i):
        if i>=len(cloth): return str(mesh.names[i])
        row,col=divmod(int(i)//2,64)
        return (row,col,cloth[i][1])
    return [label(i) for i in sorted(layers,key=z.__getitem__,reverse=True)]

# Midpoints of the observed navy intervals, sampled outside the build.
for x,ys in [(460,[791]),(500,[850,915]),(540,[880,941]),(580,[909,945]),
             (620,[938]),(660,[947]),(700,[941]),(740,[783,912])]:
    for y in ys:
        print(x,y,seat(x,y))
