"""Require the light-free control to contain precisely the same underlying art."""
from pathlib import Path
from hashlib import sha256
import sys
lit,plain=(Path(name).read_bytes() for name in sys.argv[1:])
start=b"<!-- A-rose-amber-light:"
assert lit.count(start)==1 and start not in plain
assert lit.split(start)[0]+b"</svg>\n"==plain
print("identical underlying SVG",sha256(plain).hexdigest())
