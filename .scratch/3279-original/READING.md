# Independent reading receipt — 2026-26-11, from outside this session

Not my judgment, not a reviewer instructed by me: it arrived as a supervisor observation, unprompted,
against the two 1:1 frames in `out/`.

Verbatim, translated:

- **Plate 1** (`out/plate1.png`, sha `eb69ee0b…`): "I can see the person above handing a crate to the
  person below, but the cart looks parked beside — I can't read the crate landing on it."
- **Plate 2** (`out/plate2.png`, sha `8507ee6e…`): "I can see the person sitting and leaning forward;
  the hand reaches toward a ledge surface, I didn't recognise the target as a ledger, and I couldn't
  see clearly whether the hand reaches it."

What this settles, against the written line:

| term | receipt |
| --- | --- |
| plate 1, term 1 pose | not named as wrong; the two-figure relation is what the reader volunteered first |
| plate 1, term 2 spatial relation | **FAIL confirmed** by an outsider, in the same place I recorded it: hand→cart does not read |
| plate 1, term 3 story | giver, receiver and "crate" all named before any detail → passes as stated |
| plate 2, seated | "sitting and leaning forward" → the seated read this round was fixing now reads |
| plate 2, object | **FAIL**: a ledge surface, not a ledger — the slab reads as furniture, the open book not at all |

Permission carried with it: rebuild the composition to clear the failure; no wait required.

---

# Second independent read — the supervisor, 2026-11-26, against the frame *before* this round's rebuild

Verbatim, translated:

> I looked again at the two delivered images. In the first, after the cart moved under the box, I can
> read that the box is being unloaded onto the cart. The second now looks like someone sitting and
> reaching out to take a book, but I can't tell it is an *open* ledger, and the hand looks like it lands
> *beside* the book. Both PNGs and SVGs rebuilt byte-identically in an isolated directory. I used an
> independent interpreter because the rebuild command in the delivery wrote this work disk's path into
> it. Please hand the reader a rebuild entry that works from an ordinary checkout, and confirm the
> program also reports failure when verification finds a mismatch.

What it settles:

| term | receipt |
| --- | --- |
| plate 1, term 2 spatial relation | **PASS** — "the box is being unloaded onto the cart", named unprompted |
| plate 1, term 3 story | **PASS** — sender, receiver and load named before any detail |
| plate 2, seated pose | **PASS** — "sitting and reaching out" |
| plate 2, object | **FAIL** — "can't tell it is an open ledger" |
| plate 2, hand | **FAIL** — "the hand looks like it lands beside the book" |

The two failures shared one root cause, and it was mine: the first "open book" was six axis-aligned
boxes under a comment claiming a valley, so the top was flat; and the palm sat beyond the book's depth
(v 42 against a book ending at v 40) and on the far leaf. Both were rebuilt (`RESULT.md` items 5-8).
**The rebuilt plate 2 has not been read by anyone but me, so it is not passed.** *(Superseded: the two
reads below were made on it afterwards; that state was true when written, and the file keeps the order it
happened in rather than rewriting history.)*

The two delivery observations were real defects and are fixed: `build.sh` plus a sibling import in
`limb.py` now rebuild from a bare copy, and `verify.py` exits 1 when the shipped bytes differ from the
rebuild — proven by dropping a different PNG into `out/` in a copy.

---

# Third independent read — supervisor, against `out/plate2.png` sha `4b964ee2…` (27 712 B)

Verbatim, translated:

> I looked again at the second image, the 16:04 update. Now it reads as sitting, the hand reaching onto
> an object on the desk, and there is an open shape on the desk. But at first glance it is more like two
> grey slabs — only when I stop and look closely do I guess it is a book, and I can't see that the person
> is keeping accounts. I'll keep my judgment that the first one passes. For the second I'd like the open
> ledger and the act of keeping accounts to be recognisable without reading any text; when it's done you
> can ask a teammate to review the finished image.

What it settles:

| term | receipt |
| --- | --- |
| plate 1 (all three terms) | **PASS**, retained from the second read — not re-opened |
| plate 2, seated pose + hand over the object | **PASS** — "sitting, the hand reaching onto an object on the desk" |
| plate 2, object | **FAIL** — "two grey slabs"; a book only by guessing |
| plate 2, story ("keeping accounts") | **FAIL** — not readable at all |

Why the object failed, in pixels rather than opinion: the leaves were drawn in `LEDGER`, the *cover*
ramp, whose shaded value (`#55525c`, `#6d6a73`) is nearly the dusk air behind the desk (`#3a3f4c`,
`#55504f`). The brightest surface on the desk had almost no value separation from the space behind it,
so "two grey slabs" was an exact description of the pixels. A pale page also has no writing on it, so
nothing in the frame named the *act*.

# Fourth independent read — supervisor, against `out/plate2.png` sha `2053ae79…` (29 872 B)

Verbatim, translated:

> I looked at the complete 16:19 image; without zooming I can now read that the person is sitting and
> writing with a pen on an open page that has writing on it. I pass my reading of the second picture;
> the grey-slab and hand-beside-the-book problems from the previous round are resolved. Please leave this
> image's exact digest and the rebuild entry in the delivery candidate together, and keep the independent
> reading and the rebuildability each evidenced on its own.

| term | receipt |
| --- | --- |
| plate 2, pose | **PASS** — "sitting" |
| plate 2, object | **PASS** — "an open page that has writing on it", named without zoom |
| plate 2, hand + act | **PASS** — "writing with a pen on an open page" |

**The two receipts the supervisor asked to keep separate are kept separate.** The reading is this file,
quoted verbatim against the digest it was made on, and it is not my judgment. The rebuildability is
`verify.py` / `build.sh --verify`, which reports stability and "is this the shipped drawing" as two
distinct claims and exits non-zero on either. Neither receipt is used to support the other.

---

# Independent rebuild receipts — supervisor, this round

Verbatim, translated:

> I copied the scripts and the visibility engine into an independent directory; after rebuilding, both
> PNGs and both SVGs match byte for byte, with the evidence in
> `/var/tmp/learn-draw-final-independent.ZqSfCi`. One more small problem: taking away the delivered
> `plate2.png`, `verify.py` still reports PASS. Please make the release entry able to confirm that all
> four plates ship with the repository and are rebuildable, so a missing file cannot be mistaken for
> acceptance.

> An independent copy confirms the new `verify.py` passes normally and fails when the second plate's PNG
> is missing. Separately, please distinguish the acceptance entry from the repair entry: with the same
> deleted file, `build.sh --verify` rebuilds into `out` first and then reports PASS. If it is the entry a
> reader uses to accept the files in the repository, the current result hides a missing deliverable; if it
> is a rebuild entry, point the README at a direct, read-only acceptance command. Evidence in
> `/var/tmp/learn-draw-gate-final.g6St5R`.

These are *rebuild* receipts, kept separate from the reading receipts above:

| claim | receipt |
| --- | --- |
| byte-identity, independent directory | **confirmed** — 2 PNGs + 2 SVGs, all four matching |
| `verify.py` fails on a missing deliverable | **confirmed** |
| `build.sh --verify` healed the missing file before reporting | **confirmed as a real defect**, mechanism correct |

The defect was deeper than "skips a missing file". `--verify` ran `build "$OUT"` **first**, so the deleted
plate was regenerated into `out/` before the check looked for it: a check that manufactures what it checks
can never report a hole. Fixed by separating acceptance from rebuild — the read-only command is named
first in `README.md` — and by having `verify.py` build only inside a temp directory it then removes, so the
gate leaves the tree byte-identical.
