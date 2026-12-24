"""Does the rear sheet reach the sleeve as the chest turns? Measure before ink."""
from unittest.mock import patch
from source.full import figure as f, assemble_full
from source.parts.frames import face_normal_z
from math import dist

def span(tri,y):
    for (a,b,c),(d,e,g) in zip(tri,tri[1:]+tri[:1]):
        if min(b,e)<=y<max(b,e):
            yield a+(d-a)*(y-b)/(e-b)

for turn in range(26,37):
    with patch.dict(f.LAYOUT,turn=turn):
        scene=f.build()
        p=scene['parts']
        cuff=p['A-right-cuff']
        _,_,a,b=map(cuff.frame.support().local_to_world,cuff.outline)
        mid=p['A-hair-underlock'].grid[24]
        assert dist([(u+v)/2 for u,v in zip(*mid)][:2],
                    [u+(v-u)/16 for u,v in zip(a,b)][:2])<1e-7
        rear=[part for name,part in p.items() if name.startswith('A-hair-fall-right')]
        faces=[tri for part in rear for tri,_,_ in part.faces()]
        assert all(face_normal_z(*tri)<0 for tri in faces)
        assert p['A-hair-underlock'].grid[0]==p['A-hair-fall-right-shade'].grid[6]
        # The corner itself may be a tangent. Compare one unit above it.
        y=a[1]+1
        edge=max(x for tri,_,k in assemble_full.scene_faces(scene) if k==cuff.name for x in span(tri,y))
        inner=min(x for tri in faces for x in span(tri,y))
        print(turn,round(f.HEIGHT-y,2),round(edge,2),round(inner,2),round(inner-edge,2))
