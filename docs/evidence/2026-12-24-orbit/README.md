# 眼睛看起来小，是谁遮住了它？

从 swing 分支出发。固定身体、头部、头发、眼眶中心和配色。原画远眼较窄，虹膜向脸内倾，近眼上睫毛向外眼角折下。整图评审多次提到眼小，先分清开口、遮挡和眼轴方向。颜色与柔光本轮不动。

## 眼白外轮廓能露出多少

按场景三角面深度求可见多边形面积，单位为画面单位的平方。测开口时暂时排除虹膜等眼内颜色，避免把瞳孔当成眼睛损失。下表每格依次列出眼白完整外轮廓、加回眼皮和睫毛、再加回头发的面积。最后一列为远眼和近眼最终面积分别除以同一稿可见面部底色面积，分母不含上眼皮，也会随眼睛大小而变。只测填色，未计墨线和光场。

|稿|远眼|近眼|相对面部底色|
|---|---|---|---|
|swing|1041 → 891 → 875|2009 → 1719 → 1655|5.9%、11.2%|
|aperture|1327 → 1135 → 1116|2485 → 2127 → 2043|8.0%、14.7%|
|canthus|1327 → 1135 → 1116|2485 → 2126 → 2042|8.0%、14.7%|
|meridian|1230 → 1055 → 1026|2435 → 2083 → 2022|7.3%、14.3%|
|hinge|1327 → 1135 → 1135|2485 → 2126 → 2096|8.2%、15.2%|

原稿两眼各约 14% 被眼睑与睫毛遮住，头发再遮住原面积约 1.5% 和 3.2%。瞳孔和高光在原稿与修正版中都全部露出，按面积保留两位小数核对。移开发束能找回的开口有限，发型仍可能改变人对脸的观感。

## 四种构造

- aperture 只调大眼部局部坐标的纵向尺度。所有眼内色块和眉睫随之伸展。远近眼的可见面积分别增加约 27% 和 23%。
- canthus 保持开口尺度，让近眼睑向外下转、睫毛加厚、末梢回折。试把中央下压幅度从 0.45 降到 0.29 时，眼睑不再压住远眼虹膜，局部检查即淘汰。恢复中央下压后再出图。相比 aperture，两眼的瞳孔、高光路径未变。
- meridian 令两眼纵轴向下巴收拢，远侧斜率更大。局部纵坐标与睑角倾斜耦合，面积也变小。检查眼球在脸内仍能通过，但远眉梢越界，部分角度连眼皮也越界，只留作反例。
- hinge 把折转起点放在上睫毛附近，只让下方随投影高度向内收。远近眼裸面积与 canthus 相差均小于 0.05。九组角度下眼球通过原有包含检查，眉、上睑和睫毛未检出越界顶点，眼部轮廓与脸边未检出交叉。

### 多出来的后发路径点

meridian 的后发填色路径多出三个点，离原线段最远不到 0.00005。核对可见残片时，单独把脸面提升到眼睛前方，远侧睑、眉、睫均无可见残留。即使轮廓越过脸边，其他前景仍能遮住它。路径有差异，不能据此声称画面上多了一块眉毛。hinge 与 canthus 的眉毛、后发路径逐字相同。

## 读图

四次整图盲读都仍提到眼小或简化、面部转向弱或发束生硬。四版的三张自动方窗经坐标复核，范围分别在袖山与发束、深裙与衬裙、深裙与浅色前片，不能用来定位眼睛。另用同一面部裁窗做两倍对照，逐点核对左右图来源。

比较 swing 和 aperture、aperture 和 canthus 的两名读者均不能明确排序。第三名读者在 meridian 和 canthus 之间略偏好后者，认为睑线更有压低的感觉。另两位读者用相反顺序比较 swing 与 hinge，均倾向 hinge。一人读出左下视线，另一人只略偏好，认为两稿仍接近正视。两人都觉得头部低俯和侧转不足。优先保留 hinge 供姿态研究，不能把联合变化归功于单一变量。未更新基线。

四版各通过 11 项测试，按表中顺序分别耗时 170.913、170.037、181.216、171.078 秒。原测试未检出 meridian 的远眉越界，须同时复核支承轮廓。

|稿|边缘 F1|色距|覆盖|两次全尺寸 PNG 一致的 SHA-256|
|---|---:|---:|---:|---|
|aperture|0.264|48.2|0.670|eaf29aeb32fa7b2e09b6cf84ef414e026752c22c516db807da537fd49c079d31|
|canthus|0.264|48.1|0.670|79aa79660d3cebf190e507cd852e806648f1e3900ab87c238a99dccee62ac5e9|
|meridian|0.263|48.2|0.670|5cae5da0b5cb50270b7406d79248b376d736d87918f38665580167056f749372|
|hinge|0.263|48.2|0.669|c8d7a93c3e6981704e45ef9425bee60ef06be01dc09776b1ac60bdf474f66692|

## 复现

工作树根目录下运行。隔离构建无参考图，构建完成后再由外部比较。

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-orbit
r=$(mktemp -d "$PWD/.tmp/orbit.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in swing aperture canthus meridian hinge; do
    x=$r/$v
    bash "$d/replay.sh" "$x" "$v"
    args=()
    if [[ $v == meridian ]]; then args+=(--negative); fi
    if [[ $v == hinge ]]; then args+=(--strict); fi
    (export PYTHONPATH="$x/$p:$x"
     .venv/bin/python -B "$w/area.py"
     .venv/bin/python -B "$w/support.py" "${args[@]}"
     .venv/bin/python -B "$w/spill.py"
     .venv/bin/python -B docs/evidence/2026-12-16-look/probe.py)
    for i in 1 2; do
        scripts/draw check "$x/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$x/check$i"
    done
    cmp "$x"/check{1,2}/draft-fullres.png
    sha256sum "$x/check1/draft-fullres.png"
    .venv/bin/python -B "$d/bundle.py" "$x/check1" "$x/$p/artwork.svg" --joined
    scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 520,130,360,330 --zoom 2 -o "$x/eyes.png"
done
.venv/bin/python -B "$w/compare.py" "$r"/{swing,aperture,canthus,meridian,hinge}/"$p/artwork.svg"
```
