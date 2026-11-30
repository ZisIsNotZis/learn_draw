# 离线复建回执

本轮解释器：CPython **3.14.10**。构建不需要第三方 Python 包。以下从仓库根目录运行，使用已有 `.tmp`：

```sh
kit=docs/evidence/2026-11-30-suspended
python3 -I -S "$kit/verify.py" --scratch .tmp
```

另从空目录用只含两个构建源码、验证器和两个预期产物的临时 kit 运行同一入口；没有 PNG、参考图或前作。隔离的两次构建都逐字节匹配 SVG 和 JSON。分别给预期 SVG、预期 JSON 追加换行，两个探针均退出 **1**，并各自点名两次运行中的不匹配文件；临时 kit 已回收。预览另用随附的 `render_png.py` 和本机 librsvg/Cairo 从交付 SVG 生成，PNG 与读图原件逐字节相同；这是额外本机检查，不是 verifier 的承诺。

## 结构负控

用一个未使用的输出目录：

```sh
python3 -I -S "$kit/build.py" --lift-mount --out-dir .tmp/suspended-lift
```

这会生成 SVG 和回执，并打印 `1533362 SVG bytes; support check: REJECT`。退出码 **0** 表示成功生成预期的负控，不表示支承通过。挂件整体抬高 `0.31` 场景单位，桶和提梁不变；回执 `supports.pass=false`，在提梁的 y 范围内，挂件高于整根提梁的保守余量为 `0.044`。这是真正打开间隙，不只是打翻一个布尔标记。`wire_bottom_minus_peg_top=-0.31` 是两个标记点的高度差，不是物理穿透深度。看完可回收自己新建的输出目录。

## 校验值（SHA-256）

```text
537105c543f6d0dc6a41254e7bdf977265b3f5f4e428f42905cd3520f4e95474  artwork.svg
9ad93ddaa52add47489f5b568d17f07d237710e233ae51d1f5c81c3adb05ce53  construction.json
5fbf47251248486fd5dae7267d72169fe7a734692732e49b36f805012b601ed4  artwork.png
2b2ac8d6259db296628b1842691d0cd54d181f47ff4831a797ac90c17bc8599f  first-pass.png
83b61d562af7151a68c1e4b8d2717666f08929991b9400ecbe79651e670db892  rim-collision.png
3bbc7aa0ed41c01c18fe91ef3c54aca41fe1c3e89e7d2837cb29950d2c47f130  build.py
fa4c31acf8ffc622352d1feb192e4adddc7931be9cdfc046fda70b1f4d23d3fa  vector_visibility.py
```
