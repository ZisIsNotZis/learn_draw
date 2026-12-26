"""Cancel internal edges of one nonzero fill after SVG coordinate formatting."""
from collections import Counter, defaultdict


def boundary(path):
    # Input is the renderer's M x,y L x,y ... Z dialect. Keep the actual
    # coordinate tokens, including every digit chosen by the exporter.
    balance = Counter()
    for ring in path.split("Z"):
        points = [t for t in ring.split() if "," in t]
        for a,b in zip(points,points[1:]+points[:1]):
            if a < b:
                balance[a,b] += 1
            elif a > b:
                balance[b,a] -= 1

    # At every vertex, indegree equals outdegree. Removing any closed walk
    # leaves another balanced graph, including when two islands touch.
    outgoing = defaultdict(list)
    for (a,b),count in balance.items():
        if count:
            start,end = (a,b) if count>0 else (b,a)
            outgoing[start].extend([end]*abs(count))
    result = []
    for start in outgoing:
        while outgoing[start]:
            points = [start]
            while True:
                end = outgoing[points[-1]].pop()
                if end == start:
                    break
                points.append(end)
            result.append("M "+" L ".join(points)+" Z")
    return " ".join(result)


def outline(path):
    """Split unmatched edges at clipping vertices before SVG rounding."""
    from math import floor, hypot
    raw = boundary(path)
    grid = defaultdict(list)
    xy = {}
    for key in raw.split():
        if "," in key and key not in xy:
            x,y = xy[key] = tuple(map(float,key.split(",")))
            grid[floor(x/16),floor(y/16)].append(key)

    def split(a,b):
        x,y = xy[a]
        u,v = xy[b]
        dx,dy = u-x,v-y
        length = hypot(dx,dy)
        # 12 significant digits in plane coordinates up to four integer digits.
        eps = 2e-8
        cuts = []
        for i in range(floor((min(x,u)-eps)/16),floor((max(x,u)+eps)/16)+1):
            for j in range(floor((min(y,v)-eps)/16),floor((max(y,v)+eps)/16)+1):
                for c in grid.get((i,j),()):
                    h,k = xy[c]
                    along = (h-x)*dx+(k-y)*dy
                    if eps*length < along < (length-eps)*length and abs((h-x)*dy-(k-y)*dx)<=eps*length:
                        cuts.append((along,c))
        return [a]+[c for _,c in sorted(cuts)]

    rings = []
    for ring in raw.split("Z"):
        pts = [q for q in ring.split() if "," in q]
        if pts:
            chain = [p for a,b in zip(pts,pts[1:]+pts[:1]) for p in split(a,b)]
            rings.append("M "+" L ".join(chain)+" Z")
    return boundary(" ".join(rings))
