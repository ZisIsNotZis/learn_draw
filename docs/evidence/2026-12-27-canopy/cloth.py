"""Measure the envelope independently of the translucent foreground."""
from pathlib import Path
from xml.etree import ElementTree as ET
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections,union

for file in sys.argv[1:]:
    print(file)
    rows={y:{} for y in (740,760,770,780,790,800,810,820,840,860,880,900,930,960,990,1020)}
    for node in ET.parse(file).iter():
        key=node.get('data-part','')[2:]
        if 'mix-blend-mode:screen' in node.get('style',''):
            key='light'
        elif not node.get('id','').startswith('fill-') or not key.startswith(('skirt','fold','underskirt','inner','far-reverse','arm','finger','hand')):
            continue
        cuts=sections(node.get('d'))
        for y,d in rows.items():
            d.setdefault(key,[]).extend(cuts.get(y,[]))
    for y,d in rows.items():
        print(y,*[f'{name} {a:.0f}-{b:.0f}' for a,b,name in sorted(
            (a,b,name) for name,runs in d.items() for a,b in union(runs) if b-a>2)])
