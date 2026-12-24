# The resting mouth and the turn of the nose · 24 December

Two readers of gripedge alone saw surprise and a slightly open mouth.
Two separate readers of the reference saw a calm, flat or closed mouth.
Would changing the lip seam suffice with the entire eye construction held fixed?

Run `bash docs/evidence/2026-12-24-rest/review.sh` from the repository root.
Each replay builds without the teacher. Only the external comparison sees it.
Use `.venv/bin/python docs/evidence/2026-12-24-rest/features.py image.jpg`
for the teacher. Hashes below are PNG SHA-256 prefixes. F1 and colour distance
are breakage alarms. No promotion.

| Replay | Single change or combination | PNG | F1 | Distance |
|---|---|---|---|---|
| gripedge | prior control | 49fa33590e5f | .317 | 41 |
| lipseat | move seam up the projected nose base to chin segment | 491cdbe288f1 | .318 | 41 |
| lipline | shorten and narrow seam, follow yaw and roll | 382cd6a917e5 | .317 | 41 |
| lipboth | combine placement and seam | a20e7ea75dfd | .318 | 41 |
| tipplane | lipboth plus projected forward slope | 106167bbe550 | .318 | 41 |
| tipink | lipboth plus lip brown on old nose | 33af3058db17 | .317 | 41 |
| tipboth | lipboth plus slope and brown | 44fb5cee5493 | .318 | 41 |

## What actually moved

The lower-face fraction changes from .59 to .47, shifting the centre
from (686.49,359.77) to (682.34,353.70). At this pose the seam contracts
from 13.6 × 2.9 to 8.04 × 1.42 with the same 8° bearing. The visible
turn of the nose can sit forward and above the base that locates the lips.
The three slope landmarks project with the skull. Stroke width stays 1.35.

Eight-connected dark components touching a search boundary are excluded
to avoid reading the jaw as a lip. At grey below 170 the teacher lip spans
x679–684, y353–354 and lipboth spans x679–685, y353–354. At 135 both have
a six-pixel core on row 353. These thresholds describe the footprint only.
At 170 the teacher nose occupies x659–660, y316–320. The old pale mark
only emerges at 210 near x666–669, y324–333. The brown slope extends
over x658–660, y315–321. The reference gives no warrant for a heavy hook.

All seven variants passed the 27 combinations of yaw, roll and nod in
seat.py. Lip vertices stay within the face and visible, the nose samples
stay visible and above them. This small neighbourhood cannot establish
transfer to profile. verify.py checks both native panes, the matching
lip subtraction in the face, and both directions of face boundary agreement
within .0002 SVG units after subdivision. Other SVG elements apart from
the two marks agree exactly after canonicalization. Each new build passed
11 tests and two checks produced identical PNGs. Fresh patch replays
matched the seven tested figure sources.

## Independent observations

Each new draft received a fresh five-image review. Recurrent criticisms
were an upright torso, rigid arm and hand, broad hair locks, simplified
eyes and insufficiently layered skirt. Scale and gaze claims varied.
The 64-square windows begin at (960,576), (0,768), (512,832). Projected
owners in the surrounding windows place them at hair, cuff and arm,
cream fold over train, then front skirt, lining and train. Discard hat
and shoulder diagnoses for the second crop.

Two readers per comparison saw native face pairs in opposite orders.
For the lips one tied all four, one grouped the shorter seams nearer
the teacher and could not reliably rank their heights. For the nose
one favoured the pale slope or old pale curve and called the brown slope
heavy, the other weakly preferred the old pale curve. Neither attributed
a clear emotional change to the nose. Both pointed to the eyes.
Two new readers per solitary whole image saw lipboth as quiet, one
allowing a slightly open mouth. Both saw tipboth as calm with a flat
or slightly downturned mouth. Both versions suggested sitting without
establishing a support point. This is a small qualitative sample.

Both tipplane readers also saw sitting and a quiet, serious or thoughtful
expression. Direction of attention remained uncertain. Carry tipplane for
its projected slope and restrained weight, keep lipboth as control.
The pale ink remains lighter than the teacher. Stop changing nose colour.
