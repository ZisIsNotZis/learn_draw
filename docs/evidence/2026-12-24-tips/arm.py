"""Keep the sleeve, arm and all competing occluders. Remove only the loose strand."""
from source.full import figure as f,assemble_full
from scripts.vector_visibility import visible_fragments,bbox,overlaps
from collections import Counter
from math import dist

scene=f.build()
parts=scene["parts"]
arm=parts["A-arm"].grid
hand=parts["A-hand"].grid
assert arm[-1]==hand[0]
def center(row):
    return tuple((a+b)/2 for a,b in zip(row[0],row[-1]))
root,elbow,wrist=map(center,(arm[0],arm[2],arm[-1]))
print("cuff, elbow, wrist",[(round(x,1),round(f.HEIGHT-y,1)) for x,y,_ in (root,elbow,wrist)])
print("reach",round(dist(elbow[:2],wrist[:2]),1))
key="A-hair-underlock"
strand=parts[key].grid
fan=parts["A-hair-fall-right-shade"].grid
print("shared root",strand[0]==fan[len(fan)//4])
targets=("A-right-sleeve","A-right-cuff","A-arm","A-hand","A-thumb")
faces=assemble_full.scene_faces(scene)
box=bbox([p for tri,_,name in faces if name in targets for p in tri])
local=[face for face in faces if overlaps(box,bbox(face[0]))]

def visible(items):
    areas=Counter()
    for ring,_,k in visible_fragments(items):
        if k in targets:
            areas[k]+=abs(sum(a[0]*b[1]-a[1]*b[0]
                              for a,b in zip(ring,ring[1:]+ring[:1])))/2
    return areas

actual=visible(local)
open_view=visible([tri for tri in local if tri[2]!=key])
for k in targets:
    print(k,round(actual[k],1),round(open_view[k]-actual[k],1))
