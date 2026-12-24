# 发丝越过袖口，肘部还能连起来吗？

[前后遮挡研究](../2026-12-24-lockdepth/README.md)的 longarc 让发束躲到袖后，手臂外缘恢复连续，但也失去了袖口前面的发丝。此次沿用 threadseat 的前景深度。保持根部、发梢、发根切向、宽度规律和所有其他表面不变。检验自由飘动和随袖口转向能否同时满足两个条件。

- gust 把三次曲线的第二个控制柄向外推一个头部半径。它改变风吹的方向，不跟随胸廓。
- cuffguide 让发束最窄处经过袖口下缘靠外侧的位置，离外角为边长的十六分之一。用三次曲线中点权重 1、3、3、1 反求第二个控制柄。这个关系只约束投影，不代表头发与袖子物理接触。

## 深度和露出范围

在完整场景中只移除细发，比较前后可见面积。下表为默认 31° 时被这束发遮住的平方画面单位。负间隙表示两条线的笔迹相交，不能从数值反推出重叠长度。

|稿|袖身|袖口|右臂|掌面|臂缘可见段|笔迹间隙|
|---|---:|---:|---:|---:|---:|---:|
|threadseat|2054.78|95.33|222.96|0|2|−1.73|
|gust|2300.18|108.79|64.10|0|2|−1.73|
|cuffguide|2290.42|96.33|0|0|1|5.10|

从臂缘首次露出到腕部，计算折线与两条发缘之间最短距离，扣除两侧笔宽之半。计算包含隐藏发缘，是保守下界。26° 到 36° 逐度检查，两份新稿均未检出发束穿插或共面重叠。只有 cuffguide 在这 11 个角度下始终保留袖口交叠、右臂零遮盖和连续臂缘。九组髋位检查也保留了腕、掌和小指的连接。未检验范围外的姿势。

## 哪些变化能读出来

两位读者按相反顺序看肩到手的四稿对照，均难以排序。一位看到上臂从袖口伸出再折向左下，另一位把腕部读作肘部。两次整图评审都指出下半身层次和发束细节不足，两人对脸的大小判断相反。两个检查包的裁片左上角相同，(800,416) 是肩袖、衣身和发束，(416,896) 全是深裙网格，暖色来自前景，(608,896) 为裙层与内衬。不得从粉色区域推断缺腿。

两人单看 cuffguide 都读成坐姿，看到了袖口与肢体的连接。一人不能确定末端身份，另一人倾向手指但仍觉得可能看成腿。这些诊断用到了带有变体名的目录，手臂问题可能受到名称和提问提示。另用不含部位名的相同图像做整图核验。保留 cuffguide 作为结构对照，不能据此声称读者偏爱该稿。

## 手臂与裙面的次序

在近臂和掌指所在的投影范围，保留所有相交候选，分别移除裙层、近臂、手掌、手指和整个近侧肢体，重新求可见面。去掉布面后，前臂多露出 63.87，手掌多露出 450.38，拇指多露出 376.96。反向移除肢体，没有裙层多露出超过 0.01 平方单位。读者看见肢体伸出裙边，不能证明它挡住了裙面。当前空间次序与量表 E4、E6 要求手臂和手在裙前的关系不符。

[掌面研究](../2026-12-24-palm/README.md)为收住指端让腕退到了裙后。下一次从[绕边抓握](../2026-12-16-grasp/README.md)的腕在前、指向后弯出发，保留新发束，验证指根绕过布边时的真实深度。不能把整只手硬提到裙前。

## 告警与复核

|稿|边缘 F1|色距|覆盖率|整图 PNG SHA256 前缀|
|---|---:|---:|---:|---|
|threadseat（沿用 seatloft）|.278|46.4|.683|55f185175e84|
|longarc（沿用）|.280|45.9|.683|9214076fdf9d|
|gust|.285|46.1|.685|946aa8df5cac|
|cuffguide|.281|46.1|.684|45dae8366206|

两稿各两次检查整图逐字节一致。项目虚拟环境无 open_clip、torch，次要相似度告警不可用。

中性目录 p781 的整图与 cuffguide 相同，SHA256 为 45dae8366206225da3e64553d6d62064a767ef99bbdde08a1d90e317508a1c1a。原图为 image.jpg。第一组读者分别把左侧薄荷色连通面的右端估为 819、780、770。sight.py 沿用历史 m4e 色域，在原图上独立核实，容差 20、25、30 时最右像素是 x=717，仅在 y=383 至 385；容差 15 时止于 603。右侧另有不相连的同色块。第一组无法形成通过核验的成对评分，计作未运行。

第二组明确要求区分独立同色块，读者仍估为 610–620 和 780。两人均认出坐姿和左下粉色折带，但无法通过全部三项核验。正式六轴评审仍记作未运行，不采用分数。以后应让评审在给出颜色后实测连通范围，保留原核验标准。

## 从根目录复现

```bash
set -e
p=.scratch/35-r1-articulated-study/evidence/A-full-figure-v2
d=docs/evidence/2026-12-16-return
w=docs/evidence/2026-12-24-sleevewind
py=$PWD/.venv/bin/python
mkdir -p .tmp
r=$(mktemp -d "$PWD/.tmp/sleevewind.XXXXXX")
export CHROME_HEADLESS_SHELL=$(echo ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome)
for v in threadseat longarc gust cuffguide; do
  x=$r/$v
  bash "$d/replay.sh" "$x" "$v" --prepare-only
  (
    export PYTHONPATH=$x/$p:$x
    "$py" -B "$w/../2026-12-24-tips/turn.py"
    "$py" -B "$w/../2026-12-24-lockdepth/contact.py"
    "$py" -B "$w/../2026-12-24-lockdepth/route.py"
    if [[ $v == cuffguide ]]; then
      "$py" -B "$w/clearance.py" --guide
      "$py" -B "$w/overlap.py"
      "$py" -B "$w/../2026-12-24-palm/contact.py"
    else
      "$py" -B "$w/clearance.py"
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
"$py" -B "$w/plates.py" "$r"/{threadseat,longarc,gust,cuffguide}
"$py" -B "$w/sight.py"
```
