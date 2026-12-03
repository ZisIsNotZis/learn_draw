# 叶下 · 一幅小画，一次前后对照

**Python setup:** From the repository root, run `scripts/check-env` first (2: no interpreter; 3: missing Python dependencies; both print setup instructions), then return to the directory specified below.

![叶下：红鱼斜向右上，鱼身在睡莲叶的边缘处被挡住](evidence/artwork.png)

[原尺寸 PNG，640 × 460](evidence/artwork.png) · [SVG](evidence/artwork.svg) · [翻转遮挡的对照 PNG](evidence/control.png)。如果你要自己做一次冷读，先只开一幅图，不要先看下文或图注。

## 这一幅验证了什么

从[楼梯搬运记录](https://github.com/ZisIsNotZis/learn_draw/blob/3e0f28d06dfc82e9940346df9f85532889e0e6a2/.scratch/3369-haul/REUSE.md)里带走的是**让深度切断后方物体的轮廓**：例如前臂挡住货物侧边，侧边在前臂另一侧才重新出现。从[搬梁 r32](https://github.com/ZisIsNotZis/learn_draw/blob/3e0f28d06dfc82e9940346df9f85532889e0e6a2/.scratch/3446-handoff/README.md)里带走的是**先验收大轮廓交界，再谈小细节**：手指没看清，袖口与梁边从哪侧会合仍能让读者辨出谁托、谁扶。这里不移植人形、爬楼的相机或手部工具，而是让一条从左下到右上的鱼身跨过叶缘，把问题压成一个原尺寸就能读的交界。

最可能错的是看成鱼身贴着叶缘结束，而不是还有一截藏在下面。[出图前约定](PLAN.md)先锁定这个风险。鱼尾、鱼身的横截面和叶瓣都按关系生成；没有靠擦掉一段鱼身来画遮挡。`build.py` 只在对照中把整组红鱼的投影深度加 20（鱼基准 10，主叶基准 20）；投影坐标、形状、颜色和水纹源数据不变。原来的 `visible_regions` 决定谁截断谁，原来的 `limb.raster` 走 librsvg → Cairo 的 CPU 路径。

**第一轮冷读即读对。** 四位同伴每人只看一张无字 PNG，在 640 × 460 原尺寸先自由说画面，再说交界依据。正式画 2/2 首先读出鱼伸入叶下，指出连续的叶下缘截断鱼的橙色轮廓，有一位还用浅黄斑被截断作旁证。对照 2/2 读出鱼在前，指出完整的鱼头或鱼背遮住叶缘。静态图没告诉他们鱼是否在动、是否真的碰叶，或对照中鱼相对水面的高度；这些不计作成功项。[分组、题面和读图记录](readings/RESULT.md)。

**用时与轮次。** 从写判断到冻结两张图约 6 分钟：一版内部草图、一次成组的造型整理（改鱼尾和鳍条、收圆对照可见的鱼吻，另微调水面和配色），没有重选构图。两张图一起冻结再送读，约 4 分钟收齐一轮反馈；读后没有再改画。冻结的一对 SVG → PNG 本机出图耗时约 3 秒；独立复验和交付整理另计。对照证明不重画就能翻转并检验关键读法；它不是「有／无此流程」的盲测计时，不能估计方法因果上省了几轮。鱼叶也比多人握持简单，不能用旧画的轮数直接相减。

## 本地复验

在项目根目录，使用已有离线 Python 环境：

```sh
.venv/bin/python .scratch/3546-pond/verify.py
```

也可把本目录连同 `vendor/` 和 `evidence/` 拷到独立目录，在那里用同一个 Python 运行 `verify.py`。不需要旧画、Git 对象、参考图、浏览器或网络。依赖 Python 3、NumPy、Pillow 和系统 CPU 库 librsvg-2、Cairo、GObject；本地验证栈为 Python 3.11.18 / NumPy 2.4.6 / Pillow 13.0.0 / librsvg 2.63.3 / Cairo 1.18.4。换栈后的 PNG 字节一致性没有承诺。不要传 `-O` 或设置 `PYTHONOPTIMIZE`；vendored raster 使用断言执行部分 Cairo 调用。

入口先验冻结文件，再在空临时目录调用真实构建；要求 SVG 和 PNG 四份都逐字节相同，并检查交界处颜色互换及差异范围。不从冻结 PNG 代读构建结果。预期 `PASS: both SVGs and both PNGs rebuilt byte-for-byte on CPU`。想保留自己生成的文件，另在空目录运行 `.venv/bin/python .scratch/3546-pond/build.py --out /path/to/new-directory`。

实测最大 RGB 通道变化 >4 的像素有 2,461 个（全画约 0.84%），集中在 `(312,205)–(417,241)` 的鱼叶交界，右、下界不含；总共 2,570 个像素有非零差值，含叶上幅度不超过 4 的细小差异，不能说交界外逐像素完全一样。数值检查只看对照有没有实质越界，不替代读图。[独立技术复核](readings/TECHNICAL.md)从隔离拷贝复跑通过；只取消鱼的深度偏移时，验证按预期退出 1。

## 带去下一幅画

先选一个能用一句话判错的关系，再在原尺寸找两段相遇的轮廓：谁能越过交界保持连续？谁应在交界截断？保留足够长的可见形状让人知道「后面那段是什么」，不要把答案押在眼睛、指尖、材质亮点上。把前后次序作为可翻转的单一输入；在动色板或补纹理之前，看少量没见过前稿的人是否读出不同结果。若两组读成一样，先回到轮廓的相交位置和可见长度，而不是反复润色。下一次要比较省了多少工时，另用复杂度相当的两张新构图，事先规定起点、目标和停止规则。

范围仅是这幅独立迁移小样，不恢复 R1a，也未进行 GPU 训练、推理、跑分或 GPU 依赖验证；未改动旧图和已发布基线。
