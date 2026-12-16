"""Compare actual exports and locate portions within a review window."""
from xml.etree import ElementTree as ET
from pathlib import Path
import sys
import re


def read(path):
    root=ET.parse(path)
    parent=root.getroot()
    strokes={}
    for node in list(parent):
        name=node.get("id","")
        if name.startswith(("A-skirt-ridge-","A-skirt-valley-","A-skirt-lip-")):
            assert node.get("data-class")=="fold_edge"
            strokes[name]=[tuple(map(float,t.split(","))) for t in node.get("d").split() if "," in t]
            parent.remove(node)
    return ET.tostring(parent),strokes


before,old=read(sys.argv[1])
after,new=read(sys.argv[2])
assert before==after and old!=new
for i,x,y,w,h,zoom in re.findall(r"region-(\d+)\.png.*?at \((\d+),(\d+),(\d+),(\d+)\).*?, ([\d.]+)x",
                                  Path(sys.argv[3]).read_text()):
    from PIL import Image
    side=int(Image.open(Path(sys.argv[3]).parent/f"region-{i}.png").size[1]-28)
    n=int(side/float(zoom))
    a,b=(max(0,min(1024-n,int(k)+(int(s)-n)//2)) for k,s in ((x,w),(y,h)))
    for version,marks in (("old",old),("new",new)):
        for name,points in marks.items():
            samples=[(round(u,1),round(v,1)) for u,v in points if a<=u<a+n and b<=v<b+n]
            if samples:
                print(i,version,name,samples[0],samples[-1])
