"""Split the ribbon by construction interval for measurement only."""
from collections import Counter
from source.full import figure, ribbon, assemble_full
from scripts.vector_visibility import visible_fragments, bbox, overlaps


def area(ring):
    return abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(ring,ring[1:]+ring[:1])))/2


scene = figure.build()
tie = scene["parts"][ribbon.OWNER]
bounds = bbox([v for row in tie.grid for v in row])
names = [name for name,_ in ribbon.sections()]
count = ribbon.STEPS*4*ribbon.HALF_COLS
faces = [(tri,color,names[i//count]) for i,(tri,color,_) in enumerate(tie.faces())]
other = [face for face in assemble_full.scene_faces(scene)
         if face[2]!=tie.name and overlaps(bounds,bbox(face[0]))]


def areas(items):
    result = Counter()
    for ring,color,name in visible_fragments(items):
        if name in names:
            result[name,color] += area(ring)
    return result


actual = areas(faces+other)
wrap = names[names.index('wrap'):names.index('knot')]
open_knot = areas([face for face in faces if face[2] not in wrap]+other)
print('interval   front   back   revealed without cinch')
for key in names[:-1]:
    colors = tie.front_fill,tie.back_fill
    print(key,*(round(actual[key,c],1) for c in colors),
          round(sum(open_knot[key,c]-actual[key,c] for c in colors),1))

# Compare exact construction vertices, including both tails and the cinch.
from hashlib import sha256
assert len(tie.faces()) == count*(len(names)-1)
frozen = tie.grid[:names.index('root')*ribbon.STEPS+1]+tie.grid[names.index('tuck')*ribbon.STEPS:]
print('tails and knot',sha256(repr(frozen).encode()).hexdigest())
