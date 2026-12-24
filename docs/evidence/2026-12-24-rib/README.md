# 胸廓把衣服撑起来，转身就能读出来吗？

[衣摆实验](../2026-12-24-blousing/README.md)留下了一个矛盾。侧缝向左倾，肩线和腰线也有夹角，读者却说衣身像一块平板。领口为了让开袖山向内凹，这个凹度一路插值到腰带。先把衣身中段撑起来，固定肩、腰和左右侧缝，看看单靠衣身内的投影和遮挡能传递多少转身信息。

## 空间检查

沿身长与布宽各取一个两端归零的正弦包络，相乘后平方。用转角的正弦将胸前向远侧投影，用余弦给它向前的深度。两方向各有尺度，沿用画面单位和场景深度约定，未标定为人体尺寸。门襟、压褶和外翻布都从这张曲面取点。没有指定哪些笔画必须露出。

|衣身|31° 中段中央相对两侧弦深度|门襟可见段起点 → 终点，左上原点|转身时的穿插|
|---|---:|---|---|
|turnedge 对照|−0.01600|(670.23,582.54) → (652.02,682.03)|未检出|
|rib 宽拱|+0.01229|(659.19,590.25) → (651.89,680.52)|35°、36° 穿过远袖|
|sternum 窄拱|+0.01229|(662.38,588.68) → (652.04,680.52)|未检出|

逐度构建 26° 至 36° 的衣身，检查与其余场景三角面的横穿、朝向和门襟可见段。三个版本的四边逐点对齐。宽拱在默认姿态通过，但 35° 和 36° 分别与远袖相穿 7、9 对三角面。窄拱让宽向包络再乘一次正弦平方，在保持中央撑量的同时给袖山留出空间。重测通过。未检出只适用于所测姿态，不承诺区间内任意角度或所有相切情形。外翻布另经接缝、腰带遮挡和临界角检查。

## 哪些变化传到了画面？

两版各自与对照比较，206 条 SVG 路径中仅 14 条变化，集中在衣身、外翻布及露出的腰带。肩、袖、手、裙面与构图没改。窄拱的门襟仍是一段，192 个采样点中，颈部遮住 24 个，衣领 7 个，结带 89 个，腰带 11 个，可见 61 个。可见段两端的横向差由 18.21 减至 10.34，门襟反而更接近竖直。采样点数不等于长度。

|版本|边缘 F1|色距|覆盖|两次相同的全尺寸 PNG SHA-256|
|---|---:|---:|---:|---|
|rib|0.290|46.7|0.680|11dcfa561e0d7c1d5373190db06a59c5228ac81fef391a2b507bb90b8001f026|
|sternum|0.290|46.7|0.680|b511b5a3eff51a03184f2e506fd0dc5f18804000dcaf85de053e082c1268a09b|

两稿在无参考图的隔离目录中各通过 11 项测试，用时 236.802、206.832 秒。测试未覆盖宽拱穿袖的角度，须同时运行转身检查。整图警报值相同也看不出这项缺陷。

## 读者看见了什么？

两次无提示整图盲读仍指出人物姿态、眼睛与发束、过大的块状结带和衣裙层次有差距。窄拱读者认为上身正对观者，手臂像垂下。三个自动方窗的原图与试稿坐标复核后，覆盖深裙与衬裙、袖口与发束和手臂、深裙与前片，没有覆盖门襟和手，不能用来定位这两处问题。

另请两位新读者比较 turnedge 和 sternum 身体对照，展示顺序互换。两人均看出参考人物斜扭，两个试稿的上身都显得正直。一人稍偏好旧稿，一人无法区分。肩和侧缝的路径相同，关于轮廓变化的主观印象不能当作几何变化。保留 sternum 作为检查过的胸廓构造，不认定姿态改善，不更新基线。下一步固定膝面与骨盆，研究肩线相对腰线的偏移如何经两侧轮廓和手臂传递到动作。

## 复现

从工作树根目录执行。每一版由同一份历史源码在无参考图的独立目录中生成。rib 为已知穿插的反例，专门检查能否再次检出。

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-rib
r=$(mktemp -d "$PWD/.tmp/rib.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in turnedge rib sternum; do
    x=$r/$v
    bash "$d/replay.sh" "$x" "$v"
    args=()
    if [[ $v != turnedge ]]; then args+=("$r/turnedge.series"); fi
    if [[ $v == rib ]]; then args+=(--negative); fi
    (export PYTHONPATH="$x/$p:$x"
     .venv/bin/python -B "$w/section.py" "${args[@]}" > "$x.series"
     .venv/bin/python -B docs/evidence/2026-12-24-blousing/proof.py --continuous
     .venv/bin/python -B docs/evidence/2026-12-16-placket/contact.py)
    for i in 1 2; do
        scripts/draw check "$x/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$x/check$i"
    done
    cmp "$x"/check{1,2}/draft-fullres.png
    sha256sum "$x/check1/draft-fullres.png"
    .venv/bin/python -B "$d/bundle.py" "$x/check1" "$x/$p/artwork.svg" --joined
    scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 0,360,1024,664 --zoom 1 -o "$x/body.png"
done
.venv/bin/python -B "$w/paths.py" "$r"/{turnedge,rib,sternum}/"$p/artwork.svg"
```
