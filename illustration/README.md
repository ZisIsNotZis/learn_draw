# 从临摹走向独立插画

让视觉语言模型只凭陌生意图构思、绘制、回看并修改一幅作品。这里收录九件可读作品和五个反例，保留首末稿及可编辑 SVG。作者为服务别名 default，具体权重未知。作品由模型绘制，选集不能用来估算通过率。

| [跳过水洼](docs/evidence/2026-12-30-studytransfer/outputs/c/B/final.svg) | [莲池展翅](docs/evidence/2026-12-30-light-skill/outputs/lotus_egret/B/final.svg) |
|---|---|
| ![女孩](docs/evidence/2026-12-30-studytransfer/outputs/c/B/final.png) | ![白鹭](docs/evidence/2026-12-30-light-skill/outputs/lotus_egret/B/final.png) |

女孩的脸沿用了模型临摹自身旧作时得到的造型。新题没给目标成图，跳跃和快乐都被独立读者认出。三个动作中，复用头像的版本只有这一幅通过，自己重新画脸的版本没有通过。题少，不能推出长期优势。能认出人物和动作也不够，过街一幅的两位读者都漏过了鞋袜间隙。

## 看画与复建

从本目录运行。Linux 需 Python 3.11 或更高、Pillow、NumPy、librsvg 2、Cairo。打开本地 [画册](docs/independent.html)，或生成含 28 张原图及全部 SVG 的离线包。复建用全新输出路径，无浏览器、模型或密钥。渲染库版本可能影响逐字节比较。

```sh
python3 -m scripts.independent_gallery gallery.zip
python3 -m scripts.create_illustration egret '莲池里，一只白鹭展开翅膀，脚下水花刚溅起' --replay --example egret
```

新题需要自己信任的 OpenAI 兼容多模态服务，接收 default 别名。将 LEARN_DRAW_BASE_URLS 和 LEARN_DRAW_API_KEY 分行写为键值对放在用户配置目录 learn_draw/model.env 中，默认配置根为 ~/.config。保密配置，不随仓库提交。在线模式会发送题意与作者自己的首稿。

```sh
python3 -m scripts.create_illustration new-work '秋风吹过寂静的山谷' --live
```

## 散场之后

| [通用画法](docs/theatre/control.svg) | [先观察绘画再提炼技法](docs/theatre/learning.svg) |
|---|---|
| ![冷色银幕](docs/theatre/control.png) | ![暖色银幕](docs/theatre/learning.png) |

两组都由作者自行编程绘制，交付的是实际送审的矢量结果。两位读者认为左图更接近叠放椅子的情节。右图的暖光与雨地形成鲜明对照，但高举一把椅子仍无法讲清叠放过程。两幅都没有同时解决结构和表现力。自然景观中的复杂投影和笔束实验也没有证明优于基础绘制，保留相关实验工具供研究。当前仍未通过高水平光色、节奏、空间和跨题迁移的整体验收。

本目录采用仓库的 [AGPL-3.0](../LICENSE)。不含个人会话、私有配置、教学原图或旧工作树。只对上述离线入口做过复建验证。
