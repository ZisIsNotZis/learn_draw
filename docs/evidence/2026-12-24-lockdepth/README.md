# 右臂为何会被看成小腿？

[深裙对照](../2026-12-24-train/README.md)中，褶谷和明暗都未稳定消除误读。[早期发束实验](../2026-12-24-tips/README.md)同时改了发束宽度、路径和深度。本轮保持全部投影顶点、布料和墨线设计，只改近侧细发从共用发根离开后的深度。若手臂外缘的中断导致误读，发束退后应使读者更容易从袖口追踪到手。

## 不能只检查穿插

|稿件|发束离开发根的方式|几何结果|
|---|---|---|
|threadseat|从发根向观者抬起|遮住一段肘部外缘|
|leeward|同样快地向后退|在 26°、31°、36° 都穿过后脑头发，止于几何检查|
|backsweep|在母发束所在平面停留四分之一段再退|未穿插，但与母发束阴面重叠约 2003 平方画面单位，淘汰|
|longarc|从发根开始，用前两段合计的长度平滑退后|26° 至 36° 逐度检查，既无横穿也无共面面积|

背向两稿都从深度 0.255 退到 0.105。较晚启动的稿件与渐退稿的整图差异只在 [838,842) × [416,426) 内，不能通过外观相似推断表面接触正确。contact.py 先求投影三角形的交集，再检查交集各顶点的深度差。共用根边面积为零，允许相接。另用原穿插检查识别深度次序反转。负例 backsweep 保留检查包记录，不作为候选。

## 外缘恢复了多少

三份成图的场景三角面按顺序逐项取摘要，去掉这束头发的深度后完全相同。发束的中段投影仍在 (886,634)，宽 1.28。原来手臂外缘在 (922,695) 停笔，从 (917,703) 再露出。移到后方后，发梢从肘后露出，臂缘从 (915,628) 一直通到 (823,837) 的腕部。11 个转身角度下，原稿始终有两段，渐退稿始终只有一段。移除细发后两稿都只有一段。

|部位|原可见面积|渐退后|增加|
|---|---:|---:|---:|
|袖身|13103.7|15158.4|约 2055|
|袖口|2991.5|3086.9|约 95|
|手臂|8806.1|9029.1|223|
|掌面|860.6|860.6|0|

面积来自深度裁切后的多边形。变化也包括肩发和上衣交界，不能单独归因于肘旁约 9 个单位的间隙。九组髋部扰动下，腕、掌和小指外缘都连接，手掌部分藏在裙后。手部的默认投影没有变化。

## 盲读与取舍

用相同问题单看整图。原稿两次都被读出右侧小腿，其中一次沿用[暖光研究](../2026-12-24-returnlight/README.md)的单图观察。渐退稿一位读者明确看到袖下前臂和手，另一位在手和腿之间犹豫。按相反顺序看肩至手的对照，一位弱选渐退稿，另一位难以排序。臂弯和腕部仍显僵硬。局部图右窗从 (368,28) 开始，原图裁片从 (660,268) 开始，故模型肘在右窗 (623,432)，下一个弯折 (516,596) 是腕。

两次整图评审都指出脸和头发简化、人物偏直和裙层不足。渐退稿虽读出右臂，却显得过直。第一裁片 (864,416) 包含袖、帽檐下侧和长发，第二处 (416,896) 只有深裙网格与前景光带，第三处 (608,896) 是三层裙布。不能按读者对第二处的皮肤猜测改手。

保留 longarc 作为无遮挡的手臂对照，threadseat 作为前景有发束的对照。原画有发丝越过袖口，两位单图读者也不足以证明去掉这个交叠会改善整图。没有晋级。

|稿件|边缘 F1|色距|覆盖率|整图 PNG SHA256 前缀|
|---|---:|---:|---:|---|
|seatloft（与 threadseat 同图）|.278|46.4|.683|55f185175e84|
|backsweep（负例）|.280|45.9|.683|d7df70f7c798|
|longarc|.280|45.9|.683|9214076fdf9d|

两稿均两次出图一致。数字仅作故障告警。

## 从根目录复现

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-lockdepth
py=$PWD/.venv/bin/python
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/lockdepth.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in leeward threadseat backsweep longarc; do
  x=$r/$v
  bash "$d/replay.sh" "$x" "$v" --prepare-only
  if [[ $v == leeward ]]; then
    PYTHONPATH=$x/$p:$x "$py" -B "$w/hits.py"
    continue
  fi
  (
    export PYTHONPATH=$x/$p:$x
    "$py" -B "$w/route.py"
    "$py" -B "$w/../2026-12-24-tips/turn.py"
    "$py" -B "$w/../2026-12-24-tips/arm.py"
    if [[ $v == backsweep ]]; then
      "$py" -B "$w/contact.py" --negative
    else
      "$py" -B "$w/contact.py"
      n=2
      if [[ $v == longarc ]]; then
        n=1
        "$py" -B "$w/../2026-12-24-palm/contact.py"
      fi
      "$py" -B "$w/turns.py" "$n"
    fi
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
  "$py" -B "$d/bundle.py" "$x/check1" "$x/$p/artwork.svg" --joined
  scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 660,268,364,710 --zoom 1 -o "$x/arm.png"
done
"$py" -B "$w/check.py" "$r"/{threadseat,backsweep,longarc}/$p/artwork.svg
```
