"""Check authored eye outlines against their geometric parents before occlusion."""
from itertools import combinations
from source.full import figure as f


def inside(ring, point):
    x, y = point.u, point.v
    return sum((a.v <= y < b.v or b.v <= y < a.v)
               and a.u+(b.u-a.u)*(y-a.v)/(b.v-a.v) > x
               for a,b in zip(ring,ring[1:]+ring[:1])) % 2


def inspect(parts):
    failures = {}
    for side in ("left", "right"):
        for part, parent in (("eye", "face"), ("iris", "eye"), ("iris-deep", "iris"),
                             ("glint", "iris"), ("pupil", "iris")):
            key = "A-"+part+"-"+side
            owner = "A-"+parent+("-"+side if parent != "face" else "")
            outside = sum(not inside(parts[owner].outline, p) for p in parts[key].outline)
            if outside:
                failures[key] = outside
    return failures


def crosses(edge, other):
    def side(a, b, c):
        return (b.u-a.u)*(c.v-a.v) - (b.v-a.v)*(c.u-a.u)

    a, b = edge
    c, d = other
    return (side(a,b,c)*side(a,b,d) < -1e-9 and
            side(c,d,a)*side(c,d,b) < -1e-9)


def edges(ring):
    return list(zip(ring,ring[1:]+ring[:1]))


if __name__ == "__main__":
    parts = f.build()["parts"]
    errors = inspect(parts)
    print("outside parent:", errors)
    assert not errors
    hair = parts["A-hair-bangs"].outline
    for key, part in parts.items():
        if key.startswith(("A-face", "A-hair-bangs", "A-iris-", "A-eye-", "A-lash-")):
            assert not any(crosses(a,b) for a,b in combinations(edges(part.outline),2)), key
        if key.startswith(("A-eye-", "A-lash-")):
            assert not any(inside(hair, p) for p in part.outline), key
            assert not any(crosses(a,b) for a in edges(part.outline) for b in edges(hair)), key
