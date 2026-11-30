# #4482 · 开口销整段露在前面

**这张图要回答的**：把保持件整段搬到观察侧、不穿过任何板之后，一位只看图的独立读者，
能不能说出「环往这边走不掉、是这一件挡的」。

**结果**：能。像素三条预测全部成立，两位盲读者都点名了棕色那件。**但**本片也推翻了自己
预登记里的一处归因，并且左侧止推仍然没被读成销头（见 `RESULT.md` §3–§5）。

## 怎么复验（一条命令）

```bash
git fetch origin evidence/4482-cotter-front
git checkout --detach FETCH_HEAD                 # c3c2315a，父 = 4a2e5d04
CHROME_HEADLESS_SHELL=<你的 chrome-headless-shell 路径> \
PYTHON=<含 numpy/PIL/yaml 的 python> \
bash .scratch/4482-cotter-front/verify.sh
echo "EXIT=$?"                                    # 期望 0
```

期望输出（本机原文）：

```
OK  SVG byte-identical  ff016892efde8a9a…
OK  PNG byte-identical  f7c8f6dacfd9c8fc…
OK  gates green (gate1 1 body, gate3 0 failure(s))
OK  negative control N1 red: 2 failure(s), both `lies outside the shaft`
VERIFY PASS
EXIT=0
```

**不变量是那两个哈希与 `EXIT=0`**，不是文件数、不是耗时。

## 读什么

| 路径 | 是什么 |
|---|---|
| `PREREGISTRATION.md` | 落盘后**未编辑**的预登记。**它的 §1 归因与 §5 数字有误**，见 `RESULT.md` §5.1/§5.1b |
| `RESULT.md` | 判词 + 更正；先读这个 |
| `art/keeper2.{yaml,svg,png}` | 唯一的源与产物（720×400，1:1） |
| `reads/{a,b}/READ.md`、`view.png` | 两位盲读者原话；两份 `view.png` 与 `art/keeper2.png` 逐字节相同 |
| `measure_shipped.py`、`measure_cover.py` | 像素量具与「按件拆遮挡」量具 |
| `measure_order.py`、`measure_classes.py`、`measure_bias.py` | 键序不变性、画面等价类、bias 因果探针（零浏览器，SVG 层）；读数见 `RESULT.md` §8 |
| `run_gates.py`、`ship.py`、`verify.sh` | 出图、过门、复验 |

## 一条要带走的话

这套「不透明盒体 + 平涂正交投影」的画法，**能**表达「这一件挡住那一个方向的滑出」，
**不能**表达「件真的穿过板」，也**不能**保证读者把拼合的多块读成一件。
本片之所以读得出来，靠的是**取消**穿板——不是解决了穿板。

还有一条更基础的（`RESULT.md` §8）：**这个渲染器对相接触的面不是键序不变的。**
同一份 shipped 几何只重排 YAML 键序，`blade` 可见面积在 1527 与 3073 px 之间翻倍，
「最大遮挡者」在 `blade` 与 `nut` 之间翻。**所以「谁是最大遮挡者」不能写成任何一张图的稳定属性。**
本片候选不受影响（摆动 ≤7 px，遮挡者恒为 `blade`），P1 的 1 段在 10 种键序下都成立，
最细桥接处还有约 20 px 余量——但那是本片设计的好处，不是渲染器的保证。

## 边界

- 没改 `#4444` 的 `art/`、`reads/`、判词（27 件 blob 逐一比对，0 改动）。
- 没改 `check/visible_face.py`（`:97` 的弱断言只记不修，逐候选读数在 `RESULT.md` §5.2）。
- 图上无注释文字，画布与相机未动，`master` 未动，未 force。
