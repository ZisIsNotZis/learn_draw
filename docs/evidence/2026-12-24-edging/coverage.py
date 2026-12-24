"""Vertical sections of visible blue cloth covered by the round navy pen alone."""
import math
import sys
from xml.etree import ElementTree as ET


def points(path):
    result = []
    for token in path.split():
        if token not in ('M','L','Z'):
            x,y = token.split(',')
            result.append((float(x),float(y)))
    return result


def events(vertices,x):
    for (a,b),(c,d) in zip(vertices,vertices[1:]+vertices[:1]):
        if min(a,c)<=x<max(a,c):
            yield b+(d-b)*(x-a)/(c-a),1 if a<c else -1


def cloth(rings,x):
    winding = 0
    for y,sign in sorted(item for ring in rings for item in events(ring,x)):
        if not winding:
            start = y
        winding += sign
        if not winding and y>start:
            yield start,y
    assert not winding


def pen(line,r,x):
    # A capsule is a strip with disks at both ends.
    for a,b in line:
        if abs(x-a)<r:
            h = math.sqrt(r*r-(x-a)**2)
            yield b-h,b+h
    for (a,b),(c,d) in zip(line,line[1:]):
        if x<min(a,c)-r or x>max(a,c)+r:
            continue
        length = math.hypot(c-a,d-b)
        if length:
            u,v = r*(b-d)/length,r*(c-a)/length
            bounds = [y for y,_ in events([(a+u,b+v),(c+u,d+v),(c-u,d-v),(a-u,b-v)],x)]
            if bounds:
                yield min(bounds),max(bounds)


def union(intervals):
    right = -math.inf
    total = 0
    for a,b in sorted(intervals):
        total += max(0,b-max(a,right))
        right = max(right,b)
    return total


def section(rings,line,r,x):
    runs = list(cloth(rings,x))
    ink = list(pen(line,r,x))
    hidden = union((max(a,c),min(b,d)) for a,b in runs for c,d in ink if a<d and b>c)
    return union(runs),hidden


if __name__=='__main__':
    assert union(pen([(0,0),(6,0)],2,3))==4
    assert union(pen([(0,0),(0,6)],2,0))==10
    assert union(cloth([[(0,0),(6,0),(6,6),(0,6)],[(1,1),(1,5),(5,5),(5,1)]],3))==2
    for file in sys.argv[1:]:
        root = ET.parse(file)
        assert not any('transform' in e.attrib for e in root.iter())
        tree = {e.get('id'):e for e in root.iter()}
        cloth_path = tree['fill-A-underskirt-tone-a8c4d4']
        assert cloth_path.get('fill-rule')=='nonzero'
        rings = [points(ring) for ring in cloth_path.get('d').split('Z') if ring.strip()]
        stroke = tree['A-skirt-hem-trim-0']
        assert stroke.get('stroke-linecap')==stroke.get('stroke-linejoin')=='round'
        line = points(stroke.get('d'))
        radius = float(stroke.get('stroke-width'))/2
        print(file, 'width',2*radius)
        for x in (320,345,400,450,480,500):
            visible,hidden = section(rings,line,radius,x)
            print(x,*(round(v,2) for v in (visible,hidden,visible-hidden)))
        left = math.floor(min(x for ring in rings for x,y in ring))
        right = math.ceil(max(x for ring in rings for x,y in ring))
        for steps in (1,4):
            areas = [sum(column)/steps for column in zip(*(
                section(rings,line,radius,(i+.5)/steps)
                for i in range(left*steps,right*steps)))]
            print('spacing',1/steps,'area and ink',*(round(v,2) for v in areas))
        # A nearly vertical edge appears wide on a vertical section.
        for x in (400,480,500):
            slopes = [math.degrees(math.atan2(abs(d-b),abs(c-a)))
                      for (a,b),(c,d) in zip(line,line[1:]) if min(a,c)<=x<max(a,c)]
            print('edge angles to horizontal',x,[round(s,1) for s in slopes])
