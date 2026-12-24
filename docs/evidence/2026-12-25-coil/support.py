"""Follow the surfaces behind the centre of the near lock, before ink."""
from itertools import groupby,product
from unittest.mock import patch
from source.full import figure as f,assemble_full
from scripts.vector_visibility import bbox,overlaps,depth_plane
import numpy as np

key='A-hair-lock-right'
for yaw,roll in product((32,29,35),(-2,1,4)):
    with patch.dict(f.LAYOUT,head_turn=yaw,eye_roll=roll):
        scene=f.build()
        grid=np.array(scene['parts'][key].grid)
        mid=grid.mean(axis=1)
        probes=np.concatenate((mid,grid[0]))
        x,y,z=probes.T
        box=bbox(probes)
        top=np.full(len(x),-np.inf)
        owners=np.full(len(x),'field',dtype=object)
        for tri,_,name in assemble_full.scene_faces(scene):
            if name==key or not overlaps(box,bbox(tri)): continue
            plane=depth_plane(tri)
            if not plane: continue
            a,b,c=plane
            depth=a*x+b*y+c
            side=[(u-i)*(y-j)-(v-j)*(x-i) for (i,j,_),(u,v,_) in zip(tri,tri[1:]+tri[:1])]
            mask=((np.min(side,axis=0)>=-1e-8)|(np.max(side,axis=0)<=1e-8))&(depth>top)
            top[mask]=depth[mask]
            owners[mask]=name
        print(yaw,roll,"root",*owners[-2:],"in front",np.flatnonzero(top>z).tolist(),
              "below",[(name,len(list(run))) for name,run in groupby(owners[:-2])])
