"""Audit comparison panes and the iris and lid changes."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from PIL import Image, ImageChops
root = Path(sys.argv[1])
p = Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
ref = Image.open("image.jpg").convert("RGB")
images,paths={},{}
for v in ("shade","reach","bank","both"):
    x = root/v
    frame = Image.open(x/"check1/draft-fullres.png").convert("RGB")
    images[v] = frame
    for name,scale,box in [('u',1,(460,0,960,510)),('e',3,(590,210,810,332))]:
        pair = Image.open(root/(v+name+'.png')).convert("RGB")
        w,h = ref.crop(box).size
        w,h = w*scale,h*scale
        assert pair.size==(2*w+4,h+28)
        for offset,src in ((0,ref),(w+4,frame)):
            block = src.crop(box).resize((w,h),Image.Resampling.NEAREST)
            assert block.tobytes()==pair.crop((offset,28,offset+w,28+h)).tobytes(), (v,name,offset)
    paths[v] = {node.attrib["id"]:node.attrib for node in ET.parse(x/p/'artwork.svg').iter()
                if node.tag.endswith(('path','rect'))}
from hashlib import sha256
import json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-25-screens"))
from spans import slices
for v,row in paths.items():
    report=json.loads((root/v/p/'build-report.json').read_text())
    assert not report['missing_objects'] and not report['undeclared_parts']
    print(v,report['faces'],sha256((root/v/'check1/draft-fullres.png').read_bytes()).hexdigest())
    sclera=slices(ET.Element('path',row['fill-A-eye-right']),1)
    for y in (265,275,285,295):
        print(y,[(round(a,2),round(b,2)) for a,b in sclera[y] if b-a>.01])
    for side in ('left','right'):
        for part in ('pupil','glint'):
            key='fill-A-'+part+'-'+side
            assert row[key]==paths['shade'][key]
for a,b in (('shade','reach'),('bank','both'),('shade','bank'),('reach','both')):
    diff={k for k in paths[a].keys()|paths[b].keys() if paths[a].get(k)!=paths[b].get(k)}
    print(a,b,ImageChops.difference(images[a],images[b]).getbbox(),sorted(diff))
    if b=='bank' or a=='reach':
        def face(name):
            return slices(ET.Element("path",paths[name]["fill-A-face"]),.5)
        def area(s):
            return sum(y-x for row in s.values() for x,y in row)/2
        print("face area change",area(face(b))-area(face(a)))
        assert abs(area(face(b))-area(face(a))) < .001
        assert diff <= {'fill-A-face','fill-A-eye-right','fill-A-iris-deep-right','fill-A-iris-right'}
