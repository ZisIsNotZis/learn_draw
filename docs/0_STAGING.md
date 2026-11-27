# 0_STAGING — information that deserves filing but has no time or focus for its own home yet

Append here the moment something arrives; nothing in flight goes unrecorded. An entry is one line of
fact plus one line saying which level owns it; it is landed at the next safe point and deleted from
this file, not kept as history. This file is not a backlog of work — that is `0_ROADMAP.md`.

## Waiting to be landed

- `README.md` and `README.zh-CN.md` still caption `A-full-figure-v1` as "seven-term acceptance line met" and as the current advance; that line is the author's construction line, not the rubric, and v1 is now under W1/W2 as `A-full-figure-v2`. Refresh both with the v2 1:1 image and an honest state at the R1c release. Owner: README (public cache); facts from `0_ROADMAP.md`.
- `README.md`/`README.zh-CN.md` say the figure has "25 named parts" (it is 57 parts, 31 objects in `build-report.json`) and that the build takes "~25 s" (3–5 min on the loaded host). Both are release-pass facts for the README refresh, with the Chinese file written to match.
- `README.md` "Implemented" still says `A-full-figure-v1` met a seven-term line, and "Planned" repeats the v1 craft list; the release refresh replaces both with the R1c state and the v2 image.
- **A gate can pass while describing a picture that is no longer there** (found in `#3283` by the person, receipt `/var/tmp/learn-draw-evidence-binding.NFZ222/receipt.json`). The slice's gate recomputed nothing: it read a stored `comparison.json`, so replacing the delivered PNG with the control's left it green. Fixed in the slice (the comparison is now recomputed from the shipped bytes and carries both digests; a part counts only where the SVG puts it *and* the PNG paints it). Owner: the scratch-evidence convention — *a comparison file is a claim about two files, so it must name their digests and be recomputable*. `#3279`'s `verify.py` already had this property by re-hashing; the rule was never written down, which is why the next slice could miss it.
- **`scripts/tests/_smoke.py` refuses to start without a renderer, and that is still only a staging note** — see the entry above; `#3283` sidesteps it by rasterising through librsvg, which is not a fix for the smoke tier.
