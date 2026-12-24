"""Measure the length hidden by the bow along each authored collar curve."""
from math import dist
from source.full import figure as f, ribbon as r, assemble_full
from source.lines import Occluders, densify

scene=f.build()
parts=scene["parts"]
cloth=parts[r.OWNER]
faces=assemble_full.scene_faces(scene)
tie=cloth.faces()
names=[label for label,_ in r.sections()]
row=2*(len(cloth.grid[0])-1)
step=r.STEPS*row
assert len(tie)==(len(names)-1)*step
begin,end=names.index("root")*step,names.index("tuck")*step
outside=Occluders([item for item in faces if item[2]!=r.OWNER])
bow=Occluders(tie)
wings=Occluders(tie[begin:end])
others=Occluders(tie[:begin]+tie[end:])
print("pin",cloth.anchors["pin"][0])

for side in ("left","right"):
    leaf=parts["A-collar-"+side]
    pts=[leaf.frame.support().local_to_world(p) for p in leaf.outline]
    n=(len(pts)-1)//3
    assert len(pts)==3*n+1
    for i,edge in enumerate(("inner","roll","hem")):
        path=densify(pts[i*n:(i+1)*n+1],step=.5)
        lengths=[dist(a[:2],b[:2]) for a,b in zip(path,path[1:])]
        def length(mask):
            return sum(size for size,a,b in zip(lengths,mask,mask[1:]) if a and b)
        clear=[not outside.occluded(*p) for p in path]
        seen=[ok and not bow.occluded(*p) for ok,p in zip(clear,path)]
        only=[ok and wings.occluded(*p) and not others.occluded(*p)
              for ok,p in zip(clear,path)]
        print(side,edge,*(round(v,1) for v in (sum(lengths),length(clear),length(seen),length(only))))
    if len(leaf.edges)==2:
        from math import atan2,degrees
        roll,binding=leaf.edges
        assert roll.points[-1]==binding.points[0]
        assert roll.points+binding.points[1:]==leaf.outline
        print(side,"from downward vertical",
              [round(degrees(atan2(q.u-p.u,p.v-q.v)),1)
               for p,q in (roll.points[-2:],binding.points[:2])])
