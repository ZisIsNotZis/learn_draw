"""Sample the shared bank under opaque surfaces, then through camera light."""
import math
from itertools import product
from unittest.mock import patch
from source.full import figure as f,assemble_full
from source.lines import Occluders

def inside(x,y,rim):
    return sum(a+(y-b)*(u-a)/(v-b)>x for (a,b),(u,v) in zip(rim,rim[1:]+rim[:1])
               if min(b,v)<=y<max(b,v))%2

def inspect():
    scene=f.build()
    mesh=Occluders(assemble_full.scene_faces(scene))
    fields={name:[(p.u,f.HEIGHT-p.v) for p in rim] for name,rim,_ in scene['field']}
    path=fields['A-field-undertow'][:-2]
    light=next(l['rim'] for l in scene['lights'] if l['name']=='A-mint-stream')
    def hidden(x,y):
        return mesh.occluded(x,f.HEIGHT-y,-1) or inside(x,y,fields['A-field-bank'])
    def samples(path):
        for a,b in zip(path,path[1:]):
            for k in range(1+int(math.dist(a,b))):
                yield f.lerp2(a,b,k/(1+int(math.dist(a,b))))
    # The artificial closing side must be buried, even at the hem.
    seam=[path[0],(path[0][0],f.HEIGHT)]
    leaks=[(x,y) for x,y in samples(seam) if not hidden(x,y)]
    assert not leaks,leaks[:1]
    visible=[(x,y) for x,y in samples(path) if x<f.WIDTH and not hidden(x,y)]
    lit=[x for x,y in visible if inside(x,y,light)]
    plain=[x for x,y in visible if not inside(x,y,light)]
    print('ink begins',tuple(round(q) for q in visible[0]),'lit',round(min(lit)),round(max(lit)),
          'plain',round(min(plain)),round(max(plain)),flush=True)
    assert min(plain)<min(lit)

for welcome in (0,1):
    far,knee,(x,y)=f.respond(welcome)['lap_supports']
    for dx,dy in product((0,-8,8),repeat=2):
        with patch.dict(f.LAYOUT,f.respond(welcome)):
            f.LAYOUT.update(lap_supports=(far,knee,(x+dx,y+dy)),seat_depth=f.LAYOUT['seat_depth']-dx)
            inspect()
