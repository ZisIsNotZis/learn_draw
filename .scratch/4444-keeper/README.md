# #4444 · 可见保持件 —— 一个负结果

**要读的就一句话：这根销上的保持件，在 1:1 图上两位独立读者都没读出来。**

图上画的是一根销（`pin.head` 销头 + `pin.shaft` 销身），销身上套着一个环（`nut`），
销身横穿一根开口销（`cotter`），两条腿向销尾折开。设计意图是：销头挡环往左，开口销挡环往右。

两位只看 `reads/*/view.png`（与 `art/keeper.png` 逐字节相同）、不看任何说明的读者，
**都没有把轴向阻挡归给开口销**：

| 读者 | 它说是什么挡住了轴向滑动 | 记档 |
|---|---|---|
| A | 中间那圈深灰套环（`nut`）；并明说“圈靠什么固定图上没有” | FAIL-SLIP |
| B | 左边那块立板（其实是 `pin.head`）；并明确不把棕色件当止挡 | FAIL-SLIP |

判词对着 `PREREGISTRATION.md` §1/§2 报：两人都给出了方向、都给出了件，**但都不是开口销**。
按预登记的失败分支执行，未重画、未重读。完整论证见 **`RESULT.md`**。

## 为什么门全绿却仍读不出来

这是本片最值得带走的一格，`RESULT.md` §4 有原始数字：

- **门 1 验“整组像素一个连通域”，不保证开口销自己是可读的一件。** 棕色像素跨 `y113..351`，
  中间有唯一缺口 `y195..279`，开口销在像素上就是**上下分离的两组**。两位读者都把它读成
  “两个/四个棕色块”。
- 开口销完整剪影 14827 px，**68% 在前面**，但中段 `y170..315` 被 `nut` 正面（3650 px）与
  轴侧面（595 px）吞掉。逐件移除测得：去掉 `nut` 少 1499 px 被遮，去掉轴少 756 px，去掉销头不变。
- **`pin.head` 被两位读者一致读成“与轴无关的一块独立立板”。** 我用来挡左的那张脸，
  在读者那里从来没被算进这根销。

## 真跑一遍

```bash
```bash
bash .scratch/4444-keeper/replay.sh                  # 工作树：重建字节一致 + 三道门，exit 0
bash .scratch/4444-keeper/replay.sh --tracked-only   # 发布基线 d005788a 上 exit 0，见下
```

- **默认**：SVG / PNG 都**逐字节**重建（`acc8ab89…` / `fd022aae…`），门 1 绿、门 3 十二条断言 0 失败、
  负控（开口销整体 +70 x）**两道门都真红**。
- **`--tracked-only` 在发布基线 `d005788a` 上 exit 0**：脚本自己 `git archive HEAD` 导出 3072 个
  被跟踪文件、把本片路径加进去，**用导出树里的工具链**重建，SVG/PNG 均逐字节一致。
  注意它必须在**含有 `scripts/assemble.py` 的提交**上跑：`5b8b1f7` 那条线没有这个文件（红臂，exit 1）。
  原文、红臂、以及原稿那次 exit 1 为什么是真读数但基座不对，见 `RESULT.md` §8。

宿主前提：渲染要 `CHROME_HEADLESS_SHELL=/home/z/.cache/hypermaker-chrome/chrome-headless-shell-linux64/chrome-headless-shell`
（`replay.sh` 会自己设默认值）；解释器用仓库的 `.venv/bin/python`（要 numpy/PIL/yaml）。
PNG 逐字节一致只在本机、本参数下成立。

## 文件

| 路径 | 是什么 |
|---|---|
| `PREREGISTRATION.md` | 先落盘的预登记（sha `c811583d…`，落盘后未编辑） |
| `RESULT.md` | 判词：逐条对 §1/§2/§3 报、两条原话、能/不能声称 |
| `art/keeper.yaml` | 唯一的源：销头 + 销身 + 环 + 开口销（共 6 个盒） |
| `art/keeper.svg`、`art/keeper.png` | 重建产物，720×400（1:1） |
| `reads/a/READ.md`、`reads/b/READ.md` | 两位盲读者原话，未删改 |
| `check/one_body.py` | 门 1：像素上恰好一个主体连通域 |
| `check/visible_face.py` | 门 3：保持面可见，从 YAML 算，12 条断言 |
| `check/negative_control.sh` | 门 2：变异件必须让两道门真红 |
| `check/measure_occlusion.py` | **不是门**：量开口销到底有多少像素落在画面上，即 `RESULT.md` §4 的数 |
| `check/logs/{gate-green,gate-red}.txt` | 门与负控的原文留档 |
| `replay.sh` | 上面的入口 |
| `replay.sh` | 上面的入口 |
| `logs/replay-{tracked-only,worktree,red-arm}.txt` | §6 的三条臂原文：发布基线 exit 0、工作树 exit 0、缺汇编器的基座 exit 1 |
## 下一次只改一处（本片不执行）

把 `cotter.blade` 移到 `nut` 右面之外，让横穿段的两端在环的右侧露出可辨的腿根，
“横穿孔—两腿—销尾”在像素上连成一件。预登记 §5 只允许写一处，`RESULT.md` §7 记了。
