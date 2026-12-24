"""Find proper crossings in the projected banks, including their closing edges."""
from source.full import figure as f

def crossings(rim):
    edges=list(zip(rim,rim[1:]+rim[:1]))
    def side(a,b,c):
        return (b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
    return [(i,j) for i,(a,b) in enumerate(edges)
            for j,(c,d) in enumerate(edges[:i])
            if side(a,b,c)*side(a,b,d)<0 and side(c,d,a)*side(c,d,b)<0]

for name,points,colour in f.field():
    rim=[(p.u,f.HEIGHT-p.v) for p in points]
    assert not crossings(rim),name
    print(name,crossings(rim)[:8])
    for x in (50,170,230,320,380,430,480,520):
        rows=sorted(b+(d-b)*(x-a)/(c-a) for (a,b),(c,d) in zip(rim,rim[1:]+rim[:1])
                    if min(a,c)<=x<max(a,c))
        print(x,[round(y,1) for y in rows if 600<y<850])
