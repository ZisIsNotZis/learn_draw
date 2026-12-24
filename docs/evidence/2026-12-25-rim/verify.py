"""Separate aperture changes from limbal ink and verify all review plates."""
from pathlib import Path
import sys,json
import xml.etree.ElementTree as ET
from PIL import ImageChops
here=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(here/'2026-12-25-canthus'))
sys.path.insert(0,str(here/'2026-12-25-screens'))
from panes import inspect_pairs
from spans import slices
p=Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
root=Path(sys.argv[1])
variants=('arch','pointed','bowed','wrap','limbus','wrapink','fore')
frames,paths=inspect_pairs(root,p,variants)
for v in variants:
    report=json.loads((root/v/p/'build-report.json').read_text())
    assert not report['missing_objects'] and not report['undeclared_parts']
    print(v,report['faces'])
    for n in (1,2,3):
        rel=f'check1/region-{n}.png'
        assert (root/v/rel).read_bytes()==(root/'arch'/rel).read_bytes()
    for side in ('left','right'):
        node=ET.Element('path',paths[v]['fill-A-eye-'+side])
        spans=slices(node,1)
        for y in (265,275,285,295):
            print(side,y,[(round(a,2),round(b,2)) for a,b in spans[y] if b-a>.01])
    if v=='fore': continue
    for layer in ('glint','pupil','lash','upper-lid','brow'):
        for side in ('left','right'):
            key='fill-A-'+layer+'-'+side
            assert paths[v][key]==paths['arch'][key],(v,key)
for a,b in (('arch','limbus'),('wrap','wrapink'),('arch','pointed'),('arch','bowed'),('arch','wrap')):
    changed=sorted(k for k in paths[a].keys()|paths[b].keys() if paths[a].get(k)!=paths[b].get(k))
    print(a,b,ImageChops.difference(frames[a],frames[b]).getbbox(),changed)
    if b in ('limbus','wrapink'):
        assert changed and all(k.startswith('A-limbus-') for k in changed)
        svg=ET.parse(root/b/p/'artwork.svg')
        for side in ('left','right'):
            key='A-limbus-'+side
            support=svg.find(f".//*[@id='{key}-support']")
            assert support[0].get('href')=='#fill-A-iris-'+side
            ink=svg.find(f".//*[@id='{key}-support-ink']")
            assert ink.get('clip-path')==f'url(#{key}-support)'
            assert len(ink)>0 and all(n.get('id').startswith(key) for n in ink)
a,b='wrapink','fore'
changed=sorted(k for k in paths[a].keys()|paths[b].keys() if paths[a].get(k)!=paths[b].get(k))
print(a,b,ImageChops.difference(frames[a],frames[b]).getbbox(),changed)
for side in ('left','right'):
    for layer in ('glint','pupil'):
        key='fill-A-'+layer+'-'+side
        assert paths[a][key]==paths[b][key]
