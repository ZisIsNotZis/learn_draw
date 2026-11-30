# #4516 · 键序不变的边界：没有边界，只有一条逐面对的谓词

**这张片要回答的**：上级要一个「渲染器在什么条件下给出键序不变的图」的可复用判据。

**结果**：预登记想找的那个「临界间隔 `X`」**不存在**——把两个件拉开多远都没用（§1）。
真正的条件是逐面对的深度近重合，不是一个数字。交付物是一条**不会假阳性、会漏判**的谓词（§3），
并且本片自己的 N1 负控按预登记**真红**，同时在红的过程中推翻了上一片 `#4482` §8.3 的因果措辞（§2）。

一句话带走：**两张交付件（`#4444`、`#4482`）都不满足这条门。** 它们不是「离开了翻转区」，
只是把翻转的**幅度**压小了。

## 怎么复验（零浏览器、零 GPU、约 40 s）

```bash
git fetch origin evidence/4516-gauge-boundary
git checkout --detach FETCH_HEAD
unset CHROME_HEADLESS_SHELL
for s in pairs axis contacts depth_gap bias_control synth threshold criterion; do
  .venv/bin/python .scratch/4503-gauge-boundary/measure_$s.py > /tmp/$s.txt 2>&1
  echo "$s EXIT=$?"
done
```

**期望**：除 `bias_control` 外全部 `EXIT=0`；`bias_control` **必须是 `EXIT=1`**——
那是预登记的 N1 负控，红了才对，红法见 `RESULT.md` §2。

不变量是两个数：`logs/pairs.txt` 里 8 个 per-box 面积与 `#4482` §8.1/§8.2 **逐个相等**，
以及 `logs/criterion.txt` 末尾的 `[all pairs] passes but picture flips: 0`。

## 读什么

| 路径 | 是什么 |
|---|---|
| `PREREGISTRATION.md` | 判据与三条分支，**落盘后未编辑**。它的 §3 位移轴实测错误 |
| `AMENDMENT-1.md` | 先于扫描落盘的修订：只换位移轴，判据与阈值未动 |
| `RESULT.md` | 判词。**先读这个** |
| `gauge.py` | 量具：面配对深度间隔、10 种键序、1× 并集画面、`bias` 参数化副本 |
| `measure_*.py` | 8 个可复跑测量，与 `logs/` 一一对应 |
| `logs/*.txt` | 每个脚本的原文与退出码 |

## 为什么值得用这条谓词

| 形式 | 假阳性 | 假阴性 |
|---|---|---|
| 只算跨件配对 | 6 | 0 |
| **全部配对** | **0** | 2 |

假阳性 = 谓词说「可以声称键序不变」而画面其实会翻。作为门，**0 假阳性**是必要方向：
宁可拦下一个好场景，不可放行一个坏场景。所以下一份预登记要用就用
`criterion(spec, cross_part_only=False)`。

## 边界

- `scripts/` 一个字节未改；`#4444` 与 `#4482` 的 `art/`、`reads/`、判词、预登记全未动。
- 不含新几何、不含新图；所有扫描都是内存里对已提交场景的受控偏移，没有落盘到任何 `art/`。
- 未推 `master`（仍 `d005788a`），未 force。
