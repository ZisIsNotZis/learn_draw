# Gust · 28 December · R1c open

[Canthus](../2026-12-27-canthus/README.md) found 17 unchanged paired checklists in 20.
Would changing the outer silhouette as an ensemble change the read? Can a single direction
drive different hanging materials while the sitter stays planted?

From the worktree root run `bash docs/evidence/2026-12-28-gust/replay.sh .tmp/new-flat`
and separately with `.tmp/new-high rise`. Use fresh destinations. Reference used for
comparison only. The two new builds ran concurrently. Checks also run separately on matching
source included Fan regressions, nine brim attitudes per endpoint (use the current free
edge for the fringe), 11 tests each, deterministic teacher-free SVG and repeated check
renders. Each digest identifies a native draft. Edge F1 and colour distance are alarms.

|blind ID|recipe|seconds|F1|distance|SHA256|
|---|---|---:|---:|---:|---|
|68|Fan 27 reused|—|.433|27.4|f940d89faaf1c75c1e4b5902a8184549326cfd8f8c17f232006c26d6f101d8e4|
|43|Fan + gust|199.245|.436|27.8|64a717499ec9228cbcbc57cfcbf28dc8c0b6a641dac78aa39f356780cf8334c9|
|95|43 + rise|196.188|.406|30.7|c3561f0c56c89acdf872bc5fa536ac57fea251c5e9a5ca8eaa0a61dd2c7037cb|

## Mechanism and limits

43 changes the fork, trailing brim, sleeve fullness and cuff, adjacent hair and sash together.
Only 43 vs 95 isolates direction. Rotate successive free hair segments progressively,
transport both daughter frames, lift the unsupported brim with the opening fixed, swing
both ribbon tails and sash leaves unequally about their attachments. Seven samples from
horizontal left to 30° up in 5° steps passed transfer.py including branch joins,
projected lengths, selected crossings and fixed supports. No continuous collision proof.

|screen landmark|43|95|
|---|---|---|
|fork|(88,299.5)|(144.2,211.2)|
|loop tip|(126,473)|(90.4,380.4)|
|long tail|(432,611.6)|(419.8,466.7)|
|short tail|(563.5,664.1)|(525.4,617.6)|
|far sash y|722.3|638.1|
|brim tip y|461.2|444|

Hair lengths stay 561.4/494.1/272.0. Projected tails grow 301→314.9 and
209.9→216.9. This is art direction, with no fabric strain or fluid model.

## Independent reads

Run `.venv/bin/python scripts/portrait_scores.py < docs/evidence/2026-12-28-gust/checklists.txt`.
Both primary readers located the seated figure and upper-right head and sampled the pink
shard at x717 (127,204,191). A saw 43/68/95, B saw 68/43/95.
Every plate scored A 4/5/4/3/3/4 and B 3/5/4/2/3/3. No two-point dispute.
Both failed E1 and E6 despite passing D5 and E4. The visible hand alone does not
establish the arm path across the lap. No promotion.

* A narrowly preferred 43's sweep and tail. 95 lifts the loop and kinks the tail,
  with an apparent colour fragment. Angular lap transition and frontal eyes persist.
* B tied 68 and 43. 95 changes the negative space across the chest and loses likeness.
  Blank forward expression and simplified sky remain.
* Two native-first readers started at opposite ends. Both saw a still sitter and
  leftward drift, neither identified rising air unprompted. Both favoured 95 for
  motion coherence after comparison. One questioned the seat support. A fifth
  reader starting with 43 saw a quiet downcast sitter reaching toward her skirt,
  then flagged weak lashes, blunt framing and confusing skirt overlays against the teacher.

## Check the interpretation

At y310 left/right edge sky widths (20 RGB tolerance) teacher,68,43,95 were
35/28, 81/48, 29/43, 0/31. At y330 they were 0/11, 34/31, 0/26, 0/11.
In 95 the loop leaves frame at y310. At y600 the mint run was 792–800, 798–836,
798–806 respectively for the first three. Discard 95's seed (800,630), now on the
raised sash. Compiled bodice ends x797 and cuff or puff begins x837/808/821.
The apparent blue fragment warrants attention to fold readability. owners.py finds
one combined ribbon component at half-row samples for both, with two major blue
regions each. In 95 these span x418–529 y454–479 and x509–586 y580–636.
No evidence here for painting over a geometry gap. Sub-row breaks remain possible.

43's panes include train ending x883 at y960, cuff to underlock at x919 y630
and iris x714–750 y280. 95 includes bow x574–694 y540, same train and lock
x198–235 y280. Both have far arm ending x606 at y675, blouse at x665,
and four finger starts at y890, x842/854/860/866. A perceived missing crossing alone
does not justify exposing hidden fingers.

Changing gaps and creating legible paired motion left all within-reader scores
unchanged. Keep Fan for likeness. Next test a shared projected pose for gaze,
shoulder turn and forearm landing against seated support. Require a coherent
single-image action read before further wind or surface refinements.
