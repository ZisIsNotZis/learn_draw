# 贴颊的卷发与鬓角后的粉色

从[分开远侧鬓发的 cleft](../2026-12-24-pitch/README.md)出发。先问直束变成卷束后，读者能否看出它沿脸颊转向颈部。再保持卷束不动，检验后面的一小块粉色能否读成耳朵。

## 按边界区分两种解释

原画中，近侧鬓角后有一块粉色。以下是原尺寸 JPEG 上的点，坐标从左上算。用同一条视线查两稿三角面的前后次序，忽略墨线与照明。位置对应不保证两张图的轮廓对齐。

|原画位置|代表点 RGB|卷发稿 ringlet|耳部稿 earseat|
|---|---|---|---|
|鬓角后 (769,332) (768,337) (766,341)|211,175,199（中点）|后发 ×3|近耳 ×3|
|颈部 (738,375) (750,387) (728,397)|217,174,191（中点）|颈 ×3|颈 ×3|
|眉侧 (743,232) (750,240)|219,172,193（首点）|刘海 ×2|刘海 ×2|
|亮颊 (702,322) (742,309)|242,232,213（约）|脸 ×2|脸 ×2|

颜色支持阴影中的皮肤这一解释，但发束内侧也可能带粉色。眉侧两点尤其提醒我们，色相相近时仍要看遮挡。

- ringlet 从头骨上的发根出发，用颊侧切点控制外弧，下巴和头部半径控制落点。沿下垂方向取 73 个截面，越过太阳穴后渐入回卷，弯处加宽，末端收细。曲线投影在固定深度上，不能据此推断发束绕到颈后。
- earseat 沿脸颊到颈后起点取八个共用顶点，外缘用一段弧线闭合。与脸颈同深，发束在前，后发在后。用阴影色区分这个候选面。尚未单独检验颜色、外缘线和面积各自的影响。

## 检验与局限

横转 29°、32°、35° 与侧倾 −2°、1°、4° 交叉。两稿九种姿态下发根中点都在刘海内，截面朝向一致，眼部包含关系成立。耳面与颈部共一点，边界没有穿过脸或颈。两稿另通过风吹发束、帽体、喉部和九组帽檐检查。喉部与下颌共七点。

逐项比较 SVG，第一步改变 19 项，包含近眼和睫毛的可见范围。虹膜、瞳孔、高光、手和裙子的填色路径保持。第二步只改变耳面、耳缘和后发填色。左右局部图均核对过原尺寸来源。

局部对照中，一位读者偏好 ringlet，仍看不清发梢怎样接到颈旁。另两位交换顺序比较 ringlet 和 earseat，都读出了 S 形，也都无法选稿。核对原尺寸输出，实际有 282 个像素改变，局限在 [759,782) × [303,346)。读者提到的粉色耳朵不能证明两稿都有耳面。保留 ringlet 作工作对照，暂缓耳内细节。接下来沿下颌到衣领横切，区分颈本身窄与长发遮去颈侧两种解释。

两位整图读者分别看一稿，都指出发束太厚、眼部简化、衣装层次和姿势有偏差。自动选区一落在袖子、帽檐下侧与长发，二区和三区是裙层。读者将局部认作皮肤的说法不能推翻 B5 的遮腿约束。

|稿|边缘 F1|色距|覆盖|两次独立检查所得相同 PNG 的 SHA-256 前缀|
|---|---:|---:|---:|---|
|ringlet|0.275|47.2|0.671|f5590df1216e169e|
|earseat|0.278|47.2|0.671|8f1278f5ae2c3fc9|

这些数只用于发现破损。没有更换基线。

## 从仓库根目录复核

构建树不含参考图。检查和局部对照阶段才打开原画。完整重放还会执行历史检查。

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-ringlet
r=$(mktemp -d "$PWD/.tmp/curl.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in cleft ringlet earseat; do
  x=$r/$v
  bash "$d/replay.sh" "$x" "$v"
  if [[ $v != cleft ]]; then
    for t in "$w/proof.py" "$w/sample.py"; do
      PYTHONPATH=$x/$p:$x .venv/bin/python -B "$t"
    done
    PYTHONPATH=$x/$p:$x .venv/bin/python -B docs/evidence/2026-12-16-brim/branch.py --strict
  fi
  for i in 1 2; do
    scripts/draw check "$x/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$x/check$i"
  done
  cmp "$x"/check{1,2}/draft-fullres.png
  sha256sum "$x/check1/draft-fullres.png"
  .venv/bin/python -B "$d/bundle.py" "$x/check1" "$x/$p/artwork.svg" --joined
  scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 520,130,360,330 --zoom 2 -o "$x/eyes.png"
done
.venv/bin/python -B "$w/compare.py" "$r"/{cleft,ringlet,earseat}/$p/artwork.svg
```
