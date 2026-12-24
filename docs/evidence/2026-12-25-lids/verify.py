"""Confirm the pixels seen by readers and localize compiled changes."""
import sys,json
from pathlib import Path
from PIL import ImageChops
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-25-canthus'))
from panes import inspect_pairs
root=Path(sys.argv[1])
p=Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
variants=('swing','incline','settle','bothsoft','arch','tuckline','quietarch')
images,paths=inspect_pairs(root,p,variants)
for v in variants:
    report=json.loads((root/v/p/'build-report.json').read_text())
    assert not report['missing_objects'] and not report['undeclared_parts']
    print(v,report['faces'])
for a,b in (('swing','settle'),('incline','bothsoft'),('swing','incline')):
    delta=sorted(k for k in paths[a].keys()|paths[b].keys() if paths[a].get(k)!=paths[b].get(k))
    print(a,b,ImageChops.difference(images[a],images[b]).getbbox(),delta)
    if b!='incline':
        assert not any(k.startswith(('fill-A-pupil','fill-A-iris-deep','fill-A-glint','fill-A-brow','fill-A-mouth')) for k in delta)
for a,b in [('settle','arch'),('settle','tuckline'),('arch','quietarch'),('tuckline','quietarch')]:
    delta=sorted(k for k in paths[a].keys()|paths[b].keys() if paths[a].get(k)!=paths[b].get(k))
    print(a,b,ImageChops.difference(images[a],images[b]).getbbox(),delta)
    if a in ('arch','settle') and b!='arch':
        assert delta and all(k.startswith('A-lid-') for k in delta)
    else:
        assert set(delta)=={'fill-A-brow-left','fill-A-brow-right','fill-A-face'}
for a,b in (('swing','settle'),('incline','bothsoft'),('settle','arch'),('settle','tuckline'),('settle','quietarch')):
    for i in range(1,4):
        rel=f'check1/region-{i}.png'
        assert (root/a/rel).read_bytes()==(root/b/rel).read_bytes()
