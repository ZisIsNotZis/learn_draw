# 眼角转动时，虹膜还贴着睫毛吗？

从[双眼投影研究](../2026-12-24-brow/README.md)的 pairroll 出发。保留头部姿势、瞳孔、高光和远眼，分别检查近眼开口、虹膜和额发。近眼在画面右侧。

## 先看参考

原图取 (690,220) 起的 100 × 78 区域，放大四倍。宽额发压到近侧上睫毛，旁边另有一束细发越过黑色睫毛，伸入蓝色虹膜。用 draw measure 在 (724,249) 处取样为 #416dae，单个蓝点不足以分辨发丝与虹膜。放大后才看清这条细线从额头延伸下来。以往把“刘海不碰睫毛”作为局部检查，在这张参考里会排除本来就存在的层次。保留它作为排除干扰的对照条件。

band.py 在参考局部取竖截线，分别以三个通道均低于 45、55、65 识别连续深色段。取至少四个采样点的第一段。近眼在 x=707、731、767 三处的上沿约为 y=251、246、251–252。远眼从 x=622 到 646 的上沿由 245 降到 255。深色段可能混入发丝或虹膜边，尤其眼角处，只用于辨识走势。

## 固定眼角与转动眼角

上睑的下降由两项控制。沿眼弧从鼻侧到外侧，第一项在中点最大、两端为零。第二项随横坐标换号，让内外侧向相反方向转动。前三个新稿只改这两项的权重。第四稿 lidarc 把近眼开口的起止角沿眼球一起转 14.4°，让外眼角靠近眼球横轴，睫梢随之下折。

|稿|中段、倾斜权重|近眼上睫毛最高点|开口面积|瞳孔中线上方交叠|
|---|---|---|---:|---:|
|pairroll|0.45、0.19|752.5，251.7|2126|1.86|
|lidrise|0.30、0.19|746.9，249.8|2247|−1.62|
|lidtilt|0.45、0.36|752.6，253.4|2119|1.11|
|lidcrest|0.30、0.36|733.6，250.9|2236|−2.35|
|lidarc|0.30、0.36|727.5，250.9|2194|−3.61|

默认姿势下以轮廓采样点最靠上的位置记最高点。开口按去掉眼内色块后能看见的眼白支撑面积计，单位为平方画面单位。交叠为瞳孔水平包围盒中线处，睫毛与虹膜两个纵向区间的有符号交长，负数表示两者分开。它测的是表面几何，墨线可能盖住细缝。

lidarc 的内外端从 (702.0,276.5)、(757.2,265.0) 变为 (705.1,269.9)、(757.6,271.6)。高点也移向中间。两位局部读者反向查看五张三倍对照，一人觉得 lidarc 的上眼线更有分量，两人仍认为近眼偏圆、神情偏惊讶。实测睫毛面积从 490 降到 476，不能把重量感直接等同于面积。

## 虹膜与上睑的相对运动

仅判断两面是否相交，漏掉了交叠发生在眼睛哪一侧。改沿瞳孔横向跨度取 17 条竖截线，并在随头部旋转的坐标中重做一次。九组姿势由 29°、32°、35° 横转和 −2°、1°、4° 侧倾组合。

|稿|变化|画面竖直中线，默认姿势|随头部转动的中线，默认姿势|
|---|---|---:|---:|
|lidarc|转动眼角|−3.61|−4.16|
|irisbank|虹膜上半向瞳孔一侧偏转|−0.58|−1.03|
|irisvault|偏转并抬高上缘|1.66|1.10|
|lidrest|保留新虹膜，把眼睑中段降回原来的深度|4.33|3.70|

虹膜变形按上半部高度的平方渐增，赤道与下半不动。irisbank 仍在瞳孔中线上方分开，只做几何测试。irisvault 在侧倾 4° 时画面竖直中线会显示细缝，沿眼眶法线却仍有交叠。lidrest 两种测法都在九个姿势下保持中线交叠，但靠鼻侧仍有分开的截线。不能把结果扩大到整段上缘。默认姿势下开口面积缩至 2077，瞳孔和反光仍全部可见。

## 刘海是否应当避开睫毛

从 lidrest 出发。lashfan 让一束宽发从原刘海下面垂到近眼鼻侧。lashpair 在它旁边加一束细发，朝虹膜外缘弯。两束都随眼眶转动，发梢收尖，描线随宽度减轻。根部藏进原刘海的投影，深度位于原刘海与睫毛之间。没有指定发丝在眼睑上的可见区间。

九组姿势下，新发束未见翻面、自交或穿插。按可见填色面积，单束挡住 12.12–13.44 的近侧睫毛，双束挡住 35.65–38.02。两稿均保留完整的瞳孔和反光。双束遮住的上虹膜只有 0–0.06，不能声称已画出参考中发尖深入虹膜的效果。

## 填色藏好了，发根为什么还有线？

lashfan 的整图变化从 y=178 开始，超出了预期的眼部范围。沿着变化找回源路径，发束轮廓的起点就在发根。根段的两个端点都在原刘海里面，根段没有穿出边界，发根填色也在后面。问题在于线条用 0.004 的深度容差防止自身遮挡。前后只差 0.002 或恰好差 0.004 的表面，填色和笔画的遮挡判断可能不同。临界值还受浮点误差影响。

lashdepth 保持全部平面曲线，将两束发放在睫毛与刘海间的两个三等分位置。没有改全局容差。九组姿势的根部检查中，旧版双束的 36 个描线起点只挡住 1 个，新版挡住全部 36 个。两版在各姿势下的睫毛和虹膜遮挡表一致。核对默认姿势导出的 SVG，只有两束头发的描线改变，其他路径属性一致。与原稿相比，新版差异起点退到 y=202。lashfan 和 lashpair 留作反例。

## 怎么读这些结果

虹膜对照中，一位读者略偏好 irisvault 的眼睑走势，另一人无法区分。对照 lidrest、lashfan、lashpair 的另一位读者也难以选优。整图读者反复指出手臂和坐姿不明确、裙布缺少层次、蝴蝶结僵硬。检查包三处提示位于肩袖、青裙和裙层交界。第二处周围 128 × 128 的中心区域全是青色裙布，不能由此推断手不见了。眼部判断另用原尺寸头部和三倍眼部对照，各半幅与原图、全尺寸渲染逐字节核对。眼部小窗不包含全部发根，发根只用头部窗和完整 SVG 检查。

最后两名局部读者按相反顺序对照 pairroll、lidrest 和 lashdepth，均不能可靠选优，仍觉得眼睛更圆、更睁。有人把差异归到脸旁垂发，导出路径并不支持该定位。lashdepth 的整图读者认出了坐姿，但手臂、衣身、裙层和人物身份仍有明显差距。保留 lashdepth 作遮挡对照，保留 pairroll 作旧稿。下一轮回到整个人物的坐姿和衣身轮廓，先分辨裸露手臂、裙摆和胸廓各自给出的动作线索。

## 构建记录

九稿分别在无参考的目录里构建，各通过 11 项测试。每稿两次 draw check 的全尺寸 PNG 均逐字节相同。边缘 F1 均为 0.286，颜色距离见表。它们是破损警报，不能代替读图。整图未通过，未提升基线。

|稿|颜色距离|全尺寸 PNG SHA-256|
|---|---:|---|
|lidrise|45.7|e2df4aa8097aaad1f7b710f68d4285c1f0fbc3a7fad389ac64680bccd7cd3497|
|lidtilt|45.8|0c82afab440611a13a3f14b83035a78d88d093288dc0999c76dd0d216b2f393a|
|lidcrest|45.7|39efbcd6e642d96b7cebbab85212583f1de91714cf9fcbfd8d16148c69b1bb52|
|lidarc|45.8|5410144b29ee1f5cdd1839964678a83b78bb175a952409ab1cf056dde74f9dd8|
|irisvault|45.8|99304ac29ec14d8dea79e72c9c19e03309d8c0f1463fe422280da1d48b5e8045|
|lidrest|45.8|1fc465ed2a2c571b6bdcff60e845647494c30bfb63983eed5097550d120a91a8|
|lashfan|45.7|72ed35738305986c387b98a1d647e62879d001609d418862f6286f39c56c312f|
|lashpair|45.7|8e7f736d96fd9496d06d55fbbacc9020130b23b048ea8e57cb3ec76ed301729f|
|lashdepth|45.7|dcdcf5522bbfe54f9201d653c5e38213120b6426d847ba48631a7ba6067f5524|

## 复验

在仓库根目录运行。只在隔离构建之外读取参考。每份新稿使用同一目录里经过两次检查的全尺寸图。

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-lash
py=$PWD/.venv/bin/python
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/lash.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
"$py" -B "$w/band.py"
scripts/draw measure image.jpg --point 724,249
scripts/draw compare image.jpg image.jpg --region 690,220,100,78 --zoom 4 -o "$r/near.png"
for v in pairroll lidrise lidtilt lidcrest lidarc irisbank irisvault lidrest lashfan lashpair lashdepth; do
  x=$r/$v
  bash "$d/replay.sh" "$x" "$v" --prepare-only
  (
    export PYTHONPATH=$x/$p:$x
    case "$v" in
      lash*)
        "$py" -B "$w/locks.py"
        if [[ $v == lashdepth ]]; then
          "$py" -B "$w/roots.py" --strict
        else
          "$py" -B "$w/roots.py"
        fi ;;
      *)
        "$py" -B "$w/crest.py"
        "$py" -B "$w/contact.py"
        "$py" -B "$w/../2026-12-24-orbit/support.py" --strict
        "$py" -B "$w/../2026-12-24-orbit/area.py" ;;
    esac
  )
  if [[ $v == irisbank ]]; then continue; fi
  (
    cd "$x"
    unset PYTHONPATH
    "$py" -B "$p/source/build_full.py" --out "$p/artwork.svg" --report "$p/build-report.json"
    "$py" -B -m unittest discover -s "$p/tests" -t "$p"
  )
  for i in 1 2; do
    scripts/draw check "$x/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$x/check$i"
  done
  cmp "$x"/check{1,2}/draft-fullres.png
  sha256sum "$x/check1/draft-fullres.png"
  "$py" -B "$d/bundle.py" "$x/check1" "$x/$p/artwork.svg" --joined
  scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 520,100,360,330 --zoom 1 -o "$x/head.png"
  scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 590,210,220,122 --zoom 3 -o "$x/eye.png"
done
"$py" -B "$w/compare.py" "$r"/{pairroll,lidrise,lidtilt,lidcrest,lidarc,irisvault,lidrest,lashfan,lashpair,lashdepth}
"$py" -B "$w/ink.py" "$r"/{lashpair,lashdepth}
```
