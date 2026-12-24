"""Validate controlled factors and unscaled body and detail panels."""
from pathlib import Path
from PIL import Image,ImageChops
import hashlib,json,sys
root=Path(sys.argv[1])
names='bridgefold kneefan hipfan twinfan fanfacing fantip fanboth trainarch trainroll trainarc turnseat'.split()
a,b,c,d,e,f,g,h,i,j,k=all_runs=[json.loads((root/(v+'.threads')).read_text()) for v in names]
assert len({item['fixed'] for item in (a,b,c,d)})==1
assert len({item['lights'] for item in all_runs})==1
assert len({item['grid'] for item in (d,e,f,g,h,i,j)})==1
def changed(a,b):
    first,second=a['marks'],b['marks']
    return {k for k in first.keys()|second.keys() if first.get(k)!=second.get(k)}
for pair in ((a,b),(c,d)):
    assert changed(*pair)=={'A-skirt-ridge','A-skirt-valley-knee','A-skirt-lip-knee'}
for pair in ((a,c),(b,d)):
    assert changed(*pair)=={'A-skirt-valley-hip','A-skirt-lip-hip'}
for pair in ((d,e),(f,g)):
    assert changed(*pair)=={'A-skirt-hem-trim'}
for v in ('twinfan','fanfacing','fanboth','trainarch','trainroll','trainarc','turnseat'):
    rows=(root/(v+'.joint')).read_text().splitlines()
    assert len(rows)==33
    assert all(r.split()[3:5]==(['2','0'] if v=='twinfan' else ['1','1']) for r in rows)
for v in ('trainroll','trainarc','turnseat'):
    motion=[line.split() for line in (root/(v+'.turn')).read_text().splitlines()]
    assert len(motion)==25
    print(v,'rows',sorted({r[1] for r in motion}),'max step',max(float(r[-1]) for r in motion))
    if v=='turnseat':
        assert len({r[1] for r in motion})==1
        assert all(float(r[-1])<1 for r in motion)
ref=Image.open('image.jpg').convert('RGB')
for v in names:
    folder=root/(v+'24')
    png=folder/'check1/draft-fullres.png'
    art=Image.open(png).convert('RGB')
    if v=='bridgefold':
        base=art
    print(v,hashlib.sha256(png.read_bytes()).hexdigest(),ImageChops.difference(base,art).getbbox())
    for plate,box in [('body',(0,360,1024,1024)),('fan',(0,730,740,1024))]:
        pair=Image.open(folder/(plate+'.png')).convert('RGB')
        width=box[2]-box[0]
        assert pair.size==(2*width+4,28+box[3]-box[1])
        for orig,x in [(ref,0),(art,width+4)]:
            assert pair.crop((x,28,x+width,pair.height)).tobytes()==orig.crop(box).tobytes()
