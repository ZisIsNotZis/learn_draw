# 膝盖移动时，裙布跟不跟？

[上轮](../2026-12-24-bearing/README.md)发现把裙摆向远处铺开也带走了膝旁的隆起。若布料真正受近膝支撑，近膝右移时，隆起也应向右移动。另一个问题是读者能否从裙边或腰部拉褶看出这种承托。分别用多姿势几何检查和独立盲读回答。

## 控制轮廓与拉褶

默认姿势保留裙片远角 (289,825)、腰带和全身关节。下表为近膝横坐标变化时浅裙前半段边缘最高采样点的横坐标，画面向右为正。

|计算方式|膝 468|膝 480|膝 492|移动方向与幅度|
|---|---:|---:|---:|---:|
|沿用铺展 cufflip|424|413|403|左移 21|
|从膝外才铺开 kneepin|496|500|500|右移 4，中段有回退|
|保留半高 loft|424|413|403|左移 21|
|保留半高并固定布料位置 seatloft|475|491|504|右移 29|

kneepull 把原有的一道拉褶转向隆起，延伸到翻边之前，kneeseat 再叠加 kneepin。逐网格和线条核对，单改线时网格相同，单改铺展时仅浅裙和内衬网格改变，包边和这道拉褶随之移动。默认姿势下，拉褶可见末端依次在 cufflip (488,775)、kneepin (539,775)、kneepull (435,779)、kneeseat (513,775)。四稿的包边都连续可见。两位反序读者分别倾向 pull 与 seat、pin 与 seat，都不足以给四稿可靠排序。读者描述的两条线不能理解成增加了线条数。

## 找回支撑点

把裙片的抬起位置横向固定在近膝，分别向外角和腰带过渡。膝左移 12 时，平滑过渡 kneelock 和均匀拉伸 kneespan 都出现正面翻转，最小有向面积的两倍分别为 −0.36 和 −0.43。单独停用两膝间的悬垂后恢复到 0.63 和 0.55。两稿止于几何检查。

seatloft 保留平滑过渡，把膝上隆起从原高度的 22% 恢复到一半，再施加共享悬垂。loft 只恢复高度，两者都用转向隆起的拉褶。改变铺展只影响浅裙和内衬，三组姿势的远角逐一相同。近膝从 468 到 492 逐单位检查，seatloft 的抬起位置横坐标始终与膝一致，裙边最高采样点单调右移，正面无翻转。最高点可随采样列切换而跳动，不能声称连续跟随。

按投影选线时，膝从 468 到 469，拉褶从第 6 对线跳到第 7 对。threadseat 固定在抬起位置靠髋一侧的相邻布线上，25 个位置均为第 7 对。仅验证了上述位移范围。

默认姿势下 threadseat 和 seatloft 的网格、线、整份 SVG 逐字节一致。后续用 threadseat 研究姿势，保留 cufflip 作对照。两位反序读者都认为 loft 与 seatloft 难区分，弱倾向后者。仍有人把裙子读成裤管。单独看 seatloft 的读者先说坐着、重心偏右髋，随后把右侧轮廓解释为可能撑地的腿脚。五次整图评审仍指出裙层、臂手、肩发交叠和脸部表现不足，不能据此通过人物关卡。

## 核对误读

按裁片左上角核对五个检查包。第一处 (800,416) 包含衣袖、领和多层头发。第二处 (416,896) 的网格是深裙，kneepull 和 loft 另含 47 个内衬采样。第三处 (608,896) 只覆盖深裙、浅裙和内衬，反复被指出双重浅弧和斜线。不要根据第二处的暖色补腿。网格报告没有计入最后叠加的前景光带。light.py 计算出玫红带在纵坐标 960、992 时分别伸到横坐标 447.5、466.8，切进第二处。下一步固定人体和裙布，比较前景遮盖与裙边线条对误读的各自影响。

|稿件|边缘 F1|色距|覆盖率|整图 PNG SHA256 前缀|
|---|---:|---:|---:|---|
|cufflip（沿用）|.282|46.4|.683|9a3f8b02ec33|
|kneepin|.279|46.5|.683|c0545ceca2ab|
|kneepull|.281|46.4|.683|f680fbae9d1f|
|kneeseat|.279|46.5|.683|7de81e5f1be4|
|loft|.279|46.5|.683|f768308f2617|
|seatloft|.278|46.4|.683|55f185175e84|

五稿各两次检查的整图一致。仅作故障告警，未更换基线。

## 从根目录重放

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-knee
mkdir -p .tmp
py=$PWD/.venv/bin/python
r=$(mktemp -d "$PWD/.tmp/knee.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in cufflip kneepin kneepull kneeseat loft seatloft; do
  x=$r/$v
  bash "$d/replay.sh" "$x" "$v" --prepare-only
  (
    export PYTHONPATH=$x/$p:$x
    for t in 24-gathers/roots 16-hand/visibility 16-turnback/proof 16-return/proof 16-sag/motion; do
      .venv/bin/python -B docs/evidence/2026-12-$t.py
    done
    .venv/bin/python -B "$w/support.py" > "$x/support.json"
  )
  (
    cd "$x"
    "$py" -B "$p/source/build_full.py" --out "$p/artwork.svg" --report "$p/build-report.json"
    "$py" -B -m unittest discover -s "$p/tests" -t "$p"
  )
  for i in 1 2; do
    scripts/draw check "$x/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$x/check$i"
  done
  cmp "$x"/check{1,2}/draft-fullres.png
  sha256sum "$x/check1/draft-fullres.png"
  .venv/bin/python -B "$d/bundle.py" "$x/check1" "$x/$p/artwork.svg" --joined
  scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 0,360,1024,664 --zoom 1 -o "$x/body.png"
done
.venv/bin/python "$w/compare.py" "$r"/{cufflip,kneepin,kneepull,kneeseat,loft,seatloft}
for v in kneelock kneespan threadseat; do
  x=$r/$v
  bash "$d/replay.sh" "$x" "$v" --prepare-only
  if [[ $v == threadseat ]]; then
    PYTHONPATH=$x/$p:$x .venv/bin/python -B "$w/move.py" --fixed
    py=$PWD/.venv/bin/python
    (cd "$x" && "$py" -B "$p/source/build_full.py" --out "$p/artwork.svg" --report "$p/build-report.json")
    cmp "$x/$p/artwork.svg" "$r/seatloft/$p/artwork.svg"
  else
    PYTHONPATH=$x/$p:$x .venv/bin/python -B "$w/move.py" --negative
  fi
done
x=$r/seatloft
PYTHONPATH=$x/$p:$x .venv/bin/python -B "$w/move.py"
PYTHONPATH=$x/$p:$x .venv/bin/python -B "$w/light.py"
```
