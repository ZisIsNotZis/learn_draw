# 结心是缺一条线，还是缺一个转折？

已有胸结沿一条缎带向前卷，包结与尾带在投影中连成同色。保留卷曲背景、颈片、衣领和胸针。先在实际包结上下边界各加一条折线，要求所有填色路径与旧稿一致。再保留同一组线条语义，让包结鼓起、回折并收束到较窄的带根。后者要在深度裁切后仍有可见的回折面，翼、尾端、领片接点保持原位。

两版各两次无提示整图盲读。若仍认为交叉长条、结心消失或带尾悬空，不宣告接合成立。第二版同时改变宽度与折向，不能把效果单独归因于任一因素。

## 结果

|版本|上、下折线裁切后长度|回折段可见背面面积|edge-F1|颜色距离|
|---|---|---|---|---|
|crease|26.22、26.22|无回折段|0.169|63.9|
|cinch|26.22、16.78|68.67|0.167|64.0|

只加线保留了原有 161 条 SVG 路径的属性，仅多两笔。一人仍认为飘带没有依托，另一人指出尾带与结脱开。加入回折后，一人认为结心偏位、尾带穿过胸前，另一人认为缺少可信的结。核对得知下折线中心比挂点偏左约 6.56 个单位，来自尾带倾斜。单靠这点无法解释读法。两版均未过关。保留 cinch 作为后续结构对照，暂不继续局部修改。下一轮优先解决左右袖与两块平面上衣侧片分别有 69、58 对三角形横穿的问题。

## 复验

在仓库根目录以 CPython 3.14 和新输出目录执行。无参考构建两次各通过 11 项测试，领片接点、转折连续性及深度顺序检查通过。

```sh
d=docs/evidence/2026-12-16-knot
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
bash "$d/../2026-12-16-throat/replay.sh" .tmp/old
for v in crease cinch; do
  bash "$d/replay.sh" ".tmp/$v" "$v"
  PYTHONPATH=".tmp/$v/$p:.tmp/$v" .venv/bin/python -B "$d/../2026-12-16-throat/knot.py"
  scripts/draw check ".tmp/$v/$p/artwork.svg" --outdir "$PWD/.tmp/$v/check"
done
.venv/bin/python "$d/compare.py" .tmp/{old,crease,cinch}/$p/artwork.svg
```

SVG SHA-256 依次为 `d79932b6ed8222df8adc8f205cb377fef41aa834bb7f8883dc1d778bed344e63` 和 `79e99bec15520ffcb6cbe0c99829696e84c42d4f6601e708d1557dd5d0ac2122`。
