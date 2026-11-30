# 坐姿构造研究 · c9x

[看 c9x 全图（PNG）](artwork.png) · [构造清单](build-report.json) · [阶段底图校验与复跑](../stage-cli/README.md)

**范围：**这是一份坐姿构造研究，不是原画复原或已完成插画。保留 c9x 的坐姿、扶石、两条腿和深色鞋。图像没有再改。两位读者仍将姿态读成站姿，因此能复建不等于姿态已得到一致判读。[上一份公开坐姿研究](https://github.com/ZisIsNotZis/learn_draw/blob/93cd64d48a1ee744a7c1baf628f56e6ea2aa590b/.scratch/3966-figure/README.md)可作为前一阶段参照。本次只在构造清单里把近鞋 `A-foot-near`、远鞋 `A-foot-far` 登记到独立的 `shoes` 对象组。R1a 继续暂缓。本候选尚未推送。

## 从公开版本的本地 Git 对象重建坐姿图

从 `learn_draw` 检出根目录，用已准备的 Python 运行（`rebuilt` 必须不存在，包目录需要可写以创建临时文件）：

```sh
python docs/evidence/2026-11-30-drawing-study/seated/rebuild_figure.py --out rebuilt
```

脚本从自身位置找仓库，不以当前目录或 `HEAD` 为准。它只从固定的[公开提交 `93cd64d`](https://github.com/ZisIsNotZis/learn_draw/tree/93cd64d48a1ee744a7c1baf628f56e6ea2aa590b) 读取 37 个 Python 构建文件，不读工作树里的源文件、参考图片或旧试稿。它在临时目录使用[候选 `figure.py`](figure.py) 和固定的 c9x 参数运行公开构建器和 CPU 栅格器。两项摘要及双鞋构造核验通过后，才写出 `artwork.svg`、`artwork.png` 和 `build-report.json`。整个脚本不联网、不安装依赖。

- **包在检出外：**加 `--repo /path/to/learn_draw`，指向已有对象的检出。浅检出只要包含该固定提交及所需树和文件对象，也可直接使用。
- **浅检出缺固定提交：**切到检出根目录，手动拉取该提交，再重跑。若提交已在、但过滤检出缺树或 blob，改用含完整对象的本地检出；也可在**新的空目录** `git init` 后执行下列命令（在 `fetch` 后加 `--depth=1` 以免拉取历史），再用 `--repo` 指向它，无需检出工作树。

```sh
git fetch https://github.com/ZisIsNotZis/learn_draw.git 93cd64d48a1ee744a7c1baf628f56e6ea2aa590b
```

- **缺依赖：**实测 CPython 3.14.10 / NumPy 2.4.6 / Pillow 13.0.0，librsvg 2.63.3 / Cairo 1.18.4。用同一 Python 环境安装 `numpy` 和 `Pillow`（`python -m pip install numpy Pillow`），并通过系统包管理器安装 librsvg（至少 2.52）、Cairo、GLib 和 GObject 运行库。例如 Debian 系可查 `librsvg2-2`、`libcairo2`、`libglib2.0-0`（部分版本为 `libglib2.0-0t64`）。不需要 Chromium 或 OpenCV。若只有 PNG 摘要不同，先核对栅格器版本；不将视觉相近当作字节一致。

[离线入口实跑回执](figure-verification.txt) · [离线入口独立复核](review/REVIEW.md)。报告列出 33 个对象组，`missing_objects` 和 `undeclared_parts` 均为空；近、远鞋在 SVG 中各有可见填充。重建与冻结 c9x 对比的完整摘要如下：

| 产物 | SHA-256 |
|---|---|
| `artwork.svg` | `0be3940bd3694d84cdff75752db3c52a705bedac11ae1c7e11e54b9b930c12fb` |
| `artwork.png` | `93328d7b80150c1277cf940ad6f83b25939f492b8848a37d449fa117f3b9468d` |

## 阶段底图是另一项校验

[工具包](../stage-cli/README.md)从同一公开提交应用 `scripts/draw.py` 的精确补丁，以**原有腰部阶段 PNG**经真实 CLI 重建 `waist` 底图登记。c9x 不是该底图，也没有晋升为成图底图。同一张腰部图相对阶段底图通过、相对成图底图失败；替换底图和已跟踪底图被删均会失败。稀疏检出未选择底图时，只比较已登记的指标，回执不会声称核过磁盘上的图。完整条件与退出码见[工具回执](../stage-cli/cli-verification.txt)。

## 鞋的风格：可对照配色，款式未知

可信的直接对照是同一公开版本的 [原参考 `image.jpg`](https://github.com/ZisIsNotZis/learn_draw/blob/93cd64d48a1ee744a7c1baf628f56e6ea2aa590b/image.jpg)（SHA-256 `322ad77c0cfd28fa040c625c55c592a54b3052ac4bea61fc31d967d8acff81fb`）。整幅和下部原尺寸均未见鞋；原图的深蓝袖口与裙边可以说明候选延续了深色衣缘的配色，不能说明原作者会画这种鞋。`dress.png`、`cloth.png`、`cutout.png`、`head*.png`、`ribbon.png` 也未提供可归属的鞋部证据；[仓库的许可说明](https://github.com/ZisIsNotZis/learn_draw/blob/93cd64d48a1ee744a7c1baf628f56e6ea2aa590b/README.md#licensing)将这些板图界定为裁切或重绘，不是同作者的独立作品。没有找到署名可靠、且能看清鞋的第二幅同作者图。**现有鞋是本研究的造型选择，不标作原作者款式。**下次只有拿到带可核署名且鞋部清晰的原图或第二幅作品，才重开这项风格判断。
