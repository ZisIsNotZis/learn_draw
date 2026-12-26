"""Trace the visible eye at the pupil and the transverse pigment balance."""
from source.full import figure as f, assemble_full
from scripts.vector_visibility import visible_fragments, bbox, overlaps
from collections import defaultdict

scene = f.build()
faces = assemble_full.scene_faces(scene)
for side in ('left','right'):
    def part(name):
        return 'A-'+name+'-'+side
    aperture = scene['parts'][part('eye')].outline
    pupil = scene['parts'][part('pupil')].outline
    axis = (min(p.u for p in pupil)+max(p.u for p in pupil))/2
    box = bbox([(p.u,p.v,.36) for p in aperture])
    layers = [face for face in faces if overlaps(box,bbox(face[0])) and
              max(p[2] for p in face[0])>=.36-1e-6]
    area = defaultdict(float)
    moment = defaultdict(float)
    spans = defaultdict(list)
    for poly,_,key in visible_fragments(layers):
        for a,b in zip(poly,poly[1:]+poly[:1]):
            if min(a[0],b[0])<=axis<max(a[0],b[0]):
                height = a[1]+(axis-a[0])*(b[1]-a[1])/(b[0]-a[0])
                spans[key].append(f.HEIGHT-height)
            cross = a[0]*b[1]-b[0]*a[1]
            area[key] += cross/2
            moment[key] += cross*(a[0]+b[0])/6
    pigment = [part(k) for k in ('iris','iris-deep','pupil','glint')]
    assert all(area[k]*area[pigment[0]]>0 for k in pigment)
    mass = sum(area[k] for k in pigment)
    print(side, 'pigment centre relative to pupil', round(sum(moment[k] for k in pigment)/mass-axis,2))
    for name in ('lash','pupil','glint','iris','iris-deep','eye'):
        ys = spans[part(name)]
        print(name,round(abs(area[part(name)]),1), (round(min(ys),1),round(max(ys),1)) if ys else '-')
