# 《下针》：同一根唱臂，两种姿态

| 停放：唱臂在支架上 | 下针：针尖落到盘面 |
| --- | --- |
| [![停放：唱臂在盘外，朝向右下](park.png)](park.svg) | [![下针：唱臂从右上的圆座摆向盘内](play.png)](play.svg) |

## 作者改了什么

两张画共用同一个相机、唱机与唱臂。`scene.py` 的 `local_arm()` 只画一次唱臂：配重、臂身、唱头和针都是同一个刚体的部件。`solve(state)` 的两条意图分别是：

- **`park`**：朝向支架，把臂身的下沿落到架顶脊线。
- **`play`**：沿指向外圈唱纹的方向转过去，把实际针尖降到唱片表面。`CUE_DIRECTION` 给的是方向，不是强制把针尖拉到某个 XY 点；臂长不变。

两条意图解出轴心处的水平转角与俯仰角。换姿态不用另画唱臂、屏幕坐标或裁剪线。唱纹从盘面环带生成，和臂、支架一起交给旧有的 `scripts/vector_visibility.py` 按深度裁切，再用已有 CPU 栅格入口出 PNG；背景纸纹和桌面阴影只是共用装饰，不参与这个关系。

## 本地复跑

从候选仓库根目录运行。使用本地 Python 3 + NumPy，以及系统 `librsvg-2`、`cairo`、`gobject-2.0`；不需要网络或浏览器。若依赖在虚拟环境里，把下面的 `PYTHON` 指向它的 `bin/python`。输出目录必须新建或为空，原图不会被覆盖。

```sh
set -eu
export PYTHONDONTWRITEBYTECODE=1
PYTHON=${PYTHON:-python3}
scene=.scratch/3767-needle
out=$(mktemp -d)
"$PYTHON" "$scene/scene.py" "$out"
for f in park.svg park.png play.svg play.png; do
  cmp "$scene/$f" "$out/$f"
done
printf '四件一致：%s\n' "$out"
"$PYTHON" "$scene/check.py"
```

`check.py` 核对刚体和两处接触见证点，再只改唱头的相机深度，确认成稿被裁掉的唱纹会恢复。PNG 逐字节比对只代表本机栅格环境。两位盲读者的观察和独立技术复核摘要见 [验收记录](EVIDENCE.md)。

## 这轮算什么

基于《檐下》的确切发布版 `a2e3b70c53fd7c4413366012e87157c9f9c2b886`，独立目录增量。这里只证明一个 **R2 邻接小切片**：同一刚体在两个静态姿态里换接触对象，深度可见性随几何重算。不是 R1b 人物构图的验收，也未做 R2 要求的响应变形、人体、比例变化或动作途中的碰撞；R1a 仍暂缓。静图不证明唱片转动、声音或时间顺序。
