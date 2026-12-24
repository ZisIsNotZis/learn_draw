# 前臂与腰侧之间，蓝绿色从哪里来？

[肩线研究](../2026-12-24-lean/README.md)在右侧空隙检查了 20 个位置，发现没有人物表面。那次检查只查三角面。[背景研究](../2026-12-16-field/README.md)已经铺过一道从膝下升起的蓝绿色波峰 A-field-bank。没有人物表面也可能有蓝绿色。

## 先看原画

单看全幅的读者倾向背景。另一名读者只看局部，辨认出一块有圆角的蓝绿色面，不能确定它是衣物还是背景物体。近看原图，在 x=790、800、810、820 的竖线上，外缘深线分别经过 y≈648、647、646、646，短内线经过 y≈667、666、664、661。外侧深线在 y=670 至 700 从 x≈839 延至 843。两条线间距渐收，外侧线止于前臂边缘。腰的另一侧也有较窄的同色面，顶端被垂带挡住。可以确认形状有边界，无法凭此确定服饰功能。这些位置仅用于核对观察。

## 分离背景与衣料

以 swing 作背景对照。假设腰后有成对的束布，sash 用一张曲面从腰带中点向两侧展开，近侧较宽，外缘上下回收。中央随腰带投影移动，在更深处收紧，两侧共用这条接缝。未建腰带背面或实体绑结，不能声称已证明三维系扣。hollow 再把上缘下方的一行压进布面，让内褶由中央张开，在外端消失。笔迹沿这行网格走，深度决定露出几段。

三种转身角与三种髋部横移交叉，共九组。两稿均检查了原始网格三角面朝向、中央投影和遮挡、两翼可见性。凡包围盒与新布投影重叠的其他三角面，其最低深度仍比新布最高点靠前至少 0.025。这里不含相机平面的背景与透色。背景对照的 206 条 SVG 路径原样保留，sash 新增一块填色和四段轮廓。hollow 的填色路径随内部网格变化，两段内褶露出，外轮廓笔迹不变。

|腰侧探针|swing|sash、hollow|
|---|---|---|
|y=650 的四点|其他底色|其他底色|
|y=675、700、725、750 的十六点|背景波峰|新布面|

探针横坐标为 780、800、820、840。y=700 每隔 16 单位抽查，露出的波峰点从 6 变成 0。y=800、900、1000 的波峰抽样数仍为 9、7、7。整道波峰还承担画面其他区域的底色，不能把它整条删掉。以 (800,700) 为例，原图 RGB 是 (77,166,179)，旧稿的背景是 (76,166,174)，新布用原图取色。颜色接近无法验证归属。

## 读者判断

一位读者在 swing 与 sash 间偏好旧稿，另一位在 hollow 与 swing 间偏好有褶稿。两人都无法确认物件身份，且看的组合不同，不能据此推断内褶有效。留存两版作为构造假设，后续人物研究回到 swing，避免让未确认的部件成为前提。

两次整图无提示盲读仍指出眼睛简化、发束厚重、手臂和裙面僵硬。三个自动局部窗分别覆盖右袖与发束及帽檐、深裙与衬裙、深裙与前片，均不含本次研究的腰侧小面。另取相同的腰部对照窗，核验左右两格与对应原图区域逐点相同。两版各做两次整图检查，全尺寸 PNG 各自一致。sash 与 hollow 各通过 11 项测试，分别耗时 234.751 和 244.678 秒。未更新基线。

|版本|边缘 F1|色距|覆盖|全尺寸 PNG SHA-256|
|---|---:|---:|---:|---|
|sash|0.262|48.1|0.672|118aa349e0f384b2fe9461847eb2206f28ccfaebe6978fdaf7d67090450e3e1d|
|hollow|0.263|48.1|0.672|5f8c042226c64b8e5a9f3918a32c9edc9c3f3693168ef64aceda1ce278b5bb5e|

## 复现

工作树根目录下执行。构建目录与参考图隔离。

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-sash
r=$(mktemp -d "$PWD/.tmp/sash.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in swing sash hollow; do
    x=$r/$v
    bash "$d/replay.sh" "$x" "$v"
    (export PYTHONPATH="$x/$p:$x"
     .venv/bin/python -B "$w/bank.py"
     if [[ $v != swing ]]; then .venv/bin/python -B "$w/proof.py"; fi)
    for i in 1 2; do
        scripts/draw check "$x/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$x/check$i"
    done
    cmp "$x"/check{1,2}/draft-fullres.png
    sha256sum "$x/check1/draft-fullres.png"
    .venv/bin/python -B "$d/bundle.py" "$x/check1" "$x/$p/artwork.svg" --joined
    scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 500,540,460,360 --zoom 2 -o "$x/waist.png"
done
.venv/bin/python -B "$w/compare.py" "$r"/{swing,sash,hollow}/"$p/artwork.svg"
```
