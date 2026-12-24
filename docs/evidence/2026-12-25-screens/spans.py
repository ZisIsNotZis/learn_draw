"""Horizontal intersections of compiled fill and light paths."""
from collections import defaultdict

# Integrate horizontal span lengths at half-unit stations. Even-odd rings
# for the opaque fills, nonzero winding for the overlapping screen paths.
def slices(node,step):
    events=defaultdict(list)
    for ring in node.get("d").split("Z"):
        poly=[tuple(map(float,t.split(","))) for t in ring.split() if "," in t]
        for (x,y),(u,v) in zip(poly,poly[1:]+poly[:1]):
            for j in range(max(0,int(min(y,v)/step)),min(int(1024/step),int(max(y,v)/step)+1)):
                h=(j+.5)*step
                if min(y,v)<=h<max(y,v):
                    events[j].append((x+(u-x)*(h-y)/(v-y),1 if y<v else -1))
    spans=defaultdict(list)
    for j,row in events.items():
        winding=0
        last=0
        for x,sign in sorted(row):
            if (winding%2 if node.get("fill-rule")=="evenodd" else winding):
                if min(1024,x)>max(0,last):
                    spans[j].append((max(0,last),min(1024,x)))
            winding+=sign
            last=x
        assert winding==0
    return spans
