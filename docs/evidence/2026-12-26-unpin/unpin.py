"""Remove whole semantic objects before projection, leaving all supports fixed."""
import sys
from pathlib import Path
from source.full import figure, assemble_full

out = Path(sys.argv[1])
assert not Path("image.jpg").exists()
scene = figure.build()
assert set(scene["parts"]) == figure.declared_parts()
tie = "A-bow-ribbon"
for key, bow, streams in (("plain", False, False), ("light", False, True), ("tie", True, False)):
    trial = dict(scene)
    if not bow:
        trial["parts"] = dict(scene["parts"])
        del trial["parts"][tie]
        trial["sheet_marks"] = tuple(m for m in scene["sheet_marks"] if m[1]!=tie)
    if not streams:
        trial["lights"] = ()
    assert all(owner in trial["parts"] for _,owner,*_ in trial["sheet_marks"])
    svg,info = assemble_full.render_svg(trial)
    assert (tie in svg)==bow and ("A-rose-stream" in svg)==streams
    (out/(key+".svg")).write_text(svg)
    print(key,info["faces"],info["marks"],flush=True)
