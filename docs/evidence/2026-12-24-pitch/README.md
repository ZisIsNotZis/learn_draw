# 低头与鬓发的空隙

[眼部实验](../2026-12-24-orbit/README.md)里，两位读者略偏好 hinge，仍觉得头部过正。分开问两件事。保持眼神和画面机位，单靠低头能否看出俯视？保持低头姿态，远侧鬓角能否露出原画中可见的背景？

## 绕双耳连线低头

nod 在头部局部坐标中先俯仰 9°，再横转和侧倾。以双耳连线为转轴，眼眶中心、下巴、鼻梁、鼻尖、鬓发控制点都随之投影。脸颊的切点在圆形支撑上滑动，反转俯仰变换求对应的局部经纬。这里近似保持两侧切点在屏幕上的位置。深度仍沿用各部件原有分层。帽子保持[先前由檐口反求的姿态](../2026-12-16-brim/README.md)，后发挂在内圈。没有建立刚性跟随头骨的帽体或完整三维头模。

按固定纬度转脸时，远睫毛越过脸边。让发尖完全跟随鼻梁，又会遮住近眼。现用眼眶前突量决定眉骨高度，保留鼻梁的横向位置。此处也改变了发尖投影，因此与 hinge 的读图差异不能全归因于头部俯仰。眼部局部形状保持，nodaxis 另将局部纵轴一同转动，在 29°、32° 横转且侧倾 −2° 时，远侧睫毛分别有 4、1 个顶点越过脸边。只保留这个反例的构造和检查，不出图。

|俯仰|鼻尖|下巴|鼻尖到下巴的纵向距离|
|---|---|---|---:|
|0°|(659.4,317.8)|(686.4,379.1)|61.3|
|4.5°|(661.2,323.2)|(690.7,380.2)|57.0|
|9°|(663.3,328.2)|(695.1,380.6)|52.4|

九组横转与侧倾下，检查眼形包含、眉睫支承、鬓发根、下颌和脖子共边。默认姿态的脖子与脸共用七个顶点，领口探针没有露空。两位新读者按相反顺序比较 hinge 和 nod。一位略偏好 nod 的低垂感，另一位觉得 hinge 的视线稍偏左，均难以明确排序。整图读者仍觉得脸朝前、头发厚重。

## 谁挡住了远侧鬓角？

nod 第三处自动局部窗实际从 (480,224) 开始，边长 128。覆盖后发、远侧发束、卷梢、鬓发和少量刘海与帽檐，未到达脸面。原画在发钩与脸侧发束之间露出檐底和背景。旧稿让后发和主发束一起向外鼓起，仅收窄一条鬓发无法恢复缝隙。

cleft 将后发收向下颌，把变化逐列减至近侧发根处的零。整片同移会翻转近侧阴面，过快收束又会翻转后发。保留原分叉位置，按距分叉的列数分配收束量，主发束从颊边出发接到风中的长发，较细的弯钩向外分出。检查发束共边、朝向、自交和横穿，另将帽子滚转和倾角各扰动 −2°、0°、2° 交叉组合，九组均通过帽体与发根检查。

在画面 x=550 至 610 每隔 5 个单位检查是否有场景表面遮住背景。y=265、285、305 的三条截线上，nod 均无空点，cleft 分别有 3、5、7 个。抽样不能证明轮廓与原图一致。两稿的虹膜、瞳孔、高光和近眼眼白路径完全相同。远眼眼白被主发束多盖住 1.8773 平方单位，占原开口约 0.17%。这是可见路径变化，不代表眼球移动。

一位局部读者偏好 cleft 的松散发钩，另一位偏好 nod 的层次，并认为两眼透视有变化。后一点未得到路径对照支持。两次整图盲读仍指出头发缺少分束、衣裙层次和手部连接不足。两稿第一窗均为右袖、帽檐和发束，第二窗为深裙及衬裙。cleft 第三窗在深裙与浅裙交界，不能由暖色推断那里应露腿。两稿各通过 11 项测试，用时分别为 190.490、175.288 秒。两稿仅作研究对照，不更换基线。

|版本|边缘 F1|色距|覆盖|两次一致的全尺寸 PNG SHA-256|
|---|---:|---:|---:|---|
|nod|0.266|48.4|0.671|c673b627ff477769a15ad4dc1fde8f4b8324f9c403822644d0992ea09ab1efec|
|cleft|0.272|47.3|0.669|c78885769c3b1be32aea982adec586c5cdf0614920603478ea59da30d16a5efe|

## 复现

在工作树根目录执行。每版在不含参考图的隔离目录构建，外部再做整图检查。脚本整理了眼部到头部的分支选择，四个入口重放后的 figure.py 与实验源码逐字节相同。

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-pitch
r=$(mktemp -d "$PWD/.tmp/pitch.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in hinge nod cleft; do
    x=$r/$v
    bash "$d/replay.sh" "$x" "$v"
    (export PYTHONPATH="$x/$p:$x"
     .venv/bin/python -B docs/evidence/2026-12-24-orbit/support.py --strict
     if [[ $v != hinge ]]; then
         .venv/bin/python -B "$w/joints.py"
         .venv/bin/python -B "$w/eye.py"
         .venv/bin/python -B docs/evidence/2026-12-16-skull/angles.py
     fi
     if [[ $v == cleft ]]; then
         .venv/bin/python -B docs/evidence/2026-12-16-brim/branch.py --strict
     fi)
    for i in 1 2; do
        scripts/draw check "$x/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$x/check$i"
    done
    cmp "$x"/check{1,2}/draft-fullres.png
    sha256sum "$x/check1/draft-fullres.png"
    .venv/bin/python -B "$d/bundle.py" "$x/check1" "$x/$p/artwork.svg" --joined
    scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 520,130,360,330 --zoom 2 -o "$x/eyes.png"
done
.venv/bin/python -B "$w/compare.py" "$r"/{hinge,nod,cleft}/"$p/artwork.svg"
# 负对照只装配源文件。
x=$r/nodaxis
bash -c "$(sed '/^cd "\$out"$/,$d' "$d/replay.sh")" "$d/replay.sh" "$x" nodaxis
PYTHONPATH="$x/$p:$x" .venv/bin/python -B docs/evidence/2026-12-24-orbit/support.py
```
