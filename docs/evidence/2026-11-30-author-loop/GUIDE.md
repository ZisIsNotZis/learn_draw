# 立体小草图：搭部件、改姿态、取回一版 / Small 3D studies

`draw assemble` 用 YAML 搭刚性部件，输出可直接打开的 SVG。它适合先画桌面小物、开合板、盒中物，不适合曲面、软物、透明材质或复杂接触。**这不是展览里的作品，也不是物理模拟器。** 箱底能否托住工具由作者摆放、读图确认；只有投影和遮挡由工具计算。

`draw assemble` builds rigid parts from YAML into a viewable SVG. It is for small box-built studies, not a general 3D or physics tool. Both first and revised drafts come from the editable YAML, not from touching the SVG.

![桌面的绿色招牌绕横杆降低后，牌面与两条浅色标记一起转动。](desk-sign.png)

## 试一遍 / Try it

从仓库根目录运行。安装环境见[仓库首页](../../../README.md#quick-start)。命令只使用 `.tmp/` 内的新目录，Git 取回不会覆盖正在编辑的草图。

From the repo root, with the project's Python environment set up:

```sh
mkdir -p .tmp
work=$(mktemp -d .tmp/assemble.XXXXXX)
cp docs/evidence/2026-11-30-author-loop/desk-sign.yaml "$work/study.yaml"
scripts/draw assemble "$work/study.yaml" -o "$work/before.svg"

git init -q --template= "$work"
git -C "$work" add -- study.yaml
git -C "$work" -c user.name=Sketch -c user.email=sketch@example.invalid \
  -c commit.gpgsign=false -c core.hooksPath=.git/hooks commit -qm 'Before tipping the sign'
git -C "$work" -c tag.gpgSign=false tag before
```

用浏览器打开 `before.svg`。招牌底边靠横杆，但牌面有点直；编辑 `study.yaml`，把 `sign.tip` 从 `62` 改成 `48`。只改一个角度，底边仍固定，牌面和两条标记一起转动。SVG 不用手改。要取回原版，把 Git 里的 YAML 导出到另一个文件再构建：

Open `before.svg` in a browser. To lower the sign from upright, edit only `sign.tip` in `study.yaml`, from `62` to `48`. The sign and its marks move together around the same bottom edge. Export the old YAML to a different file and build it again:

```sh
scripts/draw assemble "$work/study.yaml" -o "$work/after.svg"
git -C "$work" show before:study.yaml > "$work/restored.yaml"
scripts/draw assemble "$work/restored.yaml" -o "$work/restored.svg"
cmp "$work/before.svg" "$work/restored.svg"
```

`cmp` 无输出即 SVG 字节相同，当前 `study.yaml` 不受影响。想交给别人读图，可直接交 SVG；也可用原有 `draw check` 输出 PNG 和读图清单，如下（后者需要首页所述的 headless Chrome；不加 `--ref`）：

`cmp` should be silent. The edited YAML stays put. Share the SVG, or generate the usual review bundle with headless Chrome configured as described in the main README:

```sh
scripts/draw check "$work/after.svg" --outdir "$work/review"
```

## 不用先算铰角 / Compare hinge poses by eye

如果反馈是「再盖住纸边一点」，不必先把屏幕像素换算成角度。保持原 YAML，在同一机位并排看几档 `tip`（指定一个已有部件及 2–5 个角度，按输入顺序排列）：

To revise a pose by eye, compare 2–5 tip angles for one named part without editing the source:

```sh
scripts/draw assemble "$work/study.yaml" --compare-tip sign 62 54 48 40 -o "$work/poses.svg"
```

直接用浏览器打开 `poses.svg`，先选大致角度，需要时再看一组更密的档位。对照图不是作品：选好后只改 `study.yaml` 里对应部件的 `tip`，用不带 `--compare-tip` 的命令出正式 SVG。各格保留原机位与画框，相关子部件照常跟转；工具算遮挡，不决定哪档好，也不检测接触。

Open `poses.svg` in a browser; if needed, try a narrower set. Copy the chosen angle into the part’s `tip` and build the drawing normally without the option. The comparison keeps the original camera and framing, and children inherit the rotation. It does not pick a pose or check physical contact.

[看订书机的五档对照、独立盲读和版本取回 / See a stapler pose comparison, blind read, and replay](../2026-11-30-stapler/README.md).

## 自己搭一个 / Build your own

| 字段 / Field | 含义 / Meaning |
|---|---|
| `frame: [w, h]`, `background` | 画布像素长宽，和可选的引号内 `'#rrggbb'` 背景 / pixel dimensions and optional background color. |
| `camera: {origin: [px, py], scale: 3, yaw: 26, pitch: 29}` | 世界原点的屏幕位置；`scale` 是像素/场景单位；角度单位为度。`yaw: 0` 时从 +Y 看，+X 朝右；`pitch: 0` 平视，`90` 从正上方看。/ Screen position of the world origin, pixels per unit, and angles in degrees (yaw zero looks from +Y, pitch from level to overhead). |
| `parts` | 命名映射。`parent` 可指向**上面已声明**的部件；`at: [x, y, z]` 是相对父部件的平移，不写则为 `[0,0,0]`。局部 `z` 向上。/ Named map; optional `parent` must be declared above. `at` places the local origin in parent coordinates, with +Z up. |
| 部件的 `tip`、`turn` / Part angles | 先绕自身原点的 X 轴抬起（`tip` 正角把 +Y 转向 +Z），再绕 Z 轴转向（`turn` 正角把 +X 转向 +Y）；最后平移并继承父部件的姿态。/ Rotate around the local origin (X tip, then Z turn), translate, and inherit parent's pose. |
| `boxes: {name: {at: [x,y,z], size: [w,d,h], fill: '#rrggbb'}}` | 每组至少一个命名长方体；`at` 是局部最小角（不写则为原点），尺寸须正，`fill` 用引号。每块可另设 `turn`，绕该块的 `at` 转。/ One or more named boxes per part, positive dimensions and a quoted fill. Optional `turn` rotates a box around its own `at`. |

每幅最多 64 块；给部件、各块起描述性的名字，YAML 注释写构造意图。盒腔用底板加四块薄壁，不要用深色平面伪装空腔。若要一组一起移动，把它们放在同一部件的 `boxes`；若要以一条边为铰链，把部件的 `at` 放在铰链位置，再让板块从局部原点的那条轴线伸出。工具计算不透明面可见性；没有手写裁切、层序、任意路径、材质光照或碰撞约束。这个 YAML 不是 `draw check` 直接接收的旧版关系 spec：先 `assemble`，再检查生成的 SVG。名称如 `on`、`off` 会被 YAML 当成布尔值：请避开，或在定义与 `parent` 引用处都加引号。输出请用普通文件名，不要用符号链接。

Use at most 64 boxes and name each for its role. Build an open tray from a floor and four thin walls, not a dark painted hole. To move pieces together put them in one part; to make a hinge place the part origin on the axis, then extend the panel from that edge. Visibility comes from the opaque-depth solver; there is no collision/support validation or hand-authored clip. Build this YAML with `assemble` first, then pass the SVG (not the YAML) to `check`. Avoid names like `on` and `off`, or quote them both in definitions and parent references. Use a regular output path, not a symbolic link.

[看工具箱的两次独立试画、改稿和取回证据 / See the independent toolbox trials](README.md)

[看一幅，换一题，改一处 / Try a technique on a new subject](../2026-11-30-transfer/TRY.md).
