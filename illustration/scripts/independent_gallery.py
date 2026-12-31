"""Publish an offline reading copy of unchanged local SVGs and their original renders."""
from pathlib import Path
from html import escape
from html.parser import HTMLParser
import argparse, hashlib, io, zipfile
from scripts.transfer_render import render_svg

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'docs'
WORKS = [
    ('studytransfer/outputs/c/B','跳过水洼','这个笑脸是作者先前看着自己的旧画临摹的。新作里，它给女孩换上红裙，弯起双膝，让两只鞋离开地面。'),
    ('light-skill/outputs/lotus_egret/B','莲池展翅','荷塘里先看见白色的翅膀。视线落到脚边，水花刚刚溅起。'),
    ('light-skill/outputs/night_harbor/B','迎光归来','一束灯光穿过夜色，和小船朝向彼此。'),
    ('scene-transfer/outputs/swing/B','杏花下','秋千向前，女孩笑着伸直双腿。'),
    ('scene-transfer/outputs/mill/B','风过麦田','麦穗和远处的风车都在回应同一阵风。'),
    ('independent/outputs/x','薄雾山谷','远山一层比一层浅。有人看见清晨，有人看见月色。'),
    ('illustrate/outputs/bike/B','蓝门旁的花车','花篮移到轮胎上方，车叉和支架都露了出来。'),
    ('illustrate/outputs/otter/A','仰漂','水面擦过一只爪子，扇贝靠着肚皮。'),
    ('causal/outputs/d/A','好奇','歪头、目光和伸出的前爪都指向粉色毛线团。右耳边有一线留白。'),
]
MISSES = [
    ('studytransfer/outputs/b/B','还要等一等','同一个女孩指着斑马线，红灯还亮着。两位读者都看懂了提醒，细看双脚，袜子和鞋之间却夹着一道浅色缝隙。'),
    ('illustrate/outputs/otter/B','松开的爪子','同一幅首稿，改成了俯视。看起来仍然可爱，但两只爪子都离开了贝壳。'),
    ('illustrate/outputs/cello/B','悬空的琴弓','能认出闭眼拉琴的动作。再看靠画面左侧的手，弓还悬在手下方。'),
    ('causal/outputs/c/B','闭着眼读书','按作者声明把手接回袖子。闭眼的神态和表情仍像在休息。'),
    ('causal/outputs/b/A','雨夜纸杯','寂静的气氛成立。仅看水纹，很难读到雨水正推着纸杯打转。'),
]
HEADER='''<!doctype html><html lang="zh-CN"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>风过画面 · 一句话画册</title>
<style>
*{box-sizing:border-box}body{margin:0 auto;max-width:1220px;padding:4vw;color:#193941;background:#faf7ed;font:17px/1.7 system-ui,sans-serif}
h1,h2{font-family:serif;letter-spacing:.06em;margin:.3em 0;line-height:1.3}
h1{font-size:clamp(42px,8vw,98px)}h2{font-size:clamp(26px,4vw,47px)}
header,footer{max-width:44em;padding:1.6em 0}section{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,395px),1fr));gap:2.6rem 1.6rem}
article{break-inside:avoid}a,summary{color:#925027;text-underline-offset:.2em;cursor:pointer}img{display:block;width:100%;height:auto}h3{margin:.65em 0 0;font-size:1.35em}article p{margin:.3em 0}aside{margin:3rem 0 1.5rem;border-top:1px solid #b1b8aa;padding-top:1.6rem}
details{margin-top:.4em}details img{max-width:460px;margin:.6rem 0}small{letter-spacing:.08em}footer{font-size:.92em}a:focus-visible,summary:focus-visible{outline:3px solid #197476}
</style><header><small>LEARN DRAW　/　独立创作选集</small>
<h1>风过画面</h1><p>从一行文字开始，没有参照图。作者自己决定画什么、怎么摆、哪里亮，再看一眼自己画的首稿。风、光和目光，带着视线走过这组画。</p>
<p>点画面看原尺寸。展开首稿，看看作者改了什么。<a href="#miss">跳到容易看错的画</a></p></header><main><section>'''
FOOTER='''</section></main><footer>作者为服务别名 default，实际模型权重未知。作品来自多次开发实验和独立出题，保留原始画面。这里选取了通过的例子和典型失败，不能据此推算整批成功率。选择与文字说明由研究者完成。模型读者的判断不代表真人验收。</footer></html>'''

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.files=set()
    def handle_starttag(self,tag,attrs):
        for name,value in attrs:
            if name in ('href','src') and not value.startswith('#'):
                self.files.add(value)

def build():
    body=HEADER
    for i,(folder,title,caption) in enumerate(WORKS+MISSES):
        if i==len(WORKS):
            body+='</section><aside id="miss"><h2>第一眼容易看错的画</h2>五幅没有过关的作品。先看图，再读图下的说明。</aside><section>'
        name=escape(title)
        u='evidence/2026-12-30-'+folder
        original=u[:-1]+'A' if folder.startswith('causal/') else u
        body+=f'''<article><a href="{u}/final.png"><img alt="{name}" width="768" height="768" src="{u}/final.png"></a>
<h3>{i+1:02d}　{name}</h3><p>{escape(caption)}</p><a download href="{u}/final.svg">矢量原稿</a>
<details><summary>看首稿</summary><a href="{original}/first.png"><img alt="{name}首稿" src="{original}/first.png" width="768" height="768"></a><a download href="{original}/first.svg">首稿 SVG</a></details></article>
'''
    body+=FOOTER
    links=Links()
    links.feed(body)
    files={'index.html':body.encode()}
    for path in sorted(links.files):
        f=DOC/path
        files[path]=f.read_bytes()
        if path.endswith('.svg'):
            output=io.BytesIO()
            render_svg(f.read_text()).save(output,format='PNG',optimize=False)
            if output.getvalue()!=f.with_suffix('.png').read_bytes():
                raise RuntimeError(f'render mismatch {path}')
    files['SHA256SUMS']=''.join(f'{hashlib.sha256(v).hexdigest()}  {k}\n' for k,v in files.items()).encode()
    return files

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('archive',type=Path)
    parser.add_argument('--write-index',action='store_true')
    args=parser.parse_args()
    files=build()
    if args.write_index:
        (DOC/'independent.html').write_bytes(files['index.html'])
    elif files['index.html']!=(DOC/'independent.html').read_bytes():
        raise ValueError('stale gallery')
    with zipfile.ZipFile(args.archive,'x',compression=zipfile.ZIP_DEFLATED) as z:
        for path,data in files.items():
            z.writestr(zipfile.ZipInfo(path,(2026,12,30,0,0,0)),data,compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(args.archive) as z:
        assert all(z.read(path)==data for path,data in files.items())
    print(len(files),'checked',hashlib.sha256(args.archive.read_bytes()).hexdigest())
