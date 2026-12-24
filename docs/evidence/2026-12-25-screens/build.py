"""Cross the knee lights with the returns on the hand side of the skirt."""
from pathlib import Path
import sys
from source.full import assemble_full, figure

out = Path(sys.argv[1])
scene = figure.build()
# Keep both banks of each current together, including their shared highlights.
knee = {"A-rose-stream", "A-ice-crest"}
hand = {"A-mint-stream", "A-lime-rise", "A-rose-return"}
assert {l["name"] for l in scene["lights"]} == knee | hand
for name, keep in (("bare", set()), ("knee", knee), ("hand", hand)):
    folder = out / name
    folder.mkdir(exist_ok=True)
    variant = dict(scene, lights=tuple(l for l in scene["lights"] if l["name"] in keep))
    svg, info = assemble_full.render_svg(variant)
    (folder / "artwork.svg").write_text(svg)
    print(name, info["faces"], info["regions"], flush=True)
