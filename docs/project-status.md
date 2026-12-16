# Project status

**The whole project is unfinished.** Three drawing families are verified at their own exhibition
boundaries; the reference-figure study was not accepted, and the project's own review rejected it
too. This page is the top-level answer to "what is true right now"; the earlier close-out
narrative in [COMPLETION.md](../COMPLETION.md) is an entry-audit record only — a slice's own
closure is not project acceptance. Start with [what a stranger can try](what-a-stranger-can-do.md).

## Two columns

### Already verifiable — conclusions a reader can check

| Conclusion | How to verify |
|---|---|
| The R4 gallery's three drawings — watering a plant, reading glasses on a notebook, a bucket on a wall peg — read as meant at their stated display range. | Open the [R4 gallery](evidence/2026-11-30-r4-gallery/README.md): each drawing beside its reference and its failed drafts, with the limit table. |
| The same three drawings rebuild from source, byte for byte. | The gallery README's replay instructions; the `assemble` compiler has been tracked since `26b8d784`. |
| The pin through two lugs (crate-top joint): a reader who saw nothing else said the hook meets the cross-pin, exposed at both ends. | The [joint study](evidence/2026-11-30-joint/README.md); both SVGs rebuild byte for byte from a clean clone. |
| Five pose levels at one camera position, and one revision driven by a single critique. | The [transfer exercise](evidence/2026-11-30-transfer/TRY.md) (Chinese) and the [author-loop guide](evidence/2026-11-30-author-loop/GUIDE.md). |
| The desk-sign exercise: change one angle, the panel and its two marks move together around the fixed bottom edge. | [Visitor entry §2](what-a-stranger-can-do.md) — a self-contained install plus two renders. This exercise was run and accepted by the project's owner himself. |
| The seated-figure study with its four-step rebuild: no reference image, no browser, no network. | [`.scratch/3966-figure/`](../.scratch/3966-figure/README.md) — the trial beside the kept picture, and the rebuild record. |
| Original scene studies, each with a cold read and a recoverable revision: *Before the Last Bus*, *At the Waterline*, *Under the Eaves*. | Their records under [`.scratch/`](../.scratch/): the published original beside the revision, and the version-recovery rules. |

### Evidence-bounded — claims whose boundary is all the evidence supports

| Claim | Its boundary |
|---|---|
| The reference-figure study (`image.jpg` and the articulated reproduction). | **Not accepted.** The project's own independent review pair scores it below the milestone bar; its remaining defects are the owner's reading to rank. It is study material, not an accomplishment. |
| PNG pixel-level reproduction of any drawing. | Verified in exactly one environment (WSL x86_64, Chrome 158). Other environments: untested, not claimed. |
| The beam joint's attachment point (桶梁挂点). | **A negative result of the drawing method**: flat orthographic projection cuts the through-rod into four fragments with 82/91 px gaps. No reader could read the joint; no global acceptance gate exists. The pin variant also failed to read. |
| The 61 published entry packs. | Only one was actually run end-to-end; for the rest the record asserts a documentation gap, not a failure. |
| The byte-rebuild records of the published packs. | Produced in clean `git archive` exports, not in this working tree, which carries unrelated uncommitted edits. |
| The publication channel itself. | Direct `git push` over HTTPS/SSH reached a TLS breakpoint here; one successful branch push via the API-credential path is a single verification, not a guarantee that the channel is stable. |

## Current work · 16 December 2026

The owner delegated continued work within the existing scope. See the [offline dashboard](../dashboard.html)
and [current roadmap](0_ROADMAP.md#current-state). The figure remains open. The gallery has its own
exhibition acceptance. The sealed task remains closed to the creator until released.
