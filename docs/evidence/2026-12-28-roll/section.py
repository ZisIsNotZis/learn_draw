"""Follow exposed return from the standing braid through the curved fold."""
from source.full import figure as f
from unittest.mock import patch
from itertools import product,groupby
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-27-crease'))
import course
far,knee,hip=f.LAYOUT['lap_supports']
for dx,dy in product((0,-8,8),repeat=2):
    with patch.dict(f.LAYOUT,lap_supports=(far,knee,(hip[0]+dx,hip[1]+dy)),seat_depth=f.LAYOUT['seat_depth']-dx):
        panel=f.turned_band()
        rows=panel.grid
        faces=panel.material_faces()
        dyed=panel.faces()
        course.coords={p:(i,j) for i,row in enumerate(rows) for j,p in enumerate(row)}
        reverse=[c for i in range(8,14) for _,c,_ in faces[i*128+42:i*128+82]]
        assert set(reverse)=={f.PALE_BLUE}
        # Sample from hinge toward the low turn. Count sustained gaps
        # between exposed blue and navy on the standing leaf.
        lengths=[]
        for fraction in (.25,.5,.75):
            y=round(f.HEIGHT-f.lerp2(rows[8][22],rows[8][28],fraction)[1])
            visible=course.sample(dyed,y)
            plain=course.sample(faces,y)
            assert plain.keys()==visible.keys()
            assert all(abs(visible[x][0]-plain[x][0])<1e-8 for x in plain)
            runs=[(c,len(list(xs))) for c,xs in groupby(sorted(visible),lambda x:visible[x][-1])]
            index=max((i for i,(c,n) in enumerate(runs) if c==f.PALE_BLUE),key=lambda i:runs[i][1])
            lengths.append((y,runs[index][1],runs[index+1][0] if index+1<len(runs) else None))
        assert all(n>0 and c==f.BORDER_BLUE for _,n,c in lengths)
        print('pose',dx,dy,*lengths,flush=True)
