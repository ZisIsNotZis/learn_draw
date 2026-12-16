# 两翼怎样从结心展开？

原画两翼上缘贴着领口，一对短褶从结心向两边散开，左右都是玫红色。此前的门襟实验已排除胸腹之间中线缺失。现在检查缎带的折回、褶线与染色是否分别影响读法。

1. facing 沿用门襟修正版。若翼根没有穿入结心，去掉包结后不应多露出翼面。
2. cup 让两翼外折处抬起，布边外展、折处中段内凹。去程比回程更早上升，试图露出里面的布边。沿带长用光滑函数衰减到翼根，保持一根布带、原有接点和深度次序。抬高、展开和内凹同时改变，不能逐项归因。
3. gather 沿回程布面的两条内侧经线画短褶，上褶先收笔。四条线均走到喉部，线尾是否被遮住由结心决定。
4. rose 保留褶线。对照版的独立局部读者指出右翼像深色块。两翼朝外的恰好是缎带不同的面。试让背面也染上玫红，保留少许明度差。深红仍作缝线。

## 拆开结心看翼根

按构造区间给三角面临时分组，分别在完整场景、去掉 wrap 到 knot 之间包结的场景中重新求可见面积。单位为画面单位的平方。去程从翼根到外折，回程从外折回到喉部。

|翼段|主要露出|原版|展开后|去掉包结后新增，原版 → 展开后|
|---|---|---:|---:|---:|
|左去程|背面|403.9|1020.4|6.2 → 4.1|
|左回程|正面|2426.3|3835.9|420.5 → 432.6|
|右去程|正面|217.7|204.5|194.7 → 136.9|
|右回程|背面|3615.5|4754.6|520.1 → 529.1|

原版两翼都已有一部分藏在结心下。展开后左翼内层露出更多，右翼内层反而略少。不能把轮廓变大解释成两侧翻折都更明确。尾带与包结顶点完全相同。翼面改变会改变重叠处可见的带尾面积。领片分别缩放到 85% 和 115% 并平移，缎带跟随变换。截面单调性、领口接点和相交处前后次序通过检查。

## 复现

在工作树根目录运行。构建和面积核验不需要原图，随后在隔离目录外对照。

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
n=docs/evidence/2026-12-16-loop
d=docs/evidence/2026-12-16-return
r=$(mktemp -d "$PWD/.tmp/loop.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in facing cup gather rose; do
    out=$r/$v
    bash "$d/replay.sh" "$out" "$v"
    PYTHONPATH="$out/$p:$out" .venv/bin/python -B "$n/area.py" > "$out/area"
    PYTHONPATH="$out/$p:$out" .venv/bin/python -B "$n/../2026-12-16-placket/contact.py" > "$out/contact"
    for i in 1 2; do
        scripts/draw check "$out/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$out/check$i"
    done
    sha256sum "$out"/check*/draft-fullres.png
    .venv/bin/python -B "$d/bundle.py" "$out/check1" "$out/$p/artwork.svg" --joined
    scripts/draw compare image.jpg "$out/check1/draft-fullres.png" --region 580,420,224,224 --zoom 3 -o "$out/pair.png"
done
cmp "$r/cup/area" "$r/gather/area"
cmp "$r/gather/area" "$r/rose/area"
.venv/bin/python -B "$n/controls.py" "$r"/{facing,cup,gather,rose}
```

## 读图和限制

每版三倍局部取自 (580,420,224,224)，请不同读者描述粉色形状及其遮挡。这个窗只含结带和靠近结心的带尾，长尾末端在窗外。涉及末端形状的意见不能用这张局部图核实。三版新稿另分别按 report.txt 进行整图无提示盲读。自动给出的三个方窗均在裙层，不覆盖结带。

- facing 能认出两翼、结心和两条尾带。右翼像深色块，左翼与结心和尾带混在一起。
- cup 仍能认出各部，但深红右翼抢眼，褶线不足，狭长结心下方的尾带起点难辨。整图读者也认为结带僵硬，手部和裙子不够清晰。
- gather 读者认出结心压在两翼上，褶线显得长直，翼面仍然像折板。线条各有 25、25、25、28 个连续可见采样点，靠喉部各有 12、11、6、14 点被缎带挡住。线重和长度没有各自独立对照。
- rose 读者仍能区分两翼、结心和尾带，未再提深红色块，但认为两翼对称僵硬，带根和结心像硬块。每版局部只有一位独立读者，未提及不能证明问题消失。

cup 到 gather 保留全部 189 条路径的属性，另增四条褶线。gather 到 rose 只变更背面路径的填色及色名后缀。四张局部对照的两侧都逐像素核实来源。三版均通过 11 项隔离测试，每版两次浏览器整图摘要相同。下表指标仅作破坏告警。

|版本|测试秒数|edge F1|色距|覆盖|全图 SHA256|
|---|---:|---:|---:|---:|---|
|cup|146.689|0.264|48.5|0.680|1402900e3ccd0001b47b9a9b7091ca7d42fbe19d8efd0e938ed96ede51a3a1f4|
|gather|140.761|0.264|48.5|0.680|fa110421a279412aaaa57e51eb0c9a6bebb24aa7acd4a66b45eb2cc0e65f7444|
|rose|124.820|0.264|48.4|0.680|7d9f3df212edb5d1a957bc5e7e29b4d275618d143b855b8f4f8adbab82219be0|

三版整图读者都认为头和上身显大，坐姿与裙面的联系弱。gather 的读者还提到带尾过直，rose 的读者认为结带偏大。此前 facing 的整图读者反而认为结带偏小。各版不同读者，不能据此确定理想大小。保留 facing 和 rose 对照，暂不继续放大或加线。下一轮用同一组语义界标核实头、肩、腰与膝面的跨度和负空间，再判断缩放和坐姿投影这两种解释。三版均未通过整图验收，未作六轴评分。
