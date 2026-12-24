"""Check the loaded seat, wrist and carried head across the three poses."""
from importlib.util import module_from_spec, spec_from_file_location
import sys
from math import dist, degrees, atan2
from unittest.mock import patch

def load(i, path):
    spec = spec_from_file_location(f"source.full.variant{i}", path)
    mod = module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod

def build(f, turn):
    with patch.dict(f.LAYOUT, turn=turn):
        scene = f.build()
    return scene, {k: part.grid if hasattr(part, "grid")
                   else tuple(part.frame.support().local_to_world(q) for q in part.outline)
                   for k, part in scene["parts"].items()}


base,forward,back = [load(i,path) for i,path in enumerate(sys.argv[1:])]
def station(model):
    seat = model.belt(.5,.5)
    chest = model.chest()[0]
    return seat,chest,model.LAYOUT["skull"]

for f in (base,forward,back):
    s,c,h = station(f)
    assert s == station(base)[0]
    assert abs(dist(s,c)-dist(*station(base)[:2]))<1e-8
    print("chin and orbits",f.head_ring()[0],f.orbit(-1),f.orbit(1))
    print(h,c,s,round(degrees(atan2(c[0]-s[0],s[1]-c[1])),2))

def cuff(parts):
    a,b = parts["A-left-cuff"][:2]
    return (a[0]+b[0])/2

for turn in range(26,37):
    (_,a),(_,b),(_,c) = [build(f,turn) for f in (base,forward,back)]
    for f,parts in ((forward,b),(back,c)):
        for key in (*base.lower_parts(),"A-hand","A-waist-band"):
            assert parts[key]==a[key],(turn,key)
        assert parts["A-arm"][-1]==a["A-arm"][-1]
        dx,dy = [q-p for p,q in zip(base.LAYOUT["skull"],f.LAYOUT["skull"])]
        for key in ("A-face","A-neck","A-hair-bangs","A-hat-brim-under","A-right-cuff"):
            def vertices(rows):
                for row in rows:
                    if isinstance(row[0],tuple):
                        yield from row
                    else:
                        yield row
            error=max(dist((p[0]+dx,p[1]-dy),q[:2]) for p,q in
                      zip(vertices(a[key]),vertices(parts[key]),strict=True))
            assert error<1e-7,(turn,key,error)
    assert abs(cuff(a)-cuff(c))<1e-8
    print(turn,cuff(a),cuff(b),cuff(c))
