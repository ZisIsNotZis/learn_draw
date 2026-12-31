**[独立创作画册、源码与离线复建](illustration/README.md)**

[English](README.md) | **简体中文**

<img src="assets/logo.svg" alt="learn_draw" width="200" height="40">

# learn_draw

**项目状态：未完成、未验收。** 当前哪些结论读者可核、哪些仍只有证据边界，见[项目状态页](docs/project-status.md)。

**[立体小草图](docs/evidence/2026-11-30-author-loop/GUIDE.md)** · 用 YAML 搭部件、改姿态，从 Git 取回一版。

**[R4 小展：三种支承](docs/evidence/2026-11-30-r4-gallery/README.md)** · 先看三幅作品，再看参考、失败稿和离线复建。

**动手练习** · [看一幅，换一题，改一处](docs/evidence/2026-11-30-transfer/TRY.md)。

**一处接点怎么改到读得出来** · [一根穿过两块耳板的销](docs/evidence/2026-11-30-joint/README.md)：相机和画法都不动，只换箱顶那一处，并记下一位没看过说明的读者能说出什么。两版 SVG 都能从干净 clone 逐字节重建（`assemble` 编译器自 `26b8d784` 起已入库）。

> **开发中。** 下方收有原创成图和读图记录。[《末班以前》](.scratch/3567-transfer/RESULT.md)由第一次接手的作者用简短画法和现成 CPU 工具完成。两位盲读者都看出立柱遮住的是同一只狐狸。可以用[本地编辑入口](.scratch/3586-edit/README.md)预览狐狸和挡板的前后关系、另存并恢复。 [《叶下》](.scratch/3546-pond/README.md)保留了深度对照，也可以[挪动大睡莲叶](.scratch/3609-pond-edit/README.md)让鱼眼露出来。两幅画共用[版本核对与恢复规则](.scratch/3628-edit-versions/README.md)。

**《末班以前》｜[看原版与「狐狸从亭外经过」的新稿，自己找回原版](.scratch/3688-late-stop/README.md)。** 原版照旧发布，新稿独立保留。

**《水线》｜[看新画怎样按盲读反馈调整龟身与水线的关系，并找回任一版](.scratch/3708-shore/README.md)。**

**《檐下》｜[看看雨里的空院、灯下的猫，以及两位没看过标题的同伴读到了什么](.scratch/3750-eaves/README.md)。** 这幅固定视角小稿用 SVG 裁剪路径，不做三维遮挡求解。

*把绘画当作一项可计算的手艺来学——每张图都由声明的部件、关系和深度构成，并按照事先写好的验收线逐条评判。*

**这里没有扩散模型，没有像素生成，也不把描图当作终点：交付物就是画本身，所以每张图都由具名部件拼成，几何由计算得出，可见的遮挡边界由三维深度决定；质量在交到等待评判的人眼前之前，先由独立的、能看图的评审按一份写好的六轴量规逐项判读。**

![参考图（左）与本项目自己渲染的结果（右），各 1024×1024](.scratch/35-r1-articulated-study/evidence/A-full-figure-v2/check/side-by-side.png)

*较早的人体关节研究：参考图 `image.jpg`（左）与 `A-full-figure-v2`（右）并列——32 个对象、62 个部件，每个定位点都来自关系，每条可见边界都由深度引擎算出，参考图在为布局播种之后即被封闭。并列图由 `scripts/draw check` 生成。图是完整的，也还没画完：它自己的独立评审给出 A3 / B4 / C3 / D1–3 / E4–5 / F3–4，尚未达到里程碑的门槛；剩下的缺陷由人来排序。*

## 先看图，再验图——两张原创成图，不需要浏览器

[![《卸货》——站在码头边的人把箱子降到下方手推车旁的接货人手上](.scratch/3279-original/out/plate1.png)](.scratch/3279-original/out/plate1.png)
[![《窗台》——一个人坐在边台上，在摊开的账本上记一笔](.scratch/3279-original/out/plate2.png)](.scratch/3279-original/out/plate2.png)

*[`out/plate1.png`](.scratch/3279-original/out/plate1.png) · [`out/plate2.png`](.scratch/3279-original/out/plate2.png)——同一个 builder，两个题材：
一对站着的人往下卸箱，以及一个人坐着记账。两张都是原创、都由代码从声明的部件画出，每条可见边界都由深度引擎决定。*

这一轮保留的坐姿研究——裙面与承重的那一层读法，以及试过但没换稿的那一版——在
[`.scratch/3966-figure/`](.scratch/3966-figure/README.md)：一张图与并排的试稿，以及四步复建；
不需要参考图、不需要浏览器、不需要联网。

新的坐姿构造研究保留扶石、两腿和两只鞋，可离线复建。独立的阶段底图工具包用历史腰部图核对严格退出码。[坐姿研究与阶段底图工具包](docs/evidence/2026-11-30-drawing-study/README.md)

整个切片——两张成图、各自渲染所用的 SVG、共享的 builder、外部读图回执和完整记录——都在
[`.scratch/3279-original/`](.scratch/3279-original/README.zh-CN.md)（[「#3279」](.scratch/3279-original/CANDIDATE.md)
只是它的练习编号，用它的人不需要知道）。要确认刚才看到的就是源码画出来的，只需一条只读命令：

```sh
cd .scratch/3279-original
python3 verify.py                                   # 需要 numpy、librsvg-2、cairo、gobject-2.0，不需要 Chrome
PYTHON=/path/to/python python3 verify.py            # 默认 python3 缺东西时，点名一个有这些东西的解释器
```

写 `python3` 而不是 `python`：Debian/Ubuntu 的标准安装没有 `python` 这个命令，短的那个会在验收开始之前就先以
`command not found` 失败。若你的 `python3` 缺这四个库，下面的快速开始会建一个带它们的 `.venv`；之后在这个目录里用
`PYTHON=../../.venv/bin/python python3 verify.py`，或者等建好再回到这一段。

四件交付物缺一件、重建不稳定、重建字节与交付不符、或任一图里写了绘制顺序，它都会以非零码退出；
缺件会被点名 `MISSING`，而且跑完仍然缺着。验收与重建是两条分开的命令——为什么必须分开，写在该目录的
README 里，运行 `./build.sh`（权限位 `100755`；若检出丢了它就用 `bash build.sh`）之前值得先读。

**先看一次独立复用：** [《渐深》](teaching/r1-reference-free-method/deepening/README.md)。

## 快速开始

```bash
git clone --recurse-submodules https://github.com/ZisIsNotZis/learn_draw
cd learn_draw
uv venv .venv && VIRTUAL_ENV=.venv uv pip install -e .      # numpy、opencv-python-headless、pillow、pyyaml
scripts/draw --help                       # 整个工具链
```

工具链的大部分——度量、差分、棘轮，以及从 PNG 检查一张图——都不需要浏览器。经 `scripts/renderer.py`
把 SVG 画成 PNG 才需要：它会取 Playwright 缓存里最新的 `chromium_headless_shell-*`，或用
`CHROME_HEADLESS_SHELL` 指定的那一份。下面那条对 SVG 的 `check` 和更下面的 `test_scene.py` 冒烟测试
会去要它，因为它们经由它作画；从 PNG 读图的命令不需要，`.scratch/3279-original/` 里的图版构建也不需要——
它走的是 librsvg，不是 Chromium。

重建截图里那张图及其全部检查包（约几分钟：深度引擎要对 4,961 个三角面两两求解）：

```bash
PKG=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
OUT=.tmp/rebuild                # 写在 $PKG 之外，随包发行的字节才一直可校验
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python $PKG/source/build_full.py --out $OUT/artwork.svg --report $OUT/build-report.json
.venv/bin/python $PKG/source/manifest_full.py --check         # 仍是随包发行字节，26/26
scripts/draw check $OUT/artwork.svg --outdir $PWD/$OUT/check  # 这条需要浏览器：它要画成 PNG
```

务必写在 **$PKG 之外**。`manifest_full.py --check` 比的是该包的精确文件清单，所以覆盖
`$PKG/artwork.svg` 会让 `26/26 entries OK` 变成 `MANIFEST MISMATCH`，包唯一能担保的那件产物就没了，
除非你再 `git checkout` 回来。重建到 `OUT`，随包的样图、它的构建报告和清单都保持原样。
（`PYTHONDONTWRITEBYTECODE=1` 是为了字面意义上的“外面”：导入该包的源码本来会在 `$PKG` 里留下
`__pycache__/`。那些目录已被 gitignore、清单也会跳过，所以不会坏事——但“外面”就该真的是外面。）把检查包写进
`$PKG/check` 不会触发清单（它跳过 `check/`），但会盖掉评审拿到的那几个文件：它把
`draft-fullres.png`、`draft.png` 和 `report.txt` 换成重建物自己的；而无参考的检查包不写并列图，随包的
`side-by-side.png` 就留了下来，和已经换掉的图对不上——所以这里写 `$OUT/check`。

重建出来的是 `da4925dc…`：确定、且不是随包的 `82e5d2d4…`。两者既不是逐字节相同，也不是逐三角相同，也不是逐像素相同：61 个填充部件里有 19 个被切成不同数量的三角形
（全图 32,058 对 32,065），所以同一个源码状态不会逐字节重现随包的那个文件。不变的是作为画面的那幅画——同样的 62 个已声明部件，其中 61 个产出了可见的填充区域（`A-left-cuff` 在这一帧里没有产出），以这 61 个 id、64 个填充元素的形式按同样顺序排、同样的填充属性，134 条描边路径逐字节相同，
每个部件自己的填充面积相差不超过 6·10⁻⁴ px²（总面积约 656,000 px²），1024×1024 下轮廓完全相同：差 0 个像素
（两帧里各有 872,368 个像素不是背景色）。
用系统 librsvg（2.63.3，经 cairo）在 1024×1024 各画一次：1,048,576 个像素里有 40 个不同，单通道最多差 3/255——其中 35 个紧挨着随包那帧里颜色不同的像素，
2 个只在角上相邻，剩下 3 个是 1/255 的单步差、其 3×3 邻域全是同一种平色，三个都在 `fill-A-bow-ribbon` 里，而这个部件确实被重新切分了（976 个三角形对 985 个）。
另有一套不同的仪器会给出更大、且容易被误读成画面差异的数字：把部件平涂、不做抗锯齿（PIL 多边形填充，按画家顺序，1024×1024），有 231 个采样点换了归属它的元素
——其中 198 个换成同一部件之外的另一部件，另外 33 个换成同一部件的另一个元素；最大的一处是 68 个采样点，在随包那帧属于 `fill-A-fold-mint`、在重建物里属于 `fill-A-fold-cream`，反方向一个都没有。
这 231 是元素边界上的采样归属，不是画面的像素：40 个渲染出来不同的像素里有 39 个不在其中，两个数不能相加。
所以准确的说法是“同一幅画、不同切分、不同字节”，而不是“同一幅画、不同字节”。至于产生 `82e5d2d4…` 的那个状态与本包源码之间
是哪个 epsilon 或输入顺序变了，这里没有查明；而源码的提交历史从未让这些字节移动过。随包的检查包是 `$PKG/check/`；`$OUT/check/` 是重建物自己的。

## 现在能做什么

- **一轮评判只消一条命令。** `scripts/draw check <art> --ref image.jpg` 一次写出一名评审所需的全部材料：
  1:1 原尺寸草图、并列图、误差最大区域的 REF|DRAFT 放大裁片（带坐标），以及含度量数字的 `report.txt`——
  按设计不给结论。
- **度量是警报，不是目标。** 边缘 F1、颜色距离、覆盖率与纯边缘差分（`cyan` 为漏画的线，`magenta` 为多画的线）
  逐轮记入日志；`.scratch/00-tooling/baseline/` 里的棘轮底线让回退看得见，而不是被当成进步。
- **写关系，不写坐标。** `scripts/relate.py` 把 YAML 规格（每个位置都相对于画框或另一个形状表达）解析成绝对几何，
  并把 `region` 节点固化成 `traced` 边车文件。
- **显示什么由深度决定。** 部件是二维画稿加一块三维支承面；三角面深度测试裁出可见片段。场景里没有任何一处声明
  `visible_ranges` 或绘制顺序——帽子在头发之后、发绺在袖子之前，都是深度算出来的结果。
- **生成的缎带。** 一条连续的双面缎带铺在计算出的支承面上，带横向拱度、有界的回折弯，以及按材质面分色的条纹——
  网格、投影和可见片段全部是编译产物。
- **带可见性裁决器的关节构造。** `scripts/articulated_construction.py` 配合 `scripts/vector_visibility.py`，
  由关节与锥度参数搭出姿态，再用精确的矢量可见性求解器校验画出来的结果。
- **一张完整的全身像，构建时不看参考。** `A-full-figure-v2` 把 62 个部件（声明 32 个对象）合成进参考图自己的 1024×1024 画框，
  不读任何图像，并用清单把字节绑定起来，`--check` 可随时复核。

## 架构

三层，方向单一：作画产出几何，几何产出图像，图像则由一套从不修改它的工具来评判。

1. **作画——关系。** 规格给形状命名，并说明它相对于画框或彼此的位置；`scripts/relate.py` 负责解析。词汇表
   （椭圆、旋转穹顶、catmull 路径、渐变带、极坐标三叶形、缎带、眼睛）是有限的，因此超过寥寥几个定位点的形状
   必须由生成器给出。
2. **深度——部件与支承面。** 部件是局部二维画稿 (u, v) 映射到三维支承面上；相机把它投到画布；重叠三角面做深度测试。
   作者只声明附着和粗略的空间关系，所有遮挡由引擎推出。`scripts/scene_render.py` 把得到的场景编译成 SVG，
   再经 Chrome 变成 PNG。
3. **评判——检查包与棘轮。** 渲染结果被度量、差分、裁片并记入日志；一位全新上下文的评审只看图，不看别的东西。
   被自身评审否决的图，绝不会出现在等待评判的人面前。

```
docs/          文档链，一个含义一个家：0 路线图 · 1 问题 · 2 目标 · 3 硬性规则（P1–P41）· 4 使用场景 ·
               5 产品 · 6 架构 · 7 接口 · 8 细节 · 9 实施
scripts/       工具链：draw.py（命令行）· relate.py · scene_render.py · renderer.py ·
               ribbon_family / ribbon_surface / ribbon_return / ribbon_drawing ·
               articulated_construction · vector_visibility · figure_scaffold ·
               spatial_sketch · similarity.py · tests/
.scratch/      记录区：NN-slug/ 练习目录（spec、work、evidence、log）与棘轮底线
inbox/ mail/   消息：向上级报告的内容，以及本项目自己的信箱
teaching/      无参考方法的笔记与公开角色卡
vendor/        第三方学习材料，submodule，从不改动
assets/        图标
image.jpg,     参考目标图与从它裁出的部件图版（研究材料，不在代码授权范围内——见“许可”）
*.png
```

`AGENTS.md` 是给在这里工作的 agent 的入口：那些优先于习惯的规则，以及一张把任何问题路由到唯一归属文档的表格。

## 如何开发

环境由 `pyproject.toml` 声明：`uv venv .venv && VIRTUAL_ENV=.venv uv pip install -e .`，Python ≥ 3.11。脚本通过 `scripts/draw`
包装器运行，它优先使用 `.venv/bin/python`。

改动代码或画作时的三道提交前关卡（出自 `docs/9_IMPLEMENTATION.md`）：

```bash
.venv/bin/python scripts/tests/test_scene.py                                    # 冒烟测试
scripts/draw check .scratch/00-tooling/baseline/best.png --ref image.jpg        # 所有差值 +0.000
# 同一份规格渲染两次并比较 sha256                                                # 确定性
```

`scripts/tests/` 里其余套件是 `unittest` 模块，可单独运行，例如 `.venv/bin/python
scripts/tests/test_ribbon_family.py`；每个画作包把自己的一套测试放在构建脚本旁边（`.scratch/…/tests/`），
用 `.venv/bin/python -m unittest discover` 运行。`pyrightconfig.json` 为读取它的编辑器配置 Pyright。

## 参与

这是一个方法写得极死的个人研究项目；动手之前请读 [`CONTRIBUTING.md`](CONTRIBUTING.md)。一句话版本：
改动的理由必须是一句关于这张画的话，而不是某个指标动了。

## 路线图

**已完成**

- 度量工具箱与棘轮（`check`、`diff`、`compare`、`ref palette`、`measure`、`log`、`baseline`、`freeze`），
  以及所有工具共用的无头渲染器。
- 关系化作画层与场景编译器。
- 二维练习阶梯——胸像、躯干、衣料、缎带、柔场、组合——直到封闭参考与完全无参考的抽身练习，
  证据都在 `.scratch/` 下。
- 缎带引擎：计算支承面上的连续带、横向拱度、回折弯、随深度可见的墨线。
- 关节构造，以及精确的矢量可见性裁决器。
- `A-full-figure-v2`：整幅全身像，参考已封闭，由 62 个声明部件（32 个对象）确定性地构建，其中 61 个出现在构建成的画面里（左袖口已构建但被完全
  遮挡）；它自己的独立评审给出 A3 / B4 / C3 / D1–3 / E4–5 / F3–4，图正在等待人的判读。

**计划中**

- 人对这张全身像的判读——哪个缺陷最要紧由他决定；然后是那个缺陷的修复，评审对点出的五处
  （坐姿与裙摆、脸、蝴蝶结、头发、左侧背景的浪）已经摆在桌上。
- 两个物件研究（一只蝴蝶结、一只无参考的手托着盘子），各建过、各在自己的图上失败两次，现按人的指示封存，
  而不是删除。
- 关节研究的完整验收：无参考复现，以及只在获准解封时才读取的密封留出任务书。
- 部件响应与姿态变化；然后是参考驱动的完整构图的插画；然后是一组有界的迁移作品，
  终点是只凭一段简短意图写出的原创画。

方向没变，而且它不是基准测试：交付物是手艺本身，所以每个阶段都自己收口——复现一张给定的画，
再在参考消失后复现它，再凭意图画出新的一张，直到一幅没有任何参数被拟合过的、星月夜级别的场景。

## 事实住在哪里

`docs/` 是这个项目的记忆，按问题而不是按日期作答：`0_ROADMAP.md`（里程碑、关卡、当前推进）、
`1_PROBLEM.md`（为什么）、`2_GOAL.md`（什么叫好）、`3_REQUIREMENT.md`（硬性规则 `P1`–`P41`）、
`4_USECASE.md`（循环与评审规程）、`5_PRODUCT.md`（作画语言与采纳的规范）、`6_ARCHITECTURE.md`、
`7_INTERFACE.md`、`8_DETAIL.md`、`9_IMPLEMENTATION.md`（命令、关卡、环境）。`.scratch/`、`inbox/`、
`mail/` 与 `teaching/` 存放记录：跑过什么、回来什么、绑在哪一版——它们保留自己的日期和失效链接，
并且永远不是某个事实的第二个家。

## 许可

本仓库的**代码与文档**是自由软件，采用 **GNU Affero 通用公共许可证第 3 版**——见 [`LICENSE`](LICENSE)。

**第三方材料不在该授权范围内。** 本仓库还包含作为研究材料使用的参考图与目标图：

- `image.jpg` —— 绘画目标（一张第三方插画）；
- `head.png`、`head_hat.png`、`hat.png`、`ribbon.png`、`cloth.png`、`dress.png`、`cutout.png` ——
  由它裁出或重绘的部件图版；
- `.scratch/**/evidence/` 下复现它的渲染结果与对比图。

这些文件仍归其原始权利人所有，收录进来仅因为这类研究需要一张参考。上述 AGPL 授权适用于本项目自己的代码、
文档与产出，不适用于它们。`vendor/` 存放第三方学习材料，遵循各自的许可。
