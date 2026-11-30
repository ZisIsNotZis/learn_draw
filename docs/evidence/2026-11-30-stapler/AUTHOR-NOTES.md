# 桌面订书机 · 首稿作者记录

- `before.yaml` 是从空白写的；只读了仓库 README 的相关入口和 GUIDE，没看求解器或旧作 YAML，也没改 SVG。`before`（`4ccdb732b5d6c1b3875968be86187074b5358971`）只冻结 YAML。
- 构图想让三种形状先于细节被读到：珊瑚色上臂抬起，深青薄底座沿同一轴向延伸，暖白纸叠从浅灰砧板上向右铺开。后支耳及小银轴固定，上臂的 local X 走轴中心；钢条、刀头、壳和压纹都在这一部件上。冻稿前仅在同机位临时副本把 `upper_arm.tip` 从 19° 降到 7°：底座和纸不动，刀头落向纸角，后银轴没动。
- 第一个机位 `origin: [300, 251], scale: 5.2, yaw: -34, pitch: 32` 编译成功，但结果主体扎在左边，纸的近角被底边裁掉，右侧空得多。文档的零度约定够我开画，却没让我在写第一组数时就预见这组长宽的投影范围；先翻到 `yaw: 26`，按各角大概估计横向范围，再直接看 PNG 调 `origin`。第二张没裁切，但主体上缘仅约 14 px、下缘空了 122 px，最后只把 `origin` 的 y 增加 54 px。这里最有用的是每次生成全图看具体哪里被裁，不是猜三个角度。
- 我不想让整张硬纸离开桌面平飘，又要让纸角搭在薄砧上。手算以砧前缘 `y=40, z=4.3` 与纸近边 `z≈0` 为两点，纸深 57、起点 `y=30.7`，得 `tip: -5.17` 与起点 `z=5.143`（最低一页近边 `5.143 - 57*sin(5.17°) ≈ 0.006`）。铰点也是手摆：轴块中心 `y=-27.6, z=8.5` 用同样的数作上臂原点，砧板范围 `y=28..40` 去接上臂放下时的刀头中心 `y≈35.35`。这些是手算和读图的摆放，不是碰撞检测；没有验证完全压合时的接触。
- `check` 的默认搜索先报 `renderer not found`，本地没有可用的 Playwright 默认 shell。离线找到已有的 Chrome 缓存，按 README 设 `CHROME_HEADLESS_SHELL` 后原命令成功，无需安装或换渲染器。另一个只发生在这个工作区的失败：直接把越出作者目录的 `../../scripts/draw` 当受管可执行文件被拒；用 `bash ../../scripts/draw` 调同一个仓库入口即可。
- 对首稿的自评：三块大色形和后轴读得出来。前口边界没有后轴清楚：纸遮住部分砧板，19° 时刀头与纸角之间一段空隙得靠位置对应来读。深青面上还看得到几条细浅痕；没有追查其成因。

## 重建

从作者目录 `.tmp/4312-author` 执行（不是从小仓子目录）：

```sh
bash ../../scripts/draw assemble stapler-study/before.yaml -o stapler-study/before.svg
# 若默认缓存无 shell，先按 README 将 CHROME_HEADLESS_SHELL 指向本机已安装的二进制。
mkdir -p .tmp/render-config .tmp/render-cache .tmp/render-tmp
XDG_CONFIG_HOME="$PWD/.tmp/render-config" XDG_CACHE_HOME="$PWD/.tmp/render-cache" TMPDIR="$PWD/.tmp/render-tmp" \
  bash ../../scripts/draw check stapler-study/before.svg --outdir .tmp/stapler-before-review
# before.png 是上述输出 draft-fullres.png 的原样副本（760×510；未加 --ref 或标注）。
```

独立从 Git 取回（不覆盖首稿）：

```sh
git -C stapler-study show before:before.yaml > .tmp/stapler-restored.yaml
bash ../../scripts/draw assemble .tmp/stapler-restored.yaml -o .tmp/stapler-restored.svg
cmp stapler-study/before.svg .tmp/stapler-restored.svg
```

已实跑：`cmp` 无差异；交付 PNG 与 `draft-fullres.png` 也逐字节相同。

## 收到图像反馈后的手试

反馈不是「让钉子触纸」：是在图中让灰刀头挡住白纸左上轮廓一小截，让纸已经伸进钳口这件事不靠猜，同时留着上臂和底座之间的开口。纸、底座、后轴、机位和上臂各零件不动。

从 19° 首稿出发，我只在临时 YAML 改 `upper_arm.tip`。冻稿前的 7° 试件里，刀头几乎和纸边相切。角度栏本身不会告诉我还差几个像素：我拿约 65 单位的轴到刀头距离、5.1 px/单位及 32° 俯角估算，`65 × 5.1 × cos(32°) × π/180` 约是每度下移 5 px。这个量级只拿来选下两档，不能据此知道两条轮廓何时交叉、遮挡多明显。

我另存 6°、5° 两份 YAML，各跑一次 `assemble` 和 `check`，在无标注的全尺寸图上看：6° 已有一道很薄的遮挡，容易读成刚碰边；5° 的短遮挡更明确，左侧仍看得到灰砧和钳口的空隙。我没有试平移或换机位。这轮最大的来回不是改一行角度，而是把屏幕上的反馈换成三维角度，再分别建图才能判定。两档仍只是临时件；没有改动或重冻 `before`。


## 用姿态对照选定改稿

用冻结的 `before.yaml` 一次比 `2 / 5 / 8 / 12 / 19°`：贴近闭合的一端、之前看过的可用档、反馈边界两侧、以及原姿态。对照图里，19° 的刀头离纸最远，12° 仍然分开，8° 看着像擦过纸边；2° 的刀头更往白纸前面压，但钳口看起来近乎合拢。5° 挡住一小段上缘，左侧仍看得到开口和浅灰砧板。单独出 760×510 无标注图后，我选 5°。这是视觉遮挡的选择，不是物理接触结论。

五档只跑一次 `assemble` 和一次 `check`，不用先把位移估成像素来定相邻档，也没有为每档改一份 YAML、重跑一对命令或在单张图间切换。5° 在前一轮已经试过，不能说新入口替我首次找到这个角度；这次少掉的是重复试制，可以用较宽的梯级直接确认取舍。剩下要自己决定扫哪个角度范围、哪种遮挡算足够；全图缩小时 5° 和 8° 的边界容易看错，我需要看全尺寸再判断。选完仍要落到 YAML，再单独出一张给人读图。

从作者目录执行，沿用上面 `check` 的浏览器环境：

```sh
bash ../../scripts/draw assemble stapler-study/before.yaml --compare-tip upper_arm 2 5 8 12 19 -o stapler-study/poses.svg
bash ../../scripts/draw check stapler-study/poses.svg --outdir .tmp/stapler-poses-review
# poses.png 是上述 draft-fullres.png 的原样副本；角度标签来自对照图本身。

bash ../../scripts/draw assemble stapler-study/after.yaml -o stapler-study/after.svg
bash ../../scripts/draw check stapler-study/after.svg --outdir .tmp/stapler-after-review
# after.png 是上述 draft-fullres.png 的原样副本，无标注。

git -C stapler-study show after:after.yaml > .tmp/stapler-after-restored.yaml
bash ../../scripts/draw assemble .tmp/stapler-after-restored.yaml -o .tmp/stapler-after-restored.svg
cmp stapler-study/after.svg .tmp/stapler-after-restored.svg
```

小仓 `after`（`50e3b2c547fd269854d2e63b386a1decc3cb0403`）冻结 `after.yaml`。已验证：相对 `before` 内容只改 `upper_arm.tip: 19 → 5`，首稿三个文件不变，取回改稿的 SVG 与交付件逐字节一致，两个新增 PNG 与各自 `check` 输出逐字节一致。
