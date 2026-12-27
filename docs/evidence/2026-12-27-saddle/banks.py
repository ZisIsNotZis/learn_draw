"""Count disconnected patches of the same dye by positive-length shared edges."""
from collections import defaultdict
from source.full import figure as f

p=f.lower_parts()['A-skirt-teal']
by_colour=defaultdict(list)
for tri,c,_ in p.faces():
    if c!=p.front_fill:
        by_colour[c].append([tuple(round(v,9) for v in q) for q in tri])
for c,triangles in by_colour.items():
    sizes=[]
    rest=set(range(len(triangles)))
    while rest:
        queue=[rest.pop()]
        for i in queue:
            for j in tuple(rest):
                if len(set(triangles[i]).intersection(triangles[j]))>=2:
                    queue.append(j)
                    rest.remove(j)
        sizes.append(len(queue))
    pts=[(x,f.HEIGHT-y) for tri in triangles for x,y,z in tri]
    print(c,len(triangles),sorted(sizes),tuple((round(min(q)),round(max(q))) for q in zip(*pts)))
    if hasattr(p,'material_faces'):
        assert len(sizes)==1

if hasattr(p,'material_faces'):
    from itertools import product
    from unittest.mock import patch
    from pathlib import Path
    import sys
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-facing'))
    from tiling import check
    far,knee,(x,y)=f.LAYOUT['lap_supports']
    for dx,dy in product((-8,0,8),repeat=2):
        with patch.dict(f.LAYOUT,lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
            train=f.lower_parts()['A-skirt-teal']
            for dye in by_colour:
                with patch.object(f,'BORDER_BLUE',dye):
                    assert check(train)>0
