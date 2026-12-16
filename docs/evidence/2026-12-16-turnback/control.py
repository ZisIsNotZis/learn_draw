"""Isolate self-occlusion on a folded strip. This is not a second drawing."""
from collections import Counter
from source.full import figure as f
from source.lines import Occluders, visible_runs_of_mark, densify
from scripts.vector_visibility import visible_fragments
from proof import verify

def areas(fragments):
    sums=Counter()
    for ring,color,_ in fragments:
        sums[color]+=abs(sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(ring,ring[1:]+ring[:1])))/2
    return sums

flat=[]
for direction in (1,-1):
    band=f.turned_band(direction)
    parts=f.lower_parts()
    parts[band.name]=band
    verify(parts)
    faces=band.faces()
    flat.append([(tuple((x,y) for x,y,z in tri),color) for tri,color,_ in faces])
    raw=areas(faces)
    seen=areas(visible_fragments(faces))
    mark=band.grid[-1]
    runs=visible_runs_of_mark(mark,Occluders(faces))
    print(direction,dict(raw),dict(seen),"ink",runs,"samples",len(densify(mark)))
    assert abs(sum(seen.values())-raw[f.MINT])<1.
    # The tie band near the hinge is resolved by input order. Reverse
    # the faces to measure it separately from mismatched boundary samples.
    reordered=areas(visible_fragments(faces[::-1]))
    print("reverse draw order",dict(reordered))
    hinge=8
    matched=len(band.grid)==2*hinge-1
    if matched:
        for k in range(1,len(band.grid)-hinge):
            for up,down in zip(band.grid[hinge+k],band.grid[hinge-k]):
                assert up[:2]==down[:2] and direction*(up[2]-down[2])>0
    # Widen the separation in depth units only, shrinking the world-space
    # tie band without changing any projected vertex or occlusion order.
    expanded=[(tuple((x,y,z*1000) for x,y,z in tri),c,key) for tri,c,key in faces]
    resolved=areas(visible_fragments(expanded))
    print("1000x depth scale",dict(resolved))
    if direction==1:
        assert abs(reordered[f.PALE_BLUE]-raw[f.PALE_BLUE])<1e-5
        assert seen[f.PALE_BLUE]<resolved[f.PALE_BLUE]<=raw[f.PALE_BLUE]+1e-5
    elif matched:
        assert seen[f.PALE_BLUE]<1e-5 and resolved[f.PALE_BLUE]<1e-5
    else:
        assert 0<seen[f.PALE_BLUE]<reordered[f.PALE_BLUE]

    if direction==1:
        assert runs==((0,len(densify(mark))-1),)
    else:
        assert not runs
assert flat[0]==flat[1]
