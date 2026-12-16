"""Measure emitted silhouette runs separately from the supporting sleeve."""
import re
import sys
import math
from pathlib import Path
from xml.etree import ElementTree as ET

for file in sys.argv[1:]:
    paths = {node.attrib["id"]:node.attrib["d"] for node in ET.parse(file).iter()
             if node.tag.endswith("path")}
    print(Path(file).parts[1])
    for side in ("left","right"):
        for edge in range(3):
            prefix = f"A-{side}-sleeve-silhouette-{edge}-"
            lengths = []
            for name,path in paths.items():
                if name.startswith(prefix):
                    xy = [tuple(map(float,p)) for p in re.findall(r"([0-9.]+),([0-9.]+)",path)]
                    lengths.append(round(sum(math.dist(a,b) for a,b in zip(xy,xy[1:])),1))
            print(side,edge,lengths)
