"""Check colour-only hand variants, including the live wrist and finger seam."""
import sys
from pathlib import Path
from unittest.mock import patch
import xml.etree.ElementTree as ET
from PIL import Image, ImageChops
from source.full import figure as f

root, plates = map(Path,sys.argv[1:])
teacher = Image.open('image.jpg').convert('RGB')
hand = {'A-hand','A-thumb',*(f'A-finger-{i}' for i in range(1,5))}
for key,i in [('inlet',1134),('seaglass',1137),('blush',1138)]:
    svg = root/key/'.scratch/35-r1-articulated-study/evidence/A-full-figure-v2/artwork.svg'
    paths = {}
    fills = {}
    for node in ET.parse(svg).iter():
        if not node.tag.endswith('path'):
            continue
        part = node.get('data-part')
        name = node.get('id')
        if part in hand or (part == 'A-arm' and node.get('fill')!='#d6aec2'):
            fills[part] = node.attrib.pop('fill')
            name = node.attrib.pop('id').split('-tone-')[0]
        assert name not in paths
        paths[name] = node.attrib
    assert set(fills)==hand|{'A-arm'}
    assert fills.pop('A-arm') == ('#f2e3d3' if key=='inlet' else '#d9dfcd')
    assert set(fills.values()) == {dict(inlet='#f2e3d3',seaglass='#d9dfcd',blush='url(#wash-palm)')[key]}
    draft = Image.open(root/key/'check1/draft-fullres.png').convert('RGB')
    if key=='inlet':
        control, base = paths,draft
    assert paths==control
    pair = Image.open(plates/f'p{i}/07.png').convert('RGB')
    assert pair.size==(948,808)
    for x,src in [(0,teacher),(476,draft)]:
        block = src.crop((730,610,966,1000)).resize((472,780),Image.Resampling.NEAREST)
        assert block.tobytes()==pair.crop((x,28,x+472,808)).tobytes()
    print(key,ImageChops.difference(base,draft).getbbox())
    if key=='seaglass':
        cool = draft
print('hand only',ImageChops.difference(cool,draft).getbbox())

far,knee,(x,y) = f.LAYOUT['lap_supports']
for turn in (26,31,36):
    for dy in (-8,0,8):
        with patch.dict(f.LAYOUT,turn=turn,lap_supports=(far,knee,(x,y+dy))):
            scene = f.build()
            parts = scene['parts']
            palm = parts['A-hand'].grid
            assert palm[0]==parts['A-arm'].grid[-1]
            for i in range(4):
                assert tuple(palm[-1][i:i+2])==parts[f'A-finger-{i+1}'].grid[0]
            name,_,owners,(_,start),(_,end),stops = scene['washes'][-1]
            assert name=='palm' and set(owners)==hand
            assert max(f.HEIGHT-p[1] for p in palm[0])==start<end
            assert 0<stops[1][0]<1 and stops[0][1]==parts['A-arm'].front_fill
            print(turn,dy,round(start,1),round(end,1))
