"""Compare exported eye and jaw context, including depth-clipped skin in the part."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-current"))
from profile import nodes,spans


def trace(scene, x, limit):
    return [(a,b,name.removeprefix("fill-A-")) for a,b,name in spans(scene,x)
            if a<limit and b-a>.1]


def fixed(scene):
    keep = ("fill-A-eye-","fill-A-upper-lid-","fill-A-iris-","fill-A-glint-",
            "fill-A-pupil-","fill-A-lash-","fill-A-neck","fill-A-hat-binding",
            "fill-A-hat-crown","A-lid-","A-lash-root-","A-nose","fill-A-mouth")
    return {q.get("id"): q.attrib for q in scene if q.get("id","").startswith(keep)}


base = fixed(nodes(sys.argv[1]))
assert len(base)>=18
for i,filename in enumerate(sys.argv[1:]):
    scene = nodes(filename)
    actual = fixed(scene)
    print(filename, len(actual), "paths")
    print("changed", [k for k in base.keys()|actual.keys() if base.get(k)!=actual.get(k)])
    for x,limit in ((630,240),(800,280),(840,290)):
        strip = trace(scene,x,limit)
        print(x,[(round(a,1),round(b,1),name) for a,b,name in strip if b>105])
        if x==630:
            expected = "face" if i else "hair-back"
            assert any(name==expected and a<175 and b>215 for a,b,name in strip)
        if x==800 and i==4:
            assert any(name=="hair-bangs" and a<215 and b>245 for a,b,name in strip)
    assert actual==base
