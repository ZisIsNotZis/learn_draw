"""Compare the visible layer with the nearest woven facing at eight lap sections."""
from source.full import figure as f,assemble_full
from itertools import groupby

scene=f.build()
band=scene['parts']['A-underskirt']
faces=band.faces()
others=[face for face in assemble_full.scene_faces(scene) if face[2]!=band.name]
for y in (770,780,800,820,840,860,880,920):
    hits={x:[] for x in range(400,810)}
    for n,(tri,dye,owner) in enumerate(faces+others):
        points=[]
        for a,b in zip(tri,tri[1:]+tri[:1]):
            if min(a[1],b[1])<=f.HEIGHT-y-.5<max(a[1],b[1]):
                t=(f.HEIGHT-y-.5-a[1])/(b[1]-a[1])
                points.append(tuple(a[k]+t*(b[k]-a[k]) for k in (0,2)))
        if not points: continue
        (l,z),(r,w)=sorted(points)
        for x in range(max(int(l),400),min(int(r)+1,810)):
            if l<=x+.5<r:
                is_facing=n<len(faces)
                hits[x].append((z+(x+.5-l)*(w-z)/(r-l),owner,is_facing,dye))
    def label(x):
        stack=sorted(hits[x],reverse=True)
        if not stack: return 'field'
        _,owner,is_facing,dye=stack[0]
        if is_facing:
            owner='facing'
        if dye==f.BORDER_BLUE and is_facing: return owner+' stripe'
        if any(k and c==f.BORDER_BLUE for _,_,k,c in stack):
            owner+=' over stripe'
        return owner
    print(y,[(v[0],v[-1],key) for key,xs in groupby(hits,key=label) if len(v:=list(xs))>=4])
