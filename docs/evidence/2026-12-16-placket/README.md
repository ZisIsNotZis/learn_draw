# 门襟的宽度也要服从遮挡

固定 splay 的构图、机位、衣片、手和线条。假如门襟被结带和腰带截断后中间又消失，胸腹之间就可能缺少连续的结构提示。逐点求最近三角面并核对渲染器输出的线段，结果排除了这个解释。

从领口到腰间，门襟 191 个采样点依次落在颈后 24、右领后 6、结带后 90、可见 61、腰带后 10。可见段在画面中从约 (669,584) 到 (652,676)，中间无断点。腰带上下沿各 97 点均可见。两道长褶各留有连续的 31 和 42 点。采样数不等于长度，几何连续也不能证明人能读懂衣服。

## 线头越界

中线被深度截断后，9.5 宽的圆头笔又向两端各伸出 4.75。沿被遮住的原中线检查，结带和腰带上各有三个采样点仍落在圆头内。facing 只让门襟这道缝在衣料上的宽带复用衬衫可见填色区域作为 SVG 裁剪域。所有边界由三角面深度生成，轮廓线仍能跨在物体边缘。此法依赖同一衣片没有另一层自身折回挡住门襟。

Chromium 在两个 SVG 上对同一组位置做 elementsFromPoint 命中测试。旧版六点全命中门襟，新版六点均未命中，两版中点都命中。这个测试检查描边覆盖范围，不代表最终色彩差异。隔离重建 11 项测试通过，用时 118.331 秒。两次整图渲染摘要相同。破坏告警 edge F1 0.260、色距 47.9、覆盖 0.685。未更换基线。

- SVG SHA256 `0e7a92a228d56ee9a1f07535055fb4866d0f133d8ab5109d3b7643e10ef51592`
- 全图 SHA256 `a377a4dd5abefec564e56387b4f4d7db37acd87b09616e9d01b1643f412db783`

整图无提示盲读仍指出构图偏紧、结带单薄、衣褶不足、臂长手小。读者把下方浅色区域理解为腿，三个自动对照窗经复核均在裙层，不能据此添加腿或改动衣领。未做六轴评分。下一轮检查结带两翼的折回是否产生足够明确的内外面与结心遮挡，先固定尾端和人物比例。

## 复现

在仓库根目录执行，需 Node、Chromium 和项目的 Python 环境。

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
n=docs/evidence/2026-12-16-placket
d=docs/evidence/2026-12-16-return
r=$(mktemp -d "$PWD/.tmp/facing.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in splay facing; do
    bash "$d/replay.sh" "$r/$v" "$v"
    PYTHONPATH="$r/$v/$p:$r/$v" .venv/bin/python -B "$n/contact.py" > "$r/$v.log"
done
cmp "$r/splay.log" "$r/facing.log"
node "$n/probe.mjs" "$CHROME_HEADLESS_SHELL" "$r/splay.log" "$r"/{splay,facing}/$p/artwork.svg
for i in 1 2; do
    scripts/draw check "$r/facing/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$r/check$i"
done
sha256sum "$r"/check*/draft-fullres.png
.venv/bin/python -B "$d/bundle.py" "$r/check1" "$r/facing/$p/artwork.svg" --joined
```
