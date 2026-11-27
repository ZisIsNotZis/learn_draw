# Whole-image test — a regional check is not a picture check

The person's second receipt (`/var/tmp/learn-draw-359c054.L4dT52/mismatch.verify.stdout`) reported a
defeat of the previous gate, and it was right:

> 只改交付 PNG，把手、针眼和近侧线段覆盖，按文档重新生成 comparison.json，verify 仍然 PASS。

Cause: every measure in `comparison.json` looks at the lap and the seat. A patch that covers the hands,
the needle's eye and a segment of the near edge changes neither, and because `compare.py` regenerated the
file from the patched PNG, the "stale comparison" check agreed with the tampered state. The gate was
measuring two regions of a picture it had never confirmed as a whole.

Fix: one more claim, and it is a whole-image claim —

> **The shipped PNG is exactly the shipped SVG rendered**, byte for byte, through librsvg-2 via cairo.

A local patch cannot satisfy that unless the patcher also regenerates the SVG from the same patch, which
is no longer a patch. This is also the strongest available statement of what the two files are: the drawing
is the SVG; the PNG is that drawing.

## The reproduction, on the delivered bytes

Run inside a copy of the delivery, so nothing here leans on a checkout:

```sh
cp -r .scratch/3283-seated /tmp/x && cd /tmp/x
.venv/bin/python verify.py                    # clean: exit 0
.venv/bin/python - <<'EOF'
from PIL import Image, ImageDraw
p = 'evidence/A-seated-work/artwork.png'
im = Image.open(p).convert('RGB'); d = ImageDraw.Draw(im)
d.rectangle([430, 200, 600, 420], fill=(201, 213, 209))   # hands, needle, thread, near edge
im.save(p)
EOF
.venv/bin/python compare.py                   # regenerate from the PATCHED image, as reported
.venv/bin/python verify.py                    # exit 1
```

Observed (this host, `librsvg 2.63.3` via cairo):

```
clean:      candidate 0f34abba6ce1  control 5553554ed705  reproducible: both
            RESULT: PASS (present, reproducible, whole-image, depth-derived, contacts,
                         comparison bound+meaningful)

patched:    FAIL SHIPPED PNG IS NOT ITS OWN SVG RENDERED full: bc47b6e82d9a vs 5d0ae18ee288
            (the picture was edited away from its source, or built by other means)
            RESULT: FAIL (1 checks)
```

One failure, naming the two digests: the patched PNG's `bc47b6e8…` against the render of the delivered
SVG, `5d0ae18e…`. `comparison.json` was regenerated from the patched file and therefore agreed with it —
which is why the regional measures all stayed green, and why the whole-image check has to exist.

The other three tamper paths (control PNG swapped in, black PNG, control SVG swapped in) are recorded in
`TAMPER-TEST.md` and still fail.

## What this check depends on

It uses the same rasteriser the build used, `librsvg-2` via `cairo`, resolved through `ctypes` in the
vendored `limb.py`. On a host with a different cairo or librsvg build, the bytes can differ for the same
SVG — antialiasing of the 0.6-px thread is the most sensitive thing in the frame. So this check is a
**statement about this host's renderer**, and the report says so: a reader on another renderer should
expect to regenerate the PNG and re-seal the package, not to treat a byte difference as a picture
difference. That limit is written here rather than hidden in a passing line.
