# #4516 · 键序不变的边界：没有边界，只有一条逐面对的谓词

**这张片要回答的**：上级要一个「渲染器在什么条件下给出键序不变的图」的可复用判据。

**结果**：预登记想找的那个「临界间隔 `X`」**不存在**——把两个件拉开多远都没用（`RESULT.md` §1）。
真正的条件是逐面对的深度近重合，不是一个数字。交付物是一条~~**不会假阳性、会漏判**的~~谓词（§3），
并且本片自己的 N1 负控按预登记**真红**，在红的过程中推翻了上一片 `#4482` §8.3 的因果措辞（§2）。

一句话带走：**两张交付件（`#4444`、`#4482`）都不满足这条门。** 它们不是「离开了翻转区」，
只是把翻转的**幅度**压小了。

## 怎么复验（零浏览器、零 GPU、约 40 s）

**基线必须是 `c4ab0b92`**，不是 `d005788a`：只有前者同时含 `scripts/assemble.py`
与两份被跟踪的 study（`git ls-tree -r --name-only <commit> -- .scratch/4444-keeper/art/keeper.yaml .scratch/4482-cotter-front/art/keeper2.yaml`）。
在 `d005788a` 上跑会 `FileNotFoundError`，那是预期，不是回归。

```bash
git fetch origin evidence/4516-gauge-boundary
git checkout --detach FETCH_HEAD        # 0b475ffd，父 = c4ab0b92
git sparse-checkout disable             # ← 必须。见下面「坑」
unset CHROME_HEADLESS_SHELL
PY=<含 numpy/PIL/yaml 的 python>
fail=0
for s in pairs axis contacts depth_gap synth threshold criterion bias_control; do
  $PY .scratch/4503-gauge-boundary/measure_$s.py > /tmp/$s.txt 2>&1; rc=$?
  echo "$s EXIT=$rc"
  case "$s" in bias_control) [ $rc -eq 1 ] || fail=1;; *) [ $rc -eq 0 ] || fail=1;; esac
done
echo "VERDICT_EXIT=$fail"               # 期望 0
```

本机原文（干净检出上跑的，不是工作树）：

```
pairs EXIT=0        axis EXIT=0          contacts EXIT=0     depth_gap EXIT=0
synth EXIT=0        threshold EXIT=0     criterion EXIT=0    bias_control EXIT=1
VERDICT_EXIT=0
```

**`bias_control` 必须是 `EXIT=1`。** 那是预登记的 N1 负控，红了才对；红的含义见 `RESULT.md` §2。

三条不变量：

| 断言 | 期望 |
|---|---|
| `logs/pairs.txt` 的 `N2 failures` | `0`（8 个 per-box 面积与 `#4482` §8.1/§8.2 逐个相等） |
| `logs/criterion.txt` 的 `[all pairs] passes but picture flips` | `0` |
| `logs/bias_control.txt` 的 `N1 failures` | `6`（全红，符合预登记 §6） |

## 坑（我踩了，写在这里省下一个人的时间）

这个仓库开了 **sparse-checkout**，规则是 `/*` + `!/.scratch/`，所以 `.scratch/` 下的路径
**不在索引里**，`git ls-tree` 能看到、`git add` 会拒、干净检出上**文件也不会落盘**。
不 `git sparse-checkout disable` 的话，两份 study 的 YAML 不存在，脚本在 `FileNotFoundError` 上死。
在脏工作树里跑不会暴露这个问题，因为 `.scratch/` 的文件是未跟踪的实体文件。

## 读什么

| 路径 | 是什么 |
|---|---|
| `PREREGISTRATION.md` | 判据与三条分支，**落盘后未编辑**。它的 §3 位移轴实测错误 |
| `AMENDMENT-1.md` | 先于扫描落盘的修订：只换位移轴，判据与阈值未动 |
| `RESULT.md` | 判词。**先读这个** |
| `gauge.py` | 量具：面配对深度间隔、10 种键序、1× 并集画面、`bias` 参数化副本 |
| `measure_*.py` | 8 个可复跑测量，与 `logs/` 一一对应 |
| `logs/*.txt` | 每个脚本在干净检出上的原文与退出码；`ls-remote-{before,after}.txt` |

## 为什么值得用这条谓词

| 形式 | 假阳性 | 假阴性 |
|---|---|---|
| 只算跨件配对 | 6 | 0 |
| **全部配对** | **0** | 2 |

假阳性 = 谓词说「可以声称键序不变」而画面其实会翻。作为门，**0 假阳性**是必要方向：
宁可拦下一个好场景，不可放行一个坏场景。所以下一份预登记要用就用
`criterion(spec, cross_part_only=False)`。

**更正（2026-12-01，`#4562`）。** 上面两行把「全部配对、0 假阳性」当成了门的优点，但那张表没有
一列「绿了几个场景」：**全局形式在 22 个场景上一个也不绿**（`logs/narrow.txt`），两个 1 类场景
都被它判不通过。0 假阳性是空真，不是可用性证据。收窄到「`data-part` 标签不同的面」才有干净场景
（绿 2/22，一致 22/22，0 假阳 0 假阴）；收窄到「部位或**颜色**不同」不行——一个箱子的 6 个面
是 6 种颜色，收窄不掉，结果与全局形式逐行相同。为什么同一个箱子的面之间总会近重合、以及
那个共面对为什么不在计数里：`RESULT.md` §3.1 与 `logs/quad.txt`。

## 边界

- `scripts/` 一个字节未改（干净检出上 `git status --porcelain scripts/` 为空）；
  `#4444` 与 `#4482` 的 `art/`、`reads/`、判词、预登记全未动。
- 不含新几何、不含新图；所有扫描都是内存里对已提交场景的受控偏移，没有落盘到任何 `art/`。
- 未推 `master`（仍 `d005788a`），未 force。
