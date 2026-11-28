"""Recheck the two static contacts and the SVG depth counterfactual. No files written."""
import math
from pathlib import Path
import xml.etree.ElementTree as ET

import numpy as np

import scene

TOL = 1e-8


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def barycentric(tri, point):
    a, b, c = np.array(tri, dtype=float)[:, :2]
    axes = np.column_stack((b - a, c - a))
    if abs(np.linalg.det(axes)) < 1e-12:
        return None
    u, v = np.linalg.solve(axes, point - a)
    return np.array([1 - u - v, u, v])


def fill_at(svg, point):
    result = []
    for el in ET.fromstring(svg):
        if not el.get('id', '').startswith('fill-'):
            continue
        for polygon in el.get('d').split('Z'):
            xy = np.fromstring(polygon.replace('M', '').replace('L', ''), sep=' ')
            if xy.size < 6:
                continue
            xy = xy.reshape(-1, 2)
            if not np.all((xy.min(axis=0) <= point) & (point <= xy.max(axis=0))):
                continue
            # visible_regions emits CCW convex polygons.
            edge = np.roll(xy, -1, axis=0) - xy
            loc = point - xy
            if np.all(edge[:, 0] * loc[:, 1] - edge[:, 1] * loc[:, 0] >= -TOL):
                result.append((el.get('data-component'), el.get('fill')))
                break
    return result


def main():
    machine = scene.machine()
    local = scene.local_arm()
    for state in scene.STATES:
        world = scene.world_arm(state)
        yaw, pitch = scene.solve(state)
        cy, sy = math.cos(yaw), math.sin(yaw)
        cp, sp = math.cos(pitch), math.sin(pitch)
        rot = np.array([[cy, -sy, 0], [sy, cy, 0], [0, 0, 1]]) @ np.array(
            [[cp, 0, -sp], [0, 1, 0], [sp, 0, cp]])
        require(len(world) == len(local), 'arm face count changed')
        for (tri, fill, name), (ref, ref_fill, ref_name) in zip(world, local):
            require((fill, name) == (ref_fill, ref_name), 'arm face identity changed')
            require(np.max(abs((np.array(tri) - scene.PIVOT) @ rot - ref)) < TOL,
                    'arm not a single rigid transform about the fixed pivot')
    park = scene.world_arm('park')
    point = np.array(scene.pose((scene.REST_X, 0, -3), *scene.solve('park')))
    require(any((w := barycentric(t, point[:2])) is not None and w.min() >= -TOL
                and abs(w @ np.array(t)[:, 2] - point[2]) < TOL
                for t, _, n in machine if n == 'rest ridge'), 'park contact missed the ridge')
    require(min(p[2] for t, _, n in park if n == 'stylus' for p in t) > scene.RECORD_Z,
            'park needle did not lift')

    play = scene.world_arm('play')
    tips = {p for t, _, n in play if n == 'stylus' for p in t}
    tip = min(tips, key=lambda p: p[2])
    require(any((w := barycentric(t, np.array(tip[:2]))) is not None and w.min() > TOL
                and abs(w @ np.array(t)[:, 2] - tip[2]) < TOL
                for t, _, n in machine if n == 'grooves'), 'needle missed the actual groove band')
    clearance = min(p[2] - scene.RECORD_Z for t, _, _ in play for p in t if p != tip)
    require(clearance > TOL, 'a non-tip arm point enters the disc plane')
    raised = min(p[2] for t, _, n in scene.world_arm('play', math.radians(.5))
                 if n == 'stylus' for p in t) - scene.RECORD_Z
    require(raised > TOL, 'raising pitch did not break record contact')
    print(f'Rigid arm; park ridge contact; needle at {tip}, clearance {clearance:.6f}, lifted gap {raised:.6f}')

    faces = scene.projected(machine + play)
    far = [(tuple((x, y, z - 100.) for x, y, z in t) if n == 'headshell' else t, c, n)
           for t, c, n in faces]
    frozen = Path(scene.__file__).with_name('play.svg').read_text(encoding='utf-8')
    print('Recomputing depth with the headshell moved farther in z only...', flush=True)
    changed = scene.svg(far)
    p, q = (537.5, 357.5), (539.5, 351.5)
    before, after = fill_at(frozen, p), fill_at(changed, p)
    require([n for n, _ in before] == ['headshell'] and [n for n, _ in after] == ['grooves'],
            f'p never exposed a clipped groove: {before} -> {after}')
    before_q, after_q = fill_at(frozen, q), fill_at(changed, q)
    require([n for n, _ in before_q] == ['grooves'] and before_q == after_q,
            f'q should stay the same: {before_q} -> {after_q}')
    print(f'SVG: p {before} -> {after}; q unchanged {before_q}')


if __name__ == '__main__':
    main()
