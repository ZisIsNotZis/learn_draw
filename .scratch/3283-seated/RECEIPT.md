# Receipt — three rounds of the person finding real defects, and what each one changed

This file records what was wrong in my own work. Each round is a supervisor observation against a
specific commit; each one was right.

Base: **public master `84b1136`.** The first version of this branch sat on `45e55c6`, which was 4
commits behind; publishing it would have dropped landed work, including the `/3279` `verify.py` fix and
the README rewrite. That is round 2's second point and it was a real mistake — I built from the tip of
my own memory instead of the published branch.

---

## Round 1 — the gate trusted a file instead of measuring

> 我把交付 PNG 换成了对照图，现在两张图完全一样，README 里的一键验收却还是 PASS… 膝盖那项在整张黑图上
> 仍得到 2 cm。
> — receipt `/var/tmp/learn-draw-evidence-binding.NFZ222/receipt.json`

| defect | fix |
|---|---|
| the gate read `comparison.json` and never recomputed it | it recomputes from the shipped SVG+PNG and compares; every record carries both SHA-256 |
| the mask came from the SVG alone, so a **black PNG** still produced a lap area | a part counts only where the SVG places it **and** the PNG paints it in that part's fills |
| a colour count measured the whole garment (`#223134` is lap, bib, hip and both thighs) — the control scored *higher* | the lap's region is the SVG's own `lap-*` paths |
| the README's angle did not match `comparison.json` | the table is generated from the JSON, and a check confirms every figure in it appears there |
| "knee 2 cm" was an echoed constant that survived a black frame | gone; replaced by an image measurement (`lap_front_x_cm = −33.3`, knee at −33.0) that is `null` when the lap is not in the PNG |

## Round 2 — regional checks are not a picture check; and the wrong base

> 只改交付 PNG，把手、针眼和近侧线段覆盖，按文档重新生成 comparison.json，verify 仍然 PASS…
> 另外刚查过公开 master 是 84b1136，359c054 从旧的 45e55c6 起。
> — receipt `/var/tmp/learn-draw-359c054.L4dT52/mismatch.verify.stdout`

**The defeat:** every measure looked at the lap and the seat. A patch over the hands, the needle's eye
and part of the near edge changed neither, and `compare.py` regenerated the JSON from the patched PNG,
so the stale-comparison check agreed with the tamper.

**The fix — a whole-image claim:** *the shipped PNG is exactly the shipped SVG rendered*, byte for byte,
through librsvg-2 via cairo. A local patch cannot satisfy it unless the patcher also regenerates the SVG,
which is no longer a patch.

Reproduced on the delivered bytes (`evidence/WHOLE-IMAGE-TEST.md`), the person's exact procedure:

```
clean     RESULT: PASS (present, reproducible, whole-image, depth-derived, contacts, comparison …)
patched   FAIL SHIPPED PNG IS NOT ITS OWN SVG RENDERED full: bc47b6e82d9a vs 5d0ae18ee288
          RESULT: FAIL (1 checks)
```

The limit of this check is stated there too: it depends on this host's rasteriser, so on another cairo or
librsvg build the bytes may differ for the same SVG, and a reader there should regenerate and re-seal
rather than read a byte difference as a picture difference.

**The base:** the branch is now `7c477b3` on `84b1136`. Two doc merges were resolved additively (the
root README's implement list and `docs/0_ROADMAP.md`'s adjacent-slice section), and both were re-read
against master's current text rather than assumed.

## Round 2, the second half — the protocol's wishes versus the picture

> PROTOCOL 的旧愿望可保留为历史，但读者需要清楚知道双侧凳面、手的位置与最终画面分别是什么结果。

`PROTOCOL.md` now opens with a **term-by-term outcome table** before the historical wish text, and it
names the three terms the picture does not meet as written:

| term | what was predicted | what the picture does |
|---|---|---|
| 1 | seat board visible **on both sides** of the hip | visible **behind the hip only** (seat columns 5.9–20.0 cm, hip at 0.0). The claim was wrong; the corrected term is "the mass sits on the seat, the board shows behind the hip, and its visible area is identical in both builds (1509 px)" |
| 4 | each contact has a shadow | every support meets the floor (named constants the gate checks), but there is **one cast shadow per object**, not one per foot: the stool's three legs are not each grounded by their own patch |
| 5 | one hand at the cloth under the presser foot, one turning the wheel | **both hands thread a hand-held needle**; no hand touches the presser foot and the crank is unheld. Superseded by the outside read that asked for a legible action |

An earlier draft of that table also claimed "five contact shadows at their own footprints, stool's three
legs". Reading `seated/scene.py` showed that was written from memory and is false; it was corrected in
the same file, which is the point of keeping the receipt.

## Round 2, the third point — no `/var/tmp` path is the only way in

The receipts above live outside the repository because that is where the supervisor's runs happened. The
delivery must not depend on them: everything they demonstrate is reproducible from inside the slice with
the commands in `README.md`, `evidence/TAMPER-TEST.md` and `evidence/WHOLE-IMAGE-TEST.md`, and the
receipt paths appear only as provenance for *who found what*.

## The evidence, in one place

| check | command | result |
|---|---|---|
| acceptance, clean | `.venv/bin/python .scratch/3283-seated/verify.py` | PASS, exit 0 |
| acceptance, from an isolated copy | same, after `cp -r` to a scratch dir | PASS, exit 0 |
| acceptance, from a fresh clone of the branch | same | PASS, exit 0 |
| control PNG swapped in | `cp` then verify | exit 1, `COMPARISON STALE`, lap 9349→105 |
| black PNG | `PIL` fill then verify | exit 1, five checks |
| control SVG swapped in | `cp` then verify | exit 1, path count + stale + no lap plane |
| PNG patched over the hands, comparison regenerated | `PIL` box + `compare.py` + verify | exit 1, `SHIPPED PNG IS NOT ITS OWN SVG RENDERED` |

Committed as `7c477b3` on `84b1136`, 39 files: the slice, one README line, one roadmap paragraph, one
staging line. Nothing pushed. R1a stays parked.
