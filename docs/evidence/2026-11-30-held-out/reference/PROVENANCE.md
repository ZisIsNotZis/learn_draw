# Held-out reference: provenance and freeze record

`reference.png` is the frozen 800 × 600 reference for use in the `learn_draw` project. It was independently authored from scratch and rendered offline for assignment #4189. No outside assets were used: no third-party images, fonts, templates, or earlier project constructions or artwork. No imitation source was consulted. All artwork is in the self-contained `reference.svg`; `render.py` is only the rasterization helper.

## Frozen SHA-256 checksums

```text
edc3fce7da80c43b5f297e36c84ddcae0755230724fe3af1e8facfc353a4d98a  reference.png
61ad1b7c4aa94b1c406badd4325b5c58e526ee976d1c103b923a0f6e83533d90  reference.svg
6a8d2be441b302982357cb77f0ea9f0787d079bd4bc6d01c6e779cf58d68d3c4  render.py
```

## Source and offline re-render

From this directory, run `python3 render.py /path/to/reproduced.png` to reproduce the raster without modifying the frozen file. The script uses Python's standard library and the locally installed Linux shared libraries librsvg, Cairo, GLib, and GObject. The frozen render used librsvg 2.63.3 and Cairo 1.18.4. Compare with `sha256sum /path/to/reproduced.png`. Other SVG renderers or library versions may produce visually equivalent but byte-different output; `reference.png` is authoritative.

The frozen raster was opened for visual inspection. PNG chunk checksums and the decoded dimensions were checked, and a separate offline re-render matched the frozen file byte for byte.
