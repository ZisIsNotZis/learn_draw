"""Measure the locus of the iris midline before the lids crop it."""
from source.full import figure as f
from unittest.mock import patch

for yaw in (29,32,35):
    with patch.dict(f.LAYOUT,head_turn=yaw):
        eye=f.eye_parts()
        for side in ('left','right'):
            rim=eye['A-iris-'+side].outline
            # Intersect the actual path, not its bounding box.
            for y in (265,275,285,295):
                cuts=[]
                for a,b in zip(rim,rim[1:]+rim[:1]):
                    v,w=f.HEIGHT-a.v,f.HEIGHT-b.v
                    if min(v,w)<=y<max(v,w):
                        cuts.append(a.u+(b.u-a.u)*(y-v)/(w-v))
                if cuts:
                    assert len(cuts)==2
                    print(yaw,side,y,*(round(x,2) for x in sorted(cuts)),round(sum(cuts)/2,2))
