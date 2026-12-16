"""Integrate visible convex fill fragments inside the square artboard."""
from pathlib import Path
from sys import argv
from xml.etree import ElementTree


def clip(points, axis, limit, direction):
    out = []
    for a, b in zip(points[-1:]+points[:-1], points):
        before = direction*(a[axis]-limit) >= 0
        after = direction*(b[axis]-limit) >= 0
        if before != after:
            t = (limit-a[axis])/(b[axis]-a[axis])
            out.append(tuple(x + t*(y-x) for x,y in zip(a,b)))
        if after:
            out.append(b)
    return out


def area(path):
    total = 0.
    for ring in path.split("Z"):
        pts = [tuple(map(float, token.split(","))) for token in ring.split() if "," in token]
        for axis in (0,1):
            pts = clip(clip(pts, axis, 0, 1), axis, 1024, -1)
        total += abs(sum(x*v-y*u for (x,y),(u,v) in zip(pts, pts[1:]+pts[:1]))) / 2
    return total


def visible(svg):
    parts = {}
    for element in ElementTree.parse(svg).iter():
        name = element.get("data-part", "")
        if name.startswith(("A-skirt-", "A-fold-", "A-underskirt", "A-lining-")):
            parts[name] = parts.get(name, 0) + area(element.get("d"))
    return parts


if __name__ == "__main__":
    for file in argv[1:]:
        print(Path(file), {k: round(v) for k,v in visible(file).items()})
