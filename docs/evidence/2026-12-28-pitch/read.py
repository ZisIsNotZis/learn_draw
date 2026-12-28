"""Extract native study regions only after check. Verify culling on Frame."""
import sys
from pathlib import Path
from PIL import Image
from hashlib import sha256
plate,out=map(Path,sys.argv[1:])
def window(path):
    assert 'draft-fullres.png' in (path/'report.txt').read_text()
    return Image.open(path/'draft-fullres.png').convert('RGB').crop((405,0,1024,505))
master=plate/'check1'
assert sha256((master/'draft-fullres.png').read_bytes()).hexdigest()=='b0555ee25bfb2ac6db7f60285d50f5e312943c2404c7433f470fb5b28f188523'
old=window(master)
from PIL import ImageChops
delta=ImageChops.difference(old,window(out/'control'))
print('channel differences',delta.getextrema())
assert max(hi for _,hi in delta.getextrema())<=1
for src,key in [(old,'93'),(Image.open('image.jpg').convert('RGB').crop((405,0,1024,505)),'24')]:
    src.save(out/(key+'.png'))
for key in ('61','38','75'):
    source=window(out/key)
    source.save(out/(key+'.png'))
