"""Count vertical samples of visible loose cloth beyond the belt on the lap."""
import numpy as np
from source.full import figure as f, assemble_full
from source.lines import Occluders
faces = assemble_full.scene_faces(f.build())
m = Occluders(faces)
names = np.array([name for _, _, name in faces])
def cross(u,v):
    return u[:,0]*v[:,1]-u[:,1]*v[:,0]

lower = list(f.lower_parts())
for x in range(620,731,10):
    sel = np.logical_and(np.minimum.reduce((m.a,m.b,m.c))[:,0]<=x+.5,
                         np.maximum.reduce((m.a,m.b,m.c))[:,0]>=x+.5)
    a,b,c = (t[sel] for t in (m.a,m.b,m.c))
    owners = names[sel]
    det = cross(a-c,b-c)
    valid = abs(det)>1e-10
    det = np.where(valid,det,1.)
    lap = np.isin(owners,lower)
    belt = owners=='A-waist-band'
    hits = []
    for y in range(650,780):
        delta = np.array([x+.5,f.HEIGHT-y-.5,0])-c
        u,v = cross(delta,b-c)/det,cross(a-c,delta)/det
        inside = valid & (u>=0) & (v>=0) & (u+v<=1)
        if not any(lap & inside) or any(belt & inside): continue
        z = c[:,2]+u*(a[:,2]-c[:,2])+v*(b[:,2]-c[:,2])
        winner = owners[np.argmax(np.where(inside,z,-np.inf))]
        if winner.startswith('A-blouse-fall-'): hits.append(y)
    if hits: print(x,min(hits),max(hits),len(hits))
