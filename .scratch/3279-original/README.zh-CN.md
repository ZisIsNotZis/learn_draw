[English](README.md) | **简体中文**

# #3279 — 两张成图，一个 builder

两张由代码画出的图：`out/plate1.png`（《卸货》）和 `out/plate2.png`（《窗台》），各带一张渲染它的
SVG。完整记录、外部读者的原话读图回执和摘要都在 `RESULT.md`；在任何图存在之前就写下的验收线是
`PROTOCOL.md`；四次读图与两次独立重建的原话在 `READING.md`。

## 验收 — 一条命令，只读

```sh
python3 verify.py                                    # 这个解释器必须能 import numpy
PYTHON=/path/to/python python3 verify.py             # 显式指定另一个重建解释器
```

这是验收入口。它按提交原样读取 `out/`，**不向任何地方写入**：运行前后整棵树逐字节相同（不留临时目录、
不留 `__pycache__`、不留 `check*/`）。在普通检出里直接可跑，只需要 `limb.py`、两个出图脚本和仓库里的
`scripts/vector_visibility.py`。

写 `python3` 而不是 `python`：Debian/Ubuntu 的标准安装没有 `python` 命令，而本文件没有 shebang，
短的那个会在验收开始前就失败。

这里有两条解释器，起作用的是第二条：`verify.py` 本身只用标准库，但它会在子进程里驱动
`plate1.py`/`plate2.py`。`PYTHON` 指定的是那个子进程的解释器，默认就是运行 `verify.py` 的这个。
它若不能 import numpy 或加载 librsvg，运行会直接用一句话停下，而不是报一个「像几何出错」的失败。

它给出四个断言，任何一条不成立就以非零码退出：

1. **完整** — 四件交付物齐全且非空：`plate1.png`、`plate1.svg`、`plate2.png`、`plate2.svg`。
   缺一件就是 `MISSING out/plate2.png` 并判失败，绝不当作「无内容可比」跳过。
2. **稳定** — 每张图在临时目录里各重建两次，PNG 与 SVG 字节均一致。
3. **重建就是交付的那张画** — 逐格式与提交的字节比对，报 `holds` 或 `DIFFERS`。
4. **没有手写的绘制顺序** — 每个可见面都来自深度引擎。

## 重新生成 — 另一条命令

```sh
./build.sh                # 重建到 ./out        （权限位已是 100755）
./build.sh --outdir DIR   # 重建到别处，./out 保持不动
bash build.sh             # 同一条命令；若检出丢了可执行位就用它
```

`./build.sh --verify` 只跑验收、不重建，因此它也不动 `out/`。它只是顺手，真正的关口是 `verify.py`。

**为什么两条命令必须分开，一句话：** 先重建再检查的入口会把被删掉的图补回来，然后对一份残缺的交付报
`PASS`——这正是这个目录以前的行为，失败证据记在 `RESULT.md` 的「Proven failure paths」一节。

## 重建依赖

numpy，以及光栅化用的 librsvg-2 / cairo / gobject-2.0。`build.sh` 会依次在 `$PYTHON`、仓库 venv、
`python3` 里挑一个真能 `import numpy` 的解释器，挑不到就大声报错而不是假定某个能用。这里没有描摹、
没有采样、没有从像素生成。

## 这一次交付的清单

十五个文件，全部在 `.scratch/3279-original/` 内：

| 文件 | 作用 |
| --- | --- |
| `limb.py` | 唯一共享的 builder：相机、深度、光区分割、关节链求解、光栅化 |
| `plate1.py` / `plate2.py` | 只决定「画的是什么」，不拥有投影、遮挡或求解 |
| `build.sh` | 重建入口 |
| `verify.py` | 只读验收入口（上文的四个断言） |
| `out/plate1.png` `out/plate1.svg` | 第一张成图及其源 SVG |
| `out/plate2.png` `out/plate2.svg` | 对照成图及其源 SVG |
| `PROTOCOL.md` | 在图存在之前冻结的验收线 |
| `READING.md` | 四次外部读图的原话，以及两次独立重建的回执 |
| `RESULT.md` | 完整记录：失败路径、根因、逐项摘要 |
| `CANDIDATE.md` | 候选说明：基线、清单、干净检出复验结果、能否关闭项目的判断 |

不在这份清单里的：`try*/`、`check*/`、`probe*.png`、`crop-book.png`、`probe_layout.py`、
`score_final.py`。它们是布局搜索和过程留痕，留在本地工作副本里，不作为交付物。
