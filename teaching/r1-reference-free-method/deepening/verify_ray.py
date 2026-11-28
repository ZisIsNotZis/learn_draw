#!/usr/bin/env python3
"""Check the material relation, support depth and line ownership of the drawing."""
import argparse
from math import dist
from pathlib import Path
import re

import draw_ray as d


def visible_areas(regions):
    # Reversing candidate order may partition the same area differently.
    # Compare actual area per named source and painted color, not the SVG text.
    areas = {}
    for path, fill, name in regions:
        area = 0.
        for subpath in path.split('M')[1:]:
            xy = [float(v) for v in re.findall(r'[-+]?\d*\.?\d+(?:e[-+]?\d+)?', subpath, re.I)]
            p = list(zip(xy[::2],xy[1::2]))
            area += abs(sum(x*b-y*a for (x,y),(a,b) in zip(p,p[1:]+p[:1])))/2
        areas[name, fill] = area
    return areas


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', type=Path, required=True, help='clean checkout of the pinned release')
    args = parser.parse_args()
    d.bind_release(args.base.resolve(strict=True))
    camera = d.camera_for_both()
    states = [d.Ray(drive) for drive in (.06,.495,.93)]
    first, middle, last = states
    assert first.rows == middle.rows == last.rows
    assert first.grid != middle.grid != last.grid
    for idx, s in enumerate(first.rows):
        if abs(s) <= 1:
            assert first.grid[idx] == middle.grid[idx] == last.grid[idx]
    for ray in states:
        for side in (-1,1):
            for i in range(d.WING_INTERVALS):
                a, b = (ray.span(side*(1+j/d.WING_INTERVALS)) for j in (i,i+1))
                assert abs(dist(a,b)-d.SPAN/d.WING_INTERVALS)<1e-12
    assert first.angle(1,1) < middle.angle(1,1) < last.angle(1,1)
    print('Same 53 material rows; fixed 13 center/root rows; all 40 wing span steps retain length.')
    tips = [camera.project(ray.grid[-1][0]) for ray in states]
    print('Projected right tips at drives .06, .495, .93:', [tuple(round(v,4) for v in xyz) for xyz in tips])
    assert tips[0][1]>tips[1][1]>tips[2][1]
    assert tips[0][2] < tips[1][2] < tips[2][2], 'root-driven turn must move the tip nearer the camera'
    hidden_by_state = []
    for ray in (first,last):
        ray.skin(camera)
        ray.tail()
        ray.marks()
        comps = tuple(ray.components)
        assert len(comps) == 902
        disk_attach = [c.name for c in comps if c.name.startswith('disk.') and ray.tail_contact in c.world_outline()]
        tail_attach = [c.name for c in comps if c.name.startswith('tail.') and ray.tail_contact in c.world_outline()]
        assert disk_attach and tail_attach
        fills = visible_areas(d.visible_scene_regions(comps,camera))
        reverse_fills = visible_areas(d.visible_scene_regions(comps[::-1],camera))
        assert fills.keys() == reverse_fills.keys()
        max_area_error = max(abs(area-reverse_fills[key]) for key,area in fills.items())
        assert max_area_error < 1e-7, f'per-facet visibility area changed by {max_area_error}'
        faces = d.component_faces(comps,camera)
        reverse = faces[::-1]
        fully_projected = sum(abs(sum(x*b-y*a for (x,y,_),(a,b,_) in zip(tri,tri[1:]+tri[:1])))/2 for tri,_,_ in faces)
        obscured_area = fully_projected - sum(fills.values())
        if ray is last:
            assert obscured_area > 1e-3, 'projected fill must actually be cut by overlap'
        hidden, example, order_ink_difference = 0, None, 0
        for stroke in ray.strokes:
            for a,b,owner in stroke.segments:
                q,r = camera.project(a),camera.project(b)
                projected_len = dist(q[:2],r[:2])
                if projected_len < 1e-8:
                    continue
                spans = d.visible_segment_spans(q,r,faces,owner)
                flipped = d.visible_segment_spans(q,r,reverse,owner)
                coverage = sum(hi-lo for lo,hi in spans)
                alt_coverage = sum(hi-lo for lo,hi in flipped)
                err = abs(coverage-alt_coverage)
                order_ink_difference += projected_len*err
                amount = projected_len*(1-sum(hi-lo for lo,hi in spans))
                hidden += amount
                if example is None and amount>1e-5:
                    example = (owner,tuple(tuple(round(x,4) for x in span) for span in spans))
        print(f'{ray.drive:.2f}: {len(fills)} fill paths; {obscured_area:.6f} projected area and {hidden:.6f} ink units hidden; example {example}')
        print(f'  reverse: largest facet area difference {max_area_error:.3g}, summed ink-length difference {order_ink_difference:.6g}')
        assert order_ink_difference < .001
        hidden_by_state.append(hidden)
    assert hidden_by_state[0] < 1e-7 and hidden_by_state[1] > .04


if __name__=='__main__':
    main()
