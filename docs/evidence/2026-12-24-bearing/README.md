# 肩、腰与膝之间，哪里丢了坐姿？

[上一轮](../2026-12-24-palm/README.md)的单图观察把原稿读作坐着向左转，习作却偏直。若问题在胸前朝向，提前向左绕行的门襟应改变上身读法。如果缺的是裙布重力，延长髋下的悬垂段应让膝面更明确。交叉两项改动，沿用 cufflip 的头、手、关节和镜头。

## 先排除翻面

laploop 让裙片在膝和髋之间沿原曲面延伸。支点扰动检查在第一组就发现正面三角形反向，放弃出图。hang 改在横向收褶完成后，把低于髋的高度差放大一半，内衬与面料共用变换。九组支点扰动下翻边方向正确，默认姿势下裙层无穿插。三稿均检查了 26° 至 36° 的转身。

## 两项操作实际改了什么

- 画面向右、向下为正。肩中点 (765,457)，腰中点 (680,687)。31° 时门襟下段从 (673,587) 到 (653,682)，提前绕行后从 (665,595) 到 (652,682)。露出的线更靠左，却也更接近竖直。这个对照没有改变胸廓本身的倾角。
- 裙边最低采样点从 (649,923) 落到 (649,973)。近膝支点 (480,776)，名为 APRON_KNEE 的布料位置投影到 (397,789)，前半段裙边最高采样点却在 (413,785)。布料向远膝铺开时发生横移。支点、布料参数和画面高点须分别检查，偏移本身不足以证明画错。
- 逐张比对网格，门襟只带动两片上衣垂布，悬垂只改变浅裙和内衬。此检查不涵盖线条或遮挡结果。

## 整图复核

frontaxis 仍显直立。hang 的读者指出浅色大面吞掉深裙层次，蝴蝶结尾端显得断开。bearing 的读者认为手臂、腰裙交界含糊，脸偏正、眼神和发束层次不足。合并稿另一位只看单图的读者看出微向左转，重心在中下偏右，仍不确定坐着还是半跪，仍把右臂读成腿。不能把不同读者之间的差异归因于门襟。

按检查包的裁片左上角核实。第一处 (800,416) 包含袖、上衣、领和多层头发。第二处 (416,896) 三稿都只有裙层；所谓腿是观感。第三处在 frontaxis 为 (608,896)，只有裙层；另两稿移到 (672,800)，16384 个采样里只有 8 个属于手臂。不同位置的第三处不能当同一局部的前后对照。

|稿件|门襟提前|加深悬垂|边缘 F1|色距|覆盖率|整图 PNG SHA256 前缀|
|---|---|---|---:|---:|---:|---|
|cufflip（沿用）|否|否|.282|46.4|.683|9a3f8b02ec33|
|frontaxis|是|否|.286|46.3|.683|03e6276964f0|
|hang|否|是|.278|48.0|.667|6eadc80f9a63|
|bearing|是|是|.282|47.8|.667|b9025ab0aa5a|

三稿各两次检查得到逐字节一致的整图。以上数字仅作故障告警。

两位独立读者按相反顺序看等尺寸腰膝对照，都看见略偏左的正面上衣、偏平滑的跨膝布面，都不能稳定排序。一个强调原稿坐靠，另一个强调斜转和滚边起伏。保留 cufflip 作对照，不采纳两项改动。

在 cufflip 中单独取消横向铺展，保留压缩和悬垂计算。高点移到 (500,777)，远端横坐标从 289 退到 383。铺展确实带走了隆起，但无法据此认定这是误读的原因。下一轮保留远端宽度，单独检查膝部承托和腰部放射褶。

## 从根目录重放

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-bearing
r=$(mktemp -d "$PWD/.tmp/bearing.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in cufflip frontaxis hang bearing; do
  x=$r/$v
  bash "$d/replay.sh" "$x" "$v"
  (
    export PYTHONPATH=$x/$p:$x
    if [[ $v == cufflip ]]; then .venv/bin/python -B "$w/spread.py"; fi
    for t in 24-gathers/roots 16-hand/visibility 16-turnback/proof 16-return/proof 24-lean/pose; do
      .venv/bin/python -B docs/evidence/2026-12-$t.py
    done
    .venv/bin/python -B "$w/measure.py" > "$x/grid.json"
  )
  for i in 1 2; do
    scripts/draw check "$x/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$x/check$i"
  done
  cmp "$x"/check{1,2}/draft-fullres.png
  sha256sum "$x/check1/draft-fullres.png"
  .venv/bin/python -B "$d/bundle.py" "$x/check1" "$x/$p/artwork.svg" --joined
  scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 0,360,1024,664 --zoom 1 -o "$x/body.png"
done
.venv/bin/python "$w/measure.py" "$r"/{cufflip,frontaxis,hang,bearing}/grid.json
```
