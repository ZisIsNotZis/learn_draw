# 下颌到领口

旧颈片、补洞阴影和新颈部各自定位，旧裁片仍在下巴下方 47 单位处画下颌线。改成由下颌向肩部展开的一片颈部，领片留出偏向近颊的开口。固定胸结挂点、五官、肢体和卷曲背景。检查下颌共边、领口内是否露底、颈片是否穿过其他表面，以及胸结是否仍接在领片上。观察盲读是否仍有头胸脱节、领口拥挤和肩部漂浮。

## 结果

颈片取近颊下颌弧的 11 个三维顶点，沿两侧曲线展开到领座，伸入前襟。旧裁片及阴影填补片均已删除。新颈部可见面积约 3030，包围框 x=686–753、y=344–439。领座开口从狭缝改为偏向近颊的 V。沿领片内边的 16 组对应点横向各取 5 点，都有颈片承接。颈片、领片与其余部件未检出横穿。离散采样不能排除亚采样间隙，横穿检查也不排除共面重合。眼部主要填色、脸、双臂、手掌和背景路径属性相同。左袖、上衣和后发等部件的可见片段随遮挡重新计算。

两位读者仍觉得领口和肩袖连接不清，胸结像脱开的带子，一位看不到结心。帽发仍压过脸，坐姿未证实。保留为结构对照，不晋升。肩袖与上衣的衔接仍需复查。

按布料展开顺序给每段三角片标名，保留深度竞争者，重算可见面积。两稿的各段读数在小数点后两位相同。中央包结段 wrap 到 knot 可见正面 1049.22、背面 0；下垂段 knot 到 fall 可见正面 2425.51、背面 0。两段之间没有折线或翻面色差。可见面积说明包结没有完全藏住，仍需区别轮廓缺失和折叠造型两种解释。

## 输出和复验

对照稿中胸结两面共用一个 SVG 路径 ID，按 ID 单值读取会漏掉一面。对比脚本保留同名记录，输出端给多色部件的各色路径增加色号，保留共同的 data-part。盲评版本 SVG 为 `f167902fe866c4bf1e6fc5e921fe87a79f4b4243b32eacd7779e62c094a7b483`。修正后为 `961aa00848f86b437a95deb65295154b1ac250a4bcffe94f2f993c383acb22d8`。还原两个 ID 后 SVG 字节相同，前后两次 draw check 的全尺寸 PNG 字节相同。两次各通过 11 项测试，事后 edge-F1 0.169，颜色距离 63.9。

在仓库根目录用 CPython 3.14，输出到新目录。构建不带参考图。

```sh
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-throat
bash "$d/../2026-12-16-field/replay.sh" .tmp/neck-base curl
bash "$d/replay.sh" .tmp/neck-new
for out in .tmp/neck-base .tmp/neck-new; do
  export PYTHONPATH="$out/$p:$out"
  .venv/bin/python -B "$d/../2026-12-16-field/neck.py"
  .venv/bin/python -B "$d/knot.py"
done
.venv/bin/python -B "$d/compare.py" .tmp/neck-{base,new}/$p/artwork.svg
scripts/draw check .tmp/neck-new/$p/artwork.svg
```
