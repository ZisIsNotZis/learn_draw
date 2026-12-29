"""Measure visible painted opening before ink from the compiled nonzero fill."""
from xml.etree import ElementTree as ET
import sys
import numpy as np
for path in sys.argv[1:]:
    print(path)
    for side in ('left','right'):
        areas={}
        for el in ET.parse(path).iter():
            part=el.get('data-part','')
            if part not in {'A-'+k+'-'+side for k in ('eye','iris','iris-deep','glint','pupil')}: continue
            total=0.
            for sub in el.get('d').split('Z'):
                pts=[tuple(map(float,p.split(','))) for p in sub.split() if ',' in p]
                if not pts:continue
                x,y=np.array(pts).T
                total+=(x@np.roll(y,-1)-y@np.roll(x,-1))/2
            areas[part]=areas.get(part,0)+abs(total)
        assert len(areas)==5
        print(side,round(sum(areas.values())),round(areas['A-eye-'+side]))
