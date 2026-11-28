# 渐深

[定稿 PNG](artwork/ray.png) · [定稿 SVG](artwork/ray.svg)（1400 × 822）

![两格水下画面：左幅的蝠鲼近乎展开，右幅的画面右侧鳍尖向下卷，尾尖更偏右。](artwork/ray.png)

两位只看定稿图的 AI 首读者都把定稿读成同一鳐形对象的两种姿态。左格近展开，右格的画面右侧鳍尖往下卷，尾尖更偏右。头部凹口、眼点、背纹和尾根的位置让两格接得上。单看图不能判定翼拍先后、实际游向或动作原因。

## 借了什么

从[《撑起》](../../../.scratch/3780-lift/README.md)借的是建模办法：用同一材料坐标描述局部约束与远处轮廓的关系，不画两套外轮廓。实际复用代码来自[公开空间接口](../generic-spatial-api.md)：支撑平面和相机、三角面及其可见区（`component_faces` / `visible_scene_regions`），以及笔触深度裁剪（`visible_segment_spans`）。没有导入《撑起》的场景或姿态。

[本作生成器](draw_ray.py)自写翼根角与翼展弯曲的联动、尾部随动及 UV 笔触映射。两幅只有 `drive` 输入不同（`.06`、`.93`），固定盘身和翼根截面，共用镜头、网格取样、光照规则和水景。UV 笔触沿面片分段后再投影，避免用跨错面的 3D 短弦送进裁线器。这是为图写的运动学；等长指翼展基准线的离散步长，不代表整张网格无拉伸，更不是材料、接触或游动仿真。

## 干净复跑

从**含本页的仓库检出目录的根**执行。需完整取得固定基线提交的 Git 对象、Python 3 和系统动态库 librsvg、Cairo、GObject，不需 Python 第三方包。下面另建干净的基线工作树，出图只写新的专用目录；不覆盖定稿，不自动清理。使用 POSIX shell。

```sh
(
    set -eu
    unset PYTHONPATH LEARN_DRAW_ROOT PYTHONOPTIMIZE
    piece=teaching/r1-reference-free-method/deepening
    pin=29c4fc7525920ca6d9f458d784313655d822628c
    run=$(mktemp -d)
    printf 'Replay directory: %s\n' "$run"
    git worktree add --detach "$run/base" "$pin"
    python3 -B "$piece/draw_ray.py" --base "$run/base" --out "$run/render"
    cmp "$piece/artwork/ray.svg" "$run/render/ray.svg"
    cmp "$piece/artwork/ray.png" "$run/render/ray.png"
    python3 -B "$piece/verify_ray.py" --base "$run/base"
    python3 -B "$piece/probe.py" --base "$run/base" --svg "$run/render/ray.svg"
)
```

两项 `cmp` 均相同才算字节复现。已核验 Python 3.14.10、librsvg 2.63.3、Cairo 1.18.4 下两件均一致；其他环境先核 SVG，不保证换光栅库后 PNG 字节一致。

| 定稿 | SHA-256 |
| --- | --- |
| SVG | `c5efd34437e4460ac1bd55105733fff8ad747407a438e72cb25cdb74987b6999` |
| PNG | `df06d3e5a22d0d9071e1887c21621e4548b871f5e4b71f3cb0adf91589e6ad57` |

## 验到了哪里

- [作者核验](verify_ray.py)加跑 `.495` 中间态：三态共用 53 个材料截面，固定其中 13 个盘身／根截面，40 个翼展基准步长保长。右格实际有填面和笔触裁损。反序提交只对比几何量，不要求字节一致，也不是下面的深度反事实。
- [独立探针](probe.py)检查重建 SVG 的右格填充。保持投影 XY、颜色和提交顺序，仅反转投影深度，一个实际重叠点的可见面由 `disk.50.4.1` 换成 `disk.49.6.0`，一处不重叠的对照点不变。另有合成场景：把遮挡件从前移到后，填面赢家翻转，被裁笔段恢复。这两项分别检查真实成图的一处填面和合成用例的裁线，不是全图逐点核验。

这次只留下一件独立作品如何复用、如何复跑的实例，不据此推断通用移交能力，也不新增关系接口。
