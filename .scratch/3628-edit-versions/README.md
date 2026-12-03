# 两幅画共用版本读写（#3628）

**Python setup:** From the repository root, run `scripts/check-env` first (2: no interpreter; 3: missing Python dependencies; both print setup instructions), then return to the directory specified below.

[《末班以前》的编辑入口](../3586-edit/README.md) · [《叶下》的编辑入口](../3609-pond-edit/README.md)

旧文档不需要转换，照常用原来的 `edit.py --doc ...`。演示目录可直接查看；想试改，另选空目录，或先复制演示目录再拿副本练习。共用的 `edit_versions.py` 不是新命令。

## 损坏时怎么处理

| 操作 | 核对和结果 |
| --- | --- |
| `open [VERSION]` | 先认出 `document.json`，再核对选中版的记录和 PNG、SVG 的 SHA-256。显式 `open` 不切换当前版，不要求另一版的记录或图件完好。 |
| `save --label 名字` | 核对当前已保存版的记录和两份图件，然后另存修改过的草稿。新版本编号向后递增，父版就是当时的当前版。 |
| `restore VERSION` | 核对当前版的记录以保护未保存草稿，并核对目标版的记录和图件。不重写保存版，只切换当前版；当前图件损坏仍可恢复到完好的版本。`--discard` 只允许丢弃草稿，不能跳过校验。 |

要是当前版的**记录**坏了，而不只是图件坏了，先用 `open v001` 等命令查看另一个完好版；编辑器不会猜测草稿或擅自修记录。记录校验覆盖操作所需的版本及字段，不是全库校验或修复工具。

## 共用到哪里

共用模块负责版本编号、记录读写、草稿保护、SHA-256、渲染暂存和指针切换。两画各自提供已有的身份字段和草稿值，以及写出 SVG、PNG 的渲染函数；命令参数、部件、可做的编辑、裁图和画面提示仍各自负责。狐狸仍是 `relation`，叶下仍是 `scene: pond` 与 `placement`。发布图件和演示文档原封不动；没有新格式或迁移步骤。

这仍是本地单人文档：不支持同一目录并行写入，不承诺断电后的多文件事务。另存先在暂存目录写齐图件和摘要，再发布版本目录、替换 `document.json`。测试了渲染中途抛错、指针替换被拒绝时的回退，不把此测试当成断电保证。

## 本地复验

从项目根目录，用已有 `.venv`（原两画的 CPU 依赖不变）：

```sh
.venv/bin/python -B .scratch/3586-new-reader/edit3628/accept.py
.venv/bin/python -B .scratch/3628-edit-versions/check_replays.py
.venv/bin/python -B .scratch/3628-edit-versions/test_write_failures.py
```

- **独立真实入口验收 26/26**：两份旧演示副本、两个空目录都跑通。恢复到 `v001` 后另存 `v003`，父版为 `v001`；`v001`/`v002` 的 PNG、SVG、记录逐字节不变。另覆盖坏记录、缺图件、草稿保护和从坏图件中恢复。旧入口的同组对照为 13/26，差异在异常路径。[独立验收详情](../3586-new-reader/edit3628/RESULT.md)
- **两条原复跑均退出 0**：同次预览与另存图匹配，发布版 PNG 和 SVG 与已固定的发布资产一致。
- **四个小型故障测试通过**：初始化可重试；另存渲染或指针写入失败保留原版和草稿；不可显示的损坏标签不导致失败后仍切换当前版。

两条入口与演示可离线复跑。R1a 仍暂缓。
