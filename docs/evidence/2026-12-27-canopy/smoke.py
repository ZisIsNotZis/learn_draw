"""Check simple banks and consistent winding over the loaded knee."""
from source.full import figure as f
from scripts.articulated_construction import triangulate_polygon
from source.parts.frames import face_normal_z
from collections import Counter
for key,rim,_ in f.field():
    assert len(triangulate_polygon(rim))==len(rim)-2,key
for key,part in f.lower_parts().items():
    winding=Counter(face_normal_z(*t)>0 for t,_,_ in part.faces())
    if key in ('A-fold-cream','A-far-reverse','A-inner-return'):
        assert not winding[False],key
    print(key,winding)
