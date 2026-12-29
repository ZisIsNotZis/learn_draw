"""Signed moments of depth-visible fill contours, including holes, before ink."""
import sys
from xml.etree import ElementTree as ET
for path in sys.argv[1:]:
    print(path)
    for el in ET.parse(path).iter():
        key=el.get('data-part','')
        if not key.startswith(('A-eye-','A-iris-','A-glint-','A-pupil-')): continue
        twice=mx=my=0
        for sub in el.get('d').split('Z'):
            ring=[tuple(map(float,p.split(','))) for p in sub.split() if ',' in p]
            for (x,y),(u,v) in zip(ring,ring[1:]+ring[:1]):
                cross=x*v-y*u
                twice+=cross
                mx+=(x+u)*cross
                my+=(y+v)*cross
        print(key,round(abs(twice)/2),round(mx/(3*twice),1),round(my/(3*twice),1))
