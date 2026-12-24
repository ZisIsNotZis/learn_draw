"""Which visible orbital surfaces extend beyond the face silhouette?"""
from scripts.vector_visibility import bbox,overlaps,visible_fragments
from source.full import figure as f, assemble_full

scene=f.build()
faces=assemble_full.scene_faces(scene)
def area(ring):
    return abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(ring,ring[1:]+ring[:1])))/2

for part in ("A-lash-left","A-brow-left","A-upper-lid-left"):
    box=bbox([v for tri,_,name in faces if name==part for v in tri])
    # In this diagnostic alone lift the supporting face in front of the eye.
    # Any eye material still visible lacks face support at that position.
    stack=[]
    for tri,colour,name in faces:
        if not overlaps(bbox(tri),box):
            continue
        if name=="A-face":
            tri=tuple((x,y,1.) for x,y,_ in tri)
        stack.append((tri,colour,name))
    residue=sum(area(r) for r,_,name in visible_fragments(stack) if name==part)
    print(part,round(residue,6))
