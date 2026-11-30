[English](README.md) | **简体中文**

<img src="assets/logo.svg" alt="learn_draw" width="200" height="40">

# learn_draw

**[R4 小展：三种支承](docs/evidence/2026-11-30-r4-gallery/README.md)** — 先看三幅作品，再看参考、失败稿和离线验收。

*把绘画当作一项可计算的手艺来学——每张图都由声明的部件、关系和深度构成，并按照事先写好的验收线逐条评判。*

**这里没有扩散模型，没有像素生成，也不把描图当作终点：交付物就是画本身，所以每张图都由具名部件拼成，几何由计算得出，可见的遮挡边界由三维深度决定，质量在交到人眼前之前就对照一条书面验收线逐项过关。**

![参考图（左）与本项目自己渲染的结果（右），各 1024×1024](.scratch/35-r1-articulated-study/evidence/A-full-figure-v1/check/side-by-side.png)

*当前推进：参考图 `image.jpg`（左）与 `A-full-figure-v1`（右）并列——25 个具名部件，每个定位点都来自关系，每条可见边界都由深度引擎算出，参考图在为布局播种之后即被封闭。并列图由 `scripts/draw check` 生成。*

这对图要看的是两个不同的断言。右图**确实**证明了这张图是算出来的：部件因为规格声明了它才存在，位置来自关系，
哪一块遮住哪一块是深度测试的结果而不是绘制顺序。它**没有**证明这是一张完成度够的画：把两边并排看，会看到姿态更僵、
身体比参考更直——因为几何只在被声明的地方是对的，其余地方只是「说得通」。这段差距是路线图里要做的事，不是流水线的故障：
这是一次老实的方法演示，按事先写好的验收线评判，而不是参赛作品。

## 快速开始

**想先画一张、改一笔？** 试试 [`scripts/draw assemble` 立体小草图](docs/evidence/2026-11-30-author-loop/GUIDE.md)：搭部件，让板绕接点转动，再用 Git 取回改前的 YAML。编译 SVG 不用浏览器；需要 PNG 读图包时仍用 `draw check`。

**想把在一幅画里看懂的手法用到别处？** 做一遍[看一幅，换一题，改一处](docs/evidence/2026-11-30-transfer/TRY.md)。

**想看一处接点怎么改到读得出来？** [一根穿过两块耳板的销](docs/evidence/2026-11-30-joint/README.md)：相机和画法都不动，只换箱顶那一处，并记下一位没看过说明的读者能说什么。注意那页开头写明的前提：冻结的 YAML/SVG/PNG 可逐字节核对，但**目前还不能从本仓库的干净 clone 重建**，因为 `scripts/assemble.py` 未被 Git 跟踪；`bash docs/evidence/2026-11-30-joint/replay.sh` 会直接说明这一点并以退出码 1 停下，而不是报一个看不懂的错。

```bash
git clone --recurse-submodules https://github.com/ZisIsNotZis/learn_draw
cd learn_draw
uv venv .venv && uv pip install -e .      # numpy、opencv-python-headless、pillow、pyyaml
scripts/draw --help                       # 整个工具链，不需要浏览器
```

把 SVG/HTML 渲染成 PNG 需要一份 Chrome 构建：`scripts/renderer.py` 会取 Playwright 缓存里最新的
`chromium_headless_shell-*`，或用 `CHROME_HEADLESS_SHELL` 指定的那一份。其余部分——度量、差分、棘轮——
不需要它。

重建截图里那张图，或重新生成它的检查包（约 25 秒）：

```bash
PKG=.scratch/35-r1-articulated-study/evidence/A-full-figure-v1
OUT=.tmp/rebuild                # 写在 $PKG 之外，随包发行的字节得以保持可校验
.venv/bin/python $PKG/source/build_full.py --out $OUT/artwork.svg --report $OUT/build-report.json
scripts/draw check $OUT/artwork.svg --ref image.jpg --outdir $PWD/$OUT/check
.venv/bin/python $PKG/source/manifest_full.py --check   # 仍是 31/31
```

**务必写在 `$PKG` 之外。** `manifest_full.py --check` 比的是该包的精确文件清单，所以覆盖
`$PKG/artwork.svg`（31/31 → 不匹配）或在包内新建哪怕一个子目录，都会让它判红。三个目标实测：
`--out $PKG/artwork.svg` 不匹配 · `--out $PKG/rebuild/...` 不匹配 · `--out .tmp/...` 31/31 通过。
写到 `OUT` 就能同时保有随包样图、它的构建报告与清单，便于并列查看与复查。

首页那张左右并列图正是 `--ref image.jpg` 的产物。**不加 `--ref`，检查包照样会写出来、照样能用，但它按设计是另一种包：**
没有 `side-by-side.png`、也没有 `region-*.png` 放大裁片（没有可比的东西），取而代之的是一张强制产出的 1:1 原尺寸
`draft-fullres.png` 加一张缩小的 `draft.png` 预览，而 `report.txt` 会写明
`no --ref given: nothing to compare against (reference-free stage)`。所以漏掉 `--ref` 不会「悄悄产出」无参考的图，
而是抽掉了比对这一项。

这段命令保证什么、不保证什么（实测，不是设想）：

- **重建是确定的。** 同一份源码逐字节产出同一份 SVG——连跑两次、跨机器、换 `PYTHONHASHSEED`，都是 `8081cf84…`。
- **随包发行的字节可校验。** `source/manifest_full.py --check` 用 `manifest.sha256` 复算包内 31 个文件（31/31 通过）。
- **但重建出的 SVG 不等于已提交的 `artwork.svg`。** 那份（`b3ca14fd…`）从本仓库任何已提交的源码状态都重建不出来：
  在动过该包几何的那三个提交上重放 `build_full.py`，分别得到 `24813b81…`、`45ea9830…`、`8081cf84…`，没有一个是它。
  首页的 PNG 由那份 `artwork.svg` 渲染而来；你重建出的是它确定的后继版本，而自最后一个这样的提交之后，包内文件一字未改。
  差异真实但低于可感阈值——librsvg 下 1048576 个像素里 35 个不同（最大通道差 2/255），Chrome 下 544 个（其中 10 个 >8/255，最大 31/255），
  全在胸前蝴蝶结上——左瓣外缘、结心、以及垂下并横过腰封的那截飘带。数字与探针脚本见 `.scratch/3269-entry-repro/`。
- **逐像素一致是「按渲染器」的承诺。** Skia 与 cairo 对近乎退化的三角形边缘覆盖方式不同，所以同一份 SVG 在两个渲染器间的差异，
  比同一份 SVG 重建两次之间的差异更大。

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
- **一张完整的全身像，构建时不看参考。** `A-full-figure-v1` 把 25 个部件合成进参考图自己的 1024×1024 画框，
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

环境由 `pyproject.toml` 声明：`uv venv .venv && uv pip install -e .`，Python ≥ 3.11。脚本通过 `scripts/draw`
包装器运行，它优先使用 `.venv/bin/python`。

改动代码或画作时的三道提交前关卡（出自 `docs/9_IMPLEMENTATION.md`）：

```bash
.venv/bin/python scripts/tests/test_scene.py                        # 基础层：63/63，不需要模型
.venv/bin/python scripts/tests/test_fit.py                          # 拟合层：21/21，需要稀疏检出里的文件
scripts/draw check .scratch/00-tooling/baseline/best.png --ref image.jpg --strict   # 无回退，exit 0
# 同一份规格渲染两次并比较 sha256                                     # 确定性
```

`scripts/tests/` 里其余套件是 `unittest` 模块，可单独运行，例如 `.venv/bin/python
scripts/tests/test_ribbon_family.py`；每个画作包把自己的一套测试放在构建脚本旁边（`.scratch/…/tests/`），
用 `python -m unittest discover` 运行。`pyrightconfig.json` 为读取它的编辑器配置 Pyright。

冒烟测试现在是分层的，因为它原先是一个跑不到自己结账行的文件：第 38 项检查读
`.scratch/13-assembly/work/fit-family.py`——那是记录下来的实验，稀疏检出里没有——所以读者在本该出现 `N/N` 的地方
拿到一个 `FileNotFoundError`，而「夹具缺失」和「几何失败」从外面看一模一样。现在 `test_scene.py` 是基础层
（63/63，不需要模型、不需要 `.scratch`），`test_fit.py` 是拟合层（21/21，用
`git sparse-checkout add .scratch/13-assembly/work` 恢复输入，否则逐项具名 `SKIP` 并 exit 3），
`test_similarity.py` 是警报：没有 `open_clip` 就具名说明，打印 `0/0 checks ran` 并 exit 0——什么都没跑时它绝不会
说 `passed`。三个文件都 import `scripts/tests/_smoke.py`，由它计数、具名跳过，绝不把失败变成无声的绿。

画图需要渲染器：一份 `chrome-headless-shell`（Playwright 缓存里，或用 `CHROME_HEADLESS_SHELL` 指定）在测过的所有窗口尺寸下都能画出冒烟测试的第一个场景
（200×200，3704 个红色像素）。完整 Chrome 也能在入口跑通，但**新建**的 Chrome 配置在小窗高度下会裁掉内容视口
（200×200 画出 0 个像素；高度 ≥ 220 就全画出），同一份二进制换到已用过的配置就正常——所以若冒烟测试出空白图，
把 `CHROME_HEADLESS_SHELL` 指向 headless shell。项目代码从不传 `--user-data-dir`。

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
- `A-full-figure-v1`：整幅全身像，参考已封闭，七条验收项在第 28 轮全部通过。

**计划中**

- 人对这张图的判读，然后是它自己的评审保留下来的手艺清单——扁平的背景色块、粗糙的手臂、
  胸结下被切断的腰线、单色头发填充、刘海没有丝线。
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
