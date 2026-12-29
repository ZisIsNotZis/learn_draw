"""Which material interrupts the warm light over the far knee?"""
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from itertools import groupby
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections
for path in sys.argv[1:]:
    print(path)
    samples={}
    for layer in ET.parse(path).iter():
        name=layer.get('data-part')
        if not name or not layer.get('id','').startswith('fill-'):continue
        for y,runs in sections(layer.get('d')).items():
            if 760<=y<=920:
                for x in (250,280,300,330):
                    if any(a<=x+.5<b for a,b in runs):
                        samples[x,y]=(name,layer.get('fill'))
    for x in (250,280,300,330):
        for key,ys in groupby(range(760,921),lambda y:samples.get((x,y))):
            rows=list(ys)
            print(x,rows[0],rows[-1],key)
