# 带尾、袖口和手臂的两处转折

从[蓝色衬里稿](../2026-12-24-roll/README.md)开始，先核对带尾，再沿肩部、袖口、肘和腕追踪手的去向。四次改动分别重建原尺寸整图。隔离目录里没有原画，检查和对照时才打开。

## 带尾凹口

notch 从两端横截面中点向内退布宽的 32%，两角不动。位移沿布边法线，朝内四排逐渐归零。三种缩放下，布端三角面都仍露出背面。默认宽 26.22，凹口深 8.39。整条带的两侧边线和中间网格保持，变化只在两个自由端。两人按相反顺序看，一人难分，一人弱选 notch，却把粉色和蓝色分别读作一条尾带。保留凹口，蓝色接缝能否读成翻面仍未确定。

## 一束头发挡住了什么

原来的细发在袖后。sweepcuff 从近侧长发阴面的四分之一处共用一条截面，沿头部半径确定的曲线向前飘出。在袖口附近收窄，越过肘部再展开。宽度是投影近似，没有模拟发丝扭转。网格摘要显示只改了这束发。走向、宽度和深度一起变化，不能拆开归因。

移除这一束发，保留其余遮挡，重新求可见面积。表中是移除后各部位多露出的面积，单位为画面单位的平方。

|稿|袖面|袖口|手臂|手掌、拇指|
|---|---:|---:|---:|---:|
|notch|0|0|0|0|
|sweepcuff|2102.5|68.9|310.8|0|
|elbow|2054.8|95.3|223.0|0|

发束造成肘外缘断笔。直接套用[原手部检查](../2026-12-16-grasp/README.md)要求整条手臂外缘只有一段，会把这个遮挡也判成断腕。保留原检查，另做归因。两版在九组髋部位移下，手臂外缘都有两段，仅移除该发束后恢复一段。保留发束时，末段与掌缘、掌缘与小指共点。三稿的掌面都露出约 1343 平方单位，食指和中指部分藏在裙后。这里验证了连接与遮挡，未验证手真实承重。

## 为什么弯折会被认错

elbow 用躯干转角的余弦缩短近侧上臂投影，近肩和手腕不动。默认转角 31°。坐标从画面左上角算。

|稿|袖口内的臂根|肘|腕|肘到腕的投影长度|
|---|---|---|---|---:|
|sweepcuff|(894.5,643.6)|(919.4,695.3)|(808.4,835.7)|179.0|
|elbow|(890.3,620.0)|(915.3,671.7)|(808.4,835.7)|195.7|

这只检验缩短上臂投影的效果，未固定三维骨长。袖口角度均为 −9.99°。袖口与袖身对齐深度后，近肩深度由 0.29487 变到 0.29897，带动衣身和两块衣摆的深度。三个部件的平面投影顶点完全相同。26° 至 36° 逐度检查了衣身、袖子连接及发束穿插。

单独比较前两稿时，读者觉得发束压住袖子后更有层次，交界也更难读。三稿反序对照中，两人分别略偏好 notch 和 sweepcuff。两人都把画面左下的转折叫作肘。按截面坐标，那是腕部。有人觉得袖口变平，实际角度没变。

参考图 x=893 处，y=648 的颜色为 RGB(202,170,188)，到 y=675 为 RGB(221,224,207)。cuffshade 在袖口到肘的两个网格区间使用粉色阴影。与 elbow 的场景三角形逐项相同，SVG 只改变近臂填色路径。这是按部件分色的假设，尚未求解投影光源。

两位新读者都难以选出更接近原画的明暗版本。一位把上方外转读成肘，另一位仍把下方折点读成肘。对照图的右窗从 (368,28) 开始，原画裁片左上为 (660,268)，因此模型肘、腕在拼图里分别约为 (623,432)、(516,596)。读者报出的 (500,595) 更靠近手腕。整图还有人把下方肢体读成腿。保留这几稿作诊断，下一步从裙边与掌骨如何交叠查起，先确定是哪条轮廓让腕部看起来像第二个肘。

## 检查记录

四次整图盲读仍指出发量整块、肩臂轮廓和坐姿不清、裙褶简化。notch 自动选区一含长发、帽檐和袖面。引入前发后选区一移到肩部，含细发、袖面、衣身及少量刘海和领片。另两区始终为裙层，读者所说的腿不能直接当作部件身份。基线保持。

|稿|边缘 F1|色距|覆盖|两次检查相同的 PNG SHA-256 前缀|
|---|---:|---:|---:|---|
|notch|0.313|46.5|0.677|1a20b03520c8add7|
|sweepcuff|0.278|47.0|0.678|68a130dd9416e710|
|elbow|0.284|46.6|0.680|43ea8bb869e1e3f9|
|cuffshade|0.284|46.5|0.681|1bbf6fe589934a67|

数字只作破损告警。袖面出现新发束时，自动选区随之改变，仍以结构和读图判断。

## 从根目录复核

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-tips
r=$(mktemp -d "$PWD/.tmp/tips.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in bluefold notch sweepcuff elbow cuffshade; do
  x=$r/$v
  bash "$d/replay.sh" "$x" "$v"
  (
    export PYTHONPATH=$x/$p:$x
    .venv/bin/python -B "$w/isolate.py" "$x/tips.json"
    if [[ $v != bluefold ]]; then
      for t in "$w/cut.py" "$w/arm.py" docs/evidence/2026-12-24-lean/{window,pose}.py; do
        .venv/bin/python -B "$t"
      done
    fi
    if [[ $v == sweepcuff || $v == elbow ]]; then
      for t in "$w/turn.py" "$w/wrist.py"; do .venv/bin/python -B "$t"; done
    fi
  )
  for i in 1 2; do
    scripts/draw check "$x/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$x/check$i"
  done
  cmp "$x"/check{1,2}/draft-fullres.png
  sha256sum "$x/check1/draft-fullres.png"
  .venv/bin/python -B "$d/bundle.py" "$x/check1" "$x/$p/artwork.svg" --joined
  scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 350,355,540,380 --zoom 1 -o "$x/bow.png"
  scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 660,268,364,710 --zoom 1 -o "$x/arm.png"
done
.venv/bin/python -B "$w/isolate.py" "$r"/{bluefold,notch,sweepcuff,elbow,cuffshade}/tips.json
.venv/bin/python -B "$w/plates.py" "$r"/{bluefold,notch,sweepcuff,elbow,cuffshade}
```
