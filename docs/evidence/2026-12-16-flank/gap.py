"""Cross sections of the actual support surfaces before depth clipping."""
from source.full import figure as f, assemble_full
scene=f.build()
faces=assemble_full.scene_faces(scene)
cloth=set(f.lower_parts())
arm={"A-arm","A-hand","A-thumb",*(f"A-finger-{i}" for i in range(1,5))}
elbow,wrist=(scene["parts"]["A-arm"].grid[i][2] for i in (2,-1))
def section(y,group):
    xs=[]
    for tri,_,name in faces:
        if name not in group:
            continue
        for a,b in zip(tri,tri[1:]+tri[:1]):
            if min(a[1],b[1])<=y<max(a[1],b[1]):
                xs.append(a[0]+(y-a[1])*(b[0]-a[0])/(b[1]-a[1]))
    return min(xs),max(xs)
print("height  skirt  inner-arm  outer-arm  clearance")
for i in range(1,12):
    y=elbow[1]+(wrist[1]-elbow[1])*i/8
    _,edge=section(y,cloth)
    inner,outer=section(y,arm)
    print(*(round(v,1) for v in (f.HEIGHT-y,edge,inner,outer,inner-edge)))
