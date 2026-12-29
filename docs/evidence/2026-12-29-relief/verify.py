"""Verify every path, dye assignment and paint reference before reading."""
from xml.etree import ElementTree as ET
import sys
from collections import Counter
a,b=[ET.parse(path) for path in sys.argv[1:]]
def paths(tree):
    return [(el.get('id'),el.get('d')) for el in tree.iter() if el.get('d')]
assert paths(a)==paths(b)
colors=Counter()
old={el.get('id'):el for el in a.iter() if el.get('id')}
ids=[el.get('id') for el in b.iter() if el.get('id')]
assert len(ids)==len(set(ids))
for el in b.iter():
    fill=el.get('fill','')
    if fill.startswith('url(#'):
        assert fill[5:-1] in ids
    if el.get('id') in old:
        before=old[el.get('id')].get('fill')
        if before!=fill and el.get('data-part'):
            if before=="#346ca2": assert el.get("data-part")=="A-hair-bangs" and fill=="url(#wash-canopy)"
            colors[fill,before]+=1
print(len(paths(a)),colors)
assert {k for k,c in colors}=={'url(#wash-'+v+')' for v in ('lap','sternum','roll-near','roll-far','canopy')}
assert all(c in ('#3875aa','#346ca2','#cbdfd3','#e2ebe0') for _,c in colors)
