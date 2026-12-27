"""Resolve near-facing material coordinates by actual camera depth."""
from source.full import figure as f
from itertools import groupby

panel=f.turned_band()
coords={p:(i,j) for i,row in enumerate(panel.grid) for j,p in enumerate(row)}
def sample(faces,y):
    top={}
    for tri,tone,_ in faces:
        hits=[]
        for a,b in zip(tri,tri[1:]+tri[:1]):
            if min(a[1],b[1])<=f.HEIGHT-y-.5<max(a[1],b[1]):
                t=(f.HEIGHT-y-.5-a[1])/(b[1]-a[1])
                hits.append(tuple(u+t*(v-u) for u,v in zip(a+coords.get(a,(-1,-1)),b+coords.get(b,(-1,-1)))))
        if not hits: continue
        a,b=sorted(hits)
        for x in range(max(390,int(a[0])),min(690,int(b[0])+1)):
            if not a[0]<=x+.5<b[0]:continue
            t=(x+.5-a[0])/(b[0]-a[0])
            _,_,z,i,j=(u+t*(v-u) for u,v in zip(a,b))
            if x not in top or z>top[x][0]:top[x]=(z,i,j,tone)
    return top

material=panel.material_faces()
dyed=panel.faces()
for y in range(780,946,10):
    winners=sample(material,y)
    colour=sample(dyed,y)
    assert winners.keys()==colour.keys()
    for x in winners: assert abs(winners[x][0]-colour[x][0])<1e-8
    def ij(x): return tuple(round(v,1) for v in winners[x][1:3])
    print(y,*[(tone,run[0],run[-1],ij(run[0]),ij(run[-1]))
              for tone,xs in groupby(sorted(colour),key=lambda x:colour[x][-1])
              if len(run:=list(xs))>2])
