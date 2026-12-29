"""Unscaled windows from Roll 14 and the teacher, for readers only."""
from pathlib import Path
import hashlib
import sys
from PIL import Image

roll, out = map(Path, sys.argv[1:])
draft = roll / '14/draft-fullres.png'
assert hashlib.sha256(draft.read_bytes()).hexdigest() == '56b6aa9f9df2c373d3e936975122e3287d6e48047c8f627d402202b374fc5dcf'
out.mkdir()
for label, path in [('47', 'image.jpg'), ('32', draft)]:
    image = Image.open(path).convert('RGB')
    for key, box in [('a', (590,200,800,395)), ('b', (505,80,895,450)),
                     ('c', (405,0,1024,505))]:
        image.crop(box).save(out / (key+label+'.png'))
