# RESULT · #4444「可见保持件」片

判词对着 `PREREGISTRATION.md`（落盘 sha `c811583d…`，落盘后未编辑）报，不重分类。
交付件：`art/keeper.{yaml,svg,png}`、`check/{one_body,visible_face}.py` + `negative_control.sh`、
`check/logs/{gate-green,gate-red}.txt`、`reads/a/READ.md`、`reads/b/READ.md`、本文件。

---

## 0. 一句话结论

**判据未达成，两位读者都记 FAIL-SLIP。** 两个人**都没有把阻挡归给我的开口销**：
A 把止推归给中间那圈深灰件（我的 `nut`），B 把止推归给左边那块立板（其实是我的 `pin.head`）。
两位都另外**明确拒绝**把棕色件当止挡——B 的原话是「形状推断而非图上明示的机构」。
这条保持件在 1:1 下**不可读**，与「画得对不对」无关，与「它有没有字面出现在图上」也无关。

**这条负结果的边界（不许升级）：**它证明的是**这一张** 1:1 正交、盒式、平涂、带隐藏面消除的图里，
读者没从像素上读出「开口销 = 挡住环的那件」这个连接关系。它**不**证明「销 + 开口销这种机构画不出来」，
也不证明换画法就没救——边界在**画法与遮挡**（`nut` 正面 + 轴侧面把横穿段中段吞掉 4745 px），
不在几何本身不可能。#4429 是同一个失败模式落在另一处形体上。

## 1. 逐条对 §1 判据

> 一位只看这张 1:1 图…的读者，能否说出**是什么阻止…沿轴线滑走**，并指出**是哪一个件、挡住哪个方向**。

| 要求 | A | B |
|---|---|---|
| 说出挡的是哪一件 | 说出：中间深灰套环 | 说出：左边立板 |
| 指出挡住哪个方向 | 「沿轴长方向两头都挡」（补充段）；右向明确挡不住 | 左向挡左；右向「没有任何迹象」 |
| 挡的是**开口销这一件** | ✗ 归给套环 | ✗ 归给立板，并主动排除棕色件 |

两人都给了方向、都给了件，**但都不是开口销**。§1 要求的是开口销（或其腿/头）这一具体可见形体挡住轴向移动。**不满足。**

## 2. 分档（§2 逐条）

- **A → FAIL-SLIP**。它读出的是「一个环套在轴上、环比轴粗、轴抽不出去」，并把环本身是否固定写在「图上没有」。这正是「只读出插进去的东西/一个环，没有把阻挡者归到开口销上」。
- **B → FAIL-SLIP**。它把阻挡归给立板，把棕色件降级为「形状推断」，等于没有从形体上把开口销认成止推件。
- **两位都不到的 PASS 线；均非 PARTIAL**（PARTIAL 要求读者指到开口销但说不清挡/不挡，两人都没指到开口销）。
- 取较差档：**FAIL-SLIP**。

`INVALID` 检查：两份 READ.md 都自述只打开 `view.png`，都自己写解码器量像素（§4 明示允许），都没有出现 YAML/SVG/README/本文件的术语（`nut`/`cotter`/`blade`/`pin.head` 零命中）。**两份读数有效。**

## 3. 门与负控原文（§3 门 4）

绿（`check/logs/gate-green.txt`）：门 3，12 条断言 0 失败；门 1，`BODY 75665 px x[99,592] y[113,360]`，`1 connected body`。
红（`check/logs/gate-red.txt`）：负控（cotter 全体 +70 x），门 1 `FAIL 2 connected body/bodies`（66198 px + 10156 px），门 3 `2 failure(s)`（`blade meets nut face: gap +70.0`、`shaft free end visible beyond the split pin`），末行 `NEGATIVE CONTROL OK`。

门 1–3 都按预登记原文跑通并留档。**但见 §4：门绿不等于读法成立。**

## 4. 门过了、读法上不成立（那一格）

这是本片最该留下的教训，预登记当时没写这一条。

**门 1 验的是「整组像素恰好一个连通域」，它不保证开口销自己是可读的一件。**

实测（`check/measure_occlusion.py` 可复跑，相机已验证固定：每个变体里立板 exact-fill bbox 都是 `x[100,161] y[138,358]`）：

- 棕色像素跨 `y113..351`，中间有**唯一一段竖直缺口**。用实色像素算缺口是 `y195..279`，用「相邻棕色行断开处」算边界是 `y[194,280]`（同一条缺口，两种边界记法）。开口销在像素上读成**上下分离的两组**，不是一个折开的销。
- 开口销完整剪影 14827 px，其中**前表面 10121 px（68%）**、**被遮 4745 px**。遮它的前三位颜色是 `(79,91,97)` 3650 px（`nut` 正面）、`(182,190,193)` 595 px（轴侧面）、`(93,107,114)` 297 px（`nut` 顶面）。被遮带是**一整段 `y170..315`**。
- 逐件移除定位：去掉 `nut` → 被遮从 4745 降到 3246（少 1499）；去掉 `shaft` → 降到 3989（少 756）；去掉 `head` → **不变**（4745）。
  ⇒ 不是单一遮挡件，是 `nut` + 轴共同在画面前吞掉开口销的中段。
- A 量对了这一点却读反了方向：它的「上 `263..365,113..194` / 下 `263..365,279..351`」两块棕色，就是我这两组；它把缺口读成「深灰环上下端外露」。

**押在判据上的含义**：读者看到的是「两个棕色块」＋「一个环」＋「一块板」＋「一根轴」。开口销这个**形体**（横穿孔、两腿向外折开）在像素上没有成形——这正是 #4429 的失败模式在新形体上重演，只是这次的切割线是 `nut` 正面和轴侧面，不是板。

## 5. 两条读数都指向同一处：销头被读成「立板」

B：`立板（x100..161, y138..358）` + `矩形轴` + `U 形卡子` + `四个棕块`。
A：`灰色长条（轴）` + `最左边竖立的灰色厚板` + `中间那圈深灰方块` + `两个棕色块`。

两人的**第一件**都是同一块：`pin.head`（世界坐标 `-64, 7x30x30`，填充 `#8d9ca1`）。
两位都把它读成**与轴无关的一块独立立板**，而它就是我用来挡销的左端销头。这说明「销头挡左」这条在画面上从未成立：读者根本没把它算进「销」。
B 甚至用它的「立板比轴高得多」把这个独立板当成了止推件——它读到的止推，正是我设计里销头该干的事，只是没认出销头属于这根销。

## 6. 读者原话（原样收录，只加标注）

**A `reads/a/READ.md`** —— 最终结论（补充段）：
> 「轴没法从这圈东西中间穿过去，因为圈的内孔比轴的截面小、圈在上下都长出轴外 20~30 像素。若有一股力推轴沿长度方向移动，让轴不至于滑出去的就是**这一圈**……它挡住的方向是**沿轴长方向两头都挡**……」
> 「**圈本身靠什么固定，图上没有。**……**右侧没有任何凸台或端面**。」

**A 的自撤（第 3 问）**：
> 「圈和轴到底有没有相互接触/配合。因为圈盖住的那一段（x=240..299）我**根本看不到轴的表面**，我关于『圈的孔比轴细』的结论是**由两侧轮廓外推出来的**，不是直接看到配合面。」

**B `reads/b/READ.md`** —— 第 2 问：
> 「**最直接、唯一几何上闭合的答案是左边那块立板。**轴的左端在立板右侧，立板比轴粗得多（y 138..358 vs 轴 175..294），所以轴的左端面只能顶在立板的右侧面（x≈201）上，**挡住轴朝画面左端的滑动**。」
> 「棕色方块我不敢肯定。……**但图上既看不到它们与轴的接触线，也看不到它们与卡子的力学关系，所以这是形状推断而非图上明示的机构。**」

**B 的第 3 问**：
> 「**轴的最左端在哪里。** 卡子正面板 x 245..301 完整遮住其后 x 203..301 的轴正面。……**立板挡左还是卡子挡左，取决于这一点，而图上两种读法都说得通。**」

## 7. 两种结局预先写死的执行（§5 失败分支）

1. 记「当前画法下保持仍不可读」——已记。
2. **下一次只改一处**（形体层）：**让开口销的横穿段在画面上成形**，也就是让 blade 的两端在 `nut` 右面之外露出可辨的腿根切口，而不是被 `nut` 正面 + 轴侧面整整吞掉 `y170..315`。
   具体可执行的一条：把 `blade` 移到 `nut` **右面之外**（x 方向外移，使 blade 与 nut 不再沿 x 重叠），两腿仍折向销尾；这样「横穿孔—两腿—销尾」在像素上连成一件。——**本片不执行**，只写下。
3. 本片不重画、不重读。
4. 失败版（`art/keeper.*`）与两份读数一并留存。
## 7.1 「下一次只改一处」的前提，我量过之后发现写错了一半

上面第 2 条写的是「把 `blade` 移到 `nut` **右面之外**，使 blade 与 nut **不再沿 x 重叠**」。
量完几何发现这个理由不成立：

| 盒 | x 跨度 |
|---|---|
| `nut.body` | -48 … -38 |
| `cotter.blade` | **-38 … -34** |
| `cotter.leg_up/dn` | **-40 … -24** |

`blade` 与 `nut` **本来就只在 x=-38 处相邻，没有 x 重叠**。`nut` 之所以盖住 blade，纯粹是
投影结果（`yaw 20 / pitch 16` 下，21×21 断面的环在屏幕上比 5 宽的横穿段大得多）。
所以「让它们不再重叠」这句是在描述一个**已经成立**的状态，照它去做不会改变任何像素。
真正在 `nut` 平面内、与 `nut` 有 x 重叠的是**两条腿**（-40…-38）。

按检出的量（`check/probe_groups.py`，逐组只留该组再测footprint，避免把 blade 折进腿的footprint）：

| 组 | footprint | 最前 | 被画掉 | 被谁画掉（前三） |
|---|---|---|---|---|
| 两条腿 | 10273 px | 6503 px | **3779 px** | 1685 px `(117,76,37)`＝**blade 自己**；1131 px `(79,91,97)`＝`nut` 正面；493 px `(128,85,40)`＝blade 暗面 |
| 横穿段 | 8010 px | 3304 px | **4806 px** | 3301 px `(79,91,97)`＝`nut` 正面；541 px blade 暗面；487 px `(182,190,193)`＝轴侧面 |

**两条结论，一条推翻、一条保留**：

- **推翻**：「blade 与 nut 沿 x 重叠」不是事实，作为改动理由不成立（见上表）。
- **保留但要说准**：`nut` 正面确实画掉了横穿段 3301 px、腿 1131 px，把横穿段往外挪
  **可能**有效；但**不会**解决腿读成两块——腿被画掉的 3779 px 里最大一块是**blade 自己**（1685 px），
  以及那条竖直缺口（§4）。只动 blade 的 x，最可能只是把「缺口」换个位置。
- 还有一条独立读法：腿在 `z` 上跨在轴两侧（9.5…16.5 与 -16.5…-9.5），本来就被轴和环分开，
  这不是遮挡造成的，是**设计如此**。

⇒ 下一张该改的是**接点本身**（让保持面不再穿过任何板、整段露在前面），而不是在
这条基线上把某个盒平移。§7 第 2 条只作为「曾这样想过」保留，不再是执行建议。

## 8. §6 复测：在发布基线 `d005788a` 上**达成**（原判基于分叉的旧树）

**结论先行：§6 达成。** 在 `origin/master` = `d005788a` 的 tracked-only 检出里，
`bash .scratch/4444-keeper/replay.sh --tracked-only` **exit 0**，SVG 与 PNG 均逐字节重建。

复测做法（只加本片自己的路径，工具链全部来自导出树）：

1. `git worktree add --detach … origin/master` → HEAD = `d005788aa71775ed…`（与远端 `refs/heads/master` 同值）。
2. 只把 `.scratch/4444-keeper/` 以未跟踪状态放进该检出；其余 `git status` 改动为 **0**。
3. `replay.sh --tracked-only` 自己 `git archive HEAD` 导出 **3072** 个被跟踪文件，把本片路径 rsync 进导出树，
   **用导出树里的 `scripts/draw.py`** 跑 assemble/render/门（日志里 `toolchain:` 指向临时导出目录，不是工作树）。

原文（连跑两次同值）：

```
=== tracked-only mode: export HEAD into a disposable tree ===
exported 3072 tracked files (HEAD=d005788a)
pack added at .scratch/4444-keeper (18 files)
=== rebuild: art/keeper.yaml -> SVG ===
    toolchain: …/keeper-replay.9k3Jaa/scripts/draw.py
OK  SVG byte-identical  acc8ab89a291e757…
=== render: 720x400, 1:1 ===
OK  PNG byte-identical  fd022aaed7fe44e6…
=== gate 1: one body (pixels) ===
PASS 1 connected body/bodies of >= 200 px (expected 1)
=== gate 3: visible face (from YAML) ===
0 failure(s)
=== gate 2: negative control ===
OK  negative control red on both gates

REPLAY PASS: byte-identical rebuild, gates green, negative control red.
PREREG §6 tracked-only clause: MET in this run (tracked files + this pack only).
EXIT=0
```

**红臂（这条绿之所以有意义的前提）**：同一个脚本、同一份 pack，换成 `5b8b1f7` 的 tracked 检出
（该树没有 `scripts/assemble.py`），**exit 1**，逐字报：

```
=== tracked-only mode: export HEAD into a disposable tree ===
exported 2501 tracked files (HEAD=5b8b1f7e)
pack added at .scratch/4444-keeper (18 files)
FAIL: scripts/assemble.py is absent from the tracked tree
  PREREG §6 CANNOT be met: the tracked checkout has no assembler.
  draw.py: error: argument cmd: invalid choice: 'assemble' (choose from 'render', 'compare', 'diff', 'ref', 'check', 'log', 'baseline', 'freeze', 'measure')
EXIT=1
```

⇒ 绿不是「检查没跑」，红不是「环境缺件」：两条臂只差基座。

### 8.1 原来那次 exit 1 是真读数，但基座不对（原文保留）

原稿在 detached `5b8b1f7` 上测得 exit 1，原文：

```
=== tracked-only mode: export HEAD into a disposable tree ===
exported 2501 files to …
FAIL: scripts/assemble.py is not in the tracked tree -- PREREG §6 CANNOT be met here
  draw.py: error: argument cmd: invalid choice: 'assemble'
REAL_EXIT=1
```

这些数字**没有造假，也不撤回**，只是它测的是当时所在的那棵树。`5b8b1f7` 与 `d005788a`
互不为祖先（merge-base `1a72fe43`），所以「`assemble.py` 未跟踪」只对 `5b8b1f7` 成立。
`d005788a` 跟踪它，且本片是拿**同一个 blob** 出图的：`scripts/assemble.py` 在基线里是
`bf7262a2…`，工作树里同样是 `bf7262a2…`，`cmd_assemble` 函数体逐行相同，
`scene_render.py` 的差异只是把浏览器路径解析从 import 时推迟到实际渲染时（不改输出字节）。
**基座一换，结论翻转。**

### 8.2 顺带修掉 `replay.sh` 自己的一个真缺陷

原脚本的 tracked-only 分支 `git archive` 之后仍然用 `$repo/scripts/draw.py`（**工作树副本**）去
assemble/render，导出树从头到尾没被用过；它只查了一眼 `$work/scripts/assemble.py` 在不在就报失败。
也就是说，**即使基座正确，那个脚本也不可能产出 §6 的证据**。已改：

- `toolroot` / `pack` 分开；tracked-only 下两者都指向导出树；
- 本片路径按相对路径 rsync 进导出树（`--exclude .tmp/.praxis2/__pycache__`）；
- 导出 `PYTHON`，否则子脚本回落到没有 numpy/PIL/yaml 的 `python3`；
- 结尾那行硬编码的 `§6 UNMET` 改为按模式如实报告——它在 exit 0 的日志里自相矛盾。

### 8.3 发布形态也测了（§6 字面读法）
### 8.3 发布形态也测了（§6 字面读法）

§6 的原文是「只含被跟踪文件」。本片还在工作树里没提交时，它是未跟踪的，所以两种形态都测：

| 形态 | 做法 | 结果 |
|---|---|---|
| 自述态（未跟踪） | 导出 `d005788a` 的被跟踪文件，包用时拷进导出树 | **exit 0** |
| 发布态（已跟踪） | 把本片作为**一个提交**加到 `d005788a` 之上，`git archive` 自带本片 | **exit 0** |

发布态那次的读数是：`untracked_after=0`、同一个 `REPLAY PASS`、同一对哈希（`acc8ab89…` / `fd022aae…`）。
⇒ 本片一旦被提交，§6 就是「`git archive <发布提交>` 出来的树里直接跑得通」，不需要任何额外拷贝。

> 注：自述态那一行是**当时**的实现，靠 rsync 把工作树的包拷进去；它已经被 §8.4 的 A 方案取代
> （现在包只从提交取），保留它是为了记录「上一轮为什么能绿」。

| # | 日志 | 造了什么 | 退出码 | 判词 |
|---|---|---|---|---|
| 1 | `replay-1-published-commit.txt` | 发布提交 `d7147ead`，工作树干净 | **0** | `acc8ab89…` / `fd022aae…` 逐字节 |
| 2 | `replay-2-worktree.txt` | 同一棵树，默认模式 | **0** | 同上 |
| 3 | `replay-3-dirty-worktree-ignored.txt` | **只**往工作树 `art/keeper.yaml` 追加一行注释 | **0** | SVG 仍逐字节一致 —— 工作树字节**没有**参与 |
| 4 | `replay-4-committed-mutant-red.txt` | 把 `cotter.blade` 改成 `#ff0000` 并**提交** | **1** | `FAIL: SVG differs from art/keeper.svg` |
| 5 | `replay-5-untracked-pack-red.txt` | `5b8b1f7` 的检出（包不在该提交里） | **1** | `the pack is not tracked, so §6 cannot be tested` |

外加一条不在这份脚本路径上的红臂：`5b8b1f7` 那棵树也没有 `scripts/assemble.py`，
报 `assemble.py is absent from the tracked tree`（见 §8 正文）。

第 3 与第 4 行的分工是这次堵漏的要害：**工作树脏不影响结论（也不该影响），提交脏必须红**。
这正是选 A 而不是 B 的理由——B（rsync + 逐件比 blob）会把「工作树脏」也判红，
那是把工作区纪律混进 §6，而 §6 问的是「提交里那棵树能不能重建」。

## 8.5 「上一轮说做不到 / 这一轮说做到」不是翻烧饼，是换了基线

两句话并列写在这里，下一位不要以为上一轮报错了：

- **当时**工作树 HEAD = detached `5b8b1f7`，那个提交里 `scripts/assemble.py` 的命中数是 **0**
  （`git ls-tree -r 5b8b1f7 --name-only | grep -cx 'scripts/assemble.py'` = 0）⇒ 在任何 tracked-only 检出里
  都不可能 `draw assemble`，**§6 不满足**。那次 `EXIT=1` 是真读数。
- **现在** HEAD = `d005788a`（`origin/master`，与 `5b8b1f7` 互不为祖先，merge-base `1a72fe43`），
  该提交跟踪 `scripts/assemble.py`（blob `bf7262a2…`，与工作树 `git hash-object` 同值）
  ⇒ 同一份 `replay.sh`、同一条判据，**§6 满足**。

判据文本一个字没动（`PREREGISTRATION.md` 仍 `c811583d…`）。变的是**被检的那棵树**，不是验收标准。

## 9. 「这条接点现在能声称什么、不能声称什么」
**能声称：**
- 在 1:1 下、给两位独立盲读者、按本文件 §4 的问题问，**两人都没把轴向阻挡归到我画的开口销**；两人的止推归属分别是 `nut` 与 `pin.head`。读数有效（`INVALID` 检查过）。
- 门 1/2/3 能在本图画法下出绿、负控能真红（+70 位移的变异件红在两条断言上）。
- 开口销的完整剪影有 68% 落在最前面，但中段 `y170..315` 被 `nut` 正面与轴侧面吞掉，像素上读成上下两组。
- 销头 `pin.head` 被两位读者**一致**读成与轴无关的独立立板。

**不能声称：**
- 不能声称「销 + 开口销这种画法在正交盒式平涂下可读」——本片结果是反证。
- 不能声称「读者只是没看清」——两人都给了像素坐标、都自建解码器，读量到位的程度远超「看不清」。
- 不能声称保持问题已解决，或换个人就成；本片只测**一种**画法、**两个人**。
- 不能声称 §6 的 replay 契约在任何基座上都成立——它在 **`d005788a` 上成立**，在 `5b8b1f7` 上不成立（见 §8）；换基座要重跑。

## 10. 我自己的错误（写下来防止下一位重犯）

1. **第一次探针把 `nut` 的正面/顶面颜色标反了**（正面其实是 `#4f5b61`，顶面是 `#5d6b72`）。读者 A 标对了。修正后数：正面 6966 px `x[245,301] y[189,316]`，顶面 1858 px `x[203,299] y[156,193]`。
2. **用 exact-fill 计数当「可见性」**：`#8a5a2c` 只有 169 px，我差点写成「blade 只剩一条缝」。一个盒的各个面明暗不同，exact-fill 只数**一个面**。正确量法是剪影 + 逐件移除差分（§4）。
3. **`diff > 0` 当差分阈值**：1 单位抗锯齿噪声让每个 bbox 都拉到 `x=591`。改用 `>=8`。
4. **`reads/b` 曾经只有 `view.png` 而没有派工**：第一次只派了 A。B 的读数因此晚到，但没有污染（它到时 A 的 READ.md 已经在磁盘上，B 的规则也要求不看别处；B 自述只开 `view.png`）。


## 11. `replay.sh` 实跑原文

**默认模式（工作树，exit 0）**：

```
=== rebuild: art/keeper.yaml -> SVG ===
OK  SVG byte-identical  acc8ab89a291e757…
=== render: 720x400, 1:1 ===
OK  PNG byte-identical  fd022aaed7fe44e6…
=== gate 1: one body (pixels) ===
PASS 1 connected body/bodies of >= 200 px (expected 1)
=== gate 3: visible face (from YAML) ===
0 failure(s)
=== gate 2: negative control ===
NEGATIVE CONTROL OK: both gates went red on the deliberately split twin.

REPLAY PASS: byte-identical rebuild, gates green, negative control red.
Worktree mode. PREREG §6 is exercised by: replay.sh --tracked-only
EXIT=0
```

**tracked-only 模式（发布基线 `d005788a` + 本片路径，exit 0）**：全文与红臂原文见 §8。

两次重跑（SVG 与 PNG）字节都一致：`acc8ab89…` / `fd022aae…`。**PNG 一致性只在本机、本参数下成立**，按 §6 原文不承诺跨机器。

## 12. 交付清单对照 §6

| §6 要求 | 状态 |
|---|---|
| `art/*.yaml`、`*.svg`、`*.png`（1:1） | 有，`keeper.yaml`/`keeper.svg`/`keeper.png`（720×400） |
| `check/*.py` + 负控图 | 有 `one_body.py`、`visible_face.py`、`negative_control.sh`（负控图每次生成到 `.tmp/`，未交付） |
| `PREREGISTRATION.md`、`RESULT.md` | 有，预登记 sha `c811583d…` 未被编辑 |
| `reads/reader-*.md` | 读者写的是 `reads/a/READ.md`、`reads/b/READ.md`（不改名，避免动读者原文） |
| `RESULT.md` 含门/负控红绿原文 | 有 §3 与 §11 |
| `RESULT.md` 含门/负控红绿原文 | 有 §3 与 §11 |
| `replay.sh` 在 tracked-only 里 exit 0 | **已达成**：`d005788a` 上 exit 0、两次同值；红臂（`5b8b1f7`）exit 1 —— 见 §8 |
