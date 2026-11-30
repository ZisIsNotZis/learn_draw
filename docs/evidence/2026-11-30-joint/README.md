# 箱顶接点：一根穿过两块耳板的销

这一页记录一次**接点改稿**：同样的吊机、同样的相机、同样的画法，只把箱顶那一处换掉，然后请一位没看过说明的人看图。

> **能不能重建：能。** 这两份 YAML 用的是 `assemble` 语法（`camera` + 具名盒）；编译器 `scripts/assemble.py` 与 `scripts/draw` 的 `assemble` 子命令现在都在仓库里——`assemble.py` 自 `26b8d784` 起已被 Git 跟踪。
> 在只含被跟踪文件的检出里跑 `replay.sh`，两版 SVG 都**逐字节**重建出来，退出 0。唯一额外前提是解释器里有 numpy（`draw.py` 需要它），这不是代码缺失。
> **更正**：本页最初写的是「从公开 HEAD 或它的干净 clone 里不能重建」。那句话对作者当时的分支基线 `5b8b1f7` 成立，但对**公开 HEAD 不成立**：`26b8d784`（12:18）已经把 `assemble.py` 提交进 master，而冻结在 18:24。也就是说这条限制在写下时就不成立，不是后来才过时；已按实测改正。
> `replay.sh` 仍会先查 `assemble.py`：在早于 `26b8d784` 的检出里它按说明退出 1，不抛 traceback，也不假装通过。

## 问题

前一版（[transfer 证据](../2026-11-30-transfer/README.md)）的箱顶是两块黄色件立在红棕薄板上，中间塞一个凸块。机械上没有问题，但**两个独立读者都读不出扣合**：一位说两侧"只是贴在薄板上"，另一位说全图"没有一处闭环轮廓"。主管看图后的判断也一样。

失败的共同点不是几何有错，而是**投影里没有第三种轮廓**：凸块与黄件同色系，它露出薄板的那一段又几乎全被两侧黄件挡住，所以 1:1 下只剩"两块黄件站在板上"。

## 改稿

**首稿** — [YAML](before.yaml) · [SVG](before.svg) · [原尺寸 PNG](before.png)

![首稿：两块黄色耳板立在红棕薄板上，中间一个同色凸块。](before.png)

**改稿** — [YAML](after.yaml) · [SVG](after.svg) · [原尺寸 PNG](after.png)

![改稿：一根浅灰销横向穿过两块黄色耳板，两端露头，深色吊钩坐在销上。](after.png)

一根浅灰销横向穿过两块耳板，两端各伸出 2 单位；吊钩底缘正好坐在销顶（z 重叠 0.00）。受力路径变成：

```
吊索 → 深色吊钩 → 销（被吊钩压着）→ 两块耳板（夹住销）→ 薄板 → 箱顶
```

改动范围是**五个盒**：`+eye_pin`、`−eye_crown`、以及 `eye_left`、`eye_right`、`clevis` 的微调。`replay.sh` 会把这件事打印出来；出现第六个盒就报错。

## 证据

**干净的盲读**（[原记录](READ-CLEAN.md)）：一位读者只看 760×520 这张图，没有打开任何 YAML、SVG 或说明。他自己量出：

> 灰色在黄件所在列（x419–426、x445–453）被切断且黄件竖边连续无缺口

并据此判定销"从黄件后面穿过、两端露出"，一路读出 `吊索 → 深色块 → 灰条 → 耳板 → 薄板 → 箱顶`，还指出黄件底边与薄板顶边共线（是接触，不是悬空）。

**不计入独立证据的那一份**（[原记录](READ-KNOWN-INTENT.md)）：这次改稿之前还有一位读者，但作者的工作记忆在它读完首稿后泄露了设计意图。它那份读数**明确标注为受意图影响**，只作为对照，不算独立证据。它的价值恰好在于：它当时对凸块版说的是"全图没有一处闭环轮廓"——与上面那位干净读者对销这一版的说法相反。

**被否掉的候选**（`rejected/`）：凸块版、穿板深销版、加长销版。前两个的失败方式写在 [JUDGMENT.md](JUDGMENT.md)，含作者自己收回的三处错判（"两腿不同进深"、"PNG 字节差在元数据"、把吊钩误当成销的露头）。

## 从普通入口复验

**前置条件（必读）**：这两份 YAML 用的是 `assemble` 语法（`camera` + 具名盒），编译器是 `scripts/assemble.py`，自 `26b8d784` 起已被 Git 跟踪。所以**现在的干净 clone 可以直接重放**：只含被跟踪文件、解释器有 numpy 的树里，`replay.sh` 退出 0。**早于 `26b8d784`** 的检出才会缺这个模块，那时它会先说明缺什么并以退出码 1 停下，不抛 traceback。

**用哪个解释器（很容易踩）**：`scripts/draw` 会优先用仓库里的 `.venv/bin/python`；如果你的检出没有 `.venv`，它会退回系统的 `python3`，而系统 Python 通常没有 `numpy` / `cv2`，于是先报 `ModuleNotFoundError`——看起来像工具坏了，其实只是解释器不对。遇到就先建一个带 `numpy` 的虚拟环境再跑。

本包冻结时所用的工具版本：`assemble.py de5ab618…`、`draw.py 0c6cba8e…`、`scripts/draw 856a4081…`。今天 master 上的 `assemble.py` 与 `scripts/draw` 与冻结时**逐字节相同**；`draw.py` 已前进到 `f9b927aa…`，但它重建出的两版 SVG 仍与冻结件逐字节一致（实测）。

```sh
bash docs/evidence/2026-11-30-joint/replay.sh
```

脚本用 `scripts/draw assemble` 重建两个 YAML，与冻结的 SVG **逐字节**比较；再把首稿与改稿的盒级差异列出来，确认只在接点范围内。不需要 Chrome、参考图或 Git 元数据，从任何目录跑都可以。

```sh
bash docs/evidence/2026-11-30-joint/replay.sh --png
```

`--png` 会重新渲染原尺寸 PNG。**PNG 只作同机同环境比对**：这一步在本机（Chrome for Testing 149.0.7790.0）得到逐字节相同的文件，但**不承诺跨机器、跨 Chrome 版本逐字节复现**——同一张 SVG 在不同环境下的行过滤器与 zlib 分块选择会变，像素相同而字节不同是正常结果。脚本在这种情况下报告"字节不同，请比较像素"，不会把它当成失败。PNG 保留在证据里，不因为"不能逐字节"而被拿掉。

## 这份证据不主张什么

1. **不主张"夹紧"，只主张"托住"。** 干净读者把灰条读成"搭在耳板上"，不是"耳板夹紧销"。两种都让受力路径成立，但不是同一句话。
2. **右端露头只有约 4 px。** 读者把它列为最没把握的一处。主管看图后决定**冻结这一版、不再加长**，理由是继续在 4px 上改动不是在解决"能不能读成扣接"。
3. **只有一位干净读者。** 一次通过不等于稳定可复现的读数能力。
4. **不是受力、夹持或实际运动的验证**，只是一张图在 1:1 下能否被读出结构关系。
5. **R1a 仍暂缓**，这份证据不解除它。

## 工具入库需要什么

上一版这一节写的是「两条都还不成立」。现在一条成立、一条不成立，据实改写：

1. **作者认可 `scripts/assemble.py` 这一版就是收尾版。** 仍**未**得到这个声明。它在 `26b8d784` 里被提交，之后未改动（blob 与冻结时同为 `de5ab618…`），所以证据上已稳定，但不等于作者对它说了「收尾」。
2. **用提交后的工具，能从干净 clone 逐字节重建两版 SVG。** 这一条**已成立**：只含被跟踪文件、再加一个带 numpy 的解释器，`replay.sh` 打印 `before: SVG byte match` / `after: SVG byte match`，退出 0。判据不是「在作者机器上能跑」。

原来最紧的那条限制已解除；剩下的只是作者对工具版本的口头确认，不影响任何人核对或重建这个包。

## 远端状态

**冻结件的身份锚点是 `4f4c8eec`，也在 master 上**（该目录 17 个文件与旧分支 `dfe1384b` 逐字节相同）；更早的交付提交是 `af1ae155589591a532ebd9d233413b7d82d04919`，在分支 `evidence/4401-joint` 上。YAML / SVG / PNG 与 `replay.sh` 都在这些提交里，其哈希列在 [RESULT.md](RESULT.md)；要核对文件就按锚点提交取，不要用会继续移动的分支头（详见下一节「进了 master」）。

分支头本身只承载文字：回执、勘误、这一节。这些提交不碰任何冻结件，所以 `af1ae155` 才是文件身份的依据，分支头会一直往下走——包括因为这一页自己的修改而前进。

所以要自己核对远端，跑：

```sh
git fetch origin evidence/4401-joint && git cat-file -e af1ae155 && echo 'frozen commit present'
```

冻结件是否等于本地交付件，用 [RESULT.md](RESULT.md) 里的哈希对：远端取回的六个文件与本地 SHA-256 全部相同（`git fetch` 后逐文件比对过）。上一条写在这里的 `ls-remote` 回执只是一个时间点的快照，不应当成长期有效的引用。

### 进了 master（2026-11-30）

这个包现在也在 **master** 上。入口行与 R4 的跟进段落是照 master 当时的写法重写的，不是拿旧分支那版覆盖。分支 `evidence/4401-joint` 保留作历史，但它落后 master 很多提交，**不要 merge 它**：那会把 master 上别人这几天的入口与路线图段落回退掉。

**冻结件的身份在 `4f4c8eec`，这是一个不会再动的提交。** 那一个提交里，这个目录的 **17 个文件全部与 `dfe1384b` 逐字节相同**（逐文件 `git rev-parse` 对过）。要核对冻结件，就用这个提交，不要用分支头。

> 一个曾经漏掉的细节：搬运时 `replay.sh` 的**可执行位**掉了（`100755` → `100644`）。字节没变，所以 `git rev-parse` 看不出来，但它会出现在 `git diff --summary` 里。这个位已在后续提交里恢复；现在用 `git ls-tree` 应当读到 `100755`。本仓库在 `core.fileMode=false` 的挂载上，普通 `chmod +x` 不会被 Git 记录，写这个位要用 `git update-index --chmod=+x`。

**之后的提交只动文字，不动任何冻结件。** 所以按目录整体和 `dfe1384b` 比，会看到三个文字文件不同：`README.md`、`RESULT.md`、`replay.sh`。差异内容是：

- `README.md`、`RESULT.md`：把「不能从干净 clone 重建」改成实测结果，并保留一行明写的更正（见页首）；另补全 `before.*` 的 sha256，原先只有缩写，核不了。
- `replay.sh`：只改缺工具时的提示消息，现在指名 `26b8d784` 而不是声称模块不存在。检查逻辑未变。

四个图像、两份 YAML 与 `rejected/` 与 `dfe1384b` 逐字节相同。自己核对：

```sh
git fetch origin master
# 1. 冻结件：与旧分支逐字节相同（应为空输出）
git diff dfe1384b FETCH_HEAD -- docs/evidence/2026-11-30-joint/before.svg \
    docs/evidence/2026-11-30-joint/after.svg docs/evidence/2026-11-30-joint/before.png \
    docs/evidence/2026-11-30-joint/after.png docs/evidence/2026-11-30-joint/before.yaml \
    docs/evidence/2026-11-30-joint/after.yaml

# 2. 入口文件只增不删（应打印 0）
git diff d79bc0a FETCH_HEAD -- README.md README.zh-CN.md docs/0_ROADMAP.md | grep -c '^-[^-]'
```

**推送回执（一个时间点的快照，不应当成长期有效的引用）**：推送时远端 master 仍是 `d79bc0a`，本地 HEAD 是它的严格后代，所以这次是快进，未用 force。推完当场读到：

```
e5b76bf16c38a576d6a7fb0b47f924c72e70ee9d	refs/heads/master
```

那次推送之后再改文字，master 会继续前进；`e5b76bf1` 只是当时那一下的值。要确认现在能不能重建，重跑下面这条，不要比对上面的哈希：

```sh
git clone --branch master <repo> /tmp/joint-check && cd /tmp/joint-check
# 新 clone 没有 .venv，而系统 python3 通常缺 numpy/cv2；先给一个带 numpy 的解释器。
python3 -m venv .venv && .venv/bin/pip -q install numpy
bash docs/evidence/2026-11-30-joint/replay.sh   # exit 0, 两版 SVG byte match
```

不建 `.venv` 直接跑也能验证这套说法，只是会先看到 `ModuleNotFoundError: numpy`——那说明的是解释器不对，不是工具缺失，更不是重建失败。

## 相关

- [完整裁决与自我更正](JUDGMENT.md) —— 含三处作者自己收回的错判与两处算错的 z 高度。
- [交付摘要](RESULT.md) —— 哈希、坐标表、入口。
- 上游：[从浇水到吊箱](../2026-11-30-transfer/README.md)，这次改稿针对的正是它记录的那次失败。
