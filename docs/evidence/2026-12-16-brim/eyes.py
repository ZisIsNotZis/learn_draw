"""Compare visible eye paths after clipping, independent of element IDs."""
from collections import defaultdict
from xml.etree import ElementTree
import sys


def paths(filename):
    eyes = defaultdict(list)
    for node in ElementTree.parse(filename).iter():
        name = node.get("data-part", "")
        if name.startswith(("A-eye-", "A-iris-", "A-pupil-", "A-glint-", "A-lash-")):
            eyes[name].append(node.attrib["d"])
    assert len(eyes) == 12 and all(all(group) for group in eyes.values())
    return eyes


control = paths(sys.argv[1])
for candidate in sys.argv[2:]:
    actual = paths(candidate)
    assert control == actual, [key for key in control if control[key] != actual[key]]
    print(candidate, "12 visible eye components unchanged")
