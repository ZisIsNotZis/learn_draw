# 0_ROADMAP — the milestones and the promises they carry, the gates, the workpackage contract, where the project stands, and the next entry

This file owns *when* and *what is promised*. What good means is `2_GOAL.md`; why the work matters is
`1_PROBLEM.md`; the rules that bind every milestone are `3_REQUIREMENT.md`; who does what is
`4_USECASE.md`. A milestone is a user-perceivable artwork or a newly demonstrated visual capability —
never an engine, a test suite or a document — and it is current, reviewable and ready for the person's
judgement when it is called done. After each delivery, dependent work stops at the person's feedback
gate.

# EXPLICIT

**The bar for the current advance is "a full image".** His direction is to continue directly from the
body image that works, up to a whole figure, with the supervision of the build left to the drawing
agent — *"self-supervise (again, not you, that agent)"* — and with no return to the object studies
first.

**The 2026-10-27 direction: proceed.** *"Proceed strictly according to AGENTS.md in your system prompt
with goal in your mind. Redo roadmap if needed (I didn't check)."* The route is handed to the manager
and no verdict on the figure is given. That is not a pause, and it is not acceptance: the figure's
judgement remains his alone, and the advance that prepares the next revision does not wait for it.

# CONFIRMED

**The advance's order was agreed:** the object studies, then the articulated composition, then the
sealed reference-free drawing, then the integrated delivery, then his disposition. The object studies
are suspended at his direction (below), and the figure advance he asked for is a step of that same
road. The later milestones keep their promises; they are not renumbered to absorb the figure.

# INFERRED

## What the person's judgement is, and is not

The person judges; nothing else does. A metric, a self-review and an agent reviewer each produce
evidence; none of them produces a verdict of his, and no internal check is ever represented as his
judgement. A picture whose own review rejects it is not put in front of him, and a repair run neither
awards a verdict of his nor lowers a threshold to make a repair pass.

## A self-review is not a milestone gate

The figure package wrote its own accept line (`A-full-figure-v1/ACCEPT.md`, terms T1–T7) before its
build, and that was the right discipline for construction. It is not the gate. The milestone gate is
`2_GOAL.md`'s six-axis rubric, scored by two independent sighted reviewers on the 1:1 image, because a
term the author writes and clears at his own bar can be honest and still miss what a reader sees. The
previous "T6 cleared" was exactly that: an author's list that emptied at round 28, and an independent
pair then found the figure not seated, one-armed and background-deleted. A term is a craft instrument;
the rubric and the person are the verdict.

## How his delegation of the drawing judgement is bounded

His permission to self-supervise is a permission about craft, not about identity: the self-review of a
full image is written as a line of terms **before** the build, the terms are decidable by observation,
and a term that changes *what the figure is, where it is, or what it wears* is not cleared by moving the
term — it is cleared by changing the drawing. The self-review is never the author's opinion of the
author's own work: the picture still goes to a fresh-context reader, and a defect with no honest
mechanical signature is reported upward as a contract problem, never absorbed by weakening a test.

## Milestone path

### R1 — The whole figure (current advance)

R1's visible promise is one artwork: the reference's girl, whole, in her own 1024² frame. The object
studies (R1a) are suspended at the person's direction; the articulated composition (R1b) remains as the
original-composition study, but the reference-composition half of it is now delivered by R1c.

#### R1c — The whole figure, drawn — current

**Visible work:** one image, `A-full-figure-v2`, the same girl in the reference's frame, built from the
project's own parts by the project's own depth engine. It starts from `A-full-figure-v1`, which is
structurally whole — 31 objects, 57 parts, every one declared, every visible cut computed — and it
carries the drawing that the two independent reviewers of v1 found missing.

**What the v1 review pair found, and what R1c must make untrue** (records:
`.scratch/35-r1-articulated-study/evidence/reviews-r1c/`; vector A3 / B3–4 / C2–3 / D0–3 / E4–5 /
F1–3, with D and F contested):

1. **It does not read as seated.** The torso drops into a symmetrical bell; the dark mass sits detached
   at the left instead of across the lap. This is the largest single defect and it is identity-level.
2. **The hand is a mitten** at ~(845, 820): no fingers, no wrist, a circular blob at its top.
3. **The viewer-left shoulder/arm does not read as attached**; bow, sleeve, hair and torso collide at
   ~(585, 500).
4. **The background's composition is deleted**: the sweeping mint wave, the teal field and the floating
   ribbons are flat angular blocks; the mid-frame motion is gone.
5. **The face is wide-eyed and frontal** where the reference is shy and downcast; the eyes read as flat
   pink discs with specks, without lash weight or lid.
6. **The drawing is unstroked.** Most shapes are flat fills with no contour; the picture reads as
   stickers rather than as a drawing (`P13`, `P11`). The hair is two flat curtains with a square-cut
   streamer; the skirt is panels with straight fold lines.

**Method and transfer:** stroke the shape already owned before inventing a new one (`P13`); a hint that
does not fit the mental model is an upstream error (`invariant 3`), not a stroke to move. Build the
seated lower mass as a lap plane with the skirt crossing it and the navy underlayer carried beneath, not
as a separate polygon. Build the hand as a palm with finger masses and a thumb; build the left arm as an
arm from the sleeve, not as a gap to be covered. Re-cut the eyes as a lid, a lash, an iris under the
lid, a pupil and a catchlight, with the near/far sizes the three-quarter head already has. Background
from the observed masses: one sweeping mint wave whose boundary is a curve, the teal ground, and the
ribbon tails that cross it. Every shape stays a generator with at most about four landmarks; the
reference seeds the landmarks and is closed; depth decides visibility.

**Independent gates:** the six-axis rubric, two independent sighted reviewers on the 1:1 image, targets
A≥4, B≥4, C≥4, D≥4, E≥4, F≥4, the whole vector, no axis contested at Δ≥2 left unresolved; each
reviewer's biggest-defect field naming craft, not identity; the build deterministic, the suite green,
the manifest verified, no image read, and the similarity alarm measured if its optional dependencies are
present, or recorded as unavailable with the reason (it is a secondary alarm, never a gate). Then the
person's judgement.

**Scope/non-goals:** one figure, one frame. No new engine, no pose set, no reference-free task, no
baseline promotion, no metric tuning, no hand-typed station table, no change to another package's
bytes.

**Exit:** the vector at target on two independent reviews, alarms green, and the 1:1 image presented to
the person with what is done and what is not. That is a `need_user_review` milestone: the work that
does not depend on his eye continues, but the R1c advance closes only on his verdict.

**Risk/alternative:** the seated lower mass is the structural risk. Two distinct lower-mass hypotheses
are the limit; if both fail the seated read, the evidence is preserved and the gate is reported
unresolved rather than re-labelled. The hand has the same limit, and the earlier hand studies are the
record of two failed routes. A contested axis is settled by construction and a further review, never by
averaging.

**Status:** v1 reviewed by two independent sighted reviewers (records above). v2 is the advance. No art
verdict is claimed for v1, and none will be claimed for v2 by its author.

#### R1a — Object studies — suspended at the person's direction

**Visible work:** two images, each one object filling its frame — (A) the bow alone, imitating only the
reference's observed bow, with no torso/sleeve/hair/collar claim; (B) an original reference-free
hand-with-dish, with no head/torso/shoulder-join/arm-connection claim and no panel sheet.

**Method and transfer:** computed geometry from relations and vocabulary rather than hand-typed
contours; no author-specified visibility cuts, so depth decides; every mechanism claim carries a test
that fails when the mechanism is removed; the reference seeds A's parameters and is then closed.

**Independent gates:** per study, construction/attachment, physical geometry and depth visibility,
drawing/art, and object cohesion each judged separately on the actual image.

**User sees:** each study as a real authored image with its own independent verdicts, at its own
presentation — never a sheet, never a caption standing in for the picture.

**Scope/non-goals:** one object per image; no figure composition, no captions, no panel set, no sealed
heldout read, no metric tuning, no baseline promotion.

**Risk/alternative:** revise the construction hypothesis inside the study's finite budget; at two failed
hypotheses, preserve the evidence and report unresolved rather than lower an acceptance question. That
budget is spent; the suspension itself is the person's direction, above.

**Exit (unweakened, unmet):** both studies' four questions pass on one frozen revision each; a
reference-free study reproduces reference-free; one manifest binds each revision; each study is
presented for the person's judgement.

**Where it stands:** parked, not deleted. The bow's third image verdict failed on the reading — a knot
of abutting capsules rather than a strip that threads, junctions that stack rather than occlude — after
every mechanical class its reviews named was cured. A fourth attempt's **only** variable is the wrap's
route: how the one strip is walked so it threads through the knot and every junction crosses with one
piece in front of the other. Its tuning (widths, tone, palette, crease counts, stroke weight,
tessellation) is not a variable, and an attempt that changes anything else is refused as the next
thing.

The hand's fourth verdict found no depicted grip: an underside-only contact is by construction always
behind the plate, so the picture shows a dish in front of a bundle of straps. The rim-wrap experiment
that followed puts one digit pressing the dish's inner surface over the near rim and meets its measured
floor — 3527 px of mixed-order crossing against a floor of 2175, no rear contour broken — and the
reviewer still sees a pasted-on tab. The reason is stated and it is the working hypothesis: a crossing
reads as a wrap only where a **crest** above the rim's top edge, an **overshoot** of the pad past the
rim's inner corner, the **two-term order** and a **press** at the junction are visible at once, and the
rim-wrap has the second alone. The package that would build all four is cut and unlaunched; the floor,
the mixed-order rule and the joint route do not move for it.

Nothing here resumes until the person says so. The two studies' contracts — their canvases, artefacts
and acceptance — are `.scratch/35-r1-articulated-study/work/r1a-object-study-contracts.md`, and their
verdicts, the hypothesis and the cut package are records: `.scratch/35-r1-articulated-study/evidence/reviews-r1a/` and
`.scratch/35-r1-articulated-study/work/r1a-method-hypothesis.md` and `.scratch/35-r1-articulated-study/work/wave16-contracts.md`.

#### R1b — Articulated composition (deferred, not deleted)

**Visible work:** complementary actual images — (A) only the reference's perceptible
shoulder/upper-torso clothing and composition, with no hand/pose claim; (B) an original small clothed
upper-body bent arm/hand/prop interaction, with a meaningful variation and a labelled awkward control.
Not pose imitation; no vendor character reuse.

**Method and transfer:** abstract vendor construction semantics only; build the original B on actual
support and world binding and let project depth decide visibility; imitate only what is observed in the
reference. No matching pose photo is required for B, and B is not pose imitation or vendor character
reuse.

**Independent gates:** observed-part correspondence and visual art review; construction, hand-contact,
attachment and physical intersection; actual support and depth visibility; reference-absent
deterministic reproduction; heldout compatibility and distinctness; the person judges the actual
deliverables.

**User sees:** A and B as real authored images — not code, not parameter tables — including B's
baseline, variation and control; the heldout image only after its own gates. Each carries a distinct,
honest learning claim.

**Dependencies and reuse:** the current support/depth architecture and semantic primitives. World and
support mapping must be implemented rather than tagged, and no inferred 3D truth, no old figure
scaffold and no claim on old S1a readability or transfer may be carried in.

**Scope/non-goals:** bounded studies, not full anatomy, a finished portrait or infrastructure work; no
fabricated reference observation, no pixel tracing, no baseline promotion without its own gate.

**Exit:** A visibly imitates only observed features; B is an intentional readable original with a
meaningful variation and a control; support binding, attachment, contact, collision and depth each pass
separately; visual review and reproduction pass; evidence hashes bind one revision; then present and
pause.

**Risk/alternative:** if the hand and its contact stay unreadable or the geometry fails, revise the
representation inside the two-hypothesis budget; preserve the control and the evidence, and never hide
an intersection, invent an observation, drop A or B, or lower readability. At the limit, stop and report
the unresolved gates.

**Contracts:** `.scratch/35-r1-articulated-study/spec.md` and the public two-track freeze
`.scratch/35-r1-articulated-study/work/task-freeze.md`. The freeze's revision is pending independent
review and integrator approval; that is not art acceptance.

**Status:** its reference-composition half is absorbed by R1c; the original-composition half (B) has
not started, and no R1c result substitutes for B's conditions.

**Adjacent slice, not R1b's exit:** `.scratch/3279-original/` holds two reference-free originals from
one builder (`out/plate1.png`, `out/plate2.png`) whose stories read on an outsider's receipt, with a
read-only gate (`python3 verify.py`) and a byte-identical rebuild from a clean checkout. It answers the
`PROJECTS.md` acceptance line for this repository and nothing above: no reference-absent reproduction of
R1b's figure, no sealed held-out brief, one pose per plate, no R2 variation. Its own scope statement is
`.scratch/3279-original/CANDIDATE.md`.

**Second adjacent slice, not R1b's exit:** `.scratch/3283-seated/` holds one original seated picture
("Threading the needle") built from a solved skeleton in a profile drawing plane, with a W4-rules-off
control, a bound comparison and a gate that recomputes that comparison from the shipped bytes and
also requires the shipped PNG to be exactly the shipped SVG rendered
(`.venv/bin/python .scratch/3283-seated/verify.py`; tamper runs in `evidence/TAMPER-TEST.md` and
`evidence/WHOLE-IMAGE-TEST.md`). It carries two written outside reads: the seated mass and both feet
passed, and the action did not, which is what the delivered pose was rebuilt for. It closes no roadmap item: R1a parked, R1b has no
sealed held-out brief, R2-R4 untouched. Scope statement: `.scratch/3283-seated/README.md`.

### R2 — Responsive components and pose variation

**Visible work:** a coherent multi-pose illustration or contact sheet of an upper-body figure, showing
hand and arm pose and hair or clothing response, with stable component identity and plausible
attachment.

**Method and transfer:** extend R1's accepted construction with continuous-time/response and
local-deformation ideas; compare fixed and responsive variants across an awkward contact and changed
proportions. Motion is a construction test, not video production.

**User sees:** a small set of genuinely varied, readable poses, and one clearly comparable
success/failure case.

**Independent gates:** attachment/pose, non-intersection, depth visibility, visual consistency and
reproducibility, each on actual images — then the person's feedback.

**Dependencies and reuse:** accepted R1 rules and the current spatial support/depth model; do not assume
an arbitrary collision solver or vendor painter-order visibility.

**Scope/non-goals:** a bounded pose set — not a film, not an audio/beat pipeline, not a full animation
engine, not generated assets.

**Exit:** changed pose or parameters produce coherent shape without per-frame hand editing; contact and
attachment stay plausible; intersection and occlusion gates each pass; visual identity survives the
variants; final images and reproduction evidence are hashed and reviewed. Present and pause.

**Risk/alternative:** if the responsive rules create implausible intersections, use a simpler explicitly
supported motion range, or keep the artwork static while preserving the same pose-variation and
readability result — a hidden collision is never acceptable. Replan after two distinct rule hypotheses.

### R3 — Reference-based composition and imitation

**Visible work:** a readable, composed character illustration modelled from the designated reference,
built from accepted semantic components (head, torso, arms and hands, clothing, hair, accessories),
with front and three-quarter views or another justified view pair.

**Method and transfer:** systematically apply the accepted vendor methods from the curriculum coverage
(visual grammar and focal hierarchy, scene and pose organization, component renderer and material
process where the structure supports it, and the review methods that hold up); compare reference-led
construction with a variation in pose, proportion or camera; keep source attribution and migration
evidence. No tracing as the endpoint.

**User sees:** the reference-inspired image plus a materially varied version, readable as one
intentional composition.

**Independent gates:** construction/attachment and collision; depth-derived visibility; whole-image
visual art review **and a line-versus-colour structure review** (separately); reference-free
deterministic re-render; component variation. The person's feedback is an explicit gate.

**Dependencies and reuse:** R1 and R2's accepted methods and the spatial architecture. The legacy M4j
assembly and Ex32 are historical controls, not accepted components and not a required starting
scaffold.

**Scope/non-goals:** one bounded character or composition; no promise of exact reference
reconstruction, no hand-entered dense contours, no baseline promotion without its own gate.

**Exit:** the composition is independently readable and coherent; variants preserve identity; the four
acceptance dimensions are documented separately; the reference is absent for reproduction; the final
review passes. Present and pause.

**Risk/alternative:** reference ambiguity is recorded and resolved as an explicit plausible
interpretation, never as recovered 3D truth. If the composition is too complex, reduce secondary detail
while preserving the core figure, its pose, attachment and art quality.

### R4 — Transfer to new subjects and original creation

**Three-work review:** [the exhibition](evidence/2026-11-30-r4-gallery/README.md) groups the original, the held-out still life and the suspension transfer. Independent readers recognized the three support relationships. The bail seating remains visually ambiguous, including after a change of viewpoint. The fourth, larger composition is deferred while that smaller question remains open.

**Detail-joint follow-up (not an R4 pass):** [one joint made readable](evidence/2026-11-30-joint/README.md) takes the bail-seating ambiguity named above and works one instance of it — the crate-top joint, where two same-coloured pieces read as "standing on the plate" rather than as an engagement. A light pin crossing both lugs changed what a reader who saw nothing else could say. Two limits are recorded rather than smoothed over: the pin reads as seating the lugs, not clamping them, and only one reader was clean. This closes no roadmap item and leaves R1a suspended.

**Transfer exercise:** [One image, a new subject, one critique](evidence/2026-11-30-transfer/README.md) records a named drawing technique from observation through a new subject and one revision. Independent readers recognized the lift. The revised clasp remained ambiguous. Both drawings and the replay are preserved.

**Visible work:** a bounded portfolio of frozen tasks — a held-out reference imitation, a substantial
variation or transfer to a different subject or proportions, and a reference-free original from a short
intent brief, culminating in a Starry-Night-class composition only when the prior results justify it.

**Method and transfer:** combine methods that show evidence of reuse across distinct cases; compare the
held-out reference and the original composition; preserve alternatives and failures; avoid target
leakage and pixel tuning. Vendor dispositions may change, but only against evidence.

**User sees:** the actual task-group artworks, including the reference-free original — never a claim of
universal mastery.

**Independent gates:** per artifact, construction/collision, depth visibility, art review and
reproducibility; a fresh ordinary-model transfer may be tested only with capability-qualified visual
access and a frozen payload and tasks. The person judges the resulting bounded body of work.

**Dependencies and reuse:** only reviewed, reusable rules from earlier slices the person accepted; no
assertion that old S1a transfer passed.

**Scope/non-goals:** a frozen, finite, representative task set; no claim of universal drawing ability,
no metric threshold as an art verdict, no image-generation service.

**Exit:** each predeclared task has an inspectable authored output and reproduction record; independent
reviewers can name what transferred and where it fails; the reference-free task is independently judged
a coherent original image; all results are presented for the person's judgement. Bounded evidence, never
proof of universal mastery.

**Risk/alternative:** if transfer fails, diagnose the missing construction or visual rule and return to
an appropriate slice — never rescue the frozen answer and call it transfer. If the modality or
capability is unavailable, report it unverified, preserve the artifacts and defer that gate.

**Naming note:** the older labels M2, M3 and M4 name a finer split of this same road — M2 the sealed
reference-free drawing (inside R4's reference-free task, still unread and still needing the person to
release it and authorize a creator role), M3 the integrated R1 delivery, M4 the person's recorded
disposition. Records that use those labels resolve here.

The retired 2D milestone sequence used the same letters for its own slices — M1 the composition, M2 the
head, M3 body and cloth, M4 the fields, M5 the withdrawal — and those are exercise history: they name no current
milestone, close no current gate, and do not describe current progress. A rubric example that cites "the
body milestone" means that retired M3, not this advance's M3.

## Workpackage and autonomy contract

Each milestone is decomposed into cohesive workpackages by category: (a) source/method study and
migration card; (b) semantic construction and geometry; (c) rendering and art direction; (d)
independent structure/geometry/depth proof; (e) visual experience and reproduction proof; (f)
integration and user-ready delivery. The categories are a coverage checklist, not one-file tasks;
complete coverage is defined before dispatch.

For each workpackage record objective, source inputs, exact outputs and acceptance, exclusive artifact
and file ownership, interfaces, dependencies, genuinely parallel seams, exclusions, owner, integrator
and reviewer. Shared scene contracts and render artifacts have exactly one writer. Construction may run
alongside source study only on stable interfaces; geometry, depth and experience checks consume the same
final revision; integrate before the whole-slice review. One writer maintains tightly coupled roadmap
and coverage facts — never two writers across that seam.

The integration owner binds source, artifact and evidence hashes and commands to the final revision.
A fresh independent reviewer checks every milestone artifact and its consistency, and a visual reviewer
must prove sight before scoring. The person's acceptance follows presentation and is neither delegated
nor inferred. Failures and prior evidence are preserved. Two distinct structural approaches per
milestone, at most; after the limit, stop and report unresolved rather than lower an acceptance
question. No attempt cap turns a failure into a pass.

Workers choose vendor methods, implementation detail, work split and low-level alternatives freely
inside this contract; they may not waive the person's feedback gate, redefine art acceptance, claim
unreviewed visual evidence, change locked architecture, or put runtime work in the product's place.
Routine internal choices do not go to the person.

**Limits that bind a package.** Candidate and repair limits are not a house number: they are written in
the concrete workpackage contract that owns them — the two-track freeze
(`.scratch/35-r1-articulated-study/work/task-freeze.md`), the object-study contracts
(`.scratch/35-r1-articulated-study/work/r1a-object-study-contracts.md`), and each wave's contract file. A limit must be auditable in the
file that sets it, and no attempt cap turns a failure into a pass.

## The R1c workpackages

**W1 — contour, hand, far arm — landed at `e974d4e`.** One writer applied the line policy, re-cut the
eyes as lid/lash/sclera/iris/pupil/catchlight, gave the hand four finger masses and a thumb, and routed
her right arm from the viewer-left cuff. The contour pass proved too broad: outlining same-garment
panels turns the torso and skirt into a polygon mesh. Its stage-3 image review is **void as a score**
(its descriptions of the eyes and bow are not of that revision) but true on three structures: the
panel seams, the detached lower mass, the flat background
(`evidence/reviews-r1c/A-full-figure-v2-stage3-image-review-1.md`). No art verdict is claimed for the
stage.

**W2 — lines that are art lines, the face, the seated lap, the field and the hair** (owner: one writer,
`A-full-figure-v2`, from `e974d4e`). Objective: the figure reads as a drawn, seated girl in the
reference's composition. Do, in order: (a) keep contours on the outer silhouette, on boundaries between
different objects, on the hand's digits and on a few real folds, and remove the strokes that merely
outline internal same-garment panels; (b) re-cut the face from the reference's measured geometry — the
far eye smaller, a heavier lash, the iris under the lid, a narrow chin, the fringe over the brow;
(c) build the lap plane with the skirt crossing it, the deep-teal underlayer connected beneath, the hem
trim following the skirt, and the lining ribbons crossing the teal; remove the detached slab; (d) make
the mint field's boundary a sweeping curve, with the teal ground and two or three floating ribbon tails
behind the figure; (e) give each hair fall a curved lit/shade boundary, strand lines, a broken inner
edge and a tapered streamer end. Non-do: no coordinate table over four landmarks, no authored depth
cut, no metric tuning, no baseline promotion. AC: (a) no 1:1 outline seam around same-garment panels;
(b) at 4× a heavy lash, lid, sclera, iris under the lid, pupil, catchlight, a smaller far eye and a
narrow chin; at 1:1 a downcast expression; (c) a lap with the skirt across it and the navy layer
beneath, detached slab gone; (d) a curved mint boundary and two floating ribbon tails; (e) two tones,
strand lines and a non-straight inner edge per fall, a tapered streamer; plus the build deterministic,
the manifest verified, no image read, the suite green, and no shape over four typed landmarks.
Status: dispatched.

**W2b — tried and reverted.** One writer re-toned the lap dark, broadened the field masses, lowered
the lids, softened the bow and widened the locks. The result reads as a landscape with pink hills, an
angry slit-eyed face, a bow blob and a dark disc below the skirt: it is worse than the revision it
started from, and it has no review. It stays in history (`32eec98`, `f4aba38`, `b3d237b`) and the
package is restored to the reviewed `90ff009` at `df2c9a4`. The lesson is the route's: the lower mass
is not fixed by a tone flip plus added masses; it needs one coherent re-cut, and the next attempt must
show that re-cut on the 1:1 image before it is called an advance. The original contract is kept below
for that next attempt.

**W2b (original contract) — the lap's dark mass, the face, the bow, the hair, the field's curl** (owner: one writer,
`A-full-figure-v2`, from `90ff009`). The v2 pair is in and short of the targets on A, C and D
(`evidence/reviews-r1c/`); both reviewers name the same repairs. Do: (a) re-tone the lower mass to the
reference's truth — the dominant lower field is the dark navy/teal skirt across the lap and bottom, the
pale mint apron panels sit on top of it, the navy hem borders them and the pink/orange ribbons cross
the dark; the pale wedge is not the lap; (b) re-cut the face — the gaze down, the upper lash heavy, the
iris under the lid with little exposed sclera, a soft rounded jaw and chin rather than a V, curved bangs
with a few points instead of a jagged W, a short readable nose and mouth; (c) make the bow two soft
loops off a knot with two tapering tails and creases that follow the cloth, not an extruded tube;
(d) give the hair fewer, broader, curved locks with a lit/shade boundary and tapered ends; (e) restore
the reference's left wave curl and the mid-frame streamers as masses, not thin noodles. Non-do: no
new engine, no shape over four typed landmarks, no authored depth cut, no metric tuning, no baseline
promotion; keep the hand, the far arm, the occlusion and the contour selection. AC: (a) at 1:1 the
largest lower field is dark, the apron sits on it and the lap reads as a lap; (b) a 4× crop shows a
downcast lidded eye with a heavy lash and little sclera, a soft chin, curved bangs; (c) the bow reads as
two loops, a knot and two tails; (d) the hair has broad curved locks, not rails; (e) the left curl and
the streamers are visible masses; plus the build deterministic, the manifest verified, no image read,
the suite green, no shape over four typed landmarks. Status: dispatched.

**W3 — the independent review and the presentation** (owner: manager; two fresh image reviewers + one
execution reviewer). Objective: a verdict on the repaired revision by the rubric. Outputs: two review
records in `evidence/reviews-r1c/` bound to the new hashes; a presentation of the 1:1 image to the
person with what is done, what is not, and what to look at. AC: two sighted reviewers, no unresolved
Δ≥2 axis, alarms green, the image in front of the person. Status: waits for W2b.

**W3 — the independent review and the presentation** (owner: manager; two fresh reviewers + one
execution reviewer). Objective: a verdict on W2's revision by the rubric. Outputs: two review records
in `evidence/reviews-r1c/` bound to the v2 hashes; a presentation of the 1:1 image to the person with
what is done, what is not, and what to look at. AC: two sighted reviewers, no unresolved Δ≥2 axis,
alarms green, the image in front of the person. Status: waits for W2.

## Historical mapping

The stage names S0–S3 are historical identifiers, not gates and not a binding sequence. Old S0's bounded
visibility work is a technical result, not an artwork milestone. Old S1a's construction teaching
artifact was accepted only as a code and method artifact: its perception/readability and its
learner-transfer gates remain open and unrun. `Ex32` is old scaffold pose rotation and local attachment
repair, not a figure or character pass, and old S1b, S2 and S3 labels map to no passed milestone.
Records of all of it are preserved under `.scratch/`, with the retired docs in `.scratch/history/`; old
drawing iterations are not repaired.

## Current state

27 December · R1c open. [Seat](evidence/2026-12-27-seat/README.md)
and its Fan control tie at 4/4/5/4/3.5/4 after F review. No promotion.
[Orbit](evidence/2026-12-27-orbit/README.md) did not resolve expression.
Changing puff distribution and waist light closed the inner sleeve slit
without changing the action. Preserve Fan. [Support](evidence/2026-12-27-support/README.md)
found uncertainty about hidden knees even on the teacher. Both plates
read seated under direct questioning. At the loaded edge the index
meets the train briefly and vanishes behind it while the teacher light
continues along the edge. Test distributed palm and index support with
the free fingertips distinct. Check physical clearance across hip changes,
unaided action and the complete portrait against Fan.

## Historical studies in chronological order

Directions below record decisions at the time. The current entry above supersedes them.

16 December 2026 · Continue internal figure studies under the owner's delegation. The
[seated study](../.scratch/3966-figure/README.md) reproduced from code alone, including SVG and
PNG under CPython 3.14. A new reader still questioned the pose. The [wrist study](evidence/2026-12-16-wrist/README.md)
did not establish a visual improvement. The [bow study](evidence/2026-12-16-bow/README.md)
restored registration of ribbon and marks, then opened the two return bends. Both readers
named a bow, but the tie still looks unattached to one. Neither study replaces a baseline or clears R1.
The collar-relative tie and shoulder-scaled version both followed the collar in perturbation tests.
Readers still found the tie floating or tangled. Suspend size adjustments. The [lap controls](evidence/2026-12-16-lap/README.md)
separated the shins, exposed more thigh and tested six contour lines at fixed fills. Readers still
questioned the pose. One reported crossed legs where the visible polygons are separated. The continuous lap grid followed both knees under perturbation. No reader confirmed the drape.
These are pose variants only. B5 rules out visible lower limbs in the imitation. The [covered skirt](evidence/2026-12-16-long-skirt/README.md)
was rebuilt from v2. The return variant restored the dark lower mass. Readers still questioned
the folds and the waist. The seated read is unresolved and local lap trials stop here. Keep
the return as an experimental integration control only. The [depth-folded ribbon](evidence/2026-12-16-ribbon/README.md) is one sheet meeting both
collar leaves. The two fresh reads did not establish visual attachment. The [coaxial hat](evidence/2026-12-16-hat/README.md) now clears the top edge.
The back hair shares the inner ring. Readers still found the ornaments fragmentary and the face
overwhelmed. The [gaze study](evidence/2026-12-16-gaze/README.md) restored facial containment and
cleared the lash line under the fringe. Expression and head-to-body proportions remain unresolved.
The [side hair study](evidence/2026-12-16-locks/README.md) cleared both sleeves and arms.
Both readers still saw disconnected limbs, looped or stiff fingers and an unexplained wind arc.
The [wrist study](evidence/2026-12-16-hand/README.md) connects the visible outer contour from
cuff to little finger on the second route. A reader still saw a detached arm, despite matching
sleeve and cuff endpoints. The [field comparison](evidence/2026-12-16-field/README.md)
kept the figure byte-identical. Both backgrounds still elicited collar and arm complaints.
The [throat study](evidence/2026-12-16-throat/README.md) removed the inherited jaw line and
filler, sharing eleven jaw vertices with the new neck. Both reads still questioned the collar,
bow and shoulders. The [knot comparison](evidence/2026-12-16-knot/README.md) separated two
creases from a physical return. Neither established attachment. The [single blouse](evidence/2026-12-16-shoulder/README.md)
removed the two side panels piercing the sleeves. The new shoulder centres coincide in depth,
but the arms still read poorly. Only the centre of each cap is seated, not a full armhole seam.
The [wind and crown study](evidence/2026-12-16-wind/README.md) joined the left curl, separated
the trailing locks and raised the visible crown. Both reference comparisons still found a
forward-facing, upright figure. The blouse spans nearly the same width at shoulders and belt.
The [gesture comparison](evidence/2026-12-16-gesture/README.md)
lifted the near shoulder, gathered the blouse onto a narrower belt, tested the placket at fixed
fills and turned the face. The profile control still reads frontal. Across all three reads the
lower garment remains a wedge. The [hem and light comparison](evidence/2026-12-16-return/README.md)
restored the far return and tested a transparent foreground independent of the dress.
The light preserves underlying creases but neither study establishes the seated read.
Keep legs covered. The [knee study](evidence/2026-12-16-knee/README.md)
found a sampling gap along the shared cloth edge. Matching knots restored the pale
silhouette and made the turn steeper, yet both readers still saw a large upright figure.
Keep shared seam knots. The [arm depth study](evidence/2026-12-16-axis/README.md)
found no common enlargement in the eye spacing, chin-to-belt height and belt width.
Two readers disagreed on overall scale. The wider cuff and bent forearm put the hand
entirely behind the skirt or entirely in front at identical projected positions.
The [flank experiment](evidence/2026-12-16-flank/README.md)
separated the lateral cloth turn from the back of the pelvis. Partial hand visibility and
continuous wrist ink survived three support positions. Both readers still saw a frontal
head and a flat skirt. They disagreed on the reference turn direction. The [fringe comparison](evidence/2026-12-16-fringe/README.md)
found an already compressed far eye and a nose displaced toward it. Moving the fringe
with the brow kept lashes clear at nine local angles. Readers still found a frontal
face or confusing eye and hair placement. The [shared head projection](evidence/2026-12-16-skull/README.md)
coupled the jaw, orbits and cheek locks across nine local poses. One reader saw a seated
figure, but the head still read frontal. Removing only the foreground light left two
128-square windows filled by the deep skirt. One reader thought the body was cropped.
The [train study](evidence/2026-12-16-train/README.md) added two
recessed folds and isolated the colour of their short slopes. The dark panels still read flat.
The [binding comparison](evidence/2026-12-16-curl/README.md) joined the facing
along 65 vertices. Lifting the hip end produced a clear reversal in projected x but exposed
more of the dark train. Both panels still form a single projection without overlap.
The [turnback study](evidence/2026-12-16-turnback/README.md)
made the facing double back with reversed winding. Paired sampling eliminated the residual
back sliver in the normal order. Reordering nearly coincident faces still changes a narrow
strip. Readers still found a frontal pose. One reported mesh seams. The [boundary comparison](evidence/2026-12-16-boundary/README.md)
found exact edge cancellation insufficient. Splitting long edges at existing clipping
vertices before rounding cleared the sampled brim and skirt interiors. Keep outline
as a study control only. Both readers still perceived an enlarged figure. The [lap profile](evidence/2026-12-16-drape/README.md)
found no support for uniform shrinking in chin-to-belt length or waist width.
Settling the cloth across the knees flattened the visible slope, narrowed the pale
layer and exposed more far arm. Both readers still saw an upright figure.
The [fold and light study](evidence/2026-12-16-fan/README.md)
joined the transverse pull to two knee marks. The hip junction is hidden under
the apron. Both readers of the three-light variant found the angular foreground
disruptive. Its belt region was unchanged. The [ink and jaw study](evidence/2026-12-16-ink/README.md)
restored authored stroke colours in the figure exporter and distinguished
valleys from lit edges. Moving the throat under the cheek and shortening
central rear hair exposed the space below the chin. Two readers with neutral
bundle names still saw a frontal head and a stiff torso. The [composition study](evidence/2026-12-16-current/README.md)
coupled the mint crest to the sweep of the left lock and restored sky by the right
shoulder. The two branches now share the pink-to-blue reflection. The waist to
shoulder axis already leans 13.4° from vertical. Readers still see a broad flat
lower mass. The [lining and streamer study](evidence/2026-12-16-lining/README.md)
spread the facing toward the far knee. The entire binding survives occlusion.
Two curved transparent streamers leave four tested marks distinguishable, yet
the skirt still reads flat. Keep lining and stream as paired controls. Stop local
hem and light changes. The [brim study](evidence/2026-12-16-brim/README.md) recovered
the hat projection from the right frame and joined the right fall to two rear
hair edges. Keep release as the control. Nine angle pairs pass, but the fringe
still separates two exposed strips of brim and the face reads frontal. Nose
and chin positions give little support for moving the whole head. The
[eye controls](evidence/2026-12-16-look/README.md) separated pupil and
reflection changes from lid movement. The lowered lids now cover part of both
irises. No clear downcast read. Keep regard for a structural comparison.
At the far parting, x=630 from y=175 to 215, the face ends short of the gap.
The [forehead and temple study](evidence/2026-12-16-vault/README.md)
restored visible skin at that part without changing the eyes or neck. The
forehead clears the brim plane across 81 sampled configurations. The near lock
now sweeps from the hat to the shoulder without exposing a second strip of
felt at x=800. Keep flow as the structural control. Readers still see a stiff
figure, heavy locks and a blunt left curl. Both tips narrow below the width of
a single hair stroke. The [curl and pen study](evidence/2026-12-16-quill/README.md)
tested each change alone and together. Keep flight for the visible taper and
narrower lower curl. [Independent readings](../.scratch/35-r1-articulated-study/evidence/reviews-r1c/2026-12-16-flight.md)
still disagree about scale and expression. All three report no clear hand with
fingers. Palm visibility is 660/1482 and the three inner digits are hidden.
The [hand and skirt study](evidence/2026-12-16-grasp/README.md) brings the palm
in front while the fingertips turn behind the skirt. Keep hook and splay as
controls. Only splay preserves all three gaps under ink. At triple size the
fingers are more explicit than the reference. At frame scale the gesture
remains uncertain and no valid pair of scores was obtained. The [placket study](evidence/2026-12-16-placket/README.md)
found one continuous visible opening between ribbon and belt. Both round caps
crossed onto foreground cloth. Keep facing for the depth-derived fabric clip.
The whole-frame reader still finds the bow flat and the folds sparse. The
[loop study](evidence/2026-12-16-loop/README.md) confirmed both roots already
pass behind the knot. Raising the folds exposed more inner cloth only on the
left. Four short creases and a rose reverse still leave angular wings.
Keep facing and rose for comparison. All three new whole-frame readers see
an enlarged upper body and a weak seated silhouette. The
[span and knee study](evidence/2026-12-16-span/README.md) found no consistent
scale error across eyes, chin, sleeves and belt. Underarm ease closes the
excess gap. The far arm now follows shoulder depth through a 36° turn.
Keep matchrim and kneerim as identical cloth with different ink. The new rim
is distinguishable locally, yet the upper edge runs almost level for 130 units
before turning over the far knee. The [suspension study](evidence/2026-12-16-sag/README.md)
found that the shared waist-to-knee edge hides the sagging row. Applying
suspension after the apron spreads restores a trough without splitting that
edge again. Keep shared and liningwidth. The broader return loses width in
one vertical section. The tight crop even confused readers of the reference.
Stop deepening the trough. The [edging comparison](evidence/2026-12-24-edging/README.md)
preserved the whole waist and both arm regions. All four readers identified
the seated reference, yet the draft still looks upright. Narrow trim exposes
more blue facing and deeper valley strokes survive the warm light. Neither
change establishes the pose. Keep liningwidth and balance as line controls.
The [gather study](evidence/2026-12-24-gathers/README.md) seated both tucks
in the apron itself. All three body-crop readers identified a seated figure.
Whole-frame readers still find the skirt flat and the blouse boxy. Keep banks
and wrapbelt as controls. The [loose fronts](evidence/2026-12-24-blousing/README.md)
clear the belt, yet their heavy rims read as loops and thin rims leave the
attachment unclear. Keep glide and turnedge as ink controls. At three turns
the blouse middle still recedes behind its side chord halfway down the chest.
The [rib cage study](evidence/2026-12-24-rib/README.md) separated the hollow
collar from the convex chest. Keep sternum for its sleeve clearance over the
eleven tested turns. The opening became more vertical and both readers still
saw a frontal torso. The [shoulder study](evidence/2026-12-24-lean/README.md)
increased the torso lean from 14° to 20°. Only swing kept the far sleeve
clear over the tested turns. Neither paired reader could rank it above sternum.
Keep both. The [waist study](evidence/2026-12-24-sash/README.md) found that
the existing background bank already covers 16 of the 20 sampled positions.
The reference has a separate edge and a short interior stroke. A gathered
sash is plausible but unconfirmed. Retain those controls separately.
The [eye study](evidence/2026-12-24-orbit/README.md) returned to swing.
Hair hid little of the eye openings. Both paired readers leaned toward hinge,
one weakly, yet both still found the head too upright. Keep hinge as the
supported orbital control. The [pitch study](evidence/2026-12-24-pitch/README.md)
shortened the nose-to-chin interval and opened a gap beside the far cheek.
Readers split on both comparisons. Keep nod and cleft as controls.
In the [temple curl study](evidence/2026-12-24-ringlet/README.md), one reader
preferred ringlet over cleft. Both readers comparing the ear variant with
ringlet saw the S turn but could not distinguish the two versions. Keep
ringlet as a working control. Leave the ear attribution open.
The [collar study](evidence/2026-12-24-nape/README.md) found that the short
curl and collar leaves hid neck samples, with no contribution from the long
hair in ten sections. The lower opening was displaced toward the right.
Both trials bring the opening forward. Nape also moved the chest, failing
the fixed shoulder check. Yoke preserved the shoulder and arm construction.
Readers split, so use yoke for isolation and keep ringlet as the comparison.
The [wing study](evidence/2026-12-24-wings/README.md) exposed the whole
left shoulder roll by lowering the loops at fixed span, but the right
inner fold almost disappeared. Readers split on both bow height and
binding. Keep yoke and dropwing for comparison and boundwing as the
cloth-clipped line control.
The [collar and tail study](evidence/2026-12-24-roll/README.md) joined
the two collar curves with a common tangent. Two readers weakly preferred
rollarc. Both free ends now turn over, keeping the whole centreline and
tied section fixed. Bluefold faces the backs of the tails separately since
the two wings show opposite faces. The first crop cut off the lowest tip.
Both readers of the wider crop preferred bluefold but the blue section
can read as a third tail. Keep bluefold as a control.
The [tail and arm study](evidence/2026-12-24-tips/README.md) cut two
notches in the cloth. Readers still disagreed on the blue return.
The new lock crosses the sleeve and interrupts the outer elbow line.
Removing that strand restores the line in nine hip poses. Wrist, palm
and little finger stay connected. Readers repeatedly called the lower
turn an elbow even though it is the wrist. Shortening the projected
upper arm and adding cuff shadow did not establish a clear read. Keep
notch, sweepcuff, elbow and cuffshade as controls.
The [palm study](evidence/2026-12-24-palm/README.md) put the wrist behind
the train without moving its projection, then drew the knuckles inward.
Both local readers leaned toward drapehand. Finger shading was inconclusive.
The two cuff readers preferred the visible rear rim on cufflip. Keep those
controls. A separate unprompted pose read still confused the arm with a
leg and saw an upright or rightward torso. The reference reader saw a
leftward turn above a seated base.
The [seated pose comparison](evidence/2026-12-24-bearing/README.md)
crossed an earlier placket turn with a deeper hanging loop. Neither
reader could rank the four crops. The combined figure still suggested
sitting or kneeling and the arm still read as a leg. Keep cufflip as
control. The binding crest projects 67 units left of the near knee.
Removing lateral spread moves it 20 units right of the knee but also
retracts the far edge by 94. The [moving knee study](evidence/2026-12-24-knee/README.md)
found that the crest moved left as the knee moved right. Holding a material
station on the knee and preserving half the rise before suspension restored
rightward motion through 25 poses. Keep threadseat for structural work.
It keeps the pull on one thread and reproduces the reviewed seatloft SVG
at rest. Readers weakly preferred that support but still confused the arm
with a leg and the skirt with trousers. The [foreground and binding comparison](evidence/2026-12-24-returnlight/README.md)
kept all meshes fixed. Removing the rose light still left a seat-like
dark panel. Binding the wide stroke to visible cloth stopped spill but
left the same fraction of blue lining covered. Readers split on width.
The [train study](evidence/2026-12-24-train/README.md) exposed the shared
origin of the two hip marks in twelve support perturbations. Lighting the
narrow banks affected 14% of the visible dark fabric. Neither cue reliably
resolved the seat or leg readings. Keep threadseat. Stop tuning those marks.
The [strand depth comparison](evidence/2026-12-24-lockdepth/README.md)
held all projected vertices fixed. A delayed retreat overlapped the parent
over a finite area despite passing the transverse crossing check. A gradual
retreat cleared both tests and restored one continuous outer arm stroke
in eleven turns. One single-image reader recognized the forearm and hand,
another remained uncertain. Keep longarc as an arm control and threadseat
as the foreground strand control. The reference retains hair across the
cuff. The [sleeve study](evidence/2026-12-24-sleevewind/README.md) kept the
strand over the cuff while clearing the arm at eleven chest angles.
Keep cuffguide as the strand control. Readers still disagreed on the
hand. Removing the arm and hand exposed no more cloth, whereas removing
the skirt uncovered 450 square units of palm. The slip depth from the palm
study conflicts with E4 and E6. The [grip study](evidence/2026-12-24-grip/README.md)
restored palm over skirt and index around the edge in nine hip positions
without transverse limb crossings. Two readers of pink finger variants saw
a possible shoe. Both single-image readers of gripskin located the hand
without identifying a shoe at the fingertips. Keep gripskin as the working
control and gripfront to isolate finger colour. This does not settle pose
or likeness. No exposed leg belongs below the hem (B5).

The [temple study](evidence/2026-12-24-temple/README.md)
split the near fall from the brow without changing the silhouette at 99
poses. Three readers could not rank the head plates. Lifting a returning
lock in front of the collar exposed garment between its banks on 58 of
66 sampled sections, up from 11. Neither local reader distinguished those
depths. Keep earlift for the curl and templelight for the simpler head.
The [brow and gaze study](evidence/2026-12-24-brow/README.md) found
exposed skin in the clefts. Redistributing the locks exposed more near
brow but neither this nor a pink forehead shadow resolved the frontal read.
The local eye maps add over five units to the vertical pupil difference.
Using a shared offset from the narrower eye preserves orbital spacing in
nine poses. Keep pairiris and its tilted variant pairroll alongside
templelight. One single-image read of pairroll suggested a
down-left gaze, with uncertainty. The paired readers disagreed.
The [lash study](evidence/2026-12-24-lash/README.md) separated the
canthi from the iris and recovered contact directly above the near pupil.
The reference fringe crosses the upper lash. Keeping it entirely clear
excludes that feature. At the old hair depths the fill was occluded but
most root strokes showed through. Keep lashdepth for the corrected depth
order and pairroll for comparison. The two final head readers could not
rank the variants and the eyes still read too open. Stop local eye edits.

[Matched gesture reads](evidence/2026-12-24-gesture/README.md) place the
difference below the belt. The reference suggests a bracing arm. The
study can suggest a floating tail. Bringing the elbow under the sleeve
and narrowing the hand, separately and together, did not make the
support legible.

[The hip return](evidence/2026-12-24-loop/README.md) belongs farther
toward the wrist. The apron seam doubles back while the free facing
hangs straight across the hollow. Keep bridgefold for this relation and
carryloop for comparison. The readers split between these two. Seating
is plausible but neither the seat nor the load on the hand is clear.

[Two supported folds](evidence/2026-12-24-kneeroot/README.md) now meet
below the moving knee. The facing used to conceal the knot. The far
return jumped a row as knee spacing changed. Keep turnseat for its
continuous attachment and the far arch preferred by both local readers.
Fanfacing controls the near fold without the new arch. Stop hem edits.
The single-image read still cannot settle sitting versus standing.

[Registered landmarks](evidence/2026-12-24-proportions/README.md) rule
against uniform rescaling. Hat edge, eye spacing, chin, belt and wrist
are close. The tie sat high and a second strip of sleeve showed through
the hair. Keep dressed for the lower collar and shoulder overlap,
droppedcollar as its narrow-lock control. Neither reverse-order reader
could rank them. The gesture still permits suspension.

[Bow paths](evidence/2026-12-24-bowpath/README.md) keep tailwind
as a working path with dressed as control. Both readers followed both
tails even before the change. The teacher's blue fork extends below
the cuff. Arching both turns adds visible blue to the descending tail
without a consistent preference. All four gathering lines survive.

[Gathering the pleats](evidence/2026-12-24-bowpath/README.md#do-the-lines-explain-the-knot)
reduced the visible gaps at the cinch without a clear preference.
Two readers still saw regular rays instead of compression. Ink on the
two fork cuts did not settle the turn. Keep tailwind. Stop bow edits.

[The rear hair split](evidence/2026-12-24-hairbanks/README.md)
exposes the field without changing the front strand or cuff. Keep
windeye with tailwind as control. Both readers put the combined
inward bend and split behind the split alone. The arm stays clear at
eleven turns. The lower opening drifts outward and closes late.
Do not widen the front lock or move the whole rear fan inward.

[The left curl](evidence/2026-12-24-wave/README.md) has two open
tips. The lower arc left the frame entirely near its outside turn.
Keep quillarc for continuity and a finer upper crest, with windeye as
control. Neither reader could rank the final pair. Stop curl edits.

[The foreground study](evidence/2026-12-24-prism/README.md)
restores the separate green rise, warm exit and pink arc. Keep
prismturn for those crossings and quillarc as control. Two readers
split over the paths and the gradient test had no clear preference.
One standalone read of prismboth suggested sitting but could not
establish support. Stop foreground edits.

[The skirt boundary](evidence/2026-12-24-selvedge/README.md)
now meets the first three fingers in nine hip positions. An inner
crease falls from knuckle level. Keep gripedge for these two marks and
prismturn as control. Two local pairs could not rank the line changes.
Two separate readers per image suggested sitting for both gripedge
and the teacher. Neither image established a precise support point.
Stop hand edits. There is no evidence for adding a seat or a leg.

[Resting expression](evidence/2026-12-24-rest/README.md) keeps tipplane
with lipboth as control. Two solitary readers per draft now saw quiet
expressions. One local reader favoured shorter lips, another tied all.
The pale projected nose slope preserves the lower-face anchor. Neither
nose comparison established an emotional advantage. Gaze remains uncertain.

[Clothing and lean](evidence/2026-12-24-axis/README.md) keeps pinroll
as a working collar study, tipplane as control. Both readers tied the
four viable crops. The projected shoulder-to-belt axis already leans
17.19° and the navy facing slopes more than the teacher's lower segment.
Do not add lean on this evidence. A radius and drift change pierced
the shirt at 36°. One-sided fullness cleared it but swelled too high.

Two sighted independent pinroll reads give A3.5 B4.5 C3.5 D4 E4 F2.5.
No contested axis. Identity, silhouette and composition miss the gate.
Both readers found the crossing of garment and hand over skirt unclear.

[The fork over the lap](evidence/2026-12-24-forklight/README.md)
keeps bluecrest and the prior pinroll control. Both readers of the
enlarged crossing preferred the cool point. Four-way reads disagreed.
The broader warm turns exposed dark train too soon. The new lower
window contains no boot or leg. No garment or hand geometry changed.

[The pale sweeps](evidence/2026-12-24-eddy/README.md) keep tideline
with bluecrest as control. Both readers found the extra background
branches disruptive even after their exposed bases were tucked away.
Two tideline readers still allow suspension. Stop adding pale tips.

[The knee edge and the crease](evidence/2026-12-24-thigh/README.md)
corrects the prior slope inference. At x520 the teacher silhouette
is near y766. The line at y785 is an interior crease. Keep fanseat
for the landed apron, with thighturn as the order control. The upper
pull prevents sampled inversions under both orders. Readers tied the
viable variants. One solitary reader saw sitting, one was uncertain.

The [knee roll](evidence/2026-12-24-saddle/README.md) changes
the upper silhouette by depth. In saddleroll the lining rises over
the near knee and the far facing takes over toward the belt. The
crease junction drops seven units. Readers still disagree about
support. Retain fanseat as control. Dyeing one or two rows gave
no consistent preference. At x475 the cool screen covers the
entire single row.

Across 15 poses the hollow follows the load, within one sample
of the change from lining to facing. The near-flat crest broadens.
A fixed screen can cover 15 or all 40 samples of the same exposed
thread as the knee rises. Stop binding edits. Separate pairs saw
sitting or possible suspension in saddleroll and sitting in the
teacher. Neither pair located a seat. The arm reads as hanging in
the study, possibly bracing in the teacher.

The [whole saddleroll review](evidence/2026-12-24-saddle/README.md)
gives A3.5 B4.5 C5 D3.5 E5 F3, no contest. Both saw overlap.
[Jaw and gaze](evidence/2026-12-24-regard/README.md) keeps jawturn
as a working study. The earlier nod cancelled the chin's forward
projection. Bringing it forward at fixed reach also moved the mouth
slightly too far left. Both masked readers preferred the new jaw by
a little. With eyes visible one chose it and the other tied both.
Raising the orbital band needs the cheek tangent to follow. Keep
templerise as control. Moving the pupil alone compresses the green
to rose separation and did not give a stable expression preference.

[The globe and lids](evidence/2026-12-25-globe/README.md) move both
iris layers with the pupil and wrap the skin around the eye corners.
The aperture now occludes the lower iris at all nine sampled turns.
Keep glintseat for the attached reflection, socketvault as control.
Both readers saw a hint of downcast gaze in the teacher. Only one
of two allowed it in glintseat. No firm preference. Stop eye edits.

[Gathering the loose fronts](evidence/2026-12-25-dart/README.md)
keeps bankfront for its raised hems and continuous placket. Both
native torso readers tied all three. Both enlarged reads confused
the cloth with fingers. Do not retain the added pair of strokes.
[Turning the side into the belt](evidence/2026-12-25-flank/README.md)
changed the side slope but neither native reader preferred it.
Keep bankfront. Drop the inked crease.
[Following the cuff to the wrist](evidence/2026-12-25-elbow/README.md)
separates the outlined teal rise from the arm. The field already
turns beneath the inner stroke at y670. The two arm trials preserved
wrist contact but did not resolve the impression of length.

[The cuff return](evidence/2026-12-25-binding/README.md) nearly
doubles the dark lining without covering any more skin. Lowering
the whole sleeve shortens the forearm but earns no native preference.
Keep deepreturn as an option and bankfront as the wider control.
Stop cuff edits.

[Carrying the chest over the seat](evidence/2026-12-25-balance/README.md)
preserves the wrist, skirt and projected trunk span. Holding the far
cuff station clears the rearward swing. Neither new pose reads as
seated to either draft-only reader. Keep bankfront.

[Isolating the foreground](evidence/2026-12-25-screens/README.md)
leaves the hand and forearm clear in all four conditions. Both
single-image readers allowed sitting in bankfront and the teacher.
Removing all lights did not clarify the pose. Keep both groups.

[The returning knee fold](evidence/2026-12-25-pleat/README.md)
hides its own valley at all 15 knee positions. Keep lappleat for
the overlap. Drop the extra lip line. Openloop won both local
comparisons but covers about 8% of the visible dark train and lost
both whole comparisons to lappleat. Rolling the entire free edge
back exposed too much blue.

[Shortening the turn](evidence/2026-12-25-petal/README.md) recovered
about a third of that lost train. Both whole comparisons preferred the
new pair to lappleat. Carry shortloop for pose and petalloop as a
stable reverse control. Shortloop A–F 3.5 / 4.5 / 4 / 4 / 4.5 / 3
(C by checklist). Readers disagree on lap size. Dark values are sparse
high on the left and heavy below, with opposite shifts in adjacent
quarters. [Separating the two banks](evidence/2026-12-25-petal/README.md#two-turns-around-the-dark-wedge)
finds the train already fills 94% of the middle-left cell under the
lights. The outer rose bank turns before the pale edge. Simple phase
changes fail to bring the turns together. [Extending the falling ray](evidence/2026-12-25-ray/README.md)
brought the two turns together but both whole and both local comparisons
tied. Keep shortloop. At y810 the cream facing occupies the teacher's
entire dark opening before any light passes over it. [Earlier release](evidence/2026-12-25-release/README.md)
exposes the train higher but too broadly. One local preference and
one tie, two whole ties. Keep early for the local study. Pause hem
changes. At the near brow a dark interruption opens onto pink in the
teacher while one shaded lock covers the same area in both drafts.
[Raising the parting](evidence/2026-12-25-parting/README.md) exposed
rear hair above the forehead and a trace of brim. One reader perceived
a shape change from dye alone. Neither independent comparison pair
established a clear winner. Keep shortloop. [A swept lock](evidence/2026-12-25-sweep/README.md)
backs the opening without exposing the rear hair or brim in nine poses
in browstack. The first three trials let hidden root strokes through.
Space the inked layers farther apart than the pen tolerance. Retain
browstack for hair, shortloop for the whole control. Expression remains
unresolved. Both local readers flagged the near cheek curl. Turning its
sections onto normals at full width reverses triangles at every tested
pose. The [broader return](evidence/2026-12-25-coil/README.md) clears
nine poses with neighbouring section limits. Local radius alone fails
six. Keep softcoil for the opening and longcoil for shape comparison.
The teacher has separate cream and pink islands beside the cheek. Only
cream appears in the curl studies. [Matched material samples](evidence/2026-12-25-ear/README.md)
hit the front of the rear sheet. At 32/4 about half would slide outside
the shared ear rim. [Attached ear shadow](evidence/2026-12-25-ear/README.md#ear-shadow-and-contact-stroke)
restores a second island. Both local and both whole comparisons tied with
and without the ear and its rim. Keep shade for the attachment. Stop ear
edits. The near iris meets the outer lid where the teacher has a pale
interval. [Outer aperture and pigment placement](evidence/2026-12-25-canthus/README.md)
each recover a sliver of white. Both together move the rose inward.
Nine turns contain the iris but no comparison yields a stable preference.
[Separate blue irises](evidence/2026-12-25-azure/README.md) won
both enlarged reads in azurewide. Native reads remain mixed. Stop eye
edits. Rounding the thigh away from the forearm clears 19 limb poses
and shortens the teal gap. Both whole reads tie. Keep recede as a local
control. Its facing only begins around y789 at x775, where pale blue in
the teacher starts at 755. [Raising the binding](evidence/2026-12-25-hitch/README.md)
brings visible blue to y771 in tuck, but narrows the upper gap and
leaves a second opening near the wrist. Both whole comparisons tie.
Two pinned profiles reverse apron triangles before half the intended
rise in the most restrictive pose. [The raised panel](evidence/2026-12-25-rail/README.md)
crossed its own binding twice at the outer tuck bank. Moving the division
inside the gather and triangulating the rim preserves the side contour
and raises the lining without reversals in nine hip poses. Both local
reads favour the new pair. Whole reads give one weak crest preference
and one tie. Keep crest for construction and shortloop for the whole.
[Shirt drop and the long gather](evidence/2026-12-25-bias/README.md)
change independently at fixed body landmarks. Both whole readers tie
the four-way comparison. A broader waist pleat also fails to improve
the seated turn consistently. Stop interior pleat edits. At x540 two
dark runs in the teacher fall on different supports in crest. At x620
and 660 the lower arc starts beyond the facing. [Splitting the border across two supports](evidence/2026-12-25-border/README.md)
recovers two dark arcs at x540 and 580. Pairedge retains a light interval
through fifteen knee positions but exposes mint front where the teacher
has cool blue. The free-leaf stripe instead consumes the side inset.
Keep pairedge for sections only. Whole comparisons remain inconclusive.
In separate single-image reads both readers each of the teacher, crest
and pairedge described sitting. [One connected border](evidence/2026-12-25-unroll/README.md)
now surrounds a true reverse at x540 in stitch. Three material samples
remain in view across the knee and hip sweeps. The x450 opening survives.
At x490 only the train covers y822–894, so extending the dye on the
facing cannot close the knee. Local preferences split and both whole
reads tie. Keep stitch for the turn, shortloop for the whole. Pause hem
work. [Lowering the rear fall](evidence/2026-12-25-taper/README.md)
overlaps the cuff throughout eleven chest turns. Narrowing the sheet
instead widens the opening. Both enlarged depth reads prefer hidden
for the exposed puff but it loses the broad blue shoulder overlap.
Keep droop for the rear path and hidden for sleeve exposure. The
[fork study](evidence/2026-12-25-fork/README.md) keeps one shoulder
mass and separates two tips over real sleeve cloth across eleven turns.
Keep fork as a local construction. Enlarged preferences split between
fork and hidden. Interior ink has no reliable winner. The wider opening
splits too early despite weak whole support. All three reports flag the
bow tail. Blue accounts for 39.5% of visible ribbon in the report window.
All bow ink there covers at most 13% of the fill area. The
[tail study](evidence/2026-12-25-tails/README.md) attributes the missing
placket segment to the rose front. Both new viable paths clear it locally
but hide more sleeve. Both local readers prefer swing. Whole reads split.
Keep gravity for the unchanged tie and the open blue reverse. Pause bow work.
Swing scores A4 B4 C4 D3.5 E4 F3 with no contested axis. Both readers
name expression first. The [lid and brow study](evidence/2026-12-25-lids/README.md)
finds no stable gaze difference in neutral reads at eye, head or whole
scale. More pitch and lower lashes do not settle expression. Closing
from above moves the fixed pupil higher within the opening. Keep arch
for the separated brow and settle for comparison. Both whole readers
still see round eyes. [Joining the corners](evidence/2026-12-25-rim/README.md)
at the lash ends preserves two pale flanks in pointed and wrap.
Two enlarged readers prefer the inked wrap in the line comparison.
The moving lower rim revealed a far temple fan between eye layers.
Keep fore for the continuous lock above the eye and arch as control.
Whole comparisons remain inconclusive. Pause eye changes. Composition
remains below the gate. [Turning the wash](evidence/2026-12-25-current/README.md)
restores the left-to-right cooling without moving a path. Keep ebb for
light and overpool separately for the green return in front of the
pale eddy. Its tip closes early. Both whole reads of the return tie.
Keep shortloop as whole control. Independent teacher and fore reads
both suggest a resting hand. [Separating the two cool colours](evidence/2026-12-25-inlet/README.md)
shows the higher bank reaches too far up and cannot restore the
missing dark cuff. Keep the lower bank and seaglass for the cool
forearm. The pink arc below the hand already has its own light.
Both draft-only readers saw sitting but neither could identify contact.
Seaglass A–F 4 / 4.5 / 4.5 / 3.5 / 4 / 3.5. Neither sighted reader
recognized the hand or panels crossing the skirt edge. Keep shortloop
as control. [Grouping fingers, removing the arc and pulling the cloth](evidence/2026-12-25-grasp/README.md)
do not give a whole-frame preference. Keep seaglass for the hand.
Both teacher-only readers followed the shoulder down toward the far
waist. Both draft-only readers followed the left curl instead. At
the far waist blue ribbon gives way to a sustained teal interval
in the teacher. The interval is absent in the draft. [The far wing](evidence/2026-12-25-farwing/README.md)
restores teal at y680 but the pale facing covers it too early near
the lap. Opening the falling bow covers more arm and adds blue high
on the strip. Whole reads tie. Retain waistwing as a study and
seaglass as control. [Following the edge](evidence/2026-12-25-lapedge/README.md)
from far arm to facing reveals a shared turn with the train.
Both local readers favour winglap for its longer teal return. Whole
reads tie. Keep winglap for that junction and shortloop as whole
control. Right-side crops retain a near-vertical torso in the teacher.
All four draft readers saw a largely frontal face. In the
[head windows](evidence/2026-12-25-headframe/README.md), both isolated
faces read slightly left. Only the widest pair suggested a difference.
A stronger turn and nod together won one whole read. The reverse
order tied and the local reads did not corroborate it. Keep winglap.
Exposed warm runs are similar just below the eyes but longer on
the lower cheek. At y325 the near lock interrupts the face. At y345
the face ends first. [Separating the two borders](evidence/2026-12-25-cheekturn/README.md)
shows that moving the curl transfers nine samples of exposed skin
between its banks. Both local comparisons include winglap among
their first choices and both whole reads tie. Keep winglap. Its
whole review gives A4 B4.5 C4 D3.5 E4.5 F4 after rechecking a
perceived extra limb against the sleeve and hand. No axis contested.
One reader finds the hand angular and contact unclear. The
[wrist study](evidence/2026-12-25-wrist/README.md) keeps roundpad
for the thumb and winglap as control. Both local readers preferred
the rounded pair. Moving the wrist loses palm coverage and joins
thumb ink to the skirt. Whole reads tie. Roundpad scores A4 B4 C4
D3.5 E4.5 F4 with no contested axis. Pause hand changes. Both readers
prioritise the dark lap. [Separating navy from teal](evidence/2026-12-25-laprise/README.md)
identifies the y780 spans as trim-like. Continuing the dye around
the hip joins two separated crossings into a dark loop at x730.
Keep roundpad. The teal return still begins farther to the right
at y820. [The pocket beside the wrist](evidence/2026-12-25-pocket/README.md)
opens when the facing loses extra drop and retains blue when the
lateral spread subsides. Pair diagonals across the fold to prevent
intermediate poses cutting through the facing. Carry hipgrain for
the fold and roundpad as whole control. Hipgrain scores A4 B4 C4.5
D2.5 E4 F3.5. Neither reviewer reads the hand or skirt crossing
clearly. Stop hem changes. [Turning the palm](evidence/2026-12-25-palm/README.md)
narrows the taper but crowds the fingers. Both local readers
prefer hipgrain and both whole reads tie. Omitting interior ink
restores visible gaps without a consistent preference. Retain
roundpad as whole control. Stop finger and thumb changes.
Two native readers also misplace the teacher mouth near the chin.
[Withholding each mark](evidence/2026-12-26-read/README.md)
elicits false positives even at twice native scale. Both enlarged
readers recognize the teacher mouth but each also reports one
on a mouthless draft. Keep the two marks. The recurrent third
window at (320,960) follows the projected rose light over the
skirt. Its outer bank turns away early and its inner bank jumps
outward. [One light, two exits](evidence/2026-12-26-rose/README.md)
shows that changing fall and spread preserves one interval.
The teacher has two, joined briefly above the bottom cleft.
Keep forklight for that crossing, roundpad as whole control.
No reliable whole preference. A4.5 B4.5 C4 D3 E5 F4, D2/4
adjudicated by a third read of 3. Both primary readers prioritise
expression. Two of three find the hand unclear. [Relocating the reflection](evidence/2026-12-26-glint/README.md)
and splitting it at fixed area leaves no consistent difference in
gaze at native head scale. Both whole reads tie. Keep forklight
unchanged. At the near outer corner the front lock already covers
the lash tip. The teacher's dark turn extends beyond the current
face support. [Supporting the outer corner](evidence/2026-12-26-temple/README.md)
shows that the new lash leaves the old face in nine poses. The
wider arch carries both lid returns. Veillash keeps the old curl
(A4 B3.5 C4.5 D3.5 E4 F4.5). Tuckcurl releases it only by the eye
(A4 B4.5 C4.5 D3 E4 F3.5). Neither clears the gate. Pause face
changes. All four whole readers prioritise pose and lap. The palm
interrupts the selvedge, yet three miss the crossing. [Separate the background turn from the far fold](evidence/2026-12-26-bank/README.md).
Returning the blue bank shortens its run at x60 from 106 rows to 33
(teacher 26). Both local readers include the return alone among
their first choices. Spreading the far knee adds no consistent benefit.
[The second return](evidence/2026-12-26-turn/README.md) leaves a pale rib
between two cool intervals below the knee. Keep boundhem for that
construction and lipbank as control. Local readers split and neither
whole reader sees a clear change in pose. The hand touches the train
on the opposite side. Pause bottom-edge changes. Between x75 and
225 the first sustained teal rises 94 rows in the teacher and 49
in all four drafts. Both ends map inside the existing hanging bolt.
[Drawing the facing in over the knee](evidence/2026-12-26-knee/README.md)
retains the left tip and the lower rib. Opening the throat pushes
the tip 26 units right. Both local readers prefer the two original
tip positions together. Both whole reads tie. Keep drawknee for
the upper arch, boundhem as control and pause facing changes.
At y755 only the underlock remains. The rear fall tapers out by
y742 where the teacher still has a broad fork closing at the frame.
[Opening the hair below the cuff](evidence/2026-12-26-wind/README.md)
delays overlap from y703 in windjoin to y737 in gust. The two
sheets still crowd each other near the cuff. Four local readers
prefer drawknee and whole comparisons are weak. Keep drawknee.
The apparent stray line on the lap has a stronger counterpart in
the teacher. Preserve the light and tension line. The archived
shoulder fork ends above y556 and leaves the lower arc identical
in all eleven turns. [Freeing the outer strand](evidence/2026-12-26-stream/README.md)
opens a second interval beside the sleeve. Keep liftrim for the
strand and drawknee as whole control. Four-way whole reads tie.
At y640 teacher mint reaches x966. In liftrim the background
swell ends at x944 and the rear sheet covers it from x929.
The [joint test](evidence/2026-12-26-air/README.md) closes this question.
The whole-figure gate remains open.
Use draw check with --ref image.jpg --pane 1024 outside
the isolated build for likeness reviews. A draft-only read can test legibility but not likeness.
Do not infer expression or a correct seated silhouette from the absence of a complaint. Sealed material remains closed.

### Historical checkpoint before the seated study

**The current advance is R1c**, the whole figure drawn. `A-full-figure-v1` is structurally whole: 31
objects, 57 parts, every one declared, 4,739 faces, every visible cut computed by the depth engine, the
build byte-identical on rebuild, no image read. Its own accept line T1–T3/T5/T7 passes; T4 is partial.

**Its review pair, independent and sighted, put the picture at A3 / B3–4 / C2–3 / D0–3 / E4–5 / F1–3**
with D and F contested (`evidence/reviews-r1c/`). The pair's agreement, independent of the rubric, is:
the hand is a mitten; the viewer-left shoulder is unreadable; the background composition is deleted;
the face is frontal and wide-eyed; and — the strongest — **the figure does not read as seated**, because
the dark lower mass sits detached at the left of a symmetrical dress bell. That last one is identity,
not craft, and the v1 self-review's "T6 cleared" missed it. **No art verdict is claimed.**

**W1 has landed** at `e974d4e` (`A-full-figure-v2`): a contour pass, layered eyes, a hand with four
finger masses, and her far arm from the cuff. The pass was too broad — same-garment panels got outlines
and read as a mesh — and the face is still frontal; W2 owns both, with the seated lap, the field and the
hair.

**W2 has landed** at `90ff009`, and its independent pair puts it at **A3 / B4 / C3 / D1–3 (contested) /
E4–5 / F3–4** — progress on B, C and F, still short of A, C and D. Both reviewers name the same thing:
the lower half is a pale wedge, the dark lap mass is a strip, so she still does not read as seated; the
face is startled, the bow a tube, the hair rails, and the left wave curl is a noodle. **W2b tried that
repair and was reverted** (above). The package stands at the reviewed `90ff009`; that is the revision
in front of the person.

**The recorded ratchet floor is unchanged** and is a flat-2D artifact
(`.scratch/00-tooling/baseline/`, recorded from the 2D assembly): the full figure is reference-free and
does not compare against it, and no structural sketch replaces it.

**Open gates, none closed by the figure:** the R1c rubric gate; integrated R1 acceptance;
reference-absent reproduction at the integrated level; heldout compatibility and release; transfer; and
the person's judgement at a real gate. The sealed brief
(`.scratch/35-r1-articulated-study/work/holdout-brief.sealed.md`) stays unread until he releases it and
authorizes the creator role.

**Previous proposed entry:** his reading of `90ff009`. R1c's rubric targets are **not** met, so this is a
checkpoint, not the milestone close: the picture is whole and reviewed, and which defect matters is his
perceptual call, not another blind rubric chase. If he names a defect, the next advance is that
defect's repair on the current package, on the 1:1 image, with the part library still copied
byte-for-byte; if he accepts the picture as the full image he asked for, R1c closes with the shortfall
recorded and the release pass runs; if he rejects the whole language, the next advance is a re-cut of
the figure's construction, not more marks on this one.
