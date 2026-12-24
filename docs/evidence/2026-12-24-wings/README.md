# 结翼遮住了哪段衣领？

[领口实验](../2026-12-24-nape/README.md)里的 yoke 保持了肩臂位置。原画的深蓝滚边从两肩向胸前收拢，粉色结翼压在下方。这次先查边缘在空间里能露出多少，再查画线的作用。

## 一根带子，两个不同的取舍

沿左右领片各走三段。第一段从 V 形尖端到颈根，第二段从颈根绕肩，第三段从肩端回到别针。用三角面深度检查每段约半个画面单位间隔的采样点。相邻两端都可见才计入长度，边界处有采样误差。去掉缎带再测，三段都全长露出。两侧内缘在三稿中也都完整。

|稿|左绕肩弧可见长度|右绕肩弧|左下缘可见 / 全长|右下缘可见 / 全长|
|---|---:|---:|---:|---:|
|yoke|47.1|52.0|31.8 / 102.0|52.2 / 127.7|
|dropwing|80.4|52.0|37.4 / 102.0|42.9 / 127.7|
|anchored|80.4|52.0|32.3 / 108.8|70.6 / 156.9|

- yoke 左绕肩弧全长 80.4，其中约 32.2 只受两翼区间遮挡。两翼区间按缎带上的 root 至 tuck 定义，包含进入包结的过渡段。
- dropwing 保持跨距和布宽，减少翼端上抬与去程内层的提拉。尾带和结心顶点摘要与 yoke 相同。左绕肩弧重新露出，右下缘反而少露了约 9 个单位。再用[拆结检查](../2026-12-16-loop/README.md)核对，右翼去程的可见面积从 204.5 减至 39.5 平方单位，左翼从 1020.4 减至 608.4。两翼回程仍有部分压在结心下。看清领片和看清翼内翻折是两件事。
- lapel 尝试沿领座中点到 V 形尖端的方向继续下移别针。旧构造用针的横坐标决定 V 的位置，导致领内五个采样点失去支撑。留作反例，未出图。anchored 将 V 固定回领片自身的中点，颈下的衬片也对准 V。针从 (709.5,476.3) 移到 (695,500.3)，领片下缘随之延长。七个下颌共点保留，领内不再漏空。

两位读者反向看三稿。一位偏好原先更靠近领口的结，另一位觉得下垂更自然。两人都难区分后两稿。左、右领片可见面积依次为 1242 / 1744、2442 / 2607、4066 / 4877。面积增加仍未解决连接感，保留原针位检查线条。

## 只改变下缘的画法

sailor 从 dropwing 的肩端开始，把领片下缘原有细线换成门襟同色同宽的深蓝滚边。两段线共用转折点。居中的粗笔跨出衣料边界，圆头也可能压到结翼上。boundwing 用引擎算出的可见领片填色路径裁切整笔，笔宽在外缘处约留一半。两版所有路径属性一致，区别在于后者的两组线条各自引用所属领片作为裁切范围。与 dropwing 逐项比较，改变的路径仅属左右领片描线。

两位读者按相反顺序比较三稿。一位偏好没有粗滚边的 dropwing，另一位偏好 boundwing。两人都指出滚边短促，领片显得尖。核对两条线的共点，左侧沿肩弧入点的末段相对竖直向下为 −52.8°，出点的滚边首段为 +3.5°。右侧为 +49.9° 和 −4.6°。两侧分别转了约 56° 和 55°。这是离散折线的方向差。肩弧与下缘只保证同点，未约束切向。下一步保留裁切，在衣料构造上检查这个转折。

四次整图盲读仍指出长发合成大块、衣身与裙褶简化、动作不清。部分读者还提到缺少蓝色带尾。四稿自动选区一覆盖帽檐、袖子和长发，另两区覆盖裙片和衬裙，没有证据把裙片改成露出的腿。四稿均未通过整体验收。

## 检查记录

两版几何均通过 26° 至 36° 逐度转身、领片接点、缎带等深截面、缝线贴合、缩放与无穿插检查。四稿各在隔离目录构建，分别检查两次，PNG 逐字节一致。下表只记破损告警，保留原基线。

|稿|边缘 F1|色距|覆盖|PNG SHA-256 前缀|
|---|---:|---:|---:|---|
|dropwing|0.281|46.4|0.679|9e387b7d93e8de0f|
|anchored|0.285|46.0|0.681|bdd0bec1c1afafb6|
|sailor|0.283|46.4|0.679|23c4c333eda173b4|
|boundwing|0.281|46.4|0.679|54ed522dc524199e|

## 从根目录重放

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-wings
r=$(mktemp -d "$PWD/.tmp/wings.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in yoke dropwing anchored sailor boundwing; do
  x=$r/$v
  bash "$d/replay.sh" "$x" "$v"
  PYTHONPATH=$x/$p:$x .venv/bin/python -B "$w/edges.py"
  if [[ $v != sailor && $v != boundwing ]]; then
    for t in docs/evidence/2026-12-{16-loop/area,24-lean/pose}.py; do
      PYTHONPATH=$x/$p:$x .venv/bin/python -B "$t"
    done
  fi
  for i in 1 2; do
    scripts/draw check "$x/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$x/check$i"
  done
  cmp "$x"/check{1,2}/draft-fullres.png
  sha256sum "$x/check1/draft-fullres.png"
  .venv/bin/python -B "$d/bundle.py" "$x/check1" "$x/$p/artwork.svg" --joined
  scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 460,240,560,500 --zoom 1 -o "$x/collar.png"
done
.venv/bin/python -B "$w/verify.py" "$r"/{yoke,dropwing,anchored}/$p/artwork.svg
.venv/bin/python -B "$w/binding.py" "$r"/{dropwing,sailor,boundwing}/$p/artwork.svg
```
