"""Read the frontmost opaque material across the far sleeve and lap."""
from source.full import figure as f, assemble_full
import numpy as np
scene=f.build()
faces=assemble_full.scene_faces(scene)
xs=np.arange(570,730)+.5
for y in range(530,701,10):
    top=np.full(xs.size,-np.inf)
    owners=np.full(xs.size,'field',object)
    for tri,fill,name in faces:
        if min(p[1] for p in tri)>1024-y-.5 or max(p[1] for p in tri)<1024-y-.5: continue
        a,b,c=np.array(tri)
        m=np.array([b-a,c-a]).T
        if abs(np.linalg.det(m[:2]))<1e-10:continue
        u,v=np.linalg.inv(m[:2])@np.array([xs-a[0],np.full_like(xs,1024-y-.5-a[1])])
        z=a[2]+m[2]@[u,v]
        win=(u>=0)&(v>=0)&(u+v<=1)&(z>top)
        owners[win]="navy" if name=="A-bodice-upper" and fill!=f.CREAM else name[2:]
        top[win]=z[win]
    cuts=np.r_[0,np.where(owners[1:]!=owners[:-1])[0]+1,len(xs)]
    print(y,*[f'{i+570}-{j+570} {owners[i]}' for i,j in zip(cuts,cuts[1:]) if owners[i] in ('blouse-fall-near','blouse-fall-far','bow-ribbon','navy')])
