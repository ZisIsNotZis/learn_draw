"""Which surfaces cover the original compression strokes? Sample before ink."""
from collections import Counter
import numpy as np
from source.full import figure as f,assemble_full as a
from source.lines import Occluders,DEPTH_TOLERANCE
s=f.build()
o=Occluders(a.scene_faces(s))
A,B,C=o.a,o.b,o.c
det=np.cross((B-A),(C-A))[:,2]
for name,owner,kind,_,points in a.mark_geometry(s):
    if not name.startswith(('A-blouse-tuck-','A-blouse-pinch-','A-cheek-lash-')): continue
    owners=Counter()
    for x,y,z in a._dense(points):
        with np.errstate(divide='ignore',invalid='ignore'):
            v=((x-A[:,0])*(C[:,1]-A[:,1])-(y-A[:,1])*(C[:,0]-A[:,0]))/det
            w=((y-A[:,1])*(B[:,0]-A[:,0])-(x-A[:,0])*(B[:,1]-A[:,1]))/det
            depth=A[:,2]*(1-v-w)+v*B[:,2]+w*C[:,2]
            front=np.where((abs(det)>1e-12)&(v>=-1e-9)&(w>=-1e-9)&(v+w<=1+1e-9),depth,-np.inf)
        i=front.argmax()
        owners[str(o.names[i]) if front[i]>z+DEPTH_TOLERANCE else 'clear']+=1
    print(name,dict(owners))
