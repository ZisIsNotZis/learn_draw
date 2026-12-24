# 鬓发怎样从帽檐垂到衣领？

[握持研究](../2026-12-24-grip/README.md)中的 gripskin 把五个额发尖和近侧鬓发画在同一块平面上。整图读者反复指出头发连成大块。先检验分出一层能否改变这个印象，再看耳侧回卷能否让人看清鬓发与衣领的前后关系。

## 轮廓不变时

templefold 让鬓发从帽檐下垂到肩头，根部藏在最后一束额发下面。额发沿原来的外缘走到一半，再以朝脸颊弯曲的三次曲线收回到内缘中点。前后两层保持原色。templelight 仅把下层换成受光发色。

头转 29°、32°、35°，眼线倾角 −2°、1°、4°，胸廓从 26° 逐度转到 36°。两稿各检查 99 组，原轮廓每条边仍在，两层投影并集的面积与原稿一致。两片均未自交，未压住眼形和睫毛，未发现横穿其他表面。单独看两片，前片盖住后片 4107 至 4395 平方画面单位。默认姿势还原全场景，移开额发只会多露出 3599，其他发束仍有遮挡。移开鬓发会多露出约 2300 的帽檐底面和 48 的右袖。

同色分层与原稿的全尺寸差异只在 [790,889) × [237,419)，提亮变化在 [792,887) × [239,428)。三位读者以不同次序看三组等大头部对照，无人能选优。只有一人定位到右后侧头发。两份整图评审仍指出发束粗大、肩袖交叠简化，人物转向和表情不足。没有据此改动五官。

## 耳旁还有一束回卷

参考中贴颊的小卷外面还有一束长发，下落到领边又向上翻。两者之间露出衣料。用面颊和近肩建立一条向下变细的弧带。两稿发根都在鬓发之后，平面路线和宽度规律相同。

- earloop 全程保持根部深度，领子盖住了发束中段。
- earlift 让发束离开鬓角后向前弯，在到达领面前完成深度变化。指向肩头的细梢与下降段之间露出领子和上衣。

在 11 个胸廓角度下，发根两端均藏在鬓发投影内。每个角度检查六行，沿每行以一个画面单位为步长取最前面的面。只有两段都可见且中间能看到衣领或上衣时才计入。耳侧发束在领后时为 11/66，弯到领前时为 58/66。此项检查面的位置，没有扣除笔画宽度。

|默认姿势下两段之间的衣料采样数|400|408|416|424|432|440|
|---|---:|---:|---:|---:|---:|---:|
|领后|0|0|0|0|0|10|
|领前|8|18|20|21|21|10|

第 416 行的领前稿在 11 个角度下都露出 19–21 个衣料采样点。两稿各检查三种眼线倾角和 11 个胸廓角度的组合，未见回卷发束翻面、自交或横穿其他表面。未覆盖所有连续姿势。头部对照裁片均已逐字节核对。检查包第一处提示附近能见少量新发束，第二处附近全是青色裙布，手在更右侧，不能用第二处提示推断手臂问题。

两位新读者以相反次序对照 templelight、earloop 和 earlift。一人偏好没有新增回卷的 templelight，另一人分不清。两人均未可靠地区分发束落在领前还是领后。两稿的整图盲评仍指出刘海和大发束厚重。保留 earlift 用于研究领前回卷，下一步用较简单的 templelight 检查额发分缝及露出的眉眼。尚无证据表明加一束头发能改善人物身份。

## 构建与复核

四份新稿均在无参考目录构建，各通过 11 项测试。每稿两次 draw check 的全尺寸 PNG 逐字节一致。下列指标只作破损警报，整图未通过，不更换基线。

|稿|边缘 F1|颜色距离|PNG SHA-256|
|---|---:|---:|---|
|templefold|0.282|46.1|71d14e407537f1f4df436756ea18c15c97f15d1f8e13f60547ee76760fd019e7|
|templelight|0.282|45.9|9dfac040618a9ecee92f1fcb34ab30e3c45d5c7d45ba9a211b0a627ebccc77ff|
|earloop|0.283|45.9|0706f409e10afccd6a2ab3cb3b503ecb4cfa25c2628d985e70f84a763670b278|
|earlift|0.283|46.0|695a5b0ca0b3e575d3198fd92350d12cb7371630123df751148bb1f6a0c6a562|

## 复验

从仓库根目录执行。准备脚本从固定归档重建，不把参考交给生成器。仅在外部检查时读取参考。

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-temple
py=$PWD/.venv/bin/python
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/temple.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in gripskin templefold templelight earloop earlift; do
  x=$r/$v
  bash "$d/replay.sh" "$x" "$v" --prepare-only
  (
    export PYTHONPATH=$x/$p:$x
    case "$v" in
      temple*) "$py" -B "$w/layers.py" "$r/gripskin/$p/source/full/figure.py"
               "$py" -B "$w/overlap.py" ;;
      ear*) "$py" -B "$w/hook.py"
            "$py" -B "$w/window.py" ;;
    esac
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
  scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 480,76,472,436 --zoom 1 -o "$x/temple.png"
done
"$py" -B "$w/compare.py" "$r"/{gripskin,templefold,templelight,earloop,earlift}/"$p/artwork.svg"
```
