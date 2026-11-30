# 两条路径的本地重跑

从仓库根目录执行。装好项目 Python 环境即可离线重建；下面只写一个新的 `.tmp/` 子目录。Git 只跟踪草图源，旧版输出用的是从 Git 导出的源，**不是拷贝旧图**。此命令重演取回过程，并不假装能从项目 Git 中取出作者的本地实验提交。

```bash
set -eu
export PYTHONDONTWRITEBYTECODE=1
p=docs/evidence/2026-11-30-author-loop
mkdir -p .tmp
work=$(mktemp -d .tmp/author-replay.XXXXXX)
printf 'Replay output: %s\n' "$work"
git init -q --template= "$work"
cp "$p/old-before.py" "$work/build.py"
cp "$p/new-before.yaml" "$work/study.yaml"
git -C "$work" add -- build.py study.yaml
git -C "$work" -c user.name=Sketch -c user.email=sketch@example.invalid \
  -c commit.gpgsign=false -c core.hooksPath=.git/hooks commit -qm 'First sketches'
git -C "$work" -c tag.gpgSign=false tag before

python3 -B "$work/build.py" "$work/old-before.svg"
scripts/draw assemble "$work/study.yaml" -o "$work/new-before.svg"
cp "$p/old-after.py" "$work/build.py"
cp "$p/new-after.yaml" "$work/study.yaml"
python3 -B "$work/build.py" "$work/old-after.svg"
scripts/draw assemble "$work/study.yaml" -o "$work/new-after.svg"

git -C "$work" show before:build.py > "$work/restored.py"
git -C "$work" show before:study.yaml > "$work/restored.yaml"
python3 -B "$work/restored.py" "$work/old-restored.svg"
scripts/draw assemble "$work/restored.yaml" -o "$work/new-restored.svg"
cmp "$p/old-before.py" "$work/restored.py"
cmp "$p/new-before.yaml" "$work/restored.yaml"
cmp "$p/old-after.py" "$work/build.py"
cmp "$p/new-after.yaml" "$work/study.yaml"
for kind in old new; do
  cmp "$work/$kind-before.svg" "$work/$kind-restored.svg"
  if cmp -s "$work/$kind-before.svg" "$work/$kind-after.svg"; then
    echo "$kind: pose edit made no difference" >&2
    exit 1
  fi
done
(cd "$work" && sha256sum -c "../../$p/SVG.sha256")
```

需要 PNG 时，用已配置的 `draw check`。继续使用上面同一个 shell 的 `work`，或者把它设为打印出的路径。所附 PNG 是本轮同一 headless Chrome 的输出，不承诺跨版本或跨渲染器字节相同。下面的取回比较是在本机用**同一**渲染器跑两次，不拿所附 PNG 当输入：

```bash
for kind in old new; do
  for version in before after restored; do
    name=$kind-$version
    scripts/draw check "$work/$name.svg" --outdir "$work/$name-check"
  done
  cmp "$work/$kind-before-check/draft-fullres.png" "$work/$kind-restored-check/draft-fullres.png"
  sha256sum "$work/$kind-"*-check/draft-fullres.png
done
```

入口回归：在已配置 headless Chrome 的环境中，运行 `.venv/bin/python -B -m unittest scripts.tests.test_assemble scripts.tests.test_draw_check_bundle scripts.tests.test_vector_visibility`，本轮 **22 项通过**；两条路径共 6 个 SVG 摘要匹配，同机生成的 4 张首稿/改稿也与所附 PNG 逐字节相同。其中新入口测试故意把浏览器指向不存在的文件，验证编译不依赖它；同时检查非法修改不覆盖上次成图。原始深度测试和读图包测试仍走旧命令。另试的成品棘轮测试找不到本检出的成品底板，并未运行其门禁；本轮没有修改、创建或晋升任何底板。
