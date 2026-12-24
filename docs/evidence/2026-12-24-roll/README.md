# 肩上的转折，带尾的翻面

[滚边稿](../2026-12-24-wings/README.md)在肩头急转。先固定针位，把两条曲线在肩头接顺，再看降低别针能否多露出一段滚边。带尾另做对照，分开检验扭转和背面颜色。

## 接顺肩弧

rollarc 在领片最宽处让两段三次曲线共用向下的切线。两侧控制柄等长，取较短一段弦长的三分之一。lowroll 沿用这个构造，再把针移到上轮较低的位置。领口 V 保持在原处，下缘随别针延伸。

|稿|左、右交点的折线转角|左、右下缘露出长度|
|---|---|---|
|boundwing|56.3°、54.5°|37.4、42.9|
|rollarc|13.0°、19.7°|25.4、29.4|
|lowroll|11.4°、20.8°|32.1、59.2|

三次曲线本身的一阶导数相同，表中仍有转角，因为画面用相邻线段近似曲线。用单侧四点差分复核三种缩放下的导数，核对滚边与肩弧共点、滚边末端与针重合。两种针位通过 26° 至 36° 逐度转身检查。两名局部读者都略偏好 rollarc，信心低。有人认为旧稿没有深色边，实际三版都有，且旧稿两段滚边都露得更长。

另查到颈部的可见路径有变化。移除左右领片重新计算可见面，两稿颈面面积相同，均为 3423.37。保留领片时，boundwing 为 2565.85，rollarc 为 2563.91。分别移除左右领片后差值为 0.52 和 1.42，说明两片都影响了遮挡。

## 哪一面朝前

原画的长带向左扬，短带向下垂，末端都能看到蓝色。原构造两条尾带都只露出正面，两翼却分别以不同面朝前。把整条缎带的反面染蓝会连带改变右翼。

- turnsilk 以 rollarc 为起点，让两条尾带分别在扬起处和垂落处绕中心线转半圈。沿带长用平滑函数改变截面方向，保持各排深度。整条中心线与结心、结翼的顶点摘要和原稿完全一致。布宽方向在投影中旋转，未模拟织物张力。
- bluefold 只给两个自由端的反面配蓝色衬里。分界在材料上的结根，哪个面露出由三角形朝向与深度决定。两稿网格摘要相同，SVG 中只有两项结带填色路径改变。原画蓝色也可能来自遮挡或其他布层，衬里是工作假设。

|可见面积，平方单位|长尾正面|长尾背面|短尾正面|短尾背面|
|---|---:|---:|---:|---:|
|rollarc|5868.4|0|3781.4|0|
|turnsilk 与 bluefold|3124.8|2278.5|1547.2|1226.7|

中心段正反面面积分别保持 4942.7 和 5730.4。等深截面单调检查、领片与带子相交处的前后检查、接点和缝线检查均通过。

第一组放大图下缘在 y=680，截去原画短尾最低处。两名读者分别偏好 rollarc 与 bluefold。扩大取景到 y=735 后，另两名读者都偏好 bluefold，但都难确定蓝色和粉色如何相接。一人把蓝色读成可能独立的第三条带尾。两组同时改变了取景和倍率，不能把差异归因于裁切。保留 bluefold 作下一轮对照，带尾仍平截，参考里能看到凹口和两个角。

四次整图盲读仍指出头发整块、眼神简化、躯干偏直、裙层和手臂关系不清。自动选区一为右袖、帽檐与长发，二和三为裙片和衬裙。没有据此改变腿部遮挡。局部偏好不能通过整体验收，没有晋升基线。

## 破损告警

|稿|边缘 F1|色距|覆盖|两次检查一致的 PNG SHA-256 前缀|
|---|---:|---:|---:|---|
|rollarc|0.277|46.4|0.678|3faac83e8fee3cfd|
|lowroll|0.280|46.1|0.680|ed33e321a0894583|
|turnsilk|0.276|46.5|0.677|a26dc2eb081151a7|
|bluefold|0.276|46.5|0.677|f4e722b146c054a9|

## 从根目录重放

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-roll
r=$(mktemp -d "$PWD/.tmp/roll.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in boundwing rollarc lowroll turnsilk bluefold; do
  x=$r/$v
  bash "$d/replay.sh" "$x" "$v"
  (
    export PYTHONPATH=$x/$p:$x
    if [[ $v != boundwing ]]; then .venv/bin/python -B "$w/sections.py"; fi
    case $v in
      boundwing|rollarc) .venv/bin/python -B "$w/neck.py" ;;
    esac
    case $v in
      rollarc|lowroll) .venv/bin/python -B docs/evidence/2026-12-24-lean/pose.py ;;
    esac
    .venv/bin/python -B docs/evidence/2026-12-24-wings/edges.py
  )
  for i in 1 2; do
    scripts/draw check "$x/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$x/check$i"
  done
  cmp "$x"/check{1,2}/draft-fullres.png
  sha256sum "$x/check1/draft-fullres.png"
  .venv/bin/python -B "$d/bundle.py" "$x/check1" "$x/$p/artwork.svg" --joined
  for view in 'collar 460,240,560,500 1' 'tails 360,360,520,320 2' 'bow 350,355,540,380 1'; do
    read -r key box zoom <<< "$view"
    scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region "$box" --zoom "$zoom" -o "$x/$key.png"
  done
done
.venv/bin/python -B "$w/compare_roll.py" "$r"/{boundwing,rollarc,lowroll,turnsilk,bluefold}/$p/artwork.svg
```
