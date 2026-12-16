# 让贴边翻回

hitch 的贴边正面和浅布并排，虽然滚边能向左折返，投影仍没有重叠。原画近膝和髋旁的冷色内面从深色包边下露出。把贴边视为一条连续的布带，从接缝向下垂，在下沿折向观者，游离边向上回到外片前。两端张开较宽，中间收窄。保留原来的外片和深裙。用三角形方向区分面料正反，包边随游离边走。

对照只改变折回的深度方向。若投影相同，向前时应该看到背面，向后时贴边应自行遮住背面。检查共边、正反方向、布带内部及跨部件穿插、九组支点扰动和裁切后的墨线。单独判断整图能否看清这层布和坐姿。

## 结构与反证

外片下沿与贴边首排保留 65 个同深度顶点。贴边前八个区间仍朝前，之后的布翻回，三角形朝后，滚边由游离边生成。新路线的 proof.py 保留旧测试的三个支点、其余面朝向和墨线附着检查，专门检验翻回部分的反向、两半的外周和相互穿插。两版各通过九组支点变化。独立核验者复跑 mirror 的对照，在内存中压低第 12 排深度后，正反面相交断言如期失败。该负例只验证横穿检测，不证明任意变形均安全。

下表为单独取贴边后按几何裁切所得的背面面积。方向对照固定所有投影点，只改变折痕后深度增量的正负。不是手绘遮罩，也没有为对照重画整图。

|版本|向前|向后|向后且输入面逆序|向后且深度单位扩大千倍|
|---|---:|---:|---:|---:|
|turnback 独立取样|10965.55|0.2904|9.54|0.2904|
|mirror 两半共用取样位置|10965.15|小于 0.00001|9.25|小于 0.00001|

首版同一条弧线由不同弦段近似，后翻时边缘仍漏出细片。mirror 的正反两半共用投影节点，消除了正常输入顺序下的残留。折痕深度相等处仍有顺序敏感性。mirror 向前时背面原面积 10974.81，逆序可见 10974.81，扩大深度单位后可见 10974.80。这与渲染器用固定深度容差处理近等深面相符。**未更改容差，不能宣称顺序无关。** 两个版本都是向前时 362 个墨线采样全留，向后时全隐。整图导出的游离边与这 362 点一致。

## 读图及异常

turnback 一人认为发束、领结和裙摆像简化图示，身体直立。mirror 两人仍觉得头和躯干偏正面，裙摆缺少层次。左右眼被认为接近等大，与实际眼白横向范围不同，不能直接按该描述改尺寸。两版三个 128 方窗均复核过。窗 (416,896) 全为深裙，(96,800) 主要是深裙和浅布，(288,864) 只含约 11 平方单位贴边，读者很难从这些窗单独判断翻面。两版都不晋级。

一人指出帽子和布上有类似三角网格的接缝。interior.py 只检查导出的指定纯色部件。避开有意画出的描边和边界，在 mirror 中，帽檐底面 54626 个内部样本里有 437 个偏离指定色，最大通道差 22。深裙 108092 个里有 165 个，最大差 31。逐个对异常像素的单位方格积分，帽檐底面对应多边形覆盖面积之和为 0.99994–1.00008，深裙为 0.99993–1.00008。这是面积之和，不排除重叠与空隙相互抵消。下一步固定可见几何，比较同色碎片与消除内部共边后的输出，判别浏览器抗锯齿和几何裂缝。不能用扩边、描网格边或隐藏缺陷来追求颜色一致。

## 运行记录

两版各通过 11 项继承测试，重复渲染的全幅 PNG 各自 SHA256 一致。通用冒烟 84/84，通过基准自比，全部差值 +0.000。两项可选 CLIP 告警缺 open_clip 与 torch，未运行。

|版本|edge F1|色距|覆盖|SVG SHA256|PNG SHA256|
|---|---:|---:|---:|---|---|
|turnback|.237|59.5|.555|c4c5279766877dad9734ffd17efefed2621ffab4cf4e3586b5f069c4105733e7|ddf29fbc16a8ce254da0892fa62e05be39ecfdfc98aded874325aa929336e053|
|mirror|.237|59.5|.555|2cea910e5dfae2a00b68449866b1b96f710295945143d8f866df26be4f17eb0f|5f782295958558221e1136dba2fa1f4d0c9059edfb31ab3a9e04d9b04dceb419|

```bash
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
n=docs/evidence/2026-12-16-turnback
for v in turnback mirror; do
    out=.tmp/roll-$v
    bash "$d/replay.sh" "$out" "$v"
    PYTHONPATH=$out/$p:$out .venv/bin/python -B "$n/control.py"
    PYTHONPATH=$out/$p:$out .venv/bin/python -B "$n/export.py" "$out/$p/artwork.svg"
    for run in 1 2; do
        scripts/draw check "$out/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$PWD/$out/check$run"
        sha256sum "$out/check$run/draft-fullres.png"
    done
    .venv/bin/python -B "$d/bundle.py" "$out/check1" "$out/$p/artwork.svg"
    .venv/bin/python -B "$n/interior.py" "$out/$p/artwork.svg" "$out/check1/draft-fullres.png"
done
.venv/bin/python -B scripts/tests/test_scene.py
scripts/draw check .scratch/00-tooling/baseline/best.png --ref image.jpg --outdir "$PWD/.tmp/roll-base"
```
