# 石沿坐姿 · 裙褶与近腿的转弯

**[看保留的画面](kept/artwork.png)** · [SVG](kept/artwork.svg) · [与未采用试稿的整图并排](study-comparison.png)（左：保留稿；右：试稿）

浅绿裙面从腰部铺到腿上，没有再用深边把裙摆框成一件横放的东西。右侧从裙面暗部落到石沿；
撑手和髋部的承重关系保留。这一版沿用上一轮的画面，交付稿没有改动。

**这一轮试了什么，为什么没换稿。** 试稿相对保留稿只动裙面：补丁里是两处几何、两块随之改写的注释（其余差异只是行号）：
靠画面左侧那条浅褶由 4 点改成 5 点——首点 `(632,700)` 不动，后三点都改（如 `(620,725)→(609,728)`、
`(530,765)→(512,754)`），末点新锚在近膝上，于是褶尾转平、收在浅蓝袜露出的弯附近；
近腿裙口沿轮廓上靠膝的三个点各移了 1–8 px（`offset(k,44,3)→(k,52,3)`、`(k,45,-15)→(k,46,-15)`、
`(k,62,-24)→(k,60,-25)`），让上缘更像领进袜帽、弯肩多露一点。袜形、膝的基准点、髋位、石沿和撑手没改，
也没另描膝线；两版报告里的聚合量（`faces 5095`、`parts 63`）相同，是这类小改动测不出来，不是改动为零。
按整图看，褶尾确实更朝向袜弯，但更像一笔指向它，没让大腿从裙下走到弯处变得更自然；
裙口反而稍像多了个小缺口。这个取舍不值得换稿。

**读图边界。** 既有的一次自由读图（[原始回报](evidence/first-read-3951.md)）支持裙摆铺开、
两腿斜伸、手撑台沿的读法，并未验证视线能否自然走完「大腿 → 近膝」。整图自审没有看出明确改善；
本轮没有新增读者，也没有问读者两腿各在哪里转弯。这是一张裙面与坐姿承重的研究图，
**不是近膝已读通的证明**。并排图只说明改动是局部的，不评价读图质量。

## 复建这一页的两张图

只需要一个 CPython 3.14（带 NumPy 与 Pillow）和系统里的 librsvg / Cairo；3.12/3.13 实测也能复现。
不复建参考图，也不下载任何图片：
源码、测试和构建脚本都从公开提交 `84b1136f17182cee1c4be728324e2616c0677b40` 取出，
再应用本目录随包的补丁（`kept/candidate.patch` 或 `trial/candidate.patch`）。

**给这个切片单独建环境。** 仓库的通用环境允许 Python 3.11。下方用 `.tmp/3966-venv` 安装已经验证的组合，根目录的 `.venv` 可以继续用于其他研究。若已建过切片环境，先用 `.tmp/3966-venv/bin/python -V` 核对后从第 2 步继续。

**逐字节复现只承诺 CPython 3.14。** 3.12.16 与 3.13.18（都配 NumPy 2.4.6）我也在本机逐字节跑到了
下面的同一个哈希；3.12.16 配 NumPy 2.5.5 的一致是另一位复核者测的。这些都不在承诺范围内，别处不保证。
已知不行的是 3.11.18 + NumPy 2.4.6（SVG 首差 byte 10456，PNG 差 39 px，最大 3/255），没做归因：
NumPy ≥2.5 的元数据要求 Python ≥3.12（`uv pip install --python-version 3.11 'numpy>=2.5'` 报
`numpy>=2.5.0 depends on Python>=3.12`），3.11 只能配 2.4.6，所以「解释器」与「NumPy」在那里分不开。
`tools/rebuild.sh` 在 3.14 上打印「promised combination」，在 3.12/3.13 上打印「observed…not a promised
combination」并继续，低于 3.12 则**退出 3** 并说明这不是画面的问题。

```sh
# 1. 只需要一个带 NumPy 和 Pillow 的 Python 3.14；从零建（本机约 4 秒）：
uv venv .tmp/3966-venv --python 3.14.10
uv pip install --python .tmp/3966-venv/bin/python 'numpy==2.4.6' 'pillow==13.0.0'

# 2. 复建保留稿；输出目录必须尚不存在
bash .scratch/3966-figure/tools/rebuild.sh kept \
  "$PWD" "$PWD/.tmp/3966-venv/bin/python" "$PWD/.tmp/3966-kept"

# 3. 复建试稿（只随包发行它的 PNG）
bash .scratch/3966-figure/tools/rebuild.sh trial \
  "$PWD" "$PWD/.tmp/3966-venv/bin/python" "$PWD/.tmp/3966-trial"

# 4. 核对并排图与本页引用的那个差异数（只读，不改任何随包文件）
.tmp/3966-venv/bin/python .scratch/3966-figure/tools/compare.py
```

第 2、3 步各自打印一行结论并核对冻结字节：保留稿的 SVG `c10f69d4…`、PNG `5ecff2cb…`；
试稿的 SVG `1f99bf32…`、PNG `4f23d635…`。构建报告也比：新构建会多一条运行时的输出路径
（`svg` 字段），脚本先把这个字段从两边去掉再比，随包的 `kept/build-report.json`、
`trial/build-report.json` 里本来就没有它，所以里面不含任何本机路径。
`python -m unittest` 的 11 项测试全过、无跳过；
[本次运行的原始输出](evidence/tests.txt)随包。

第 4 步先把四张随包图（保留稿 SVG、保留稿 PNG、试稿 PNG、并排图）各自对回记录的哈希，
再在内存里合成并排图、与随包的 `study-comparison.png`（`5d47dbc6…`）逐像素比对，然后打印：
相对保留稿最大通道差超过 8/255 的像素共 **820 个**，落在原图 `x=[419,632), y=[700,800)`；
`y>=806` 无像素变化。换任何阈值算，任意通道有差异的像素也只有 1086 个（最大通道差 152/255，
都在同一块），所以「局部改动」是像素层面的实测，不是措辞。

它**不写**任何随包文件；要看合成结果就加 `--out 新路径`（该路径必须尚不存在）。
任一张随包图被改过——包括 `trial/artwork.png`——第 4 步都报红退出，不再静默覆盖并排图。

`tools/rebuild.sh` 开始前会确认三件事：解释器至少是 CPython 3.12（3.14 才是承诺组合，低于 3.12
**退出 3** 并说明「这不是画面的问题」，不会留下输出目录）、取出的树里没有任何图片（SVG/PNG/JPG…）、
输出目录确实还不存在（已存在则退出 2）。它只写输出目录和它自己的临时子树。

### 环境边界（实测，不是设想）

- **逐字节一致以 CPython 3.14 为准（承诺），3.12/3.13 实测也一致（观察）。** 下面这些是实测，不是承诺：
  3.14.10 配 NumPy 2.4.6（本页第 1 步钉的版本）、3.12.16 配 2.4.6、3.13.18 配 2.4.6 都得到上面两个哈希；
  3.14.10 配 2.5.4 / 2.5.5 与 3.12.16 配 2.5.5 也被测过且一致。根 `pyproject.toml` 的 `numpy` 没打钉，
  所以按根 Quick start 装出来的 NumPy 版本随日期走，与本页钉死的 2.4.6 不是一回事。
  同一份源码用 CPython 3.11.18 + NumPy 2.4.6 复建：SVG 字节不同（首差 byte 10456，在两份文件的第 17 行），
  渲染出的 PNG 有 39 个像素不同，最大通道差 3/255。没做归因——NumPy ≥2.5 的元数据就要求 Python ≥3.12，
  3.11 只能配 2.4.6，「解释器」与「NumPy」在那里分不开。所以边界写作「3.12 及以上」，
  不写作「3.14 以外都不行」；跨版本只承诺画面几乎一致。
- **PNG 字节还依赖光栅器。** `tools/raster_cpu.py` 走系统的 librsvg + Cairo（本机 librsvg 2.63.3、
  Cairo 1.18.4）。Skia 的边缘覆盖不同，同一份 SVG 在另一套光栅器上不会得到同一个哈希。
- **除 Python 外还需要系统工具：** `rebuild.sh` 用 `git`、`patch`、`tar`、`cmp`、`find`、`sha256sum`；
  `raster_cpu.py` 通过 `ctypes` 载入 `librsvg-2`、`cairo`、`glib-2.0`、`gobject-2.0`。
- **不需要浏览器、不需要参考图、不需要网络**（除第一次装 numpy/pillow）。
- CPU 时间：空白检出上保留稿实测 83 秒（含 11 项测试的 61 秒），试稿同量级；首次装依赖几秒。

## 这个切片里有什么

| 路径 | 是什么 |
| --- | --- |
| `kept/artwork.svg`、`kept/artwork.png`、`kept/build-report.json`、`kept/candidate.patch` | 交付的那张图及其输入 |
| `trial/artwork.png`、`trial/candidate.patch`、`trial/build-report.json` | 唯一一轮没被采用的试稿；SVG 用哈希核对，不随包发行 |
| `study-comparison.png` | 两张整图并排；`tools/compare.py` 只核对，不重写 |
| `tools/rebuild.sh` | 从固定提交 + 补丁复建任一张，并核字节 |
| `tools/raster_cpu.py` | SVG → PNG，走 librsvg + Cairo，无浏览器 |
| `tools/compare.py` | 对回四张随包图的哈希，并把并排图与上面的差异数逐像素复核 |
| `evidence/first-read-3951.md`、`evidence/tests.txt` | 既有自由读图的原始回报；复建时的测试输出 |
| `evidence/RESULT.md` | 在干净检出上跑完上面四步与两个负控的实测记录 |
| `MANIFEST.sha256` | 随包文件的哈希；`sha256sum -c MANIFEST.sha256` |

## 发布资格

- **代码与方法**沿用仓库的 AGPL-3.0（见仓库根 `LICENSE`）：补丁、构建与比较脚本、这份说明。
- **画面不是。** 仓库根 `README.md` 已声明：从第三方参考图 `image.jpg` 学出来的渲染与对照图
  不在 AGPL 授权范围内。`kept/`、`trial/` 下的 SVG/PNG 和 `study-comparison.png` 属于这一类，
  按仓库既有做法只作为这类研究的必要参照保留。
- 复建不需要 `image.jpg`，也不需要 `.scratch/` 里任何别的目录；本目录之外唯一的输入是那个固定提交。
- 没有新画法，没有新增读者；公共底板与 R1a 未动。
- 保留稿的 SVG 与 PNG 都与 #3951 的交付件逐字节相同（`cmp` 验过），所以本切片没有另起一版画面。
  **这一条只能在作者的工作树里核**：#3951 的目录不在公开提交里，读者能核的只是这里冻结的两个哈希；
  它不影响复建（第 2 步的 `cmp` 只用本目录的 `kept/`）。

## 从哪里进

这个目录自己就是入口：上面的图与取舍不必先读别的页面。在公开检出里它是
`.scratch/3966-figure/`；根 `README.md` 与 `README.zh-CN.md` 的「先看图，再验图」小节各有一行指向本页，
所以不必先知道路径。
