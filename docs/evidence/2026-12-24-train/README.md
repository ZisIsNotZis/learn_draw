# 深裙的褶线能否让人看出衣料？

[暖光对照](../2026-12-24-returnlight/README.md)中，去掉前景后仍有人把深裙读成座面，右臂读成腿。这次固定前景、滚边、人物和布面，检验两个解释。若髋侧孤立斜线缺少受力点，两支共用可见起点应让人看出折痕。若缺少面与面的转折，给窄坡加上冷色反光应让深色块读成衣料。

|深裙|原分叉|较晚分叉|
|---|---|---|
|本色|threadseat，沿用同图的 seatloft 检查包|hipfork|
|冷色反光|coolbank|foldbank|

## 布面上相接，画面上分开

原来髋褶从外侧布片翻折那一排开始，起点 (604,903) 在浅裙下面。谷线与亮边分别从 (599,925)、(626,934) 露出，间隔 28.92。hipfork 让髋侧的牵拉延续四分之一段垂褶再分叉。两支长度在材料网格中保持不变。深度计算后都从 (597,933) 露出。它们的末端也随之下移，不能把差异全算在起点上。新起点在第三个检查窗的左边，单看那个裁片无法判断两支是否相连。

分别把远膝、近膝、髋向四方平移 8，共 12 个扰动。只在裙层间检查，原可见起点相距 28.63 至 29.21，新稿均相接。默认姿势另用全场景检查。每段笔迹的两端都在同一三角面上，故整段受布面支撑。把起点深度抬高 0.001 后，测试能识别脱离。没有手工指定遮挡区间。

## 给折起来的布面着色

深裙有两条凹谷，远侧坡宽五列，回升的一侧宽两列。coolbank 在这两列上沿网格对角线展开冷色反光，取内衬蓝的 16% 与布料本色混合。168 个三角面着色，四稿的投影网格、深度和归属摘要一致。反光是按布面朝向分区的配色假设，未求解光源。

逐节点核对 SVG，只有髋侧两道线和深裙填色路径变化。按非零环绕规则计算纵截面，间距 1 和 0.25 得到的可见深裙面积分别为 116430 和 116428，反光面积约 16269 和 16268，约占 14%。分色前后覆盖差与重叠合计小于 0.001 平方画面单位。这是层间遮挡后的矢量填色面积，未扣除前景透色和笔迹。

## 读者能辨认什么

三次整图盲评都指出裙层不足。hipfork 仍被指出有孤立斜线，coolbank 的手臂被认作手臂但太直，foldbank 的下半身仍像大块多边形。按三个裁片左上角核对，(800,416) 为衣袖、领、上衣和发束，(416,896) 网格全是深裙，粉色来自前景，(608,896) 是深裙、浅裙和内衬，没有鞋或腿。

两位反序看等大身体对照的读者都难以排序。一人看出手臂，但不能确定深色区域是什么；另一人看到座面和腿。只看 foldbank 整图的读者也提到小腿和鞋袜，无法确定深色区域是座面、衬里还是背景。三角面和褶线关系已经可核实，仍无证据支持更换 threadseat 或继续调同一处笔重。

## 故障告警

|稿件|边缘 F1|色距|覆盖率|整图 PNG SHA256 前缀|
|---|---:|---:|---:|---|
|seatloft|.278|46.4|.683|55f185175e84|
|hipfork|.278|46.4|.683|3c0bf0da30c1|
|coolbank|.278|46.6|.683|4b78c5e08cd1|
|foldbank|.278|46.6|.683|ccd455cf230b|

三稿各两次整图输出逐字节一致。未更换基线。
## 从根目录复现

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-train
py=$PWD/.venv/bin/python
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/train.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in threadseat hipfork coolbank foldbank; do
  x=$r/$v
  bash "$d/replay.sh" "$x" "$v" --prepare-only
  PYTHONPATH=$x/$p:$x "$py" -B "$w/proof.py"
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
  scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 0,360,1024,664 --zoom 1 -o "$x/body.png"
done
"$py" -B "$w/check.py" "$r"/{threadseat,hipfork,coolbank,foldbank}/$p/artwork.svg
```
