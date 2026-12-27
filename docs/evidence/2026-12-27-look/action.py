"""Prove independent lid and gaze actions on each projected eye before drawing."""
from itertools import product, combinations
from pathlib import Path
from unittest.mock import patch
import sys
import math

from source.full import figure as f
from scripts.articulated_construction import triangulate_polygon
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'2026-12-16-gaze'))
from containment import crosses, edges, inside


def snapshot(closure, gaze):
    with patch.dict(f.LAYOUT, lid_closure=closure, gaze_drop=gaze):
        eyes = f.eye_parts()
        eyes.pop('_lash_marks')
        return {k:v.outline for k,v in eyes.items()}


def delta(a,b):
    return {k for k in a if a[k] != b[k]}


def both(*layers):
    return {'A-'+k+'-'+side for k in layers for side in ('left','right')}


def inspect():
    parts = f.build()['parts']
    assert set(parts)==f.declared_parts()
    face = parts['A-face'].outline
    shade = parts['A-brow-shade'].outline
    assert all(p in face or inside(face,p) for p in shade)
    assert not any(crosses(e,g) for e in edges(shade) for g in edges(face))
    for name in ('A-brow-shade','A-hair-bangs'):
        assert not any(crosses(e,g) for e,g in combinations(edges(parts[name].outline),2)),name
    down = min(.22, f.LAYOUT["gaze_drop"])
    open_lid = f.LAYOUT["lid_closure"]-.12
    base, lower, turn, joint = (snapshot(a,b) for a,b in
                                product((open_lid,f.LAYOUT["lid_closure"]),(down,.30)))
    assert delta(base,turn)==delta(lower,joint)==both('lash','upper-lid')
    pigment = both('iris','iris-deep','pupil','glint')
    assert delta(base,lower)==delta(turn,joint)==pigment
    shifts = [(b.u-a.u,b.v-a.v) for k in pigment
              for a,b in zip(base[k],lower[k],strict=True)]
    assert shifts[0][1] < 0 and max(math.dist(shifts[0],s) for s in shifts)<1e-8
    for name in both('lash','upper-lid','brow'):
        for data in (base,turn):
            rim = data[name]
            assert all(inside(face,p) for p in rim),name
            assert not any(crosses(e,g) for e,g in combinations(edges(rim),2)),name
            triangulate_polygon(rim)
    for name in both('lash'):
        a,b = base[name],turn[name]
        assert a[0]==b[0] and a[24]==b[24] and a[12].v>b[12].v


for yaw,roll,nod in product((32,29,35),(-2,1,4),(9,6,12)):
    with patch.dict(f.LAYOUT, head_turn=yaw,eye_roll=roll,nod=nod):
        inspect()
        print(yaw,roll,nod,'independent',flush=True)
