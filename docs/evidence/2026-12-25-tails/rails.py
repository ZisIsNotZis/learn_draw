"""Check the first changed row relative to the lip and the winding at both tips."""
from source.full import figure as f,ribbon as r
from source.parts.frames import face_normal_z
from unittest.mock import patch
import numpy as np
import sys
for scale in (.85,1.,1.15):
    with patch.object(f,'TORSO_SCALE',scale):
        scene=f.build()
        silk=scene['parts'][r.OWNER]
        grid=np.array(silk.grid)
        knot=scene['meta']['bow']['knot']
        file=sys.argv[1]+str(scale)+'.npy'
        if len(sys.argv)==3:
            np.save(file,grid)
        ref=np.load(file)
        delta=np.linalg.norm(ref-grid,axis=-1)
        assert (delta[:knot-r.STEPS+1]==0).all()
        assert not delta[knot].any()
        assert (ref[:,:,2]==grid[:,:,2]).all()
        faces=silk.faces()
        n=r.STEPS//3*2*(len(grid[0])-1)
        print(scale,'lip to knot',round(delta[:knot].max(),3),'front faces',
              [sum(face_normal_z(*tri)>=0 for tri,_,_ in tip) for tip in (faces[:n],faces[-n:])])
