"""Remove one group at a time within the hand's footprint; count both directions."""
from collections import Counter
from source.full import figure as f, assemble_full
from scripts.vector_visibility import bbox, overlaps, visible_fragments

scene=f.build()
faces=assemble_full.scene_faces(scene)
cloth=set(f.lower_parts())
palm={"A-hand","A-thumb"}
digits={f"A-finger-{i}" for i in range(1,5)}
region=bbox([v for tri,_,name in faces if name in palm|digits for v in tri])
near=[face for face in faces if overlaps(region,bbox(face[0]))]


def areas(hidden):
    result=Counter()
    for ring,_,name in visible_fragments([face for face in near if face[2] not in hidden]):
        result[name]+=abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(ring,ring[1:]+ring[:1])))/2
    return result


actual=areas(set())
bare=areas(cloth)
for group in (palm,digits):
    without=areas(group)
    print(sorted(group),"cloth hidden",round(sum(without[k]-actual[k] for k in cloth),1),
          "behind cloth",round(sum(bare[k]-actual[k] for k in group),1))
