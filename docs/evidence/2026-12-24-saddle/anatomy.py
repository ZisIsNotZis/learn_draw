"""Locate only the visible upper-limb fills, in native image coordinates."""
from collections import defaultdict
import sys
import xml.etree.ElementTree as ET

points = defaultdict(list)
for path in ET.parse(sys.argv[1]).iter():
    part = path.get("data-part", "")
    if part in {"A-arm", "A-far-arm", "A-thumb", "A-hand"} or part.startswith("A-finger-"):
        points[part].extend(tuple(map(float, s.split(",")))
                            for s in path.get("d").split() if "," in s)
for name, vertices in sorted(points.items()):
    print(name, [(round(min(axis)), round(max(axis))) for axis in zip(*vertices)])
