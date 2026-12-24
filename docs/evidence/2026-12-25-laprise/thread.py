"""Locate visible material rows of the folded facing before ink and field light."""
from source.full import figure as f

band=f.turned_band()
# Only the unsplit control has a one-to-one triangle index here.
assert len(band.faces())==2*(len(band.grid)-1)*(len(band.grid[0])-1)
for y in (760,780,800,820,840,860,880,920):
    front={}
    for n,(tri,colour,_) in enumerate(band.faces()):
        pts=[]
        for a,b in zip(tri,tri[1:]+tri[:1]):
            if min(a[1],b[1])<=f.HEIGHT-y-.5<max(a[1],b[1]):
                t=(f.HEIGHT-y-.5-a[1])/(b[1]-a[1])
                pts.append(tuple(a[k]+t*(b[k]-a[k]) for k in (0,2)))
        if not pts: continue
        (l,z),(r,w)=sorted(pts)
        for x in range(int(l),int(r)+1):
            if l<=x+.5<r:
                depth=z+(x+.5-l)*(w-z)/(r-l)
                front[x]=max(front.get(x,(-1,)),(depth,n//128,n//2%64,colour))
    print(y,[(x,*front[x][1:3]) for x in range(400,801,20) if x in front])
