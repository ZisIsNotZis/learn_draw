# #4517 · tie-break 规范化：做到了键序不变，但那不是我们该买的东西

**Python setup:** From the repository root, run `scripts/check-env` first (2: no interpreter; 3: missing Python dependencies; both print setup instructions), then return to the directory specified below.

**这一片要回答的**：能不能改 `vector_visibility.py`，让 10 种合法 YAML 键序给出同一张图。

**答案分两半，都必须读**：

1. **能。** bias 与遍历顺序都规范化后，两个交付件都收敛到 **1 类 / 1 类 / 1 份 SVG 字节**
   （`logs/fix2.txt`，EXIT=0）。而且不止一个载体——只改 bias 只把 mask 类数从 5 降到 3（rgb 仍是 5）。
2. **但不该这么买。** 补丁在 **6/6 个无病场景**上仍改掉 **32–220 px**（N3），并且在一个可分辨的
   场景上让画面**离几何真相更远**（P3：645 → 753 px，裁判自身噪声 77 px）。

**按预登记自己的失败分支，这一支判负。** `scripts/` 一个字节未改。

## 怎么复验（零浏览器、零 GPU、约 3 分钟）

```bash
unset CHROME_HEADLESS_SHELL
scripts/check-env && .venv/bin/python .scratch/4517-tiebreak-normal/measure_all.py
```

环境检查未通过时退出 **2（没有解释器）** 或 **3（缺 Python 依赖）**，不会运行复验；下表只解释 `measure_all.py` 的退出码。

**读者凭什么知道自己的复验有效**：看 `measure_all.py` 的**退出码**，不是看它打印的红字。

| 退出码 | 含义 |
|---|---|
| **0** | **本次复验有效**：8 步全跑到，退出码与设计一致，本片引用的每个数字都重现了。最后一行是 `REPLAY VALID` |
| **1** | **本次复验无效**：有步骤没跑到（崩溃 / 缺输入 / 超时），或行为与设计不符，或引用的数字重现不出。最后一行是 `REPLAY INVALID`，并列出是哪一步、为什么 |
| **2** | 只跑了部分步骤（`--steps`，调试用），不构成复验 |

**为什么必须是这个形状**：这一片早先的入口是永远 exit 0 的。一个子步骤崩溃、一个子步骤按设计判红、
以及一切正常，三种情况给出同一个退出码——读者无法区分「我复验成功了」和「我什么也没跑成」。
更糟的是它真的发生过：`measure_patch.py` 在 candidate 场景抛 `NameError` 就退出 1，
而当时的 README 把 1 写成「设计的一部分」。**一次崩溃和一次真判负，读起来一模一样。**

现在每步按三件事各自判定，其中**完成哨兵**是关键：一个崩掉的步骤不会打印它，
所以它**永远不可能**被当成「按设计的红」。四种退化情形的原文回执在 `logs/exit-cases/`：

| 回执 | 情形 | 退出码 | 判定 |
|---|---|---|---|
| `0-published-tip-exit0.txt` | **修复前**的已推分支（`468c2c01`）上照 README 跑一次 | **0** | 什么也没说。里面有一处 `NameError`、candidate 场景一行未跑，而退出码仍是 0 |
| `1-valid.txt` | 修复后照 README 跑一次 | **0** | `REPLAY VALID`，8 步全符合 |
| `2-partial.txt` | `--steps measure_gate measure_truth` | **2** | 部分运行，不算复验 |
| `3-crash-exit1.txt` | 子步骤崩溃，且退出码**恰好**等于设计的 1 | **1** | `DID-NOT-RUN` |
| `4-gate-turned-green.txt` | 有人把门改成绿 | **1** | `INVARIANT-BROKEN` |
| `5-missing-input.txt` | 删掉 `keeper.yaml`，8 步全崩 | **1** | 8×`DID-NOT-RUN` |

第 3 行是这套判据真正要防的那一件事：**退出码对了，不等于它跑过。**

## 每步的设计退出码

| 脚本 | 设计退出码 | 那个红是判词的一部分吗 |
|---|---|---|
| `measure_gate` | `1` | 是。门改前改后都红，134 / 107，这是 P5 |
| `measure_patch` | `1` | 是。N1/N2 真红；P1/P2/P3 对形状 B 失败 |
| `measure_carrier` | `1` | 是。只改遍历顺序仍动 11–112 px |
| `measure_fix2` | `0` | —— 两者都规范化 ⇒ 1 类 / 1 份字节 |
| `measure_truth` | `0` | —— 裁判噪声、细条/成片拆分 |
| `measure_gate2` | `0` | —— 门的原形式恒假，收窄形式有干净场景 |
| `measure_gate3` | `0` | —— 逐对 dump，几何还是仪表伪影 |
| `measure_final` | `1` | 是。P5 不变**且** N3 在 6/6 场景失败 |

**最重要的一条不变式**：`measure_gate` 在**补丁前后给出逐位相同的 134 / 107**。
如果有人把它改绿了，那不是修好了渲染器，是换了判据——`logs/exit-cases/4-gate-turned-green.txt`
就是这条判据生效的样子。

## 数字只有一个版本

| 读数 | 值 | 逐场景 | 出处 |
|---|---|---|---|
| N3：无病场景上补丁仍改动的像素 | **32–220 px** | 32 / 62 / 65 / 93 / 220 / 220 | `logs/final.txt` |
| 只改遍历顺序的画面差 | **11–112 px** | 11 / 32 / 70 / 84 / 92 / 112 | `logs/carrier.txt` |

N3 的区间端点不是同一个场景量出来的：最小 **32 px** 在 `gap=160 tilt=0`，最大 **220 px**
在 `gap=40 tilt=20` 与 `gap=80 tilt=20`。上一版 `RESULT.md` 开头写的是 `62–220`，
与其余三处不一致，已按 `logs/final.txt` 改成 `32–220`。

## 顺带查出的、比补丁本身更该修的东西

`#4516` 那道门（`min|Δdepth| > 2e-7`，全局形式）**永远不会绿**：每个箱面都被拆成两个共面三角形，
`min|d| = 0` 是构造性的。连相隔 160 个模型单位的两个箱子都报 16 对（`logs/gate2.txt`）。
所以「0 假阳性」是**空真**。收窄到 `(component, color)` 不同的配对后，干净场景存在（0 / 0）。

**这一条目前只写在 `bdcaeac6` 的提交信息里，没有进 `#4516` 的正文。**
该正文至今仍写着「这个谓词是保守的，方向正确……假阳性 0」。`bdcaeac6` 的 diff 只动了 bias 表，
`git show bdcaeac6 | grep 空真` 在树里零命中。要更正它，得在新提交里改正文，不是在提交信息里宣布。

## 读什么

| 路径 | 是什么 |
|---|---|
| `RESULT.md` | 判词。**先读这个** |
| `PREREGISTRATION.md` | 判据与预测，落盘后未编辑 |
| `AMENDMENT-1.md` | P1 失败后的修订；**时间线写在开头**，它是事后修订，不冒充盲预测 |
| `normalize.py` | 规范化键、补丁副本、独立裁判 `R` |
| `measure_*.py` | 8 个可复跑测量，与 `logs/` 一一对应 |
| `logs/all.txt` | 8 段合并日志；正文与单文件逐行相同，仅去掉每步末行的完成哨兵 |
| `logs/exit-cases/` | 五种退出情形的原文回执 |
| `out/*.order-free.svg` | 收敛后的新产物。**已发布的 `art/` 没有被覆盖** |

## 边界

- `scripts/vector_visibility.py`、`assemble.py`：未改，与 `7cb3d19f` 中同名文件逐字节相同
  （`git hash-object` 实测 `b1b48a97` / `bf7262a2`，与 `468c2c01` 内同名文件相同）。
- `#4444` / `#4482` 的 `art/`、`reads/`、判词、预登记：一件未动；新产物只写本目录 `out/`。
- 未推 `master`（仍 `d005788a`），未 force，推前推后 `ls-remote` 原文见 `logs/`。
