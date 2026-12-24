"""Measure the foreground light omitted by the mesh-only region report."""
from source.full import figure as f
for band in f.stream_lights():
    rim=band['rim']
    for y in (928,960,992,1023):
        hits=sorted(a+(c-a)*(y-b)/(d-b) for (a,b),(c,d) in zip(rim,rim[1:]+rim[:1])
                    if min(b,d)<=y<max(b,d))
        print(band['name'],y,[round(x,1) for x in hits])
