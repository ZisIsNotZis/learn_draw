"""Horizontal sections through the depth-clipped fill polygons of a figure SVG."""
import re
import sys
from xml.etree import ElementTree


def section(polygons, y):
    spans = []
    for ring in polygons:
        cuts = sorted(x + (y-v)*(u-x)/(w-v)
                      for (x,v),(u,w) in zip(ring, ring[1:]+ring[:1])
                      if (v <= y < w) or (w <= y < v))
        assert len(cuts) % 2 == 0
        spans.extend(zip(cuts[::2], cuts[1::2]))
    merged = []
    for a,b in sorted(spans):
        if merged and a <= merged[-1][1] + .001:
            merged[-1][1] = max(b, merged[-1][1])
        else:
            merged.append([a,b])
    return [(round(a),round(b)) for a,b in merged if b-a >= 1]


def report(svg):
    for path in ElementTree.parse(svg).iter():
        name = path.get('data-part','')
        if not name.startswith(('A-leg-', 'A-seat-', 'A-fold-shadow','A-skirt-')):
            continue
        data = path.get('d')
        assert not re.search('[A-KN-Y]',data)
        rings = [[tuple(map(float,p.split(','))) for p in ring.split() if ',' in p]
                 for ring in data.split('Z')]
        print(name, ' '.join(f'{y}:{spans}' for y in range(740,1024,20)
                             if (spans := section(rings,y))))


if __name__ == '__main__':
    report(sys.argv[1])
