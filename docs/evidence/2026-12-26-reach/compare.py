"""Check every visible hand and forearm path against the matched vault control."""
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image, ImageChops
import sys

art = '.scratch/35-r1-articulated-study/evidence/A-full-figure-v2/artwork.svg'
base, candidate = map(Path,sys.argv[1:])
names = ('A-arm','A-hand','A-thumb','A-finger-','A-digit-web-')


def hand(root):
    return {node.get('id'):node.attrib for node in ET.parse(root/art).iter()
            if node.get('data-part','').startswith(names)
            or node.get('id','').startswith(names)}


a,b = map(hand,(base,candidate))
assert a and a==b, sorted(key for key in set(a)|set(b) if a.get(key)!=b.get(key))
before,after = (Image.open(path/'check1/draft-fullres.png').convert('RGB')
                for path in (base,candidate))
delta = ImageChops.difference(before,after)
assert not delta.crop((780,605,960,930)).getbbox()
print(len(a),'fixed arm and hand paths, native change bounds',delta.getbbox())
