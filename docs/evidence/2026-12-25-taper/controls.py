"""Do the depth, width and fall controls vary only the intended parts?"""
import sys
from pathlib import Path

root=Path(sys.argv[1])
def read(v,kind):
    return (root/f'{v}.{kind}').read_text().splitlines()

for v in ('stitch','fine','droop','sliver','back','hidden'):
    rows=read(v,'rows')
    guide=read(v,'route')
    assert guide[1:5]==read('stitch','route')[1:5]
    assert all('Counter({-1: 48})' in row for row in rows[2:5])
    anchor='back' if v in ('back','hidden') else 'stitch'
    assert rows[0]==read(anchor,'rows')[0]
    areas=[row for row in read(v,'areas') if row[0].isdigit()]
    assert len(areas)==11
    for turn,line in enumerate(areas,26):
        yaw,runs,sleeve,cuff,arm,hand,gap=map(float,line.split())
        assert yaw==turn and runs==1 and arm==hand==0 and gap>0
        if anchor=='back':
            assert sleeve==cuff==0
        else:
            assert sleeve>0 and cuff>0
    print(v,areas[5],min(float(row.split()[-1]) for row in areas))
for left,right in [('stitch','back'),('droop','hidden')]:
    assert read(left,'route')[0]==read(right,'route')[0]

for v in ('stitch','fine','droop','sliver'):
    guide=read(v,'guide')
    assert len(guide)==11
    distances=[float(row.split()[-1]) for row in guide]
    print(v,min(distances),max(distances))
