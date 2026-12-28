"""Teaching windows only. No drawing module imports this measurement."""
from itertools import groupby
from PIL import Image
import sys
from pathlib import Path
import subprocess

bands=Path(__file__).resolve().parents[1]/'2026-12-24-proportions/bands.py'
for name in sys.argv[1:]:
    print(Path(name).name)
    report=subprocess.check_output([sys.executable,str(bands),name],text=True)
    for line in report.splitlines():
        if line.startswith(('binding','cheek','632','730','tie','345 ','440 ','700 ','830 ')):
            print(line)
    im=Image.open(name).convert('RGB')
    for x in (850,860,870,880,890,900,910):
        def hue(y):
            r,g,b=im.getpixel((x,y))
            if b-r>28 and g-r>23 and g>148 and b>g: return 'cool'
            if r<73 and g<87 and b<122: return 'dark'
            if r>155 and r-g>15 and b-g>6: return 'rose'
            if min(r,g,b)>168 and g>=b: return 'light'
        print(x,[(k,v[0],v[-1]) for k,g in groupby(range(530,691),hue)
                 if k and len(v:=list(g))>=4])
