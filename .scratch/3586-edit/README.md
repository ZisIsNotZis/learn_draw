# 《末班以前》· 编辑一处前后关系

**Python setup:** From the repository root, run `scripts/check-env` first (2: no interpreter; 3: missing Python dependencies; both print setup instructions), then return to the directory specified below.

[打开发布原图（PNG）](../3567-creator/frozen/late-stop.png) · [原作发布记录](../3567-transfer/RESULT.md)

这是给能运行命令、能看图的同伴用的小编辑器。点名画面部件，不用找 SVG 标签或改绘图代码。这个切片只开放**狐狸相对右侧透明挡板**的前后关系。不透明立柱仍在狐狸前面；它原来的遮挡不动。运行和查看均在本地，不需要启动浏览器或服务，也不需要 GPU。此入口面向《末班以前》这一张图，不接收任意 SVG。

从项目根目录开始（使用已有 `.venv`，需 Pillow、numpy 和系统的 librsvg、cairo、gobject）：

```sh
.venv/bin/python -B .scratch/3586-edit/edit.py --doc ./my-late-stop init
.venv/bin/python -B .scratch/3586-edit/edit.py --doc ./my-late-stop layers
```

`--doc` 是你自己的版本目录；选一个新的或空的目录。后续命令用同一个 `--doc`。如果同伴只能在自己的目录运行命令，用绝对路径调用项目的 `.venv/bin/python` 和 `edit.py`，`--doc` 仍可指向同伴目录下的相对路径。`--help` 列出所有命令，`COMMAND --help` 显示该命令的参数。

- `layers` 给出画面部件的名字和可改关系。`preview PART [PART ...]` 输出无字、原尺寸 PNG 裁图和全图；如果选了狐狸，裁图对准狐狸与所选部件相接的局部。
- `move PART front|behind ANCHOR` 改草稿，`preview` 再看改后的图，`save --label 名字` 另存一版。
- `open [VERSION]` 核对保存文件并给出可直接打开的 PNG、SVG 路径；不带编号则打开当前已保存版本。`history` 列出版本和父版。
- `restore VERSION` 回到该版继续工作，不删也不覆盖之后的版本；有未保存改动时会先停下来。可先另存，或明确加 `--discard`。

已有编辑文档不需要转换；如果图件或记录核对失败，见[打开、另存与恢复说明](../3628-edit-versions/README.md)。

`v001` 总是基线 `3c1d307` 发布时原封不动的 PNG 和 SVG。两种可编辑的前后关系共用同一层挡板反光和雨痕：挡板在前时反光透过狐狸身上，狐狸在前时反光被狐狸轮廓截断。近处立柱遮挡并不由这层合成决定。

[两版画、局部对照和复跑记录](RESULT.md)。
