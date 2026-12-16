"""Read the visible sky intervals and test isolation of the figure."""
from xml.etree import ElementTree as ET
import sys
from collections import defaultdict


def nodes(file):
    return [e for e in ET.parse(file).iter() if e.tag.endswith(("path","rect"))]


def spans(paths,x):
    events=defaultdict(list)
    for i,e in enumerate(paths):
        if not e.get("fill") or e.get("fill")=="none" or e.get("stroke"):
            continue
        for ring in e.get("d","").split("Z"):
            p=[tuple(map(float,s.split(","))) for s in ring.split() if "," in s]
            for (a,b),(c,d) in zip(p,p[1:]+p[:1]):
                if min(a,c)<=x<max(a,c):
                    events[b+(d-b)*(x-a)/(c-a)].append((i,1 if c>a else -1))
    active=defaultdict(int)
    levels=sorted(set(events)|{0,1024})
    for a,b in zip(levels,levels[1:]):
        for i,sign in events[a]:
            active[i]+=sign
        if a>=0 and b<=1024:
            index=max((k for k,v in active.items() if v),default=0)
            yield a,b,paths[index].get("id")


def layout(paths):
    for x in (125,305,455,945,1010):
        layers=[]
        for a,b,name in spans(paths,x):
            if b-a<.05:
                continue
            if layers and layers[-1][-1]==name and abs(a-layers[-1][1])<.05:
                layers[-1]=(layers[-1][0],b,name)
            else:
                layers.append((a,b,name))
        print(x,[(round(a),round(b),name) for a,b,name in layers
                 if name.startswith("A-") or "streamer" in name])


def subject(paths):
    return [p.attrib for p in paths if not p.get("id").startswith("A-field-")]


if __name__=="__main__":
    base,flat=map(nodes,sys.argv[1:3])
    assert subject(base)==subject(flat)
    layout(base)
    layout(flat)
    if len(sys.argv)>3:
        lit=nodes(sys.argv[3])
        changed={}
        for old,new in zip(flat,lit,strict=True):
            a,b=old.attrib.copy(),new.attrib.copy()
            if a.get("fill")!=b.get("fill"):
                changed[old.get("id")]=b.pop("fill")
                a.pop("fill")
            assert a==b
        print(changed)
        assert changed=={"A-local-composition-field":"url(#wash-sky)",
            "A-field-swell":"url(#wash-swell)",
            **{"fill-A-hair-"+k:"url(#wash-strand)" for k in ("streamer","wisp","loop")}}
