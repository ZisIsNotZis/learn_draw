# #4517 · tie-break 规范化：做到了键序不变，但那不是我们该买的东西

**这一片要回答的**：能不能改 `vector_visibility.py`，让 10 种合法 YAML 键序给出同一张图。

**答案分两半，都必须读**：

1. **能。** bias 与遍历顺序都规范化后，两个交付件都收敛到 **1 类 / 1 类 / 1 份 SVG 字节**
   （`logs/fix2.txt`，EXIT=0）。而且不止一个载体——只改 bias 只把 5 类降到 3 类。
2. **但不该这么买。** 补丁在 **6/6 个无病场景**上仍改掉 32–220 px（N3），并且在一个可分辨的
   场景上让画面**离几何真相更远**（P3：645 → 753 px，裁判自身噪声 77 px）。

**按预登记自己的失败分支，这一支判负。** `scripts/` 一个字节未改。

## 顺带查出的、比补丁本身更该修的东西

`#4516` 那道门（`min|Δdepth| > 2e-7`，全局形式）**永远不会绿**：每个箱面都被拆成两个共面三角形，
`min|d| = 0` 是构造性的。连相隔 160 个模型单位的两个箱子都报 16 对（`logs/gate2.txt`）。
所以「0 假阳性」是**空真**。收窄到 `(component, color)` 不同的配对后，干净场景存在（0 / 0）。

## 怎么复验（零浏览器、零 GPU、约 3 分钟）

```bash
git fetch origin evidence/4517-tiebreak-normal
git checkout --detach FETCH_HEAD
unset CHROME_HEADLESS_SHELL
.venv/bin/python .scratch/4517-tiebreak-normal/measure_all.py
```

**期望退出码**（`measure_all.py` 自己会把它们打印成一张表）：

| 脚本 | 退出码 | 那个 1 是设计的一部分 |
|---|---|---|
| `measure_gate` | `1` | 门改前改后都红，134 / 107，这是 P5 |
| `measure_patch` | `1` | N1/N2 真红；P1/P2/P3 对形状 B 失败 |
| `measure_carrier` | `1` | 只改遍历顺序仍动 11–112 px |
| `measure_fix2` | `0` | 两者都规范化 ⇒ 1 类 |
| 其余四个 | `0` | 裁判噪声、门审计、逐件像素 |

**最重要的一条不变式**：`measure_gate` 在**补丁前后给出逐位相同的 134 / 107**。
如果有人把它改绿了，那不是修好了渲染器，是换了判据。

## 读什么

| 路径 | 是什么 |
|---|---|
| `RESULT.md` | 判词。**先读这个** |
| `PREREGISTRATION.md` | 判据与预测，落盘后未编辑 |
| `AMENDMENT-1.md` | P1 失败后的修订；**时间线写在开头**，它是事后修订，不冒充盲预测 |
| `normalize.py` | 规范化键、补丁副本、独立裁判 `R` |
| `measure_*.py` | 8 个可复跑测量，与 `logs/` 一一对应 |
| `out/*.order-free.svg` | 收敛后的新产物。**已发布的 `art/` 没有被覆盖** |

## 边界

- `scripts/vector_visibility.py`、`assemble.py`：未改，与 `7cb3d19f` 中同名文件逐字节相同。
- `#4444` / `#4482` 的 `art/`、`reads/`、判词、预登记：一件未动；新产物只写本目录 `out/`。
- 未推 `master`（仍 `d005788a`），未 force，推前推后 `ls-remote` 原文见 `logs/`。
