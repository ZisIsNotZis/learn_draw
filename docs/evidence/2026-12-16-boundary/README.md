# 帽檐内的细线来自哪里？

mirror 的盲评提到三角网格。纯色帽檐底面内部有 437 个样本偏离填色，异常单位方格的矢量覆盖面积之和却接近 1。可能是浏览器处理细分面时留下痕迹，也可能有几何裂缝。

先固定导出精度、深度裁切、着色、墨线、部件顺序和所有坐标。仅在同一个非零绕数填色路径中，抵消端点完全相同、方向相反的线段。保留孔洞、分离的岛和未配对的边。若有向边的净重数不变而内部异常消失，说明这部分异常与浏览器怎样处理共边有关。用原有三角片定义同一批采样点，避免把凹多边形错当成凸片。仅用于诊断，不能证明整图好看。

## 先保留精确端点，再处理长短边相接

control.py 只作上述抵消。63 个填色路径逐一比较，每条有向边减去反向边后的净重数完全相同。文件从 2549073 缩至 625897 字节，细线仍在。帽檐剩下的环中有近乎共线的三角形。深度裁切会在共享边的一侧留下额外顶点，另一侧的长边找不到配对。

outline 在写出四位小数前，用可见碎片的已有顶点细分余边，再作同样的抵消。空间格子只用于查找候选点。中间路径有 12 位有效数字，四位整数时末位间隔为 1e-8，故允许落在直线两侧 2e-8 以内的内部点。没有加描边、扩张填色或改动深度测试。

|1024 方图内部异色样本|原稿 mirror|仅抵消 control|先拆边 outline|
|---|---:|---:|---:|
|帽檐底面，共 54626|437|439|0|
|深裙，共 108092|165|159|0|

原稿三角片决定采样位置。结果支持长短边在浏览器填色时留下痕迹，无法单独分离序列化精度和抗锯齿的作用。outline 的部件顺序、属性、墨线均未变。逐路径有向面积差的绝对值之和为 0.05084 平方单位，最大一项为刘海 0.00855。面积不能证明边界逐点重合。小于容差的真实裂隙有被并掉的风险。合成用例覆盖孔洞、同向重复、相切岛、宽 0.0001 的缝和长短边相接。只在此研究分支采用，未改通用引擎。

## 重放

从项目根目录执行，设置 CHROME_HEADLESS_SHELL 指向 Chromium。下面的窗口归属均以原稿几何为参照。不要对拼合出的凹环调用凸片面积程序。

```bash
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
n=docs/evidence/2026-12-16-boundary
r=$(mktemp -d)
for v in mirror outline; do bash "$d/replay.sh" "$r/$v" "$v"; done
art=$r/mirror/$p/artwork.svg
mkdir -p "$r/control/$p"
.venv/bin/python -B "$n/control.py" "$art" "$r/control/$p/artwork.svg"
.venv/bin/python -B "$n/proof.py" "$r"/{mirror,control,outline}/$p/artwork.svg
for v in mirror control outline; do
    scripts/draw check "$r/$v/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$r/$v/check"
    .venv/bin/python -B "$d/bundle.py" "$r/$v/check" "$art"
    .venv/bin/python -B "$n/../2026-12-16-turnback/interior.py" "$art" "$r/$v/check/draft-fullres.png"
    sha256sum "$r/$v/$p/artwork.svg" "$r/$v/check/draft-fullres.png"
done
.venv/bin/python -B scripts/tests/test_scene.py
scripts/draw check .scratch/00-tooling/baseline/best.png --ref image.jpg --outdir "$r/base"
```

两版新增输出的告警均为 edge F1 0.237、色距 59.5、覆盖 0.555。保留最佳记录，复测各项变化为零。outline 独立构建的 11 项测试用时 134.379 秒，全部通过，两次浏览器全图哈希一致。通用测试 84/84，缺少 open_clip 与 torch 的两项可选告警未运行。

|SHA256|SVG|浏览器全图|
|---|---|---|
|control|6bdceb5167c3fbc94a0149cc986cc990484365dfd1cd9c35a1d15351f86fbcb9|cbbef1c7329f65ef297e084e0741ce37b3acb93c0180ac3473abfa0c2dd997bb|
|outline|8ea665fb0000237bd6abacde29e54c204d421ebd694209ed0ac82afdbfc007a9|67b6b8fcf54f3967453694cbacd14ccc81d56caddbfac752c3570b9a0ec45c03|

## 整图判断

control 的一位读者仍觉得上身直立、裙面平。outline 两位独立读者都认为人物偏大、坐姿不清、发束和裙褶简化。两版三个放大窗逐一核对了双侧像素。128 方窗左上角分别为 (416,896)、(96,800)、(288,864)。按原稿几何，第一窗全是深裙，第二窗有约 8603 平方单位的浅褶，第三窗约 16373 平方单位都是深裙。这些窗口不能验证头身比例，也不能据此推断手脚缺失。下一轮先核对全身支点，区分真实缩放与遮挡造成的观感差异。两版均不晋级。
