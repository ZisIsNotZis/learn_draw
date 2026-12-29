"""Measure the last exposed arm station in the compiled painting."""
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'2026-12-26-unpin'))
from sections import sections,union

for path in sys.argv[1:]:
    print(path)
    for name in ('A-far-arm','A-bow-ribbon','A-fold-cream'):
        rows={}
        for node in ET.parse(path).iter():
            if node.get('data-part')!=name or not node.get('id','').startswith('fill-'):
                continue
            for y,spans in sections(node.get('d')).items():
                rows.setdefault(y,[]).extend(spans)
        print(name,min(rows),max(rows))
        for y in (590,600,620,630,650,680,700,720,740):
            print(y,[(round(a,1),round(b,1)) for a,b in union(rows.get(y,[]))])
