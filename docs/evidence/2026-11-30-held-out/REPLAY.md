# 本地复建回执

环境：Python 3.14.10；参考 PNG 的单独复验使用本机 librsvg / Cairo。

在仓库根运行 README 中的 `verify.py --scratch .tmp`：退出 **0**，`OK: both isolated runs match artwork.svg and construction.json byte for byte`。两个构建进程均以 `-I -S` 从空工作目录执行，运行源码目录起初仅有 `build.py` 和 `vector_visibility.py`。期间未把参考图、参考源码、已有成图或其他项目复制给构建进程。隔离的是输入、运行目录和 Python 导入环境；这不是操作系统级网络沙箱。

负控：把这两份源码与两份预期产物复制到独立临时套件，只给预期 `artwork.svg` 附加一个 LF，用 `verify.py --kit <临时副本> --scratch .tmp`。退出 **1**，`FAIL: byte mismatch: run 1: artwork.svg; run 2: artwork.svg`；没有判错 JSON，未改交付文件。另一位代理独立跑了两次隔离重建和篡改负控，结果同样分别为 0 和 1。

参考独立复验：证据包内的三份冻结文件与 [来源哈希](reference/PROVENANCE.md) 一致。用其渲染入口在单独目录重建 PNG，SHA-256 与冻结 PNG 一致。参考的重渲不参与仿作复建门。

独立几何抽查（不属于 `verify.py` 的逐字节门）：复核者以实际纸面三角形检查了不透明镜架部件，未发现穿入纸面。左右镜框的最小垂直间隙分别约 0.00668、0.00633 个场景单位，左右镜腿约 0.00536、0.00487；投影均小于 0.4 px。这比“完全接触”弱，也不同于 JSON 记录的解析面顶点间隙。两片投影重合、前后关系在重叠区内翻转的合成夹具交换输入顺序后仍给出约 0.50 和 1.50 投影面积，总面积 2.0；玻璃高光、纸面线条与阴影不在该不透明裁切门内。

| 文件 | SHA-256 |
|---|---|
| `FREEZE.md` | `d76e6733c5c37218a4383b689a848d19ff2d3421599bc1716337fe487be08a69` |
| `artwork.png`（两位读者看的图） | `9b3030e0969bb1b11aab652eaf2693768e183f8d27454dc29f81c8f75d2be02c` |
| `artwork.svg` | `1c7473edc30370209f25fb9be5159d3b9918b635525b20bdf901b064362b28cd` |
| `construction.json` | `c584fbb04c3ad4c8a4c969f1487ebbbcc5fa17a2cfe6215439d6b704df474a6f` |
| `verify.py` | `a2ec6dc79eabf55657d5a11cbf754e5fd28d4acadffc905288f340ccefe1e787` |
