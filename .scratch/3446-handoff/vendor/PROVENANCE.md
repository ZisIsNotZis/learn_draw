# PROVENANCE — the two engine files copied into this slice

Both are byte-identical copies; neither was edited for this picture. Verified 2026-11-27 by
`sha256sum` against the copies named below, and re-checked from the published base commit `69e13c1`
when the slice was published.

| file here | sha256 | identical copy at |
|---|---|---|
| `vector_visibility.py` | `fa4c31acf8ffc622352d1feb192e4adddc7931be9cdfc046fda70b1f4d23d3fa` | `<repo>/scripts/vector_visibility.py` |
| `limb.py` | `6cc0aebe0675dca1be6eab73af2a8345562076114cb5d6f891473ef994fc58d6` | `<repo>/.scratch/3279-original/limb.py` (also `.scratch/3283-seated/vendor/limb.py`) |

`vector_visibility.py` is the depth engine: it takes the cel faces (closed outlines, each with one
depth) and returns the visible regions in draw order. `limb.py` is where `raster()` lives — the SVG
is rasterised by librsvg-2 through cairo, so the PNG is produced without a browser.

They are copied rather than imported because `.scratch/` slices must build from a source-only copy in
an empty directory with the project's `scripts/` nowhere in the path; that was tested and the pair
rebuilds byte-for-byte (see [Verify or rebuild](../README.md#verify-or-rebuild)). If `scripts/vector_visibility.py` changes upstream, this slice
does not follow it — that is the point of a copy, and the hash above is how you tell. The upstream
copy is checkable from the published base: `git show 69e13c1:scripts/vector_visibility.py | sha256sum`.
`limb.py` lives in no other committed place than `.scratch/3279-original/` — the rasteriser is the
reason it has to be vendored at all, since `scripts/` has none that runs without a browser.
