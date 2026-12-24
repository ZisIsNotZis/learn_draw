# 手腕在裙前，手指怎样绕到裙后？

[袖口研究](../2026-12-24-sleevewind/README.md) 的 cuffguide 露出了整条臂缘，但移除手臂时，裙布没有多露出。此前用读者印象推断遮挡方向有误。本轮固定袖口、头发和裙形，分别验证真实前后关系和读图效果。

## 两个可以区分的问题

先恢复[早期握持实验](../2026-12-16-grasp/README.md)的关系。腕深取当地布边深度加 0.035，指根深度加 0.009。食指根在布边外留出 0.18 个臂半径，指尖沿原有曲线向里钩。再把指根半跨度从 0.86 个臂半径缩到 0.65，保持食指根相对布边的位置，检验侧转时手指露得少一些是否更容易读。这只模拟了投影变窄，尚未建立掌骨旋转模型。

|稿|掌面盖住的布|布盖住的食指|食指、中指、无名指、小指露出比例|
|---|---:|---:|---|
|cuffguide|0|约 236|0%、16%、49%、89%|
|gripfront|376.56|137.96|41%、57%、80%、100%|
|gripcurl|383.42|110.64|38%、49%、70%、100%|

默认姿势下分别移除掌面和裙层，测其余表面新增的可见面积，单位为平方画面单位。比例以移除裙层后各指可见面积为分母。窄稿中食指露出比例更小，遮住的绝对面积也更小，因为整根手指一起变窄了。

沿横纵各移 −8、0、8，共九组髋位。两稿的掌面分别盖住 183–564 和 187–573 平方单位的裙布。裙布没有遮住近臂、掌面或拇指，始终遮住部分食指。复用握持实验检查了腕与指根接缝、三角方向、肢体穿插和臂缘至小指的连续性，九组都通过。深度顺序能证明遮挡，无法证明手指对布施力。

## 读者看到了什么

两份完整检查包分别交给独立读者。宽稿的右臂被认成腿，窄稿的右臂被认成手臂。两人都觉得人物更直立、转身不足。另两人各看一份无参考单图，都从袖口读到手，也都可能把下面的粉色条纹当成鞋袜。两名局部对照读者以相反顺序看两稿，都不能选优。保留宽稿作为对照，因为它沿用先前的指根比例，未发现缩窄的读图收益。

复核时，肘外缘约在 (936,671)，腕外缘在 (823,837)，宽稿小指末端在 (851,900)，窄稿在 (842,899)。两稿都没有添加腿或鞋。检查包第二处提示位于 (448,960)，与手隔得很远，中心周围 128 × 128 的区域全属青色裙片。不能据此添加肢体。

第三稿 gripskin 只让四指沿用掌面肤色，袖口下的同色阴影保留。若条纹来自指根突变的色差，去掉色差应减少鞋袜误读。若仍然误读，需检查手指之间的深色间隙和指缘线。

同色稿的两位单图读者都读到裙边的手，一人明确提到手指，另一人对末端细节仍有疑虑。两人都没把指尖说成鞋袜。两人对深蓝色块是裙内层、座面还是阴影仍不确定。整图读者认出了姿势和帽子，指出额发结成一块、鬓发缺少分束，衣褶和下摆层次仍有差距。查构造发现五个额发尖与近侧垂到肩头的鬓发共用一个平面和一圈外缘。这为下一轮提供了可检验的分层假设。

交换展示顺序，请另两人比较宽稿与同色稿。一人无法分辨，一人认为粉色更接近参考，信心有限。对照裁片中差异的外接框为 [540,577) × [631,663)，与读者指出的位置吻合。小样本中，同色稿的手更容易辨认，但没有证据证明更像。后续采用 gripskin 检查结构，保留 gripfront 供上色时对照。

## 构建与检查

三份新稿均在无参考目录构建。每份两次 draw check 的全尺寸 PNG 逐字节相同。三稿的边缘 F1 都为 0.282，颜色距离都为 46.1，覆盖率均为 0.683。这些警报无法区分局部变化。isolate.py 核对两份 SVG，只有四指的填色不同。复核检查包坐标以及两种 1:1 对照裁片。三稿各通过 11 项测试。未通过整图关卡，未更换基线。

|稿|全尺寸 PNG SHA-256|
|---|---|
|gripfront|cbfe029970d71a0105eaa20cf2b5f85e4aa848924a77d667bdef1da212bceb6e|
|gripcurl|2300254f8e09fc1873f79d0ad27de7f3c9844928bff50a3a860e831617f5a0c6|
|gripskin|1e8aff71e10bc2cb5adceb01eeeadb074943db334bd2fbf1dcbb55260adb6450|

## 复验

从仓库根目录执行。准备脚本从固定归档重建，不把参考交给生成器。仅在外部检查时读取参考。

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-grip
py=$PWD/.venv/bin/python
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/grip.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in cuffguide gripfront gripcurl gripskin; do
  x=$r/$v
  bash "$d/replay.sh" "$x" "$v" --prepare-only
  (
    export PYTHONPATH=$x/$p:$x
    "$py" -B "$w/../2026-12-24-sleevewind/overlap.py"
    if [[ $v != cuffguide ]]; then
      "$py" -B "$w/contact.py"
      "$py" -B "$w/../2026-12-16-grasp/support.py"
    fi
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
  scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 0,360,1024,664 --zoom 1 -o "$x/body.png"
  scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 660,268,364,710 --zoom 1 -o "$x/arm.png"
done
"$py" -B "$w/../2026-12-24-sleevewind/plates.py" "$r"/{cuffguide,gripfront,gripcurl,gripskin}
"$py" -B "$w/isolate.py" "$r"/{gripfront,gripskin}/"$p/artwork.svg"
```
