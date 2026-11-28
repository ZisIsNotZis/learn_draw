#!/usr/bin/env python3
"""One asset-free SVG painting; use the checkout's shared CPU rasterizer."""
import argparse
from math import sin
from pathlib import Path
from random import Random
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / '3567-transfer' / 'toolkit'))
from limb import raster

W, H = 960, 640
CANOPY = 'M443 92L870 123 977 167 552 131Z'
SHELTER = 'M555 135L960 168V640H302L489 516 562 476Z'
COURT = 'M0 392L960 377V640H0Z'
DRY = 'M563 483L960 437V640H391L473 570Z'


def shape(d, fill, attrs=''):
    return f'<path d="{d}" fill="{fill}" {attrs}/>'


def line(d, color, width, opacity=1):
    return shape(d, 'none', f'stroke="{color}" stroke-width="{width}" opacity="{opacity}" stroke-linecap="round"')


def ellipse(x, y, rx, ry, fill, opacity=1):
    return (f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" '
            f'fill="{fill}" opacity="{opacity}"/>')


def layer(name, items, clip=None):
    mask = f' clip-path="url(#{clip})"' if clip else ''
    return f'<g id="{name}"{mask}>' + '\n'.join(items) + '</g>'


def defs():
    return f'''<defs>
    <linearGradient id="air" x2=".29" y2="1">
      <stop stop-color="#283d51"/><stop offset="1" stop-color="#829698"/>
    </linearGradient>
    <linearGradient id="paving" x1=".26" y1="0" x2=".34" y2="1">
      <stop stop-color="#54696d"/><stop offset=".48" stop-color="#465f66"/><stop offset="1" stop-color="#233c48"/>
    </linearGradient>
    <linearGradient id="plaster" x1="0" y1="0" x2=".88" y2=".77">
      <stop stop-color="#313b42"/><stop offset=".36" stop-color="#53504a"/><stop offset="1" stop-color="#77554b"/>
    </linearGradient>
    <radialGradient id="lamplight" cx=".5" cy=".5" r=".5">
      <stop stop-color="#ecad64" stop-opacity=".66"/><stop offset=".37" stop-color="#d69256" stop-opacity=".36"/>
      <stop offset="1" stop-color="#ce8a51" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="flagstones" x1=".8" y1="0" x2=".22" y2="1">
      <stop stop-color="#6a503e"/><stop offset=".5" stop-color="#9d7555"/><stop offset="1" stop-color="#4d453f"/>
    </linearGradient>
    <linearGradient id="marmalade" x1=".24" y1="0" x2=".48" y2="1">
      <stop stop-color="#f3c382"/><stop offset=".51" stop-color="#c98850"/><stop offset="1" stop-color="#8c5141"/>
    </linearGradient>
    <clipPath id="wall"><path d="M560 132L960 165V456L561 487Z"/></clipPath>
    <clipPath id="step"><path d="{DRY}"/></clipPath>
    <clipPath id="court"><path d="{COURT}"/></clipPath>
    <clipPath id="rain-space"><path clip-rule="evenodd" d="M0 0H960V640H0Z {SHELTER}"/></clipPath>
    <clipPath id="cat-coat"><path d="{CAT_BODY}"/></clipPath>
    </defs>'''


def courtyard():
    rng = Random(510)
    objects = [shape('M0 0H960V640H0Z', 'url(#air)'),
        shape('M0 269L41 267 102 221 173 268 201 266 248 224 312 276 354 259 419 281 495 264 640 316V424H0Z', '#576e76'),
        shape('M0 302L67 305 112 270 164 311 263 306 263 325 387 314 404 326 517 321 563 393 0 422Z', '#61777c'),
        shape('M0 347L84 350 101 339 266 347 343 337 547 350 567 396 0 424Z', '#4d656c'),
        line('M0 353L83 356 103 345 266 353 342 343 530 354', '#98a7a3', 2, .46),
    ]
    # A soft distant wall, an empty wet yard and interrupted puddle reflections.
    for x, y, w in [(28, 310, 17), (103, 301, 13), (181, 323, 12), (230, 320, 18), (295, 322, 10), (437, 331, 14)]:
        objects.append(shape(f'M{x} {y}h{w}v16h-{w}Z', '#b0ada0', 'opacity=".37"'))
    objects.extend([shape('M0 407Q212 397 558 379L579 397 0 432Z', '#344e58'), shape(COURT, 'url(#paving)')])
    water = [line('M-40 495Q167 480 493 466M-20 556Q191 527 497 514M-10 628Q222 583 505 552', '#324e58', 2, .72),
             line('M87 662L270 472 352 401M-12 490L162 408M319 640L416 493 441 403', '#304954', 1.9, .52)]
    for _ in range(310):
        t = rng.random() ** 1.7
        y = 399 + t * 247
        x = rng.uniform(-35, 605)
        span = rng.uniform(1, 48) * (.28 + .72 * t)
        color = rng.choice(['#c1c9be', '#7e9b9e', '#aac0bd', '#172f40'])
        water.append(line(f'M{x:.1f} {y:.1f}q{span*.53:.1f} {rng.uniform(-1,1):.1f} {span:.1f} {-span*.05:.1f}', color, .65 + 1.5 * t, round(rng.uniform(.11, .48), 2)))
    for x, y, s in [(106,477,1), (241,542,1.25), (88,575,1.35), (340,493,.8), (405,574,1.4), (188,617,1.62), (304,452,.6), (482,569,1.1), (535,518,.68)]:
        for ring in (1, 1.72):
            r = 8 * s * ring
            water.append(line(f'M{x-r:.2f} {y}a{r:.2f} {r*.22:.2f} 0 1 1 {r*1.82:.2f} {r*.14:.2f}', '#d0d8cc', .9, .54 / ring))
        water.append(line(f'M{x} {y}l1 -{3*s:.1f} 2 {3*s:.1f}', '#d9ded0', 1, .52))
    return layer('courtyard', objects + [layer('surface-of-the-water', water, 'court')])


def portico():
    rng = Random(202)
    wall = [shape('M559 130L960 166V481L560 508Z', 'url(#plaster)'),
            ellipse(758,249,265,252,'url(#lamplight)'),
            shape('M561 429L960 413V460L561 494Z','#463d39','opacity=".7"')]
    for i in range(115):
        x, y = rng.uniform(561,960), rng.uniform(163,467)
        r = rng.uniform(.4, 2.4)
        wall.append(ellipse(x,y,r,r*.36,rng.choice(['#d9ab7b','#292e34']),round(rng.uniform(.10,.28),2)))
    # Door, lintel and lamp. No sign, lettering, or explanatory object.
    wall.extend([shape('M812 231L960 235V455L810 471Z','#3a3735'),
                 shape('M822 243L960 247V447L821 459Z','#4d4238'),
                 line('M846 244L844 457M890 245L889 453M933 247L931 447','#302f32',2,.76),
                 line('M810 470V231L960 235','#c28f62',2,.48),
                 shape('M721 251h19v23h-19Z','#594036'),
                 line('M729 262v-24q0-12 19-11h12','#382f32',4),
                 ellipse(758,246,32,25,'url(#lamplight)'),
                 shape('M743 233Q758 215 775 234l6 9-43-1Z','#4b3835'),
                 shape('M741 241L779 242 774 247 746 247Z','#ffe0a0'),
                 line('M747 247h26','#fff2c5',1.3,.9)])
    floor = [shape(DRY,'url(#flagstones)'),
             ellipse(743,504,270,150,'url(#lamplight)',.69),
             line('M468 579L960 530M537 508L960 471M570 640L706 469M807 649L853 453','#473c38',1.2,.48),
             line('M476 582L960 533M575 640L710 469','#d6a677',1,.23)]
    for _ in range(155):
        x,y = rng.uniform(400,960), rng.uniform(452,640)
        r = rng.uniform(.45,2.7)
        floor.append(ellipse(x,y,r,r*.3,rng.choice(['#c49a6d','#423c3a']),.23))
    return layer('porch', [layer('plaster-and-door',wall,'wall'),
        shape('M563 478L960 434V457L566 501 480 573 408 640H362L464 554Z','#313a3e'),
        layer('covered-flagstones',floor,'step'),
        line('M391 639L473 570 563 483L960 437','#b18d70',1.8,.53),
        shape(CANOPY,'#283b47'),
        shape('M443 92L552 131 977 167 965 185 550 150 443 109Z','#35424a'),
        shape('M553 142L960 173V195L561 165Z','#393737'),
        line('M443 93L552 132 960 166','#789193',2.5,.9),
        line('M551 151L960 185','#bb8a63',1.6,.66),
        shape('M542 145L562 150 566 486 549 499 544 479Z','#313a3e'),
        shape('M556 153L562 153 566 486 560 490Z','#92765e'),
        line('M547 172L552 477','#82999a',1.4,.52)])


CAT_BODY = 'M650 489C653 469 669 455 695 449C717 416 765 409 795 429C820 445 821 476 809 492C781 508 719 509 677 503Q651 503 650 489Z'


def cat():
    # Heavy curve of fur against flat stone. Ear silhouettes and eyelids carry
    # the pose at thumbnail size; the small stripes only serve at full size.
    tail = 'M801 462C806 482 791 496 766 500S707 499 682 502Q670 505 673 514C680 530 733 525 757 522C790 519 824 509 829 485C832 472 820 454 801 462Z'
    head = 'M657 465Q649 452 651 433Q666 435 675 445Q688 440 699 442Q706 431 717 428Q722 447 717 457C724 476 712 493 690 494C669 494 654 485 657 465Z'
    stripes = []
    for i, x in enumerate((714,733,753,773,793,810)):
        y = (444,429,424,421,427,441)[i]
        stripes.append(shape(f'M{x} {y-7}q-9 19 -20 31q14 -3 29 -22l1 -8Z','#784f43','opacity=".64"'))
    return layer('cat', [ellipse(741,516,109,17,'#443735',.27),ellipse(745,515,80,10,'#45312e',.32),
        shape(CAT_BODY,'url(#marmalade)','stroke="#644538" stroke-width="1.6"'),
        layer('back-stripes',stripes,'cat-coat'),
        line('M708 447Q747 406 789 429Q801 436 807 447','#ffe0a1',2,.76),
        shape(tail,'url(#marmalade)','stroke="#704a3b" stroke-width="1.35"'),
        line('M814 478Q810 508 729 513L688 514','#81483a',2.1,.66),
        line('M799 493q4 5 6 12m-25 -3q4 7 3 11m-27 -6q4 8 2 14m-27 -12q2 6 1 14','#80503e',4.4,.64),
        shape('M660 488Q670 478 696 482Q704 487 702 494Q683 504 661 502Q652 498 660 488Z','#d39c65'),
        shape(head,'url(#marmalade)','stroke="#81513e" stroke-width="1.45"'),
        shape('M654 438Q664 442 668 450L658 458Z M714 433L714 451 705 447Z','#a16153'),
        shape('M660 478Q668 471 682 478Q695 470 706 475Q703 489 690 490Q669 492 660 478Z','#eec897'),
        line('M679 445l4 10m5-10 1 11m6-10-1 8','#925a41',2.2,.86),
        line('M663 466q5 6 11 2m15 -1q7 4 13 -3','#503831',1.8,.95),
        shape('M676 475q6-4 12-2l-5 5Z','#774737'),
        line('M683 477q-2 6-8 4m8-4q4 5 9 1','#87543d',.85,.94),
        line('M674 480q-12-2-24 1m24 2q-12 1-22 5m44 -10q12 -6 22 -5m-22 8q13 -4 21 -2','#eecfa0',.9,.83),
        line('M657 448l-4-11m50 8 11-11','#f2c890',1.6,.67)])


def weather():
    rng = Random(9605)
    rain = []
    # The near slanted fall stops at the shelter; splashes stay in open water.
    for i in range(820):
        x, y = rng.uniform(-24, 982), rng.uniform(-30, H)
        length = rng.uniform(5,33)
        if i % 5 == 0:
            length *= 1.42
        rain.append(line(f'M{x:.2f} {y:.2f}l{-length*.24:.2f} {length:.2f}', '#c8dddd',
                         round(rng.uniform(.48, 1.35),2), round(rng.uniform(.11,.44),2)))
    runoff = []
    for x, y, s in [(512,490,.62), (502,521,.81), (478,528,.7), (455,548,1), (438,568,.77)]:
        runoff.extend([
            line(f'M{x-9*s:.1f} {y}q{8*s:.1f} {-4*s:.1f} {18*s:.1f} {-s:.1f}', '#c8d8d5', 1, .65),
            line(f'M{x-3} {y-1}l-2 -3m5 3l1 -5m3 6l2 -2', '#d7e0d8', .95, .71),
        ])
    for i, x in enumerate((461, 480, 494, 512, 530, 539)):
        top = 109 + (x-443)*.36
        for j in range(5):
            y = top + j * (54 + i * 3) + rng.uniform(0,25)
            lx = x - (y-top) * .084 + 1.7*sin(j+i)
            runoff.append(line(f'M{lx:.1f} {y:.1f}l-1.3 {rng.uniform(13,32):.1f}', '#d1e0d9', 1.3 if i >= 3 else .88, .42+.045*j))
        if i in (0, 3, 5):
            runoff.append(line(f'M{x} {top:.1f}l-.6 {5+i*.7:.1f}', '#cfdfdb', 1.52, .67))
    return [layer('driving-rain',rain,'rain-space'),layer('drips-off-the-eaves',runoff,'rain-space')]


def picture():
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">\n'
            + '\n'.join([defs(), courtyard(), portico(), cat(), *weather()]) + '\n</svg>\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path, help='new directory for rebuilt SVG and PNG')
    args = parser.parse_args()
    if not __debug__:
        parser.error('run without python -O')
    args.output.mkdir(parents=True, exist_ok=False)
    svg = picture()
    (args.output / 'art.svg').write_bytes(svg.encode('utf-8'))
    raster(svg, args.output / 'art.png', W, H)


if __name__ == '__main__':
    main()
