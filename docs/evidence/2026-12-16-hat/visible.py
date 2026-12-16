"""Check top extent, decoration exposure and unchanged eye and mouth regions."""
from pathlib import Path
import sys
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"2026-12-16-long-skirt"))
from areas import area


def inspect(svg):
    features = {}
    ornament = {}
    top = float("inf")
    for item in ElementTree.parse(svg).iter():
        name = item.get("data-part", "")
        if name.startswith(("A-eye-", "A-pupil-", "A-iris-", "A-mouth", "A-glint-")):
            features.setdefault(name, []).append(item.get("d"))
        if name.startswith("A-hat-"):
            coords = (float(tok.split(",")[1]) for tok in item.get("d").split() if "," in tok)
            top = min(top, min(coords))
            if "puff" in name:
                ornament[name] = round(area(item.get("d")))
    print(svg, "top y", top, "decoration areas", ornament, "features", len(features))
    return features


base = inspect(sys.argv[1])
assert len(base) == 11
for candidate in sys.argv[2:]:
    assert inspect(candidate) == base, "check face visibility"
