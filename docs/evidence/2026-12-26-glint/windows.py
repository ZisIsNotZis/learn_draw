"""Preserve native pixels in a face crop and a sixfold view of both eyes."""
from pathlib import Path
import sys
from PIL import Image

def windows(src, out, label):
    im = Image.open(src).convert('RGB')
    assert im.size == (1024,1024)
    for name,box,scale in [('detail',(600,220,792,316),6),('head',(485,24,963,467),1)]:
        sample = im.crop(box)
        w,h = sample.size
        path = out/f'{label}-{name}.png'
        sample.resize((w*scale,h*scale),Image.Resampling.NEAREST).save(path)
        assert sample.tobytes() == Image.open(path).resize((w,h),Image.Resampling.NEAREST).tobytes()

out = Path(sys.argv[1])
out.mkdir(exist_ok=True,parents=True)
windows('image.jpg',out,'17')
for key in sys.argv[2:]:
    windows(out/f'p{key}'/'draft-fullres.png',out,key)
