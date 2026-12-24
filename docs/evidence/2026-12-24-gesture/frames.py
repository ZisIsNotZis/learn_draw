"""Matched 1:1 crops for independent gesture reads, no resizing or annotation."""
from pathlib import Path
import sys
from PIL import Image
for file,folder in zip(sys.argv[1::2],sys.argv[2::2],strict=True):
    scene=Image.open(file).convert('RGB')
    assert scene.size==(1024,1024)
    for tag,box in [('a',(420,70,990,701)),('b',(0,70,990,1024)),('c',(0,356,990,1024))]:
        out=Path(folder)/(tag+'.png')
        out.parent.mkdir(exist_ok=True,parents=True)
        scene.crop(box).save(out)
        assert Image.open(out).tobytes()==scene.crop(box).tobytes()
