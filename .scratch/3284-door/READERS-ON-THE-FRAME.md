# What two no-context reader agents saw, and why

**Provenance, added on publication.** Every reader named in this file is an independent AI agent. Each
was started in its own directory, given one PNG path and the same question list, and told to open no
other file; each closed its report with a confirmation line. No human has read any frame here. The
question list is the coordinator's and names the scene's elements (a carried object, a door, rain, who
gives way), so a read answers *those* questions — it is not a record of what a stranger would
volunteer. Where this file says "stranger" or "seen nothing", it means "given no source, prose or
other reader's notes".


Written 2026-11-27 by the reader-b investigator, **before** touching any drawing code. It records
evidence, not a fix. The picture it describes is not mine to change until the ownership question in
the last section is answered.

## The two readers looked at two different frames

I said "r2-final" in reader-b's assignment believing it was the latest. It is not the frame
reader-a saw, and neither is the frame the source now builds.

| evidence dir | PNG sha256 (first 16) | SVG sha256 (first 16) | who saw it |
|---|---|---|---|
| `attempt-a-door/evidence/final/` | `0ba0f43eb453bb53` | `f9dd14c1e8693989` | reader-a (#3344) |
| `attempt-a-door/evidence/r2-final/` | `06987b4045699194` | `a6ffbb1d1ad40196` | reader-b (#3345) |
| current source, clean build | `06987b4045699194` | `a6ffbb1d1ad40196` | nobody else |

`final/` and `r2-final/` are two different drawings of the same brief, not two renders of one SVG.
So the two reports are **two independent readings of one brief, each of one frame** — which is
useful, but they are not a second opinion on a single image. Anything that compares them must say so.

## The defect both readers hit, independently

Neither reader could name the carried object as a chair without hedging, and both took it for the
same family of wrong things:

- reader-a: "first read was a picture frame or window sash… the dark torso/leg mass passes *through*
  the frame between its rails, so chair and body fuse into one shape, and one chair leg ends in
  mid-air with no foot."
- reader-b: "no seat surface, the top rail passes in front of the figure's chest, and the X brace
  reads as scaffolding… also reads as an empty frame or a small set of steps carried sideways."

Both answers converge on the same cause, and the source confirms it: the object is drawn as
*outline only*, on the bright opening, with the carrier's own dark coat visible through every gap
(`CHAIR #6b4d33` / `CHAIR_LIGHT #8a6440` rails, `CH_DEPTH` in front of `b_coat`). A warm outline over
a dark fill behind it reads as a window sash or a picture frame — a hole with a border, not a solid
thing. Adding an X-brace did not change the category; it made the border look like scaffolding.

This is a **value** failure, not a shape failure. The object needs to be a closed, opaque mass of its
own material — the seat and back filled, no bright opening seen through it — so that the *silhouette*
alone says "a solid object being carried", before any single line has to say "chair".

## The yield does not read, on either frame

- reader-a: "the right figure… flattened splayed hand on the vertical white door edge… **Explicitly
  ambiguous**: the chair occupies the gap, so 'blocking' reads equally well."
- reader-b: "its right hand is lifted, palm out, fingers spread, pointing away from the doorway… I
  could not tell whether that palm means 'go ahead' or 'wait' — the hand faces the viewer, not the
  other person, and the two never look at each other."

Both locate the problem in the same place: the giving hand points at the *camera*, not at the
opening, and in both frames the carrier's body/chair stands between the giver and the gap. A palm
turned to the viewer is the universal "stop" sign, so the picture says stop while the brief says
"let them in". In this frame the door is also barely a door — a 20 px leaf strip with an ochre knob
dot — so there is nothing the giver can visibly be *holding clear* for the other person.

What would have to be true for the gesture to read, and is not true in either frame: the giver's
open hand lies between the two bodies and points *into* the opening along the path the carrier is
walking; the door leaf is wide enough to be seen being held open; and the gap between the two
figures is empty and on the carrier's line of travel.

## What holds, in both readings (do not break these)

Both readers got these without any prose, so they are load-bearing:

1. Two figures, one clearly inside a bright doorway and one on the dark side. reader-a: "left figure
   in a dark blue suit stepping through"; reader-b: "one stands in the bright rectangle of a lit
   opening".
2. The left figure carries the object in both hands, low, at hip/chest height. Both said so first,
   unprompted.
3. The right figure is the one standing aside — both readers located the yield on the right
   figure; only the *reason* failed. (This held for the two readers of the *first* round. On r32 it
   half-held: reader-e kept the yield at 70/30 and reader-g refused it — see §10.)

## The rain reads, weakly, as a second-order thing

reader-a: "short white vertical dashes at the left edge of the bright panel and down the trouser
leg; nothing on the floor read as a puddle." reader-b: "thin white tapered streaks… but nothing in
the scene is wet — and on the left figure's leg and coat, similar white marks are dashes lying on
the fabric, so the same white is doing two jobs." Per the brief, rain is second in priority: do not
fix it before the chair and the yield read.

## Ownership — why the fixes were made in one directory

Paths in this file name the working directory the picture was made in before it was published as
`.scratch/3284-door/`: `attempt-a-door/` and `attempt-b-outsider/` were two earlier drawings of the
same brief that are not published here, `attempt-c-chair/` is this directory, and
`evidence/r34/` + `evidence/r34-src/` are now `rejected/r34/` + `rejected/r34-src/`. The reports
quoted below are reproduced unedited, so their own headers name those old paths; the images they
describe are the committed ones.

While this file was being written, `attempt-a-door/door/` changed under the reader (world, parts_a,
parts_b, parts_room rewritten 20:05–20:09 while `evidence/final` dates from 19:27 and its `REBUILD.md`
still claimed `f9dd14c1…` / 101 pieces / 136 paths). That was a second writer on that picture, and the
round before, two attempts had landed in one directory and become indistinguishable. So the fixes were
made in `attempt-c-chair/` instead, never in a shared or foreign path.

This file began as evidence from the reader side and is now the map of the revision loop. The picture
is edited in `attempt-c-chair/` only (`door/`, `build-door.py`, `evidence/`) and nowhere else: the
first round lost two attempts in one directory because a parallel writer replaced `newcomer/` under an
earlier build, and that mistake is not worth repeating to save a copy.

## §6 The revision loop, r5 → r12

Every change below was made because a reader said something, not because the author preferred it.
The reason is repeated as a comment at the line that makes the change, so it survives without this file.

| rev | change | reader claim it answers |
|---|---|---|
| r5 | palm-up offering hand; knob moved to hand height | "stop-sign palm" ×2; "unexplained yellow dot" |
| r6 | chair backrest over the grip rail | "no backrest above the rail the hands grip" |
| r7 | backrest opened into uprights + rails | r6 read as a box (author's own check at 4×) |
| r8 | B's neck bridged; B's rear heel lifted | "head looks cut off"; direction of travel unread |
| r9 | A's far arm bent inward | "pale wedge … could be a bag or a coat tail" |
| r10 | rear heel reverted; far arm recoloured | heel lift invisible at 3.6 px/cm; still a wedge |
| r11 | A's far arm **and hanging hand deleted** | three attempts all left a second silhouette |
| r12 | giving hand raised (y=116) | "the open palm sits at the seat's level — 'go in' or 'hand it over'?" |
| r13 | hand to y=132; A stepped 9 cm back; foot/boot skin moved with the hip | r12 readers: "still level with the carried chair"; "his feet look planted, not yielding" |
| r14 | hand to y=126 for an elbow-down V; wall lamp removed | r13's own 1:1 check: the arm was a horizontal bar; A's head moved past the lamp |
| r15 | A's neck bridged; collar lowered; seam shortened; sleeve slimmed | "head, pale collar lump and a detached polygon below it do not line up; the neck is a gap" |
| r16–r17 | A's trunk widened at the shoulder (r16 got the sign backwards — a real bug, kept) | "everything above the waist looks assembled from loose pieces" |
| r18–r19 | sleeve narrowed, then made the same cloth a shade darker with no ink | 4× crop: the sleeve's ink drew a dark pennant across the chest |
| r20 | all white marks below the chair removed; only beads on the rail and puddles remain | "a dashed white line down his trouser leg … reads as a seam or a scratch" |

Two decisions are worth stating plainly, because they were not fixes:

- **The far arm was removed rather than repaired.** An arm on the body's far side cannot have its own
  silhouette at 3.6 px/cm; it can only be a second shape of a different value next to the coat. In
  profile it is hidden by the body. A figure with one drawn arm is the honest drawing.
- **The heel lift was reverted.** It was a true idea at the wrong scale: 1.5 cm is five pixels against
  the darker floor shadow. Direction of travel stays a guess a reader has to make, and the frame says
  so instead of pretending.

## §7 What the readers rejected, and what happened to it

Two claims were under test in every round. Their histories are not the same, and the difference is the
most useful thing in this file.

**"The carried object is a chair" — won, then held.** It failed twice for a reason that was diagnosable:
the object was drawn as an *outline over the bright opening*, so the carrier's dark coat showed through
every gap and the silhouette said "a hole with a border" — window sash, picture frame, scaffolding. The
fix that worked (r4–r7) was not a new shape but two facts about furniture: an opaque mass in front of
the body, and a back that rises **above** the rail the hands grip. Both r5-era readers then named it a
chair or a stool without effort, and both r12 readers named it a chair at first glance.

**"The open hand makes room" — lost, three times, and then removed from the claim column.** Four
successive hand shapes were tried: palm to the viewer ("stop"), edge-on reaching ("holding the door"),
palm-up at hip height ("hand it over"), palm-up at chest height ("still level with the chair"). Each
was a better drawing than the last and none settled the question. The reason is structural, not a
matter of one more nudge: **a hand held in the middle of a picture, at any height, next to an object
being carried, has two readings that are equally grammatical** — offering the way, and asking for the
thing. The frame does not contain the information that would separate them, and a viewer has no
context to supply it. What this section claimed next, in the original file, was that the frame settles
the yield by position — one figure inside the opening, one a stride back, an empty gap on the
carrier's line. **The r32 reads disproved the last clause:** reader-g measured the space between the
two bodies at y=420 ("lit floor to x=214, then door jamb/door from x=215 to x=267, then a 2px pale
strip… then grey wall x=271–306") and concluded there is "no continuous strip of floor colour that a
person could be seen to walk through". Position separates the figures; it does not stage a trade,
because the space between them is architecture, not ground. The correction is kept here rather than
the original claim.

Two further reader complaints were fixed rather than argued with: the "pale wedge" behind A (deleted,
r9–r11) and the "assembled from loose pieces" upper body (a real geometry bug — the neck was a 7 cm
hole and the shoulders were narrower than the hips; r15–r19).

## §8 What is still not claimed

The picture does not reliably say *which way* B is walking, *what* the offering hand would be doing if
B stopped, or *that* it has just rained rather than is raining. Each is stated as an open guess in the
`Where the author's description would have to be true` sections of the reader reports, and no text in
this slice asserts otherwise. The rain in particular is now carried only by the tapered streaks inside
the bright opening and by water lying on the boards; every white mark that had to sit on dark cloth was
removed, because at 3.6 px/cm a white dash on near-black reads as a scratch before it reads as water.

## §9 The round that stopped fixing the hand (r26 → r32)

The supervisor's note on r26 was, in one line: the two people look like they stopped to meet each
other, and the fix worth making is not a finger. That matched the cold reads: reader-g on r26 could
not answer "who makes room" at all, and gave the reason as geometry —

> "the lit opening runs x≈8 to x≈214 and the dark figure's coat fills it at every height I sampled…
> I would need to see a clear gap of lit floor between one figure and a door edge."

There was no such gap, and not because B was too wide. The room side of the doorway was one flat dark
value from the jamb to the paper's edge. **The picture contained no light outside the opening, so it
could not contain a cleared place.** Four rounds of hand shapes had been arguing with a frame in which
the brief's noun did not exist.

What was changed, in order, each with the reason at the line:

| rev | change | why |
|---|---|---|
| r26 | A's back heel 5 cm off the boards; puddles and sheen moved into the 20 px board band | the cue had been 5 px and invisible; the "wet floor" had been painted on the wall |
| r27 | A 7 cm further back, boots unmoved | the lean had to be larger than the tolerance of the eye |
| r28 | doorway light rakes the room wall and spills on the boards; knob RESTORED; A's sole calmed | the space between the figures needed to be a shape; the hand had been closing on a bare edge since r25 while the report went on measuring a knob that was not drawn |
| r30 (tried, reverted) | A's near boot turned out of the doorway | it rendered as a shapeless lump at 5×; reverted rather than shipped |
| r31 | B's shoulders 6 cm ahead of the hips, head 9 cm ahead and lower, longer stride, trailing heel up 4 cm | a vertical body in an opening is *standing in* it, whatever the boots do |
| r31b | the neck bridge rebuilt from shoulder and head, not from the hip | the first r31 build showed a bare square of coat beside the hood on the white outside |
| r32 | the state that all of the above produced | shipped |

Two things this round taught, which the earlier rounds could not:

1. **A report is a claim, not a check.** `build-report.json` had been printing
   `a_finger_tip_reaches_knob_cm: -0.5` for three revisions while `parts_room.py` contained the
   comment that explains the knob and no code that draws it. The number was true of the constants and
   false of the picture. The knob is drawn now, and the 8× crop of the hand over the brass is the
   evidence — not the JSON.
2. **The cheapest legible cue is distance, not articulation.** Readers agreed on "a person holding a
   door open" in every round in which the hand was ON the door; they never agreed on what an open
   palm meant. What nobody had tried was moving the *person* away from the door while the hand stayed
   on it. That is one number, and it is the change the supervisor asked for.

Where the yielded-ground reading now stands is recorded in the reader reports for r32, which are
kept beside this file's evidence. This section states the changes and their reasons, not a verdict
about what a reader with no context sees.

## §10 The two r32 reads, and what is still wrong in the shipped frame

Two independent reader agents, each given only `evidence/r32/artwork.png` (`23a79a85…`) and the same
seven questions — no source, no prose, no other reader's notes — were asked to answer from the pixels.

**What the frame now carries without help.** Reader-e: "A person in a dark hooded coat… carrying a
wooden chair upright against their chest… A second person in a pale long coat stands just outside
that doorway, facing left into the room, one arm reaching out with the hand laid on the open door
leaf." Reader-g, independently: the chair is "unambiguous and clearly lifted… both hands over the
back rail"; one doorway, one floor ("floor values are identical at x=8 and x=450"); rain reads as
"now".

**Corrected on publication: that is not "the brief's sentence in two readers' words."** The nouns
survive both reads — a chair, a doorway, one floor, a hand on the leaf — but the sentence does not.
Reader-e concluded "one arrives with a chair, the other holds the door open for them"; reader-g
concluded two people **passing each other in a narrow gap**, with the dark figure leaving, and
explicitly refused the yield: "I cannot say that from the picture's staging. I can only say it from a
thin gap in the architecture, and that is a different thing." They also split on the pale figure's
stance (stopped vs mid-stride) and on the weather (a guess vs "now"). Before r26 the same question
produced "I could not tell"; after r32 it produces two incompatible stories, which is better evidence
than agreement but is not the same thing as a pass. Compare `evidence/r32/READ-e.md` §1, §3, §4 and
`READ-g.md` §1, §3, §5.

**What the readers do not agree about, and where the file settles it against the author.**

1. **Who is inside is still ambiguous, and both readers resolved it "wrong".** Both placed the pale
   figure *outside* and the dark figure *inside a bright room*; reader-e put this at 70/30 and named
   the reason in as many words: "they are entirely inside the bright field already, which in a
   standard picture would be the lit room and could equally be where they are leaving". The bright
   field is the weather side — the rain streaks are in it — but nothing in the architecture says so
   except the rain. This is the same "architectural, not cosmetic" ambiguity reader-e reported on r24,
   and it has now survived four revisions. Fixing it means giving the opening a readable return face
   (a step down, a wet/dry line, a jamb depth), not a value change. It was NOT fixed here.
2. **The knob and the hinges still read as two fittings on one stile.** Both readers measured it
   independently. Reader-e: "small yellow strips at x217–218 (leaf's left edge, reads as hinge plate)
   while the yellow knob at x≈241 is on the same left stile, which cannot both be true… physically
   impossible." Reader-g, from a gold mask: the fitting is "8×26 px at 241–248, y363–389" and the
   fingers "stop at x≈237–245" while the fitting "projects past them on the far side", so the hand
   reads as "in front of a brass plate". The arithmetic agrees with both. The leaf runs −101 → −87 cm
   = 216 → 267 px; its hinges sit at u 0..0.05 (216–218 px); the knob is at −92.9 cm (245 px) — 29 px
   from the hinge and 22 px from the free edge, i.e. **in the middle of the leaf face**. A doorknob is
   not there.
3. **There is no lit floor between the two people.** Reader-g: the dark figure ends at x=214, the pale
   figure starts at x≈316, and "everything between is door slab (215–267), pale edge (268–269) and
   grey wall. There is no lit floor strip either could be seen to walk in." This is the r28 wall rake
   doing less than it was meant to: it is drawn from the jamb to −76 cm (306 px), but the leaf sits in
   front of its first 51 px at depth 10, so the visible band is ~36 px and reads as the leaf's edge,
   not as floor. The change was in the right direction and is two-thirds covered by the door.
4. **Staging, not shading, is what still blocks "who yields".** Reader-g's diagnosis is the one worth
   keeping: "one figure must be visibly stopped with both feet flat and weight back, and a lit floor
   strip must run between their feet." Reader-e read the same figure as "mid-step, not waiting: her
   left heel is down with the toe lifted". Both are reading the toe-off added in r26 — a cue meant to
   say *yielding* that two readers read as *leaving*. A cue that inverts its own meaning is worse
   than no cue, and it should come out if the frame is opened again.
5. **Smaller, measured, unfixed:** no shoe in the frame casts a shadow (reader-g, by value probe — the
   light stripe at y≈743–744 is a floorboard highlight); two pale-cyan dots at (167,452) and (180,452)
   sit on the lit floor with no streak above them (the chair's water beads, displaced by the r31
   lean); the sill descends 7–9 px from x≈205 to x≈340; and the pure-black 1 px column at x=265 is the
   leaf's ink edge, unbroken floor to head.

### The fix in finding 2 was built, read, and rejected on the readers' evidence

The r33 patch (not published here; it lives in the author's working directory) moved the knob to −88.0 cm (the free stile, 5 px inside the edge
at −87.0), drops it to 99.0 cm so the fingers wrap its top, and turns the hinges from brass into the
leaf's own iron, so the only yellow in the frame is the thing a hand is closed on. It was applied.
r34 = r33 + a second change (finding 4): A's boots turned to point at the doorway and both laid flat
on the boards, the r26 toe-off removed, a lit sole edge and one contact shadow added under each boot.

Two further reader agents, each given only `rejected/r34/artwork.png` (`c24fce10…`), were shown that
frame and asked the same kind of question list (six items, slightly reworded; their headings are in
the two reports) (`rejected/r34/READ-h.md`, `READ-i.md`). What they said decided against shipping it:

- **The grip got worse, not better, in both reads.** Reader-i, at 8x: "the knob is drawn on the door's
  *edge*, not its face, and is clipped by the palm's lower contour instead of being enclosed by it;
  three flat finger ridges never curl… it looks like a hovering yellow dot beside a flat hand."
  Reader-h did not name the hand at all. On r32 the same kind of reader had at least read "her arm
  reaching to the door edge"; on r34 the brass moved into the silhouette and stopped reading as an
  object. Moving a symbol to the right place is not the same as drawing contact.
- **Flat boots did not settle "stopped".** Reader-h still read the pale figure as *mid-stride* ("her
  stride is wide enough that she most likely is not halted"); reader-i read her as stopped but only as
  a pose inference, and both of them found the same new defect: the near boot's dark mass at
  x151–215/y661–734 reads as a lifting shoe, a cast shadow, or a floor patch. Removing the toe-off did
  not remove the walking reading; it moved it to the legs.
- **The blurbs that carry the frame fell over.** Reader-h read the *chair as upside down* and said it
  first read as a ladder at 1x; reader-i could not tell in from out at all. Neither is a new defect of
  r34 — both are in the r32 reads too — but a second no-context round adds no evidence for r32 and the
  r34 frame is measurably weaker on the one element (the grip) it was built to fix.

So **r32 stays the shipped frame**, and the two cold reads of r34 are kept in `rejected/r34/` rather
than thrown away, because they are the evidence for this decision. The r34 source is kept in
`rejected/r34-src/` (`build-door.py`, `door/`, `vendor/`), which rebuilds `c24fce10…` byte for byte;
the shipped `door/` and `build-door.py` beside this file are the r32 source and rebuild `23a79a85…`.
Both were verified after the switch back, from the repository root, from inside this directory, and
from a source-only copy in an empty directory.

**What the round taught, for the next frame rather than this one.** Three separate readers have now
failed to see contact between a hand and the door. The variable they have all named is not the knob's
position but the hand's *shape* — flat ridges, no curl, no shadow under the fingertips. Any future
attempt should draw the wrap first (fingers over the far side of an edge, a shadow under them) and
place the brass last, not the reverse.
**Why stop here.** The supervisor's note on r32 was that the action is established and the slice
should be delivered once it rebuilds from a clean source and its entry point works. Findings 1, 3 and
4 are real, and fixing them is staging/architecture work of the kind that produced r33–r34 — which was
built, read, and was worse. The honest summary, corrected on publication: **the frame carries the
scene and does not settle the courtesy.** One reader gave "holds the door for them" at 70/30; the
other refused it outright and read two people passing. Neither answer is a misreading of a clear
picture — they are two valid readings of one picture, which is the finding. That distinction is the
deliverable, and it is written here rather than left for the next reader to discover.
