"""Measure the underarm opening between the torso/lap and the near arm."""
from source.full import figure as f,assemble_full

scene=f.build()
faces=assemble_full.scene_faces(scene)
def cut(tri,y):
    for a,b in zip(tri,tri[1:]+tri[:1]):
        if min(a[1],b[1])<=y<max(a[1],b[1]):
            yield a[0]+(b[0]-a[0])*(y-a[1])/(b[1]-a[1])

arm={"A-arm","A-right-cuff","A-right-sleeve"}
body={"A-bodice-upper","A-waist-band","A-skirt-teal","A-skirt-front"}
for y in range(625,801,25):
    def spans(names):
        return [(x,k) for tri,_,k in faces if k in names
                for x in cut(tri,f.HEIGHT-y)]
    left,cloth=max(spans(body))
    right,limb=min(spans(arm))
    print(y,cloth,round(left,1),limb,round(right,1),round(right-left,1))

# Check actual scene coverage, including pieces omitted from the two contours.
from source.lines import Occluders
mesh=Occluders(faces)
for y in (650,675,700,725,750):
    print(y,[x for x in (780,800,820,840) if mesh.occluded(x,f.HEIGHT-y,-1.)])
