# 宽刘海、眉骨阴影和两眼的方向

沿用[鬓发实验](../2026-12-24-temple/README.md)的 templelight。先问额前的缝隙里面有什么。若肤色的间隔改变了朝向感，改变发束或明暗就可能有效。若人物仍然显得正面，检查眼睛本身如何投影。

## 缝隙里露出的是脸

从整图左上角计数。在第 220 行，旧稿露出的面部底色横跨 625–653、666–685。其余采样点是头发。眉间有一处较大的开口。参考中宽发束越过眉心，靠近外眼角才分开，眉上露出的皮肤偏粉。保持眼睛、头部姿势、肩线不动，做两组相互独立的改变。

| |原肤色|沿眉骨分出粉色明暗面|
|---|---|---|
|原分缝|templelight|browrose|
|合拢眉心、打开近眉|browfan|browboth|

新发束收短眉心的分缝，把下一条缝向上打开，末梢随眼眶和鼻梁转动。第 220 行现在露出 625–653、694–710、738–745。九种转头和侧倾组合中，两稿发缘均无自交、未压到眼形或睫毛。默认姿势下仅计刘海遮挡，远眉露出面积保持 50.25，近眉从 70.31 增至 85.73 平方单位。眼形没动，近侧上睑和褶线的一部分随额发深度裁切。

阴影使用脸部填色支撑，沿眼眶连线平行方向形成硬边，位置取眼线向上 0.4 个头部半径。没有新增遮挡层。两组明暗对照的 SVG 路径均只有脸部填色变化。浏览器渲染中下颌附近还出现了单通道差 1 的细小变化，检查路径未见脸型改变。

三份整图盲评仍指出头发厚、脸较正、衣身和裙摆僵硬。对脸和眼睛大小的描述彼此矛盾。三个局部读者均认为右图更正面，眼型更圆，不能稳定选优。一人把只改肤色的粉楔读成断层，一人略偏好连续的宽刘海。不同颜色下同一发型也被认成不同分束。没有证据表明只改分缝能解决朝向问题。

## 一个眼形变换如何改变两眼的方向

以眼眶中心为原点，旧稿把相同的局部坐标传给两边的眼形函数。远眼窄、内收更强，外眼角向上抬的方向又相反。瞳孔虽然在两张局部图中位置相同，投影到脸上时偏移不同。以下用瞳孔局部水平直径两端的投影中点测量。横轴向右、纵轴向下。

|构造|两眼眶之差|远瞳孔相对眼眶|近瞳孔相对眼眶|两瞳孔之差|
|---|---|---|---|---|
|templelight|92.44，1.61|−5.85，−0.87|−18.27，4.40|80.01，6.88|
|pairmark、pairiris|92.44，1.61|−5.85，−0.87|−5.85，−0.87|92.44，1.61|
|pairroll|92.40，−3.23|−5.88，−0.57|−5.88，−0.57|92.40，−3.23|

先在参考上用三个绿色阈值定位瞳孔，横距为 95.5–95.9，近眼比远眼高 2–4.5。原稿同样方法横距为 79.9–80.1，近眼低 6.7–7。未加线的完整场景按可见面计算，原稿两瞳孔面积重心之差为 79.98、6.89。颜色重心只用于交叉检查方向，不能直接决定眼形或精确视线。

### 为什么用远眼决定偏移

初稿以头部尺度和转角为双眼指定统一偏移。twinaxis 和 twinnod 同步移动虹膜，分别采用平视和随低头上移的眼内位置。默认角度远侧虹膜有 25 和 12 个采样点落在眼白之外。pairlevel 和 pairnod 固定虹膜只移动瞳孔与反光，远侧反光仍有 18 和 27 个点越界。四稿都在结构检查时淘汰，保留生成方式，不进入渲染。

改由较窄的远眼给出已有的可行位移。先去掉头部侧倾，换到眼眶坐标。近眼的纵向形变是二次函数，反解后再扣除横向内收。此法保证同一姿势下两个标记中心共享平面位移。它是风格化眼睛的构图约束，不能据此推断真实双眼的辐辏角。

- pairmark 只挪近侧瞳孔与反光。瞳孔从虹膜中心左侧移到了右侧，横差约 +2.08。
- pairiris 让虹膜跟随瞳孔，保持瞳孔处于虹膜左侧。横差约 −10.26。近虹膜被眼睑和睫毛遮挡的面积从 38.50 增至 153.53。投影形变使完整虹膜面积也发生变化。
- pairroll 从已检查的侧倾姿势里选用 −2°，让近眼略高。头部、面部和依赖它们的发束一起动，不能把读图差异都归给眼球。

九组姿势下两眼的投影偏移相同。逐部件对照确认 pairmark 只移动了近眼两个标记，pairiris 另移动两层近虹膜。后者同时改变了深度裁切输出中的眼白和脸部底色路径，不能由输出路径变化倒推脸型也变了。pairroll 的变化还延伸到风吹发束。六组检查包的第一处提示都在肩袖附近，第二处落在青裙上，第三处在裙层交界，都不能直接验证眼神。另核对原尺寸及二倍局部对照。

两位局部读者以相反顺序看四稿。一位略偏好 pairroll 的眼型，另一位倾向旧稿的目光，两人均无法明确选优。只看 pairiris 的读者觉得近似直视，略偏左。只看 pairroll 的读者说朝左下，也保留向前看的可能。三份整图评审仍指出发束、脸部、衣身与坐姿差距。保留 pairroll 作为有方向依据的研究对照，不能据此认定视线或表情成立。下一步检查眼角和睫毛本身的方向，分离眼裂的倾斜与虹膜位置。

## 构建记录

六份新稿各用无参考目录构建，各通过 11 项测试，每稿两次检查的全尺寸图逐字节一致。指标只用于发现破损。未通过整图门槛，基线不动。

|稿|边缘 F1|颜色距离|全尺寸 PNG SHA-256|
|---|---:|---:|---|
|browfan|0.284|45.9|866d97e4ef4f7b7ce8b709675403b6009f23c94d7baf7a869ac70bf1cff3d242|
|browrose|0.282|45.9|e658d53fe2b0e8afef74a8e6d728413681786e7d9325b105e0eb90e0732ff932|
|browboth|0.284|45.8|876dc53cc18339ab2f4216f8ab72cccd1be82be86fa3de1972515ab1d4f38293|
|pairmark|0.283|45.9|0942faaee30f3283c3cd80cceb87020dfc43688debb1950ad334259f679181f7|
|pairiris|0.286|45.8|4e9988ca6c78c03b4f4aecf43cca8f20b69d7ae51fde1ca0a0d42f3241df5c0d|
|pairroll|0.286|45.8|286a057ae16bf89eba6364f2fef95cdd09e1d282b4571c3d3fe1f401cec162b3|

## 复验

从仓库根目录执行。生成器和几何检查只用隔离构建。参考色点测量和局部对照在外部运行。

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-brow
py=$PWD/.venv/bin/python
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/brow.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in templelight browfan browrose browboth twinaxis twinnod pairlevel pairnod pairmark pairiris pairroll; do
  x=$r/$v
  bash "$d/replay.sh" "$x" "$v" --prepare-only
  (
    export PYTHONPATH=$x/$p:$x
    case "$v" in
      templelight|brow*)
        "$py" -B "$w/sections.py"
        "$py" -B "$w/sweep.py" "$r/templelight/$p/source/full/figure.py" ;;
      twin*|pairlevel|pairnod) "$py" -B "$w/axis.py" --reject ;;
      pair*)
        "$py" -B "$w/axis.py" --shared
        "$py" -B "$w/../2026-12-16-look/probe.py" ;;
    esac
    if [[ $v == templelight ]]; then "$py" -B "$w/axis.py"; fi
    case "$v" in twin*|pairlevel|pairnod) exit 0 ;; esac
    "$py" -B "$w/pupils.py"
  )
  case "$v" in twin*|pairlevel|pairnod) continue ;; esac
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
  scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 520,100,360,330 --zoom 2 -o "$x/detail.png"
done
PYTHONPATH=$r/templelight/$p:$r/templelight "$py" -B "$w/fixed.py" "$r"/{pairmark,pairiris}/"$p/source/full/figure.py"
"$py" -B "$w/contrast.py" "$r"/{templelight,browfan,browrose,browboth}
"$py" -B "$w/contrast.py" --gaze "$r"/{templelight,pairmark,pairiris,pairroll}
for img in image.jpg "$r/templelight/check1/draft-fullres.png"; do "$py" -B "$w/landmarks.py" "$img"; done
```
