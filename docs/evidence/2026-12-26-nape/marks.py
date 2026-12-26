"""Measure the authored landmark centres in image coordinates, before visibility."""
from source.full import figure as f

def midpoint(points):
    return tuple(round((min(axis)+max(axis))/2,2) for axis in zip(*points))

for name in ('A-pupil-left','A-pupil-right','A-mouth'):
    part=f.eye_parts()[name]
    print(name,midpoint((p.u,f.HEIGHT-p.v) for p in part.outline))
print('nose',midpoint((x,f.HEIGHT-y) for x,y,z in f.nose_mark()[3]))
print('chin',f.head_ring()[0])
