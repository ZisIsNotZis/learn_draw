"""Test physical seams and fixed landmarks as the rib cage turns."""
from source.full import figure as f, assemble_full
from unittest.mock import patch
from math import dist,atan2,degrees
from hashlib import sha256
import json

def midpoint(row):
    return tuple((a+b)/2 for a,b in zip(row[0],row[-1]))
def screen(p):
    return [round(p[0],2),round(f.HEIGHT-p[1],2)]
for yaw in range(26,37):
    with patch.dict(f.LAYOUT,turn=yaw):
        scene=f.build()
        p=scene['parts']
        pin=p['A-bow-ribbon'].anchors['pin'][0]
        shirt=p['A-bodice-upper'].grid
        for side,col in [('left',0),('right',-1)]:
            sleeve=p['A-'+side+'-sleeve']
            seat=sleeve.frame.support().local_to_world(sleeve.anchors['seat'].point)
            assert dist(seat,shirt[0][col])<1e-8
            collar=p['A-collar-'+side]
            assert min(dist(pin,collar.frame.support().local_to_world(q)) for q in collar.outline)<1e-8
        assert p['A-arm'].grid[-1]==p['A-hand'].grid[0]
        fan=p['A-hair-fall-right-shade'].grid
        assert p['A-hair-underlock'].grid[0]==fan[len(fan)//4]
        if yaw==31:
            a,b=map(midpoint,(shirt[0],shirt[-1]))
            parts={k:sha256(repr(part.grid if hasattr(part,"grid") else (part.outline,part.frame)).encode()).hexdigest() for k,part in p.items()}
            print(json.dumps(dict(pin=screen(pin),shoulders=screen(a),belt=screen(b),
                 tilt=round(degrees(atan2(a[0]-b[0],a[1]-b[1])),2),
                 wrist=screen(midpoint(p['A-arm'].grid[-1])),parts=parts)))
