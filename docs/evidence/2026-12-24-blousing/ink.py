"""With identical geometry only the ink role and weight may change."""
import sys
from xml.etree import ElementTree as ET

wide,thin=(ET.parse(p).getroot() for p in sys.argv[1:])
changed=[]
for a,b in zip(wide.iter(),thin.iter(),strict=True):
    if a.attrib!=b.attrib:
        changed.append(a.attrib['id'])
        assert a.attrib['data-class']=='hem' and a.attrib['stroke-width']=='9.50'
        assert b.attrib['data-class']=='contact' and b.attrib['stroke-width']=='1.35'
        a.attrib.update({'data-class':'contact','stroke-width':'1.35'})
assert set(changed)=={'A-blouse-fall-'+side+'-rim-0' for side in ('far','near')}
assert ET.tostring(wide)==ET.tostring(thin)
print(changed)
