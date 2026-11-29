# 冻结候选的验收记录

验的是「从公开 checkout 能不能审、能不能复建」，不是画面质量。画面与 #3951 交付稿逐字节相同
（这一条只能在作者工作树里核：#3951 不在公开提交里；读者能核的是本切片冻结的两个哈希）。

## 怎么造的这次检出

`git archive 84b1136f17182cee1c4be728324e2616c0677b40 | tar -x` 到一个空目录（该提交是
`origin/master`，且本地对象库中 0 个缺失对象），再把本切片的发布件放进 `.scratch/3966-figure/`。
检出里没有 `local/`、没有 `.tmp/`、没有本机的 venv —— 与别人 clone 下来看到的一样。

## 四步，按 README 原样执行

| 步 | 命令 | 结果 |
| --- | --- | --- |
| 1 | `uv venv .venv --python 3.14`；`uv pip install --python .venv/bin/python 'numpy==2.4.6' pillow` | 3.14.10 / NumPy 2.4.6 / Pillow 13.0.0，几秒 |
| 2 | `tools/rebuild.sh kept …` | 退出 0；SVG `c10f69d4…`、PNG `5ecff2cb…` 与冻结件逐字节相同；报告删掉 `svg` 字段后相同；`Ran 11 tests` / `OK`。实测 82.9 秒 |
| 3 | `tools/rebuild.sh trial …` | 退出 0；SVG `1f99bf32…` 对上记录的哈希，PNG `4f23d635…` 与随包字节相同；11 项测试同样通过 |
| 4 | `tools/compare.py` | 退出 0；四张随包图哈希全对；内存里合成的并排图与随包 `study-comparison.png` 逐像素相同（`5d47dbc6…`）；打印 820 个像素、`bbox=(419, 700, 632, 800)`、`y>=806` 无变化 |

跑完之后在切片目录里 `sha256sum -c MANIFEST.sha256` 仍然全过。不过这一句原来是靠「跑一遍没变」支撑的；
第 4 步现在根本不写随包文件：它在内存里合成并与 `study-comparison.png` 比像素，输入被动过就报红退出。
运行后 `git status --porcelain` 只有 `?? .scratch/3966-figure/` 一行，固定提交里被跟踪的
`A-full-figure-v2/artwork.svg`、`build-report.json` 都没有被改写，它的 `manifest_full.py --check`
仍报 `26/26 entries OK`。

## 顺带确认

- **不碰检出本体。** 报告测试要求构建产物就在它自己源码旁边，所以脚本在**输出目录里**的那份
  临时拷贝上满足它（`$OUT/input/…/A-full-figure-v2/`），公开检出本体一个字节也没动：
  实测运行后 `git status --porcelain` 只有 `?? .scratch/3966-figure/`，固定提交里的
  `A-full-figure-v2/` 既无改动，`manifest_full.py --check` 也仍报 `26/26 entries OK`。
  代价是输出目录里会多一份 `input/` 子树，报告里的路径因此指向那个临时位置。
- **保留稿的字节与 #3951 交付件相同**（`cmp` 过 SVG 与 PNG），本切片没有另起一版画面。

## 两个负控

- **补丁是必要的。** 同一提交、同一解释器、不打补丁直接构建，得 SVG `82e5d2d4…`（62 个部件里含
  `A-fold-cream`、`A-lining-pink` 等试稿前才有的块），不是保留稿也不是试稿。所以第 2、3 步的字节
  一致确实来自补丁所描述的改法。
- **核对会报红。** 复制一份冻结件、往 `kept/artwork.png` 末尾追加一个字节再复建，`cmp` 失败，
  退出 1。同样的保护也覆盖 SVG 与报告。

## 没能验的

- **只承诺 3.14，但 3.12/3.13 实测也逐字节一致。** 我自己在固定提交上跑了三档（同 `numpy==2.4.6`、
  Pillow 13.0.0）：3.12.16 → `c10f69d4…` / `5ecff2cb…`，3.13.18 → 同上，3.11.18 → SVG 首差 byte 10456、
  PNG 39 px 差、最大 3/255。所以边界是「3.12 及以上」，不是「非 3.14 都不行」；`rebuild.sh` 在 3.14 上
  打印 promised、3.12/3.13 打印 observed 后继续、低于 3.12 退出 3。
- **没做归因。** NumPy ≥2.5 的元数据就要求 Python ≥3.12
  （`uv pip install --python-version 3.11 'numpy>=2.5'` 报 `numpy>=2.5.0 depends on Python>=3.12`），
  3.11 只能配 2.4.6，「解释器」与「NumPy」在那里分不开，所以不声称是解释器本身。
  跨版本只承诺画面几乎一致。
- **同一解释器换了 NumPy 也能对上。** 3.14.10 上 NumPy 2.4.6、2.5.4、2.5.5 三次都逐字节复现。
  但那些 NumPy 版本是当次装出来的，不是文档能引导出的环境：根 `requires-python` 只写 `>=3.11`，
  `numpy` 没打钉，按根 Quick start 装到哪个版本随日期走，而本页第 1 步钉的是 2.4.6。
- **根 Quick start 给的解释器随时间变，不是随宿主变。** 09:30 那版这里写的是「宿主属性」，实测不成立：
  `uv venv .venv` 对已存在的 `.venv` 直接沿用（先建 3.11.18，再跑一次仍是 3.11.18），空目录里则取当时
  可用的最新一个（本机 uv 0.13.9：现在给 3.13.18；`--python-preference only-system` 给 3.14.10；
  下限写到 `>=3.14` 才给 3.14.10）。本检出的根 `.venv` 建于 11-25，当时最新是 3.11.18，于是它一直停在
  不能复现的那一档；04:16 装上 3.12.16 后在空目录里建就是 3.12.16；08:58 之后是 3.13.18。
  用那个 3.11.18 的 `.venv` 跑第 2 步会 `cmp` 失败——这是环境，不是画面。
  所以 README 要求先看 `python -V` 再决定复用或显式 `--python 3.14`，`rebuild.sh` 低于 3.12 时退出 3
  （实测退出 3，且不建输出目录）。
- **别家光栅器没试。** 只用过系统的 librsvg 2.63.3 + Cairo 1.18.4；Chrome/Skia 下的 PNG 字节未核。
- **没有预览评审。** 这次只核交付链路，没请读者看图，也没重开画面判断。
