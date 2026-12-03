# 《叶下》· 挪一下大睡莲叶

**Python setup:** From the repository root, run `scripts/check-env` first (2: no interpreter; 3: missing Python dependencies; both print setup instructions), then return to the directory specified below.

**要做的事：**挪开大睡莲叶，让红鱼露出眼睛，但鱼身仍有一截被叶遮住。鱼不动，也不把鱼调到叶子上面。

先看全图：[发布版](demo/versions/v001/art.png) → [试摆版](demo/versions/v002/art.png)。再看同一局部：[挪前](demo/previews/published/junction.png) → [挪后](demo/previews/peek/junction.png)。

这是《末班以前》编辑流程在第二幅 CPU 作品上的小试。和上次一样，可以点名部件、看局部、另存，随时回到旧版。不需要看 SVG 或绘图源码。不接收任意图片，也不开放自由拖动。

从项目根目录运行（已有 `.venv`；依赖 Pillow、NumPy 与系统的 librsvg、Cairo、GObject；不要用 `-O`）：

```sh
.venv/bin/python -B .scratch/3609-pond-edit/edit.py --doc ./my-pond init
.venv/bin/python -B .scratch/3609-pond-edit/edit.py --doc ./my-pond layers
```

`--doc` 选一个新的或空的本地目录；后续用同一路径。从别的目录运行时可把 Python 和 `edit.py` 换成绝对路径。

- `layers` 说明可以点名和移动什么。`preview main-lily red-fish` 会给出固定鱼叶交界的原尺寸裁图和全图路径；命令不会弹出窗口，请另行打开 PNG。
- `move main-lily up-left` 试摆，`preview` 再看原来的交界。`move main-lily original` 可把叶摆回原位置。两者只改草稿。
- `save --label 名字` 另存一版；`open [VERSION]` 核对保存文件并给出 PNG、SVG 路径，不填版本号就查看当前保存版。`open v002` 只查看，不会把当前编辑版切换到 `v002`。`history` 列出全部版本，`*` 标出当前版。
- `restore VERSION` 回到指定版继续；不删除或覆盖后来的保存版。有未保存的试摆时会先停下，可另存，或明确加 `--discard`。

已有编辑文档不需要转换；如果图件或记录核对失败，见[打开、另存与恢复说明](../3628-edit-versions/README.md)。

原图从 `c0170171` 的《叶下》发布资产原封不动地保存成 `v001`。演示目录 `demo/` 已经另存 `v002`、恢复到 `v001`；要自己试摆，请用上面的新目录。复跑及独立读图见[验收记录](RESULT.md)。
