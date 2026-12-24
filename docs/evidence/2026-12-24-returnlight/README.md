# 浅裙下面是衣料还是座面？

[近膝研究](../2026-12-24-knee/README.md)解决了运动时的跟随。静止时，裙下暖色常被叫作皮肤，褶底又被读成双重浅弧。若前景遮住了关键的承重线，单独去掉暖光应让深色布面更容易辨认。如果是翻边太薄，改变包边以后即使保留暖光也应读得出裙层。

## 七稿怎样隔离

所有稿沿用 threadseat，默认姿势的 SVG 与上一轮 seatloft 相同。保留冷光、深度和全部布面。改变暖光时，分别保留旧版、去掉玫红光带、让光带两岸同时拐弯。第三种只改轮廓，保留路径中轴、折数、色谱和混色方式。旧版在折返处两侧一起收窄，新版往同一侧折。两种边界都无自交，移动膝髋不改变前景。

|包边|原暖光|去暖光|两岸一起转|
|---|---|---|---|
|细线 3.5|seatloft|quiet|zig|
|两侧各一条 9.5 宽的边|braid|—|—|
|同一宽边，限于可见的贴边正反面|wrap|quietwrap|zigwrap|

braid 单独检验宽度，wrap 直接引用深度裁出的两块可见布面作为墨线支撑。check.py 逐节点核对导出的 SVG，除指定的光带、笔宽与支撑裁剪外，图形属性和层次相同。对照板两边也逐一核对来源。没有重新画人体去迎合读者报出的位置。

## 什么被遮住了

sections.py 沿用[包边研究](../2026-12-24-edging/README.md)的圆笔与非零环绕截面算法。用 1 和 0.25 两种间距积分，下面取后者并四舍五入。单位为平方画面单位，不计其他线条、混色和抗锯齿。

|画法|落在贴边正面|落在蓝色反面|超出贴边|剩余蓝面|
|---|---:|---:|---:|---:|
|细线|1173|1182|12|15763|
|宽线|5639|5639|1799|11306|
|宽线限在布上|5639|5639|0|11306|

限制笔迹可避免越界，但不会多露出衬里。横坐标 648 的褶底，蓝面原来露出约 2.76，宽线下完全盖住。横坐标 480 的膝下仍露出约 29。两位读者按相反顺序看放大两倍的同一区域，一位重视衬里而倾向细线，一位重视厚实的褶底而倾向 wrap，都难区分两种宽边。不能把线条越界的修正说成坐姿改善。

## 阅读证据

三位读者各自看原尺寸腰膝对照，细边两组顺序相反，宽边一组。三人都能读成坐姿，没有稳定的暖光偏好。两位把深裙读成座面，把右臂读成腿；第三位看出手臂，但对深色块的身份不确定。有人把透色光带当成标注，甚至把轮廓差别归到裙褶，实际网格未变。六次独立整图评审都指出人体与衣裙层次仍简化。去掉暖光仍像毯子；zig 仍可读成站立。保留 threadseat，其他稿仅作对照。

按检查包裁片左上角核实。六稿均含 (800,416) 的袖、领、上衣和发束。无暖光时 (416,896) 全为深裙，(288,864) 另含少量内衬。旧暖光下两份宽边稿的 (416,896) 仍是深裙，上面叠着光带。新光形的第二窗移到 (896,544)，包含发束、袖口和手臂。宽边有光的第三窗 (672,800) 只有 6 个手臂采样，其余是裙层。zig 第三窗 (608,896) 的斜线从 (626,934) 到 (652,965)，是髋侧褶唇。褶谷从 (599,925) 才露出。两支的共同起点被遮住，不能把它们当作同一道滚边。

另给两位读者分别看单张原图和单张 seatloft。两者都被读成坐姿。原图读者把深蓝理解为裙装褶皱或装饰，右侧读作手臂。习作读者倾向座面和腿。每图只有一人，不能据此认定因果。下一轮固定暖光和包边，检查深裙褶谷能否与髋侧亮边共同指向承重点，以及这种改变会不会影响对右臂的判断。

## 故障告警

|稿件|边缘 F1|色距|覆盖率|整图 PNG SHA256 前缀|
|---|---:|---:|---:|---|
|seatloft（沿用）|.278|46.4|.683|55f185175e84|
|quiet|.279|49.6|.644|2908276ceef9|
|braid|.281|47.7|.685|e35f9b13ee8d|
|wrap|.281|47.6|.685|0d176fa3c6cf|
|quietwrap|.282|50.8|.644|ee7fa220441f|
|zig|.278|46.1|.686|f82c60a1df7f|
|zigwrap|.282|47.3|.687|ce72ec9b4e3a|

六稿各两次整图输出逐字节一致。未更换基线。

## 从根目录复现

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-returnlight
py=$PWD/.venv/bin/python
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/returnlight.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in threadseat quiet braid wrap quietwrap zig zigwrap; do
  x=$r/$v
  bash "$d/replay.sh" "$x" "$v" --prepare-only
  PYTHONPATH=$x/$p:$x "$py" -B "$w/lights.py"
  PYTHONPATH=$x/$p:$x "$py" -B "$w/../2026-12-24-knee/support.py" > "$x/support.json"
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
  scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 388,750,424,252 --zoom 2 -o "$x/border.png"
done
"$py" -B "$w/check.py" "$r"/{threadseat,quiet,braid,wrap,quietwrap,zig,zigwrap}/$p/artwork.svg
"$py" -B "$w/sections.py" "$r/threadseat/$p/artwork.svg"
```
