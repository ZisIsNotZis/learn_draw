# Turning above the collar · 26 December 2026

64 reuses [rake](../2026-12-26-rake/README.md) 94. Raising and shifting
the whole head in [nape](../2026-12-26-nape/README.md) fixed much of
the lower face while moving the far pupil off its support in the
teacher comparison. Widening the orbits breached the far cheek.

## One moving support and two independent changes

87 takes the midpoint between the collar stands as neck base. Rotate
the neutral neck vector toward the raised knee as the shoulder retreats.
Its projected length stays 121.09 across the three balance settings.
Leave the 12° nod and gaze action, reduce yaw from 35° to 29° and
raise the near orbit with −2° roll. Carry hat and bangs with the skull.
This is projected balance, not a reconstruction of vertebrae.

The far and near pupil centres project to (632,286) and (727,283).
The nose, lip and chin land at (661,326), (678,359) and (690,383).
The lower seat retains more drop than nape. The new chord rises to
the right without widening the skull. Does it read as downcast?

31 holds that head. Carry the short ribbon tail sideways earlier,
support it briefly against gravity and turn its cut across the falling
end. Ease sideways speed to zero. The prior [tail studies](../2026-12-25-tails/README.md)
recovered the opening at the expense of the cuff. Test the whole
chain from sleeve to arm, including what the ribbon hides instead.

## Projected tradeoff

Half-unit samples in [544,672)². Area under the falling tail alone
before ink. Earlier travel alone is a geometry probe, never a plate.

| covered surface | 87 | early travel | 31 |
| --- | ---: | ---: | ---: |
| far arm | 120 | 0 | 0 |
| far cuff | 207.5 | 129.25 | 0 |
| puff | 52.5 | 1131.75 | 874 |

Across the whole drawing the falling tail hides about 17 units of
opening instead of 62 and 59 units of sleeve outline instead of 22.
The longer end also crosses the puff. Do not infer clarity from the
falling strip alone. The tied rows and all depths stay fixed. Both
cut ends show only their reverse through three torso scales.

## Reproduce and localise

Run `bash docs/evidence/2026-12-26-pivot/replay.sh /tmp/pivot` from
worktree root with a new path. With the cap directory from rake and
the new turn and gust directories as positional arguments run
isolate.py. Pass the three corresponding artwork.svg files to
poise/compare.py in that order. Pipe checklists.txt to
scripts/portrait_scores.py.

| plate | 11 tests | edge F1 | colour distance | native SHA256 prefix |
| --- | ---: | ---: | ---: | --- |
| 64 reused | — | .342 | 33.6 | a1b5cc3085e3 |
| 87 | 259.983 s | .331 | 32.8 | 35e59be8adcf |
| 31 | 251.454 s | .332 | 33.2 | eb2e66aa83e5 |

Both isolated builds repeat SVG and normalized report without the
teacher, check manifest and panes and compare two native renders.
Eleven torso turns clear the blouse and retain a continuous opening.
Across 27 head poses the neck remains simple and shares the jaw,
the rear hair shares the brim and both lid actions remain independent.

Native differences between 87 and 31 fit [510,753) × [476,678).
Their faces are identical. 64 and 87 use the same bow and arm geometry.
All three have identical pixels across [780,880) × [820,920), including
the grip. The compared 14 hand, finger and skirt paths and train
sections also match. The far arm spans x587–615, y602–706 and the
loose fronts x632–712, y624–700. The palm starts at (794,834) by
bounding box. Both bundles show right hair and sleeve, then cuff
and arm, then brow and near eye. None of the detail panes shows
the changed ribbon.

## Blind results and limits

Both target checks returned 127/204/191, x717 twice, seated at right
and the lower coral shard. A saw 31/64/87, B 87/64/31. Both described
blue, mint, ivory, navy and pink. A separated subject scale from pose
and reconsidered proportion in favour of B6. B confirmed B3 present
and B6 absent after transposing those bits. A gave 4/5/5/4/4/5,
B 4/4/5/5/5/4 on **every plate**. Mean 4/4.5/5/4.5/4.5/4.5.
No contested axis. B objected to the sky gradient, though the teacher
sky also varies as noted in nape.

A distinguished the tail on 31 and grouped 64/87 on clothing but
called all faces the same. B grouped 64/31 on expression and credited
87 with rounder eyes than 31. The actual identical pair is 87/31.
A found the head too level. B read downcast eyes but questioned
proportions and the angular grip. Both found the true right hand.
A's possible second endpoint at (680,695) is blouse. B lost the
far arm at the cuff. These votes cannot establish expression transfer
or a clear far arm. The very same 64 scored 4/4.5/4.5/2.5/5/3 in
nape. No evidence of a checklist gain and no promotion.

Before comparison the 31 reader saw a wand, the 87 reader a hanging
hand and a lost far arm. Both identified stiff parallel locks over
the near cuff and solid fringe crowding the eye. This agrees with
the actual three detail regions. The reports support changing how
locks split and turn over their supports. They do not support moving
individual pupil marks again.

## A check on the alleged blunt arm

Run forearm.py on 87's artwork.svg. Teacher intervals are a crude
pale-colour selection in a limited window. Ink, hair and lighting
can shorten a run. The drawing intervals are all visible arm fill
paths combined before ink. Horizontal extents are not limb diameters.

| y | teacher | 87 |
| ---: | --- | --- |
| 680 | 874–919 | 892–941 |
| 710 | 854–916 | 866–919 |
| 755 | 825–874 | 835–884 |
| 800 | 801–846 | 810–850 |
| 830 | 790–829 | 796–828 |

At the cuff exit the run sits farther right, then stays almost
constant in width where the teacher flares. Near the wrist it is
already narrower. Instead of shaving the whole arm, test the loaded
elbow direction and the local swell below the cuff. Keep wrist contact.
