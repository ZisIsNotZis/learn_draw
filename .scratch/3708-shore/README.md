# 《水线》 / At the Waterline

这是接在《末班以前》之后的一张新画，不是旧稿换景。题目只有一句：「天刚亮，有东西终于上岸。」作者自己选了海龟、斜穿画面的水线和低低的太阳，用项目现有的 CPU 工具画出完整场景。

| 首稿 · Original (`v001`) | 改稿 · Revision (`v002`) |
| --- | --- |
| [![首稿：一只海龟在水边，前鳍伸向沙滩](plate-a.png)](plate-a.png) | [![改稿：龟身跨过水线，前鳍伸到沙地上](plate-b.png)](plate-b.png) |
| [原尺寸 PNG](plate-a.png) · [SVG](plate-a.svg) | [原尺寸 PNG](plate-b.png) · [SVG](plate-b.svg) |

### 为什么改

[首稿的独立读者](read-original.md)只看到无字 PNG：

> 我看得出它朝着岸，但看不准它已经把身子撑上去了，还是只把鳍搭在岸边。

只把这句交给作者。与其加深鳍尖的影子，作者把整个龟身移过浪线，让壳前半和腹甲进到沙地；近侧前鳍从向前探改成弯曲向下，后鳍仍留在水侧。沙滩、岸线和天色没重画。

另一位新读者只拿到改稿的无字 PNG（文件名是 `input.png`），没有看到首稿、标题或作者说明。[他说](read-edited-blind.md)：

> 我第一眼看成一只龟横跨在水和沙的交界上，头朝右，伸在沙滩上方。

他指出斜岸线被壳挡住一段：壳左侧盖着水面，右侧盖着沙地；左侧的鳍旁有弧形水纹，右下的鳍伸到沙地上。首稿读者看到前鳍搭在沙上，但不确定身子有没有上岸；改稿读者直接用龟壳两侧的位置说明**龟身本身跨过了浪线**。这不证明前鳍已经承重，也不证明龟还在动。首稿读者把低太阳读成傍晚；两版都不把「天刚亮」或「终于」算作画面已经传达的内容。

两份独立读图记录的 SHA-256 分别对应表里的冻结 PNG。这是两次单图观察，不是对照实验。[画前判据](process.md)和[早先的改稿观察](read-edited.md)保留供查阅；前者未发给读者，后者无法确认是否隔开作者说明，不计作独立盲读。

### 找回任一版 / Recover either version

从仓库根目录运行。需要项目的 Python 环境（含 NumPy），以及系统的 `librsvg-2`、`cairo` 和 `gobject-2.0`；无需浏览器、网络或参考图。若环境不在仓库的 `.venv/`，把 `PY` 设为实际 Python 的绝对路径。不要用 `python -O`。

```sh
PY=${PY:-.venv/bin/python}
WORK=$(mktemp -d)
rev() { "$PY" -B .scratch/3708-shore/revise.py --doc "$WORK/document" "$@"; }

rev build         # 从源码重建并保存两版，当前版为 v002
rev history       # * 标记当前版
rev open v001     # 核对并打印首稿 PNG/SVG 路径，不切换版本
rev restore v001  # 恢复首稿，只切换当前版，不删除 v002
rev open          # 显示当前版，应为 v001
rev open v002     # 仍能单独查看改稿
```

可用一条命令复验全流程，并逐字节核对两版共四个 PNG/SVG 文件：

```sh
sh .scratch/3708-shore/replay.sh                 # 或 PY=/实际路径/bin/python sh ...
```

可另设 `PY` 后运行同一条命令。输出写到新的临时目录，不覆盖仓库里的冻结图；命令会打印该目录，方便查看两版。

### 这次借用了什么

复跑候选从 `0be6b8afc37d916343b8b366b7d43e08684518af` 隔离。`scene.py` 写的是这张画的两种姿势；遮挡由[仓库共用的 `vector_visibility.visible_regions`](../3567-transfer/toolkit/vector_visibility.py) 计算，PNG 由[同处的 `limb.raster`](../3567-transfer/toolkit/limb.py) 栅格化。两种姿势调用同一份工具，没有为首稿另存一套源码，也没有修改工具或[版本模块](../3628-edit-versions/README.md)。

恢复是切换当前版指向的已保存文件，不重新渲染。重建则在本次候选的共用工具和本机渲染库上，用两版冻结 PNG/SVG 逐字节核对。以后共用工具或系统库若改变，不保证仍能生成相同字节；核对失败时不要覆盖冻结文件。
