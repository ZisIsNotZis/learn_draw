"""Sample horizontal sections of opaque fills and foreground light independently."""
from xml.etree import ElementTree as ET
import sys

def sections(path):
    # Collect even/odd spans within each simple polygon, then merge at shared seams.
    rows = {}
    for sub in path.split('Z'):
        ring = [tuple(map(float,p.split(','))) for p in sub.split() if ',' in p]
        if not ring:
            continue
        hits = {}
        for (x,y),(u,v) in zip(ring,ring[1:]+ring[:1]):
            for i in range(int(min(y,v)),int(max(y,v))+1):
                if min(y,v)<=i+.5<max(y,v):
                    hits.setdefault(i,[]).append(x+(i+.5-y)*(u-x)/(v-y))
        for row,xs in hits.items():
            xs.sort()
            assert len(xs)%2==0
            rows.setdefault(row,[]).extend(zip(xs[::2],xs[1::2]))
    return rows

def union(intervals):
    merged = []
    for a,b in sorted(intervals):
        if not merged or a>merged[-1][1]+.0001:
            merged.append([a,b])
        else:
            merged[-1][1] = max(b,merged[-1][1])
    return merged

def inspect(file):
    chain,light = {},{}
    for node in ET.parse(file).iter():
        if node.get("data-part") in ("A-left-sleeve","A-left-cuff","A-far-arm"):
            target = chain
        elif "mix-blend-mode:screen" in node.get("style",""):
            target = light
        else:
            continue
        for y,runs in sections(node.attrib["d"]).items():
            target.setdefault(y,[]).extend(runs)
    widths = {}
    screened = 0
    for y,runs in chain.items():
        spans = union(runs)
        widths[y] = sum(b-a for a,b in spans)
        screened += sum(max(0,min(b,d)-max(a,c)) for a,b in spans for c,d in union(light.get(y,[])))
    print(file, "visible",round(sum(widths.values())), "under light",round(screened))
    print("580–640 every five",*[round(widths.get(y,0),1) for y in range(580,641,5)])
    print("empty rows", [y for y in range(min(chain),max(chain)) if not widths.get(y)])
    return widths

if __name__=="__main__":
    full,plain,light,tie = map(inspect,sys.argv[1:])
    assert full==tie and plain==light
