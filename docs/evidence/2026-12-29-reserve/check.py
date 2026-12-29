"""Confirm the full render preserves the study and isolates the face."""
from pathlib import Path
from PIL import Image
import numpy as np
import sys
edge,out=map(Path,sys.argv[1:])
def load(path):
    assert 'draft-fullres.png' in (path/'report.txt').read_text()
    return np.asarray(Image.open(path/'draft-fullres.png').convert('RGB'),int)
full=load(out/'check')
assert abs(full[:505,405:]-load(out/'82')[:505,405:]).max()<=1
y,x=np.where(abs(full-load(edge/'check')).max(2)>3)
print(len(x),x.min(),x.max(),y.min(),y.max())
assert x.min()>575 and x.max()<805 and y.min()>180 and y.max()<390
