"""Native upper body comparison and visible eye colour areas from the actual SVG."""
from pathlib import Path
import sys
from PIL import Image
from xml.etree import ElementTree as ET
def area(path):
    # Nonzero fill with counterwound holes for interior pigment.
    total=0.
    for sub in path.split("Z"):
        ring=[tuple(map(float,p.split(","))) for p in sub.split() if "," in p]
        total+=sum(x*v-y*u for (x,y),(u,v) in zip(ring,ring[1:]+ring[:1]))
    return abs(total)/2

edge,out=map(Path,sys.argv[1:])
box=(405,0,1024,505)
Image.open('image.jpg').convert('RGB').crop(box).save(out/'67.png')
for key,root,svg in [('49',edge/'check',edge/'edge.svg'),('35',out/'35',out/'35.svg'),('82',out/'82',out/'82.svg')]:
    assert 'draft-fullres.png' in (root/'report.txt').read_text()
    Image.open(root/'draft-fullres.png').convert('RGB').crop(box).save(out/(key+'.png'))
    for side in ('left','right'):
        areas={}
        for node in ET.parse(svg).iter():
            for kind in ('eye','iris','iris-deep','pupil','glint'):
                if node.get('data-part')=='A-'+kind+'-'+side and node.get('id','').startswith('fill-'):
                    areas[kind]=area(node.get('d'))
        assert len(areas)==5
        print(key,side,round(sum(areas.values())),{k:round(v) for k,v in areas.items()})
