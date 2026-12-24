"""Which part is in front of the stitched turn? Report layers along the knee."""
from source.full import figure as f
from source.lines import Occluders
import numpy as np
from itertools import groupby

pieces=f.lower_parts()
band=pieces.pop('A-underskirt')
cloth=band.faces()
faces=cloth+[t for v in pieces.values() for t in v.faces()]
train_start=len(cloth)
for key,value in pieces.items():
    if key=="A-skirt-teal": break
    train_start+=len(value.faces())
m=Occluders(faces)
a,b,c=m.a,m.b,m.c
def cross(u,v):
    return u[:,0]*v[:,1]-u[:,1]*v[:,0]
det=cross(a-c,b-c)
ok=abs(det)>1e-10
det=np.where(ok,det,1.)
def layers(x,y,detail=False):
    p=np.array([x+.5,f.HEIGHT-y-.5,0.])
    u,v=cross(p-c,b-c)/det,cross(a-c,p-c)/det
    z=c[:,2]+u*(a[:,2]-c[:,2])+v*(b[:,2]-c[:,2])
    hits=np.flatnonzero(ok&(u>=0)&(v>=0)&(u+v<=1))
    def label(i):
        if i>=len(cloth): return faces[i][2]
        row,col=divmod(int(i)//2,64)
        return ('return' if row>=8 else 'sewn',faces[i][1])
    if detail and len(hits) and faces[hits[z[hits].argmax()]][2]=="A-skirt-teal":
        t=int(hits[z[hits].argmax()])-train_start
        return divmod(t//2,f.TRAIN_COLS)
    return tuple(label(i) for i in sorted(hits,key=z.__getitem__,reverse=True))
for x in (490,500,520,540):
    for stack,ys in groupby(range(800,951),lambda y:layers(x,y)):
        q=list(ys)
        if len(q)>=4: print(x,q[0],q[-1],stack)
for x in (490,500):
    print("train cells",x,[(y,layers(x,y,True)) for y in range(825,878,10)])
