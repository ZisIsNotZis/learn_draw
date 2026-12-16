"""Reject proper crossings in the generated skirt and stocking outlines."""
from itertools import combinations
from source.full import figure


def orientation(a, b, c):
    return (b.u-a.u)*(c.v-a.v) - (c.u-a.u)*(b.v-a.v)


def crosses(a, b, c, d):
    return (orientation(a,b,c)*orientation(a,b,d) < -1e-9 and
            orientation(c,d,a)*orientation(c,d,b) < -1e-9)


for name, part in figure.lower_parts().items():
    ring = part.outline
    segments = list(zip(ring, ring[1:] + ring[:1]))
    hits = [(i,j) for (i,(a,b)),(j,(c,d)) in combinations(enumerate(segments),2)
            if crosses(a,b,c,d)]
    print(name, hits)
    if hits:
        raise SystemExit("outline crosses itself")
