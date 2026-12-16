"""Compare whole scene geometry upstream of visibility in two isolated builds."""
from source.full import figure as f, assemble_full
import hashlib
from collections import defaultdict

scene = f.build()
parts = scene["parts"]
arm = parts["A-arm"].grid
for name,point in zip(("elbow","wrist"),(arm[2][2],arm[-1][2])):
    print(name,round(point[0],2),round(f.HEIGHT-point[1],2),round(point[2],4))
groups = defaultdict(list)
for tri,color,name in assemble_full.scene_faces(scene):
    groups["projection"].append((name,color,tuple((x,y) for x,y,z in tri)))
    if not name.startswith(("A-arm","A-hand","A-thumb","A-finger-")):
        groups["other"].append((name,color,tri))
for key,value in groups.items():
    print(key,hashlib.sha256(repr(value).encode()).hexdigest())
