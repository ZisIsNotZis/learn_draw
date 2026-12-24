"""Find the near selvedge in the line inventory and test its depth breaks."""
from source.full import figure as f, assemble_full as a
from source.lines import Occluders,densify,visible_runs_of_mark

s=f.build()
key="A-skirt-teal"
edge=tuple(row[-1] for row in s["parts"][key].grid)
print([name for name,k,_,_,p in a.mark_geometry(s) if k==key])
pts=densify(edge)
def xy(i):
    x,y,_=pts[i]
    return round(x),round(f.HEIGHT-y)

for removed in (set(),{"A-hand"},{"A-hand","A-arm","A-thumb",*(f"A-finger-{i}" for i in range(1,5))}):
    occ=Occluders([face for face in a.scene_faces(s) if face[2] not in removed])
    print(sorted(removed),[(xy(i),xy(j)) for i,j in visible_runs_of_mark(edge,occ)])
