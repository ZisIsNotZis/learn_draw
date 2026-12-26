"""Compare the visible layer with the nearest woven facing at four lap sections."""
from source.full import figure as f,assemble_full
from itertools import groupby

scene=f.build()
band=scene['parts']['A-underskirt']
cols=len(band.grid[0])-1
faces=band.faces()
assert len(faces)==2*cols*(len(band.grid)-1)
others=[face for face in assemble_full.scene_faces(scene) if face[2]!=band.name]
for y in (780,800,820,840):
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
                row=n//(2*cols) if n<len(faces) else -1
                hits[x].append((z+(x+.5-l)*(w-z)/(r-l),owner,row,dye))
    def label(x):
        stack=sorted(hits[x],reverse=True)
        if not stack: return 'field'
        _,owner,row,dye=stack[0]
        if row>=0:
            owner='free' if row>=(len(band.grid)+1)//2 else 'seated'
        if dye==f.BORDER_BLUE and row>=0: return owner+' stripe'
        if any(k>=0 and c==f.BORDER_BLUE for _,_,k,c in stack):
            owner+=' over stripe'
        return owner
    print(y,[(v[0],v[-1],key) for key,xs in groupby(hits,key=label) if len(v:=list(xs))>=4])
