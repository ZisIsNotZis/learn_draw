"""Check the source of changed occlusion fragments before rendering."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys
from source.full import figure as f

def load(path):
    spec = spec_from_file_location('source.full.'+Path(path).stem+"_variant", path)
    mod = module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod.build()['parts']

from PIL import Image, ImageChops
control, elbow, palm, both = roots = list(map(Path,sys.argv[1:]))
partfile = Path(f.__file__).relative_to(control.resolve())
def geometry(parts):
    return {k:(p.outline,p.frame) if hasattr(p,'outline') else p.grid
            for k,p in parts.items()}
a,b,c,d = [geometry(f.build()['parts'])]+[geometry(load(r/partfile)) for r in roots[1:]]
assert a.keys()==b.keys()==c.keys()==d.keys()
for k in a:
    assert (a[k]==b[k] and c[k]==d[k]) or (a[k]==c[k] and b[k]==d[k]), k
for root,parts in zip(roots,(a,b,c,d)):
    def scene(path):
        return Image.open(path/'check1/draft-fullres.png').convert('RGB')
    box=ImageChops.difference(scene(control),scene(root)).getbbox()
    print(root.name,box,sorted(k for k in a if a[k]!=parts[k]))
    plate=Image.open(root/'body.png').convert('RGB')
    ref=Image.open('image.jpg').convert('RGB')
    for offset,original in [(0,ref),(1028,scene(root))]:
        assert plate.crop((offset,28,offset+1024,692)).tobytes()==original.crop((0,360,1024,1024)).tobytes()
for im in (ref,scene(control)):
    print('dark crossings at x=680', [y for y in range(760,921) if im.getpixel((680,y))[1]<190])
