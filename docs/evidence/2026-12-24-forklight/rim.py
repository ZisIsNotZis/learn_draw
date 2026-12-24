"""Find proper crossings in the projected banks, including their closing edges."""
from source.full import figure as f

def crossings(rim):
    edges=list(zip(rim,rim[1:]+rim[:1]))
    def side(a,b,c):
        return (b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
    return [(i,j) for i,(a,b) in enumerate(edges)
            for j,(c,d) in enumerate(edges[:i])
            if side(a,b,c)*side(a,b,d)<0 and side(c,d,a)*side(c,d,b)<0]

for light in f.stream_lights():
    assert not crossings(light["rim"]),light["name"]

def span(rim,y):
    return sorted(a+(c-a)*(y-b)/(d-b) for (a,b),(c,d) in zip(rim,rim[1:]+rim[:1])
                  if min(b,d)<=y<max(b,d))

lights={p["name"]:p for p in f.stream_lights()}
rose=lights["A-rose-stream"]["rim"]
for y in (675,700,745,820,860,900,945,990):
    print(y,[round(x) for x in span(rose,y)])
if "A-ice-crest" in lights:
    crest=lights["A-ice-crest"]["rim"]
    overlap=[]
    for y in range(f.HEIGHT):
        blue=span(crest,y)
        red=span(rose,y)
        if blue and red and blue[0]<red[-1] and blue[-1]>red[-1]:
            overlap.append(y)
    assert overlap
    print("Both overlap and an exposed cool edge",min(overlap),max(overlap),len(overlap))
