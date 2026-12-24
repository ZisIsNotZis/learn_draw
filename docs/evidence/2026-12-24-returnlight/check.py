"""Check experimental isolation in the final SVG and in the paired review plates."""
from pathlib import Path
from xml.etree import ElementTree as ET
import sys
from PIL import Image

ref=Image.open('image.jpg').convert('RGB')
rose='A-rose-stream'
ink='A-skirt-hem-trim-0'
clip='A-skirt-hem-trim-support'
def plate(root,image,name,box,zoom):
    pair=Image.open(root/name).convert('RGB')
    w,h=(box[2]-box[0])*zoom,(box[3]-box[1])*zoom
    assert pair.size==(2*w+4,h+28)
    for x,source in ((0,ref),(w+4,image)):
        pane=source.crop(box).resize((w,h),Image.Resampling.NEAREST)
        assert pair.crop((x,28,x+w,28+h)).tobytes()==pane.tobytes(),root

def isolate(file,wide,bound,light):
    root=ET.parse(file).getroot()
    nodes={e.get('id'):e for e in root.iter() if e.get('id')}
    line=nodes[ink]
    assert line.get('stroke-width')==('19.00' if wide else '3.50')
    assert line.get('data-class')==('binding' if wide else 'trim')
    del line.attrib['stroke-width'],line.attrib['data-class']
    assert (clip in nodes)==bound
    if bound:
        group=nodes[clip+'-ink']
        assert group.get('clip-path')=='url(#'+clip+')' and list(group)==[line]
        assert {u.get('href') for u in nodes[clip]}=={'#'+k for k,e in nodes.items() if e.get('data-part')=='A-underskirt'}
        defs=next(e for e in root if nodes[clip] in list(e))
        root.remove(defs)
        root.insert(list(root).index(group),line)
        root.remove(group)
    assert (rose in nodes)==bool(light)
    shape=None
    if light:
        grad=nodes[rose+'-spectrum']
        shape=nodes[rose].attrib.pop('d')
        signature=(nodes[rose].attrib,grad.attrib,[e.attrib for e in grad])
        root.remove(next(e for e in root if grad in list(e)))
        root.remove(nodes[rose])
    normalized=[(e.tag,e.attrib,len(e)) for e in root.iter()]
    return normalized,shape,signature if light else None

cases=[(0,0,1),(0,0,0),(1,0,1),(1,1,1),(1,1,0),(0,0,2),(1,1,2)]
lights={}
for i,(file,case) in enumerate(zip(map(Path,sys.argv[1:]),cases,strict=True)):
    elements,shape,palette=isolate(file,*case)
    if i==0:
        base,original=elements,palette
    assert elements==base and (not shape or palette==original)
    assert lights.setdefault(case[2],shape)==shape
    root=file.parents[4]
    image=Image.open(root/'check1/draft-fullres.png').convert('RGB')
    plate(root,image,'body.png',(0,360,1024,1024),1)
    if i<5:
        plate(root,image,'border.png',(388,750,812,1002),2)
    print(root,case,'verified')
assert lights[2]!=lights[1]
