"""Nested native windows. Never resize or recomposite the face."""
from pathlib import Path
from PIL import Image
import sys
folder=Path(sys.argv[2])
folder.mkdir(parents=True,exist_ok=True)
for file,ids in [('image.jpg',(1166,1169,1170,1173)),(sys.argv[1],(1167,1168,1171,1172))]:
    im=Image.open(file).convert('RGB')
    core=(584,194,820,393)
    for i,box in zip(ids,[core,(435,0,1024,393),(435,194,1024,620),(435,0,1024,620)]):
        path=folder/f'p{i}.png'
        im.crop(box).save(path)
        inner=tuple(v-box[j%2] for j,v in enumerate(core))
        assert Image.open(path).crop(inner).tobytes()==im.crop(core).tobytes()
