# 左边的发梢为什么钝？

flow 的上卷和下卷在末端分别只有 0.48、0.76 宽，两边却各有 2.10 的圆头描边。下卷中段还会从分叉处的 16 鼓到 34。两种机制有不同的预言。线条吞没发色时，保持填色几何、只让墨线随截面收细即可放开末端。若读者说的厚重来自垂下的一圈轮廓，只改描边就不够。

保留 flow 对照。quill 让两支的每一岸用截面宽度的四分之一作为笔宽上限，留出发色，沿用原有中心线和深度可见段。slim 只改变下卷的蓬松量，保持中轴、起点、回转点、发梢和旧墨线。flight 同时改两者。检验四稿中不该改变的结构、端点与墨线、两支接缝与穿插，再独立读整图。若仍像粗环，不能从截面变细推断流动感已经成立。

## 两个因素

两侧笔线沿发束自身的截面扩展。横向偏移按截面方向计算，等分到与可见性判定相同的采样点。只在深度检测留下的每个可见段内分别闭合墨线，遮挡之后恢复原来位置的线宽。笔线受限时截面中间仍有四分之三的发色宽度。窄于一个显示像素的结构还会受抗锯齿影响，不能从几何余量认定肉眼能辨色。宽笔圆头换成平端也是笔线处理的一部分。

|版本|下卷最大宽度|上卷末端笔宽|下卷末端笔宽|整图诊断|
|---|---:|---:|---:|---|
|[flow](../2026-12-16-vault/README.md)|34.04|2.10|2.10|有读者认为左卷又粗又钝|
|quill|34.04|0.12|0.19|仍觉得发型和袖裙轮廓相差明显|
|slim|18.23|2.10|2.10|头和身体偏正，眼睛和衣服简化|
|flight|18.23|0.12|0.19|发束仍像粗带，坐姿偏直，领结生硬|

上卷 45 个截面，下卷 81 个。四版的中心点保留八位小数后相同，分叉处共边，发梢未动。把分叉后的隆起量减小，改变的 SVG 节点只有下卷填色和两岸。引入变宽笔线，改变的节点只有上下卷四条墨线。对应可见段的笔线两边取中点，逐点还原旧线，未发现笔线边界横穿自身。另加一个遮挡三角形时四条线都断为两段，两段的端宽和位置均从原曲线继承，三角形移到后方均恢复整段。独立复查正确顺序通过，交换两种单因素输入被拒绝。

三组新图各有一次无提示诊断。对照窗的来源和部件已核对。左上角 (96,800)、(416,896)、(608,896) 的 128 方窗分别主要是浅褶和深裙、深裙、深裙和围裙。不能用它们来推断发梢变化，也不能将前景暖色解释成外露腿部。保留 flight 作为下一轮的结构输入。可见读法未确认，停止继续缩小发束。

## 重放

在仓库根目录使用 Bash。隔离构建无参考输入，浏览器对照在外部完成。

```bash
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
n=docs/evidence/2026-12-16-quill
d=docs/evidence/2026-12-16-return
r=$(mktemp -d "$PWD/.tmp/quill.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in flow quill slim flight; do
    out=$r/$v
    bash "$d/replay.sh" "$out" "$v" || exit 1
    PYTHONPATH="$out/$p:$out" .venv/bin/python -B "$n/section.py" >"$out/sections.json"
    cmp "$r/flow/sections.json" "$out/sections.json"
    if [[ $v == quill || $v == flight ]]; then
        PYTHONPATH="$out/$p:$out" .venv/bin/python -B "$n/contact.py"
    fi
    for i in 1 2; do
        scripts/draw check "$out/$p/artwork.svg" --ref image.jpg --pane 1024 --outdir "$out/check$i"
    done
    sha256sum "$out"/check*/draft-fullres.png
    .venv/bin/python -B "$d/bundle.py" "$out/check1" "$out/$p/artwork.svg" --joined
done
.venv/bin/python -B "$n/compare.py" "$r"/{flow,quill,slim,flight}/$p/artwork.svg
PYTHONPATH="$out/$p:$out" .venv/bin/python -B "$n/../2026-12-16-hand/visibility.py"
```

下表只作破坏告警，每版两次全图渲染一致。

|版本|edge F1|色距|覆盖|SVG SHA256|全图 SHA256|
|---|---:|---:|---:|---|---|
|quill|0.255|47.7|0.689|55759fcdde4fca2bb0e9b9ce19068162b4695a6e2489e4e8ad05458e783758cc|68217771f3b818a2843597acde5aeb1a661c7511f4e1964048e4c73c3b7a2c77|
|slim|0.256|47.9|0.686|c2df2888dbed6f9bdac5d16a019a2eb053d9b8f499a5050e6c457af03a99c0da|3e3d3f636a7dffcc4cadbff1686fee41947894ac2e7b7ac0bc10b6cb929f9766|
|flight|0.256|47.8|0.686|f2ce249445783108df0f41368fcdfb777154874bb8332b95ef51057163bd9068|181b7ef21290d96a1767e011dde0818893ff465d278424c4350492528c335391|

三版各通过 11 项隔离测试，依次耗时 233.580、231.026、232.729 秒。通用测试 84/84，缺少 open_clip 和 torch，两项可选告警未运行。基线复检无变化。

## 整图复核

[独立读图记录](../../../.scratch/35-r1-articulated-study/evidence/reviews-r1c/2026-12-16-flight.md) 绑定 flight 的全图散列。两位对身份、取景与神情的判断相差两级，另一次有效读图也认为神情偏空、构图不同。诊断用六轴依次为 3、3.5、3.5、2、4、2.5。不是验收。左侧彩色发卷、右侧头发在原画也触框。帽冠填色仍在 x679–917、y54–237 范围内。关于缩小整个人物的建议与[尺度证据](../2026-12-16-axis/README.md)仍有冲突，当前腰带范围 x606–754，下巴约 y379，不支持统一缩放。

三位均未认清有手指的手。按实际三角面重查，掌面在移去裙层时面积 1482，穿裙后 660。拇指、食指和中指全部隐藏，无名指只露出 16/194，小指 107/142。腕、掌缘和小指外缘连在一起，但可见的皮肤轮廓仍像一条末端收窄的手臂。原画也遮住了指端，不能直接把整只手搬到裙前。下一步检查拇指和掌根能否绕在裙边前面，保留其余指端向后屈曲的空间，并检查指间负形、布面穿插和轮廓连读。
