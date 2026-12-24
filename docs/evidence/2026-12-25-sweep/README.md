# A forelock needs room for its ink · 25 December

Keep **1021 browstack** as the layered fringe study and **999 shortloop**
as the whole control. No whole rubric pass or promotion. The important
result is a rule for attaching lines. Check the depth interval between
adjacent inked surfaces against the pen tolerance as well as the fill
solver. A hidden root can still leave two visible lines.

## Construction and negative controls

Start from [1011 highpart](../2026-12-25-parting/README.md). Its higher
cleft exposed 88.12 square units of rear hair and 0.09 of brim at the
default pose. Neither surface belongs in the parting above the brow.

* **1016 vaultsweep** adds a tapered sheet rooted on the turning skull.
  Its free end follows the near orbit. It travels over the fine lock
  but below the main fan. At yaw 32°, roll −2° the previous opening now
  shows about 577 units of this sheet, 70 of skin, 50 of fine lock and
  11 of eyebrow. The top of the gap is backed by hair from the forehead.
* **1017 streamed** lifts the broad outer tooth halfway toward its
  shallower root in comb coordinates. Both partings stay fixed. The
  lower fan and finer neighbour gain room. The visible new lock grows
  to 637 units. The projected end still passes behind the outer fan
  at some angles. At the default pose centre stations 17–35 of 0–36
  clear that fan. At roll +4° only station 36 does. The sides of the
  lock can still show even when the centre is covered.
* **1018 orbitsweep** brings the tip over the orbital centre. In all nine
  poses the centre emerges and stays out through station 36. But yaw
  35°, roll −2° reveals 0.5925 square units of rear hair. The initial
  no-exposure assertion caught this. Finish the entire sweep with
  reporting enabled. Keep the failure as a counterexample.
* **1021 browstack** returns to 1017 and separates its layers in depth.
  The lock still runs behind the outer fan at the end in the default
  pose. The root is buried in every tested pose.

The yaw grid is 29°, 32°, 35° crossed with roll −2°, +1°, +4°.
probe.py checks winding and triangulates the new rim. It clips local
visible fragments to the measurement window and subtracts the old
999 fringe triangles to isolate newly revealed surfaces inside the old
outline. No additional rear hair or brim above 1e−6 in 1016, 1017 or
1021 at these poses. ends.py tests the projected centre against the
outer fan only. The strict globe checks found no iris outside either
eye aperture and retained pupil and glint area across all four studies.

## Why an apparent loop survived depth clipping

A reader saw a high loop in 1018. Both new contours actually started
at the hidden root near y153–157 in **all three** initial studies.
The step from the new lock to each neighbour was about 0.00267.
The line renderer needs a surface more than 0.004 nearer to hide a
sample. The fill solver distinguishes that separation. This explains
why measuring fill alone missed the fault.

In 1021 the lash and outer curl bound five equal depth intervals of
0.0048. Lower fan, fine lock, swept lock and outer fan occupy the
four interior stations. Do not lower the global tolerance or trim a
mark. Comparing 1017 and 1021 changes only the two sweep strokes and
one fine-lock stroke in the native SVG. All fills are identical.

pen.py checks the four frontal hair layers against depth-spanning
neighbours, then rechecks each drawn centre sample with a 1e−5 depth
tolerance for diagnosis. At the default pose 98 of 124 sweep samples
and 11 fine-lock samples in 1017 were behind another layer. In 1021
the 26 remaining sweep samples start below the crown, and no drawn
sample on these layers fails at any of the nine poses. This does
not certify full stroke widths, continuous motion or other line classes.

## Fresh Luna reads

Each new frame had a provisional report-only check. Readers r1016,
r1017, r1018 and r1021 still found stiff clothing, broad hair masses
and simplified eyes. Verified 128-square crops at (896,544), (0,736)
and (288,896) contain hair/cuff/arm, cream fold/train and train under
light. No shoulder or bow in the last two. All are outside the edit.

* At 2× (520,96,384,320), r1019a ranked 1016 and 1017 together over
  1018 then 999. Reverse order r1019b tied the set. Whole reads
  r1020a/b (1016/999/1018/1017 and reverse) weakly preferred 1017 and
  1016 respectively. Neither preference justifies carrying leaking ink.
* After correction r1022a (999/1021/1017) favoured 1021 for separation,
  r1022b in reverse preferred 1017 for apparent eye slant. Eye and mouth
  geometry did not change. Both noted a stiff, detached cheek curl.
  Whole reads r1023a/b (1021/999 and reverse) tied or marginally
  preferred 1021. No clear expression win.

## Next constraint on the cheek curl

The near curl has horizontal cross sections. After release the minimum
normal component of its width is 34–38% across the tested poses. At
nominal station 39 the three-point circumradius is 3.83 while the
half-width is 7.94. Simply rotating each section onto the normal at
unchanged width reverses triangles in six or seven intervals at every
pose. The original has none. curl.py checks the actual triangle split.
Test a broader continuous turn with a taper through the tightest return,
preserving the temple root and checking the cheek and collar overlap.

## Reproduce

Run `bash docs/evidence/2026-12-25-sweep/review.sh` from the worktree.
With an existing run directory as argument, reuse builds and the two
control checks. The trial reused 999 and 1011. Each new reference-free
build has 23,478 faces, no missing objects or undeclared parts, matching
duplicate native PNGs and verified reference/draft panes.

|draft|edge F1|colour distance|coverage|PNG SHA-256 prefix|11 tests (seconds)|
|---|---:|---:|---:|---|---:|
|999 shortloop|.320|39.4|.736|4c9bf7f661ef|reused|
|1011 highpart|.321|39.5|.735|925f074d076e|reused|
|1016 vaultsweep|.320|39.4|.735|633a94b3416f|184.594|
|1017 streamed|.320|39.5|.735|b11d36536630|183.672|
|1018 orbitsweep|.321|39.5|.735|09d87417a5cf|187.733|
|1021 browstack|.320|39.4|.735|4fda31481a83|161.059|
