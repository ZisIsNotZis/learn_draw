"""Read the compiled drawing. Keep every opaque depth decision fixed."""
from pathlib import Path
from xml.etree import ElementTree as ET
from sys import argv
ET.register_namespace('', 'http://www.w3.org/2000/svg')
src,out=map(Path,argv[1:])
for code,pen,light in [('43',False,False),('58',True,False),('16',False,True)]:
    doc=ET.parse(src)
    root=doc.getroot()
    counts=[0,0]
    for parent in root.iter():
        for node in list(parent):
            if node.get('data-class'):
                counts[0]+=1
                if not pen:
                    parent.remove(node)
            elif node.get('style')=='mix-blend-mode:screen':
                counts[1]+=1
                if not light:
                    parent.remove(node)
    assert counts==[198,5],counts
    doc.write(out/(code+'.svg'),encoding='utf-8')
