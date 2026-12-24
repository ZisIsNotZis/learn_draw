"""Verify that only the collar edge changes and its ink uses the actual leaf."""
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-24-nape"))
from compare import inspect

files=list(map(Path,sys.argv[1:]))
drop,sailor,bound=map(inspect,files)
assert drop==sailor==bound

def read(file):
    return {p.get("id"):p for p in ET.parse(file).iter() if p.get("id")}

base,plain,clipped=map(read,files)
def paths(doc):
    return {k:p.attrib for k,p in doc.items() if p.tag.endswith("path")}

assert paths(plain)==paths(clipped)
old,new=paths(base),paths(plain)
changed={k for k in old.keys()|new.keys() if old.get(k)!=new.get(k)}
assert changed and all(k.startswith(("A-collar-left-","A-collar-right-")) for k in changed)
for side in ("left","right"):
    leaf="A-collar-"+side
    name=leaf+"-hem-1"
    support=name+"-support"
    assert support not in plain
    refs=[p.get("href") for p in clipped[support]]
    assert refs==["#fill-"+leaf]
    group=clipped[support+"-ink"]
    assert group.get("clip-path")=="url(#"+support+")"
    ids=[p.get("id") for p in group]
    assert ids and set(ids)=={k for k in new if k.startswith(name+"-")}
    print(side,ids,refs)
