"""Extent of visible eye and lip fills, with surviving nose stroke."""
from xml.etree import ElementTree as ET
import sys,re
for node in ET.parse(sys.argv[1]).iter():
    name = node.get("id","")
    if name.startswith(("fill-A-eye-","fill-A-lash-","fill-A-iris-","fill-A-mouth","A-nose-","fill-A-pupil-")):
        pts = [tuple(map(float,p)) for p in re.findall(r"([0-9.]+),([0-9.]+)",node.get("d"))]
        print(name,[(round(min(v),1),round(max(v),1)) for v in zip(*pts)])
