# .scratch/3369-haul — two people carrying a long pale thing down an outside stair

**Python setup:** From the repository root, run `scripts/check-env` first (2: no interpreter; 3: missing Python dependencies; both print setup instructions), then return to the directory specified below.

One 640×700 cel picture, built the same way as the doorway frame: cel pieces with one depth each,
`vector_visibility` resolving occlusion, one SVG, one PNG through librsvg. No strokes, no clip paths,
no paint order.

**Entry — from the repository root, one command, no arguments, no browser:**

```bash
.venv/bin/python .scratch/3369-haul/verify.py
```

It rebuilds the shipped frame twice (in place, and from a copy of only `build-haul.py`, `haul/` and
`vendor/` in an empty directory), checks **every** revision's `build-report.json` against its own two
files, and runs a negative control in which the rasteriser is genuinely unavailable and the build
**must** fail. `REPRODUCTION VERIFIED` / exit 0 only when all of that holds.

It answers two questions and no more: **is the shipped PNG what this source builds**, and **does this
source still fail loudly when its rasteriser is missing**. Neither says anything about whether the
picture is any good — the artefact it checks is the one under discussion. The claim this slice exists
to publish is a **separate measurement on the shipped PNG**, with its own command:

```bash
.venv/bin/python .scratch/3369-haul/probes/hand_support.py evidence/r13 evidence/r15
```

Run both. `verify.py` passing says the bytes are real; `hand_support.py` says whether each hand is
*under* the load or lying on its face. A green `verify.py` with nobody reading the pixels would certify
a picture nobody has looked at.

```
r12  hand x106-124 y244-272  on_face 178  supported 115  -> BOTH: on the face and past the edge
     hand x400-426 y357-383  on_face 111  supported 251  -> BOTH
r13  hand x102-124 y244-272  on_face 264  supported 153  -> BOTH
     hand x400-426 y357-383  on_face 288  supported 256  -> BOTH
r14  hand x113-127 y271-289  on_face   0  supported 115  deepest_below +18 px -> UNDER the load
     hand x390-402 y375-399  on_face   0  supported 194  deepest_below +26 px -> UNDER the load
r15  hand x113-127 y271-289  on_face   0  supported 115  deepest_below +18 px -> UNDER the load  (identical)
     hand x390-402 y375-399  on_face   0  supported 194  deepest_below +26 px -> UNDER the load  (identical)
```

`on_face > 0` is the defect: load colour above *and* below the skin, i.e. a hand drawn in front of a
surface. Run over all sixteen revisions (`hand_support.py evidence/r0 … evidence/r15`), **A's hand has it
in every revision from r0 to r13**, 33 to 264 on-face px, and **B's has it from r4 to r13**. B reads
`0 on_face` in r0–r3 — so the accurate claim is not "every hand in every revision" but "every hand a cold
reader was asked about between r6 and r13", which is where the eleven reads live. r14 and r15 are the
first two revisions where **neither** hand has a single on-face pixel, and r15 changed nothing about the
hands — this probe is how that is known rather than asserted.

**Why that probe replaced `edge_seen.py` as the criterion at r14.** `edge_seen` asks whether the slab's
lower edge stroke is cut by skin — a hand hooked OVER the edge. r14 stops drawing that hand: both
carriers hold the load from underneath. Against the new construction `edge_seen` necessarily reads 0
hook and 100% "edge visible" at both grips, which is not a regression, it is the construction. A
criterion that must return 0 on the picture the round was built for cannot judge it. `edge_seen` is
still shipped, still reproduces its r9–r13 numbers, and is still the right probe for r0–r13.

**The r13 record, kept because its numbers are quoted.** What the older criterion reported: it measures, per
column across each grip, against the slab's own drawn edge (`world.contour(u, +1)`, so the probe and the
build cannot disagree about where the edge is), three mutually exclusive states — the edge stroke
running *through* the hand (hand drawn behind the edge: laid on the face), the edge **cut by skin**
with band colour still visible outside it (the hand is in front of the edge: hooked over it, which is
the state that reads as holding), and no edge legible at all. On the shipped r13:

```
grip A: hand columns 20   edge visible 6 (30%)   edge cut by skin 9 (45%)   no edge 5 (25%)
grip B: hand columns 24   edge visible 1 (4%)    edge cut by skin 12 (50%)  no edge 11 (46%)
        skin above the edge 100%/96%, skin below it 70%/92%
```

r13 was the first revision where the hook state was the largest part of **both** grips: A 27% → 45%,
B 5% → 50%. Read that with the caveat two paragraphs down (the hook is necessary, not sufficient) and
with the blind read of r13, which is the only thing that says whether a person sees it. **From r14 on the
same probe reads 0 hook / 100% edge-visible at both grips, because the hand is no longer over the edge;
that number is now a statement about the construction, not a verdict.**

**The probe that used to be published here (`enclosure_test.py` TEST 3) is withdrawn as a criterion.**
It counted rows where pale face sits on both sides of the skin — but the slab runs *along* the row, so
pale is on both sides of any hand anywhere on it, gripping or not; it counts "the load extends past the
hand", which is a function of the hand's width. It moved the wrong way on a better picture (r9 A 14/B 6
→ r10 A 13/B 14). The script is still in `probes/` because several documents quote its numbers, and its
own header now says what it cannot decide. **Do not use it to judge a fix.**

A caution about the state counts: "edge visible" rose from 17% to ~50% between r9 and r11, but that is
not by itself a grip improvement — a hand whose outline carries finger lobes shows the edge in the notch
between two fingers, which is why the *hook* state (edge cut by skin) is the one to move and it got
worse at B (25% → 5%). The band-below-hand measure in `REBUILD.md` says the same thing from the other
side. Neither number substitutes for a blind read.

**Some probes in `probes/` are history, not instruments.** There are two kinds, and only the first
is assumed to work:

- **runnable here** — the two commands above, plus `hand_support.py`, `band_below.py`, `edge_seen.py`,
  `enclosure_test.py`, `measure_r9.py`, `measure_grip_budget.py`, `measure_grips.py`, `crop_rail_r9.py`,
  `hand_crops.py` and `r2-r5/tube.py`. These resolve the slice from their own path. One of them writes
  into the revision directory you point it at: `measure_grips.py` drops a `grip-measure.json` there
  (including in `evidence/rN/`), so point it at a copy. `measure_grips.py` and `edge_seen.py` import
  `haul.world`, so they leave a `__pycache__/` unless you set `PYTHONDONTWRITEBYTECODE=1`.
- **historical** — `r9try.py`, `r9pose.py`, `r9shadow.py` and twelve of the thirteen `r2-r5/` scripts
  (`r2-r5/tube.py` is the one that is runnable). Two of those twelve — `look_more.py` and `look_r2.py` —
  exit 0 from the slice root and write seven PNGs into `look/`, so "historical" is not a synonym for
  "fails"; `probes/README.md` now gives the measured exit code per script and per working directory.
  They were run in the author's working tree and write into a `look/` directory that is not in this
  repository, so they are kept because the docs quote their numbers, not as instruments. **The three
  `r9*` ones are the exception to `__file__`-relative roots and this document said the opposite until
  r14:** each sets `ROOT` to the original absolute checkout path literally (`r9try.py:29`, `r9pose.py:31`,
  `r9shadow.py:32`), so from any other checkout they read *the author's* tree, exit 0, and write their
  trial builds under it — `look/r9work/<name>/` there, not here. That is the failure mode the rest of
  this list exists to prevent, and it is why they are marked historical.

![the frame](evidence/r15/artwork.png)

## The shipped frame

`evidence/r15/` — SVG `cd48f420…`, PNG `862932ea…`, 55,605 B, 640×700, 82 pieces, 2,052 faces, 118
visible depth-resolved paths. Rendered by `vendor/limb.raster` (librsvg-2 → cairo); a browser was
never involved and none is claimed.

**What it shows:** two figures, one on a landing and one two steps down, sharing one long pale load,
held from underneath by both hands. **What the r0–r13 archive shows, and this is the slice's
finding:** every hand a cold reader was asked about from r6 to r13 had load colour above it and below it —
a hand drawn in front of a surface. (Measured across all sixteen revisions: A's hand has that signature in
r0–r13, B's in r4–r13; B happens to read clean in r0–r3, which nobody read for this.) `probes/hand_support.py` measures **0 on-face / 115 supported** at A and **0 / 194**
at B, against 264/153 and 288/256 in r13. That change was made in r14 and is the first one aimed at the
thing readers kept naming; r15 leaves it alone, and the probe reads the same on both revisions.

**r14 makes four changes to the hands, and the first is the one that matters.** (1) The hand is drawn
**under** the load: fingertips on the side band 1.2 cm past the drawn edge, palm hanging past the outer
silhouette so 8 px of skin sit against background with the object resting on it. The old hook is kept in
the source (`hand_hook`) because its failure is the reason this changed. (2) A whole arm reaches each
hand; before, the sleeve stopped short and the hand read as stuck to the load. (3) A's body moves behind
the slab so that arm can pass in front of it, and the trunk counter-leans −12.3°. (4) A's grip station
moves inboard so there is something under the hand.

**What r14 costs, measured.** Visible skin per hand falls from 417 px to **115** at A and 544 to **194**
at B. Part of that is correct — an object resting on a hand hides most of it — but 115 px is a small
shape at 1:1, and at 3× the left hand reads as a short brown wedge emerging from the sleeve rather than
as fingers curled under a slab. The other weak join is the sleeve: at A it ends where the arm crosses the
load's lower edge, so the cuff-to-hand transition is a straight cut.

**What the blind read of r14 said, and what r15 therefore changed.** The r14 read (reader `a`) reported
the left grip reading correctly — the slab's end crosses the shoulder and the near hand meets the lower
edge, so it supports rather than grips — and found the right shoulder in contact within 0–2 px. It named
*two* other defects, and r15 fixes exactly those, changing no hand:

1. **The load appeared to rest on the newel post.** At x 404–434 the slab's underside passed 1–3 px above
   the pale cap while the bar's end stopped at x 434, so the picture offered the post as the support and
   B's hand as decoration beside it. The newel's top is now 8 cm lower (`parts_stair.CAP_DROP`), measured
   as a 20 px drop of the cap's lit tone (y 400–401 → 420–422) with the slab's band bottom unmoved at
   y 382–385.
2. **A dark lump sat on the load's top face** at x 378–396 / y 308–315. The read guessed it might be
   the far hand or forearm "but at 1:1 it reads as a knot or shadow, not a hand", so it could not confirm
   the right figure has two hands on the load. The lump is B's far-sleeve cap, printed on the slab; that
   tone is now **0 px** on r15.

**What r15 does not fix, and both reads say so:** the load's right end overhangs. The r14 read measured
the free run from x 434 (~28 px); the r15 read measures it from x 404 (~58 px) and identifies what is
under it as a flat `(74,78,74)` patch with no bright edge — shadow on floor. The two figures disagree on
the start column, so the honest statement is the one both support: **there is a free end with nothing
but shadow under it, somewhere between 28 and 58 px of it.** It follows from moving B's grip inboard in
r14, and it is a composition problem, not a hand problem. r15 does not pretend to have solved it, and
the two rail posts 2–3 px under the load are the same class of defect.

**The r13 record, whose numbers are quoted elsewhere.** r13 widened the hand to the width its own source
had always claimed (`wrist_p` 0.45 → 0.95, 24.7 → ~34 px) and fixed two values: the sill 1.55 → 1.16 #b6b8b6
under A's fist, and the rail #3c3a36 → #2f2c27 which had sat three units from the riser.

## Three numbers that were wrong in this file, and what replaced them

An independent review of this commit re-measured the prose. Kept in place rather than quietly edited,
because the wrong versions were quoted in three documents:

1. **"a 146 px bar"** for the pre-fix sill. No rendering of it is 146 px: the tone occupies x 104–124 in
   r11 (95 px of #b6b8b6) and x 109–124 in r12 (68 px), and its authored path is 22.7 / 18.5 px. The
   sentence mixed the authored width with the visible run; the visible bar is ~21–23 px long.
2. **"two r11 readers named it the first thing that broke the picture."** No r11 reader named the bar.
   **m** (r7) and **n** (r8) did, with coordinates and the colour; **z** (r12) named it only as "I cannot
   explain"; y named a *different* patch (x93–107), which is the load's own end face.
3. **"second-brightest value" / "two units off" / "sixteen to nineteen below the wall".** Measured on
   the PNGs: #b6b8b6 is fourth brightest among tones over 50 px in r12 (623, 620, 591, 548) and third
   among the flat fills; the distance to the load's side face is 2/10/24 per channel, not "two units";
   the rail sits 46–54 below the wall (93,98,92) and 16–17 below the riser, and the "sixteen to
   nineteen" was the riser gap read as a wall gap. Every number in this section is a pixel count on the
   shipped PNGs and re-runnable with a three-line colour mask; the tones are printed above.

**Two cues were tried in the r12 round and MEASURED OUT; they are recorded in the source so nobody
repeats them.** Shortening the fingertips to make band colour show outside them made B worse (band
visible below the hand 56% → 48%). Moving the hand's contact shadow onto the band did the same
(56% → 36%), because the shadow eats exactly the band colour that proves the load continues past the
hand — and the geometry forbids it: the fingertips already reach 4.32 cm of the band's 4.23 cm, so no
surface exists outside the fingers and inside the band for a contact shadow to occupy. Those
percentages are in the units of the throw-away counter that produced them (it puts r12's baseline at
56% where the shipped `probes/band_below.py` puts it at 53%), so take the drops, not the absolute
values. **At the hook grip neither cue could show contact.** r14 sidesteps both: the hand is under the
object, so contact is drawn as occlusion — the load's own silhouette ends on skin — rather than as band
colour surviving outside it.

**Readers, counted the same way in every file here:** **25 blind reads of thirteen revisions, by 22 reader
agents.** Eleven cover r0–r4 — three readers read two revisions each (b and c read r0 and r4, g read r2
and r4); **r5 has never been read**, because it was the answer to the r4 reads and not a revision they
judged; eight cover r6–r9; four cover r10–r11 (t and u read r10, x and y read r11); one covers r12 (z);
and one covers r13 (aa). `readers/` ships **fourteen** reports verbatim (j, k, l, m, n, p, q, r, t, u,
x, y, z and aa — there is no `o`), `READERS-ON-THE-FRAME.md` indexes them, and `NOTES.md` summarises the
earlier rounds. **r14 and r15 are not in that count**: each was sent to one blind reader whose report
is filed under the reader's own `.scratch/` directory, not copied in here. Both are delivered. The r14
read is `evidence/r14/READ.md` and is quoted above; the r15 read is
`evidence/r15/READ.md` and is summarised in the next paragraph.

**What the r15 read says, and what it costs this revision.** It confirms the two things the frame needs
to be doing: the weight is borne by a body, not by furniture (**left** the load's underside and the navy
coat's top are 0–3 px apart with true zero-gap columns at x 78 and x 102; **right** 0–3 px over
x 326–362), and it reads **HEAVY**. It also confirms the hands are not the load path: the left hand is
"steadying/bracing … too small and too edge-adjacent to be carrying", the right "fingers are against the
lower edge". That is the outcome r14's change was built for: through r6–r13 the reads said *nobody holds
it* and could not say what did; this read says what does — the shoulders — and calls the load heavy.
It does not say the hands grip, and nothing in this revision claims they do.

It also finds **the newel fix incomplete, and that is a real defect**: the load's underside sits 2–3 px
above the other two rail posts (x 191–199, top y 347–351; x 258–266, top y 377–380), with tones
(61,59,54) / (53,51,48) in the gap that are within ~14 levels of the post fill — so "the gap does not
read as a gap. This is what could turn 'carried' into 'resting'". Measured here: those gaps contain 0
background rows at every column, i.e. the posts are separated from the load by outline-plus-shadow
tones, not by visible air. r15 lowered the *newel* because the r14 read named it; it did not touch these
two, and they were already like this in r13. **So r15 removes one false support and leaves two.**

And the overhang is wider than the r14 read estimated: this reader measures the free end at x 404–462
(~58 px) over a flat `(74,78,74)` patch with no bright edge of its own, i.e. shadow on floor, not a
support. The two reads disagree on where the free run begins (x 434 vs x 404) and agree on what is
under it, so quote the range.

**r12 has one read (z), and it is the round's bad news:** z called the two grips asymmetric and neither
one *under* the load, and placed the lower hand's wrist at x 395–405 so the hand presses sideways rather
than upward.

**r13 has one read (aa), and it is not the news the numbers predicted.** The geometry moved a lot — the
hook state is now the largest of the three at both grips — and aa still wrote "neither hand grips": the
left fist lies on the pad's face and the pad's end disappears under the coat cuff, not under the fingers.
It rated the load HEAVY 0.6 from the lower figure's stance only, and named the **left grip x103–122
y244–272** as the single weakest element. That corner is the one r (r9), t (r10), u (r10) and z (r12)
have each named in their own words — and v and w too, though their PNG cannot be re-derived. So r13 buys
geometry and does not buy a read, and that is the honest summary of the round. aa's one refutable
claim (a pale patch at x≈490) is corrected in `readers/aa/EDITOR-NOTE.md`: the pad ends at x462 and that
rectangle is pure background; the finding it supported survives because the pad *is* above and below the
hand, which is what a hand in front of an edge looks like.

One traceability defect, stated rather than hidden: readers **v and w** judged a 57,423-byte PNG
(`7e4a5452…`) produced by `study/try_a_brace.py` variant `a1`. That build was never frozen into
`evidence/` and its output directory no longer holds the PNG, so those two reads cannot be re-derived
from this repository. Their findings are quoted as prose only, never as a measurement. Four reads in
this tree are **not** rN evidence and are not part of the index: **s1, s2 and s3** each reported on a
360×300 PNG (`d8886d5b…`) that no revision shipped — every revision is 640×700 — so their analyses of a
single hand and object belong to an unidentified frame, not to this archive. The eleven pre-r6 reads
still exist only as prose in `NOTES.md`. Two further notes on the archive:
`readers/` ships the reports but **not** the PNGs each reader staged, so their crops cannot be re-derived
from this repository — only the revision PNGs can; and `.scratch/3369-reader-ab/r.png` is r13's exact PNG
with no report, which is why "the index is the whole index" is a claim about the *index*, not about who
read what.
One distinction that matters for how much the count is worth: **the r6–r9 eight were each asked whether
a hand encloses the edge, and all eight said no with measurements.** The earlier eleven were asked about
material, the stair and who stands where; three of them (h on r3, b on r4, and partly a on r0) measured
the same grip failure without being asked, the others never put the question. "Eight asked and eight
said no" is the reproducible claim; the whole count is the size of the archive, not a vote. The four
reads of r10–r11 were asked the same grip question again, and all four still said no — including both
readers of the shipped r11, who described the load as visible on both sides of each hand.
The crop below is from r9, where the failure was at its plainest: at y=262 the load's side band occupies
x 95–98, A's skin runs x 101–119, and the load's face resumes at x 122 and continues to the far end —
pale on both sides of the hand, which is only possible if the hand is drawn on the face rather than
across the silhouette. It is kept as the r9 record, not as a claim about the shipped frame, where the
hand is under the object and the edge is untouched by skin at all.

![A's hand, 8×](hand-notes/handA-8x.png)

Both crops are regenerable from the r9 PNG with `probes/hand_crops.py`. The 49 MB `look/`
working directory is not shipped; the reason for every change it produced is in `NOTES.md`.

## The revisions

Sixteen frames. r1–r4, r6–r9 and r14–r15 each answer a named finding from a blind read; r0 is the first
build; r5 is the answer to r4's reads (never read itself). r10 and r11 were built and read but **not frozen
at the time** — that is fixed here: r10 is now `evidence/r10/` (the exact bytes readers t and u judged) and
r11 is `evidence/r11/`. Only r15 is what the source builds; the rest are kept because reports quote their
coordinates and `verify.py` checks each one against its own report.

| dir | what it was |
|---|---|
| `r0`–`r3` | first build → far hands deleted, collars reseated, sleeve leak fixed, real knee joints and a pinched/bulged load |
| `r4` | visible side band on the load's lower edge (thickness) |
| `r5` | the landing's mass — the one structural hole a reader could measure |
| `r6` | grip rewritten as one shared hook; each arm solved to the solved wrist |
| `r7` | hand datums derived from the load's *drawn* edge (`world.contour`); droop windowed between the grips |
| `r8` | `TIP_BANDS` 1.55 → 1.02 — no fingertip over bare background |
| `r9` | `SAG` 12 → 15 cm; B's hip 8 cm toward the load so the trunk counter-leans (−7.7°) |
| `r10` | hand silhouette rebuilt as one lobed outline with a narrowing wrist (the fingers had been drawn at 0.0 px² visible); B's brace deepened; the load's wall shadow added |
| `r11` | the mitt became a hand-shaped outline with three lobes in the silhouette, plus a ground shadow under each carrier; A's shoulder and knee nudged |
| `r12` | **A braces** (trunk lean −0.5° → −8.5°, hip 6 cm lower, front knee further forward, hand unmoved); **B's knuckles move to mid-band** so the pale notch between the finger lobes shows. Two other cues were measured out and reverted — see "The shipped frame" |
| `r13` | **the hand reaches the width the file always claimed** (`wrist_p` 0.45 → 0.95, 24.7 → ~34 px along the slab) so three lobes stop being a rake; **the window sill drops 1.55 → 1.16** (it rendered #b6b8b6 under A's fist — named by m and n, not by the r11 readers); **the rail's value is fixed** (#3c3a36 → #2f2c27, three units off the riser) |
| `r14` | **the hand goes under the load** (`hand_hook` → `hand_under`): fingertips on the band, palm past the outer silhouette, 8 px of skin against background with the object resting on it; a whole arm reaches; A's body behind the slab, lean −12.3°. One blind read (`a`) |
| `r15` | **the two false supports come out, and no hand moves**: the newel's top drops 8 cm (the r14 read saw the load's underside 1–3 px above its cap) and B's far-sleeve cap leaves the load's top face (31 px of #3d3128 → 0). Bytes differ from r14 in 349 px; `hand_support.py` reads identically |
`NOTES.md` has the reason for each, `REBUILD.md` the hashes and the run recipe.

## Files

| path | what it is |
|---|---|
| `verify.py` | the entry point: rebuilds and compares, plus a negative control in which the rasteriser is really absent and the build must fail |
| `probes/hand_support.py` | **the criterion since r14**: on the face vs supported, per hand, on a shipped PNG |
| `build-haul.py` | pieces → `vendor/vector_visibility` → SVG → PNG via librsvg; writes a numeric `build-report.json` |
| `haul/world.py` | paper, joints, depths, the load's spine and its drawn contour, all in centimetres |
| `haul/cel.py`, `haul/figure.py`, `haul/tube.py` | cel builder, shading/clamping, the filleted limb |
| `haul/parts_*.py` | stair and rail, load, A, B, the shared grip |
| `vendor/` | `vector_visibility.py`, `limb.py` copied unmodified; hashes in `vendor/PROVENANCE.md` |
| `readers/{j,k,l,m,n,p,q,r,t,u,x,y,z,aa}/READ.md` | fourteen blind reads of r6–r13, verbatim; each hashes the PNG it read at the top of the report, and the reports ship **without** their crops |
| `study/` | the round's working record: the probes that produced the numbers below the claims, `try_a_brace.py` (the pose variant r12 ports, with its own measurement), `try_grip.py` (the r13 hand variants g0–g13, which is how `wrist_p` was chosen), and `probe_edge_seen.py`, which was promoted to `probes/edge_seen.py`. Builds go under `study/look/` and are not tracked |