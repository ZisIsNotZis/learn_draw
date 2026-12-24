"""Compare world vertices under each edit using isolated full-scene builds."""
from pathlib import Path
from hashlib import sha256
import json
import sys
from collections import defaultdict


def snapshot():
    from source.full import figure as f, assemble_full
    from math import atan2, degrees
    scene=f.build()
    geometry=defaultdict(list)
    for tri,_,name in assemble_full.scene_faces(scene):
        geometry[name].append(tri)
    shirt=("A-bodice-upper","A-blouse-fall-near","A-blouse-fall-far")
    for key in shirt:
        geometry[key+"-projection"]=[tuple(p[:2] for p in tri) for tri in geometry[key]]
    parts=scene["parts"]
    cuff=parts["A-right-cuff"]
    a,b=[cuff.frame.support().local_to_world(v) for v in cuff.outline[:2]]
    print("cuff angle",degrees(atan2(a[1]-b[1],b[0]-a[0])))
    bow=parts["A-bow-ribbon"].grid
    geometry["inner ribbon"]=bow[4:-4]
    geometry["rails"]=[(row[0],row[-1]) for row in bow]
    return {k:sha256(repr(v).encode()).hexdigest() for k,v in geometry.items()}


if len(sys.argv)==2:
    Path(sys.argv[1]).write_text(json.dumps(snapshot(),sort_keys=True))
else:
    base,cut,sweep,elbow,shade=[json.loads(Path(file).read_text()) for file in sys.argv[1:]]
    def diff(a,b):
        changes={k for k in a.keys()|b.keys() if a.get(k)!=b.get(k)}
        print(sorted(changes))
        return changes
    assert diff(base,cut)=={"A-bow-ribbon"}
    assert diff(cut,sweep)=={"A-hair-underlock"}
    assert diff(sweep,elbow)=={"A-arm","A-right-sleeve","A-right-cuff",
                                "A-bodice-upper","A-blouse-fall-near","A-blouse-fall-far"}
    assert not diff(elbow,shade)
