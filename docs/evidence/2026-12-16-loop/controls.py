"""Verify line-only changes and both enlarged comparison panes."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

import cv2
import numpy as np

study = Path('.scratch/35-r1-articulated-study/evidence/A-full-figure-v2')
roots = [Path(folder) for folder in sys.argv[1:]]
assert len(roots)==4
ref = cv2.imread('image.jpg')
for folder in roots:
    pair = cv2.imread(str(folder/'pair.png'))[28:]
    draft = cv2.imread(str(folder/'check1/draft-fullres.png'))
    assert pair.shape == (672,1348,3)
    for image,pane in ((ref,pair[:,:672]),(draft,pair[:,-672:])):
        crop = image[420:644,580:804]
        assert np.array_equal(crop.repeat(3,0).repeat(3,1),pane)


def paths(root):
    result = {}
    for path in ET.parse(root/study/'artwork.svg').iter('{http://www.w3.org/2000/svg}path'):
        name = path.attrib['id']
        assert name not in result
        result[name] = path.attrib
    return result


base, cup, gather, rose = map(paths,roots)
assert all(gather[key]==value for key,value in cup.items())
extra = gather.keys()-cup.keys()
assert extra=={f'A-bow-gather-{wing}-{edge}-0'
               for wing in ('left','right') for edge in ('high','low')}
print(len(cup),'unchanged paths, four new creases, four verified pairs')
# The renderer uses a colour suffix for each face of two-sided cloth.
changed = 'fill-A-bow-ribbon-tone-a8405f'
replacement = changed.replace('a8405f','c44872')
assert gather.keys()-rose.keys()=={changed}
assert rose.keys()-gather.keys()=={replacement}
assert all(rose[key]==gather[key] for key in rose.keys() & gather.keys())
assert rose[replacement]==dict(gather[changed], id=replacement, fill='#c44872')
print('only reverse pigment and its id changed')
