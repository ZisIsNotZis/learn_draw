# 坐姿构造研究与阶段底图 CLI

这两项交付共用 [公开基线 `93cd64d`](https://github.com/ZisIsNotZis/learn_draw/tree/93cd64d48a1ee744a7c1baf628f56e6ea2aa590b)，但验收的是不同的东西：

- [坐姿构造研究](seated/README.md)：直接看 [c9x 全图](seated/artwork.png)，或用固定源重建并核对 SVG、PNG 和双鞋构造清单。它不是原画复原，也不因能重建就算通过全身画验收。
- [阶段底图 CLI](stage-cli/README.md)：用历史腰部 PNG 复跑阶段底图的登记、比较和严格退出码。它不使用 c9x，不更改成图底图，也不把阶段通过当作画面验收。

已有基线 Git 对象时，两条入口默认离线，不重新拉取、不安装依赖；缺对象或依赖时，各入口说明怎么准备。R1a 继续暂缓。
