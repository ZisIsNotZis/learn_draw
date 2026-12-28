"""Measure the loaded crest, attachments and exposure of the shaded leaves."""
from source.full import figure as f
from unittest.mock import patch
for v in (.09,.47,.77):
    with patch.object(f,'thigh',lambda u,v:0.):
        plain=[f.lap_point(t/8,v) for t in range(17)]
    bent=[f.lap_point(t/8,v) for t in range(17)]
    assert plain[0]==bent[0] and plain[8:]==bent[8:]
    print(v,'midpoint lift and depth',*(round(b-a,5) for a,b in zip(plain[4],bent[4])))
    assert bent[4][2]>plain[4][2]
for name in ('A-skirt-front','A-fold-cream'):
    sheet=f.lower_parts()[name]
    area=0
    for (a,b,c),dye,key in sheet.faces():
        if dye==f.PALE_BLUE:
            area+=abs((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))/2
    print(name,'cool projected area before occlusion',round(area))
