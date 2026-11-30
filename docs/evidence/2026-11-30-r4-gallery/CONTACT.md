# 同一处挂点，两个机位

先在正常显示尺寸看图：桶究竟靠哪里承重？什么挡住提梁不让它滑脱？能不能沿提梁一直追到左右桶耳？

| A · 已发布 | B · 只换机位，不替换作品 |
| --- | --- |
| [打开 A（800 × 640）](../2026-11-30-suspended/artwork.png) | [打开 B（800 × 640）](view-2.png) |
| [![竖向较陡的挂钉与悬桶](../2026-11-30-suspended/artwork.png)](../2026-11-30-suspended/artwork.png) | [![较斜的挂钉与同一只悬桶](view-2.png)](view-2.png) |

## 读到了什么

本轮开做前定下一处变量：相同几何、材料和俯仰，只把投影的水平转角从 `0.145` 换到 `0.60` 弧度，预期能分开挂钉、提梁和卷边的投影。两位新读者只看全图，次序相反，不告知假设。

- **新读者 1，先看 A：** 两图都能指出圆墙座和杆端，但杆端与远侧卷边重合，卷边本身成了一个可能的支承读法。B 左下约 `(285, 421)` 的青色桶耳更清楚；右侧折回反而融进桶沿。看不出哪一个面承重、哪一个面止滑。
- **新读者 2，先看 B：** 两图都把承托推断在提梁与钉杆的交叉处，而不是卷边；但交叉盖住了承托面。金色端面可能是挡头，却没有可辨认的凸肩。B 的左端比 A 更像确实搭进桶耳；A 的远端折回更容易追。

**结论：这次换机位帮助读清近侧接头，却没把挂点画清。** 两位不是单纯对色彩喜好不同，而是对同一重叠处所代表的承力关系有不同读法。保留 A，不拿 B 充作修好后的画，也不以局部几何通过否决观众的疑问。若再做，优先让承托面和挡头在投影上都真正露出来，并留意钉尖和后口沿是否还相切。

## 从相同源码复跑

在仓库根目录运行（Python 3，栅格化需要系统 librsvg / Cairo）。仅使用本地文件，输出进已忽略的 `.tmp/`，退出时清理这次的子目录。脚本会核对本机渲染出的 PNG；换渲染器看图，不把 PNG 字节当跨环境承诺。

```sh
mkdir -p .tmp
python3 -I -S -B - <<'PY'
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import hashlib, json, sys

pkg = Path('docs/evidence/2026-11-30-suspended').resolve()
gallery = pkg.with_name('2026-11-30-r4-gallery')
with TemporaryDirectory(prefix='r4-seat-', dir='.tmp') as directory:
    tmp = Path(directory).resolve()
    source = (pkg / 'build.py').read_bytes()
    old = b'cos(.145),sin(.145)'
    assert source.count(old) == 1
    (tmp / 'build.py').write_bytes(source.replace(old, b'cos(.60),sin(.60)'))
    (tmp / 'vector_visibility.py').write_bytes((pkg / 'vector_visibility.py').read_bytes())
    def python(script, *args):
        run([sys.executable, '-I', '-S', '-B', str(script), *map(str, args)], cwd=tmp, check=True)
    python(tmp / 'build.py', '--out-dir', tmp)
    expected = {
        'artwork.svg': 'f33dca264fb47019ad64d9b7dbc85e1389f4fe7bfe87e3706d13c43b73dab0f5',
        'construction.json': '60efbf8d45b3c89dbcb23325697a8b7e82f1cf83107257d671470655397431f5',
    }
    for name, sha in expected.items():
        assert hashlib.sha256((tmp / name).read_bytes()).hexdigest() == sha, name
    supports = json.loads((tmp / 'construction.json').read_bytes())['supports']
    assert supports['pass'] and supports == json.loads((pkg / 'construction.json').read_bytes())['supports']
    python(pkg / 'verify.py', '--kit', tmp, '--scratch', tmp)
    python(tmp / 'build.py', '--lift-mount', '--out-dir', tmp / 'lift')
    lifted = json.loads((tmp / 'lift/construction.json').read_bytes())['supports']
    assert not lifted['pass'] and lifted['mount_above_entire_wire_lower_bound'] == 0.044
    python(pkg / 'render_png.py', tmp / 'artwork.svg', tmp / 'view.png', 800, 640)
    if (tmp / 'view.png').read_bytes() == (gallery / 'view-2.png').read_bytes():
        print('Local raster matches view-2.png')
    else:
        print('Raster bytes differ on this host; SVG and support checks passed')
PY
```

本机回执：两次隔离重建逐字节匹配 B 的 SVG 和 JSON；B 的 `supports` 整块与 A 一致，内底和遮挡探针通过；挂件抬起的负控仍拒绝支承，留出 `0.044` 场景单位间隙。A 未改动。B 的 PNG SHA-256 为 `616d0b7d1c67269676a1f9b1c66bb64de90b1451af23a054e45cf2d211c78913`。
