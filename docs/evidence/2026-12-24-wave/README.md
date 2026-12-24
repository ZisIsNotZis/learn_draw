# Does the left curl close?

Keep **quillarc** for the continuing strand at the left frame edge and
the finer upper return. Keep windeye as control. Two readers could not
rank these two at native scale. This is a construction decision only.

## Follow the open ends

The original in (0,110,550,480) has a pale upper hairline turning down
and a much fuller lower hook. In windeye the upper tip is 89.89 drawing
units from the shaft and the lower tip 141.63, measured between section
and shaft boundary before ink. Tip widths are 0.48 and 0.76 with pen
widths 0.12 and 0.19. Neither tip forms a closed ring. The lower lock
actually disappears at the left frame edge. At y=440 the original has
rose colour from x=0 to 2. The old lock extends only to x=−2.2, even its
outer pen half-width cannot reach the frame.

Keep the temple joint, shaft and two tip centres fixed. The route study
turns the upper lock upward at the outside bend, then back under itself.
Its last segment goes from 50° to 101° clockwise from image right.
Ease the lower arc inward to keep some of it in frame. The volume study
opens the banks early on the outward journey and later on the return.
The two changes are not entirely independent. Introducing a new turning
section changes the upper width profile even without extra volume.

| version | upper crest y / span | lower right edge at y=440 | F1 / distance | PNG SHA256 prefix |
|---|---|---:|---|---|
| windeye | 180.3 / 2.16 | −2.2 | .312 / 42.6 | 3660e1d21522 |
| wavearc | 171.6 / 3.73 | 2.2 | .318 / 42.6 | 7d7a8b17c0f8 |
| wavebody | 180.3 / 3.65 | 4.6 | .316 / 42.5 | 3a254fc1deef |
| waveboth | 171.6 / 5.89 | 9.0 | .328 / 42.5 | 8a9bfe5ef492 |
| quillarc | 180.3 / 0.87 | 2.2 | .312 / 42.6 | 15fc3b196725 |

Two readers saw the first four pairs in opposite orders. Both favoured
the old upper arc over the new route and saw excessive thickness at
the crest. Neither established a lower winner. One saw too much mass
throughout the lower curl. At y=505 the teacher's right hook occupies
x≈141–161, the old sheet only 146.7–151.5. That impression cannot justify
uniform thinning. The hook remains narrow there.

The follow-up quillarc keeps the old upper centreline. After the left
turn the cross sections ease toward terminal width. The lower branch
equals wavearc, including ink. The two fresh comparison readers could
not distinguish this from windeye reliably. The upper bend still sits
farther right than in the teacher. Stop tip changes.

## What the full views exposed

Four independent whole-frame reviews still found reduced skirt layering,
simplified faces and stiff or ambiguous posture. The same three windows
start at (448,960), (960,576) and (640,960). They cover teal skirt,
hair over cuff and arm, and several skirt layers. None samples the curl.

The lower windows need an independent check of foreground structure.
At y=990 a warm run reaches x548 in the teacher while the SVG rose
light ends at 465.6. A separate green rise spans x642–713 and another
green interval begins at x800. The mint light starts at 806.1.
At y=1005 the two teacher intervals still separate, x630–737 and
801–832. These are colour runs, not proof of material ownership.
The teacher also shows a narrow pink arc near the fingers passing
through the broad green area. Neither existing light supplies that arc.
Inspect the layer crossings before assigning the bright patches to
fabric. The earlier returnlight study held the axes fixed.

## Replay

Run `bash docs/evidence/2026-12-24-wave/review.sh` from the root.
Check the full shaft hash, shared sections, negative projected winding,
pairwise projected overlap below 1e−6 and pen recovery when a test
triangle moves in front of and behind each line. The pressure test now
includes the two later brow locks. All four studies change just the two
fills and four ink paths. Canonical SVG elsewhere is identical.
The comparison panes match both 1:1 source crops. Teacher probes run
only outside the isolated build. Colour thresholds omit faint edges.
All four new studies passed 11 tests (169–198 seconds each) and paired renders matched.
