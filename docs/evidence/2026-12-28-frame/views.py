"""Native reading windows from the already checked Thread pair. No resampling."""
from pathlib import Path
from hashlib import sha256
from sys import argv
from PIL import Image
plate,out=map(Path,argv[1:])
src=plate/'check1/draft-fullres.png'
assert 'draft-fullres.png' in (src.parent/'report.txt').read_text()
assert sha256(src.read_bytes()).hexdigest()=='b356a9cb08a7d59dc4ed102b82e3ef652c6f613bf7ea244c5267da95d7e97709'
out.mkdir()
for bounds,pair in [((601,219,790,307),('51','76')),((535,125,865,407),('83','32')),
                    ((405,0,1024,670),('28','65'))]:
    for path,code in zip((src,'image.jpg'),pair):
        region=Image.open(path).convert('RGB').crop(bounds)
        file=out/(code+'.png')
        region.save(file)
        assert Image.open(file).tobytes()==region.tobytes()
