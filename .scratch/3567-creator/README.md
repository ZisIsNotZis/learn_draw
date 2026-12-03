# 末班以前｜冻结版

**Python setup:** From the repository root, run `scripts/check-env` first (2: no interpreter; 3: missing Python dependencies; both print setup instructions), then return to the directory specified below.

冻结时间：**17:48:02 +0800**。盲读请只打开 [`frozen/late-stop.png`](frozen/late-stop.png)，不要把画名、本说明或过程给读者。只问：「你先看到什么？请指出画里一处让你这样看的地方。」原尺寸 1200 × 840；SVG 同尺寸，画面无字。

| 冻结文件 | 大小 | SHA-256 |
|---|---:|---|
| `frozen/late-stop.png` | 459790 B | `e180579b6e4b474d5aea5f214e092a293cfd8cef9183b728bb19083ba8021e05` |
| `frozen/late-stop.svg` | 209286 B | `7242b8560d1c7c51fa0618431322b061982353bf2a651e925780ddb20b1c507b` |

## 重建与复验

从本目录运行，给 `--out` 一个尚不存在的目录，冻结品不受影响：

```sh
../../.venv/bin/python -B paint.py --out rebuilt
../../.venv/bin/python -B verify.py frozen
```

`paint.py` 是全部画面源码；手绘形状与固定种子的笔触都在里面。无外部素材，CPU 仅依赖交接的 `../3567-transfer/toolkit/` 及其 Python/系统库（NumPy、librsvg、Cairo、GObject）。SVG 自包含。`verify.py` 会从另一个空目录重建并逐字节对照冻结品，另验证遮挡不依赖支面输入顺序、前后深度对调时遮挡消失，以及尺寸与无字条件。若要复现初次大形入口，可运行 `../../.venv/bin/python -B paint.py --study --out rebuilt-study`；这个入口使用最终源码的简化样式，不承诺与首次大形的历史快照字节相同。

## 作者自查（不用于盲读）

前柱在相交高度沿两侧连续下接地面，铜色颈肩和背腹轮廓在各自柱边断开；柱外仍可分别看见完整的吻、耳和明显宽于积水线的尾巴。完整的狐绘制在后支面，立柱可见面由 CPU 深度比较计算，没在狐路径上手擦一块。静态图没让末班车到达，也不把狐狸正在跑或停当成能判定的内容。自查不代替独立盲读。首图前的判据见 `INTENT.md`；返工和过程时刻见 `PROCESS.md`。
