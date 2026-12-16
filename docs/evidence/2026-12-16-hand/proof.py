"""Check wrist and knuckle topology including a displaced cuff."""
from source.full import figure as f
import dataclasses

scene = f.build()["parts"]
def check(parts):
    hand = parts["A-hand"].grid
    assert hand[0] == parts["A-arm"].grid[-1]
    assert parts["A-thumb"].grid[0] == (hand[0][0],hand[1][0])
    for i in range(4):
        assert parts[f"A-finger-{i+1}"].grid[0] == hand[-1][i:i+2]
    for name,part in parts.items():
        if name.startswith(("A-arm","A-far-arm","A-hand","A-finger","A-thumb")):
            for u,v in zip(part.grid,part.grid[1:]):
                for a,b,c,d in zip(u,u[1:],v,v[1:]):
                    for p,q,r in ((a,b,c),(c,b,d),(a,b,d),(a,d,c)):
                        assert (q[0]-p[0])*(r[1]-p[1]) < (q[1]-p[1])*(r[0]-p[0]), (name,p,q,r)
check(scene)
for side,arm in (("left","A-far-arm"),("right","A-arm")):
    cuff = scene["A-"+side+"-cuff"]
    moved = dataclasses.replace(cuff,outline=tuple(dataclasses.replace(v,u=v.u+6) for v in cuff.outline))
    changed,_ = f.arm_parts({**scene,"A-"+side+"-cuff":moved})
    check(changed)
    assert changed[arm].grid[0] != scene[arm].grid[0]
print("both cuffs, wrist, knuckles and digit orientation checked")
