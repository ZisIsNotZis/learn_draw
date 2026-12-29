"""Visible panel tips and the remaining exposed belt at native column centres."""
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections
for file in sys.argv[1:]:
    print(Path(file).name)
    cols=range(620,711,5)
    tips={x:[] for x in cols}
    belt={x:[] for x in cols}
    for e in ET.parse(file).iter():
        name=e.get('data-part','')
        if name not in ('A-blouse-fall-near','A-blouse-fall-far','A-waist-band'):continue
        rows=sections(e.get('d'))
        for x in cols:
            dest=belt if name=='A-waist-band' else tips
            dest[x].extend(y for y,r in rows.items() if any(a<=x+.5<b for a,b in r))
    for x in cols:
        print(x,max(tips[x],default=None),min(belt[x]),max(belt[x]))
