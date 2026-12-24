# Can the foreground hide the seated pose? · 25 December 2026

The [balance comparison](../2026-12-25-balance/README.md) produced
different readings with and without a teacher. Here each fresh Luna
reader saw a single neutral file, once, and the same question in Chinese
about action and visible contacts. Two readers per image. The table
records tentative interpretations as such. It does not score them.

| Image | First description | Second description |
|---|---|---|
| 987 teacher | Seated or reclining, unclear support | Seated or reclining, no clear seat |
| 988 bankfront, all five lights | Sitting or leaning | Sitting and leaning forward |
| 989 bare | Sitting or standing unclear, possibly holding skirt | Seated or reclining, possibly floating |
| 990 knee pair alone | Possibly sitting on dark mass | Seated or reclining |
| 991 hand-side trio alone | Airborne or windblown | Seated or reclining |

No reader identified a definite support object. The teacher also leaves
it ambiguous. Requiring a chair, a floor or a planted hand would change
the task. Removing all lights did not produce clearer agreement. Both
conditions with the knee pair got two tentative seated readings. That
is a hypothesis about the separation of large masses, not evidence
that the pair is necessary. Retain all five lights and bankfront.
The earlier three-draft answers cannot be pooled with the single reads.

## Where the light actually falls

Cross the rose stream and ice crest against the mint stream, lime rise
and rose return. The complete SVG is exactly the common opaque drawing
followed by the two independent light blocks, in that order. The four
frames use the same 23,406 faces and 78 visible fill regions.

| Clipped fill | Projected area | Within knee pair | Within hand-side trio |
|---|---:|---:|---:|
| Dark train | 124114 | 30276 | 11461 |
| Lining | 24175 | 4650 | 0 |
| Cream fold | 28674 | 3464 | 0 |
| Front apron | 33640 | 0 | 0 |
| Belt | 5730 | 0 | 0 |

Integrate horizontal intervals at half-unit spacing, unioning overlaps
within each light group. Doubling the spacing changed any entry by
less than nine square units. This measures coverage, not opacity or
lost contrast. Independent edge and containment checks put the closest
screen 8.31 units from exposed arm fill, 38.57 from palm and 21.48
from the closest visible finger. Ink widths are excluded. Any change
in perceived hand contact is contextual.

Two further fresh readers per new check bundle flagged simplified
hair, eyes, cuffs and skirt. The bare and hand-side versions drew
particular attention to the dark triangular skirt. Both have two
windows entirely inside the dark train. Warm or pink forms in their
teacher panes do not establish a missing limb. The remaining window
covers train and fingertips in bare, cream fold and train in hand.
Knee-only windows cover train with fingertips, hair with sleeve and
arm, then front apron with lining and train. There is no hat or collar
in the last window. All pane crops were checked against their originals.

## Reproduce

Run `bash docs/evidence/2026-12-25-screens/review.sh` from the worktree.
Each diagnostic reuses the isolated bankfront scene and changes only
the list of camera lights. The ordinary build supplies the full control.
The test suite belongs to that common scene. The four SVGs have their
own composition check, repeated PNG comparison and pane verification.

| Frame | Edge F1 / colour distance | Full PNG SHA256 prefix |
|---|---|---|
| both | .318 / 39.7 | 34300de4a6a6 |
| bare | .317 / 46.3 | fb1e4699db3d |
| knee | .314 / 41.4 | e773d0193fc2 |
| hand | .321 / 44.6 | f4f3bb7d2f2c |

The initial test pass took 120.698 s and skipped the report check.
After producing the normal build report, that test passed separately
in 52.617 s. Editing the running wrapper caused a shell parse error
after the final PNG comparison. The corrected wrapper waits for the
report before testing. Its `--recheck RUN_DIRECTORY` path verified all
four saved bundles, duplicate frames, SVG composition and clearance.
The revised full wrapper has not been timed end to end.
