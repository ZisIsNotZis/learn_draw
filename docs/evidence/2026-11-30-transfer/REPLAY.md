# 独立复跑（2026-11-30）

冻结包：`docs/evidence/2026-11-30-transfer/`。以下调用均从临时工作目录发起，未以仓库根目录或证据包为 cwd。
前半段由一位独立复跑者执行并报告；末两行是我在定稿后自建的最小仓库里重做的，用来核对“隔离”与“拒绝差异”两点不依赖真实仓库。

| 检查 | 结果 |
| --- | --- |
| 原包 `replay.sh`（`CHROME_HEADLESS_SHELL` 指向不存在的路径） | 退出 0；`before.svg`、`after.svg` 均由 `scripts/draw assemble` 重建并逐字节匹配。 |
| 原包 `replay.sh --png`（`CHROME_HEADLESS_SHELL` 指向本机已有 Chrome for Testing 149.0.7790.0） | 退出 0；两份 SVG 和 `scripts/draw check` 生成的两份全尺寸 PNG 均逐字节匹配；两份 PNG 均为 760 × 520。 |
| 最小副本 `replay.sh` / `replay.sh --png` | 两次均退出 0，匹配同上。默认复跑仅复制入口脚本、两对 YAML/SVG，以及 `scripts/draw`、`draw.py`、`assemble.py`、`renderer.py`、`vector_visibility.py`；PNG 模式只再加两份冻结的输出 PNG。副本没有公共案例 PNG、练习笔记或 Git 元数据。 |
| 负控：只改最小副本中 `before.yaml` 的 `background`（`#e2ebed` → `#010203`） | 单独组装退出 0，生成的 SVG 含新填充色且不同于冻结版；`replay.sh` 退出 1，并报告 `replay: before.svg differs from the frozen artifact (or is missing)`。 |
| 定稿后我自建同深度最小仓库（含 `scripts/`、包目录与 `.venv` 链接，无案例图、无笔记、无 Git） | 从 `/tmp` 发起：正向退出 0、两份 SVG 逐字节匹配；改背景后单独组装退出 0 且新 SVG 含 `#010203`，`replay.sh` 退出 1；还原后再次通过。 |

复验前后，原包的 `replay.sh` 及两套 YAML/SVG/PNG 的 SHA-256 不变。最小副本使用本机现有 Python 环境和可选的本机 Chrome；未验证全新环境安装或跨 Chrome 版本的 PNG 一致性。另：本机一次失败是宿主进程上限导致 numpy 无法建线程（`RLIMIT_NPROC`），设单线程后重跑通过，与包内容无关。
