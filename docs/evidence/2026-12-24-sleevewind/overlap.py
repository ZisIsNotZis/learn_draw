"""Test both directions of the contact between the near arm and the skirt."""
from source.full import figure as f,assemble_full
from scripts.vector_visibility import visible_fragments,bbox,overlaps
from collections import Counter
scene=f.build()
world=assemble_full.scene_faces(scene)
cloth=set(f.lower_parts())
digits={'A-thumb',*(f'A-finger-{i}' for i in range(1,5))}
arm={'A-arm','A-hand'}|digits
box=bbox([v for t,_,owner in world if owner in arm for v in t])
local=[item for item in world if overlaps(box,bbox(item[0]))]
def areas(drop):
    total=Counter()
    for ring,_,name in visible_fragments([t for t in local if t[2] not in drop]):
        total[name]+=abs(sum(x*v-y*u for (x,y,_),(u,v,_) in zip(ring,ring[1:]+ring[:1])))/2
    return total
actual=areas(set())
bare=areas(cloth)
for name in ('A-arm','A-hand',*sorted(digits)):
    print(name,'hidden by cloth',round(bare[name]-actual[name],2))
for group in ({'A-arm'},{'A-hand'},digits,arm):
    freed=areas(group)
    print(sorted(group),'covered cloth',[(k,round(freed[k]-actual[k],2)) for k in sorted(cloth) if abs(freed[k]-actual[k])>.01])
