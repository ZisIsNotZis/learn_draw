"""Compare the uninked support silhouettes in the same frame."""
from source.full import figure as f

def cuts(points,value,axis):
    for a,b in zip(points,points[1:]):
        if min(a[axis],b[axis])<=value<max(a[axis],b[axis]):
            t=(value-a[axis])/(b[axis]-a[axis])
            yield round(a[1-axis]+t*(b[1-axis]-a[1-axis]),1)

def screen(points):
    return [(x,f.HEIGHT-y) for x,y,z in points]

scene=f.build()
parts=scene['parts']
rim=screen(parts['A-hat-brim-under'].grid[-1])
for y in range(100,361,40):
    print('rim y',y,sorted(cuts(rim,y,1)))
for x in (950,990,1023):
    print('rim x',x,sorted(cuts(rim,x,0)))
fold=parts['A-fold-cream'].grid
for y in (780,800,820,840,860,880):
    print('fold y',y,*(list(cuts(screen(row[j] for row in fold),y,1)) for j in (0,-1)))
for name,ring,fill in f.field():
    bank=[(p.u,f.HEIGHT-p.v) for p in ring+ring[:1]]
    print(name,*(sorted(cuts(bank,x,0)) for x in (0,20,60)))
