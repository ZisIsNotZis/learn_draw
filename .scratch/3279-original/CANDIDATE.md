# #3279 — publication candidate

What this file is: the record a reviewer needs to accept or reject *this candidate commit* without reading
the whole study. It states the base, the exact file list, what was verified from a clean checkout, what
still fails on purpose, and whether the slice closes the project (it does not — see the last section).
The drawing itself is `out/plate1.png` / `out/plate2.png`; their acceptance line and readings are
`PROTOCOL.md` and `READING.md`, and the measurement record is `RESULT.md`.

## Base

| item | value |
| --- | --- |
| repository | `ZisIsNotZis/learn_draw` |
| public default branch | `origin/master` at `0a28db7f1d3fec5b29a7f4eac710fedd1509824e` |
| candidate branch | `candidate/3279-original-plates` |
| commits | `537224a` (delivery + gate + roadmap note), `02de4c9` (root entry, dependency wording, `build.sh` mode, interpreter preflight) |
| changed paths | `.scratch/3279-original/**`, a status note in `docs/0_ROADMAP.md`, and the root `README.md` / `README.zh-CN.md` entry |
| not touched | no existing file modified outside those; nothing pushed; no local `.scratch` directory moved or deleted |

The branch is cut from the public default branch, not from the local detached-HEAD work tree, so the
candidate contains only what is listed below plus the roadmap note.

## File manifest (what ships)

Fifteen files. Everything the delivery needs to be rebuilt and checked, and nothing that was only a
working step.

| path | role | why it is in |
| --- | --- | --- |
| `limb.py` | the one shared builder: camera, depth, light zones, joint chain, raster | both plates import it; it is what makes the transfer claim a property of code rather than of a copied number |
| `plate1.py` | plate 1 vocabulary and relations | the picture |
| `plate2.py` | plate 2 vocabulary and relations | the transfer comparison |
| `build.sh` | rebuild entry, mode `100755` | `./build.sh`, `./build.sh --outdir DIR`, `bash build.sh` |
| `verify.py` | read-only acceptance entry | the four claims below, exit non-zero on any |
| `out/plate1.png` | shipped frame 1 | 39 006 B `0c4dc423…d307c6` |
| `out/plate1.svg` | frame 1's source drawing | 287 505 B `81df0ccf…442630` |
| `out/plate2.png` | shipped frame 2 | 29 872 B `2053ae79…b07600f2` |
| `out/plate2.svg` | frame 2's source drawing | 184 103 B `a9435411…a12471f` |
| `PROTOCOL.md` | the acceptance line written before any image existed | the line the readings are judged against |
| `READING.md` | four outsider reads, verbatim, each bound to the digest it was made on; two independent rebuild receipts | the reading receipt, kept separate from the rebuild receipt |
| `RESULT.md` | full record: proven failure paths, root causes, per-item digests | the measurement record |
| `README.md` | English entry | acceptance command named first, rebuild command second, and why they are separate |
| `README.zh-CN.md` | Simplified Chinese entry | the repository's convention; same two commands, same split |
| `CANDIDATE.md` | this file | base, manifest, clean-checkout evidence, closure answer |

Deliberately **not** shipped, and left in the local working copy: `try6/ try7/ try9/ try10/ try11/ try12/`,
`check/ check-final/ check-final2/ check-new1/ check-new2/ check-final-plate1/ check-final-plate2/`,
`probe.png probe2.png probe3.png crop-book.png`, `probe_layout.py`, `score_final.py`. They are the
placement search and its intermediate frames: they would add megabytes of superseded pictures and two
scripts that read a local `out/` path, without adding a check a reviewer can run. `RESULT.md` cites the
numbers they produced, which is the part that survives.

## Clean-checkout verification (run on this candidate)

A separate checkout of the candidate commit, not this working copy (`git clone --branch
candidate/3279-original-plates`, HEAD `02de4c9`):

| command | result |
| --- | --- |
| `./build.sh --verify` | `RESULT: PASS`, exit 0, then `shipped files left untouched by --verify`; `out/*` sha256 identical before and after |
| `bash build.sh --verify` | `RESULT: PASS`, exit 0 — the fallback documented for a checkout that lost the mode |
| `python3 verify.py` (no numpy) | named dependency sentence → **exit 1**, not a plate-shaped failure |
| `PYTHON=… python3 verify.py` | `RESULT: PASS`, exit 0 — four artifacts present, each `two runs identical=True`, each `shipped … holds`, three `depth scan … no authored paint order` |
| `rm out/plate2.png && verify` | `MISSING out/plate2.png` → `RESULT: FAIL` → **exit 1** |
| `rm out/plate1.svg && verify` | `MISSING out/plate1.svg` → `RESULT: FAIL` → **exit 1** (SVG, not just PNG) |
| after those failures: does the file come back? | **no** — it stays deleted; the gate writes only into a temp directory it removes |
| the deleted artifacts restored | byte-identical to the shipped digests; `git status --porcelain` clean after every run |

The interpreter was the repository venv (`numpy 2.4.6`); `librsvg-2`, `cairo`, `gobject-2.0` resolved
from the system. `PYTHON` selects the rebuild subprocess interpreter; `verify.py` itself is standard
library only, and stops with a named dependency sentence if that interpreter cannot import numpy or load
librsvg, rather than reporting a plate failure.

That is the same evidence `RESULT.md` records from the earlier independent runs; this round re-ran it
against the *candidate commit* rather than against the working copy, because a candidate that only
verifies where it was made is not a candidate.

## What this candidate does not claim

- **No new drawing.** Both frames are the bytes that were read and passed; publishing changed no geometry.
- **No glyphs.** `grep -c '<text' out/*.svg` is 0 for both plates. The reader's "writing on the page" is
  marks as a species: the picture says someone is keeping a record, not what the entry says.
- **No third-party material.** Both plates are original; nothing is traced from `image.jpg` and no
  reference image is included in this directory. The repository's licensing note stays as it is.
- **Not a whole-project closure.** See below.

## Does this close the project? No.

The repository's own milestone path (`docs/0_ROADMAP.md`) defines what closed means, and this slice
answers one promise inside it, not the project.

**What the slice does evidence, on its own terms**

| question (`docs/2_GOAL.md`) | evidence | scope of the evidence |
| --- | --- | --- |
| construction / attachment / pose | both plates build from declared parts; `plate2.py` prints a solver reach (`span=39.777 bones=46.0+44.0`, `elbow=…`) computed from its own shoulder | two poses: standing two-figure, seated one-figure |
| physical geometry and visibility | every visible face comes from `vector_visibility.visible_regions`; `verify.py` scans for authored paint order and finds none | small scenes, opaque surfaces |
| drawing / art | an outsider read named the sender, the receiver and the load on plate 1 before any detail; named the seated writing act on plate 2 without zooming | two frames, one reader per frame |
| object cohesion | plate 2's ledger and hand were each failed once and rebuilt until they read as one object | plate 2 only |
| reproducibility | four artifacts rebuild byte-identically from the candidate; a deleted artifact is red and stays deleted | one machine, one librsvg/cairo build |

**What remains unverified, and is not covered by the above**

1. **R1a object studies (bow, reference-free hand-with-dish)** — parked at the person's direction after
   two failed image verdicts. This slice does not resume or answer them.
2. **R1b articulated composition** — whose exit includes a reference-absent reproduction and a sealed
   held-out brief read. Neither exists here: these plates are reference-free originals of a different
   subject, which is R4-shaped evidence, not R1b's exit.
3. **R2 responsive components and pose variation** — one pose per plate; no fixed-vs-responsive
   comparison, no awkward contact case.
4. **R3 reference-based composition** — no composition modelled from `image.jpg` is in this candidate;
   the reference-closed figure lives in a separate package and is not part of this commit.
5. **R4 transfer portfolio** — two subjects and one builder is a *demonstration* of transfer, not a
   frozen task group with per-artifact independent gates; no held-out reference imitation.
6. **The person's judgment** — the four reads are an outsider's reading receipts, recorded verbatim.
   They are not this repository's acceptance for a milestone, and no internal check here is presented as
   it.
7. **Portability of the raster step** — byte-identity is per librsvg/cairo build (the repository already
   records that Skia and cairo disagree on near-degenerate triangles). The gate proves identity on a
   machine with those libraries; it does not promise identity under another rasteriser.

So: the slice satisfies the acceptance line `PROJECTS.md` records for `learn_draw` — *one original
picture whose narrative and spatial relation read on their own, with the process reproducible* — and it
leaves R1a, R1b, R2, R3, R4 open. **Closing the project needs the milestone path closed and the person's
judgment on it.**

## To review this candidate

```sh
git fetch origin && git checkout <candidate commit>
cd .scratch/3279-original
python3 verify.py                 # numpy + librsvg/cairo/gobject-2.0 are all it needs
```

Then, if you want to see the pictures rather than only their digests, open `out/plate1.png` and
`out/plate2.png` at 1:1 and compare what you read against `PROTOCOL.md`'s ordered terms. A reading that
disagrees with `READING.md` is the most useful thing you can contribute here, and it is recorded the same
way: verbatim, against the digest it was made on.
