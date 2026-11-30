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
| `run_gates.py`、`ship.py`、`verify.sh` | 出图、过门、复验 |

## 一条要带走的话

这套「不透明盒体 + 平涂正交投影」的画法，**能**表达「这一件挡住那一个方向的滑出」，
**不能**表达「件真的穿过板」，也**不能**保证读者把拼合的多块读成一件。
本片之所以读得出来，靠的是**取消**穿板——不是解决了穿板。

## 边界

- 没改 `#4444` 的 `art/`、`reads/`、判词（27 件 blob 逐一比对，0 改动）。
- 没改 `check/visible_face.py`（`:97` 的弱断言只记不修，逐候选读数在 `RESULT.md` §5.2）。
- 图上无注释文字，画布与相机未动，`master` 未动，未 force。
