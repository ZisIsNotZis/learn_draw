"""Verify the paired crops, area of each leaf and attached bow creases."""
from pathlib import Path
from xml.etree import ElementTree as ET
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-24-nape"))
from compare import inspect

files=list(map(Path,sys.argv[1:]))
base,drop,anchor=map(inspect,files)
assert base[1]==drop[1]
assert base[0]!=drop[0]!=anchor[0]
assert base[2]!=drop[2]!=anchor[2]
for file in files:
    paths={p.get("id"):p.get("d") for p in ET.parse(file).iter() if p.get("d")}
    for edge in ("wrap-crease","knot-crease","left-turn","right-turn",
                 "gather-left-high","gather-left-low","gather-right-high","gather-right-low"):
        assert paths["A-bow-"+edge+"-0"]
