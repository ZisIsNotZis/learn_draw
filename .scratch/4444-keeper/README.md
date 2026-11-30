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

**能复现的是证据分支，不是 `master`。** 本片的包只存在于
`evidence/4444-keeper`；`master` 的 `d005788a` **不含** `.scratch/4444-keeper/` 的任何文件
（`git ls-tree -r --name-only d005788a -- .scratch/4444-keeper` 命中 0）。按本片自己的规则
（包只从提交取，提交里没有就 exit 1），在 `d005788a` 上跑 `--tracked-only` **会 exit 1** 并报
`the pack is not tracked, so §6 cannot be tested`——**那是预期，不是回归。**

检出这个分支的 tip，然后一条命令：

```bash
git fetch origin evidence/4444-keeper
git checkout --detach FETCH_HEAD
CHROME_HEADLESS_SHELL=<你的 chrome-headless-shell 路径> \
PYTHON=<含 numpy/PIL/yaml 的 python> \
bash .scratch/4444-keeper/replay.sh --tracked-only
echo "EXIT=$?"                         # 预期 0
```

预期读数（本机实跑原文）：

```
exported <N> tracked files (HEAD=<tip>)
pack taken from the commit at .scratch/4444-keeper (<M> files)
OK  SVG byte-identical  acc8ab89a291e757…
OK  PNG byte-identical  fd022aaed7fe44e6…
REPLAY PASS: byte-identical rebuild, gates green, negative control red.
PREREG §6 tracked-only clause: MET in this run (tracked files + this pack only).
EXIT=0
```

**判据是不变量，`N`/`M` 不是。** 本页不写死 `N`/`M`，因为**本片每加一个证据文件，这两个数就各 +1**
（较早的 tip 读到 `3096` / `24`，补了三条日志后是 `3099` / `27`）。
要看某一次的确切数字，就读 `logs/replay-*.txt` 的原文件——**每个日志头都写着它当时的 `HEAD=`**。
**不变量是那两个哈希与 `EXIT=0`**，以及「`pack taken from the commit`」而不是「pack added」。

> 为什么这里不写提交 sha：本页会被后续提交覆盖，写死任何一个 sha 都会在下一个提交后变成陈旧引用。
> 上一版就踩过——它引用了两个后来被 `--amend` 掉的 sha，读者永远取不到。需要精确定位时用日志头。
- **默认模式**（在工作树里直接跑，不加参数）：同样的重建与三道门，exit 0。
- **`--tracked-only`**：`git archive <rev>` 导出**被跟踪文件**，本片包也**从提交取**
  （不从工作树拷），用导出树里的工具链重建。`rev` 默认 `HEAD`，可用 `REV=<sha>` 覆盖。
  所以「工作树脏」不影响它的结论，**「提交里的包脏」必须红**——见 `RESULT.md` §8.4 的五臂对照。
- **它必须在含 `scripts/assemble.py` 的提交上跑**：`5b8b1f7` 那条分叉线没有这个文件，
  exit 1 报 `scripts/assemble.py is absent from the tracked tree`。

历史证据：`5b8b1f7` 那次 exit 1 是**真读数，但基座不对**（那棵树既无汇编器、也无本片包）；
`d005788a` 上那次 exit 0 用的是已被取代的旧实现（靠 rsync 把工作树包拷进导出树）。
两条都在 `RESULT.md` **§8.1 / §8.3 / §8.5** 里逐字保留，并说明了「不是翻烧饼，是换了基线」。

环境前提（都是参数，不是常量）：

- `CHROME_HEADLESS_SHELL` —— 设为你的 chrome-headless-shell 路径。**未设置时**脚本回落到
  `/home/z/.cache/hypermaker-chrome/chrome-headless-shell-linux64/chrome-headless-shell`
  （仅本机有意义；没有这个文件的机器请显式传值）。
- `PYTHON` —— 要 numpy/PIL/yaml。未设置时用 `<检出根>/.venv/bin/python`；tracked-only 模式下
  会被导出给子脚本，否则会回落到没有依赖的 `python3`。
- PNG 逐字节一致**只在本机、本 Chrome、本参数**下成立；换机器/换 Chrome 构建不承诺。
## 文件

| 路径 | 是什么 |
|---|---|
| `PREREGISTRATION.md` | 先落盘的预登记（blob `d73dd9fb…`，在 `c7138ac9` 与 `9db87bc1` 上同值，落盘后未编辑） |
| `RESULT.md` | 判词：逐条对 §1/§2/§3 报、两条原话、能/不能声称 |
| `art/keeper.yaml` | 唯一的源：销头 + 销身 + 环 + 开口销（共 6 个盒） |
| `art/keeper.svg`、`art/keeper.png` | 重建产物，720×400（1:1） |
| `reads/a/READ.md`、`reads/b/READ.md` | 两位盲读者原话，未删改 |
| `check/one_body.py` | 门 1：像素上恰好一个主体连通域 |
| `check/visible_face.py` | 门 3：保持面可见，从 YAML 算，12 条断言 |
| `check/negative_control.sh` | 门 2：变异件必须让两道门真红 |
| `check/measure_occlusion.py` | **不是门**：量开口销到底有多少像素落在画面上，即 `RESULT.md` §4 的数 |
| `check/probe_groups.py` | **不是门**：按组只留该组量被画掉多少，即 §7.1 的表 |
| `check/logs/{gate-green,gate-red}.txt` | 门与负控的原文留档 |
| `replay.sh` | 上面的入口 |
| `logs/replay-{1..6}-*.txt` | §6 的五条臂 + 发布 tip 那次：参见 `RESULT.md` §8.4 的表 |

## 下一次只改一处（本片不执行）

**注意：本节的原措辞已被自己的测量推翻，见 `RESULT.md` §7.1。** 原话是「把 `cotter.blade`
移到 `nut` 右面之外，使二者不再沿 x 重叠」——但 `blade` x∈[-38,-34] 与 `nut` x∈[-48,-38]
本来就只是**相邻**，没有 x 重叠；照它做不会改变任何像素。真正与 `nut` 重叠的是两条腿
（-40…-38），而腿被画掉的 3779 px 里最大一块是 **`blade` 自己（1685 px）**。
⇒ 下一张改的是**接点本身**（保持面不穿过任何板、整段露在前面），不是平移某个盒。
