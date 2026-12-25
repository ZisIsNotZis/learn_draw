"""Verify isolation and make neutral copies of the exact report lists and native windows."""
from pathlib import Path
import shutil
import sys
from PIL import Image, ImageChops

control, root = map(Path, sys.argv[1:])
window = (560,195,800,408)
frames = {}
for key, label in [('intact','29'), ('nose','74'), ('lip','03'), ('both','51')]:
    src = control/'check1' if key=='intact' else root/(key+'1')
    out = root/label
    out.mkdir(exist_ok=True)
    for name in ('draft-fullres','side-by-side','region-1','region-2','region-3'):
        f = src/(name+'.png')
        shutil.copyfile(f, out/f.name)
        assert f.read_bytes()==(out/f.name).read_bytes()
        if name.startswith('region'):
            assert f.read_bytes()==(control/'check1'/f.name).read_bytes()
    frames[key] = Image.open(src/'draft-fullres.png').convert('RGB')
    frames[key].crop(window).save(out/'face.png')
    print(key, next(s.strip() for s in (src/'report.txt').read_text().splitlines() if s.startswith('metrics')))
Image.open('image.jpg').convert('RGB').crop(window).save(root/'reference.png')
expected = frames['intact'].copy()
for k,rect in [('nose',(650,310,670,330)), ('lip',(665,345,690,365))]:
    change = ImageChops.difference(frames[k],frames['intact']).getbbox()
    print(k,change)
    x,y,u,v=change
    assert rect[0]<=x<u<=rect[2] and rect[1]<=y<v<=rect[3]
    expected.paste(frames[k].crop(change),change)
assert expected.tobytes()==frames['both'].tobytes()
for code in ('74','03','29','51','reference'):
    path = root/'reference.png' if code=='reference' else root/code/'face.png'
    im = Image.open(path)
    im.resize((480,426),Image.Resampling.NEAREST).save(root/(code+'-large.png'))
