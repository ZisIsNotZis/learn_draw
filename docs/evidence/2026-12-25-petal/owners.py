"""Partition lower-left value observations by projected material and light footprint."""
from collections import Counter
from math import ceil
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'2026-12-25-screens'))
from spans import slices

svg, png = sys.argv[1:]
gray = Image.open(png).convert('L')
assert gray.size == (1024, 1024)
surface, light = {}, set()
for node in ET.parse(svg).getroot():
    part = node.get('data-part')
    screen = node.get('style') == 'mix-blend-mode:screen'
    if not (part or screen):
        continue
    for y, spans in slices(node, 1).items():
        if y < 784:
            continue
        for lo, hi in spans:
            for x in range(ceil(lo-.5), min(512, ceil(hi-.5))):
                if screen:
                    light.add((x,y))
                else:
                    surface[x,y] = part

for top in range(784,1024,80):
    for left in (0,256):
        counts = Counter()
        for y in range(top,top+80):
            for x in range(left,left+256):
                pos = x,y
                owner = surface.get(pos,'field')
                train = owner == 'A-skirt-teal'
                dark = gray.getpixel(pos) < 100
                counts[owner] += 1
                counts['dark'] += dark
                counts['dark off train'] += dark and not train
                counts['lit train'] += train and pos in light
                counts['light-valued train outside lights'] += train and not dark and pos not in light
                counts['dark train inside lights'] += train and dark and pos in light
        print(top,left,{k:round(v/204.8,2) for k,v in sorted(counts.items())})

# First long dark interval under the far knee, with the adjacent colours.
# Reject narrow ink and sample beyond JPEG and antialiasing fringes.
from itertools import groupby
for file in ('image.jpg',png):
    frame = Image.open(file).convert('RGB')
    luma = frame.convert('L')
    print(file)
    for y in range(810,1024,20):
        for cutoff in (100,130):
            runs = groupby(range(512), lambda x:luma.getpixel((x,y)) < cutoff)
            run = next((r for k,g in runs if k and len(r:=list(g))>=12), None)
            if not run:
                print(y,cutoff,'none')
                continue
            a,b = run[0],run[-1]
            print(y,cutoff,a,b,*['%02x%02x%02x'%frame.getpixel((x,y))
                                 for x in (max(0,a-6),min(511,b+6))])
