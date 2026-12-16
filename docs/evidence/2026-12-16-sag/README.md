# 两膝间下垂的布去了哪里？

原画的浅布有几处相邻的隆起，左侧浅布与深裙之间还能见到翻出的蓝色内面。隆起可能由支点造成，也可能是布本身的折叠。先检验一个有两处支撑的宽跨距能解释多少。两膝是构造假说，原画没有裸露的腿可作定位依据。

## 哪条线决定轮廓

沿膝间横距等分的 13 条竖线，分别查承重线、各片未裁切外周和深度裁切后最上方的裙料。以画面左上为原点，y 越大位置越低。只查不透明衣料，不把透色、墨线或背景当成布。远膝 x=197，近膝 x=480。

原稿 kneerim 的跨中承重线在 y=788，深裙和浅翻边共用的外沿在 y=763.9，围裙的上沿在 y=778.6。即使拿掉围裙，外沿也高于承重线。原来的计算只让横过双膝的那排布下垂。另一条从腰口直达远膝的布边在压低后近乎水平，投影时由它决定这段轮廓。

## 两种落布顺序

固定肩、腰、膝、手、前景和相机。两膝之间的垂量用膝间横距的 6% 乘正弦平方，两端斜率为零。下垂的影响沿裙长按高斯函数减弱。只改变投影高度，深度仍由原曲面给出。这个实验检验几何关系，不能证明实际受力。

- slack 先让布下垂，再把自由的围裙横向展开。垂量跟着经线走，预期围裙与下层的最低点错开。
- shared 先横向展开，再让各层按所在横向位置落下。预期最低点更接近，外沿不会因为上层错位而多断一截。
- liningwidth 保持 shared 的承重和外片，沿近膝抬起的区域放宽贴边，向长垂褶一侧渐收。检验更宽的反面是否能让读者分清内外层和坐姿。

|横坐标|原稿上沿|slack 上沿|shared 上沿|
|---|---:|---:|---:|
|291.3|764.6|777.3|777.3|
|338.5|763.9|780.8|780.8|
|362.1|763.6|775.3|779.4|
|385.7|763.3|772.8|776.0|
|432.8|762.6|766.9|766.9|
|480|757.0|757.0|757.0|

slack 的浅翻边在 x 约 343 至 422 之间另断一段。去掉围裙后外沿连续，单独去掉衬里则没有变化。shared 和原稿的外沿均只在 x 约 457 至 525 被围裙覆盖。两种情况下翻边下端都接到反面。可见跨中下移并不能说明各层正确共用同一处支撑。

横向单独移动三个支点，每个支点取 −8、0、8。shared 的腰口不动，各衣片顶点等于先关闭下垂、再按最终横坐标求出的结果。中点垂量随膝距在 16.50 至 17.46 之间变化。slack 作反例，在围裙上触发该断言。另对九组纵向扰动检查正反面、贴边接合、翻转和自交。测试只覆盖这些离散配置。

## 近膝反面

四稿除裙层外的 9352 个三角面、94 条标记与光色场同摘要。shared 和 liningwidth 除贴边外的 20656 个三角面、106 条标记与光色场同摘要。两者的上沿截线结果相同。按可见填色测蓝色反面的纵向范围，未扣除墨线。

|x|shared|liningwidth|
|---|---|---|
|320|825.1–847.4|826.5–861.5|
|345|817.3–838.7|820.0–854.8|
|400|791.8–812.1|801.1–837.1|
|450|796.5–807.5|804.9–839.2|
|480|809.5–862.0|833.2–867.4|

贴边加宽后有一部分随滚边下移。x=480 处反而露出得更少，沿布的宽度与竖直截线的投影长度不能互换。四稿滚边的密采样点分别为 417、421、416、406，各自全部落在一条连续可见路径上。

## 复验

每版隔离重建通过 11 项测试，两次整图渲染各自相同。下列指标只用于破坏告警。

|版本|测试秒数|edge F1|色距|覆盖|全图 SHA256|
|---|---:|---:|---:|---:|---|
|slack|129.833|0.272|46.9|0.683|663ee056c91028115fee57a29812c4c17cee6cf4a570239fe0a7acc5eafa2acd|
|shared|128.814|0.272|46.8|0.683|7d081db9a205d52e32ae26496772178d1b635c14999a1e6019f6f2a3988dd27a|
|liningwidth|125.510|0.270|47.0|0.681|60b97b8ff4f4ef8f085e568fc0394637187a54587c2e497c9aeb4107ac3c20f0|

在工作树根目录运行。构建不含原图。几何检查要使用对应版本的源码，以免把其他版本的未裁切网格同当前 SVG 混用。

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
n=docs/evidence/2026-12-16-sag
d=docs/evidence/2026-12-16-return
r=$(mktemp -d "$PWD/.tmp/sag.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in kneerim slack shared liningwidth; do
    out=$r/$v
    bash "$d/replay.sh" "$out" "$v"
    (export PYTHONPATH="$out/$p:$out"
     .venv/bin/python -B "$n/controls.py"
     .venv/bin/python -B "$n/rail.py"
     .venv/bin/python -B "$n/crest.py" "$out/$p/artwork.svg"
     .venv/bin/python -B "$n/slice.py" "$out/$p/artwork.svg"
     if [[ $v == shared || $v == liningwidth ]]; then
         .venv/bin/python -B "$n/motion.py"
     fi
     if [[ $v == liningwidth ]]; then
         .venv/bin/python -B "$n/../2026-12-16-span/rim.py"
         .venv/bin/python -B "$n/../2026-12-16-grasp/support.py" --strict
     fi)
    for i in 1 2; do
        scripts/draw check "$out/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$out/check$i"
    done
    sha256sum "$out"/check*/draft-fullres.png
    .venv/bin/python -B "$d/bundle.py" "$out/check1" "$out/$p/artwork.svg" --joined
    scripts/draw compare image.jpg "$out/check1/draft-fullres.png" --region 60,680,540,280 --zoom 2 -o "$out/pair.png"
done
.venv/bin/python -B "$n/panes.py" "$r"/*/pair.png
```

## 独立观察的限制

四版各由一名新读者看同一区域 (60,680,540,280) 的双倍对照，两侧逐像素核实。原稿的浅色和背景难分。slack 与 shared 的局部读者提到像发束或飘带，前者注意到台阶，后者觉得上沿仍过平。liningwidth 的读者把两侧都看成帽檐。这个窗没有完整的腰、臂和手，连原画也会误认，不能据此判定哪个坐姿更清楚。

三版整图另行无提示盲读。slack 和 shared 的读者都认为坐姿难辨、深裙平。liningwidth 的读者认为大姿势可以辨认，衣层仍混在一起，线条偏重。每版读者不同，不能把意见差别归因于加宽贴边。三个自动窗实际覆盖深裙、右袖与发束、裙前片，均不含膝间上沿。没有六轴成对评分，未通过整图关卡。

保留 shared 和 liningwidth 对照。停止继续加深低谷。下轮用包括腰、手臂和裙摆的同尺度对照检验原画与试稿的姿势读法，检查滚边宽度是否压掉翻面，以及深裙褶谷和贴边在实际线色下的分离。保留上身和全部几何，单独测试材料边界与褶线的主次。
