"""Verify the native head and enlarged eye comparisons against both originals."""
import xml.etree.ElementTree as ET
from PIL import Image

def inspect_pairs(root,p,variants):
    ref = Image.open("image.jpg").convert("RGB")
    images,paths={},{}
    for v in variants:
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
    return images,paths
