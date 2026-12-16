# 膝上的布为什么像一条斜坡？

先用 axis/landmarks.py 重新测量 outline。对照 1024 方幅原画，只把可见的布边和五官当依据。估读误差约 5–10，透过前景光处更不确定。

|可见量|原画约值|outline|
|---|---:|---:|
|下巴至腰带最低处|350|340|
|两眼可见范围中心横距|100|91|
|腰带宽|150|148|
|远、近袖山上缘高度|435、425|455、419|
|近袖口宽、高|88、72|78、63|

这些量不支持统一缩小。远膝和近膝是衣下假设。原画外缘在左侧约 (165,765) 隆起，过了画面中部才向腰部抬起。约 x=480 时浅布上缘仍在 y=775 左右。当前从腰带到远膝的直母线在同处已高到约 y=720。若这条长斜坡使人看不到座面，固定腰和双膝，先让布从腰部落下，在膝上平铺，应能让读者更容易认出坐姿。要确认支点、朝向、贴边、手臂和可见轮廓，不能只检查布料方程。

## 两种落布方式

rejected.patch 沿不同纵线分别加快下落。朝向检查发现深裙有 38 个反向面，浅前片有 237 个。相邻纵线下落速度不同，投影顺序倒置，未出图。第二种方法让所有衣片依同一个双膝投影变形。膝线以上只保留原有高度的 22%，近膝到腰带的区间平滑过渡到原高度，膝线以下不动。直线过渡在近膝产生折角，深裙一面、浅布两面翻转，故采用两端斜率为零的三次过渡。该方法保留布面顶点的深度，未模拟布料受力。

|横坐标|225|320|400|480|540|580|
|---|---:|---:|---:|---:|---:|---:|
|原控制稿 outline 上缘 y|760.6|742.5|727.2|711.9|700.4|692.8|
|落布稿 drape 上缘 y|765.6|764.2|763.1|761.5|732.6|700.6|

从导出 SVG 读取，六处都是远侧浅布。最左四处的落差从 48.7 减到 4.1。九组支点变化下，腰带、膝髋位置、朝向和翻面检查通过。默认构图未检出裙层与其他部件横穿。远臂可见面积从 1681 增至 1780，末端仍被布面遮挡。近臂和掌面可见面积分别保持 8363 和 660。浅前片面积从 31889 减到 30182，远侧浅布从 48285 减到 39559。深裙只从 122862 变为 122659。可见落布也缩窄了浅层，不能把读者的反应只归给斜率。

三组 128 方窗左右两侧像素均复核。按带孔路径的有向面积计算，(416,896) 全深裙，(96,800) 深裙 5804、浅布 8603，(288,864) 深裙 16373、贴边 11，与控制稿相同。三窗均在新上缘下方。整图告警 edge F1 0.242、色距 59.9、覆盖 0.550。原最佳复检无变化。通用测试 84/84，缺少 open_clip 和 torch 的可选告警未运行。

## 重放

从根目录运行，CHROME_HEADLESS_SHELL 指向 Chromium。复现第一种失效时，另复制一份 outline 构建目录，在副本中应用 rejected.patch 后运行 turnback/proof.py，预期朝向断言失败。

```bash
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
n=docs/evidence/2026-12-16-drape
r=$(mktemp -d)
for v in outline drape; do bash "$d/replay.sh" "$r/$v" "$v"; done
out=$r/drape
art=$out/$p/artwork.svg
.venv/bin/python -B "$n/../2026-12-16-axis/landmarks.py" "$r/outline/$p/artwork.svg"
PYTHONPATH=$out/$p:$out .venv/bin/python -B "$n/support.py"
.venv/bin/python -B "$n/profile.py" "$r/outline/$p/artwork.svg" "$art"
for run in 1 2; do
    scripts/draw check "$art" --ref image.jpg --pane 1024 --outdir "$out/check$run"
    sha256sum "$art" "$out/check$run/draft-fullres.png"
done
.venv/bin/python -B "$d/bundle.py" "$out/check1" "$art" --joined
.venv/bin/python -B scripts/tests/test_scene.py
scripts/draw check .scratch/00-tooling/baseline/best.png --ref image.jpg --outdir "$r/base"
```

SVG SHA256 为 `1eed35304ab9750f6ed502f91ac14cbabbc0559774f431cfc59eb1594942aafc`。两次浏览器全图均为 `ab56a02759754e0a126716b465caf1395f4ead9efd3da0b53bfdc2370389f68b`。

## 读图与取舍

隔离重建 11 项测试用时 128.885 秒，全部通过。两位新读者都觉得人物偏正面、直立，深裙像一个大块，脸和发束过分简化。一人指出第三窗有一条不明斜线。核对 SVG，牵拉线只从 (288,866) 掠至 (296,864)，近膝褶谷线则从 (398,864) 贯穿到 (288,990)。后者更可能是所指的线。原图下部的暖色也被读作皮肤，不能据此增画腿。保留横铺稿作结构对照，不晋级。下次固定填色和几何，检验褶线本身能否说明布从哪里折下。
