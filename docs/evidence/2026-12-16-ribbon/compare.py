"""Compare scene inputs across the control and collar study in separate processes."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

pkg = Path(".scratch/35-r1-articulated-study/evidence/A-full-figure-v2")
if len(sys.argv) == 1:
    from source.full import figure
    scene = figure.build()
    def digest(x):
        return hashlib.sha256(repr(x).encode()).hexdigest()
    records = {key: digest(value) for key,value in scene["parts"].items()}
    records.update({name: digest((owner,kind,pts,ink))
                    for name,owner,kind,pts,ink in scene["sheet_marks"] if owner != "A-bow-ribbon"})
    records["field"] = digest(scene["field"])
    print(json.dumps(records))
else:
    def inspect(root):
        paths = [Path(root).resolve(), Path(root).resolve()/pkg]
        data = subprocess.check_output([sys.executable, "-B", __file__],
                    env=dict(os.environ, PYTHONPATH=os.pathsep.join(map(str, paths))))
        return json.loads(data)
    a,b = map(inspect, sys.argv[1:])
    changed = {k for k in a.keys() | b.keys() if a.get(k) != b.get(k)}
    print(len(a), sorted(changed))
    assert changed == {"A-bow-ribbon", "A-collar-left", "A-collar-right"}
