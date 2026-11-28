# 《末班以前》｜Before the Last Bus

**原版照旧发布；新稿另存。** The original remains the published painting; the revision is a separate version.

| | `v001` 发布原版 · Published original | `v002` 亭外经过 · Passing outside |
| --- | --- | --- |
| 全图 · Full painting (1200 × 840) | [PNG](../3567-creator/frozen/late-stop.png) · [SVG](../3567-creator/frozen/late-stop.svg) | [PNG](plates/art.png) · [SVG](plates/art.svg) |
| 同位置局部 · Same crop (480 × 275) | ![旧版：狐身被柱挡住](plates/v001-detail.png) | ![新版：狐背盖住立柱，脚落在台沿外](plates/v002-detail.png) |

原版的立柱把狐身挡成两段，保留了狐狸从柱后探出的感觉。新稿把整只狐狸和接地暗影移到亭外较低的路面；背线反过来遮住柱子，两脚在台沿外。位置更容易看懂，但狐狸更抢眼，柱脚交接也少了一截。这是换了一条路线，不是把原来同一条路线画得更清楚；单帧也不能确定狐狸是刚下台阶，还是沿着亭外经过。

In the original, the post breaks up the fox's silhouette, giving the impression that it is emerging from behind the post. In the revision, the fox and its shadow are on the lower pavement: its back crosses in front of the post and its paws land beyond the curb. That makes the placement clearer, but the fox draws more attention and hides more of the foot of the post. This is a change of route, not a clarification of the same route.

两张局部均从全图同一像素区域 `[640, 1120) × [540, 815)` 裁出，没有缩放或标记。旧的[狐狸／挡板编辑演示](../3586-edit/README.md)只改挡板关系，没有移这根柱子；它的版本号不属于这份交接文档。

The earlier glass-only demo uses a separate document; its version numbers are not interchangeable with these.

## 复跑并找回原版 · Replay and recover

从候选检出的仓库根运行。需要一个 Python 3.11+ 解释器，加 Pillow、NumPy 和系统的 librsvg、cairo、gobject。干净检出里没有 `.venv`，系统 `python3` 也不一定装了这些包；先跑下面的检查，缺包就装在此环境，或把 `PY` 指向你已备好这些包的解释器。渲染只用本机 CPU，无需启动服务、浏览器或 GPU。命令把图件写到新建的仓库外临时目录；需要保留时可把这个目录另存。

Run from the checkout root with Python 3.11+, Pillow, NumPy, and system libraries librsvg, cairo, and gobject. The CPU replay writes only to a new directory outside the checkout, with no server or browser. A clean checkout has no `.venv`, and a system `python3` may lack the packages: run the readiness check first, then install them there or point `PY` at an interpreter that already has them.

```sh
PY=${PY:-.venv/bin/python}     # or an absolute path to a ready interpreter
"$PY" -c 'import PIL, numpy; from ctypes import CDLL; from ctypes.util import find_library; [CDLL(find_library(n) or n) for n in ("rsvg-2", "cairo", "gobject-2.0")]'
work=$(mktemp -d /tmp/late-stop.XXXXXX)
slice=.scratch/3688-late-stop
rev() { "$PY" -B "$slice/revise.py" --doc "$work/document" "$@"; }

rev build
rev history                  # * v002
rev open v001                # 只打开；does not switch
rev restore v001             # 校验并切回原版；switches after verification
rev open                     # 当前为 v001；current is v001
rev open v002                # 新版仍可打开；revision remains available
rev history                  # * v001, v002 still listed
```

`open` 和 `restore` 均验证所选版 PNG／SVG 后给出路径；只有 `restore` 更改本地的当前版本。要再切回新稿，用 `rev restore v002`。不运行编辑器也可直接下载上表中的发布原版。

### 对照图件 · Verify the files

在同一个 shell 里运行。原版真值取自工作区项目记录所列的公开基线，而不是从候选自带的哈希反推。六行 `cmp` 分别核对原版两种格式、新稿两种格式和两张局部；一致时无输出。PNG 字节也取决于栅格化与编码库的版本；跨环境若只有 PNG 不同，不等于画面已改变，先检查尺寸和解码像素。

In the same shell, compare the restored art directly to the published Git baseline, then compare the other four files to the included plates. `cmp` is silent on a match. PNG byte parity was checked locally; encoder or rasterizer versions can affect it on other systems.

```sh
base=faa722f33e5fc5a12c510b5b3d92340ce9cc2fc8
origin=.scratch/3567-creator/frozen/late-stop
git show "$base:$origin.png" > "$work/published.png"
git show "$base:$origin.svg" > "$work/published.svg"
cmp "$work/published.png" "$work/document/versions/v001/art.png"
cmp "$work/published.svg" "$work/document/versions/v001/art.svg"
cmp "$slice/plates/art.png" "$work/document/versions/v002/art.png"
cmp "$slice/plates/art.svg" "$work/document/versions/v002/art.svg"
cmp "$slice/plates/v001-detail.png" "$work/document/v001-detail.png"
cmp "$slice/plates/v002-detail.png" "$work/document/v002-detail.png"
git status --short             # 干净检出仍无输出；clean checkout remains clean
```
