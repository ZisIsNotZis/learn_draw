"""Validate review panes, including the two controls, against the full frames."""
from pathlib import Path
from PIL import Image
import sys

ref=Image.open('image.jpg').convert('RGB')
for folder in map(Path,sys.argv[1:]):
    draft=Image.open(folder/'check1/draft-fullres.png').convert('RGB')
    for name,x,y,w,h in (('arm',660,268,364,710),('body',0,360,1024,664)):
        pair=Image.open(folder/(name+'.png')).convert('RGB')
        assert pair.size==(2*w+4,h+28)
        for a,src in ((0,ref),(w+4,draft)):
            assert pair.crop((a,28,a+w,28+h)).tobytes()==src.crop((x,y,x+w,y+h)).tobytes()
    print(folder,'verified')
