"""Verify the whole common terminal and the arm inside the biased cuff."""
from math import dist
from unittest.mock import patch
from source.full import figure as f

def world(part,key):
    return part.frame.support().local_to_world(part.anchors[key].point)

def inspect(turn):
    with patch.dict(f.LAYOUT,turn=turn):
        parts=f.build()['parts']
        for side in ('left','right'):
            sleeve,cuff=(parts['A-'+side+'-'+name] for name in ('sleeve','cuff'))
            for edge in ('left','right'):
                assert dist(world(sleeve,'terminal_'+edge),world(cuff,'contact_'+edge))<1e-7
        shoulder,elbow,wrist=f.arm_chain()
        rail=parts['A-arm'].grid
        def centre(row):
            x,y,_=row[2]
            return x,f.HEIGHT-y
        root=centre(rail[0])
        assert dist(centre(rail[2]),elbow)<1e-7
        assert dist(centre(rail[-1]),wrist)<1e-7
        assert abs(dist(shoulder,root)+dist(root,elbow)-dist(shoulder,elbow))<1e-7
        assert rail[-1]==parts['A-hand'].grid[0]
        assert parts['A-thumb'].grid[0]==tuple(row[0] for row in parts['A-hand'].grid[:2])
        # Arm emerges through the ring. Check containment in projection
        # independently of depth order and pressure on its edges.
        ring=[cuff.frame.support().local_to_world(p) for p in cuff.outline]
        for x,y,_ in rail[0]:
            signs=[(u-a)*(y-b)-(v-b)*(x-a) for (a,b,_),(u,v,_) in zip(ring,ring[1:]+ring[:1])]
            assert min(signs)>0 or max(signs)<0,(turn,x,y,signs)
        print(turn,root,elbow,wrist)

for turn in range(26,37):
    inspect(turn)
