# 肩线后移，手还能落在髋侧吗？

[胸廓试验](../2026-12-24-rib/README.md)中，两位读者仍觉得上身偏正。保留 sternum 的膝面、骨盆、手和头部，试着让肩相对腰向画面右侧退半个领座宽度。以两袖山中点到衣身底边中点的连线量倾斜，在原来的 31° 转身下，偏离竖直的角度从约 14.1° 增至 20.2°。这条线只描述衣身，不能代替读者对动作的判断。

## 先分清平移和摆臂

lean 移动领座，两肩、结带和袖口跟随，脖子从下颌接到新的领座，手腕仍由髋侧布面确定。肘腕之间的投影距离因此增大。转身到 34°、35°、36° 时，衣身与远袖分别有 11、12、13 对三角面相穿。此版只作反例。

swing 让上臂绕肩向膝侧摆。摆角取肩移量与躯干长度之比的反正切，暂按胸廓半宽的 2.25 倍估计躯干长度。最初按活动腰带算角度，改动髋部就会改变袖子的支持平面，连带改变肩点深度，未通过髋部独立性检查。改用躯干尺度后通过。摆臂保持肩到袖口的投影距离，没约束前臂三维骨长。

|31° 时|袖口内的臂根|肘|腕|肘腕投影距离|
|---|---|---|---|---:|
|sternum|(888.7,638.7)|(913.6,690.4)|(808.4,835.7)|179.4|
|lean|(915.7,638.7)|(940.6,690.4)|(808.4,835.7)|196.4|
|swing|(894.5,643.6)|(919.4,695.3)|(808.4,835.7)|179.0|

两版均有 7 个共用下颌顶点，领口探针未见空隙。腕部与手掌共边，九种髋部扰动下手指仍有露有藏。26° 至 36° 逐度检查，swing 的衣身未检出与其他部件横穿，袖口与袖山连接保持。两版的浅裙、深裙和手掌网格在每个转角都与撤回肩移量的对照相同。

## 门襟为何断成三段？

肩后移时结带跟随，门襟上端和下端移动量不同。旧实验的单段可见断言失败。保留旧入口的单段检查，新姿态才逐段归因。swing 在 11 个转角均露出三段。只保留结带作遮挡物，两处段间缺口都仍被它覆盖。反过来去掉结带，36° 时远袖还压住门襟四个采样点，再去掉远袖才恢复一整段。此处仅在核验中切换遮挡物，实际绘画不手裁。

## 读图与局限

一名身体对照读者略偏好 lean 的斜势，把握很低。另两位新读者按相反顺序比较 sternum 和 swing，均无法判断哪个更接近参考，仍觉得上衣偏正。两次无提示整图盲读指出手臂和衣裙层次、脸和头发仍有明显差距。自动方窗逐一核对，分别覆盖袖山与发束及帽檐、深裙与衬裙、深裙与前片。第二窗出现的暖色不能作为露腿证据。原图在画面右侧能沿袖口追到前臂、手腕和深裙交界，未证实还有一只手从领结横跨膝面。

|稿|11 项测试秒数|边缘 F1|色距|覆盖|两次一致的全尺寸 PNG SHA-256|
|---|---:|---:|---:|---:|---|
|lean|206.345|0.254|48.8|0.666|bf7112100b701c1069a0c649968066755b5ac0c61510133a130db63adf867ff5|
|swing|229.576|0.264|48.2|0.670|2916cecc7d3e46e18632b8248f3752d47d73f191df7924ec077692edc671e025|

## 腰侧空隙里有什么？

[髋侧研究](../2026-12-16-flank/README.md)量过手臂与裙子的横向间距。两者投影分离并不说明能看见背景。原图 y≈650–750，腰与前臂之间出现有上缘、外缘和短内线的蓝绿色面，颜色区别于相邻薄荷色背景。以 x=780、800、820、840 和 y=650 到 750 每隔 25 的交点为探针，swing 场景三角面均未覆盖这 20 个点。[后续复核](../2026-12-24-sash/README.md)发现其中 16 点由背景波峰着色。它们只是检查区域的样本，不能当作目标边界。是否属于腰后结饰、裙层翻面或独立背景要靠轮廓终止处与两侧对应关系辨认。保留 sternum 和 swing，不据此改基线。

## 复现

从工作树根目录运行。构建目录不含参考图。lean 需能再次检出远袖相穿。

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-lean
r=$(mktemp -d "$PWD/.tmp/lean.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in lean swing; do
    x=$r/$v
    bash "$d/replay.sh" "$x" "$v"
    args=()
    if [[ $v == lean ]]; then args+=(--negative); fi
    (export PYTHONPATH="$x/$p:$x"
     .venv/bin/python -B "$w/pose.py" "${args[@]}"
     .venv/bin/python -B "$w/window.py"
     .venv/bin/python -B docs/evidence/2026-12-24-blousing/proof.py --continuous
     .venv/bin/python -B docs/evidence/2026-12-16-grasp/support.py --strict)
    for i in 1 2; do
        scripts/draw check "$x/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$x/check$i"
    done
    cmp "$x"/check{1,2}/draft-fullres.png
    sha256sum "$x/check1/draft-fullres.png"
    .venv/bin/python -B "$d/bundle.py" "$x/check1" "$x/$p/artwork.svg" --joined
    scripts/draw compare image.jpg "$x/check1/draft-fullres.png" --region 0,360,1024,664 --zoom 1 -o "$x/body.png"
done
```
