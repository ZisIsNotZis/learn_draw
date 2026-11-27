# .scratch/3369-haul — two people carrying a long pale thing down an outside stair

One 640×700 cel picture, built the same way as the doorway frame: cel pieces with one depth each,
`vector_visibility` resolving occlusion, one SVG, one PNG through librsvg. No strokes, no clip paths,
no paint order.

**Entry — from the repository root, one command, no arguments, no browser:**

```bash
.venv/bin/python .scratch/3369-haul/verify.py
```

It rebuilds the shipped frame twice (in place, and from a copy of only `build-haul.py`, `haul/` and
`vendor/` in an empty directory), checks every earlier revision's `build-report.json` against its own
two files, and runs a negative control in which the rasteriser is removed and the build **must** fail.
`REPRODUCTION VERIFIED` / exit 0 only when all of that holds.

That command answers exactly one question — **is the shipped PNG what this source builds?** — and it
cannot answer any other: the artefact it compares is the one under discussion. The claim this slice
exists to publish is a **separate measurement on the shipped PNG**, with its own command:

```bash
.venv/bin/python .scratch/3369-haul/probes/edge_seen.py evidence/r13
```

Run both. `verify.py` passing says the bytes are real; `edge_seen.py` says which edge a reader can see.
A green `verify.py` with nobody reading the pixels would certify a picture nobody has looked at.

What that second command reports, and why it replaced the one that used to be here: it measures, per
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

r13 is the first revision where the hook state is the largest part of **both** grips: A 27% → 45%, B 5%
→ 50%. Read that with the caveat two paragraphs down (the hook is necessary, not sufficient) and with
the blind read of r13, which is the only thing that says whether a person sees it.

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
side. Neither number substitutes for a blind read.

**Some probes in `probes/` are history, not instruments.** There are two kinds, and only the first
is assumed to work:

- **runnable here** — the two commands above, plus `band_below.py`, `measure_r9.py`, `measure_grip_budget.py`,
  `measure_grips.py`, `crop_rail_r9.py`, `hand_crops.py` and `r2-r5/tube.py`. These resolve the slice from
  their own path; none writes into `evidence/`. `measure_grips.py` imports `haul.world`, so it leaves a
  `__pycache__/` unless you set `PYTHONDONTWRITEBYTECODE=1`.
- **historical** — `r9try.py`, `r9pose.py`, `r9shadow.py` and twelve of the thirteen `r2-r5/` scripts.
  They were run in the author's working tree, write into a `look/` directory that is not in this
  repository, and the three `r9*` ones still hard-code `/mnt/d/vibe/learn_draw`: from any other checkout
  they fail, and rewriting their path would imply they run elsewhere. They are kept because the docs
  quote their numbers.


Nothing in the claims above depends on a historical probe being re-runnable. Eight scripts once
hard-coded the author's absolute path and were quietly reading his tree from any other checkout; the
ones meant to run now resolve the slice from `__file__`. An independent docs audit found that this
separation is honest about *which* scripts run but was wrong about what three of them do: `r9try.py`,
`r9pose.py` and `r9shadow.py` do **not** fail from a foreign checkout. They resolve their root from
`__file__`, exit 0, and write their trial builds underneath whatever tree they are in. They are kept as
records, not instruments — running one inside this slice creates `look/r9work/` here.

![the frame](evidence/r13/artwork.png)

## The shipped frame

`evidence/r13/` — SVG `7eb79cb6…`, PNG `07fe8dfc…`, 58,019 B, 640×700, 85 pieces, 2,097 faces, 123
visible depth-resolved paths. Rendered by `vendor/limb.raster` (librsvg-2 → cairo); a browser was
never involved and none is claimed.

**What it shows:** two figures, one on a landing and one two steps down, sharing one long pale load.
**What it does not show, and this is the slice's finding:** a hand whose digits are unambiguously closed
around an edge, and any object contact shadow at the grip. r13 is the first revision where the hook
state (the edge cut by skin, band colour still visible outside it) covers about half of both grips —
A 45%, B 50%, against 27% and 5% on r12. Whether that is *seen* is a separate question: the one blind
read of r13 says no (below), so the number records a change in the drawing and not in what a reader gets
from it.

**r13 makes three changes, all of them named by someone outside the build.** (1) The hand's outline now
spans the width the file has always claimed for it: `wrist_p` 0.45 → 0.95 of `wide`, taking the palm
from 24.7 px to ~34 px along the slab, because three lobes across 24.7 px is a rake and that — not the
lobes — was why no finger ever read. (2) The window sill's value drops 1.55 → 1.16: at 1.55 it rendered
#b6b8b6 as a 146 px bar directly under A's fist, and two independent readers of r11 named that exact
rectangle as the first thing that broke the picture. (3) The rail's colour is fixed: #3c3a36 sat three
units from the riser #3f3d38, so the rail vanished into every riser it crossed, and its lit edge was ten
units from the tread's nosing; it is now #2f2c27, sixteen units clear of both.

**Two cues were tried in the r12 round and MEASURED OUT; they are recorded in the source so nobody
repeats them.** Shortening the fingertips to make band colour show outside them made B worse (band
visible below the hand 56% → 48%). Moving the hand's contact shadow onto the band did the same
(56% → 36%), because the shadow eats exactly the band colour that proves the load continues past the
hand — and the geometry forbids it: the fingertips already reach 4.32 cm of the band's 4.23 cm, so no
surface exists outside the fingers and inside the band for a contact shadow to occupy. Those
percentages are in the units of the throw-away counter that produced them (it puts r12's baseline at
56% where the shipped `probes/band_below.py` puts it at 53%), so take the drops, not the absolute
values. **Contact at the grip is not shown, and at this grip geometry it cannot be shown by either
cue.**

**Readers, counted the same way in every file here:** **25 blind reads of thirteen revisions, by 22 reader
agents.** Eleven cover r0–r4 — three readers read two revisions each (b and c read r0 and r4, g read r2
and r4); **r5 has never been read**, because it was the answer to the r4 reads and not a revision they
judged; eight cover r6–r9; four cover r10–r11 (t and u read r10, x and y read r11); one covers r12 (z);
and one covers r13 (aa), the revision this entry point ships. `readers/` ships thirteen of them verbatim,
`READERS-ON-THE-FRAME.md` indexes all of them, and `NOTES.md` summarises the earlier rounds.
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
from this repository. Their findings are quoted as prose only, never as a measurement. Every other read
in the index holds a PNG that is either shipped in `evidence/` or was frozen with its own report.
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
across the silhouette. It is kept as the r9 record, not as a claim about r13, where A's edge is visible
through the hand in 30% of its columns and cut by skin in 45%.

![A's hand, 8×](hand-notes/handA-8x.png)

Both crops are regenerable from the r9 PNG with `probes/hand_crops.py`. The 49 MB `look/`
working directory is not shipped; the reason for every change it produced is in `NOTES.md`.

## The revisions

Thirteen frames up to r12, plus the one this round added. r1–r4 and r6–r9 each answer a named finding
from a blind read; r0 is the first build; r5 is the answer to r4's reads (never read itself). r10 and r11
were built and read but **not frozen at the time** — that is fixed here: r10 is now `evidence/r10/` (the
exact bytes readers t and u judged) and r11 is `evidence/r11/`. Only r13 is what the source builds; the
rest are kept because reports quote their coordinates and `verify.py` checks each one against its own
report.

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
| `r13` | **the hand reaches the width the file always claimed** (`wrist_p` 0.45 → 0.95, 24.7 → ~34 px along the slab) so three lobes stop being a rake; **the window sill drops 1.55 → 1.16** (it was the second-brightest value in the frame, directly under A's fist, and two r11 readers named it); **the rail's value is fixed** (#3c3a36 → #2f2c27, since it was three units off the riser and disappeared into it) |
`NOTES.md` has the reason for each, `REBUILD.md` the hashes and the run recipe.

## Files

| path | what it is |
|---|---|
| `verify.py` | the entry point: rebuilds and compares, plus a negative control that must fail |
| `build-haul.py` | pieces → `vendor/vector_visibility` → SVG → PNG via librsvg; writes a numeric `build-report.json` |
| `haul/world.py` | paper, joints, depths, the load's spine and its drawn contour, all in centimetres |
| `haul/cel.py`, `haul/figure.py`, `haul/tube.py` | cel builder, shading/clamping, the filleted limb |
| `haul/parts_*.py` | stair and rail, load, A, B, the shared grip |
| `vendor/` | `vector_visibility.py`, `limb.py` copied unmodified; hashes in `vendor/PROVENANCE.md` |
| `readers/{j,k,l,m,n,p,q,r,t,u,x,y,z}/READ.md` | thirteen blind reads of r6–r12, verbatim, one PNG each |
| `study/` | the round's working record: the probes that produced the numbers below the claims, `try_a_brace.py` (the pose variant r12 ports, with its own measurement), `try_grip.py` (the r13 hand variants g0–g13, which is how `wrist_p` was chosen), and `probe_edge_seen.py`, which was promoted to `probes/edge_seen.py`. Builds go under `study/look/` and are not tracked |