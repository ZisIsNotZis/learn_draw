from source.full import figure as f
from unittest.mock import patch
import math
for step in range(9):
    with patch.dict(f.LAYOUT,f.respond(step/8)):
        scene=f.build()
        ring,=[pts for n,o,c,pts,col in scene['sheet_marks'] if n=='A-hat-dome']
        assert ring[0]==ring[-1] and len(set(ring))==len(ring)-1
        print(len(ring),max(math.dist(a,b) for a,b in zip(ring,ring[1:])))
