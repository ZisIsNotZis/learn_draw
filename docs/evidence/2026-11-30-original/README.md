# 暮前浇水

![一幅暖色插画：人物蹲在地上，提着蓝色水壶往右侧盆栽的土里浇水。](artwork.png)

[打开原尺寸 SVG](artwork.svg) · [两轮独立读图](READERS.md) · [复现回执](replay.txt)

这是一张为 R4「原创」方向新画的独立小品，不是整组作品的验收，也没有改变 R1a 的暂停状态。画面从一个动作出发：**蹲下，把水送到盆里的土上。** 不使用参考图、描图点、照片贴图或图像生成服务；画面全部由具名的 SVG 构造生成。

## 构造怎样接过去

- **人和壶：** 复用 [`scripts/articulated_construction.py`](../../../scripts/articulated_construction.py) 的两段关节求解。倾斜的壶先给出提手位置，再据此求出提壶臂的肘、腕和掌；另一臂以膝上的支点为目标。裤腿把膝关节前后两段用切线圆弧接起来，鞋从踝点生成。把这个方法用在新动作上，而不是移用坐姿的轮廓。
- **壶和植物：** 壶身、把手和壶嘴共用一个倾斜坐标系；水线从喷头出发，用下坠弧线落向土面的湿斑。叶柄随茎生长，叶片由同一个轮廓规则展开。首版读图发现低叶挡在水路上，改的是叶柄的生长方向，不是给水线做手画遮罩。
- **深度和上色：** 复用 [`scripts/vector_visibility.py`](../../../scripts/vector_visibility.py) 对三角片求可见范围；袖口、布褶和叶脉等细节再裁到各自可见区域。构建会拒绝自交轮廓，核对六处投影接触点是否落在双方轮廓内，并检查应在前面的区域是否确实遮住另一方。[构造清单](construction.json) 记有这些点、关节坐标、1,545 个三角面和 74 个可见区域。这是平面支撑片的空间构造，不是实体碰撞或流体模拟。

## 离线重建

从仓库根目录执行，需要 Python 3.11 或更新版本，不需要 Git 对象、虚拟环境或安装 Python 包：

```sh
PKG="$PWD/docs/evidence/2026-11-30-original"
mkdir -p .tmp
OUT=$(mktemp -d "$PWD/.tmp/original.XXXXXX")
python3 -I -B "$PKG/build.py" --out "$OUT"
python3 "$PKG/verify.py" --scratch "$OUT"
```

构建输出 `artwork.svg` 与 `construction.json`。验收脚本把三个源文件复制到空目录，从那里运行；一次隔离运行、两次不同哈希种子运行，三个结果都须与随包文件逐字节一致。脚本路径和暂存目录用绝对路径传入后，可以从别处运行。这个检查证明重建不依赖参考图、仓库或当前路径，不是针对不可信 Python 的沙箱。

要在有系统 librsvg、cairo、GLib 的机器上把重建结果栅格化，可运行下面的可选命令。PNG 不参与逐字节验收，不承诺不同渲染器的抗锯齿结果相同。用完可清理上面命令创建的 `$OUT`。

```sh
python3 "$PKG/render_png.py" "$OUT/artwork.svg" "$OUT/artwork.png" 960 680
```
