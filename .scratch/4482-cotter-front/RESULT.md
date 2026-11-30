# RESULT · #4482「开口销整段露在前面」片

判词对着 `PREREGISTRATION.md` 报；该文件落盘后未编辑。

**一句话：像素三条预测全部成立，两位盲读者也都把右侧阻挡归给了棕色那件；但这一片同时暴露出我自己的预登记受 YAML 键序影响——具体数字错，且「blade 是腿的最大遮挡者」这句方向也错（原序下最大的是 nut）——而左侧止推仍被一致读成「销头那块板」。**

---

## 1. 出图走的入口（与预登记 §10 一致）

全部在**发布提交 `4a2e5d04` 的干净导出**里跑，不用工作树里别人的脏改动：

```bash
git archive 4a2e5d04 | tar -x -C .tmp/4482-run
cd .tmp/4482-run
python scripts/draw.py assemble <art>/keeper2.yaml -o <art>/keeper2.svg
python scripts/draw.py render   <art>/keeper2.svg -o <art>/keeper2.png --size 720x400
```

工具链身份（工作树 vs 提交）：`scripts/assemble.py`、`scripts/renderer.py`、
`check/visible_face.py`、`check/one_body.py` 四件 **SAME**；`scripts/draw.py`、`scripts/scene_render.py`
两件 DIFF，但 diff 的非注释行只有 `chrome()` 里 `chrome_path()` 的调用位置，不参与 SVG/PNG 字节。
本次所有产物都出自导出树，不依赖那两处。

产物（本目录 `art/`）：

| 文件 | SHA-256 |
|---|---|
| `keeper2.yaml` | `8bd6b802954aef21d3eefbe3633e9cb266c37b2aebec70f9b475261327fa5392` |
| `PREREGISTRATION.md`（落盘后未编辑） | 见 §5.1b：其 §1 归因与 §5 数字有误，以此文件为准 |
| `keeper2.svg` | `ff016892efde8a9af06c27548d66402e5cfdca670476f9dcb3b44a0bbd84514b` |
| `keeper2.png` | `f7c8f6dacfd9c8fc9d7ddcbea932fe70e016eed148a1e2e7b9c0d6c4dc1753f6` |

同一 SVG 连渲两次逐字节相同（`render determinism: SAME`）。渲染环境：本机
`chrome-headless-shell`，720×400，1:1；换机器/换构建不承诺字节一致。

**未改** `#4444`：`art/keeper.yaml` = `57cf36644296…`、`art/keeper.svg` = `acc8ab89a291…`、
`art/keeper.png` = `fd022aaed7fe…`（与发布时逐字节相同）。

## 2. 像素预测：三条全部成立（用 shipped 几何、按文件键序复算）

量具：`check/` 本片 `measure_shipped.py`，内部直接调用 #4444 的
`measure_prediction.report()`，测量逻辑一行未改（唯一替换是写临时 YAML 时的键序，见 §5）。

| # | 预测量 | 预登记基线 | 预登记预测 | **实测（shipped）** | 判 |
|---|---|---|---|---|---|
| **P1** | 开口销最前像素的连通段数（≥50 px） | 2 | **1**，恰好 | **1**，`[15003]` | **成立** |
| **P2** | 腿被画掉的像素 | 3779 | **< 1600** | **1299** | **成立** |
| **P3** | 开口销最前像素总数 | 10121 | **> 12000** | **15030** | **成立** |

支撑数（同一次运行）：腿 footprint 10270 px；`blade` 盖住腿 810 px（基线 637）。

## 3. 盲读（预登记 §6，取较差的那一位）

两位读者**独立上下文**、只看 `view.png`，问题里没有出现「开口销 / cotter / split pin」，
也没有出现「轴向 / 挡住」这类把答案说一半的词。三份 `view.png` 与 `art/keeper2.png`
**逐字节相同**：

```
f7c8f6dacfd9c8fc9d7ddcbea932fe70e016eed148a1e2e7b9c0d6c4dc1753f6  art/keeper2.png
f7c8f6dacfd9c8fc9d7ddcbea932fe70e016eed148a1e2e7b9c0d6c4dc1753f6  reads/a/view.png
f7c8f6dacfd9c8fc9d7ddcbea932fe70e016eed148a1e2e7b9c0d6c4dc1753f6  reads/b/view.png
```

| 读者 | 右侧（往销尾方向）是谁拦的 | 左侧是谁拦的 | 记档 |
|---|---|---|---|
| **A** | 「紧挨着环右侧那件**棕色的十字形东西**……环往右走会先撞到它」 | 左边浅灰大扁块 | **PASS** |
| **B** | 「中间偏右的那块**棕色件**……它有一根竖着的东西正好横在环的右边」 | 左边大灰板（销头） | **PASS** |

两位都给出了方向、都点名了棕色件、都没有把右侧止推归给 `nut`。按 §3 记 **PASS**（取较差者仍是 PASS）。
原话见 `reads/a/READ.md`、`reads/b/READ.md`，未删改。

**但这一格要打两个折，不许当成「接点改对了」：**

1. **两位都先说、或只先说左边的灰板。** B 明确写自己**第一眼没把棕色件算进**「谁能拦住环」。
   A 说最左那块「单看像是跟销子、环、棕色件都没关系的一块」。也就是说左侧止推仍然读成
   「一块立着的板」，与 #4444 的读法一模一样——**换成这段接点并没有修好「销头被读成独立立板」**。
2. **两位都看见棕色件是拼的、不是一件。** A：「能看出一块一块的拼缝，大致五六块」；B：
   「竖条有一段被销子的面遮着……是靠两横和竖条在角上相接看出来的」。像素上 P1 已经是 1 段，
   读者仍把它读成**多块拼合**——P1 只保证连通，不保证「一件」。

按预登记 §5.1，三条都成立 ⇒ 预测成立，进入盲读；盲读结果按 §3 记 PASS。上面第 1、2 条
不改变本片判档，但它们**限制**了能声称的范围，见 §4。

## 4. 这套「正交盒式 + 平涂」画法本身能声称什么（单独一句，不被前两节挤掉）

**能声称的：** 在一张 1:1、不透明盒体、平涂的正交投影图上，把保持件整段搬到观察侧、
并让它比销身更粗之后，**不用任何注释**也能让独立读者把它读成「环往这一边走不掉」的那一件。

**不能声称的：**

- **不能声称读者把它读成「开口销」这个语义件。** 读者说的是「棕色件 / 十字形东西 / 叉子」。
  它读出了**功能**（挡住环往右），没有读出**件名**。§2 的唯一判据要的是阻挡关系，这一条满足了；
  「这是开口销」这一层**没有**被验证，也没有被问。
- **不能声称它是一件。** 两位都读到拼缝与遮挡；P1 的「1 段」是连通性，不是「一体感」。
- **不能声称平涂能表达「穿过」。** 这次的成功恰恰来自**取消**穿板：`blade` 靠加长近面朝观察者，
  腿靠整体前移。也就是说，可读性是靠**回避**遮挡换来的；一旦要求「件真的穿过板」，
  这一种画法仍然没有证据能读出来（#4444 的失败正是那一类）。
- **不能声称左侧也修好了。** 见 §3 第 1 点。

## 5. 本片自己发现的两个缺陷（都会影响别人复算）

### 5.1 我预登记里的数字是「YAML 键序」的函数，不是几何的函数

`#4444` 的 `measure_prediction.render()` 写临时 YAML 时用 `yaml.safe_dump(sort_keys=True)`，
这会重排 `parts`。深度解算在**两盒相接**处按到达顺序取舍，重排就改像素。实测：

| 量 | 预登记用的（键序排过） | 按文件原序（= shipped 的算法） |
|---|---|---|
| 基线最前像素 | 10121 | **10146** |
| 基线段 | `[5691, 4428]` | `[5704, 4440]` |
| 基线腿被画掉 | 3779 | **3760** |
| 基线 `blade` 盖腿 | **2598** | **637** |

交付件的 `keeper.yaml` 按原序重建 = shipped 的 `acc8ab89a291…` / `fd022aaed7fe…`（差分 **0 px**）；
按排过序重建 = `a7235eb685bd…` / `6b981485227d…`（与 shipped 差 **882 px**）。

**所以：** §2 的**判词不受影响**（判据说的是 P1 的 2→1、P2 的严格小于、P3 的严格大于，
shipped 几何在原序下三条照样成立）；但预登记 §5 里那几个**具体数**（10121 / 3779 / 2598）
在 shipped 的算法下**是错的**，后续引用必须用上面右列的数，并注明键序。预登记按约定**不改**，以此处为准。

### 5.1b 更糟：预登记 §1 的「blade 是腿的最大遮挡者」在原序下**不成立**

预登记 §1 与 #4444 的 README 都写着「腿被画掉的最大一块是 `blade` 自己」。把遮挡按**件**拆开、
用**文件键序**量（`measure_cover.py`，与 §2 同一套口径：legs-only 与 legs+该件 差 ≥8/通道）：

| 遮挡者 | 交付件 `keeper.yaml` | 本片 `keeper2.yaml` |
|---|---|---|
| `nut.body` | **1460 px** ← 最大 | 312 px |
| `cotter.blade` | 637 px | **810 px** ← 最大 |
| `pin.shaft` | 393 px | 117 px |
| `pin.head` | 0 px | 0 px |

**交付件上最大的遮挡者是 `nut`，不是 `blade`。** 预登记 §1 那句方向性断言在 shipped 的键序下
**是错的**；我要在 #4444 README 里引用的 1685 那个数也是另一套口径（exact-fill）的读数。

这不改变本片做的事，但改变它的**理由**：正确的说法不是「`blade` 是最大遮挡者，所以要处理它和腿的关系」，
而是「**腿同时被 `nut`、`blade`、销身三件切掉**，所以只有把腿整段搬到全部遮挡之前，
被画掉的像素才会大降」——这正是候选做的（3760 → 1299），而且这也是为什么 P2 会成立。
预登记 §1 的具体归因**作废**，判据与预测不受影响。

### 5.2 `check/visible_face.py:97` 的弱断言（预登记 §8 已写，这里是逐候选读数）

`out = lb[2][1] >= sb[2][1] or lb[2][0] <= sb[2][0]` 只要求腿的**某一端**越过销身，因此
腿与销身互穿也 PASS。本片每个候选都自带 z 不重叠判定（`measure_shipped.py` 的 `admissible()`），
逐候选读数如下（z 重叠 > 0 即互穿）：

| 候选 | `leg_up` 与销身 z 重叠 | `leg_dn` 与销身 z 重叠 | 非法？ |
|---|---|---|---|
| 基线（`#4444` 交付件） | **−2.5** | **−2.5** | 合法 |
| **本片候选 C1（shipped）** | **−2.5** | **−2.5** | 合法 |
| 负控 N1（腿挪回 z=−3） | **+7.0** | **+7.0** | **互穿，非法** |

负控 N1 在 `visible_face.py` 上确实是红的，且**红在预登记 §7 指名的那两条**：

```
FAIL cotter.leg_up lies outside the shaft (z(-3.0, 4.0) vs shaft z(-7, 7)) and meets the blade (x overlap +4.0)
FAIL cotter.leg_dn lies outside the shaft (z(-3.0, 4.0) vs shaft z(-7, 7)) and meets the blade (x overlap +4.0)
2 failure(s)   exit 1
```

候选 C1 两道门：gate1 `PASS 1 connected body/bodies of >= 200 px`，gate3 `0 failure(s)`，exit 0。
N2（对未改交付件必须读 2 段）在 §2 的基线行成立：`2 [5704, 4440]`。

## 6. 能复算的命令

```bash
git archive 4a2e5d04 | tar -x -C <tmp>            # 干净导出，包与工具链都从提交取
cp .scratch/4482-cotter-front/{measure_shipped.py,measure_candidate.py} <tmp>/.scratch/4482-cotter-front/
cd <tmp> && CHROME_HEADLESS_SHELL=<你的 chrome-headless-shell> \
  .venv/bin/python .scratch/4482-cotter-front/measure_shipped.py /tmp/4482-ship
```

期望：基线 `2 [5704, 4440] / 3760 / 637`；候选 `1 [15003] / 1299 / 810`；
负控 `1 [12313] / 690 / 409` 且 z 重叠 `+7.0`。

按件拆遮挡（`measure_cover.py`，先 `cp` 进导出树）：交付件 `nut 1460 / blade 637 / shaft 393 / head 0`；
候选 `blade 810 / nut 312 / shaft 117 / head 0`。

## 7. 本片没做什么

- 没改 `#4444` 的 `art/`、`reads/`、判词；没重读那张图。
- 没改 `check/visible_face.py`（缺陷只记，不修）。
- 没在图上加注释文字，没改画布尺寸，没改相机。
- 预登记落盘后未编辑（§5.1 的更正写在这里，不回填）。
