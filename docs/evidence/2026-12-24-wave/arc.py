"""Measure both open ends, their turn and their attachment to the common shaft."""
from source.full import figure as f
from source.parts.frames import face_normal_z
from math import dist,atan2,degrees
from collections import Counter
from hashlib import sha256
from scripts.vector_visibility import bbox,overlaps,_clip_halfspace

def common(a,b):
    poly=list(a)
    for j in range(3):
        p,q,r=b[j],b[(j+1)%3],b[(j+2)%3]
        def side(v):
            return (q[0]-p[0])*(v[1]-p[1])-(q[1]-p[1])*(v[0]-p[0])
        poly=_clip_halfspace(poly,side,side(r)>=0,0)
        if not poly:
            return 0
    return abs(sum(x*v-y*u for (x,y,_),(u,v,_) in zip(poly,poly[1:]+poly[:1])))/2

s=f.build()
shaft,high,low=[s["parts"]["A-hair-"+k] for k in ("streamer","wisp","loop")]
assert high.grid[0]==shaft.grid[-1][1:] and low.grid[0]==shaft.grid[-1][:2]
assert shaft.grid[0]==tuple([s["parts"]["A-hair-fall-left"].grid[-1][0],*s["parts"]["A-hair-fall-left-shade"].grid[-1]])
print("shaft",sha256(repr(shaft.grid).encode()).hexdigest())
faces=[]
area=Counter()
for part in (shaft,high,low):
    signs=Counter()
    for tri,_,name in part.faces():
        signs[face_normal_z(*tri)<0]+=1
        box=bbox(tri)
        for t,n,b in faces:
            if overlaps(b,box):
                area[n,name]+=common(t,tri)
        faces.append((tri,name,box))
    assert set(signs)=={True}
    print(part.name,signs)
print("overlap",area)
for part in (high,low):
    rows=part.grid
    pen=s["pressure"][part.name+"-outer"]
    mid=[((a[0]+b[0])/2,f.HEIGHT-(a[1]+b[1])/2) for a,b in rows]
    print(part.name,"tip",mid[-1],"bearing",round(degrees(atan2(mid[-1][1]-mid[-2][1],mid[-1][0]-mid[-2][0])),2),
          "width",round(dist(*rows[-1]),2),"ink",round(2*dist(pen[-1],(0,0)),2),
          "closest shaft vertex",round(min(dist(a,b) for a in rows[-1] for row in shaft.grid for b in row),2))
    print("left turn",min(mid),"rightmost edge at turn",min(max(p[0] for p in row) for row in rows))
assert sum(area.values())<1.e-6

# Compare the end section to the whole boundary of the shaft. With
# projection overlap excluded, a shortest gap has an endpoint witness.
def to_segment(p,a,b):
    v=[b[i]-a[i] for i in (0,1)]
    t=max(0,min(1,sum((p[i]-a[i])*v[i] for i in (0,1))/sum(k*k for k in v)))
    return dist(p[:2],[a[i]+t*v[i] for i in (0,1)])

bank=[row[0] for row in shaft.grid]+[row[-1] for row in reversed(shaft.grid)]
for part in (high,low):
    a,b=part.grid[-1]
    gap=min([to_segment(p,a,b) for p in bank]+
            [to_segment(p,u,v) for u,v in zip(bank,bank[1:]+bank[:1]) for p in (a,b)])
    print(part.name,"tip clearance",round(gap,2))
    assert gap>f.LINE_POLICY["hair_edge"][1]

# Distinguish the mass near the fork from the light crest and the
# turning lip. Measure the uninked sheet, including the off-frame bank.
for part in (high,low):
    rows=part.grid
    a,b=max(rows,key=lambda row:row[0][1]+row[1][1])
    print(part.name,"crest",round(f.HEIGHT-(a[1]+b[1])/2,1),"span",round(dist(a,b),2))
    for y in ((215,245,275) if part==high else (410,440,470,505,535)):
        hits=[]
        for bank in zip(*rows):
            for (x,u,_),(z,v,_) in zip(bank,bank[1:]):
                if min(u,v)<=f.HEIGHT-y<max(u,v):
                    hits.append(round(x+(z-x)*(f.HEIGHT-y-u)/(v-u),1))
        print(y,sorted(hits))
