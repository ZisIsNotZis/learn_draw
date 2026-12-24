# 袖口下面，哪一处是手腕？

[腕部研究](../2026-12-24-tips/README.md)里，有读者把髋旁的转折读成了肘。原画单独给另一位读者看，他也难定位肘和手，还把右下方读成可能的腿。按 B5 保持腿被裙子盖住。比较的重点是能否沿手臂追踪到手，以及轮廓和原画的关系。

## 保持腕的位置，先换深度

以前的[手部研究](../2026-12-16-grasp/README.md)同时改了腕部深度和掌指造型。现在把它们分开。

- cuffshade 的手掌和拇指在深裙前，四指翻到布后。掌面几乎完全露出。
- slip 让腕和指根退到悬垂裙边之后，前臂从肘向腕逐渐退远。腕、掌、指的平面位置保持。原来被掌和拇指遮住的 753.5 平方单位布面重新露出。换深度后四指露出比例几乎没变。
- drapehand 沿用这条深度路径。以裙边在指根高度的横坐标为基准，掌指关节中点向外只伸出指根半宽的三分之一。掌面投影也随之改变，拇指和食指藏进裙后。
- foldshade 保留几何，指节沿用袖下阴影的粉色。仅中指、无名指和小指的可见填色改变。没有加一块独立的粉色装饰。

### 去除裙面，再计算手的可见部分

下表单位为画面单位的平方。每格先列完整场景，再列只移除裙层后的面积。含手指互相遮挡。

|稿|掌面|拇指|食指|中指|无名指|小指|
|---|---:|---:|---:|---:|---:|---:|
|cuffshade|1343 / 1343|377 / 377|98 / 236|152 / 265|185 / 230|158 / 158|
|slip|967 / 1343|0 / 377|98 / 236|152 / 265|185 / 230|158 / 158|
|drapehand|861 / 1311|0 / 377|0 / 236|43 / 265|113 / 230|141 / 158|

三版除近臂、掌、指之外的 22524 个三角面相同，近臂到腕的 13 个截面投影相同。腕外缘都在 (822.90,837.11) 接上掌缘。掌缘与小指的连接从 (863.27,878.36) 移到 (849.37,878.36)。髋部横纵分别偏移 −8、0、8，保持骨盆后缘横坐标。九组里 slip 掌面露出 58% 至 86%，drapehand 露出 52% 至 81%。两组都保持腕到小指的外缘相连，未发现肢体穿过其他面。不据此宣称手在受力或与裙面相切。

### 局部盲读

两人反向看前三稿，都偏向 drapehand，其中一人把握很低。仍有人把腕部读作肘，或觉得手露得太多。另一组两人反向比较 drapehand 和 foldshade，均未选出更接近的版本。原画露出的小片粉色也可能属于别的布层。保留 drapehand 作手部对照。将着色实验与形体结论分开。

## 袖口的内侧

不同读者都提到袖口像实心矩形。cufflip 在 foldshade 的近侧袖口背面补一层半椭圆形内衬。沿前片的两条短边闭合，背面向下露出，整条下缘从布面取线。手臂与前片的深度决定可见部分。胸廓横转 26° 至 36° 逐度检查，四个连接点重合，未检出内衬横穿其他三角面。31° 时移除近臂可露出 626.8 平方单位，保留近臂只露出 224.0。

SVG 只多了内衬填色和两段可见的袖口后缘。衣料跨过手臂的部分由深度裁切。此模型的前片仍是平面，未模拟袖口实际厚度。

两位读者按相反顺序看局部，都偏好 cufflip，指出了深色袖口下缘的翻边。受裁片范围所限，肩部和手掌是否接得自然仍不确定。

## 退回整图，重心在哪里

另请两人各看一张整图，只问姿势、重心和轮廓。看原画的人读到坐姿、上身略向左转、衣裙横向承托。看 cufflip 的人读到坐或低蹲、上身偏直略向右，还把右下方露出的手臂读成腿。两人都把重心放在中下方偏右的髋部附近，都看不清支撑面。每图只有一次这样的观察，不能据此断定姿势错误的成因。下一步同时核对肩线、门襟、腰带和两膝形成的横向支撑。

## 整图与告警

整图读者仍指出头发偏整块、袖口生硬、手臂和裙层关系不清、坐姿缺少说服力。自动选区一是长发、袖面、衣身和少量领片，另两区是裙层。有人把第二区认成手臂和袖口，实际该区从 x=416 开始，离画面右侧的袖口很远。四稿整体验收均未通过，原基线保持。

|稿|边缘 F1|色距|覆盖|两次检查相同的 PNG SHA-256 前缀|
|---|---:|---:|---:|---|
|slip|0.283|46.5|0.682|9488e79baa6047f5|
|drapehand|0.282|46.4|0.682|b0ea1284911138a9|
|foldshade|0.282|46.4|0.683|27c9806f61dbfb9e|
|cufflip|0.282|46.4|0.683|9a3f8b02ec330800|

## 从根目录重放

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-palm
r=$(mktemp -d "$PWD/.tmp/palm.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in cuffshade slip drapehand foldshade cufflip; do
  x=$r/$v
  bash "$d/replay.sh" "$x" "$v"
  (
    export PYTHONPATH=$x/$p:$x
    .venv/bin/python -B docs/evidence/2026-12-16-grasp/fixed.py > "$x/fixed.log"
    .venv/bin/python -B docs/evidence/2026-12-16-grasp/layers.py
    .venv/bin/python -B docs/evidence/2026-12-16-hand/visibility.py
    case "$v" in
      slip|drapehand) .venv/bin/python -B "$w/contact.py" ;;
      cufflip)
        .venv/bin/python -B "$w/cuff.py"
        .venv/bin/python -B docs/evidence/2026-12-24-lean/pose.py ;;
    esac
  )
  for i in 1 2; do
    scripts/draw check "$x/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$x/check$i"
  done
  cmp "$x"/check{1,2}/draft-fullres.png
  sha256sum "$x/check1/draft-fullres.png"
  .venv/bin/python -B "$d/bundle.py" "$x/check1" "$x/$p/artwork.svg" --joined
  scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 700,565,285,390 --zoom 2 -o "$x/palm.png"
  scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 660,268,364,710 --zoom 1 -o "$x/arm.png"
done
cmp "$r"/{cuffshade,slip}/fixed.log
cmp "$r"/{slip,drapehand}/fixed.log
.venv/bin/python -B "$w/plates.py" "$r"/{cuffshade,slip,drapehand,foldshade,cufflip}
```
