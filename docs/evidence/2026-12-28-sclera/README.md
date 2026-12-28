# What closes the nasal white? · 28 December

[Orbital](../2026-12-28-orbital/README.md) found the iris and lower
lid touching where the teacher shows a light gap. The attribution to
cheek shear alone was premature. Test both sides of the gap.

* Plane. Project iris, return, pupil and glint on the local tangent at
  the pupil longitude. Keep the paired centre and gaze excursion. Reduce
  extra stretch above the equator because the tangent no longer compresses
  the upper pigment like the lid. This is a stylised plane for each eye,
  not a reconstruction of a common fixation in space.
* Cup. Let the near lower rim leave the nasal corner more vertically
  before cupping the iris. The correction goes to zero at both canthi.
  The far opening and both upper lids stay unchanged.

## Before ink

Use the near pupil centre and unroll the projected contours. From .08
to .20 head radii below the pupil compare the nasal intersections of
the aperture and blue pigment at both ends and every intervening vertex.
Positive difference leaves room for white. Count a pose as closed if
the minimum is nonpositive. This geometric interval excludes the corners
and does not prove visibility through hair or other layers.

Every cell crosses yaw 29/32/35°, roll −2/1/4° and nod 6/9/12°.
Three expression settings share the same grid. See clearance.txt.

|Construction|closed, reserved|transition|smile|reserved minima range|
|---|---:|---:|---:|---:|
|Orbital|27/27|9/27|0/27|−3.97 to −1.43|
|plane only|24/27|0/27|0/27|−1.97 to 0.17|
|cup only|6/27|0/27|0/27|−0.36 to 2.04|
|both|0/27|0/27|0/27|1.64 to 3.63|

The lower lid accounts for more of this loss than the iris. The full
treatment clears every sampled case. Those are deterministic poses,
not independent votes or evidence about perceived emotion.

The first tangent left 18.67 square units of pigment above the socket.
Shortening the crown resolved this but the far pupil still lost 0.49
units at 35° with the tangent taken at the socket centre. Evaluate
the tangent at the pupil. The final combination passed strict triangle
visibility on both eyes in all 81 poses, including no exposed pigment
outside the aperture, intact pupils and glints. Also checked binocular
offsets, lash intersections, closure independence and the smile path.
The other three cells are geometry probes only.

## Whole drawing

Run `bash docs/evidence/2026-12-28-sclera/replay.sh .tmp/new-sclera` at
root. Optional second argument is the old Orbital band directory for
isolate.py. The replay collects tests run separately on the same staged
source. Two teacher-free builds and check rasters agreed. Eleven tests
in 192.206 s. Only the combined treatment got a new render.

|ID|source|F1 / distance|native SHA256|
|---|---|---|---|
|35|Orbital 93 reused|.433 / 27.4|cd0f4fdaa77c3716536e18b4367f4b665627b5a0f6adb235a260f05414efa735|
|74|35 + globe.patch|.432 / 27.4|c439f14ee077377fd2595b43219da7326b264f076405438f97d5a517412fbba7|

At y285/290/295 the native teacher shows bright runs 7/7/4 wide.
35 has none longer than two. 74 shows 4/3/3 after ink. At y285.5
the compiled white spans x711.4–715.0. The comparison panes start at
(896,960), (704,256) and (832,832). Only the second intersects changed
pixels. The full bounds of change are x622–773 y253–300. Visible skin
and far white paths change because the overlying parts occlude them.
The source outlines of both are identical. The train ends at x883 at
y960. Near fingers start at x842/854/860/866 at y890. The panel at
x680 y690 gives way to belt at y720.

A native reader first saw 74 as wistful but uneasy, turned left with
uncertain outward gaze, then slightly preferred 35 for coordination.
The two pupil centres moved less than 0.04 each. The surrounding
shapes did change. In ../2026-12-27-look/light.py the near nasal white
island grows 185 to 232 samples (teacher 270), but the far rose patch
shrinks 178 to 137 (teacher 195). Foreshortening the far pigment twice,
through local breadth and tangent, is a plausible competing cost.
No evidence that a common target of gaze has been established.

## Locations and arbitration

Pupil bounds in 74 span x628.5–631.8 and x719.0–726.2. Lash bounds
are x620.5–654.3 and x703.2–775.1. Nose ink spans x657.0–658.3
y316.6–322.1, the lip x674.4–686.0 y351.3–353.5. Four finger fills
within x840.7–880.7 y878.7–914.6. Path presence cannot prove legibility.

A saw 35/74, B and D arbitrator C saw 74/35. All three located the
seated figure at right, pink angular streamer and RGB 127/204/191,
x717 at both tolerances. A and B saw blue, navy, mint, pink, cream.
A cleared C4 after distinguishing field shapes from body fragments.
B corrected B3 and D5 after tracing the right cuff into the third pane.
Neither established a panel crossing. B's inferred hand at centre
remains unsupported. A saw 74 as rounder but less layered. B saw
more detail. C preferred 74's eye size but failed alignment and hand
readability, citing exposed fingers. Nobody credited the expression.

Run `.venv/bin/python scripts/portrait_scores.py < docs/evidence/2026-12-28-sclera/checklists.txt`.
Both 4.5 / 4.5 / 3.5 / 2 / 4 / 2. D votes 1, 4 and 2. No promotion.
Retain the lower rim technique. Stop isolated eye variants. The next
whole construction needs a coherent turn across the hat, head, neck,
shoulder and lap with a distinct support gesture.
