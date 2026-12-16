"""Separate iris coverage by skin and lashes from the position of the pupil."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys
from unittest.mock import patch
from scripts.vector_visibility import visible_fragments
from source.full import assemble_full
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-16-gaze"))
from containment import f, crosses, edges, inspect


def areas(group):
    result = Counter()
    for ring, _, name in visible_fragments(group):
        result[name] += abs(sum(a[0]*b[1]-b[0]*a[1]
                                for a,b in zip(ring, ring[1:]+ring[:1])))/2
    return result


def probe(yaw, roll):
    parts = f.eye_parts()
    parts.pop("_lash_marks")
    faces = assemble_full.scene_faces({"parts": parts})
    parts["A-face"] = f.build()["parts"]["A-face"]
    assert not inspect(parts)
    for side in ("left", "right"):
        def key(name):
            return "A-"+name+"-"+side
        for name in ("lash","upper-lid"):
            if key(name) in parts:
                ring = parts[key(name)].outline
                assert not any(crosses(a,b) for a,b in combinations(edges(ring),2))
        iris = key("iris")
        stack = [face for face in faces if face[2] in
                 (iris, key("upper-lid"), key("lash"))]
        bare = areas([face for face in stack if face[2]==iris])[iris]
        lost = bare - areas(stack)[iris]
        if key("upper-lid") in parts:
            assert 0 < lost < bare
        visible = areas([face for face in faces if face[2].endswith("-"+side)])
        for name in ("pupil","glint","eye","iris","iris-deep","lash"):
            assert visible[key(name)] > 0, (yaw,roll,side,name)
        def centre(name):
            loop = parts[key(name)].outline
            return sum(p.u for p in loop)/len(loop)
        print(yaw,roll,side,*(round(v,2) for v in
            (centre("pupil")-centre("iris"),bare,lost,visible[key("pupil")],visible[key("glint")])))


for yaw in (32,29,35):
    for roll in (1,-2,4):
        with patch.dict(f.LAYOUT, head_turn=yaw, eye_roll=roll):
            probe(yaw,roll)
