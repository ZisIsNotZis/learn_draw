# Receipt — the binding defect the person found, and what was done about it

Two observations arrived against this slice. Both were right, both are fixed, and this file records
what was wrong in my own work rather than only what now passes.

## What was reported

> 我把交付 PNG 换成了对照图，现在两张图完全一样，README 里的一键验收却还是 PASS。把比较按这两张图
> 重算，两臂都是 162 像素，这时门才变红。作为读者，我需要能从交付的图片本身重现那项差异，拿错图片时
> 验收要能指出来。膝盖那项在整张黑图上仍得到 2 cm…
> — receipt `/var/tmp/learn-draw-evidence-binding.NFZ222/receipt.json`

> 请据实核对这条视觉边界和 README 表里与 comparison.json 不一致的角度…
> — the same note, on the table

## Three defects, in order of severity

| # | defect | what it was | fix |
|---|---|---|---|
| 1 | **the gate trusted a stale comparison** | it read `evidence/comparison.json` and never recomputed it, so a swapped PNG passed | the gate recomputes the comparison from the shipped SVG+PNG and compares; every record carries both SHA-256 |
| 2 | **a measurement that did not touch the image** | the mask came from the SVG alone, so a **black PNG** still yielded a lap area and an angle | a part is visible only where the SVG places it **and** the PNG paints it in that part's own fills; a black PNG now yields `None` and fails four checks |
| 3 | **a colour count that measured the garment** | the lap's fill `#223134` is also the bib, the hip and both thighs, so "lap pixels" was really "apron pixels" — the control even scored *higher* (14897 vs 9110) | the lap's region is the SVG's own `lap-*` paths, re-rendered; the control has none |

A fourth, smaller one: the README's table quoted an angle (‑7.7°) from a measurement taken before the
mask was fixed. That is what "与 comparison.json 不一致" was pointing at, and it is now generated from
`comparison.json` rather than typed from memory.

## The "knee 2 cm" claim

It was never a measurement — it echoed `world.py`'s own constant, so it survived on a black frame. It is
gone. What replaces it is an image measurement with a stated meaning:

- `lap_front_x_cm = −33.3` — the lap's front corner, located in the PNG and converted back to the
  drawing's centimetres. It is within 2 cm of the knee joint at −33.0, which is what "the lap's front
  edge is the knee" means as pixels.
- `lap_lowest_y_cm = 50.2` — the lap's underside, exactly the slab's declared floor (45 + 5.2).
- On a black PNG both are `null`, and the gate says so: *"the lap's front edge could not be located in
  the PNG"*.

## Evidence, rerunnable

```
.venv/bin/python .scratch/3283-seated/verify.py            # exit 0 on the delivered bytes
```

| check | evidence |
|---|---|
| clean, in the repo | `RESULT: PASS`, exit 0 |
| clean, from an isolated `cp -r` copy | `RESULT: PASS`, exit 0 — `_bootstrap.py` + `vendor/` make the slice self-contained |
| clean, from a **fresh clone** of `candidate/3283-seated` (`359c054`) | `RESULT: PASS`, exit 0 |
| delivered PNG → control's PNG | exit **1**, `COMPARISON STALE`, `lap_px` 9349→105 |
| delivered PNG → black image | exit **1**, five checks: no lap plane, no seat, knee not locatable, underside missing |
| delivered SVG → control's SVG | exit **1**, path count, stale comparison, no lap plane |
| fresh clone, then the swap, then restored | 1, then 0 |

`evidence/TAMPER-TEST.md` holds the four runs verbatim with the gate's own exit codes.

## The visual boundary, corrected

The supervisor's other point: *"在控制稿里人也坐得住，差异主要是围裙是否遮住膝部和大腿的平面；凳板在两张都
只从臀后露出来。"* That is right and my earlier claim was wrong. I had written that the seat board shows
**on both sides** of her. It does not: at this camera it shows only behind the hip, and the measurement
says so — seat columns 5.9–20.0 cm, while the hip joint is at 0.0 cm. The README now states the
relation as measured, and the acceptance term is the one the picture can support: the mass sits on the
seat's plane, the board is visible behind the hip, and the board's visible area is identical in the two
builds (1509 px), which is what makes the lap the *only* difference between them.

So the comparison's claim is narrower than my first version of it, and true: **the candidate has a lap
plane whose top edge is horizontal (+0.9°), whose front corner is at the knee and whose underside is the
slab's floor; the control has no lap plane at all and a curtain instead.** It is not a claim that the
candidate looks better — that is the person's call, and the frames are there to make it.

## What is committed where

`candidate/3283-seated` = `359c054`, one commit on the published baseline `45e55c6`, 37 files: the slice,
an entry in the root `README.md`, an adjacent-slice paragraph in `docs/0_ROADMAP.md` (it closes no
roadmap item), and one line in `docs/0_STAGING.md` naming the convention this defect belonged to: *a
comparison file is a claim about two files, so it must name their digests and be recomputable*. Nothing
was pushed. The working tree here holds the same bytes as the commit (verified: the gate passes on both,
and `git status` in the clone was clean before and after).
