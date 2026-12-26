"""Require a simple light rim and two genuine warm exits. No rendered image input."""
from source.full import figure, assemble_full
from scripts.articulated_construction import triangulate_polygon

scene = figure.build()
assert assemble_full.scene_faces(scene)
rose = next(light for light in scene['lights'] if light['name']=='A-rose-stream')
rim = rose['rim']
assert len(triangulate_polygon([figure.Point(*p) for p in rim])) == len(rim)-2
for y, count in ((944,2),(976,1),(1008,2)):
    crossings = sorted(x+(y-h)*(u-x)/(v-h)
                       for (x,h),(u,v) in zip(rim,rim[1:]+rim[:1])
                       if min(h,v)<=y<max(h,v))
    assert len(crossings)==2*count, (y,crossings)
    print(y,*(round(x,1) for x in crossings))
