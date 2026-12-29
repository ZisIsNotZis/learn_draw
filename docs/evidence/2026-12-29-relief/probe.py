from source.full import figure as f
from unittest.mock import patch
import math
for step in range(9):
    with patch.dict(f.LAYOUT,f.respond(step/8)):
        scene=f.build()
        for name,_,owners,a,b,stops in f.relief(scene['parts']):
            assert math.dist(a,b)>5,(name,a,b)
            assert all((o if isinstance(o,str) else o[0]) in scene['parts'] for o in owners)
            if not step: print(name,a,b)
