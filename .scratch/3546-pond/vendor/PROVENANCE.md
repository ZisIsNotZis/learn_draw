# CPU 工具来源

本次只拷贝，并没有改这两个工具的源码。以下 SHA-256 与当前工作区的对应文件核对一致：

| 文件 | SHA-256 | 工作区对应副本 |
|---|---|---|
| `vector_visibility.py` | `fa4c31acf8ffc622352d1feb192e4adddc7931be9cdfc046fda70b1f4d23d3fa` | `scripts/vector_visibility.py` |
| `limb.py` | `6cc0aebe0675dca1be6eab73af2a8345562076114cb5d6f891473ef994fc58d6` | `.scratch/3279-original/limb.py`，也与 `.scratch/3283-seated/vendor/limb.py` 一致 |

`visible_regions()` 接受带投影深度的三角面，计算哪些片段可见。`limb.raster()` 通过 librsvg-2 和 Cairo 把 SVG 写成 PNG，不开浏览器。拷贝是为了让这幅画离开旧画和主项目目录仍能复验，而不是建立一套新引擎。
