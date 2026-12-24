# 颈部显窄，是哪一段？

[贴颊卷发](../2026-12-24-ringlet/README.md)的读者觉得脖子窄。先把三个问题分开。颈部自身有多宽？谁挡在前面？衣领开口落在下颌的哪一边？

## 从下颌到衣领

在原尺寸画面上从左上角计数，横向逐点检查颈部三角面和最前面的部件。每隔 7 个画面单位取一行，共十行。原画另列偏粉色的连续段供定位，筛选条件见 sections.py。它会漏掉暗线、亮肤和卷发处的间断，不能充当皮肤分割。表中区间包含两端。

|纵坐标|原画偏粉段|ringlet 颈面采样数|ringlet 露出区间|yoke 露出区间|
|---:|---|---:|---|---|
|362|无|26|735–750|735–750|
|376|718–724、736–758|41|731–767|731–762|
|383|720–726、735–759|50|723–772|722–765|
|397|717–762|64|725–776|712–763|
|404|712–754|57|725–771|712–757|
|418|704–738|44|725–752|711–739|

十行里，遮住颈面的只有短卷发和两片衣领。纵坐标 362 处，短卷发盖住 26 点中的 10 点。到 397 处，领片盖住 64 点中的 12 点。此时原稿露出的颈部已经比参考粉色段宽，开口却偏向画面右边。这里先试领口位置，保持皮肤颜色与发束不动。

## 肩线能否保持

[肩线实验](../2026-12-24-lean/README.md)把肩膀往画面右侧移了半个领座宽。让领口和结带回靠一半，保留肩端原有位移。

- nape 牵动了胸廓。旧构造从两领座的中点反求肋骨中心，肩膀也向左移了 13.5，摆臂仍按完整后移量计算。旧肩线检查在 26° 就发现位移不符。这一版保留作联动反例。
- yoke 单独补回胸廓的位移。26°、31°、36° 直接加载 ringlet 对照，衣身、袖子、袖口、手臂、手、前裙、脸和短卷发几何相同。26° 到 36° 逐度通过原肩线与衣身交叉检查。两版都与下颌共七点，领内取样未见缺口。

## 独立读图

两名读者按相反顺序比较三张局部图。一个略偏好 yoke，认为两侧领片更清楚。另一个略偏好 nape，觉得袖山起点更高。两人都不确定。核对 SVG 后发现两稿的领片、颈部和结带填色路径完全相同。肩膀只横移，袖山没有抬高。读者的印象不能直接解释成部件位置变化。

按裁掉遮挡后的路径计算，画面左、右领片可见面积由约 1856、1006 变为 1242、1744 平方单位。改变开口也重新分配了两侧领片的面积。保留 yoke 作为能单独检验领口的对照，暂不判定整体优于 ringlet。

两次整图盲评仍指出长发整块、衣身与结带僵硬、裙层简化。yoke 一位读者把手看成靠膝，仍需检查肘腕到髋侧的关系。按检查包复核，nape 的第二区是长发、袖口、袖子和手臂，另两区是裙层。yoke 第一区是长发、帽檐和袖子，另两区仍为裙层。保持腿被遮住。下一步沿领口到结带追踪领片边缘，检验宽大的结翼是否遮断了肩到胸前的连续线。

|稿|边缘 F1|色距|覆盖|两次检查一致的 PNG 摘要前缀|
|---|---:|---:|---:|---|
|nape|0.304|46.0|0.679|820fc0206c85f575|
|yoke|0.281|46.7|0.675|809a10c7c588fd98|

告警数字未用于选稿。没有更换基线。

## 从根目录重放

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-nape
r=$(mktemp -d "$PWD/.tmp/nape.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in ringlet nape yoke; do
  x=$r/$v
  bash "$d/replay.sh" "$x" "$v"
  PYTHONPATH=$x/$p:$x .venv/bin/python -B "$w/sections.py" --reference
  for i in 1 2; do
    scripts/draw check "$x/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$x/check$i"
  done
  cmp "$x"/check{1,2}/draft-fullres.png
  sha256sum "$x/check1/draft-fullres.png"
  .venv/bin/python -B "$d/bundle.py" "$x/check1" "$x/$p/artwork.svg" --joined
  scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 460,240,560,500 --zoom 1 -o "$x/collar.png"
done
.venv/bin/python -B "$w/compare.py" "$r"/{ringlet,nape,yoke}/$p/artwork.svg
export PYTHONPATH=$r/yoke/$p:$r/yoke
.venv/bin/python -B "$w/support.py" "$r/ringlet/$p/source/full/figure.py"
.venv/bin/python -B docs/evidence/2026-12-24-lean/pose.py
```
