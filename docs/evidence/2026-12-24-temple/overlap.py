"""Which parts of the near temple are actually hidden in the default scene?"""
from collections import Counter
from source.full import figure as f, assemble_full
from scripts.vector_visibility import visible_fragments, bbox, overlaps

world = assemble_full.scene_faces(f.build())
rear = 'A-hair-temple'
box = bbox([p for tri,_,owner in world if owner == rear for p in tri])
local = [face for face in world if overlaps(box,bbox(face[0]))]

def areas(drop):
    result = Counter()
    for ring,_,key in visible_fragments([t for t in local if t[2] not in drop]):
        result[key] += abs(sum(x*v-y*u for (x,y,_),(u,v,_) in
                               zip(ring,ring[1:]+ring[:1])))/2
    return result

actual = areas(set())
uncovered = areas({rear})
print('visible', round(actual[rear],2))
for key, diff in (uncovered-actual).most_common():
    if diff > .01:
        print(key, round(diff,2))
for name in ['A-hair-bangs','A-hair-lock-right','A-hair-underlock']:
    print('hidden by',name,round(areas({name})[rear]-actual[rear],2))
