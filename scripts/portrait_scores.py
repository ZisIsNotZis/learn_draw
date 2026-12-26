"""Map independent observations to the six portrait anchors in docs/2_GOAL.md.

Input, one review per line: plate reader A B C D E F modifiers.
Each axis is a bit per checklist item. Modifiers in order: pose, scale
and frame all match (one bit), blank face, intentional contour,
target expression. A dash means the reader did not judge that axis.
Never infer the observations or a pass from the arithmetic.
"""
import sys
from collections import defaultdict
from statistics import median


def bits(value, length):
    if len(value) != length or set(value) - {'0','1'}:
        raise ValueError(f'Expected {length} bits, got {value!r}')
    return value.count('1')


def anchors(checks, modifiers):
    if len(checks) != 6:
        raise ValueError('Expected six checklist fields')
    bits(modifiers, 4)
    matched, blank, contour, expression = map(int, modifiers)
    scores = []
    for axis, value, size in zip('ABCDEF', checks, (4,6,5,5,6,6)):
        if value == '-':
            scores.append(None)
            continue
        count = bits(value, size)
        if axis == 'A':
            score = max(0, (0,0,2,3,4+matched)[count] - blank)
        else:
            score = max(0, count-1)
            if count == size:
                score += {'C':contour, 'D':expression}.get(axis,0)
        scores.append(score)
    return scores


def resolve(values):
    if len(values)<2 or None in values[:2]:
        return 'pending'
    a,b = values[:2]
    if abs(a-b)<2:
        return (a+b)/2
    if len(values)<3 or values[2] is None:
        return 'contested'
    return median(values[:3])


def report(lines):
    plates = defaultdict(dict)
    for line in lines:
        fields = line.split('#')[0].split()
        if not fields:
            continue
        plate, reader, *checks, modifiers = fields
        if reader in plates[plate] or len(plates[plate])==3:
            raise ValueError(f'Unexpected reader {reader} for {plate}')
        plates[plate][reader] = anchors(checks, modifiers)
    for plate, reviews in plates.items():
        for reader, scores in reviews.items():
            print(plate, reader, *scores)
        print(plate, 'summary', *(resolve(values) for values in zip(*reviews.values())))


if __name__ == '__main__':
    report(sys.stdin)
