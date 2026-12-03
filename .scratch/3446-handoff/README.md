# Beam handoff

**Python setup:** From the repository root, run `scripts/check-env` first (2: no interpreter; 3: missing Python dependencies; both print setup instructions), then return to the directory specified below.

![Two figures positioning a beam above a trestle](evidence/r32/artwork.png)

Open [`evidence/r32/artwork.png`](evidence/r32/artwork.png) at its native 700 × 470 size. The left figure takes the weight with both hands beneath the beam; the right figure guides it from above. The beam is still short of the trestle. Four independent readers saw the uncaptioned plate at native size before zooming. All four identified the hands below the beam as bearing the load and the hand above it as steadying. They could not reliably make out individual fingers. See [the round notes](evidence/r32/READING.md) for the distinction and reader excerpts.

## Verify or rebuild

From the repository root, with the project's Python environment (`numpy` and Pillow) and system `librsvg-2` and cairo available:

```bash
.venv/bin/python .scratch/3446-handoff/verify.py
```

This verifies each shipped revision against the hashes in its own report, rebuilds the latest SVG and PNG in place and in a clean room, checks that removing the rasteriser stops PNG creation, and runs six pixel-geometry checks. `REPRODUCTION VERIFIED` means the artifacts and geometry reproduce; it is not a visual score. The build reads no source images or reference artwork.

To rebuild to a directory of your choice and see the individual geometry rows:

```bash
.venv/bin/python .scratch/3446-handoff/build-handoff.py --out /tmp/beam-handoff
.venv/bin/python .scratch/3446-handoff/probes/ledger.py /tmp/beam-handoff
```

## What changed since r21

The wood now has a visible lower band, and the lower rack is clear of it. Most of each carrier hand sits below the beam, with different fingertip profiles breaking its bottom edge and sleeve cuffs meeting the skin. The far end still has an air gap above the trestle. This keeps the supports from looking like they already carry the beam. At this size the illustration communicates who is supporting the beam more reliably than how each finger is placed.

The [r21 picture](evidence/r21/artwork.png), [original reader comparison](READERS.md), and [r22 notes](README-r22.md) are preserved. Those describe the earlier pictures, not the current entry.
