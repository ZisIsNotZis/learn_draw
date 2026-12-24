"""Prove both colour swaps preserve every other byte of the compiled drawing."""
from pathlib import Path
from hashlib import sha256
import sys,json
import xml.etree.ElementTree as ET
from PIL import Image,ImageChops
root=Path(sys.argv[1])
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-25-canthus"))
from panes import inspect_pairs
p=Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
inspect_pairs(root,p,("shade","reach","azure","azurewide"))
for a,b in [('shade','azure'),('reach','azurewide')]:
    before,after=[(root/v/p/'artwork.svg').read_bytes() for v in (a,b)]
    assert before.count(b'#27606b')==2
    assert before.replace(b'#27606b',b'#416cb0')==after
    assert {node.get('data-part') for node in ET.fromstring(before).iter()
            if node.get('fill')=='#27606b'}=={'A-iris-left','A-iris-right'}
    files=[root/v/'check1/draft-fullres.png' for v in (a,b)]
    diff=ImageChops.difference(*(Image.open(f).convert('RGB') for f in files))
    print(a,b,diff.getbbox())
    for v,f in zip((a,b),files):
        report=json.loads((root/v/p/'build-report.json').read_text())
        assert not report['missing_objects'] and not report['undeclared_parts']
        print(v,report['faces'],sha256(f.read_bytes()).hexdigest())
    for n in range(1,4):
        rel=f'check1/region-{n}.png'
        assert (root/a/rel).read_bytes()==(root/b/rel).read_bytes()
