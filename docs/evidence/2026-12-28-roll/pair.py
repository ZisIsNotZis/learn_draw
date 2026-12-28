"""Lossless native views, same file type and no source labels."""
from PIL import Image
import sys
from pathlib import Path
out=Path(sys.argv[1])
assert 'draft-fullres.png' in (out/'14/report.txt').read_text()
for path,key in [(out/'14/draft-fullres.png','04'),('image.jpg','71')]:
    im=Image.open(path).convert('RGB')
    assert im.size==(1024,1024)
    im.save(out/(key+'.png'))
