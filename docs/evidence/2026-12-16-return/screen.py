"""Check that the isolated colour pass preserves the scene and transmits crease contrast."""
from pathlib import Path
import sys
from PIL import Image
from source.full import figure
import re

before,after,plain,lit = map(Path,sys.argv[1:])
data = after.read_bytes()
assert data.split(b"<!-- A-rose-amber-light:")[0] + b"</svg>\n" == before.read_bytes()
base,out = (Image.open(p).convert("RGB") for p in (plain,lit))
light = figure.glint()
(a,b),(c,d) = light["axis"]
def predict(x,y):
    t = ((x+.5-a)*(c-a)+(y+.5-b)*(d-b))/((c-a)**2+(d-b)**2)
    for (p,col),(q,end) in zip(light["stops"],light["stops"][1:]):
        if p<=t<=q:
            def channels(color):
                return bytes.fromhex(color[1:])
            source = [i+(j-i)*(t-p)/(q-p) for i,j in zip(channels(col),channels(end))]
            return tuple(round(255-(255-i)*(255-j)/255) for i,j in zip(source,base.getpixel((x,y))))
    raise ValueError(t)

for xy in [(300,710),(337,778),(358,868),(481,988)]:
    actual = out.getpixel(xy)
    expect = predict(*xy)
    print(xy,base.getpixel(xy),actual,expect)
    assert max(abs(x-y) for x,y in zip(actual,expect))<=2
assert base.crop((0,0,1024,600)).tobytes()==out.crop((0,0,1024,600)).tobytes()
# Probe the visible ridge under the light, comparing to the same cloth just below.
line = next(line for line in before.read_text().splitlines() if 'id="A-skirt-ridge-1"' in line)
x,y = map(lambda s:round(float(s)), re.search(r'M ([\d.]+),([\d.]+)',line).groups())
for point in ((x,y),(x,y+3)):
    print("ridge probe",point,base.getpixel(point),out.getpixel(point),predict(*point))
    assert max(abs(i-j) for i,j in zip(out.getpixel(point),predict(*point)))<=2
assert out.getpixel((x,y))!=out.getpixel((x,y+3))
