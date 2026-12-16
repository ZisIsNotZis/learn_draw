# 肩外的天空和膝前的浪

nape 的 224 宽对照图仍随附整幅原大稿和一个局部窗，不能视为纯缩图实验。两人都提到水平背景带，一人认为人物大致相符，一人认为偏直立。原画从画面左侧的高处向中央下弯，发束在低点接近薄荷色边界。右肩和帽檐外侧留出一片天空。深色水面在腰侧升起，斜向越过袖口下方。现有发束低点约 (455,442)，但背景在同处约 y=505，两条横带横跨整个画框。画框右侧大半个下方都被波面占据。

固定人物和全部笔画，用同一组风向支点组织发梢、薄荷色大面和膝侧水流。让天空从右边重新进入构图，低处的流线在膝前回折。若大面仍被读作水平条带，检查它们经过人物遮挡后的实际边界。若环境变得连贯而人物仍直立，停止用背景解释坐姿。结构稿暂时保留平涂。

第二组固定这些新轮廓。天空自上而下转暖，大面沿幅面降向薄绿。左侧发束在远离发根时接到粉色的反光，卷梢与长波使用同一画面坐标下的颜色场，使交接处不因路径长度而变色。比较两稿的几何、深度和墨线，检查上色是否改变背景横带和粗硬发环的读法。平涂稿调整了环境色，不能把它与旧稿之间的差异完全归因于形状。第二稿只改填色。

## 画面中的方向

从左向右量，画幅向下为正。帽檐长轴倾角 31°，发梢分叉至发束低点的连线倾角 20.9°，两侧袖山支点连线 −7.5°，两膝支点连线 2°。肩线中点相对腰带中点向右偏离竖直方向 13.4°。这些是构造方向，实际轮廓会被头发、衣领和衣料遮挡。它们说明肩部并未严格放平。不能仅凭构造角度认定读者会感到转身。

## 结构与色彩验证

nape 和 current 去掉三条背景曲线后的全部 path、rect 属性按顺序相同，含长发和墨线。对原大矢量稿做竖截线，使用非零绕数计算每层填色，按实际导出顺序读最上方材料，不含描边。x=125.5 至 455.5 的 331 条截线上，长发下沿紧邻的连续天空高度由 57–123 变为 0–25。并非所有位置都相接。x=455.5 处，长发下缘至浪顶的空隙由 59.85 变为 0。在这一列发束下方避开墨线后取 60 行，浏览器中与平涂天空同色的样本从 57 变为 0。将浪面单独下移 40 做反例，空隙重新出现，宽 35.99。x=1010 在帽檐下的 y=457–614 由薄荷色和横带变成了天空。

wash 只在天空、大面、发束和两个卷梢换了五处填色引用。天空和波面分别用纵向色场，发束和上下卷梢共用横向色场。两处发叉接口保持同一排三维顶点。取分叉前后六点、天空两点和波面两点，浏览器与渐变插值通道差最多 1。首次独立执行报告对文件是否可用的陈述矛盾。使用完整目录和命令重做，独立执行者复现了 331 条截线、天空样本和下移反例的结果。

## 读图的限制

每次都按报告提供原大稿、缩小的整幅对照和报告列出的局部图。旧稿使用 224 宽对照，传入零个区域时工具仍列出一窗。实际放大倍数 224/128，报告舍入为 1.8。双侧像素复核来自 (416,896) 起的 128 方窗。新稿均为 256 宽对照，另以 1024 宽复查输出稳定性。三个 128 方窗均像素核验，(416,896) 全深裙，(96,800) 浅布 8603、深裙 5804，(288,864) 深裙 16373、贴边 11。第一窗没有头颈。暖色被说成腿和靴子，不能采作解剖依据，原画下侧是裙布和飘带。

平涂稿的两位读者分别提到头发像带子、下身深色遮住了浅布。渐变稿的两位都认为裙面是一大片深色，长发仍显简化。一位认可大致姿态。没有证据证明新的环境使侧坐清楚。保留渐变稿作构图对照，不再以改背景解释坐姿。这些是诊断读图，未通过正式量表与本人验收。

## 重放

项目根目录下设置 CHROME_HEADLESS_SHELL 指向 Chromium。下列构建独立于参考图。评审时使用中性目录名且只提供报告列出的图片。

```bash
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
n=docs/evidence/2026-12-16-current
r=$(mktemp -d)
for v in nape current wash; do
    out=$r/$v
    bash "$d/replay.sh" "$out" "$v"
    art=$out/$p/artwork.svg
    if [ "$v" = nape ]; then
        scripts/draw check "$art" --ref image.jpg --pane 224 --regions 0 --outdir "$out/check"
        continue
    fi
    for size in 256 1024; do
        scripts/draw check "$art" --ref image.jpg --pane "$size" --outdir "$out/check$size"
        sha256sum "$art" "$out/check$size/draft-fullres.png"
    done
    .venv/bin/python -B "$d/bundle.py" "$out/check256" "$art" --joined
done
.venv/bin/python -B "$n/profile.py" "$r"/{nape,current,wash}/$p/artwork.svg
.venv/bin/python -B "$n/gap.py" "$r"/{nape,current}/$p/artwork.svg "$r"/{nape/check,current/check256}/draft-fullres.png
PYTHONPATH=$out/$p:$out .venv/bin/python -B "$n/axes.py"
PYTHONPATH=$out/$p:$out .venv/bin/python -B "$n/light.py" "$out/check256/draft-fullres.png"
.venv/bin/python -B scripts/tests/test_scene.py
scripts/draw check .scratch/00-tooling/baseline/best.png --ref image.jpg --outdir "$r/base"
```

|稿件|edge F1|色距|覆盖|SVG SHA256|两次原大 PNG SHA256|
|---|---:|---:|---:|---|---|
|nape|0.246|60.1|0.550|见[上轮](../2026-12-16-ink/README.md)|沿用上轮原稿|
|current|0.249|57.0|0.620|7d6e17a38f20cc9b7e4ab84a9a2293945c4b3d6e7344f73f72fd3a8686f5d8f8|d13614c4f977f3033344df12031fa30c6d47d83610b1e4111509936f6ddd3ffa|
|wash|0.248|55.7|0.616|28ab5f84983054edbb1050c6c83b29297fa1645424f5d37272fe31333716e19d|549a90626552e2eec47df50a16798500104ffe6225ce2f0bfaf5e193268e3c7a|

两版的 11 项隔离测试分别用时 117.916 秒和 117.432 秒，全部通过。通用测试 84/84，缺少 open_clip 和 torch 的两个可选告警未运行。原最佳复验无变化。
